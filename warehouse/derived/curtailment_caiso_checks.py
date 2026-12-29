#!/usr/bin/env python3
"""Two checks on California's curtailment figures, for /curtailment to set beside its own (chain 1010, items PRI-13
and PRI-04).

Energy Research Warehouse (ERW). The page reads a file and prints no typed figure, so the two sentences below are
worked out here from tables the warehouse already holds. No request is made and nothing is scaled or filled.

1. The share on the Daily Renewable Report's own output (PRI-13). From January 2026 the page's "share of available
   output" divides by the output of CAISO's Today's Outlook (warehouse/derived/curtailment_shares.py says why). The
   Daily Renewable Report also carries the day's wind and solar output, read for some days of a month and not for
   others, and it is lower. For each calendar month from 2026-01 in which the daily table holds a curtailment figure
   for every day, this file holds the days on which the report's output of both fuels is held too, and

       curtailed MWh / (curtailed MWh + wind and solar output MWh)     over those days only,

   both sides from the report. A year is the same sum over its whole months.

2. How small an hour of curtailment can be (PRI-04). From 2026 CAISO's curtailment is hourly, and "the hours with any
   curtailment" counts an hour with a fraction of a MWh as it counts one with thousands. For each month (the Pacific
   clock) before the month of the table's last hour, this file holds the hours with any curtailment and how many of
   them hold under 1 MWh, wind and solar and every reason added.

Written (no data lock: nothing under warehouse/output):

    site/data/curtailment/caiso_checks.json

    python warehouse/derived/curtailment_caiso_checks.py --in-dir C:/.../warehouse/output [--site-dir site]

Method: docs/methods/curtailment.md, "CAISO's two output sources disagree in 2026" and "What it is worth".
"""

import argparse
import calendar
import csv
import json
import os
import sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DAILY = "caiso_curtailment_daily"
HOURLY = "caiso_curtailment_intervals"
REPORT = "caiso:daily_renewable_report"
FIRST = "2026-01"
CURTAILED = ("curtailed_solar_mwh", "curtailed_wind_mwh")
OUTPUT = ("solar_generation_mwh", "wind_generation_mwh")
SMALL_MWH = 1.0
SAID = ("Retrieved:", "File holds")


def rows_of(path):
    """The table's rows as dicts and the header lines that say when it was retrieved and what it holds. The comment
    lines are skipped at the top of the file only."""
    said = []
    f = open(path, encoding="utf-8", newline="")
    pos = 0
    while True:
        pos = f.tell()
        line = f.readline()
        if not line.startswith("#"):
            break
        text = line[1:].strip()
        if text.startswith(SAID):
            said.append(text)
    f.seek(pos)
    return csv.DictReader(f), said, f


def pacific(ts):
    """The Pacific clock's (YYYY-MM-DD HH) of a UTC hour. US rule since 2007: daylight time from the second Sunday of
    March to the first Sunday of November, changing at 10:00 and 09:00 UTC."""
    t = datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)

    def sunday(month, nth):
        d = datetime(t.year, month, 1, tzinfo=timezone.utc)
        d += timedelta(days=(6 - d.weekday()) % 7 + 7 * (nth - 1))
        return d

    start, end = sunday(3, 2) + timedelta(hours=10), sunday(11, 1) + timedelta(hours=9)
    return t - timedelta(hours=7 if start <= t < end else 8)


