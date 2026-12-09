"""Request limits for the hosted (remote) deployment.

The hosted server runs on Vercel's free Hobby plan with one shared G2B key. Two things must
not be exhausted: the plan's monthly allowances (Active CPU 4h, Provisioned Memory 360 GB-hrs,
1M invocations; going over can pause the project for ~30 days) and the shared key's quota.

Every tool call is charged in *units* (catalog tools 1, live lookups 2, a market scan 6) against
four counters: per user per minute, per user per day, global per day, global per month. The
monthly default (30,000 units = at most 15,000 live lookups) is sized on Provisioned Memory, the
tightest allowance: 15,000 lookups x 31 s worst case (two 15 s attempts) x 2 GB = 258 GB-hrs of
the 360 included. CPU is not the constraint (about 7 ms per call). See docs/deploy-vercel.md. Counters live in Upstash Redis when configured
(shared across serverless instances) and fall back to per-instance memory otherwise.

Local stdio use is never limited: the wrapper only applies to authenticated HTTP requests.
"""

import calendar
import datetime as dt
import functools
import json
import logging
import os
import re
import threading
import time
import urllib.request
from dataclasses import dataclass
from typing import Any, Callable, Mapping

import anyio
from mcp.server.auth.middleware.auth_context import get_access_token

from g2b_mcp import server

logger = logging.getLogger("g2b_mcp.remote")

LIVE_TOOLS = {
    "g2b_call_operation_summary",
    "g2b_search_bid_notices",
    "g2b_search_successful_bids",
    "g2b_search_contracts",
}
LIVE_UNITS = 2
MARKET_SCAN_UNITS = 6
CATALOG_UNITS = 1
_USER_ID = re.compile(r"[^A-Za-z0-9._-]")


def _env_int(env: Mapping[str, str], name: str, default: int) -> int:
    raw = str(env.get(name, "")).strip()
    if not raw:
        return default
    try:
        value = int(raw)
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer, got {raw!r}") from exc
    if value < 0:
        raise ValueError(f"{name} must not be negative")
    return value


@dataclass(frozen=True)
class LimitConfig:
    """Unit budgets. A value of 0 disables that counter."""

    user_per_minute: int = 20
    user_per_day: int = 200
    global_per_day: int = 1500
    global_per_month: int = 30000
    login_attempts_per_window: int = 10
    login_window_seconds: int = 600
    max_concurrent_live: int = 8

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> "LimitConfig":
        env = os.environ if env is None else env
        d = cls()
        return cls(
            user_per_minute=_env_int(env, "G2B_LIMIT_USER_PER_MINUTE", d.user_per_minute),
            user_per_day=_env_int(env, "G2B_LIMIT_USER_PER_DAY", d.user_per_day),
            global_per_day=_env_int(env, "G2B_LIMIT_GLOBAL_PER_DAY", d.global_per_day),
            global_per_month=_env_int(env, "G2B_LIMIT_GLOBAL_PER_MONTH", d.global_per_month),
            login_attempts_per_window=_env_int(env, "G2B_LIMIT_LOGIN_ATTEMPTS", d.login_attempts_per_window),
            login_window_seconds=_env_int(env, "G2B_LIMIT_LOGIN_WINDOW_SECONDS", d.login_window_seconds),
            max_concurrent_live=max(1, _env_int(env, "G2B_LIMIT_MAX_CONCURRENT_LIVE", d.max_concurrent_live)),
        )


class BackendError(Exception):
    """The counter store could not be reached."""


class MemoryBackend:
    """Per-process counters. Good enough for local runs and as an outage fallback."""

    name = "memory"

    def __init__(self) -> None:
        self._data: dict[str, tuple[int, float]] = {}
        self._lock = threading.Lock()

    def incr(self, key: str, amount: int, ttl: int) -> int:
        now = time.time()
        with self._lock:
            count, expires = self._data.get(key, (0, 0.0))
            if expires <= now:
                count, expires = 0, now + ttl
            count += amount
            self._data[key] = (count, expires)
            if len(self._data) > 5000:
                self._data = {k: v for k, v in self._data.items() if v[1] > now}
            return count


