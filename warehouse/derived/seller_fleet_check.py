#!/usr/bin/env python3
"""ERCOT solar's energy per MW as EIA's plant reports give it, for the generator tab to set beside its own (chain 1010,
item GEN-01).

Energy Research Warehouse (ERW). "What a generator earns" (/cost-of-power/seller) takes a solar plant's energy from the
whole fleet: the grid's hourly solar output (EIA-930) over the nameplate EIA-860M lists as operating at the start of the
month. In Texas the output counts plants that EIA does not yet list as operating, and the megawatts do not, so the
page's energy per MW is too high. Until the model's shape is built again from the plants' own output, the page says so
under its income table, and this script writes the file that sentence is worked out from: the page reads a file, makes
no new read of the live set and prints no typed figure.

For each run of twelve months EIA-923 holds, the plants counted are those

    in the grid's balancing authority in EIA-860M, with every one of their solar generators listed as operating from a
    month before the run's first month and none retired by its last day, and

    with a row of net generation from solar in EIA-923 in every one of the twelve months (a month EIA has not reported
    has no row: in a year EIA has not closed, only the plants that report by the month are held).

and the file holds their count, their nameplate (MW, EIA-860M's nameplate_mw, the page's own measure of a MW) and their
net generation over the twelve months (MWh). The page divides the two. Nothing is scaled or filled.

For each calendar year EIA-923 holds whole, the file also holds what the cause rests on: the net generation of every
solar plant EIA-923 places in the balancing authority, and how much of it was made by a plant in a month before the
first month EIA-860M lists any of its solar generators as operating (or by a plant EIA-860M does not list as operating
at all), with the count of those plants.

Written (no data lock: nothing under warehouse/output):

    site/data/seller_fleet_check.json    the runs of twelve months and the years; the three tables' own retrieval lines

    python warehouse/derived/seller_fleet_check.py --in-dir C:/.../warehouse/output [--site-dir site]

Method: docs/methods/generator_earns_algorithm.md, section 6, item 21.
"""

import argparse
import csv
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
GENERATION = "eia923_plant_fuel_monthly"
OPERATING = "eia860m_operating_generators"
RETIRED = "eia860m_retired_generators"
# the grids and fuels the page says this of: ERCOT solar (the item's own words name no other)
CASES = {"ercot": {"solar": {"ba": "ERCO", "fuel": "SUN"}},
         # chain 1010, item GEN-15: SPP solar and California, where the grid total and the list of plants do not cover the same plants
         "spp": {"solar": {"ba": "SWPP", "fuel": "SUN"}},
         "caiso": {"solar": {"ba": "CISO", "fuel": "SUN"}, "wind": {"ba": "CISO", "fuel": "WND"}}}
REQUIRED = ("ercot", "solar")
SAID = ("Retrieved:", "Months ", "File holds")


def read(path, keep=None):
    """The rows of a table as dicts, and the lines of its header that say when it was retrieved and what it holds.

    The header's comment lines are skipped by their first character at the top of the file only. `keep` is a test on
    the raw line, to pass over the rows that cannot matter before the line is parsed."""
    said, lines = [], []
    with open(path, encoding="utf-8", newline="") as f:
        top = True
        for line in f:
            if top and line.startswith("#"):
                text = line[1:].strip()
                if text.startswith(SAID):
                    said.append(text)
                continue
            if top:
                top = False
                lines.append(line)
                continue
            if keep is None or keep(line):
                lines.append(line)
    return list(csv.DictReader(lines)), said


def month_of(year, month):
    """YYYY-MM of a generator's first operating month, or None when EIA-860M gives no year or no month."""
    try:
        y, m = int(float(year)), int(float(month))
    except (TypeError, ValueError):
        return None
    return f"{y:04d}-{m:02d}" if 1 <= m <= 12 else None


def generators(in_dir, ba, fuel):
    """{plant: [(first operating month or None, retirement month or None, nameplate MW)]} for the fuel in the balancing
    authority, from EIA-860M's operating and retired lists, and the two tables' header lines."""
    by, said = {}, []
    for name in (OPERATING, RETIRED):
        rows, s = read(os.path.join(in_dir, name + ".csv"), lambda line: f",{ba}," in line)
        said.append(f"{name}: {'; '.join(s)}")
        for r in rows:
            if r["balancing_authority"] != ba or r["energy_source"] != fuel:
                continue
            retired = (r.get("retirement_date") or "")[:7] or None
            if name == RETIRED and retired is None:
                retired = "0000-00"   # retired, the date not given: never counted as running a whole run
            by.setdefault(int(float(r["plant_id"])), []).append((month_of(r["operating_year"], r["operating_month"]), retired, float(r["nameplate_mw"])))
    return by, said


def generation(in_dir, ba, fuel):
    """Net generation from the fuel by plant and month from EIA-923: {plant: {month: MWh}} for every plant, the set of
    plants EIA-923 places in the balancing authority, and the table's header lines."""
    mark = f":{fuel}:"
    rows, said = read(os.path.join(in_dir, GENERATION + ".csv"), lambda line: ",net_generation," in line and mark in line)
    by, here = {}, set()
    for r in rows:
        p = r["entity"].split(":")
        if r["variable"] != "net_generation" or len(p) < 4 or p[0] != "eia923m" or p[3] != fuel:
            continue
        plant = int(p[1])
        month = r["ts_utc"][:7]
        by.setdefault(plant, {})
        by[plant][month] = by[plant].get(month, 0.0) + float(r["value"])
        if r["x_ba_code"] == ba:
            here.add(plant)
    return by, here, [f"{GENERATION}: {'; '.join(said)}"]


