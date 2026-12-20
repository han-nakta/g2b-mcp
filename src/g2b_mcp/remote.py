"""Hosted (remote) MCP server: OAuth for claude.ai, one shared G2B key, request limits.

``create_remote_app()`` returns the ASGI app that ``api/index.py`` exposes to Vercel; running
``python -m g2b_mcp.remote`` serves the same app locally with uvicorn for testing.

Configuration is read from environment variables (see docs/deploy-vercel.md):

    G2B_SERVICE_KEY       the shared 공공데이터포털 key (live lookups are off without it)
    G2B_AUTH_SECRET       signing secret, >= 32 characters
    G2B_ACCESS_CODES      name:code,name:code  (one access code per person)
    G2B_PUBLIC_URL        https://<domain>; defaults to Railway's or Vercel's public domain variable
    G2B_LIMIT_*           unit budgets (see remote_limits.LimitConfig)
    UPSTASH_REDIS_REST_*  optional shared counter store (also KV_REST_API_*)
"""

import asyncio
import logging
import os
from dataclasses import dataclass
from typing import Any, Callable, Mapping
from urllib.parse import urlsplit

from mcp.server.auth.settings import (
    AuthSettings,
    ClientRegistrationOptions,
    RevocationOptions,
)
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import AnyHttpUrl
from starlette.requests import Request
from starlette.responses import JSONResponse

from g2b_mcp import server
from g2b_mcp.remote_auth import (
    CLAUDE_REDIRECT_URIS,
    MIN_SECRET_LENGTH,
    SCOPE,
    AuthConfig,
    ConfigError,
    G2BOAuthProvider,
    LoginPage,
    parse_access_codes,
)
from g2b_mcp.remote_limits import (
    LimitConfig,
    Limiter,
    backend_from_env,
    make_tool_wrapper,
)

logger = logging.getLogger("g2b_mcp.remote")


@dataclass(frozen=True)
class RemoteConfig:
    auth: AuthConfig
    limits: LimitConfig
    fetch_timeout: float
    fetch_retries: int
    live_enabled: bool

    @property
    def public_url(self) -> str:
        return self.auth.public_url


def public_url_from_env(env: Mapping[str, str]) -> str:
    explicit = env.get("G2B_PUBLIC_URL", "").strip().rstrip("/")
    if explicit:
        return explicit
    for name in ("RAILWAY_PUBLIC_DOMAIN", "VERCEL_PROJECT_PRODUCTION_URL", "VERCEL_URL"):
        host = env.get(name, "").strip()
        if host:
            return f"https://{host}"
    raise ConfigError("G2B_PUBLIC_URL is not set (for example https://my-g2b.up.railway.app)")


def load_config(env: Mapping[str, str] | None = None) -> RemoteConfig:
    env = os.environ if env is None else env
    public_url = public_url_from_env(env)
    parts = urlsplit(public_url)
    local = parts.hostname in {"localhost", "127.0.0.1", "::1"}
    if parts.scheme != "https" and not (parts.scheme == "http" and local):
        raise ConfigError("G2B_PUBLIC_URL must be an https:// URL (http is only allowed for localhost)")
    secret = env.get("G2B_AUTH_SECRET", "")
    if not secret:
        raise ConfigError("G2B_AUTH_SECRET is not set (run scripts/generate_remote_secrets.py)")
    if len(secret) < MIN_SECRET_LENGTH:
        raise ConfigError(f"G2B_AUTH_SECRET must be at least {MIN_SECRET_LENGTH} characters (run scripts/generate_remote_secrets.py)")
    extra = tuple(u.strip() for u in env.get("G2B_EXTRA_REDIRECT_URIS", "").split(",") if u.strip())
    auth = AuthConfig(
        secret=secret,
        users=parse_access_codes(env.get("G2B_ACCESS_CODES", "")),
        public_url=public_url.rstrip("/"),
        redirect_uris=CLAUDE_REDIRECT_URIS + extra,
        epoch=env.get("G2B_AUTH_EPOCH", "1") or "1",
    )
    try:
        timeout = float(env.get("G2B_FETCH_TIMEOUT", "15") or "15")
        retries = int(env.get("G2B_FETCH_RETRIES", "1") or "1")
    except ValueError as exc:
        raise ConfigError(f"G2B_FETCH_TIMEOUT / G2B_FETCH_RETRIES must be numbers: {exc}") from exc
    return RemoteConfig(
        auth=auth,
        limits=LimitConfig.from_env(env),
        fetch_timeout=max(1.0, timeout),
        fetch_retries=max(0, retries),
        live_enabled=bool(env.get("G2B_SERVICE_KEY", "").strip()),
    )


def _allowed_hosts(config: RemoteConfig, env: Mapping[str, str]) -> list[str]:
    hosts = {urlsplit(config.public_url).netloc}
    for name in ("RAILWAY_PUBLIC_DOMAIN", "VERCEL_URL", "VERCEL_PROJECT_PRODUCTION_URL", "VERCEL_BRANCH_URL"):
        if env.get(name):
            hosts.add(env[name])
    hosts.update(h.strip() for h in env.get("G2B_ALLOWED_HOSTS", "").split(",") if h.strip())
    return sorted(hosts | {f"{h}:*" for h in hosts})


