# G2B Procurement Intelligence

Privacy-safe MCP/package boundary for a G2B/Nara procurement OpenAPI catalog, relationship evidence graph, ontology artifacts, and dataset-status surface.

> **Status: v0.3.4 public MCP alpha.** Default mode is still the keyless, public-safe artifact server introduced in v0.2. v0.3.x adds bounded opt-in live lookup tools, safe local API-key setup, repeatable live smoke checks, specialized bid/award/contract search tools, and the `g2b_procurement_research` router. Live reads run only when the local user explicitly starts the server with `--enable-live-fetch` and provides their own API key through environment variables or the local `0600` env file. The repo does not include raw rows, credentials, operator cache, or live backfill execution.

## What this does

Ask an MCP-capable assistant questions like:

```text
"What G2B OpenAPI services are available?"
"Show operations for bid_public_info."
"Describe getBidPblancListInfoThng02 without exposing credentials."
"Which relationship edges are unresolved?"
"What is this repo allowed to expose publicly?"
```

The server answers from packaged, public-safe artifacts. It is useful for API discovery, schema explanation, relationship-evidence inspection, and publication-boundary checks.

## Current baseline

- 18 G2B-related OpenAPI services / 195 operations cataloged. Request parameters and response fields were verified in Nov 2026; 161 operations were also compared with a live response (field names only) and 34 returned no rows. See [docs/catalog-verification.md](docs/catalog-verification.md).
- API-01~17 representative evidence phase closed in the private operator workspace.
- API-18 `pub_prcrmnt_stat_info` remains `unresolved_period_stat`: all 14 operations returned zero rows for every period tried on 2026-11-10.
- Public MCP server exposes packaged catalog/schema/evidence summaries only.
- Vercel/Supabase-style product surfaces remain deferred until the MCP and public/private boundaries stay stable.

## Example flows

### 1. Explore the API catalog

```text
g2b_list_services()
g2b_list_operations(service="bid_public_info")
g2b_describe_operation(service="bid_public_info", operation="getBidPblancListInfoThng02")
```

Use this when an agent needs to understand which G2B operation, date format, or response schema applies before writing code.

### 2. Inspect relationship evidence

```text
g2b_graph_list_relationships(status="unresolved")
g2b_graph_get_edge_evidence(edge_id="...")
g2b_graph_query_join_map(entity="BidNotice")
```

Use this to see how bid notices, successful bids, contracts, organizations, products, and related entities are connected without exposing row-level values.

### 3. Check publication safety

```text
g2b_privacy_boundary()
g2b_dataset_status()
```

Use this to confirm that the public server is not reading private operator cache or returning raw rows. If no sanitized dataset-status artifact is packaged, `g2b_dataset_status()` returns a `not_packaged` marker.

### 4. Run opt-in live summaries with your own key

After `g2b-mcp --setup-api-key` and starting the server with `--enable-live-fetch`, ask for small sanitized summaries:

```text
g2b_search_bid_notices(keyword="노트북", start_date="20260606", end_date="20260612", category="goods", limit=5)
g2b_search_successful_bids(keyword="노트북", start_date="20260606", end_date="20260612", category="goods", limit=5)
g2b_search_contracts(keyword="노트북", start_date="20260606", end_date="20260612", category="goods", limit=5)
g2b_procurement_research(task="market scan", query="노트북", start_date="20260606", end_date="20260612", category="goods", limit=5)
```

Each search window may span at most 7 calendar days (start and end inclusive); the G2B search APIs reject longer windows, so the tools return `[FAILED] INVALID_DATE_RANGE` locally without calling the API. `g2b_call_operation_summary` applies the same check to every operation whose provider documents state a maximum range (`query_windows` in the catalog, e.g. 1 day for 개방표준 계약정보, 1 month for 발주계획 검색조건 조회). Split longer periods into several calls. A `keyword` filters by notice/award title (`bidNtceNm`) or by the contract name/product-class parameter the operation supports (the result names it in `keyword_param`; goods and foreign contracts are filtered by product class name, not by contract title); bid notice searches with a keyword use the `...PPSSrch02` search operation. `category` is one of `goods`, `services`, `works`, `foreign` (or 물품/용역/공사/외자); anything else returns `[FAILED] INVALID_CATEGORY`.

`g2b_procurement_research` is the consolidated user-facing router. It accepts natural-ish Korean/English task phrases for bid notices, successful bids, contracts, and market scans; unknown tasks return a `[NOT_FOUND]` marker with suggestions instead of raising. Market scan runs the notice → award → contract summary workflow and returns `workflow_steps`, compact `results`, `next_queries`, and the privacy notice. These tools return counts, field coverage, next-query hints, and sanitized item previews only. Item previews carry public lookup identifiers (for example `bidNtceNo`, `untyCntrctNo`, `prcrmntReqNo`, under their request parameter names, so they can be passed to detail operations) and descriptive product, industry, region, status and date fields; person and company names, file URLs and exact amounts stay out. They do not return raw rows, key values, authenticated URLs, contacts, business identifiers, or full request URLs.

## What is included

