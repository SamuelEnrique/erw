#!/usr/bin/env python3
"""The corrections the ERW has made to its own tables, as the page /data lists them: the day, the table, what was
wrong, and one figure before and after (chain 1010, item LIB-12, session 49101).

Energy Research Warehouse (ERW). A correction is a change of the ERW's own rule that moved figures already
published; a fault in a publisher's data is in the register of known data faults instead. Each entry below says the
day, the tables and what was wrong in words, and names one figure; this script works that figure out both ways from
files on the machine, so the page prints no number a person typed:

  spp_curtailment_total   24 December 2026 (session 41101). A fuel's total added SPP's "curtailed for energy" to
                          redispatch and manual, though redispatch already holds it. The figure: SPP's wind and solar
                          curtailment in 2024, TWh, from spp_curtailment_daily: redispatch plus manual plus
                          "curtailed for energy" (before), and the table's totals (after).
  california_co2_rate     22 December 2026 (session 30078). From 12 December 2023 to 15 December 2025 EIA's natural
                          gas for California also held geothermal, biomass and battery charging. The figure:
                          California's CO2 per MWh generated in May 2025, kg, from EIA's saved extract: EIA's own CO2
                          over EIA's net generation, hour as EIA stamps it (before, what the table held), and the
                          rebuilt rate on CAISO's own gas and generation with the builder's own functions
                          (caiso_join.true_hours and rebuilt_hours, the window file of the repository) (after).

It reads spp_curtailment_daily.csv from the folder given and EIA's extract for California as the emissions connector
saved it (warehouse/raw/eia930_emissions/<run>/CISO_hours.csv). It asks nothing of any server and writes no table.
A figure that cannot be worked out stops the run: nothing is written.

Written (no data lock: nothing under warehouse/output):

    site/data/corrections.json

    python warehouse/derived/corrections.py --tables C:/.../warehouse/output --extract C:/.../CISO_hours.csv [--site-dir site]

Methods: docs/methods/curtailment.md and docs/methods/eia930_caiso_break.md.
"""

import argparse
import csv
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SPP_YEAR = "2024"
CA_MONTH = "2025-05"


def words(day):
    y, m, d = day[:10].split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def spp(tables, year=SPP_YEAR):
    """SPP's wind and solar curtailment of a year, TWh: (with "curtailed for energy" added again, the table's totals)."""
    tot = {"total": 0.0, "redispatch": 0.0, "manual": 0.0, "economic": 0.0}
    with open(os.path.join(tables, "spp_curtailment_daily.csv"), encoding="utf-8", newline="") as f:
        lines, started = [], False
        for line in f:
            if not started and line.startswith("#"):
                continue
            started = True
            lines.append(line)
    for r in csv.DictReader(lines):
        if r["entity"] != "spp:SPP" or r["ts_utc"][:4] != year or not r["value"]:
            continue
        part = r["variable"].split("_")  # curtailed_<fuel>_mwh, or curtailed_<fuel>_<kind>_mwh
        tot["total" if len(part) == 3 else part[2]] += float(r["value"])
    if not tot["total"] > 0 or abs(tot["redispatch"] + tot["manual"] - tot["total"]) > 1.0:
        raise RuntimeError(f"spp_curtailment_daily: the totals of {year} are not redispatch plus manual; nothing written")
    return (tot["redispatch"] + tot["manual"] + tot["economic"]) / 1e6, tot["total"] / 1e6


