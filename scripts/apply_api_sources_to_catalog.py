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

When ``docs/api-sources/live-window-probe.json`` (written from
``scripts/g2b_window_limit_probe.py`` output) exists, each window is compared with the live
result codes: a matching window gets ``verified_live``; a contradicted one takes the live value
and keeps the documented value as ``documented_max_days``/``documented_max_months``; a pair
with no documented limit that the API rejects (``07``) gets a new window from the probe.
Services marked ``suspended`` are recorded in the probe file for reference only.

The script is idempotent: re-running it rewrites the same keys.

Usage:
    python3 scripts/apply_api_sources_to_catalog.py
"""

from __future__ import annotations

import calendar
import datetime as dt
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
        "source": "live check 2026-11-10: a ~7-day opening window returned 07, a 1-day window worked",
    },
}


# How to call operations that need more than the catalog's required flags say. Every statement was
# checked with live calls on 2026-12-21 (the 사업자등록번호 searches come from the reference documents).
_NEEDS_PRDCT_FILTER = (
    "Needs a product filter, or the API returns 08: inqryPrdctDiv=1 with prdctClsfcNoNm (품명), "
    "or inqryPrdctDiv=2 with dtilPrdctClsfcNoNm (세부품명)."
)
_ORDER_PLAN_LIST = (
    "inqryDiv=1 needs both ranges, orderBgnYm/orderEndYm (YYYYMM) and inqryBgnDt/inqryEndDt, or the API returns 08. "
    "inqryDiv=2 looks up one plan by orderPlanUntyNo."
)
_PROCESS_LOOKUP = (
    "Looks up one procurement by identifier; a date range is not accepted. inqryDiv=1 with bidNtceNo, "
    "2 with bfSpecRgstNo, 3 with orderPlanNo, 4 with prcrmntReqNo."
)
_CORP_DIV = (
    "inqryDiv=1 searches by bizno (business number); inqryDiv=2 by registration date and 3 by change date "
    "(inqryBgnDt/inqryEndDt). Dates with inqryDiv=1 return 08."
)
_HISTORY = (
    "Change and delete history is sparse: recent date ranges often return nothing although older ones have rows. "
    "inqryDiv=2 with untyCntrctNo looks up one contract."
)
_DETAIL_FROM_LIST = "Takes prcrmntReqNo from the matching procurement request list operation."

CALL_HINTS: dict[str, str] = {
    "getSpcifyPrdlstPrcureInfoList": _NEEDS_PRDCT_FILTER,
    "getSpcifyPrdlstPrcureTotList": _NEEDS_PRDCT_FILTER,
    "getThngListClChangeHistInfo02": (
        "inqryDiv=1 searches by prdctClsfcNo; inqryDiv=2 searches by change date (inqryBgnDt/inqryEndDt). "
        "Dates with inqryDiv=1 return 08."
    ),
    "getLsfgdNdPrdlstChghstlnfoSttus02": (
        "inqryDiv=1 searches by prdctIdntNo; inqryDiv=2 searches by change date (inqryBgnDt/inqryEndDt)."
    ),
    "getPrcrmntCorpIndstrytyInfo02": _CORP_DIV,
    "getPrcrmntCorpSplyPrdctInfo02": _CORP_DIV,
    **{f"getOrderPlanSttusList{k}": _ORDER_PLAN_LIST for k in ("Thng", "Cnstwk", "Servc", "Frgcpt")},
    **{f"getCntrctProcssIntgOpen{k}": _PROCESS_LOOKUP for k in ("Thng", "Cnstwk", "Servc", "Frgcpt")},
    **{f"getCntrctInfoList{k}{h}Hstry": _HISTORY for k in ("Thng", "Cnstwk", "Servc", "Frgcpt") for h in ("Chg", "Dlt")},
    "getPrcrmntReqInfoListThngDetail": _DETAIL_FROM_LIST,
    "getPrcrmntReqInfoListFrgcptDetail": _DETAIL_FROM_LIST,
    "getDataSetOpnStdScsbidInfo": "bsnsDivCd is required: 1=물품, 2=외자, 3=공사, 5=용역.",
    "getBidPblancIncntvRgnListInfo02": (
        "Very slow at the provider: use a 1-day range. On 2026-12-21 a 2-day range took about 49 s and "
        "4 days or more did not answer within 60 s."
    ),
    "getShoppingMallPrdctInfoList": (
        "Large and slow: keep the range to 1 month (about 5 s); 6 to 12 months took 20 to 28 s on 2026-12-21."
    ),
}

# Seconds to wait for operations that regularly need longer than the hosted default.
SLOW_OPERATIONS: dict[str, int] = {
    "getBidPblancIncntvRgnListInfo02": 55,
    "getShoppingMallPrdctInfoList": 45,
    "getMASCntrctPrdctInfoList": 45,
    "getThptyUcntrctPrdctInfoList": 45,
    "getPrcrmntCorpSplyPrdctInfo02": 45,
    **{f"getCntrctInfoList{k}ChgHstry": 45 for k in ("Thng", "Cnstwk", "Servc", "Frgcpt")},
}

# Parameters flagged required in the catalog that the live API answers without (2026-12-21).
NOT_ACTUALLY_REQUIRED: dict[str, tuple[str, ...]] = {
    **{f"getOrderPlanSttusList{k}PPSSrch": ("bizNm",) for k in ("Cnstwk", "Servc", "Frgcpt")},
    "getPrvtScsbidListSttusPPSSrch": ("bidNtceNo",),
    "getPrvtOpengResultListInfoPPSSrch": ("bidNtceNo",),
    "getShoppingMallPrdctInfoList": ("shopngCntrctNo",),
    "getThptyUcntrctPrdctInfoList": ("rgstDtBgnDt", "rgstDtEndDt"),
}


def apply_call_facts(op: dict[str, Any]) -> None:
    name = op["operation"]
    for key, table, value in (
        ("call_hints", CALL_HINTS, [CALL_HINTS[name]] if name in CALL_HINTS else None),
        ("fetch_timeout_seconds", SLOW_OPERATIONS, SLOW_OPERATIONS.get(name)),
    ):
        if name in table:
            op[key] = value
        else:
            op.pop(key, None)
    for param in op.get("request_params", []) or []:
        if param.get("name") == "PageNo":  # the API reads pageNo; the captured spelling was wrong
            param["name"] = "pageNo"
        if param.get("name") in NOT_ACTUALLY_REQUIRED.get(name, ()):
            param["required"] = False


LIVE_PROBE = SOURCES / "live-window-probe.json"
OK_CODES = {"00", "03"}  # 03: 데이터없음 — the range itself was accepted
RANGE_ERROR = "07"  # 입력범위값 초과 에러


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


def _add_months(day: dt.date, months: int) -> dt.date:
    month = day.month - 1 + months
    year, month = day.year + month // 12, month % 12 + 1
    last = calendar.monthrange(year, month)[1]
    return dt.date(year, month, min(day.day, last))


def _documented_accepts(window: dict[str, Any], span: int, end: dt.date) -> bool:
    """Whether a request spanning ``span`` days/months ending on ``end`` fits the documented window."""
    if window["unit"] == "month":
        # probe spans count months inclusively (202612-202612 = 1); the provider limits the difference
        return span - 1 <= int(window.get("max_months") or 0)
    if window.get("max_days"):
        return span <= int(window["max_days"])
    start = end - dt.timedelta(days=span - 1)
    return end <= _add_months(start, int(window.get("max_months") or 0))


def _live_text(entry: dict[str, Any]) -> str:
    unit = "개월" if entry["unit"] == "month" else "일"
    parts = [f"{span}{unit} {res['code']}" for span, res in sorted(entry["results"].items(), key=lambda kv: int(kv[0]))]
    return ", ".join(parts)


def live_verdict(entry: dict[str, Any], window: dict[str, Any] | None, probe_day: dt.date) -> dict[str, Any]:
    """Compare one probe entry with the documented window (or its absence).

    Returns ``{"status": match|mismatch|new|no_limit_seen|undetermined, ...}``. ``live_max`` is the
    largest accepted span when the smallest rejected span is the next one (exact maximum).
    """
    end = probe_day - dt.timedelta(days=1)
    decisive = {int(k): v["code"] for k, v in entry["results"].items() if v["code"] in OK_CODES | {RANGE_ERROR}}
    max_ok, min_rej = entry.get("max_ok"), entry.get("min_rejected")
    exact = max_ok is not None and min_rej is not None and min_rej == max_ok + 1
    verdict: dict[str, Any] = {"live_max": max_ok if exact else None, "exact": exact, "text": _live_text(entry)}
    if max_ok is None:
        return {**verdict, "status": "undetermined"}
    if window is None:
        return {**verdict, "status": "new" if min_rej is not None else "no_limit_seen"}
    contradicted = any(_documented_accepts(window, span, end) != (code in OK_CODES) for span, code in decisive.items())
    if contradicted:
        return {**verdict, "status": "mismatch" if min_rej is not None else "mismatch_no_limit_seen"}
    # consistent: confirmed only if the probe reached the documented limit from both sides
    reached = min_rej is not None and any(_documented_accepts(window, span, end) for span in decisive)
    return {**verdict, "status": "match" if reached else "limit_not_reached"}


def load_live_probe() -> tuple[dict[tuple[str, str, str], dict[str, Any]], dt.date | None]:
    if not LIVE_PROBE.exists():
        return {}, None
    data = _load(LIVE_PROBE)
    day = dt.date.fromisoformat(str(data["probed_at"])[:10])
    return {(e["service"], e["operation"], e["pair"][0]): e for e in data.get("results", [])}, day


def apply_live(svc: dict[str, Any], op: dict[str, Any], windows: list[dict[str, Any]],
               probe: dict[tuple[str, str, str], dict[str, Any]], probe_day: dt.date | None) -> list[dict[str, Any]]:
    """Merge live probe results into the documented windows of one operation."""
    if probe_day is None or svc.get("availability") == "suspended":
        return windows
    stamp = probe_day.isoformat()
    by_pair = {tuple(w["params"]): w for w in windows}
    out: list[dict[str, Any]] = []
    for pair in DAY_PAIRS + MONTH_PAIRS:
        entry = probe.get((svc["slug"], op["operation"], pair[0]))
        window = by_pair.get(pair)
        if entry is None or tuple(entry["pair"]) != pair:
            if window:
                out.append(window)
            continue
        verdict = live_verdict(entry, window, probe_day)
        key = "max_months" if entry["unit"] == "month" else "max_days"
        # month spans are inclusive counts; windows store the allowed month difference
        # exact maximum, or else the upper bound below the smallest rejected span, so that the
        # pre-call check never blocks a range the API might accept
        live_max = entry["max_ok"] if verdict["exact"] else (entry["min_rejected"] or 1) - 1
        live_value = live_max - 1 if entry["unit"] == "month" else live_max
        exact = "" if verdict["exact"] else (
            f" (정확한 최대값 미확인: {entry['max_ok']}~{live_max} 사이는 응답 없음/미시험, 상한 {live_max} 사용)"
            if entry.get("min_rejected") else "")
        status = verdict["status"]
        if window and status == "match":
            window["verified_live"] = stamp
        elif window and status == "mismatch":
            documented = {f"documented_{k}": window.pop(k) for k in ("max_days", "max_months") if k in window}
            window[key] = live_value
            window.update(documented)
            window["source"] = f"live probe {stamp}: {verdict['text']}{exact}; documented: {window['source']}"
            window["verified_live"] = stamp
        elif window is None and status == "new":
            window = {"params": list(pair), "unit": entry["unit"], key: live_value,
                      "source": f"live probe {stamp}: {verdict['text']}{exact}", "verified_live": stamp}
        if window:
            out.append(window)
    return out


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
    live = f", 실측 확인 {window['verified_live']}" if window.get("verified_live") else ""
    if window.get("documented_max_days") or window.get("documented_max_months"):
        doc = f"{window['documented_max_days']}일" if window.get("documented_max_days") else f"{window.get('documented_max_months')}개월"
        live += f", 문서값 {doc}"
    elif window.get("source", "").startswith("live probe"):
        live += ", 문서에 없음"
    return f"`{window['params'][0]}`~`{window['params'][1]}` {size}" + (f" ({live[2:]})" if live else "")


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
    probe, probe_day = load_live_probe()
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
            windows = apply_live(svc, op, windows, probe, probe_day)
            if windows:
                op["query_windows"] = windows
            else:
                op.pop("query_windows", None)
            apply_call_facts(op)
        touched += 1
    catalog["result_codes"] = result_codes()
    catalog["provider_docs_applied"] = {
        "sources": ["docs/api-sources/data-go-kr", "docs/api-sources/reference-docs", "docs/api-sources/data-g2b-hub"]
        + (["docs/api-sources/live-window-probe.json"] if probe_day else []),
        "script": "scripts/apply_api_sources_to_catalog.py",
    }
    CATALOG.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (SOURCES / "SERVICES.md").write_text(services_markdown(catalog), encoding="utf-8")
    print("services enriched:", touched)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
