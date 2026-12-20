"""Hosted deployment: OAuth for claude.ai, shared key, request limits (no network)."""

import base64
import datetime as dt
import hashlib
import html
import json
import os
import re
import sys
import time
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

try:
    from starlette.testclient import TestClient

    from g2b_mcp import remote, remote_auth, remote_limits, server
except Exception:  # pragma: no cover - optional MCP dependency missing
    TestClient = None

PUBLIC_URL = "https://g2b.example.test"
CALLBACK = "https://claude.ai/api/mcp/auth_callback"
SHARED_KEY = "SHAREDKEY-ABCDEFGHIJ"
ENV = {
    "G2B_PUBLIC_URL": PUBLIC_URL,
    "G2B_AUTH_SECRET": "s" * 40,
    "G2B_ACCESS_CODES": "alice:alice-access-code-1,bob:bob-access-code-22",
    "G2B_SERVICE_KEY": SHARED_KEY,
    "G2B_ARTIFACT_DIR": str(ROOT / "artifacts"),
}
MCP_HEADERS = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json"}


def pkce():
    verifier = base64.urlsafe_b64encode(os.urandom(32)).rstrip(b"=").decode()
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    return verifier, challenge


def rpc(client, token, method, params=None, rid=1):
    headers = dict(MCP_HEADERS)
    if token:
        headers["Authorization"] = f"Bearer {token}"
    body = {"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}}
    return client.post("/mcp", headers=headers, content=json.dumps(body))


def tool_result(response):
    payload = response.json()["result"]
    if payload.get("structuredContent"):
        return payload["structuredContent"]
    return json.loads(payload["content"][0]["text"])


@unittest.skipIf(TestClient is None, "mcp / starlette not installed")
class RemoteTests(unittest.TestCase):
    def setUp(self):
        # In a real deployment the app reads os.environ; the shared key must be there too.
        patcher = patch.dict(os.environ, {"G2B_ARTIFACT_DIR": ENV["G2B_ARTIFACT_DIR"], "G2B_SERVICE_KEY": SHARED_KEY}, clear=False)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.env_patch = patch.dict(os.environ, {"G2B_ENABLE_LIVE_FETCH": ""}, clear=False)
        self.env_patch.start()
        self.addCleanup(self.env_patch.stop)
        saved = (server.LIVE_FETCH_TIMEOUT_SECONDS, server.LIVE_FETCH_RETRY_DELAYS)
        self.addCleanup(lambda: (setattr(server, "LIVE_FETCH_TIMEOUT_SECONDS", saved[0]), setattr(server, "LIVE_FETCH_RETRY_DELAYS", saved[1])))

    def client(self, **overrides):
        env = {**ENV, **overrides}
        app = remote.create_remote_app(env)
        return TestClient(app, base_url=PUBLIC_URL, follow_redirects=False)

    def login(self, client, code="alice-access-code-1", scope=None):
        """Run the full authorization-code + PKCE flow and return the token response JSON."""
        registered = client.post("/register", json={"redirect_uris": [CALLBACK], "client_name": "Claude", "token_endpoint_auth_method": "none", "grant_types": ["authorization_code", "refresh_token"], "response_types": ["code"]})
        self.assertEqual(registered.status_code, 201, registered.text)
        client_id = registered.json()["client_id"]
        verifier, challenge = pkce()
        query = {"response_type": "code", "client_id": client_id, "redirect_uri": CALLBACK, "code_challenge": challenge, "code_challenge_method": "S256", "state": "st-123", "resource": f"{PUBLIC_URL}/mcp"}
        if scope:
            query["scope"] = scope
        authorize = client.get("/authorize", params=query)
        self.assertEqual(authorize.status_code, 302, authorize.text)
        login_url = authorize.headers["location"]
        self.assertTrue(login_url.startswith(f"{PUBLIC_URL}/login?t="))
        ticket = parse_qs(urlsplit(login_url).query)["t"][0]
        self.assertEqual(client.get("/login", params={"t": ticket}).status_code, 200)
        wrong = client.post("/login", data={"t": ticket, "code": "not-a-valid-code"})
        self.assertEqual(wrong.status_code, 401)
        done = client.post("/login", data={"t": ticket, "code": code})
        # Not a 3xx: form-action 'self' makes browsers block cross-origin redirects after a form post.
        self.assertEqual(done.status_code, 200, done.text)
        self.assertNotIn("location", done.headers)
        self.assertIn("form-action 'self'", done.headers["content-security-policy"])
        self.assertEqual(done.headers["cache-control"], "no-store")
        refresh = re.search(r'<meta http-equiv="refresh" content="0;url=([^"]+)">', done.text)
        self.assertIsNotNone(refresh, done.text)
        target = urlsplit(html.unescape(refresh.group(1)))
        self.assertEqual(f"{target.scheme}://{target.netloc}{target.path}", CALLBACK)
        returned = parse_qs(target.query)
        self.assertEqual(returned["state"], ["st-123"])
        token = client.post("/token", data={"grant_type": "authorization_code", "code": returned["code"][0], "redirect_uri": CALLBACK, "client_id": client_id, "code_verifier": verifier})
        self.assertEqual(token.status_code, 200, token.text)
        return {**token.json(), "client_id": client_id}

    # --- discovery and access control --------------------------------------------------
    def test_unauthenticated_mcp_request_is_challenged_with_resource_metadata(self):
        with self.client() as client:
            response = rpc(client, None, "tools/list")
            self.assertEqual(response.status_code, 401)
            self.assertIn("resource_metadata", response.headers["www-authenticate"])
            metadata = client.get("/.well-known/oauth-protected-resource/mcp").json()
            self.assertEqual(metadata["resource"].rstrip("/"), f"{PUBLIC_URL}/mcp")
            self.assertIn(PUBLIC_URL, [u.rstrip("/") for u in metadata["authorization_servers"]])
            discovery = client.get("/.well-known/oauth-authorization-server").json()
            for key in ("authorization_endpoint", "token_endpoint", "registration_endpoint"):
                self.assertTrue(discovery[key].startswith(PUBLIC_URL), key)
            self.assertIn("S256", discovery["code_challenge_methods_supported"])
            health = client.get("/healthz").json()
            self.assertEqual(health["status"], "ok")
            self.assertTrue(health["live_lookups"])
            self.assertNotIn(SHARED_KEY, json.dumps(health))

    def test_registration_only_accepts_claude_callbacks(self):
        with self.client() as client:
            bad = client.post("/register", json={"redirect_uris": ["https://evil.example/cb"], "grant_types": ["authorization_code", "refresh_token"], "response_types": ["code"]})
            self.assertEqual(bad.status_code, 400)
            self.assertEqual(bad.json()["error"], "invalid_redirect_uri")
            both = client.post("/register", json={"redirect_uris": [CALLBACK, "https://claude.com/api/mcp/auth_callback"], "grant_types": ["authorization_code", "refresh_token"], "response_types": ["code"]})
            self.assertEqual(both.status_code, 201)
            self.assertNotIn("client_secret", {k for k, v in both.json().items() if v})

    def test_authorize_rejects_unregistered_redirect_uri(self):
        with self.client() as client:
            _, challenge = pkce()
            response = client.get("/authorize", params={"response_type": "code", "client_id": "abcdefgh12345678", "redirect_uri": "https://evil.example/cb", "code_challenge": challenge, "code_challenge_method": "S256"})
            self.assertEqual(response.status_code, 400)
            self.assertNotIn("code=", response.headers.get("location", ""))

    def test_login_page_requires_valid_ticket(self):
        with self.client() as client:
            self.assertEqual(client.get("/login", params={"t": "garbage"}).status_code, 400)
            self.assertEqual(client.post("/login", data={"t": "garbage", "code": "alice-access-code-1"}).status_code, 400)

    # --- full flow and tool calls ------------------------------------------------------
    def test_full_oauth_flow_then_tool_call_with_shared_key_hidden(self):
        class FakeResponse:
            def __init__(self, payload):
                self.payload = json.dumps(payload).encode()

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def read(self, size=-1):
                return self.payload

        upstream = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 1, "items": [{"bidNtceNm": "Laptop purchase", "dminsttNm": "Seoul Office"}]}}}
        with self.client() as client:
            tokens = self.login(client)
            listing = tool_result(rpc(client, tokens["access_token"], "tools/call", {"name": "g2b_list_services", "arguments": {}}))
            self.assertEqual(listing["service_count"], 18)
            with patch("urllib.request.urlopen", return_value=FakeResponse(upstream)) as urlopen:
                response = rpc(client, tokens["access_token"], "tools/call", {"name": "g2b_search_bid_notices", "arguments": {"keyword": "laptop", "start_date": "20261202", "end_date": "20261208", "category": "goods", "limit": 3}})
            result = tool_result(response)
            self.assertEqual(result["result_code"], "00")
            self.assertEqual(result["sanitized_items"][0]["title"], "Laptop purchase")
            self.assertIn(SHARED_KEY, urlopen.call_args.args[0].full_url)  # the shared key is used upstream...
            self.assertNotIn(SHARED_KEY, response.text)  # ...and never returned to the caller
            self.assertNotIn(tokens["access_token"], response.text)

    def test_refresh_token_flow(self):
        with self.client() as client:
            tokens = self.login(client)
            refreshed = client.post("/token", data={"grant_type": "refresh_token", "refresh_token": tokens["refresh_token"], "client_id": tokens["client_id"]})
            self.assertEqual(refreshed.status_code, 200, refreshed.text)
            new_access = refreshed.json()["access_token"]
            self.assertEqual(rpc(client, new_access, "tools/list").status_code, 200)

    def test_tampered_expired_and_removed_user_tokens_are_rejected(self):
        with self.client() as client:
            tokens = self.login(client)
            access = tokens["access_token"]
            body, mac = access.split(".")
            forged = body + "." + ("A" if mac[0] != "A" else "B") + mac[1:]
            self.assertEqual(rpc(client, forged, "tools/list").status_code, 401)
            self.assertEqual(rpc(client, tokens["refresh_token"], "tools/list").status_code, 401)  # wrong token type
            signer = remote_auth.Signer(ENV["G2B_AUTH_SECRET"])
            expired = signer.sign("access", {"cid": "abcdefgh12345678", "sub": "alice", "sc": ["g2b:read"], "rs": None}, ttl=60, now=time.time() - 3600)
            self.assertEqual(rpc(client, expired, "tools/list").status_code, 401)
            self.assertEqual(rpc(client, access, "tools/list").status_code, 200)
        with self.client(G2B_ACCESS_CODES="bob:bob-access-code-22") as other:  # alice removed
            self.assertEqual(rpc(other, access, "tools/list").status_code, 401)
        with self.client(G2B_AUTH_EPOCH="2") as rotated:  # epoch bumped: every token invalid
            self.assertEqual(rpc(rotated, access, "tools/list").status_code, 401)

    def test_unknown_host_header_is_rejected(self):
        with self.client() as client:
            response = client.get("/healthz", headers={"Host": "attacker.example"})
            self.assertEqual(response.status_code, 200)  # custom routes are not MCP transport
            tokens = self.login(client)
            blocked = client.post("/mcp", headers={**MCP_HEADERS, "Authorization": f"Bearer {tokens['access_token']}", "Host": "attacker.example"}, content=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}))
            self.assertIn(blocked.status_code, (400, 421))

    # --- limits ------------------------------------------------------------------------
    def test_per_user_minute_limit_blocks_and_other_user_is_unaffected(self):
        with self.client(G2B_LIMIT_USER_PER_MINUTE="3") as client:
            alice = self.login(client)["access_token"]
            bob = self.login(client, code="bob-access-code-22")["access_token"]
            call = {"name": "g2b_list_services", "arguments": {}}
            first = [tool_result(rpc(client, alice, "tools/call", call, rid=i)) for i in range(3)]
            self.assertTrue(all("service_count" in r for r in first))
            denied = tool_result(rpc(client, alice, "tools/call", call, rid=9))
            self.assertEqual(denied["marker"], "[FAILED] RATE_LIMITED")
            self.assertEqual(denied["error"]["scope"], "user_minute")
            self.assertGreaterEqual(denied["error"]["retry_after_seconds"], 1)
            self.assertIn("service_count", tool_result(rpc(client, bob, "tools/call", call, rid=10)))

    def test_global_daily_cap_applies_across_users(self):
        with self.client(G2B_LIMIT_GLOBAL_PER_DAY="2") as client:
            alice = self.login(client)["access_token"]
            bob = self.login(client, code="bob-access-code-22")["access_token"]
            call = {"name": "g2b_list_services", "arguments": {}}
            tool_result(rpc(client, alice, "tools/call", call, rid=1))
            tool_result(rpc(client, bob, "tools/call", call, rid=2))
            denied = tool_result(rpc(client, alice, "tools/call", call, rid=3))
            self.assertEqual(denied["error"]["scope"], "global_day")

    def test_login_attempts_are_throttled_per_ip(self):
        with self.client(G2B_LIMIT_LOGIN_ATTEMPTS="3") as client:
            registered = client.post("/register", json={"redirect_uris": [CALLBACK], "grant_types": ["authorization_code", "refresh_token"], "response_types": ["code"]}).json()
            _, challenge = pkce()
            authorize = client.get("/authorize", params={"response_type": "code", "client_id": registered["client_id"], "redirect_uri": CALLBACK, "code_challenge": challenge, "code_challenge_method": "S256"})
            ticket = parse_qs(urlsplit(authorize.headers["location"]).query)["t"][0]
            statuses = [client.post("/login", data={"t": ticket, "code": f"guess-number-{i:04d}"}).status_code for i in range(5)]
            self.assertEqual(statuses, [401, 401, 401, 429, 429])
            self.assertEqual(client.post("/login", data={"t": ticket, "code": "alice-access-code-1"}).status_code, 429)


