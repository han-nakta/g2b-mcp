#!/usr/bin/env python3
"""Enrich artifacts/catalog.json with facts from the collected provider documentation.

Reads docs/api-sources/ (data.go.kr specs, parsed 참고문서, data.g2b.go.kr hub capture)
and adds, without touching the existing verified fields:

- per service: ``provider_docs`` (data.go.kr page, update date, reference document and
  its latest revision), ``provider_notices`` (the ※ notices from the data.go.kr
  description), ``availability`` (``suspended`` when the provider says the service is
  paused) and ``documented_operations_not_in_catalog``;
- per operation: ``query_windows`` — the maximum date/month range per request, from the
  provider's notice or the reference document, with its source;
- top level: ``result_codes`` — provider/gateway result codes with descriptions and actions.

The script is idempotent: re-running it rewrites the same keys.

Usage:
    python3 scripts/apply_api_sources_to_catalog.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "docs" / "api-sources"
CATALOG = ROOT / "artifacts" / "catalog.json"

DAY_PAIRS = [
    ("inqryBgnDt", "inqryEndDt"), ("inqryBgnDate", "inqryEndDate"), ("rgstDtBgnDt", "rgstDtEndDt"),
    ("chgDtBgnDt", "chgDtEndDt"), ("chgPrdBgnDt", "chgPrdEndDt"), ("bidNtceBgnDt", "bidNtceEndDt"),
    ("opengBgnDt", "opengEndDt"), ("cntrctCnclsBgnDate", "cntrctCnclsEndDate"),
]
MONTH_PAIRS = [("orderBgnYm", "orderEndYm"), ("srchBssYmBgn", "srchBssYmEnd")]
LIMIT = re.compile(r"(\d+)\s*(일|주|개월|달|년)")

# Operation-specific windows stated in a notice or learned from live checks, which the
# per-parameter text of the reference documents does not capture.
EXPLICIT_WINDOWS: dict[str, dict[str, Any]] = {
    "getDataSetOpnStdBidPblancInfo": {"max_days": 7, "source": "data.go.kr notice 2026-11-10 (입찰공고정보: 1개월 -> 7일)"},
    "getDataSetOpnStdCntrctInfo": {"max_days": 1, "source": "data.go.kr notice 2026-11-10 (계약정보: 7일 -> 1일)"},
    "getDataSetOpnStdScsbidInfo": {
        "max_days": 1,
        "source": "live check 2026-11-10: a ~7-day opening window returned 07, a 1-day window worked (exact maximum not probed)",
    },
}


def _load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _service_key(url: str) -> str:
    return url.rstrip("/").split("/")[-1]


def _limit_from_text(text: str) -> dict[str, int] | None:
    match = LIMIT.search(text or "")
    if not match:
        return None
    n, unit = int(match.group(1)), match.group(2)
    if unit == "일":
        return {"max_days": n}
    if unit == "주":
        return {"max_days": 7 * n}
    if unit == "년":
        return {"max_months": 12 * n}
    return {"max_months": n}


def _notice_lines(description: str) -> list[str]:
    lines = [line.strip() for line in description.splitlines() if line.strip()]
    notices: list[str] = []
    for line in lines:
        if line.startswith("※"):
            notices.append(line)
        elif line.startswith("(기존)") or line.startswith("(변경)") or re.match(r"^\d+\.\s", line):
            if notices:
                notices[-1] += " " + line
    return notices


def _service_wide_days(description: str) -> tuple[int, str] | None:
    """'전체 오퍼레이션 ... (변경) 7일' style notices that apply to every operation."""
    if "전체 오퍼레이션" not in description:
        return None
    changes = re.findall(r"\(변경\)\s*(\d+)\s*일", description)
    date = re.search(r"\((\d{2})\.(\d{1,2})\.(\d{1,2})\.?\)", description)
    if len(set(changes)) != 1:
        return None  # several different windows: handled per operation
    when = f"20{date.group(1)}-{int(date.group(2)):02d}-{int(date.group(3)):02d}" if date else ""
    return int(changes[0]), when


def _reference_ops(ref: dict[str, Any]) -> dict[str, dict[str, Any]]:
    ops = {}
    for op in ref.get("operations", []):
        name = op.get("operation", "")
        ops[name] = op
        ops.setdefault(name + "02", op)  # 입찰공고 reference doc omits the 02 suffix
    return ops


def query_windows(op: dict[str, Any], service_wide: tuple[int, str] | None, ref_op: dict[str, Any] | None, ref_name: str) -> list[dict[str, Any]]:
    names = {p.get("name") for p in op.get("request_params", []) or []}
    ref_params = {p.get("name"): p for p in (ref_op or {}).get("request_params", [])}
    windows = []
    for pair in DAY_PAIRS + MONTH_PAIRS:
        if pair[0] not in names or pair[1] not in names:
            continue
        window: dict[str, Any] = {"params": list(pair), "unit": "month" if pair in MONTH_PAIRS else "day"}
        explicit = EXPLICIT_WINDOWS.get(op.get("operation", ""))
        if explicit and pair in DAY_PAIRS:
            window.update(explicit)
        elif service_wide and pair in DAY_PAIRS:
            window.update({"max_days": service_wide[0], "source": f"data.go.kr notice {service_wide[1]}: all operations".strip()})
        else:
            limit = None
            for name in pair:
                # range_limits holds only "최대 N단위" phrases parsed from the reference document
                for text in ref_params.get(name, {}).get("range_limits", []) or []:
                    limit = _limit_from_text(text)
                    if limit:
                        break
                if limit:
                    break
            if not limit:
                continue
            window.update(limit)
            window["source"] = f"reference doc {ref_name}: {pair[0]} description"
        windows.append(window)
    return windows


def result_codes() -> list[dict[str, str]]:
    codes: dict[tuple[str, str], dict[str, str]] = {}
    hub_dir = SOURCES / "data-g2b-hub"
    for path in sorted(hub_dir.glob("[0-9]*.json")) if hub_dir.exists() else []:
        hub_service = _load(path)
        message_lists = [hub_service.get("messages", [])] + [fn.get("messages", []) for fn in hub_service.get("operations", [])]
        for messages in message_lists:
            for m in messages or []:
                key = ("provider", str(m.get("code")))
                codes.setdefault(key, {
                    "source": "data.g2b.go.kr 오픈API 상세 > 메세지",
                    "code": str(m.get("code")),
                    "name": m.get("name", ""),
                    "category": m.get("category", ""),
                    "description": m.get("description", ""),
                    "action": m.get("action", "") or "",
                })
    gateway = SOURCES / "data-go-kr" / "gateway_error_codes.json"
    if gateway.exists():
        for row in _load(gateway).get("codes", []):
            codes.setdefault(("gateway", f"{row['code']}:{row['message']}"), {
                "source": "data.go.kr 오픈API 에러코드 안내",
                "code": row["code"],
                "name": row["message"],
                "category": row.get("table", ""),
                "description": row["description"],
                "action": "",
            })
    return sorted(codes.values(), key=lambda r: (r["source"], r["code"].zfill(3), r["name"]))


def _window_text(window: dict[str, Any]) -> str:
    size = f"{window['max_days']}일" if window.get("max_days") else f"{window.get('max_months')}개월"
    return f"`{window['params'][0]}`~`{window['params'][1]}` {size}"


def services_markdown(catalog: dict[str, Any]) -> str:
    lines = [
        "# 조달청 OpenAPI 서비스별 요약",
        "",
        "`scripts/apply_api_sources_to_catalog.py`가 `artifacts/catalog.json`과 `docs/api-sources/`에서 생성합니다. 직접 수정하지 마세요.",
        "",
    ]
    for svc in catalog["services"]:
        docs = svc.get("provider_docs", {})
        portal = docs.get("data_go_kr", {})
        ref = docs.get("reference_doc", {})
        rev = ref.get("latest_revision", {}) or {}
        hub_row = docs.get("data_g2b_hub", {})
        lines += [
            f"## {svc['name_ko']} (`{svc['slug']}`)",
            "",
            f"- 엔드포인트: `{svc['base_url']}` · 오퍼레이션 {len(svc['operations'])}개 · 상태: {svc.get('availability', '')}",
            f"- 공공데이터포털: [{portal.get('public_data_pk', '')}]({portal.get('url', '')}) · 수정일 {portal.get('updated', '')} · 트래픽 {portal.get('traffic', '')}",
            f"- 참고문서: {ref.get('file_name', '')}" + (f" (최근 개정 {rev.get('version', '')} {rev.get('date', '')} {rev.get('change_type', '')})" if rev else ""),
        ]
        if hub_row:
            lines.append(f"- 조달데이터허브: 서비스번호 {hub_row['oapi_srvc_no']} · 갱신일자 {hub_row.get('updated', '')} · 상세기능 {hub_row.get('operation_count', '')}개 · 참고문서 {', '.join(hub_row.get('reference_docs', []))}")
        for notice in svc.get("provider_notices", []):
            lines.append(f"- 공지: {notice}")
        windows: dict[str, list[str]] = {}
        for op in svc["operations"]:
            for window in op.get("query_windows", []):
                windows.setdefault(_window_text(window), []).append(op["operation"])
        for text, ops in windows.items():
            target = "전체" if len(ops) == len(svc["operations"]) else (", ".join(f"`{o}`" for o in ops) if len(ops) <= 4 else f"{len(ops)}개 오퍼레이션")
            lines.append(f"- 최대 조회기간: {text} ({target})")
        extra = svc.get("documented_operations_not_in_catalog", [])
        if extra:
            lines.append("- 문서에는 있으나 카탈로그(승인 목록)에 없는 오퍼레이션: " + ", ".join(f"`{o}`" for o in extra))
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    catalog = _load(CATALOG)
    dgk_dir = SOURCES / "data-go-kr"
    ref_dir = SOURCES / "reference-docs"
    by_key = {_service_key(s["base_url"]): s for s in catalog["services"]}
    touched = 0
    hub_by_name: dict[str, dict[str, Any]] = {}
    hub_index = SOURCES / "data-g2b-hub" / "index.json"
    if hub_index.exists():
        for row in _load(hub_index).get("services", []):
            match = re.search(r"\(([A-Za-z0-9]+)\)\s*$", row.get("name", ""))
            if match:
                hub_by_name[match.group(1)] = row
    for path in sorted(dgk_dir.glob("[0-9]*.json")):
        spec = _load(path)
        if not spec.get("operations"):
            continue  # 법제처 law-interpretation APIs are not G2B services
        svc = by_key.get(_service_key(spec.get("endpoint_base", "")))
        if svc is None:
            print("no catalog service for", spec["title"])
            continue
        ref_path = ref_dir / path.name
        ref = _load(ref_path) if ref_path.exists() else {}
        ref_name = ref.get("file_name", "")
        description = spec.get("description", "")
        revisions = ref.get("revision_history", [])
        svc["provider_docs"] = {
            "data_go_kr": {
                "public_data_pk": spec["public_data_pk"],
                "url": spec["source_url"],
                "title": spec["title"],
                "updated": spec.get("info", {}).get("수정일", ""),
                "traffic": re.sub(r"\s+", " ", spec.get("info", {}).get("신청 가능 트래픽", "")),
                "fetched_at": spec.get("fetched_at", ""),
            },
            "reference_doc": {
                "file_name": ref_name,
                "latest_revision": revisions[-1] if revisions else {},
            },
            "local_copies": {
                "data_go_kr": f"docs/api-sources/data-go-kr/{path.name}",
                "reference_doc": f"docs/api-sources/reference-docs/{path.name}" if ref else "",
            },
        }
        hub_row = hub_by_name.get(re.sub(r"02$", "", svc.get("name_en", "")))
        if hub_row:
            svc["provider_docs"]["data_g2b_hub"] = {
                "oapi_srvc_no": hub_row["oapi_srvc_no"],
                "name": hub_row["name"],
                "updated": hub_row.get("updated", ""),
                "operation_count": hub_row.get("operation_count", 0),
                "reference_docs": hub_row.get("reference_docs", []),
            }
            svc["provider_docs"]["local_copies"]["data_g2b_hub"] = f"docs/api-sources/data-g2b-hub/{hub_row['oapi_srvc_no']}.json"
        svc["provider_notices"] = _notice_lines(description)
        svc["availability"] = "suspended" if "일시 중단" in description else "available"
        service_wide = _service_wide_days(description)
        ref_ops = _reference_ops(ref)
        catalog_ops = {op["operation"] for op in svc["operations"]}
        documented = sorted(
            {o["operation"] for o in spec.get("operations", [])} | {o["operation"] for o in ref.get("operations", [])}
        )
        svc["documented_operations_not_in_catalog"] = [
            name for name in documented if name not in catalog_ops and name + "02" not in catalog_ops
        ]
        for op in svc["operations"]:
            windows = query_windows(op, service_wide, ref_ops.get(op["operation"]), ref_name)
            if windows:
                op["query_windows"] = windows
            else:
                op.pop("query_windows", None)
        touched += 1
    catalog["result_codes"] = result_codes()
    catalog["provider_docs_applied"] = {
        "sources": ["docs/api-sources/data-go-kr", "docs/api-sources/reference-docs", "docs/api-sources/data-g2b-hub"],
        "script": "scripts/apply_api_sources_to_catalog.py",
    }
    CATALOG.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (SOURCES / "SERVICES.md").write_text(services_markdown(catalog), encoding="utf-8")
    print("services enriched:", touched)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
