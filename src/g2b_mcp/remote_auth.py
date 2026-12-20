"""OAuth 2.1 authorization server for claude.ai custom connectors, without any database.

claude.ai connects to a remote MCP server with OAuth: it discovers the endpoints from
``/.well-known/*``, registers itself (RFC 7591 dynamic client registration), sends the user
to ``/authorize`` with PKCE, and exchanges the returned code at ``/token``. A serverless
deployment has no place to keep clients, codes or tokens, so everything is a signed, expiring
token (HMAC-SHA256 over a JSON payload, keyed by ``G2B_AUTH_SECRET``):

- client_id: any well-formed id. Clients are public (PKCE, no secret) and only the redirect URIs
  on the allowlist (claude.ai's callbacks) are accepted, so registration needs no storage.
- login: ``/authorize`` redirects to ``/login`` where the user types an access code that the
  operator issued (``G2B_ACCESS_CODES``, one per person). The code identifies the user.
- authorization code (5 min), access token (1 h) and refresh token (30 d) are signed tokens.

Revocation: remove a person from ``G2B_ACCESS_CODES`` (their tokens stop working at once), or
change ``G2B_AUTH_EPOCH`` to invalidate every token. Codes are not single-use without a store,
which PKCE makes acceptable for an internal pilot.
"""

import base64
import hashlib
import hmac
import html
import json
import re
import time
from dataclasses import dataclass, field
from typing import Any, Mapping
from urllib.parse import parse_qs

from mcp.server.auth.provider import (
    AccessToken,
    AuthorizationCode,
    AuthorizationParams,
    RefreshToken,
    RegistrationError,
    TokenError,
    construct_redirect_uri,
)
from mcp.shared.auth import OAuthClientInformationFull, OAuthToken
from pydantic import AnyUrl
from starlette.requests import Request
from starlette.responses import HTMLResponse, Response

from g2b_mcp.remote_limits import Limiter

SCOPE = "g2b:read"
CLAUDE_REDIRECT_URIS = (
    "https://claude.ai/api/mcp/auth_callback",
    "https://claude.com/api/mcp/auth_callback",
)
_CLIENT_ID = re.compile(r"^[A-Za-z0-9._~-]{8,128}$")
_USER_NAME = re.compile(r"^[A-Za-z0-9._-]{1,40}$")
MIN_SECRET_LENGTH = 32
MIN_CODE_LENGTH = 12


