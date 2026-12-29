#!/usr/bin/env python3
"""The power California's batteries draw to charge, as a mean over each whole calendar year (chain 1010, item ECO-01).

Energy Research Warehouse (ERW). EIA's demand for California (Form EIA-930, CISO) counts the power the grid's batteries
take when they charge, so the growth of that demand since 2019 holds the growth of the battery fleet. The demand page
keeps EIA's figure as its headline and prints beside it the growth with the charging taken off. This script counts the
charging, so that the page works its figure out from a file and nothing is typed.

    charging of an hour    CAISO's own supply by fuel, the column batteries (positive discharging): where the hour's
                           mean is below zero, that mean with its sign turned, MW; zero in every other hour held
    a year's charging      the mean of the charging over the hours of the Pacific calendar year that the tables hold
    a whole year           one whose hours held are at least 95 of 100 of its hours, the demand growth table's own rule
                           for a year; a year short of that is listed apart and no page reads it

It reads two tables and writes neither: caiso_fuel_supply_history (June 2018 to May 2025) and caiso_fuel_supply (from
June 2025), both CAISO's Today's Outlook, the hour's mean of the twelve 5-minute values. An hour both tables hold is
read from the newer one. A day CAISO's file is short of is in neither table, so the hours are not all there: each year
says how many of its hours it holds, and nothing is filled.

Written (no data lock: nothing under warehouse/output):

    site/data/demand_growth_charging.json    each whole year's mean charging, its hours held and hours in the year;
                                             the years not whole; each table's own source and retrieval lines

    python warehouse/derived/demand_growth_charging.py --in-dir C:/.../warehouse/output [--site-dir site]

The page's figure: with D the demand growth table's average demand of a year and C the year's charging,
100 * ((D - C) of the year / (D - C) of 2019 - 1). Method: docs/methods/demand_growth.md, "California: the whole years
without the batteries' charging".
"""

import argparse
import calendar
import datetime as dt
import json
import os
import sys
from zoneinfo import ZoneInfo

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TABLES = ("caiso_fuel_supply_history", "caiso_fuel_supply")   # the older first: an hour in both is the newer one's
ENTITY = "caiso:ISO"
VARIABLE = "batteries_mw"
TZ = "America/Los_Angeles"
NEAR_YEAR = 0.95


def read(path):
    """One table's hours of the batteries: {hour start (UTC): MW}, and its "# Source" and "# Retrieved" lines.

    The header's comment lines are skipped by their first character at the top of the file only."""
    hours, said, cols = {}, [], None
    with open(path, encoding="utf-8", newline="") as f:
        for line in f:
            if cols is None and line.startswith("#"):
                if line.startswith("# Source") or line.startswith("# Retrieved"):
                    said.append(line[1:].strip())
                continue
            if cols is None:
                cols = line.rstrip("\r\n").split(",")
                e, v, t, x = (cols.index(c) for c in ("entity", "variable", "ts_utc", "value"))
                continue
            if not line.startswith(ENTITY + "," + VARIABLE + ","):
                continue
            r = line.split(",", max(e, v, t, x) + 1)
            if r[e] != ENTITY or r[v] != VARIABLE or r[x] == "":
                continue
            hours[r[t]] = float(r[x])
    return hours, said


def years_of(hours):
    """Each Pacific calendar year's mean charging over the hours held: {year: {charging_mw, hours, hours_in_year}}."""
    tz, by = ZoneInfo(TZ), {}
    for ts, mw in hours.items():
        at = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(tz)
        s = by.setdefault(at.year, [0.0, 0])
        s[0] += -mw if mw < 0 else 0.0
        s[1] += 1
    out = {}
    for y in sorted(by):
        total, n = by[y]
        out[str(y)] = {"charging_mw": round(total / n, 1), "hours": n, "hours_in_year": 8784 if calendar.isleap(y) else 8760}
    return out


def build(in_dir):
    hours, tables = {}, []
    for name in TABLES:
        path = os.path.join(in_dir, name + ".csv")
        got, said = read(path)
        if not got:
            raise SystemExit(f"FAILED: {name} holds no hour of {ENTITY} {VARIABLE}; nothing written")
        hours.update(got)
        tables.append({"table": name, "hours": len(got), "first": min(got), "last": max(got), "said": said})
    years = years_of(hours)
    whole = {y: r for y, r in years.items() if r["hours"] >= NEAR_YEAR * r["hours_in_year"]}
    short = {y: r for y, r in years.items() if y not in whole}
    if not whole:
        raise SystemExit("FAILED: no whole year of charging is held; nothing written")
    return {
        "file": "demand_growth_charging",
        "what": "The power California's batteries draw to charge, MW, as the mean over the hours held of each whole Pacific calendar year: "
                "CAISO's supply by fuel, the batteries' hours below zero with the sign turned, zero in every other hour held.",
        "built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "by": "warehouse/derived/demand_growth_charging.py",
        "entity": ENTITY, "variable": VARIABLE, "tz": TZ, "near_year": NEAR_YEAR,
        "tables": tables, "years": whole, "not_whole": short,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: the batteries' charging in California by whole year, for the demand page")
    ap.add_argument("--in-dir", required=True, help="the folder of the warehouse's tables (read only)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"), help="the site's folder; the file goes to its data/")
    a = ap.parse_args(argv)
    out = build(a.in_dir)
    path = os.path.join(a.site_dir, "data", "demand_growth_charging.json")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"demand_growth_charging: {len(out['years'])} whole years ({', '.join(out['years'])}); not whole: {', '.join(out['not_whole']) or 'none'}; {os.path.getsize(path)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
