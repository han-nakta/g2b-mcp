#!/usr/bin/env python3
"""Call every catalog operation through the MCP server code path, with inputs the API accepts.

Usage: python scripts/g2b_catalog_live_check.py OUT.json [operation-or-service-slug ...]

Reads G2B_SERVICE_KEY from the environment or ~/.config/g2b-mcp/.env and uses the hosted app's
timeout and retry settings. Many operations need an identifier or filter; those are read from a
matching list operation and kept in memory only. OUT.json holds result codes, counts, timings and
field names, never row values or the key.

``empty`` means the API answered normally with no rows. Some operations have data only in older
periods, see docs/catalog-verification.md.
"""

from __future__ import annotations

import collections
import datetime as dt
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from g2b_mcp import server  # noqa: E402

TODAY = dt.date.today()
CATALOG = json.loads((ROOT / "artifacts" / "catalog.json").read_text(encoding="utf-8"))
OPERATIONS = {o["operation"]: (s["slug"], o) for s in CATALOG["services"] for o in s["operations"]}
OPENING_STATUS = {"OpengCompt": "개찰완료", "Failing": "유찰", "Rebid": "재입찰"}


def day(days_ago: int, width: int = 12, end: bool = False) -> str:
    text = (TODAY - dt.timedelta(days=days_ago)).strftime("%Y%m%d")
    return text + ("2359" if end else "0000") if width == 12 else text


def span(days: int, ago: int = 1, begin: str = "inqryBgnDt", end: str = "inqryEndDt", width: int = 12) -> dict[str, str]:
    return {begin: day(ago + days - 1, width), end: day(ago, width, end=True)}


def rows(operation: str, params: dict[str, Any], count: int = 30) -> list[dict[str, Any]]:
    """Raw rows of a list operation, used only to pick identifiers."""
    _slug, op = OPERATIONS[operation]
    _env, key = server._configured_api_key()
    url = server._build_live_url(op["endpoint"], {"type": "json", "pageNo": 1, "numOfRows": count, **params}, "ServiceKey", str(key))
    payload = server._fetch_live_payload(server.urllib.request.Request(url, headers={"User-Agent": "g2b-mcp-validate"}), 60)
    time.sleep(0.2)
    return server._body_items(server._response_envelope(payload).get("body", {}))


def first_answering(operation: str, candidates: list[dict[str, Any]], tries: int = 15) -> dict[str, Any]:
    """The first candidate parameter set that returns rows (else the last one tried)."""
    params: dict[str, Any] = {}
    for params in candidates[:tries]:
        if rows(operation, params, 1):
            break
    return params