def run_of(months, i):
    """The twelve months ending at months[i] when they follow one another, else None."""
    w = months[i - 11:i + 1]
    y, m = int(w[0][:4]), int(w[0][5:7])
    for k, got in enumerate(w):
        yy, mm = y + (m - 1 + k) // 12, (m - 1 + k) % 12 + 1
        if got != f"{yy:04d}-{mm:02d}":
            return None
    return w


def case(in_dir, ba, fuel):
    gens, gens_said = generators(in_dir, ba, fuel)
    gen, here, gen_said = generation(in_dir, ba, fuel)
    months = sorted({m for p in here for m in gen[p]})
    if len(months) < 12:
        raise RuntimeError(f"{GENERATION}: fewer than twelve months of {fuel} in {ba}; nothing written")
    windows = []
    for i in range(11, len(months)):
        w = run_of(months, i)
        if w is None:
            continue
        plants, mw, mwh = 0, 0.0, 0.0
        for plant, gg in gens.items():
            if any(start is None or start >= w[0] or (ret is not None and ret <= w[-1]) for start, ret, _ in gg):
                continue
            mine = gen.get(plant, {})
            if any(m not in mine for m in w):
                continue
            plants += 1
            mw += sum(n for _, _, n in gg)
            mwh += sum(mine[m] for m in w)
        if plants:
            windows.append({"from": w[0], "to": w[-1], "plants": plants, "mw": round(mw, 1), "mwh": round(mwh, 1)})
    if not windows:
        raise RuntimeError(f"no run of twelve months with a plant that ran all of it ({fuel} in {ba}); nothing written")
    first = {plant: min((s for s, _, _ in gg if s is not None), default=None) for plant, gg in gens.items()}
    years = []
    for y in sorted({m[:4] for m in months}):
        if any(f"{y}-{k:02d}" not in months for k in range(1, 13)):
            continue
        fleet, before, early = 0.0, 0.0, set()
        for plant in here:
            for m, v in gen[plant].items():
                if m[:4] != y:
                    continue
                fleet += v
                if first.get(plant) is None or first[plant] > m:
                    before += v
                    if v:
                        early.add(plant)
        years.append({"year": y, "fleet_mwh": round(fleet, 1), "before_listing_mwh": round(before, 1), "before_listing_plants": len(early)})
    return {"ba": ba, "fuel": fuel, "windows": windows, "years": years}, gens_said + gen_said


def build(in_dir):
    cases, said, left_out = {}, [], []
    for grid, fuels in CASES.items():
        for asset, c in fuels.items():
            # Texas solar is the case the file exists for (GEN-01): without it nothing is written. A case added by
            # GEN-15 whose tables hold no twelve months is left out by name, and the page then says nothing of it.
            try:
                made, s = case(in_dir, c["ba"], c["fuel"])
            except RuntimeError as err:
                if (grid, asset) == REQUIRED:
                    raise
                left_out.append(f"{grid} {asset}: {err}")
                continue
            cases.setdefault(grid, {})[asset] = made
            said = said or s
    return {
        "what": "ERW: for each run of twelve months EIA-923 holds, the solar plants (for a wind case, the wind plants) of the grid's balancing authority that "
                "EIA-860M lists as operating from before the run to after it and that report net generation in every "
                "month of it: how many, their nameplate (MW) and their net generation over the run (MWh). And for each "
                "whole calendar year, the net generation of every solar plant EIA-923 places there, with the part made "
                "in months before EIA-860M lists the plant as operating. Written by "
                "warehouse/derived/seller_fleet_check.py; nothing is scaled or filled.",
        "left_out": left_out,
        "generation_table": GENERATION, "operating_table": OPERATING, "retired_table": RETIRED,
        "generation_source": "U.S. Energy Information Administration, Form EIA-923, https://www.eia.gov/electricity/data/eia923/",
        "operating_source": "U.S. Energy Information Administration, Form EIA-860M, https://www.eia.gov/electricity/data/eia860m/",
        "cases": cases,
        "said": said,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds the EIA-923 monthly table and the two EIA-860M tables")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    for t in (GENERATION, OPERATING, RETIRED):
        if not os.path.exists(os.path.join(args.in_dir, t + ".csv")):
            print(f"{t}.csv is not in {args.in_dir}; nothing written", file=sys.stderr)
            return 1
    try:
        out = build(args.in_dir)
    except RuntimeError as err:
        print(str(err), file=sys.stderr)
        return 1
    target = os.path.join(args.site_dir, "data", "seller_fleet_check.json")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    for line in out["left_out"]:
        print(f"left out: {line}", file=sys.stderr)
    for grid, fuels in out["cases"].items():
        for asset, c in fuels.items():
            for w in c["windows"]:
                print(f"{grid} {asset} {w['from']} to {w['to']}: {w['plants']} plants, {w['mw']:,.1f} MW, {w['mwh'] / w['mw']:,.1f} MWh per MW")
            for y in c["years"]:
                print(f"{grid} {asset} {y['year']}: {100 * y['before_listing_mwh'] / y['fleet_mwh']:.1f} percent of the output made before the plant is listed as operating ({y['before_listing_plants']} plants)")
    print(f"written {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