```text
artifacts/
  catalog.json
  entity_dictionary.json
  graph_schema.json
  join_map.json
  relationship_evidence_graph.json
  ontology_pack.json
docs/
  mcp-tool-contract.md
  example-queries.md
  catalog-verification.md
  publication-plan.md
  runbooks/api-01-bid-public-info-operator.md
src/
  g2b_mcp/server.py
  g2b_openapi/
  g2b_graph/
tests/
```

## Privacy boundary

Included:

- catalog/schema metadata
- service and operation descriptions
- relationship status/evidence summaries
- ontology node/edge summaries
- public-safe runbooks and tool contracts

Excluded:

- API keys or credentials
- `.env` files with real values
- full authenticated request URLs
- raw G2B response rows
- `cache/`, raw/bronze/silver/gold data
- 담당자명, 전화번호, 이메일, 주소, 사업자등록번호 등 PII 가능 field values

See [DATA_BOUNDARY.md](DATA_BOUNDARY.md) and [SECURITY.md](SECURITY.md).

## Install

From a local checkout:

```bash
python3 -m pip install -e .
# Optional MCP runtime support:
python3 -m pip install -e '.[mcp]'
```

## API keys

You do **not** need a G2B/data.go.kr API key to use the default MCP alpha. The default server is a read-only artifact server: it answers from packaged catalog/evidence JSON and does not perform live API calls.

v0.3+ includes an opt-in live-read alpha for small user-owned lookups. To use it, run the local MCP process with `--enable-live-fetch` and a local env file created by the hidden-prompt wizard. If the default `G2B_SERVICE_KEY` is absent, the server may use a service-specific catalog env name such as `G2B_BID_PUBLIC_INFO_API_KEY` when that variable is already present in trusted private environment configuration. Tool outputs never return key values or full authenticated URLs.

Recommended local setup:

```bash
g2b-mcp --setup-api-key
```

The wizard saves only to the user's local env file, defaulting to `~/.config/g2b-mcp/.env` with file mode `0600`. The MCP server auto-loads that file at startup, while live calls still require explicit `--enable-live-fetch`.

See [docs/user-api-key.md](docs/user-api-key.md).

## Run as MCP server

STDIO mode:

```bash
g2b-mcp --mode stdio
```

Streamable HTTP mode:

```bash
g2b-mcp --mode streamable-http --host 127.0.0.1 --port 8000
# endpoint: http://127.0.0.1:8000/mcp
```

Use a custom artifact directory if needed:

```bash
G2B_ARTIFACT_DIR=/path/to/public-safe/artifacts g2b-mcp --mode stdio
```

## Docker

```bash
docker build -t g2b-procurement-intelligence .
docker run --rm -p 8000:8000 g2b-procurement-intelligence
```

For a local-only Docker live smoke with your own secret env file, do **not** copy keys into the repo or command line. Mount/load the env file read-only and keep live fetch explicit:

```bash
docker run --rm \
  --env-file ~/.config/g2b-mcp/.env \
  -v ~/.config/g2b-mcp/.env:/tmp/g2b.env:ro \
  g2b-procurement-intelligence \
  g2b-live-smoke --env-file /tmp/g2b.env --days 3 --limit 2
```

The smoke script calls only bounded summary reads and reports whether privacy checks passed. It does not print key values, authenticated URLs, or raw rows.

### Opt-in live-read mode

Bounded live reads require both a user-owned key and an explicit flag. Use the hidden-prompt setup wizard first, then start live mode without putting the key in shell history:

```bash
g2b-mcp --setup-api-key
g2b-mcp --mode stdio --enable-live-fetch --api-key-env-file ~/.config/g2b-mcp/.env
```

Without `--enable-live-fetch`, live tools return marker `[FAILED] LIVE_FETCH_DISABLED` and make no network request. If no local key is configured, they return `[FAILED] API_KEY_NOT_CONFIGURED`. Zero-result live summaries return `[NOT_FOUND] ZERO_RESULTS` only when the API answered OK (`00`) or no-data (`03`). An upstream error result (for example `07` 입력범위값 초과 에러, `08` 필수값 입력 에러, or a gateway key error) returns `[FAILED] UPSTREAM_ERROR` with `upstream_result_code`/`upstream_result_msg`; a response with neither a result code nor items returns `[FAILED] UNEXPECTED_RESPONSE`. Transient network failures (connection resets, timeouts, HTTP 429/5xx) are retried twice with a short backoff before `[FAILED] LIVE_FETCH_FAILED` (`error.reason` says whether it was a timeout; the hosted app retries once, and operations with their own `fetch_timeout_seconds` are not retried after a timeout). Inputs an operation does not accept are listed in `ignored_params`, and failed or empty calls of operations with special input rules carry `call_hints`. Live responses are capped, summarized, and sanitized; they do not return raw rows, key values, or authenticated URLs.

### MCP client onboarding

First save your key locally via the hidden prompt; do not paste API keys into client JSON:

```bash
g2b-mcp --setup-api-key
```

Then configure your MCP client to start the local command with live fetch explicit and the local env file path. Examples use the default `~/.config/g2b-mcp/.env` file created by setup.