class LimiterUnitTests(unittest.TestCase):
    NOW = dt.datetime(2026, 12, 8, 10, 30, 15, tzinfo=dt.timezone.utc)

    def test_units_are_charged_per_tool(self):
        self.assertEqual(remote_limits.tool_units("g2b_list_services", {}), 1)
        self.assertEqual(remote_limits.tool_units("g2b_search_bid_notices", {}), 2)
        self.assertEqual(remote_limits.tool_units("g2b_procurement_research", {"task": "market scan"}), 6)
        self.assertEqual(remote_limits.tool_units("g2b_procurement_research", {"task": "입찰공고"}), 2)

    def test_windows_roll_over(self):
        limiter = remote_limits.Limiter(remote_limits.LimitConfig(user_per_minute=2, user_per_day=100, global_per_day=100, global_per_month=100))
        self.assertIsNone(limiter.consume("u", 2, self.NOW))
        denied = limiter.consume("u", 1, self.NOW)
        self.assertEqual((denied.scope, denied.retry_after_seconds), ("user_minute", 45))
        self.assertIsNone(limiter.consume("u", 2, self.NOW + dt.timedelta(minutes=1)))

    def test_zero_disables_a_counter(self):
        limiter = remote_limits.Limiter(remote_limits.LimitConfig(user_per_minute=0, user_per_day=0, global_per_day=0, global_per_month=0))
        self.assertTrue(all(limiter.consume("u", 50, self.NOW) is None for _ in range(10)))

    def test_store_outage_falls_back_to_instance_counters(self):
        class Broken:
            name = "upstash"

            def incr(self, *a, **k):
                raise remote_limits.BackendError("down")

        limiter = remote_limits.Limiter(remote_limits.LimitConfig(user_per_minute=1), Broken())
        self.assertIsNone(limiter.consume("u", 1, self.NOW))
        self.assertEqual(limiter.consume("u", 1, self.NOW).scope, "user_minute")
        self.assertTrue(limiter.degraded)

    def test_upstash_backend_uses_incrby_and_expire(self):
        class FakeResponse:
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def read(self):
                return b'[{"result": 7}, {"result": 1}]'

        with patch("urllib.request.urlopen", return_value=FakeResponse()) as urlopen:
            count = remote_limits.UpstashBackend("https://redis.example.test/", "TOKEN123456").incr("k", 2, 60)
        request = urlopen.call_args.args[0]
        self.assertEqual(count, 7)
        self.assertTrue(request.full_url.endswith("/pipeline"))
        self.assertEqual(json.loads(request.data), [["INCRBY", "k", 2], ["EXPIRE", "k", 60]])
        self.assertEqual(request.get_header("Authorization"), "Bearer TOKEN123456")

    def test_config_from_env_validates(self):
        self.assertEqual(remote_limits.LimitConfig.from_env({"G2B_LIMIT_USER_PER_DAY": "5"}).user_per_day, 5)
        with self.assertRaises(ValueError):
            remote_limits.LimitConfig.from_env({"G2B_LIMIT_USER_PER_DAY": "many"})