def inputs(slug: str, name: str, op: dict[str, Any]) -> dict[str, Any]:
    accepted = {p["name"] for p in op["request_params"]}

    def base(days: int = 7, ago: int = 1) -> dict[str, Any]:
        params: dict[str, Any] = {"inqryDiv": "1"} if "inqryDiv" in accepted else {}
        for begin, end, width in (("inqryBgnDt", "inqryEndDt", 12), ("inqryBgnDate", "inqryEndDate", 8)):
            if begin in accepted:
                params.update(span(days, ago, begin, end, width))
        return params

    month = TODAY.strftime("%Y%m")
    if name == "getDataSetOpnStdBidPblancInfo":
        return span(1, 3, "bidNtceBgnDt", "bidNtceEndDt")
    if name == "getDataSetOpnStdScsbidInfo":
        return {"bsnsDivCd": "1", **span(1, 3, "opengBgnDt", "opengEndDt")}
    if name == "getDataSetOpnStdCntrctInfo":
        return span(1, 3, "cntrctCnclsBgnDate", "cntrctCnclsEndDate", 8)
    if slug == "pub_prcrmnt_stat_info":
        year = str(TODAY.year - 1)
        return {"srchBssYear": year} if "srchBssYear" in accepted else {"srchBssYmBgn": year + "01", "srchBssYmEnd": year + "12"}
    if name.startswith("getSpcifyPrdlst"):
        return {**base(30), "inqryPrdctDiv": "1", "prdctClsfcNoNm": "데스크톱컴퓨터"}
    if name == "getThngListClChangeHistInfo02":
        return {"inqryDiv": "2", **span(365)}
    if name in ("getLsfgdNdPrdlstChghstlnfoSttus02", "getPrcrmntCorpIndstrytyInfo02", "getPrcrmntCorpSplyPrdctInfo02"):
        return {"inqryDiv": "2", **span(7)}
    if slug == "order_plan_sttus":
        return {**base(), "orderBgnYm": month, "orderEndYm": month}
    if slug == "cntrct_procss_intg_open":
        notices = rows("getScsbidListSttus" + name.removeprefix("getCntrctProcssIntgOpen"), {"inqryDiv": 1, **span(7)}, 5)
        return first_answering(name, [{"inqryDiv": "1", "bidNtceNo": row["bidNtceNo"]} for row in notices])
    for prefix in ("getOpengResultListInfo", "getPrvtOpengResultListInfo"):
        status = OPENING_STATUS.get(name.removeprefix(prefix)) if name.startswith(prefix) else None
        if status:
            source = "getOpengResultListInfoServc" if prefix == "getOpengResultListInfo" else prefix
            results = rows(source, {"inqryDiv": 1, **span(7)}, 999)
            match = next((r for r in results if status in str(r.get("progrsDivCdNm", ""))), results[0])
            return {"bidNtceNo": match["bidNtceNo"]}
    if name == "getPrvtScsbidListSttus" or name.startswith("getPrvt") and name.endswith("PPSSrch") and "bidNtceNo" in accepted:
        return base(7, 730)  # private awards have no recent rows
    if name.startswith("getPrcrmntReqInfoList") and name.endswith("Detail") and "inqryBgnDt" not in accepted:
        requests = rows(name.removesuffix("Detail"), {"inqryDiv": 1, **span(30)}, 15)
        return first_answering(name, [{"prcrmntReqNo": row["prcrmntReqNo"]} for row in requests])
    if name.endswith("ServcInfo"):
        source = "getCntrctInfoListCnstwk" if "Cnstwk" in name else "getCntrctInfoListServc"
        contracts = rows(source, {"inqryDiv": 1, **span(7)}, 40)
        return first_answering(name, [{"untyCntrctNo": row["untyCntrctNo"]} for row in contracts], 25)
    if slug == "cntrct_info" and name.endswith("Hstry"):
        return base(7, 730)  # recent ranges are usually empty
    if name in ("getMASCntrctPrdctInfoList", "getUcntrctPrdctInfoList", "getThptyUcntrctPrdctInfoList"):
        return span(30, 1, "rgstDtBgnDt", "rgstDtEndDt")
    if name == "getShoppingMallPrdctInfoList":
        return base(30)
    if name in ("getStdMarkUprcinfoList", "getPriceInfoListFcltyCmmnMtrilTotal", "getUnptRsttCorpInfo02"):
        return base(365)
    if name == "getPrdctClsfcNoChgHstry02":
        return {"chgPrdBgnDt": day(365, 8), "chgPrdEndDt": day(1, 8)}
    if name == "getPrdctIndvAtrbInfoList02":
        return {"prdctIdntNo": rows("getMASCntrctPrdctInfoList", {}, 1)[0]["prdctIdntNo"]}
    if name == "getThngPrdnmLocplcAccotListInfoInfoPrdnmSearch02":
        return {"prdctClsfcNoNm": "데스크톱컴퓨터"}
    if name == "getIndstrytyBaseLawrgltInfoList":
        return {}
    if name == "getBidPblancIncntvRgnListInfo02":
        return base(1, 3)
    if name.startswith("getPublicPrcureThngOpinionInfo"):
        return base(7, 30 if name.endswith("Frgcpt") else 8)
    return base()


def check(slug: str, name: str, op: dict[str, Any]) -> dict[str, Any]:
    record: dict[str, Any] = {"service": slug, "operation": name}
    try:
        params = inputs(slug, name, op)
    except Exception as exc:  # the list operation used for identifiers failed
        return {**record, "status": "no_inputs", "detail": type(exc).__name__}
    started = time.time()
    result = server.g2b_call_operation_summary(slug, name, params, num_rows=3)
    error = (result.get("error") or {}).get("code")
    items = result.get("sanitized_items") or []
    return {
        **record,
        "status": error or ("ok_data" if result.get("item_count") else "ok_empty"),
        "result_code": result.get("result_code", ""),
        "total_count": result.get("total_count"),
        "seconds": round(time.time() - started, 1),
        "params_used": sorted(params),
        "ignored_params": result.get("ignored_params", []),
        "response_fields": result.get("field_names", []),
        "summary_fields": sorted({key for item in items for key in item}),
    }


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print(__doc__)
        return 2
    out, only = Path(args[0]), set(args[1:])
    server.load_env_file()
    os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
    if not server._configured_api_key()[1]:
        print("G2B_SERVICE_KEY is not set", file=sys.stderr)
        return 2
    # Same defaults as the hosted app (g2b_mcp.remote).
    server.LIVE_FETCH_TIMEOUT_SECONDS, server.LIVE_FETCH_RETRY_DELAYS = 15, (1.0,)
    results = []
    for name, (slug, op) in OPERATIONS.items():
        if only and name not in only and slug not in only:
            continue
        results.append(check(slug, name, op))
        out.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
        time.sleep(0.2)
    print(dict(collections.Counter(r["status"] for r in results)))
    for r in results:
        if r["status"] not in ("ok_data", "ok_empty"):
            print(r["operation"], r["status"], r.get("result_code", ""))
    return 0 if all(r["status"].startswith("ok_") for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