Claude Desktop (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "g2b-procurement-intelligence": {
      "command": "g2b-mcp",
      "args": ["--mode", "stdio", "--enable-live-fetch", "--api-key-env-file", "~/.config/g2b-mcp/.env"]
    }
  }
}
```

Cursor/Windsurf MCP config:

```json
{
  "mcpServers": {
    "g2b-procurement-intelligence": {
      "command": "g2b-mcp",
      "args": ["--mode", "stdio", "--enable-live-fetch", "--api-key-env-file", "~/.config/g2b-mcp/.env"]
    }
  }
}
```

Hermes Agent profile config follows the same stdio command/args shape:

```json
{
  "name": "g2b-procurement-intelligence",
  "transport": "stdio",
  "command": "g2b-mcp",
  "args": ["--mode", "stdio", "--enable-live-fetch", "--api-key-env-file", "~/.config/g2b-mcp/.env"]
}
```

For keyless/catalog-only use, omit `--enable-live-fetch` and `--api-key-env-file`; live tools will return failure markers without network access.

## Provider documentation sources

`docs/api-sources/` keeps the provider documentation the catalog is built from: the data.go.kr OpenAPI pages
(Swagger specs, notices), the 조달청 OpenAPI reference documents (parsed), and the data.g2b.go.kr 오픈API 상세 screens.
`scripts/apply_api_sources_to_catalog.py` derives per-operation query windows, service notices/availability and result-code
descriptions from them. See [docs/api-sources/README.md](docs/api-sources/README.md).

## API reference

Per-service reference pages (every operation's request parameters, response fields, query window and live-check status)
are in [docs/api-reference/](docs/api-reference/README.md). They are generated by `scripts/generate_api_reference.py`.

## Hosted deployment (Vercel)

`docs/deploy-vercel.md` explains how to run this server for colleagues on Vercel's free plan: OAuth for claude.ai
custom connectors (one access code per person), a shared G2B key kept on the server, and request limits sized to
the plan's allowances. The code is in `src/g2b_mcp/remote*.py` and `api/index.py`.

The same app can run as an always-on service on Railway (`railway.json`, `docs/deploy-railway.md`).

## Public MCP tools

Artifact/catalog tools:

- `g2b_list_services`
- `g2b_list_operations`
- `g2b_describe_operation`
- `g2b_api_key_setup_instructions`
- `g2b_check_api_key`
- `g2b_validate_operation_params`
- `g2b_build_safe_request_preview`
- `g2b_call_operation_summary`
- `g2b_procurement_research`
- `g2b_search_bid_notices`
- `g2b_search_successful_bids`
- `g2b_search_contracts`
- `g2b_graph_list_entities`
- `g2b_graph_query_join_map`
- `g2b_graph_list_relationships`
- `g2b_graph_get_edge_evidence`
- `g2b_graph_list_unresolved_edges`
- `g2b_dataset_status`
- `g2b_ontology_list_nodes`
- `g2b_ontology_list_edges`
- `g2b_privacy_boundary`

Live read tools are opt-in and bounded. Broad smoke-test campaigns, cache refresh, and backfill remain local/private operator workflows, not public default MCP behavior.

## Local checks

```bash
python3 -m unittest discover -s tests -v
# Run transport integration too when the optional MCP dependency is installed:
python3 -m pip install -e '.[mcp]'
python3 -m unittest tests/test_mcp_transport.py -v
python3 -m py_compile \
  src/g2b_mcp/server.py \
  src/g2b_mcp/live_smoke.py \
  src/g2b_openapi/catalog.py \
  src/g2b_graph/relationships.py \
  scripts/g2b_live_smoke.py \
  tests/test_api_key_setup.py \
  tests/test_artifacts.py \
  tests/test_live_mcp_tools.py \
  tests/test_live_smoke.py \
  tests/test_provider_docs.py \
  tests/test_remote.py \
  tests/test_mcp_transport.py \
  tests/test_privacy_scan.py \
  tests/test_public_mcp_tools.py
uv build
git diff --check
```

Optional local-secret live smoke, skipped from CI by design:

```bash
g2b-live-smoke \
  --env-file ~/.config/g2b-mcp/.env \
  --days 7 \
  --limit 2 \
  --output /tmp/g2b_live_smoke_matrix.json
```

The smoke matrix covers bid notices for goods/services/works plus goods successful-bid and contract summaries. `--days` is the inclusive window length including today (1-7, default 7). A case passes only when the API explicitly answers `00` or `03`; error envelopes are failures, not zero-result passes. It exits non-zero if any bounded live call fails or if exact secret values, authenticated URLs, email-like values, phone-like values, or business-id-like values appear in the safe JSON report.

## Deployment posture

Recommended order:

1. Keep this public MCP artifact server stable and privacy-safe.
2. Add only public-safe derived dataset status or aggregate artifacts.
3. Add HTTP hosting only after credential and raw-row boundaries remain green in tests.
4. Add supplier-oriented recommendation chain tools after the aggregate/query layer is public-safe.