@unittest.skipIf(TestClient is None, "mcp / starlette not installed")
class ConfigTests(unittest.TestCase):
    def test_access_code_parsing_and_validation(self):
        self.assertEqual(remote_auth.parse_access_codes("a:abcdefghijkl,\nb:mnopqrstuvwx"), {"a": "abcdefghijkl", "b": "mnopqrstuvwx"})
        for bad in ("", "a:short", "a-no-colon", "a:abcdefghijkl,a:mnopqrstuvwx", "a:abcdefghijkl,b:abcdefghijkl", "bad name:abcdefghijkl"):
            with self.subTest(bad=bad), self.assertRaises(remote_auth.ConfigError):
                remote_auth.parse_access_codes(bad)

    def test_load_config_requires_secret_and_https(self):
        with self.assertRaises(remote_auth.ConfigError):
            remote.load_config({**ENV, "G2B_AUTH_SECRET": ""})
        with self.assertRaises(remote_auth.ConfigError):
            remote.load_config({**ENV, "G2B_AUTH_SECRET": "too-short"})
        with self.assertRaises(remote_auth.ConfigError):
            remote.load_config({**ENV, "G2B_PUBLIC_URL": "http://g2b.example.test"})
        self.assertEqual(remote.load_config({**ENV, "G2B_PUBLIC_URL": "http://localhost:8000"}).public_url, "http://localhost:8000")
        vercel = {k: v for k, v in ENV.items() if k != "G2B_PUBLIC_URL"}
        self.assertEqual(remote.load_config({**vercel, "VERCEL_PROJECT_PRODUCTION_URL": "g2b.vercel.app"}).public_url, "https://g2b.vercel.app")
        self.assertEqual(remote.load_config({**vercel, "RAILWAY_PUBLIC_DOMAIN": "g2b.up.railway.app"}).public_url, "https://g2b.up.railway.app")

    def test_signer_binds_token_type_and_epoch(self):
        signer = remote_auth.Signer("k" * 40)
        token = signer.sign("code", {"x": 1}, ttl=60)
        self.assertEqual(signer.verify(token, "code")["x"], 1)
        self.assertIsNone(signer.verify(token, "access"))
        self.assertIsNone(remote_auth.Signer("k" * 40, epoch="2").verify(token, "code"))
        self.assertIsNone(remote_auth.Signer("z" * 40).verify(token, "code"))