def california(extract, month=CA_MONTH):
    """California's kg of CO2 per MWh generated in a month: (EIA's own, the hours as EIA stamps them; rebuilt), and the
    rebuilt window's first and last Pacific day."""
    import pandas as pd
    sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
    import caiso_join as cj
    import eia930_emissions as em
    raw = em.read_extract(extract)
    x = raw.set_index(pd.to_datetime(raw["ts_utc"], utc=True))
    a = pd.Timestamp(month + "-01", tz="UTC")
    b = a + pd.offsets.MonthBegin(1)

    def rate(f):
        s = f[(f.index >= a) & (f.index < b)]
        co2, mwh = pd.to_numeric(s["co2_emissions_generated"], errors="coerce"), pd.to_numeric(s["net_generation_mwh"], errors="coerce")
        ok = co2.notna() & (mwh > 0)
        if int(ok.sum()) != int((b - a) / pd.Timedelta(hours=1)):
            raise RuntimeError(f"{month}: {int(ok.sum())} hours hold both CO2 and generation, not the whole month; nothing written")
        return float(co2[ok].sum() * 1000 / mwh[ok].sum())

    first = pd.Timestamp(cj.REBUILT_FROM).tz_convert("America/Los_Angeles").strftime("%Y-%m-%d")
    last = (pd.Timestamp(cj.JOIN) - pd.Timedelta(hours=1)).tz_convert("America/Los_Angeles").strftime("%Y-%m-%d")
    return rate(x), rate(cj.rebuilt_hours(cj.true_hours(x))), first, last


def build(tables, extract):
    s_old, s_new = spp(tables)
    c_old, c_new, first, last = california(extract)
    rows = [
        {"id": "spp_curtailment_total", "day": "2026-12-24", "tables": ["spp_curtailment_daily"],
         "wrong": "A fuel's total counted SPP's \"curtailed for energy\" twice: it is a part of redispatch, and the total is redispatch plus manual.",
         "of": f"SPP's wind and solar curtailment in {SPP_YEAR}", "unit": "TWh", "decimals": 2, "old": round(s_old, 4), "new": round(s_new, 4),
         "note": "curtailment"},
        {"id": "california_co2_rate", "day": "2026-12-22", "tables": ["carbon_intensity_hourly", "carbon_intensity_daily", "carbon_intensity_monthly"],
         "wrong": f"From {words(first)} to {words(last)} EIA's natural gas for California also held geothermal, biomass and battery charging, so "
                  "California's CO2 rate was too high. It is rebuilt on CAISO's own gas for those days.",
         "of": f"California's CO2 per MWh generated in {MONTHS[int(CA_MONTH[5:]) - 1]} {CA_MONTH[:4]}", "unit": "kg per MWh", "decimals": 1,
         "old": round(c_old, 4), "new": round(c_new, 4), "period": {"first": first, "last": last}, "note": "eia930_caiso_break"},
    ]
    for r in rows:
        r["day_words"] = words(r["day"])
        if f"{r['old']:.{r['decimals']}f}" == f"{r['new']:.{r['decimals']}f}":
            raise RuntimeError(f"{r['id']}: the figure before and after is the same; nothing written")
    return {
        "what": "ERW: corrections to its own tables, newest first: the day, the tables, what was wrong, and one figure "
                "before and after. Worked out by warehouse/derived/corrections.py from spp_curtailment_daily and from "
                "EIA's saved extract for California with CAISO's own hours; a fault in a publisher's data is in the "
                "register of known data faults instead.",
        "by": "warehouse/derived/corrections.py",
        "rows": sorted(rows, key=lambda r: r["day"], reverse=True),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--tables", required=True, help="the folder that holds spp_curtailment_daily.csv")
    ap.add_argument("--extract", required=True, help="EIA's extract for California, CISO_hours.csv, as the emissions connector saved it")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    for p in (os.path.join(args.tables, "spp_curtailment_daily.csv"), args.extract):
        if not os.path.exists(p):
            print(f"{p} is not there; nothing written", file=sys.stderr)
            return 1
    out = build(args.tables, args.extract)
    target = os.path.join(args.site_dir, "data", "corrections.json")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    for r in out["rows"]:
        print(r["day"], ", ".join(r["tables"]), "|", r["of"], "|", r["old"], "to", r["new"], r["unit"])
    print(f"written {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
