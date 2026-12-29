#!/usr/bin/env python3
"""The event study's interval tested on ordinary days (chain 1010, item ECO-03).

Energy Research Warehouse (ERW). The event pages give a pooled effect with a 95 percent interval from a regression that
treats each day as an independent draw (warehouse/derived/event_study.py, robust HC1 standard errors). Demand on one
day is close to demand on the day before, and a year's level differs from the two years before it, so the interval is
too narrow. This script measures by how much: it runs the same estimator on ordinary stretches of days, where no
event is, and counts how often the interval excludes zero. An interval that was what it says would exclude zero in
about 5 of 100 such stretches.

    python warehouse/derived/event_study_placebo.py --in-dir <the folder of the ERW's tables> [--site-dir site]

It only READS eia930_daily_demand.csv (EIA, Form EIA-930, daily demand by balancing authority, MWh, EIA's Eastern day,
from 2019) and writes one small file, site/data/event_study_placebo.json. No request, no model, no table written.

The test, for each of the eight series the event pages estimate on (the seven grids and the Lower 48) and each stretch
length (10 and 18 days: Winter Storm Uri's window is 18 days, and three of the nine windows are 10):

- a stretch is every run of that many days in a row; its baseline days are the same weekday 364 and 728 days earlier,
  the rule eight of the nine event windows use;
- a stretch is ordinary when neither it nor its baseline days touch one of the nine event windows, and it is used when
  every one of its days and baseline days is held (nothing is filled in);
- the estimator is event_study.estimate, the pages' own: the pooled effect of the stretch's days, the day of the week
  and the baseline years' effects, HC1 standard errors, the interval the estimate give or take 1.96 standard errors;
- counted: the stretches whose interval excludes zero. Stretches that start one day apart share most of their days,
  so the same count is given over stretches that do not overlap (each starts where the last one ended).
"""

import argparse
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import event_study as es  # noqa: E402  (the estimator the table and the pages use)

TABLE = "eia930_daily_demand"
OUT_NAME = "event_study_placebo.json"
LENGTHS = (10, 18)
OFFSETS = (364, 728)
GRIDS = {"ciso": "CISO", "erco": "ERCO", "isne": "ISNE", "miso": "MISO", "nyis": "NYIS", "pjm": "PJM", "swpp": "SWPP", "us48": "US48"}


def day(s):
    return dt.date.fromisoformat(s)


def read(path):
    """({grid: {date: MWh}}, the table's own header lines) for the eight series' daily demand."""
    want = {f"eia930:{code}": g for g, code in GRIDS.items()}
    out, head = {g: {} for g in GRIDS}, []
    with open(path, encoding="utf-8", newline="") as f:
        cols = None
        for line in f:
            if line.startswith("#"):
                head.append(line.rstrip("\r\n"))
                continue
            p = line.rstrip("\r\n").split(",")
            if cols is None:
                cols = {c: i for i, c in enumerate(p)}
                continue
            g = want.get(p[cols["entity"]])
            if g and p[cols["variable"]] == "demand_mwh" and p[cols["value"]] != "":
                out[g][day(p[cols["ts_utc"]][:10])] = float(p[cols["value"]])
    return out, head


def event_days():
    """Every day of the nine event windows."""
    days = set()
    for a, b in es.WINDOWS.values():
        d = day(a)
        while d <= day(b):
            days.add(d)
            d += dt.timedelta(days=1)
    return days


def stretch(series, start, n, events):
    """(dates, values, is-a-stretch-day) of the stretch that starts on `start` and its baseline days, or a word for why
    it is not used: "event" (it or its baseline touches an event window) or "gap" (a day is not held)."""
    own = [start + dt.timedelta(days=i) for i in range(n)]
    base = [d - dt.timedelta(days=o) for o in OFFSETS for d in own]
    if any(d in events for d in own + base):
        return "event"
    if any(d not in series for d in own + base):
        return "gap"
    days = base + own
    return [d.isoformat() for d in days], [series[d] for d in days], [False] * len(base) + [True] * n


def excludes_zero(fit):
    p = fit["pooled"]
    return abs(p["estimate"]) > es.Z * p["se"]