class ConfigError(ValueError):
    """The hosted deployment is misconfigured; the message says what to fix."""


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _unb64(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


class Signer:
    """Compact signed tokens: ``base64url(payload).base64url(hmac)``. The type is part of the MAC."""

    def __init__(self, secret: str, epoch: str = "1") -> None:
        if len(secret) < MIN_SECRET_LENGTH:
            raise ConfigError(f"G2B_AUTH_SECRET must be at least {MIN_SECRET_LENGTH} characters")
        self._key = secret.encode("utf-8")
        self.epoch = epoch

    def _mac(self, typ: str, body: str) -> str:
        return _b64(hmac.new(self._key, f"{typ}.{body}".encode("ascii"), hashlib.sha256).digest())

    def sign(self, typ: str, payload: dict[str, Any], ttl: int, now: float | None = None) -> str:
        now = time.time() if now is None else now
        data = {**payload, "exp": int(now) + ttl, "ep": self.epoch}
        body = _b64(json.dumps(data, separators=(",", ":"), sort_keys=True).encode("utf-8"))
        return f"{body}.{self._mac(typ, body)}"

    def verify(self, token: str, typ: str, now: float | None = None) -> dict[str, Any] | None:
        if not isinstance(token, str) or token.count(".") != 1 or len(token) > 4096:
            return None
        body, mac = token.split(".")
        if not hmac.compare_digest(mac, self._mac(typ, body)):
            return None
        try:
            data = json.loads(_unb64(body))
        except (ValueError, UnicodeDecodeError):
            return None
        if not isinstance(data, dict) or data.get("ep") != self.epoch:
            return None
        if int(data.get("exp", 0)) <= (time.time() if now is None else now):
            return None
        return data


@dataclass(frozen=True)
class AuthConfig:
    secret: str
    users: Mapping[str, str]  # name -> access code
    public_url: str
    redirect_uris: tuple[str, ...] = CLAUDE_REDIRECT_URIS
    epoch: str = "1"
    access_ttl: int = 3600
    refresh_ttl: int = 30 * 86400
    codes: Mapping[str, str] = field(init=False)  # access code -> name

    def __post_init__(self) -> None:
        object.__setattr__(self, "codes", {code: name for name, code in self.users.items()})


def parse_access_codes(raw: str) -> dict[str, str]:
    """Parse ``name:code,name:code`` (also newline separated) into {name: code}."""
    users: dict[str, str] = {}
    for entry in re.split(r"[,\n]", raw or ""):
        entry = entry.strip()
        if not entry:
            continue
        name, sep, code = entry.partition(":")
        name, code = name.strip(), code.strip()
        if not sep or not _USER_NAME.match(name):
            raise ConfigError("G2B_ACCESS_CODES entries must look like name:code (name: letters, digits, . _ -)")
        if len(code) < MIN_CODE_LENGTH:
            raise ConfigError(f"access code for '{name}' is shorter than {MIN_CODE_LENGTH} characters")
        if name in users:
            raise ConfigError(f"duplicate user '{name}' in G2B_ACCESS_CODES")
        users[name] = code
    if len(set(users.values())) != len(users):
        raise ConfigError("access codes in G2B_ACCESS_CODES must be unique")
    if not users:
        raise ConfigError("G2B_ACCESS_CODES is empty: add at least one name:code pair")
    return users


class G2BOAuthProvider:
    """Implements the MCP SDK's OAuthAuthorizationServerProvider protocol statelessly."""

    def __init__(self, config: AuthConfig) -> None:
        self.config = config
        self.signer = Signer(config.secret, config.epoch)

    # --- clients -------------------------------------------------------------------------
    def _client(self, client_id: str) -> OAuthClientInformationFull:
        return OAuthClientInformationFull(
            client_id=client_id,
            client_secret=None,
            redirect_uris=[AnyUrl(u) for u in self.config.redirect_uris],
            token_endpoint_auth_method="none",
            grant_types=["authorization_code", "refresh_token"],
            response_types=["code"],
            scope=SCOPE,
            client_name="Claude",
        )

    async def get_client(self, client_id: str) -> OAuthClientInformationFull | None:
        return self._client(client_id) if _CLIENT_ID.match(client_id or "") else None

    async def register_client(self, client_info: OAuthClientInformationFull) -> None:
        allowed = set(self.config.redirect_uris)
        requested = [str(u) for u in (client_info.redirect_uris or [])]
        if not requested or any(u not in allowed for u in requested):
            raise RegistrationError(
                error="invalid_redirect_uri",
                error_description="redirect_uris must be claude.ai's MCP callback URLs",
            )
        client_info.token_endpoint_auth_method = "none"
        client_info.client_secret = None

    # --- authorization -------------------------------------------------------------------
    async def authorize(self, client: OAuthClientInformationFull, params: AuthorizationParams) -> str:
        ticket = self.signer.sign(
            "ticket",
            {
                "cid": client.client_id,
                "ru": str(params.redirect_uri),
                "rue": params.redirect_uri_provided_explicitly,
                "cc": params.code_challenge,
                "st": params.state,
                "sc": params.scopes or [SCOPE],
                "rs": params.resource,
            },
            ttl=600,
        )
        return f"{self.config.public_url}/login?t={ticket}"

    def user_for_code(self, code: str) -> str | None:
        """Constant-time lookup of the user an access code belongs to."""
        found: str | None = None
        for known, name in self.config.codes.items():
            if hmac.compare_digest(known.encode("utf-8"), code.encode("utf-8")):
                found = name
        return found

    def issue_authorization_code(self, ticket: dict[str, Any], user: str) -> str:
        payload = {k: ticket[k] for k in ("cid", "ru", "rue", "cc", "sc", "rs")}
        payload["sub"] = user
        return self.signer.sign("code", payload, ttl=300)

    async def load_authorization_code(
        self, client: OAuthClientInformationFull, authorization_code: str
    ) -> AuthorizationCode | None:
        data = self.signer.verify(authorization_code, "code")
        client_id = client.client_id or ""
        if not data or data.get("cid") != client_id or data.get("sub") not in self.config.users:
            return None
        return AuthorizationCode(
            code=authorization_code,
            scopes=list(data["sc"]),
            expires_at=float(data["exp"]),
            client_id=client_id,
            code_challenge=data["cc"],
            redirect_uri=AnyUrl(data["ru"]),
            redirect_uri_provided_explicitly=bool(data["rue"]),
            resource=data.get("rs"),
            subject=data["sub"],
        )

    def _tokens(self, client_id: str, user: str, scopes: list[str], resource: str | None) -> OAuthToken:
        base = {"cid": client_id, "sub": user, "sc": scopes, "rs": resource}
        return OAuthToken(
            access_token=self.signer.sign("access", base, ttl=self.config.access_ttl),
            token_type="Bearer",
            expires_in=self.config.access_ttl,
            scope=" ".join(scopes),
            refresh_token=self.signer.sign("refresh", base, ttl=self.config.refresh_ttl),
        )

    async def exchange_authorization_code(
        self, client: OAuthClientInformationFull, authorization_code: AuthorizationCode
    ) -> OAuthToken:
        if not authorization_code.subject:
            raise TokenError(error="invalid_grant", error_description="authorization code has no user")
        return self._tokens(client.client_id or "", authorization_code.subject, authorization_code.scopes, authorization_code.resource)

    # --- refresh -------------------------------------------------------------------------
    async def load_refresh_token(self, client: OAuthClientInformationFull, refresh_token: str) -> RefreshToken | None:
        data = self.signer.verify(refresh_token, "refresh")
        client_id = client.client_id or ""
        if not data or data.get("cid") != client_id or data.get("sub") not in self.config.users:
            return None
        raw = refresh_token
        return RefreshToken(
            token=raw,
            client_id=client_id,
            scopes=list(data["sc"]),
            expires_at=int(data["exp"]),
            resource=data.get("rs"),
            subject=data["sub"],
        )

    async def exchange_refresh_token(
        self, client: OAuthClientInformationFull, refresh_token: RefreshToken, scopes: list[str]
    ) -> OAuthToken:
        if not refresh_token.subject:
            raise TokenError(error="invalid_grant", error_description="refresh token has no user")
        return self._tokens(client.client_id or "", refresh_token.subject, scopes or refresh_token.scopes, refresh_token.resource)

    # --- access --------------------------------------------------------------------------
    async def load_access_token(self, token: str) -> AccessToken | None:
        data = self.signer.verify(token, "access")
        if not data or data.get("sub") not in self.config.users:
            return None
        return AccessToken(
            token=token,
            client_id=data["cid"],
            scopes=list(data["sc"]),
            expires_at=int(data["exp"]),
            resource=data.get("rs"),
            subject=data["sub"],
        )

    async def revoke_token(self, token: Any) -> None:
        """Stateless tokens cannot be revoked one by one; see the module docstring."""
        return None


_PAGE = """<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>G2B MCP 접속</title>{head}
<style>
body{{font-family:system-ui,-apple-system,"Segoe UI","Malgun Gothic",sans-serif;background:#f4f5f7;margin:0;
display:flex;min-height:100vh;align-items:center;justify-content:center}}
main{{background:#fff;padding:28px 32px;border-radius:10px;box-shadow:0 2px 12px rgba(0,0,0,.08);width:min(92vw,380px)}}
h1{{font-size:18px;margin:0 0 6px}} p{{color:#555;font-size:14px;line-height:1.5;margin:6px 0 16px}}
label{{font-size:13px;color:#333}} input[type=password]{{width:100%;box-sizing:border-box;padding:10px;margin:6px 0 14px;
font-size:15px;border:1px solid #bbb;border-radius:6px}}
button{{width:100%;padding:10px;font-size:15px;border:0;border-radius:6px;background:#1f5eff;color:#fff;cursor:pointer}}
.err{{color:#b00020;font-size:13px;margin:0 0 10px}}
</style></head><body><main>
<h1>G2B MCP 접속</h1>
<p>{intro}</p>
{message}
{form}
</main></body></html>"""

_INTRO = "조달청 OpenAPI 도우미에 Claude를 연결합니다. 담당자에게 받은 접속 코드를 입력하세요."

_SECURITY_HEADERS = {
    "Cache-Control": "no-store",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Content-Security-Policy": "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'",
}


def _page(status: int, message: str = "", form: str = "", head: str = "", intro: str = _INTRO) -> HTMLResponse:
    content = _PAGE.format(message=message, form=form, head=head, intro=intro)
    return HTMLResponse(content, status_code=status, headers=_SECURITY_HEADERS)


def _continue_page(target: str) -> HTMLResponse:
    """Send the browser on to ``target`` after a successful login.

    This must not be a 3xx answer to the form post: browsers apply ``form-action 'self'`` to every
    redirect that follows a form submission, so they silently block the hop to claude.ai and the
    login page appears to do nothing. A meta refresh is an ordinary navigation and is allowed.
    """
    url = html.escape(target, quote=True)
    return _page(
        200,
        form=f'<p><a href="{url}">자동으로 이동하지 않으면 여기를 누르세요.</a></p>',
        head=f'<meta http-equiv="refresh" content="0;url={url}">',
        intro="확인되었습니다. Claude로 돌아갑니다.",
    )


def _client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


class LoginPage:
    """The ``/login`` endpoint (GET shows the form, POST checks the access code)."""

    def __init__(self, provider: G2BOAuthProvider, limiter: Limiter) -> None:
        self.provider = provider
        self.limiter = limiter

    @staticmethod
    def _form(ticket: str) -> str:
        return (
            '<form method="post" action="/login">'
            f'<input type="hidden" name="t" value="{html.escape(ticket, quote=True)}">'
            '<label for="code">접속 코드</label>'
            '<input id="code" name="code" type="password" autocomplete="off" autofocus required maxlength="200">'
            "<button type=\"submit\">연결</button></form>"
        )

    async def handle(self, request: Request) -> Response:
        expired = '<p class="err">연결 요청이 만료되었거나 올바르지 않습니다. Claude에서 커넥터 연결을 다시 시작하세요.</p>'
        if request.method == "GET":
            ticket = request.query_params.get("t", "")
            if not self.provider.signer.verify(ticket, "ticket"):
                return _page(400, expired)
            return _page(200, form=self._form(ticket))

        raw = await request.body()
        if len(raw) > 8192:
            return _page(413, '<p class="err">요청이 너무 큽니다.</p>')
        fields = parse_qs(raw.decode("utf-8", errors="replace"), keep_blank_values=True)
        ticket = (fields.get("t") or [""])[0]
        code = (fields.get("code") or [""])[0].strip()
        data = self.provider.signer.verify(ticket, "ticket")
        if not data:
            return _page(400, expired)
        if not self.limiter.login_attempt(_client_ip(request)):
            return _page(429, '<p class="err">시도 횟수가 너무 많습니다. 잠시 후 다시 시도하세요.</p>', self._form(ticket))
        user = self.provider.user_for_code(code) if code else None
        if user is None:
            return _page(401, '<p class="err">접속 코드가 올바르지 않습니다.</p>', self._form(ticket))
        authorization_code = self.provider.issue_authorization_code(data, user)
        target = construct_redirect_uri(data["ru"], code=authorization_code, state=data.get("st"))
        return _continue_page(target)
