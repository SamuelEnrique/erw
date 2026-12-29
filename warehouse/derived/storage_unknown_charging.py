#!/usr/bin/env python3
"""The battery charging a balancing authority files with EIA-930 as "unknown energy storage", which EIA's Lower 48
battery series therefore leaves out (chain 1010, item AST-11, session 49101).

Energy Research Warehouse (ERW). The storage page (/storage, "The daily cycle") shows EIA-930's battery net generation:
above zero discharging, below zero charging. Its Lower 48 row is EIA's national total of that one column. Arizona
Public Service (EIA's code AZPS) fills the battery column with what its batteries discharge, never below zero, and
fills another column, "Net Generation (MW) from Unknown Energy Storage", with values at or below zero only: its
batteries' charging. The national battery total adds the first column and not the second (checked hour by hour on
5 to 20 December 2026: the total is the sum of the authorities' battery column, and not that sum plus the unknown
column), so that charging is missing from the Lower 48 row. No table of the warehouse holds the unknown column, so
this script reads it from EIA's own six-month file, as a connector saved it, and the page prints what the file says.

For the month asked, over the authority's whole local days (24 hours, each with a value in the unknown column):

    mwh_below_zero, mwh_above_zero     of the unknown energy storage column, and of the battery column, MWh
    mwh_a_day                          mwh_below_zero of the unknown column over the days, as a positive number

A value is EIA's adjusted column where the file prints one, else the column as reported (the rule of the warehouse's
EIA-930 tables). It also lists every other authority whose unknown column is not zero in the month.

It reads the file warehouse/connectors/eia930_region_hourly.py saved (warehouse/raw/eia930_region_hourly/<run>/, with
the day it was retrieved in manifest.csv). It asks nothing of any server and writes no table.

The authority without a whole day, without the columns, or with nothing in the unknown column stops the run: nothing
is written.

Written (no data lock: nothing under warehouse/output):

    site/data/storage_unknown_charging.json

    python warehouse/derived/storage_unknown_charging.py --file C:/.../<stamp>_EIA930_BALANCE_2026_Jul_Dec.csv --month 2026-12 [--site-dir site]

Method: docs/methods/storage.md, "The daily cycle".
"""

import argparse
import collections
import csv
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
AUTHORITY = ("AZPS", "Arizona Public Service")
UNKNOWN = "Net Generation (MW) from Unknown Energy Storage"
BATTERY = "Net Generation (MW) from Battery Storage"
SOURCE = "U.S. Energy Information Administration, Form EIA-930, Hourly Electric Grid Monitor, six-month balance file"
SOURCE_URL = "https://www.eia.gov/electricity/gridmonitor/about"


def number(text):
    text = (text or "").strip()
    return float(text.replace(",", "")) if text else None


def read(path, month):
    """Per authority and local day of the month: [hours with an unknown value, unknown above, unknown below,
    battery above, battery below]."""
    y, m = month.split("-")
    days = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0, 0.0, 0.0, 0.0]))
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f)
        head = [h.strip() for h in next(rows)]
        ix = {h: i for i, h in enumerate(head)}
        for need in ("Balancing Authority", "Data Date", UNKNOWN, BATTERY):
            if need not in ix:
                raise RuntimeError(f"{os.path.basename(path)} has no column {need!r}; nothing written")
        pick = lambda row, col: number(row[ix[col + " (Adjusted)"]]) if col + " (Adjusted)" in ix and number(row[ix[col + " (Adjusted)"]]) is not None else number(row[ix[col]])
        for row in rows:
            mm, dd, yy = row[ix["Data Date"]].split("/")
            if yy != y or int(mm) != int(m):
                continue
            u, b = pick(row, UNKNOWN), pick(row, BATTERY)
            if u is None:
                continue
            a = days[row[ix["Balancing Authority"]]][f"{yy}-{int(mm):02d}-{int(dd):02d}"]
            a[0] += 1
            a[1] += max(u, 0.0)
            a[2] += min(u, 0.0)
            a[3] += max(b or 0.0, 0.0)
            a[4] += min(b or 0.0, 0.0)
    return days


def manifest(path):
    m = os.path.join(os.path.dirname(path), "manifest.csv")
    if os.path.exists(m):
        with open(m, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                if row.get("file") == os.path.basename(path):
                    return row
    return {}


def build(path, month):
    days = read(path, month)
    code, name = AUTHORITY
    whole = {d: a for d, a in days.get(code, {}).items() if a[0] == 24}
    if not whole:
        raise RuntimeError(f"{code} has no whole day of {month} in the unknown energy storage column; nothing written")
    tot = [sum(a[i] for a in whole.values()) for i in range(1, 5)]
    if not tot[1] < 0:
        raise RuntimeError(f"{code}'s unknown energy storage column holds nothing below zero in {month}; nothing written")
    others = sorted(ba for ba, by in days.items() if ba != code and any(a[1] or a[2] for a in by.values()))
    man = manifest(path)
    return {
        "what": "ERW: what one balancing authority files with EIA-930 in the column \"Net Generation (MW) from Unknown "
                "Energy Storage\" beside its battery column, over the whole local days of one month, MWh. Its battery "
                "column never goes below zero and its unknown column never above: the unknown column is its batteries' "
                "charging, which EIA's Lower 48 battery series leaves out. Worked out by "
                "warehouse/derived/storage_unknown_charging.py from EIA's own six-month file.",
        "by": "warehouse/derived/storage_unknown_charging.py",
        "source": SOURCE, "source_url": SOURCE_URL,
        "file": os.path.basename(path).split("_", 2)[-1] if os.path.basename(path)[:8].isdigit() else os.path.basename(path),
        "file_url": man.get("url", ""), "file_last_modified": man.get("last_modified", ""), "retrieved_at": man.get("retrieved_at", ""),
        "authority": {"code": code, "name": name},
        "month": month, "first_day": min(whole), "last_day": max(whole), "days": len(whole),
        "unknown_energy_storage": {"column": UNKNOWN, "mwh_above_zero": round(tot[0]), "mwh_below_zero": round(tot[1]),
                                   "mwh_a_day": round(-tot[1] / len(whole))},
        "battery_storage": {"column": BATTERY, "mwh_above_zero": round(tot[2]), "mwh_below_zero": round(tot[3]),
                            "mwh_a_day_above_zero": round(tot[2] / len(whole))},
        "other_authorities_with_an_unknown_value": others,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--file", required=True, help="EIA930_BALANCE_<year>_<half>.csv as a connector saved it")
    ap.add_argument("--month", required=True, help="YYYY-MM")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    if not os.path.exists(args.file):
        print(f"{args.file} is not there; nothing written", file=sys.stderr)
        return 1
    out = build(args.file, args.month)
    target = os.path.join(args.site_dir, "data", "storage_unknown_charging.json")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    u = out["unknown_energy_storage"]
    print(f"{out['authority']['code']} {out['month']}: {out['days']} whole days ({out['first_day']} to {out['last_day']}), unknown below zero {u['mwh_below_zero']:,} MWh, {u['mwh_a_day']:,} a day; battery below zero {out['battery_storage']['mwh_below_zero']:,}")
    print(f"written {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