class UpstashBackend:
    """Upstash Redis over its REST API (free tier via the Vercel Marketplace)."""

    name = "upstash"

    def __init__(self, url: str, token: str, timeout: float = 3.0) -> None:
        self._url = url.rstrip("/")
        self._token = token
        self._timeout = timeout

    def incr(self, key: str, amount: int, ttl: int) -> int:
        body = json.dumps([["INCRBY", key, amount], ["EXPIRE", key, ttl]]).encode()
        request = urllib.request.Request(
            self._url + "/pipeline",
            data=body,
            method="POST",
            headers={"Authorization": f"Bearer {self._token}", "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(request, timeout=self._timeout) as response:
                results = json.loads(response.read().decode("utf-8"))
            first = results[0]
            if "error" in first:
                raise BackendError(f"redis error: {first['error']}")
            return int(first["result"])
        except BackendError:
            raise
        except Exception as exc:  # network, JSON or shape problems
            raise BackendError(f"{type(exc).__name__}: {exc}") from exc


def backend_from_env(env: Mapping[str, str] | None = None) -> MemoryBackend | UpstashBackend:
    env = os.environ if env is None else env
    url = env.get("UPSTASH_REDIS_REST_URL") or env.get("KV_REST_API_URL") or ""
    token = env.get("UPSTASH_REDIS_REST_TOKEN") or env.get("KV_REST_API_TOKEN") or ""
    if url and token:
        return UpstashBackend(url, token)
    return MemoryBackend()


@dataclass(frozen=True)
class Denial:
    scope: str
    limit: int
    retry_after_seconds: int

    def payload(self) -> dict[str, Any]:
        labels = {
            "user_minute": "분당 사용 한도",
            "user_day": "일일 사용 한도(사용자별)",
            "global_day": "일일 전체 사용 한도",
            "global_month": "월 전체 사용 한도",
        }
        return {
            "marker": "[FAILED] RATE_LIMITED",
            "error": {
                "code": "RATE_LIMITED",
                "scope": self.scope,
                "limit_units": self.limit,
                "retry_after_seconds": self.retry_after_seconds,
                "message": f"{labels.get(self.scope, self.scope)}({self.limit} units)를 넘었습니다. "
                f"약 {self.retry_after_seconds}초 후에 다시 시도하세요. "
                "시범 운영 서버의 무료 플랜 한도를 지키기 위한 제한입니다.",
            },
            "privacy": {"no_credentials": True, "key_exposed": False, "no_raw_rows": True},
        }


def _seconds_until_next_minute(now: dt.datetime) -> int:
    return 60 - now.second


def _seconds_until_next_day(now: dt.datetime) -> int:
    return int((dt.datetime(now.year, now.month, now.day, tzinfo=dt.timezone.utc) + dt.timedelta(days=1) - now).total_seconds())


def _seconds_until_next_month(now: dt.datetime) -> int:
    days = calendar.monthrange(now.year, now.month)[1]
    end = dt.datetime(now.year, now.month, days, tzinfo=dt.timezone.utc) + dt.timedelta(days=1)
    return int((end - now).total_seconds())


class Limiter:
    """Charges units against the user and global counters. Windows are UTC."""

    def __init__(self, config: LimitConfig, backend: MemoryBackend | UpstashBackend | None = None) -> None:
        self.config = config
        self.backend = backend or MemoryBackend()
        self._fallback = MemoryBackend()
        self.degraded = False

    def _incr(self, key: str, amount: int, ttl: int) -> int:
        if self.backend.name == "memory":
            return self.backend.incr(key, amount, ttl)
        try:
            count = self.backend.incr(key, amount, ttl)
            self.degraded = False
            return count
        except BackendError as exc:
            if not self.degraded:
                logger.error("limit store unavailable, using per-instance counters: %s", exc)
            self.degraded = True
            return self._fallback.incr(key, amount, ttl)

    def consume(self, user: str, units: int, now: dt.datetime | None = None) -> Denial | None:
        """Charge ``units`` and return a Denial if any counter is over its limit."""
        now = now or dt.datetime.now(dt.timezone.utc)
        uid = _USER_ID.sub("_", user)[:60] or "unknown"
        cfg = self.config
        checks = (
            ("user_minute", f"g2b:rl:u:{uid}:m:{now:%Y%m%d%H%M}", 120, cfg.user_per_minute, _seconds_until_next_minute(now)),
            ("user_day", f"g2b:rl:u:{uid}:d:{now:%Y%m%d}", 2 * 86400, cfg.user_per_day, _seconds_until_next_day(now)),
            ("global_day", f"g2b:rl:g:d:{now:%Y%m%d}", 2 * 86400, cfg.global_per_day, _seconds_until_next_day(now)),
            ("global_month", f"g2b:rl:g:M:{now:%Y%m}", 40 * 86400, cfg.global_per_month, _seconds_until_next_month(now)),
        )
        for scope, key, ttl, limit, retry_after in checks:
            if limit <= 0:
                continue
            if self._incr(key, units, ttl) > limit:
                return Denial(scope=scope, limit=limit, retry_after_seconds=max(1, retry_after))
        return None

    def login_attempt(self, ip: str, now: dt.datetime | None = None) -> bool:
        """Count a login attempt from ``ip``. Returns False when the IP is over its allowance."""
        cfg = self.config
        if cfg.login_attempts_per_window <= 0:
            return True
        now = now or dt.datetime.now(dt.timezone.utc)
        window = int(now.timestamp()) // max(1, cfg.login_window_seconds)
        safe_ip = re.sub(r"[^0-9a-fA-F:.]", "_", ip)[:45] or "unknown"
        count = self._incr(f"g2b:rl:login:{safe_ip}:{window}", 1, cfg.login_window_seconds * 2)
        return count <= cfg.login_attempts_per_window


def tool_units(name: str, arguments: Mapping[str, Any]) -> int:
    if name == "g2b_procurement_research":
        task = server._normalize_research_task(str(arguments.get("task", "")))
        if task == "market_scan":
            return MARKET_SCAN_UNITS
        return LIVE_UNITS if task else CATALOG_UNITS
    if name in LIVE_TOOLS:
        return LIVE_UNITS
    return CATALOG_UNITS


def make_tool_wrapper(limiter: Limiter) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Wrap tool functions: authenticate, charge units, then run them off the event loop.

    The wrapped function is async. FastMCP would otherwise call the synchronous tool inline and a
    20-second upstream call would block every other request served by the same instance.
    """
    live_slots = anyio.Semaphore(limiter.config.max_concurrent_live)

    def wrap(func: Callable[..., Any]) -> Callable[..., Any]:
        name = func.__name__

        @functools.wraps(func)
        async def limited(**kwargs: Any) -> Any:
            token = get_access_token()
            if token is None:
                # The HTTP layer requires a token; reaching a tool without one is a wiring bug.
                return {
                    "marker": "[FAILED] AUTH_REQUIRED",
                    "error": {"code": "AUTH_REQUIRED", "message": "Authentication is required."},
                }
            user = token.subject or token.client_id
            units = tool_units(name, kwargs)
            denial = await anyio.to_thread.run_sync(limiter.consume, user, units)
            if denial is not None:
                logger.info("tool=%s user=%s units=%s denied=%s", name, user, units, denial.scope)
                return denial.payload()
            logger.info("tool=%s user=%s units=%s", name, user, units)
            call = functools.partial(func, **kwargs)
            if name in LIVE_TOOLS or name == "g2b_procurement_research":
                async with live_slots:
                    return await anyio.to_thread.run_sync(call)
            return await anyio.to_thread.run_sync(call)

        return limited

    return wrap
