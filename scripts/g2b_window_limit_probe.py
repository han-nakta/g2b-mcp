#!/usr/bin/env python3
"""Probe the maximum date-range window each catalog operation accepts.

For every operation with a date/month range parameter pair, calls the live API with
``numOfRows=1`` for a few window lengths (7 vs 8 days first, then 1/2, 31/32 or
366/367 days, or 1/2/12/13 months for YYYYMM pairs) and records only the upstream
result code and total count for each window. ``07`` (입력범위값 초과 에러) marks a
window that is too long. No row values, keys or authenticated URLs are stored.

Usage:
    python3 scripts/g2b_window_limit_probe.py OUT.json [service-slug ...]
    python3 scripts/g2b_window_limit_probe.py --refine OUT.json [service-slug ...]

Re-running with the same OUT.json resumes: finished entries are kept, NET_ERR entries are
probed again. ``--refine`` binary-searches the exact maximum where the first pass left a gap
(for example 8 days accepted and 31 rejected), tries 24/36/60/120 months where 13 months were
accepted, and the exact boundary of a documented limit longer than a year.

The key is read from G2B_SERVICE_KEY in the environment, or from ~/.config/g2b-mcp/.env.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DAY_PAIRS = [
    ("inqryBgnDt", "inqryEndDt"), ("inqryBgnDate", "inqryEndDate"), ("rgstDtBgnDt", "rgstDtEndDt"),
    ("chgDtBgnDt", "chgDtEndDt"), ("chgPrdBgnDt", "chgPrdEndDt"), ("bidNtceBgnDt", "bidNtceEndDt"),
    ("opengBgnDt", "opengEndDt"), ("cntrctCnclsBgnDate", "cntrctCnclsEndDate"),
]
MONTH_PAIRS = [("orderBgnYm", "orderEndYm"), ("srchBssYmBgn", "srchBssYmEnd")]


def api_key() -> str:
    key = os.environ.get("G2B_SERVICE_KEY", "")
    env_file = Path.home() / ".config/g2b-mcp/.env"
    if not key and env_file.exists():
        for line in env_file.read_text().splitlines():
            if line.startswith("G2B_SERVICE_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        raise SystemExit("G2B_SERVICE_KEY is not set")
    return key


def _add_months(day: dt.date, months: int) -> dt.date:
    month = day.month - 1 + months
    year, month = day.year + month // 12, month % 12 + 1
    for last in (31, 30, 29, 28):
        try:
            return dt.date(year, month, min(day.day, last))
        except ValueError:
            continue
    raise ValueError(day)


def param_format(op: dict[str, Any], name: str) -> int:
    if name in DATE_WIDTH:
        return DATE_WIDTH[name]
    for p in op.get("request_params", []) or []:
        if p.get("name") == name:
            size = re.sub(r"\D", "", str(p.get("size") or p.get("length") or ""))
            if size in {"6", "8", "12", "14"}:
                return int(size)
    return 12 if name.endswith("Dt") else 8


def fmt_day(day: dt.date, width: int, end: bool) -> str:
    base = day.strftime("%Y%m%d")
    if width >= 12:
        return base + ("2359" if end else "0000") + ("59" if end and width == 14 else "00" if width == 14 else "")
    return base


def call(endpoint: str, params: dict[str, Any], key: str) -> dict[str, Any]:
    query = urllib.parse.urlencode({**params, "ServiceKey": key, "type": "json", "pageNo": 1, "numOfRows": 1})
    for attempt in range(8):
        try:
            with urllib.request.urlopen(endpoint + "?" + query, timeout=60) as resp:
                text = resp.read().decode("utf-8", "replace")
            break
        except Exception:
            time.sleep(2 + 2 * attempt)
    else:
        return {"code": "NET_ERR"}
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"<(?:resultCode|returnReasonCode)>(\w+)<", text)
        return {"code": m.group(1) if m else "NONJSON"}
    env = payload.get("response") or next((v for v in payload.values() if isinstance(v, dict)), {})
    header = env.get("header") or env.get("cmmMsgHeader") or {}
    body = env.get("body") or {}
    return {"code": str(header.get("resultCode") or header.get("returnReasonCode") or ""), "total": body.get("totalCount")}


# Extra request values some operations need before they answer a date-range request at all
# (see docs/catalog-verification.md "Operation notes"). Names and enum values only.
EXTRA_PARAMS: dict[str, dict[str, str]] = {
    # inqryDiv=2 selects the change-date search; inqryDiv=1 needs an identifier instead
    "getThngListClChangeHistInfo02": {"inqryDiv": "2"},
    "getLsfgdNdPrdlstChghstlnfoSttus02": {"inqryDiv": "2"},
    "getPrcrmntCorpIndstrytyInfo02": {"inqryDiv": "2"},
    "getPrcrmntCorpSplyPrdctInfo02": {"inqryDiv": "2"},
    "getDataSetOpnStdScsbidInfo": {"bsnsDivCd": "1"},
    # 조회물품구분 1 (품명) needs a 품명 filter
    "getSpcifyPrdlstPrcureInfoList": {"inqryPrdctDiv": "1", "prdctClsfcNoNm": "데스크톱컴퓨터"},
    "getSpcifyPrdlstPrcureTotList": {"inqryPrdctDiv": "1", "prdctClsfcNoNm": "데스크톱컴퓨터"},
}
# Date width where the catalog size is not the request format (reference doc: 'YYYYMMDD').
DATE_WIDTH: dict[str, int] = {"chgPrdBgnDt": 8, "chgPrdEndDt": 8}
# Operations whose inqryDiv=1 needs both the month pair and the day pair: while one pair is
# probed, the other gets the shortest window (current month / yesterday).
FILL_OTHER_PAIR = {"getOrderPlanSttusListThng", "getOrderPlanSttusListCnstwk", "getOrderPlanSttusListServc",
                   "getOrderPlanSttusListFrgcpt"}
# Month spans tried in --refine when nothing up to 13 months was rejected.
EXTEND_MONTHS = (24, 36, 60, 120)


def _runner(op: dict[str, Any], pair: tuple[str, str], unit: str, key: str, base: dict[str, Any],
            tried: dict[int, dict[str, Any]]) -> Any:
    today = dt.date.today()
    end = today - dt.timedelta(days=1)
    wb, we = param_format(op, pair[0]), param_format(op, pair[1])

    def ym(months_back: int) -> str:
        y, m = today.year, today.month - months_back
        while m <= 0:
            y, m = y - 1, m + 12
        return f"{y:04d}{m:02d}"

    def run(span: int) -> str:
        if unit == "month":
            values = {pair[0]: ym(span - 1), pair[1]: ym(0)}
        else:
            start = end - dt.timedelta(days=span - 1)
            values = {pair[0]: fmt_day(start, wb, False), pair[1]: fmt_day(end, we, True)}
        res = call(op["endpoint"], {**base, **values}, key)
        tried[span] = res
        time.sleep(0.4)
        return str(res["code"])

    return run


def probe(op: dict[str, Any], pair: tuple[str, str], key: str, base: dict[str, Any]) -> dict[str, Any]:
    unit = "month" if pair in MONTH_PAIRS else "day"
    tried: dict[int, dict[str, Any]] = {}
    run = _runner(op, pair, unit, key, base, tried)
    if unit == "month":
        for span in (1, 2, 12, 13):
            if run(span) == "07":
                break
    elif run(7) == "07":
        run(1)
        run(2)
    else:
        for span in (8, 31, 32, 366, 367):
            if run(span) == "07":
                break
    return {"pair": list(pair), "unit": unit, "results": {str(k): v for k, v in sorted(tried.items())}}


def refine(op: dict[str, Any], entry: dict[str, Any], key: str, base: dict[str, Any]) -> dict[str, Any]:
    """Binary-search the exact maximum between the largest accepted and smallest rejected span."""
    tried = {int(k): v for k, v in entry["results"].items()}
    run = _runner(op, tuple(entry["pair"]), entry["unit"], key, base, tried)  # type: ignore[arg-type]
    lo, hi = entry["max_ok"], entry["min_rejected"]
    while hi - lo > 1:
        mid = (lo + hi) // 2
        code = run(mid)
        if code == "07":
            hi = mid
        elif code in {"00", "03"}:
            lo = mid
        else:
            break
    entry["results"] = {str(k): v for k, v in sorted(tried.items())}
    return summarize(entry)


def summarize(entry: dict[str, Any]) -> dict[str, Any]:
    ok = [int(k) for k, v in entry["results"].items() if v["code"] in {"00", "03"}]
    bad = [int(k) for k, v in entry["results"].items() if v["code"] == "07"]
    entry["max_ok"] = max(ok) if ok else None
    entry["min_rejected"] = min(bad) if bad else None
    other = sorted({v["code"] for v in entry["results"].values() if v["code"] not in {"00", "03", "07"}})
    entry["other_codes"] = other
    return entry


def _base(op: dict[str, Any], pair: tuple[str, str]) -> dict[str, Any]:
    names = {p.get("name") for p in op.get("request_params", []) or []}
    base = dict(op.get("default_params") or {})
    if "inqryDiv" in names:
        base.setdefault("inqryDiv", "1")
    base.update(EXTRA_PARAMS.get(op["operation"], {}))
    if op["operation"] in FILL_OTHER_PAIR:
        yesterday = dt.date.today() - dt.timedelta(days=1)
        for other in DAY_PAIRS + MONTH_PAIRS:
            if other == pair or other[0] not in names or other[1] not in names:
                continue
            if other in MONTH_PAIRS:
                base.update({other[0]: yesterday.strftime("%Y%m"), other[1]: yesterday.strftime("%Y%m")})
            else:
                base.update({other[0]: fmt_day(yesterday, param_format(op, other[0]), False),
                             other[1]: fmt_day(yesterday, param_format(op, other[1]), True)})
    return base


def _needs_retry(entry: dict[str, Any]) -> bool:
    if "NET_ERR" in entry.get("other_codes", []):
        return True
    configured = entry["operation"] in EXTRA_PARAMS or entry["operation"] in FILL_OTHER_PAIR \
        or entry["pair"][0] in DATE_WIDTH
    return bool(entry["other_codes"]) and entry["max_ok"] is None and configured and not entry.get("retried")


def main() -> int:
    args = sys.argv[1:]
    refine_mode = "--refine" in args
    args = [a for a in args if a != "--refine"]
    out = Path(args[0])
    only = set(args[1:])
    key = api_key()
    catalog = json.loads((ROOT / "artifacts" / "catalog.json").read_text(encoding="utf-8"))
    # Resume: keep finished entries from a previous (partial) run; re-probe NET_ERR ones and,
    # when EXTRA_PARAMS now supplies values, entries that failed with another code.
    done: dict[tuple[str, str, str], dict[str, Any]] = {}
    if out.exists():
        for entry in json.loads(out.read_text(encoding="utf-8")).get("results", []):
            if not _needs_retry(entry):
                done[(entry["service"], entry["operation"], entry["pair"][0])] = entry
    results = list(done.values())

    def save() -> None:
        results.sort(key=lambda e: (e["service"], e["operation"], e["pair"][0]))
        out.write_text(json.dumps({"probed_at": dt.datetime.now().isoformat(timespec="seconds"), "results": results}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    for svc in catalog["services"]:
        if only and svc["slug"] not in only:
            continue
        for op in svc["operations"]:
            names = {p.get("name") for p in op.get("request_params", []) or []}
            for pair in DAY_PAIRS + MONTH_PAIRS:
                if pair[0] not in names or pair[1] not in names:
                    continue
                base = _base(op, pair)
                entry = done.get((svc["slug"], op["operation"], pair[0]))
                if entry is None:
                    entry = summarize(probe(op, pair, key, base))
                    entry.update({"service": svc["slug"], "operation": op["operation"]})
                    added = sorted(set(base) - set(op.get("default_params") or {}) - {"inqryDiv"}
                                   | set(EXTRA_PARAMS.get(op["operation"], {})))
                    if added:
                        entry["extra_params"] = added  # names only
                    if pair[0] in DATE_WIDTH:
                        entry["date_width"] = DATE_WIDTH[pair[0]]
                    entry["retried"] = True
                    results.append(entry)
                elif refine_mode and entry["max_ok"] and entry["min_rejected"] and entry["min_rejected"] - entry["max_ok"] > 1:
                    refine(op, entry, key, base)
                elif refine_mode and entry["unit"] == "month" and entry["max_ok"] == 13 and entry["min_rejected"] is None:
                    run = _runner(op, pair, "month", key, base, tried := {int(k): v for k, v in entry["results"].items()})
                    for span in EXTEND_MONTHS:
                        if run(span) == "07":
                            break
                    entry["results"] = {str(k): v for k, v in sorted(tried.items())}
                    summarize(entry)
                    if entry["min_rejected"] and entry["max_ok"] and entry["min_rejected"] - entry["max_ok"] > 1:
                        refine(op, entry, key, base)
                elif refine_mode and entry["unit"] == "day" and (entry["max_ok"] or 0) >= 367 and entry["min_rejected"] is None \
                        and (months := max([w.get("max_months") or 0 for w in op.get("query_windows", []) if w["params"] == list(pair)] or [0])) > 12:
                    # a document states a limit longer than a year: try its exact boundary (N months, N months + 1 day)
                    run = _runner(op, pair, "day", key, base, tried := {int(k): v for k, v in entry["results"].items()})
                    end = dt.date.today() - dt.timedelta(days=1)
                    boundary = (end - _add_months(end, -months)).days + 1
                    for span in (boundary, boundary + 1):
                        if run(span) == "07":
                            break
                    entry["results"] = {str(k): v for k, v in sorted(tried.items())}
                    summarize(entry)
                else:
                    continue
                save()
                print(svc["slug"], op["operation"], pair[0], "max_ok", entry["max_ok"], "rejected", entry["min_rejected"], entry["other_codes"], flush=True)
    save()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
