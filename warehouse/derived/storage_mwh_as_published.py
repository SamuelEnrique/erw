#!/usr/bin/env python3
"""Three battery units whose energy EIA lists far below what their owner describes, as the storage tables hold them
(chain 1010, item AST-13, session 49101).

Energy Research Warehouse (ERW). EIA-860M gives a Nameplate Energy Capacity of 4.6 MWh to each of Daggett 2 (131 MW),
Daggett 3 (149 MW) and Waiawa Solar Power Hybrid (36 MW): two to eight minutes of each unit's power. The storage
tables hold EIA's value and never estimate a unit's MWh, so the units count among the batteries under 2 hours on the
build-out tab of /storage. The fault is in the register (warehouse/faults/faults.yaml,
eia860m_battery_mwh_three_units, held as published). This script writes what the build-out's fold says of them:

    each unit's name, state, grid, MW and MWh as storage_capacity holds them (EIA-860M), and the hours they make
    the owner's own figure where one of its releases prints one (OWNER below: typed, each with its address and day)

It reads storage_capacity.csv from the folder given. It asks nothing of any server and writes no table. A unit that
is no longer in the table as an operating battery stops the run: nothing is written.

Written (no data lock: nothing under warehouse/output):

    site/data/storage_mwh_as_published.json

    python warehouse/derived/storage_mwh_as_published.py --tables C:/.../warehouse/output [--site-dir site]

Method: docs/methods/storage_buildout.md, "Three units held as EIA lists them".
"""

import argparse
import csv
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FAULT = "eia860m_battery_mwh_three_units"
UNITS = ["eia860:64851:DAGGB", "eia860:64852:DAGGB", "eia860:65058:WAIBA"]
# The owner's own words, read on 29 December 2026 (one request a page, after the site's robots file). A publisher's
# number, typed with its address. The owner's releases print no MWh for the two Daggett units.
OWNER = {
    "name": "Clearway Energy Group",
    "read_on": "2026-12-29",
    "units": {
        "eia860:65058:WAIBA": {
            "mwh": 144, "said": "36-megawatt (MW) solar farm with 144 MWh of battery storage", "day": "2023-01-12",
            "url": "https://www.clearwayenergygroup.com/press-releases/clearway-completes-oahus-second-utility-scale-solar-battery-farm/",
        },
    },
    "daggett": {
        "units": ["eia860:64851:DAGGB", "eia860:64852:DAGGB"], "storage_mw_together": 280, "mwh_together": None,
        "one_buyers_share_of_daggett_2": {"mw": 33, "mwh": 132},
        "said": "482 MW solar and 280 MW energy storage; a 33MWac/132MWh battery energy storage system for one buyer of Daggett 2",
        "day": "2023-10-18",
        "url": "https://www.clearwayenergygroup.com/press-releases/clearway-announces-commercial-operations-at-the-daggett-clean-energy-complex/",
    },
}


def table(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines, started = [], False
        for line in f:
            if not started and line.startswith("#"):
                continue
            started = True
            lines.append(line)
    return list(csv.DictReader(lines))


def build(tables):
    rows = table(os.path.join(tables, "storage_capacity.csv"))
    by = {r["entity_id"]: r for r in rows}
    units = []
    for eid in UNITS:
        r = by.get(eid)
        if not r or r["status"] != "operating" or not r["energy_capacity_mwh"] or not float(r["capacity_mw"] or 0) > 0:
            raise RuntimeError(f"{eid} is not an operating battery with MW and MWh in storage_capacity; nothing written")
        mw, mwh = float(r["capacity_mw"]), float(r["energy_capacity_mwh"])
        own = OWNER["units"].get(eid)
        units.append({"entity_id": eid, "name": r["name"], "state": r["state"], "grid": r["iso"], "mw": mw, "eia_mwh": mwh, "hours": round(mwh / mw, 2),
                      "owner_mwh": own["mwh"] if own else None, "owner_said": own["said"] if own else None,
                      "owner_day": own["day"] if own else None, "owner_url": own["url"] if own else None})
    return {
        "what": "ERW: three battery units whose energy EIA-860M lists far below what their owner describes, as the "
                "table storage_capacity holds them, with the owner's own figure where a release prints one. Worked out "
                "by warehouse/derived/storage_mwh_as_published.py; the fault is in the register of source faults.",
        "by": "warehouse/derived/storage_mwh_as_published.py", "fault": FAULT,
        "source": "U.S. Energy Information Administration, Form EIA-860M (the table storage_capacity)",
        "inventory": sorted({r["vintage"] for r in rows})[-1],
        "units": units,
        "mw_together": round(sum(u["mw"] for u in units), 1), "eia_mwh_together": round(sum(u["eia_mwh"] for u in units), 1),
        "owner": {"name": OWNER["name"], "read_on": OWNER["read_on"], "daggett": OWNER["daggett"]},
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--tables", required=True, help="the folder that holds storage_capacity.csv")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    if not os.path.exists(os.path.join(args.tables, "storage_capacity.csv")):
        print(f"{args.tables} holds no storage_capacity.csv; nothing written", file=sys.stderr)
        return 1
    out = build(args.tables)
    target = os.path.join(args.site_dir, "data", "storage_mwh_as_published.json")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    for u in out["units"]:
        print(u["entity_id"], u["name"], u["state"], u["grid"], u["mw"], "MW", u["eia_mwh"], "MWh", u["hours"], "hours", "owner", u["owner_mwh"])
    print("inventory", out["inventory"], "together", out["mw_together"], "MW", out["eia_mwh_together"], "MWh")
    print(f"written {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
