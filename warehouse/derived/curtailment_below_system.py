#!/usr/bin/env python3
"""ERW: curtailment below the system level, by place and hour, for CAISO and SPP: the page file of /curtailment's section
"Below the system" (chain 870, session 17080, Samuel's part A of 11 December 2026).

    python warehouse/derived/curtailment_below_system.py                       # site/data/curtailment/below_system.json
    python warehouse/derived/curtailment_below_system.py --in-dir DIR --out F  # read the tables from DIR, write F

What each operator publishes below its system (chain 870's search of both operators' public reports, 11 December 2026):

  CAISO  no place. Its reason is the nearest thing: "local" curtailment relieves congestion on a particular part of the
         grid, "system" curtailment an oversupply of the whole. Held in caiso_curtailment_intervals: 5-minute MW to
         31 December 2025 (Production and curtailments data), hourly MWh by kind from 1 January 2026 (Daily Renewable
         Report). Checked: from 1 January to 1 May 2025 the table gives local 1,797,703.8 MWh and system 500,657.6 MWh;
         CAISO's own report of 1 May 2025 gives 1,797,704 (LocalEconomic 1,797,072 and LocalSelfSchCut 632) and
         500,658 (SystemEconomic). The check is made again here from the table each run, against those figures.
  SPP    its balancing authority areas: SPP, and SWPW since its western expansion of April 2026 (spp_curtailment_hourly,
         internal: its 2025 mean is 4.2 percent below SPP's market monitor's, while 2024 agrees within 0.3 percent, so
         it is not yet matched). Its block is marked internal; the page draws it only in the internal view.

The file holds, for each, the last twelve complete months the table holds: by month and place (MWh), and by hour of the
day (the mean MWh in that clock hour over the days held), in the operator's own clock. No price, no model call, no request.
"""
import argparse
import datetime as dt
import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import iso_prices as ip  # noqa: E402

OUT = os.path.join(ROOT, "site", "data", "curtailment", "below_system.json")
CAISO_T, SPP_T = "caiso_curtailment_intervals", "spp_curtailment_hourly"
# CAISO's report of 1 May 2025, year to date (https://www.caiso.com/documents/wind-solar-real-time-dispatch-curtailment-report-may-01-2025.pdf)
CAISO_CHECK = dict(first="2025-01-01", last="2025-05-01", local=1797072 + 632, system=500658, total=2298361,
                   source="CAISO, Wind and Solar Curtailment May 01, 2025 (the daily report's year-to-date table: LocalEconomic "
                          "1,797,072, LocalSelfSchCut 632, SystemEconomic 500,658, TOTAL 2,298,361 MWh)",
                   url="https://www.caiso.com/documents/wind-solar-real-time-dispatch-curtailment-report-may-01-2025.pdf")
# SPP's Market Monitoring Unit, State of the Market 2025, page 53: average hourly curtailments
# (2024's 1,483 MW is before this table's first day, 1 January 2025: the daily table gives 1,487 for it, in the method note)
SPP_CHECK = dict(mw={"2025": 1382},
                 source="SPP Market Monitoring Unit, State of the Market 2025, page 53 (\"falling to 1,382 MW from 1,483 MW in 2024\")",
                 url="https://www.spp.org/documents/76798/2025_annual_state_of_the_market_report.pdf")


def read(in_dir, name, usecols):
    p = os.path.join(in_dir, name + ".csv")
    skip = 0
    with open(p, encoding="utf-8") as f:
        for ln in f:
            if not ln.startswith("#"):
                break
            skip += 1
    retrieved = next((ln.split("Retrieved: ")[1].split(" ")[0] for ln in open(p, encoding="utf-8") if ln.startswith("# Retrieved: ")), "")
    return pd.read_csv(p, skiprows=skip, usecols=usecols), retrieved


def last_twelve(last_day):
    """The twelve complete months ending before the month of last_day (a month is complete when its last day is held)."""
    end = pd.Timestamp(last_day)
    m = end.to_period("M") if (end + pd.Timedelta(days=1)).month != end.month else end.to_period("M") - 1
    return [str(m - i) for i in range(11, -1, -1)]