@unittest.skipIf(TestClient is None, "mcp / starlette not installed")
class RailwayConfigTests(unittest.TestCase):
    def test_railway_json_runs_the_hosted_app_with_a_health_check(self):
        config = json.loads((ROOT / "railway.json").read_text(encoding="utf-8"))
        self.assertEqual(config["build"]["builder"], "DOCKERFILE")
        self.assertEqual(config["deploy"]["startCommand"], "python -m g2b_mcp.remote")
        self.assertEqual(config["deploy"]["healthcheckPath"], "/healthz")
        # Counters live in process memory unless Upstash is configured, so keep a single replica.
        self.assertEqual(config["deploy"]["numReplicas"], 1)

    @unittest.skipIf(TestClient is None, "mcp not installed")
    def test_railway_domain_is_an_allowed_host(self):
        env = {k: v for k, v in ENV.items() if k != "G2B_PUBLIC_URL"}
        env["RAILWAY_PUBLIC_DOMAIN"] = "g2b.up.railway.app"
        config = remote.load_config(env)
        self.assertIn("g2b.up.railway.app", remote._allowed_hosts(config, env))


class VercelEntrypointTests(unittest.TestCase):
    def load_entrypoint(self):
        import importlib.util

        spec = importlib.util.spec_from_file_location("g2b_vercel_entry", ROOT / "api" / "index.py")
        module = importlib.util.module_from_spec(spec)
        with patch.dict(os.environ, {**ENV, "G2B_ENABLE_LIVE_FETCH": ""}):
            spec.loader.exec_module(module)
        return module

    def test_entrypoint_exposes_asgi_app_with_oauth_and_mcp_paths(self):
        module = self.load_entrypoint()
        with TestClient(module.app, base_url=PUBLIC_URL, follow_redirects=False) as client:
            self.assertEqual(client.get("/healthz").json()["status"], "ok")
            self.assertEqual(client.get("/.well-known/oauth-protected-resource/mcp").status_code, 200)
            self.assertEqual(client.get("/.well-known/oauth-authorization-server").status_code, 200)
            self.assertEqual(rpc(client, None, "tools/list").status_code, 401)

    def test_vercel_config_routes_everything_to_the_function(self):
        config = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
        # Python backend projects route every path to the entrypoint; a rewrite would change the
        # path the app sees (Vercel warns about this), which breaks /mcp and the OAuth endpoints.
        self.assertNotIn("rewrites", config)
        self.assertLessEqual(config["functions"]["api/index.py"]["maxDuration"], 300)  # Hobby maximum
        pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        # Vercel installs [project] dependencies from pyproject.toml and ignores requirements.txt.
        self.assertRegex(pyproject, r'(?m)^dependencies = \[.*"mcp>=')
        self.assertFalse((ROOT / "requirements.txt").exists())


if __name__ == "__main__":
    unittest.main()
