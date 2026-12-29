#!/usr/bin/env python3
"""Natural gas's share of California's generation on CAISO's own supply by fuel, year by year (chain 1010, item ECO-02).

Energy Research Warehouse (ERW). The energy mix page draws California from EIA's file (Form EIA-930) for every month
to November 2025 but the months of the hydro gap, and from CAISO's own supply from January 2026. From 12 December 2023
to 15 December 2025 EIA's natural gas for California also held geothermal and biomass plants and battery charging
(docs/methods/eia930_caiso_break.md), and before that EIA's total is smaller than CAISO's own, so gas's share reads
higher on the page than on CAISO's own supply. The page says so beside California's chart, with the share on CAISO's
own supply. This script counts that share, so that the page works its sentence out from a file and nothing is typed.

    an hour used         one in which CAISO's file holds all twelve of its sources and its imports, as the mix tables
                         ask of CAISO's hours (an hour short of a source is absent, never filled)
    generation           the sum of the twelve sources, batteries net (below zero when they charge), imports left out:
                         the mix tables' net generation on CAISO's side
    a year               the Pacific months of that year that the mix page's own file holds for California
                         (site/data/mix/caiso.json), so that "2025" here is the page's 2025: January to November
    written              when the hours used are at least 95 of 100 of the hours of those months

It reads two tables and writes neither: caiso_fuel_supply_history (June 2018 to May 2025) and caiso_fuel_supply (from
June 2025), both CAISO's Today's Outlook, the hour's mean of the twelve 5-minute values. An hour both hold is read from
the newer one.

Written (no data lock: nothing under warehouse/output):

    site/data/mix_caiso_own.json    each year's share of natural gas, its hours and months, the page's own share of
                                    the same year beside it, and each table's own source and retrieval lines

    python warehouse/derived/mix_caiso_own_shares.py --in-dir C:/.../warehouse/output [--site-dir site]

The mix tables themselves still hold EIA's figures for those months (warehouse/derived/mix_profile.py): reading CAISO's
own supply there is for the owner to rule on.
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
SOURCES = ("batteries_mw", "biogas_mw", "biomass_mw", "coal_mw", "geothermal_mw", "large_hydro_mw", "natural_gas_mw",
           "nuclear_mw", "other_mw", "small_hydro_mw", "solar_mw", "wind_mw")   # caiso_join.OWN
NEEDED = SOURCES + ("imports_mw",)                                              # caiso_join.ALL
GAS = "natural_gas_mw"
TZ = "America/Los_Angeles"
NEAR = 0.95
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")


def read(path):
    """One table's hours: {hour start (UTC): {variable: MW}}, and its "# Source" and "# Retrieved" lines.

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
            r = line.split(",", max(e, v, t, x) + 1)
            if r[e] != ENTITY or r[v] not in NEEDED or r[x] == "":
                continue
            hours.setdefault(r[t], {})[r[v]] = float(r[x])
    return hours, said


def by_month(hours):
    """{Pacific month "YYYY-MM": [gas MWh, generation MWh, hours used]} over the hours that hold every source."""
    tz, out = ZoneInfo(TZ), {}
    for ts, row in hours.items():
        if any(k not in row for k in NEEDED):
            continue
        at = dt.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).astimezone(tz)
        s = out.setdefault(at.strftime("%Y-%m"), [0.0, 0.0, 0])
        s[0] += row[GAS]
        s[1] += sum(row[k] for k in SOURCES)
        s[2] += 1
    return out


def hours_in(month):
    """The hours of a Pacific calendar month, its clock changes counted."""
    tz = ZoneInfo(TZ)
    y, m = int(month[:4]), int(month[5:])
    a = dt.datetime(y, m, 1, tzinfo=tz)
    b = dt.datetime(y + (m == 12), m % 12 + 1, 1, tzinfo=tz)
    return round((b.astimezone(dt.timezone.utc) - a.astimezone(dt.timezone.utc)).total_seconds() / 3600)


def years_of(months, page):
    """Each year of the page's file, over the months the page holds for it: {year: {...}} and the years not written."""
    whole, short = {}, {}
    for y in sorted(page["years"]):
        ms = sorted(m for m in page["months"] if m.startswith(y + "-"))
        if not ms:
            continue
        gas = sum(months[m][0] for m in ms if m in months)
        gen = sum(months[m][1] for m in ms if m in months)
        used = sum(months[m][2] for m in ms if m in months)
        due = sum(hours_in(m) for m in ms)
        run = int(ms[-1][5:]) - int(ms[0][5:]) + 1 == len(ms)      # the months held follow one another
        row = {"months": len(ms), "first_month": ms[0], "last_month": ms[-1],
               "named": y if len(ms) == 12 else f"{MONTHS[int(ms[0][5:]) - 1]} to {MONTHS[int(ms[-1][5:]) - 1]} {y}" if run else f"{len(ms)} months of {y}",
               "hours": used, "hours_in_months": due,
               "page_side": page["years"][y].get("side"), "page_natural_gas_share_pct": page["years"][y].get("natural_gas_share_pct")}
        if used >= NEAR * due and gen > 0:
            whole[y] = dict(row, natural_gas_share_pct=round(100 * gas / gen, 2), natural_gas_mwh=round(gas), generation_mwh=round(gen))
        else:
            short[y] = row
    return whole, short


def build(in_dir, site_dir):
    with open(os.path.join(site_dir, "data", "mix", "caiso.json"), encoding="utf-8") as f:
        page = json.load(f)
    hours, tables = {}, []
    for name in TABLES:
        got, said = read(os.path.join(in_dir, name + ".csv"))
        if not got:
            raise SystemExit(f"FAILED: {name} holds no hour of {ENTITY}; nothing written")
        hours.update(got)
        tables.append({"table": name, "hours": len(got), "first": min(got), "last": max(got), "said": said})
    whole, short = years_of(by_month(hours), page)
    if not whole:
        raise SystemExit("FAILED: no year of the page's file is held on CAISO's own supply; nothing written")
    return {
        "file": "mix_caiso_own",
        "what": "Natural gas's share of California's generation on CAISO's own supply by fuel, percent, for each year of the energy mix page's "
                "file over the months that file holds: gas over the sum of CAISO's twelve sources, batteries net, imports left out.",
        "built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "by": "warehouse/derived/mix_caiso_own_shares.py",
        "entity": ENTITY, "tz": TZ, "near": NEAR, "page_file_built": page.get("built"),
        "tables": tables, "years": whole, "not_written": short,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="ERW: natural gas's share of California's generation on CAISO's own supply, for the mix page")
    ap.add_argument("--in-dir", required=True, help="the folder of the warehouse's tables (read only)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"), help="the site's folder; data/mix/caiso.json is read there and the file goes to its data/")
    a = ap.parse_args(argv)
    out = build(a.in_dir, a.site_dir)
    path = os.path.join(a.site_dir, "data", "mix_caiso_own.json")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for y, r in out["years"].items():
        print(f"  {r['named']}: gas {r['natural_gas_share_pct']:.2f} percent of CAISO's own supply ({r['hours']:,} of {r['hours_in_months']:,} hours); the page {r['page_natural_gas_share_pct']} ({r['page_side']})")
    print(f"mix_caiso_own: {len(out['years'])} years; not written: {', '.join(out['not_written']) or 'none'}; {os.path.getsize(path)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