def run(series, n, events):
    """Counts for one grid and one length, over every start day and over stretches that do not overlap."""
    first, last = min(series), max(series)
    out = {"stretches": 0, "excludes_zero": 0, "left_out_event": 0, "left_out_gap": 0,
           "apart": {"stretches": 0, "excludes_zero": 0, "days": 0, "days_exclude_zero": 0}, "first_start": None, "last_start": None}
    d, free = first + dt.timedelta(days=max(OFFSETS)), None
    while d + dt.timedelta(days=n - 1) <= last:
        got = stretch(series, d, n, events)
        if isinstance(got, str):
            out["left_out_" + got] += 1
        else:
            fit = es.estimate(*got)
            hit = excludes_zero(fit)
            out["stretches"] += 1
            out["excludes_zero"] += hit
            out["first_start"] = out["first_start"] or d.isoformat()
            out["last_start"] = d.isoformat()
            if free is None or d >= free:
                out["apart"]["stretches"] += 1
                out["apart"]["excludes_zero"] += hit
                # each day's own interval (the dots of the page's chart), every day counted once
                out["apart"]["days"] += len(fit["days"])
                out["apart"]["days_exclude_zero"] += sum(abs(x["estimate"]) > es.Z * x["se"] for x in fit["days"])
                free = d + dt.timedelta(days=n)
        d += dt.timedelta(days=1)
    return out


def build(path, now=None):
    series, head = read(path)
    events = event_days()
    by_length = {}
    for n in LENGTHS:
        grids = {g: run(series[g], n, events) for g in GRIDS}
        tot = {k: sum(v[k] for v in grids.values()) for k in ("stretches", "excludes_zero", "left_out_event", "left_out_gap")}
        tot["apart"] = {k: sum(v["apart"][k] for v in grids.values()) for k in ("stretches", "excludes_zero", "days", "days_exclude_zero")}
        if not tot["stretches"]:
            raise SystemExit(f"{path}: no ordinary stretch of {n} days could be made")
        tot["share_pct"] = round(100 * tot["excludes_zero"] / tot["stretches"], 2)
        tot["apart"]["share_pct"] = round(100 * tot["apart"]["excludes_zero"] / tot["apart"]["stretches"], 2)
        tot["apart"]["days_share_pct"] = round(100 * tot["apart"]["days_exclude_zero"] / tot["apart"]["days"], 2)
        for v in grids.values():
            v["share_pct"] = round(100 * v["excludes_zero"] / v["stretches"], 2) if v["stretches"] else None
            v["apart"]["share_pct"] = round(100 * v["apart"]["excludes_zero"] / v["apart"]["stretches"], 2) if v["apart"]["stretches"] else None
        by_length[str(n)] = {"all": tot, "grids": grids}
    return {
        "what": "How often the event study's 95 percent interval excludes zero on ordinary stretches of days, where no event is (chain 1010, item ECO-03)",
        "built_at": (now or dt.datetime.now(dt.timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "table": TABLE,
        "table_header": [h for h in head if h.startswith("# Retrieved:") or h.startswith("# Rebuilt")],
        "source": "U.S. Energy Information Administration, Form EIA-930, daily demand by balancing authority, https://www.eia.gov/electricity/gridmonitor/",
        "spec": es.SPEC,
        "day": "EIA's Eastern day (the event pages use each grid's local day)",
        "baseline_offsets_days": list(OFFSETS),
        "lengths": list(LENGTHS),
        "grids": GRIDS,
        "event_windows_left_out": {k: list(v) for k, v in es.WINDOWS.items()},
        "expected_share_pct": 5,
        "by_length": by_length,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds eia930_daily_demand.csv (it is only read)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    a = ap.parse_args()
    path = os.path.join(a.in_dir, TABLE + ".csv")
    if not os.path.exists(path):
        print(f"{path} is not there: nothing written", file=sys.stderr)
        return 1
    out = build(path)
    target = os.path.join(a.site_dir, "data", OUT_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    for n, b in out["by_length"].items():
        t = b["all"]
        print(f"{n} days: {t['excludes_zero']} of {t['stretches']} stretches exclude zero ({t['share_pct']} percent); not overlapping: {t['apart']['excludes_zero']} of {t['apart']['stretches']} ({t['apart']['share_pct']}); single days {t['apart']['days_exclude_zero']} of {t['apart']['days']} ({t['apart']['days_share_pct']})")
        print("   ", "; ".join(f"{g} {v['excludes_zero']}/{v['stretches']} ({v['share_pct']}), apart {v['apart']['excludes_zero']}/{v['apart']['stretches']}" for g, v in b["grids"].items()))
    print(f"{target}: {os.path.getsize(target):,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