def caiso_block(in_dir):
    df, got = read(in_dir, CAISO_T, ["variable", "ts_utc", "value", "freq"])
    t = pd.to_datetime(df["ts_utc"], utc=True).dt.tz_convert("America/Los_Angeles").dt.tz_localize(None)
    df = df.assign(local_ts=t)
    reason = df["variable"].str.extract(r"_(local|system)_mwh?$")[0]
    df = df.assign(reason=reason.fillna("none"))
    five = df["freq"] == "PT5M"
    hourly = df["freq"] == "PT1H"
    df = df.assign(mwh=df["value"].where(~five, df["value"] * 5 / 60))
    days = df[df["freq"] == "P1D"]
    day_held = sorted(set(pd.to_datetime(days["ts_utc"]).dt.strftime("%Y-%m-%d")))
    # the check, from the table, against CAISO's published year to date
    c = df[(five | hourly) & (df["local_ts"] >= CAISO_CHECK["first"]) & (df["local_ts"] < pd.Timestamp(CAISO_CHECK["last"]) + pd.Timedelta(days=1))]
    got_local, got_system = float(c[c.reason == "local"].mwh.sum()), float(c[c.reason == "system"].mwh.sum())
    check = dict(CAISO_CHECK, table_local=round(got_local, 1), table_system=round(got_system, 1), table_total=round(float(c.mwh.sum()), 1))
    check["matches"] = abs(round(got_local) - check["local"]) <= 1 and abs(round(got_system) - check["system"]) <= 1 and abs(round(check["table_total"]) - check["total"]) <= 1
    months = last_twelve(day_held[-1])
    w = df[(five | hourly) & df["local_ts"].dt.strftime("%Y-%m").isin(months)]
    w = w.assign(m=w["local_ts"].dt.strftime("%Y-%m"), h=w["local_ts"].dt.hour)
    by_month = {m: {r: round(float(w[(w.m == m) & (w.reason == r)].mwh.sum()), 1) for r in ("local", "system", "none")} for m in months}
    n_days = len([d for d in day_held if d[:7] in months])
    by_hour = {r: [round(float(w[(w.reason == r) & (w.h == h)].mwh.sum()) / n_days, 1) if n_days else None for h in range(24)] for r in ("local", "system")}
    return dict(table=CAISO_T, retrieved=got, license="public", internal=False, clock="Pacific clock time (America/Los_Angeles), with daylight saving time",
                place="CAISO publishes no curtailment by place. Its reason is the nearest: local curtailment relieves congestion on a part of the grid, system curtailment an oversupply of the whole.",
                months=months, days_held=n_days, by_month=by_month, by_hour_mwh=by_hour, check=check)


def spp_block(in_dir):
    df, got = read(in_dir, SPP_T, ["entity", "variable", "ts_utc", "value"])  # in_dir: analysis_internal (--spp-dir)
    t = pd.to_datetime(df["ts_utc"], utc=True).dt.tz_convert("America/Chicago").dt.tz_localize(None)
    df = df.assign(local_ts=t, baa=df["entity"].str.split(":").str[1])
    tot = df[df["variable"].isin(["curtailed_wind_mwh", "curtailed_solar_mwh"])]
    hours = tot.groupby("baa")["ts_utc"].nunique()
    last = str(tot["local_ts"].max().date())
    months = last_twelve(last)
    w = tot[tot["local_ts"].dt.strftime("%Y-%m").isin(months)].assign(m=lambda x: x["local_ts"].dt.strftime("%Y-%m"), h=lambda x: x["local_ts"].dt.hour)
    baas = sorted(w["baa"].unique())
    # a month with no hour of an area held is null, not zero (SWPW is an area only since April 2026)
    by_month = {b: {m: (round(float(x["value"].sum()), 1) if len(x := w[(w.baa == b) & (w.m == m)]) else None) for m in months} for b in baas}
    by_hour = {}
    for b in baas:
        x = w[w.baa == b]
        n = x.assign(d=x["local_ts"].dt.strftime("%Y-%m-%d"))["d"].nunique()
        by_hour[b] = [round(float(x[x.h == h]["value"].sum()) / n, 1) if n else None for h in range(24)]
    # the check, from this table, against SPP's market monitor: redispatch plus manual, BAA SPP, the year's mean MW an hour
    chk = {}
    for y, mw in SPP_CHECK["mw"].items():
        x = df[(df.baa == "SPP") & (df["ts_utc"].str[:4] == y) & df["variable"].str.contains("_(?:redispatch|manual)_mwh$")]
        n = x["ts_utc"].nunique()
        hrs = 8784 if y in ("2024", "2028") else 8760
        chk[y] = dict(monitor_mw=mw, hours_held=int(n), hours_in_year=hrs,
                      # the mean over the hours held, written only when 99 percent of the year's hours are held
                      table_mw=round(float(x["value"].sum()) / n, 1) if n >= 0.99 * hrs else None)
    return dict(table=SPP_T, retrieved=got, license="public", internal=True, clock="Central clock time (America/Chicago), with daylight saving time",
                place="SPP publishes its curtailment by balancing authority area: SPP, and SWPW since April 2026. No zone, node or county.",
                months=months, hours_held={b: int(v) for b, v in hours.items()}, by_month_mwh=by_month, by_hour_mwh=by_hour,
                check=dict(SPP_CHECK, years=chk, matches=all(v["table_mw"] is not None and abs(v["table_mw"] - v["monitor_mw"]) / v["monitor_mw"] < 0.01 for v in chk.values())))


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: curtailment below the system level, the page file")
    ap.add_argument("--in-dir", default=ip.OUT_DIR)
    ap.add_argument("--spp-dir", default=os.path.join(ip.OUT_DIR, "analysis_internal"),
                    help="where spp_curtailment_hourly is (internal: warehouse/output/analysis_internal)")
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args(argv)
    doc = dict(built=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), built_by="warehouse/derived/curtailment_below_system.py",
               method="docs/methods/curtailment.md", caiso=caiso_block(a.in_dir), spp=spp_block(a.spp_dir))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, separators=(",", ":"))
        f.write("\n")
    os.replace(a.out + ".tmp", a.out)
    c, s = doc["caiso"], doc["spp"]
    print(f"{os.path.basename(a.out)}: CAISO {c['months'][0]} to {c['months'][-1]}, check matches {c['check']['matches']}; "
          f"SPP {s['months'][0]} to {s['months'][-1]}, BAAs {list(s['by_month_mwh'])}, check {s['check']['years']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