def report_share(in_dir):
    reader, said, f = rows_of(os.path.join(in_dir, DAILY + ".csv"))
    by = {}
    with f:
        for r in reader:
            if r["entity"] != "caiso:ISO" or r["ts_utc"][:7] < FIRST or r["source"] != REPORT:
                continue
            if r["variable"] in CURTAILED or r["variable"] in OUTPUT:
                by.setdefault(r["ts_utc"][:10], {})[r["variable"]] = float(r["value"])
    months = {}
    for m in sorted({d[:7] for d in by}):
        in_month = calendar.monthrange(int(m[:4]), int(m[5:7]))[1]
        days = [d for d in by if d.startswith(m) and all(v in by[d] for v in CURTAILED)]
        if len(days) < in_month:
            continue        # a month still running, or one with a day of curtailment missing: not written
        both = [d for d in days if all(v in by[d] for v in OUTPUT)]
        cur = sum(by[d][v] for d in both for v in CURTAILED)
        out = sum(by[d][v] for d in both for v in OUTPUT)
        if not both or cur + out <= 0:
            continue
        months[m] = {"days_held": len(both), "days_in_month": in_month, "curtailed_mwh": round(cur, 3), "output_mwh": round(out, 3), "share_pct": round(100 * cur / (cur + out), 2)}
    years = {}
    for y in sorted({m[:4] for m in months}):
        ms = [m for m in months if m.startswith(y)]
        cur, out = sum(months[m]["curtailed_mwh"] for m in ms), sum(months[m]["output_mwh"] for m in ms)
        years[y] = {"months": len(ms), "first_month": ms[0], "last_month": ms[-1], "days_held": sum(months[m]["days_held"] for m in ms),
                    "days_in_period": sum(months[m]["days_in_month"] for m in ms), "share_pct": round(100 * cur / (cur + out), 2)}
    return {"months": months, "years": years}, said


def small_hours(in_dir):
    reader, said, f = rows_of(os.path.join(in_dir, HOURLY + ".csv"))
    hours = {}
    with f:
        for r in reader:
            if r["freq"] != "PT1H" or r["entity"] != "caiso:ISO" or not (r["variable"].startswith("curtailed_") and r["variable"].endswith("_mwh")):
                continue
            hours[r["ts_utc"]] = hours.get(r["ts_utc"], 0.0) + float(r["value"])
    if not hours:
        raise RuntimeError(f"{HOURLY}: no hourly row of curtailment; nothing written")
    last_month = pacific(max(hours)).strftime("%Y-%m")
    months = {}
    for ts, v in hours.items():
        m = pacific(ts).strftime("%Y-%m")
        if m >= last_month or v <= 0:
            continue        # the month of the last hour is still running
        rec = months.setdefault(m, {"hours_any": 0, "hours_small": 0})
        rec["hours_any"] += 1
        rec["hours_small"] += 1 if v < SMALL_MWH else 0
    months = {m: months[m] for m in sorted(months)}
    years = {}
    for y in sorted({m[:4] for m in months}):
        ms = [m for m in months if m.startswith(y)]
        years[y] = {"months": len(ms), "first_month": ms[0], "last_month": ms[-1], "hours_any": sum(months[m]["hours_any"] for m in ms), "hours_small": sum(months[m]["hours_small"] for m in ms)}
    return {"small_mwh": SMALL_MWH, "months": months, "years": years}, said


def build(in_dir):
    share, said_daily = report_share(in_dir)
    small, said_hourly = small_hours(in_dir)
    if not share["months"]:
        raise RuntimeError(f"{DAILY}: no whole month from {FIRST} with the report's output; nothing written")
    return {
        "what": "ERW: two checks on California's curtailment figures. report_share: the share of available wind and solar "
                "output curtailed when the output is the Daily Renewable Report's own, over the days of each whole month "
                "from 2026-01 on which the report's output is held. small_hours: of the hours with any curtailment in "
                "CAISO's hourly file, how many hold under 1 MWh. Written by warehouse/derived/curtailment_caiso_checks.py; "
                "nothing is scaled or filled.",
        "daily_table": DAILY, "hourly_table": HOURLY,
        "source": "California ISO, Daily Renewable Report, https://www.caiso.com/library/daily-renewable-reports",
        "report_share": share, "small_hours": small,
        "said": [f"{DAILY}: {'; '.join(said_daily)}", f"{HOURLY}: {'; '.join(said_hourly)}"],
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds caiso_curtailment_daily.csv and caiso_curtailment_intervals.csv")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    try:
        out = build(args.in_dir)
    except (OSError, RuntimeError, KeyError, ValueError) as exc:
        print(f"curtailment_caiso_checks: FAILED: {exc}", file=sys.stderr)
        return 1
    path = os.path.join(args.site_dir, "data", "curtailment", "caiso_checks.json")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    rs, sh = out["report_share"], out["small_hours"]
    print(f"curtailment_caiso_checks: {len(rs['months'])} months of the report's share, {len(sh['months'])} months of small hours -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
