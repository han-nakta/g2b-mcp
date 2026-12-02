#!/usr/bin/env python3
"""Probe the maximum date-range window each catalog operation accepts.

For every operation with a date/month range parameter pair, calls the live API with
``numOfRows=1`` for a few window lengths (7 vs 8 days first, then 1/2, 31/32 or
366/367 days, or 1/2/12/13 months for YYYYMM pairs) and records only the upstream
result code and total count for each window. ``07`` (입력범위값 초과 에러) marks a
window that is too long. No row values, keys or authenticated URLs are stored.

Usage:
    python3 scripts/g2b_window_limit_probe.py OUT.json [service-slug ...]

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


def param_format(op: dict[str, Any], name: str) -> int:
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
    for attempt in range(5):
        try:
            with urllib.request.urlopen(endpoint + "?" + query, timeout=30) as resp:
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


def probe_days(op: dict[str, Any], pair: tuple[str, str], key: str, base: dict[str, Any]) -> dict[str, Any]:
    end = dt.date.today() - dt.timedelta(days=1)
    wb, we = param_format(op, pair[0]), param_format(op, pair[1])
    tried: dict[int, dict[str, Any]] = {}

    def run(span: int) -> str:
        start = end - dt.timedelta(days=span - 1)
        res = call(op["endpoint"], {**base, pair[0]: fmt_day(start, wb, False), pair[1]: fmt_day(end, we, True)}, key)
        tried[span] = res
        time.sleep(0.4)
        return res["code"]

    if run(7) == "07":
        run(1)
        run(2)
    else:
        for span in (8, 31, 32, 366, 367):
            if run(span) == "07":
                break
    return {"pair": list(pair), "unit": "day", "results": {str(k): v for k, v in sorted(tried.items())}}


def probe_months(op: dict[str, Any], pair: tuple[str, str], key: str, base: dict[str, Any]) -> dict[str, Any]:
    today = dt.date.today()
    tried: dict[int, dict[str, Any]] = {}

    def ym(months_back: int) -> str:
        y, m = today.year, today.month - months_back
        while m <= 0:
            y, m = y - 1, m + 12
        return f"{y:04d}{m:02d}"

    for span in (1, 2, 12, 13):
        res = call(op["endpoint"], {**base, pair[0]: ym(span - 1), pair[1]: ym(0)}, key)
        tried[span] = res
        time.sleep(0.4)
        if res["code"] == "07":
            break
    return {"pair": list(pair), "unit": "month", "results": {str(k): v for k, v in sorted(tried.items())}}


def summarize(entry: dict[str, Any]) -> dict[str, Any]:
    ok = [int(k) for k, v in entry["results"].items() if v["code"] in {"00", "03"}]
    bad = [int(k) for k, v in entry["results"].items() if v["code"] == "07"]
    entry["max_ok"] = max(ok) if ok else None
    entry["min_rejected"] = min(bad) if bad else None
    other = sorted({v["code"] for v in entry["results"].values() if v["code"] not in {"00", "03", "07"}})
    entry["other_codes"] = other
    return entry


def main() -> int:
    out = Path(sys.argv[1])
    only = set(sys.argv[2:])
    key = api_key()
    catalog = json.loads((ROOT / "artifacts" / "catalog.json").read_text(encoding="utf-8"))
    results = []
    for svc in catalog["services"]:
        if only and svc["slug"] not in only:
            continue
        for op in svc["operations"]:
            names = {p.get("name") for p in op.get("request_params", []) or []}
            base = dict(op.get("default_params") or {})
            if "inqryDiv" in names:
                base.setdefault("inqryDiv", "1")
            for pair in DAY_PAIRS + MONTH_PAIRS:
                if pair[0] in names and pair[1] in names:
                    probe = probe_months if pair in MONTH_PAIRS else probe_days
                    entry = summarize(probe(op, pair, key, base))
                    entry.update({"service": svc["slug"], "operation": op["operation"]})
                    results.append(entry)
                    print(svc["slug"], op["operation"], pair[0], "max_ok", entry["max_ok"], "rejected", entry["min_rejected"], entry["other_codes"], flush=True)
                    break
    out.write_text(json.dumps({"probed_at": dt.datetime.now().isoformat(timespec="seconds"), "results": results}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