class RestartableApp:
    """ASGI wrapper that runs the MCP session manager inside the serving event loop.

    FastMCP's stateless HTTP transport needs ``session_manager.run()`` to be active, which
    normally happens in the ASGI lifespan. Serverless adapters do not always send lifespan
    events (or may use a new event loop), so the manager is started lazily on first use and the
    whole FastMCP app is rebuilt if the loop it was started in has gone away.
    """

    def __init__(self, factory: Callable[[], tuple[Any, Any]]) -> None:
        self._factory = factory
        self._app: Any = None
        self._manager: Any = None
        self._loop: asyncio.AbstractEventLoop | None = None
        self._task: asyncio.Task[None] | None = None
        self._stop: asyncio.Event | None = None
        self._lock: asyncio.Lock | None = None
        self._error: BaseException | None = None

    def _alive(self, loop: asyncio.AbstractEventLoop) -> bool:
        return self._loop is loop and self._task is not None and not self._task.done()

    async def _ensure_started(self) -> None:
        loop = asyncio.get_running_loop()
        if self._alive(loop):
            return
        if self._lock is None or self._loop is not loop:
            self._lock = asyncio.Lock()
        async with self._lock:
            if self._alive(loop):
                return
            self._app, self._manager = self._factory()
            self._loop = loop
            self._error = None
            self._stop = asyncio.Event()
            ready = asyncio.Event()
            self._task = loop.create_task(self._run(ready))
            await ready.wait()
            if self._error is not None:
                raise self._error

    async def _run(self, ready: asyncio.Event) -> None:
        assert self._stop is not None
        try:
            async with self._manager.run():
                ready.set()
                await self._stop.wait()
        except BaseException as exc:  # reported to the request that triggered the start
            self._error = exc
            ready.set()
            if not isinstance(exc, asyncio.CancelledError):
                logger.exception("MCP session manager stopped")

    async def __call__(self, scope: Any, receive: Any, send: Any) -> None:
        if scope["type"] == "lifespan":
            while True:
                message = await receive()
                if message["type"] == "lifespan.startup":
                    try:
                        await self._ensure_started()
                    except BaseException as exc:
                        await send({"type": "lifespan.startup.failed", "message": str(exc)})
                        return
                    await send({"type": "lifespan.startup.complete"})
                elif message["type"] == "lifespan.shutdown":
                    if self._stop is not None:
                        self._stop.set()
                    await send({"type": "lifespan.shutdown.complete"})
                    return
        await self._ensure_started()
        await self._app(scope, receive, send)


def create_remote_app(env: Mapping[str, str] | None = None) -> RestartableApp:
    env = os.environ if env is None else env
    config = load_config(env)
    server.LIVE_FETCH_TIMEOUT_SECONDS = config.fetch_timeout
    server.LIVE_FETCH_RETRY_DELAYS = tuple(1.0 for _ in range(config.fetch_retries))
    if config.live_enabled:
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
    elif not os.environ.get("G2B_ENABLE_LIVE_FETCH"):
        logger.warning("G2B_SERVICE_KEY is not set: live lookups are disabled, catalog tools only")

    provider = G2BOAuthProvider(config.auth)
    backend = backend_from_env(env)
    limiter = Limiter(config.limits, backend)
    if backend.name == "memory":
        logger.warning(
            "no Upstash Redis configured: request limits are kept in memory per process (lost on restart, not shared between instances). "
            "Set UPSTASH_REDIS_REST_URL/TOKEN to enforce the daily and monthly caps."
        )
    settings = AuthSettings(
        issuer_url=AnyHttpUrl(config.public_url),
        resource_server_url=AnyHttpUrl(f"{config.public_url}/mcp"),
        service_documentation_url=None,
        client_registration_options=ClientRegistrationOptions(enabled=True, valid_scopes=[SCOPE], default_scopes=[SCOPE]),
        revocation_options=RevocationOptions(enabled=True),
        required_scopes=[SCOPE],
        validate_token_resource=False,
    )
    security = TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=_allowed_hosts(config, env),
        allowed_origins=["https://claude.ai", "https://claude.com", config.public_url],
    )
    login = LoginPage(provider, limiter)

    async def healthz(_: Request) -> JSONResponse:
        return JSONResponse(
            {
                "status": "ok",
                "live_lookups": config.live_enabled,
                "limit_store": backend.name,
                "limit_store_degraded": limiter.degraded,
            },
            headers={"Cache-Control": "no-store"},
        )

    def build() -> tuple[Any, Any]:
        mcp = server.create_mcp_server(
            host="0.0.0.0",
            port=8000,
            stateless_http=True,
            auth_server_provider=provider,
            auth=settings,
            transport_security=security,
            tool_wrapper=make_tool_wrapper(limiter),
        )
        mcp.custom_route("/login", methods=["GET", "POST"])(login.handle)
        mcp.custom_route("/healthz", methods=["GET"])(healthz)
        app = mcp.streamable_http_app()
        return app, mcp.session_manager

    return RestartableApp(build)


def main() -> int:  # pragma: no cover - manual local run
    import uvicorn

    logging.basicConfig(level=logging.INFO)
    uvicorn.run(create_remote_app(), host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "8000")))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
