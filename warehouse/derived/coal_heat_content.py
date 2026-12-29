#!/usr/bin/env python3
"""The heat content of the coal burned for power in ERCOT's and PJM's balancing authorities, from EIA's Form EIA-923
(chain 1010, item AST-10, session 49101).

Energy Research Warehouse (ERW). The supply page (/supply, "Fuel burned for power") turns each grid's coal generation
into tons at one stated heat content, 19.0 MMBtu a short ton (warehouse/derived/supply_page.py, HEAT_CONTENT). The coal
the plants of a grid burn is not that coal: Texas burns lignite and Powder River Basin coal, PJM burns Appalachian
bituminous coal. This script works out what the coal of the two grids held, so that the page can say how far its tons
stand from the plants' own, from a file and with no typed figure.

    mmbtu_per_short_ton = the MMBtu burned for electricity / the short tons burned for electricity

summed over the rows of page 1 ("Page 1 Generation and Fuel Data") of EIA's final workbook of a year whose balancing
authority code is the grid's, whose reported fuel is a coal (anthracite ANT, bituminous BIT, lignite LIG, subbituminous
SUB, refined coal RC, waste coal WC) and whose physical unit is short tons. The columns are EIA's "Elec Fuel
Consumption MMBtu" and "Electric Fuel Consumption Quantity". Waste coal is counted because the hourly generation the
page starts from (EIA-930's coal) counts the plants that burn it.

It reads the workbook inside the zip file a connector already saved (warehouse/connectors/eia923_monthly.py keeps
EIA's f923_<year>.zip under warehouse/raw/eia923_monthly/<run>/, with the day it was retrieved in manifest.csv). It
asks nothing of any server and writes no table.

A grid with no coal row, or a workbook without the sheet or a column, stops the run: nothing is written.

Written (no data lock: nothing under warehouse/output):

    site/data/supply_coal_heat.json      the two grids, each with its short tons, its MMBtu and their quotient; the
                                         workbook's name, the year and the day the zip was retrieved

    python warehouse/derived/coal_heat_content.py --zip C:/.../raw/eia923_monthly/<run>/<stamp>_f923_2025.zip [--site-dir site]

Method: docs/methods/supply_and_trade.md, section "Fuel burned for power".
"""

import argparse
import csv
import io
import json
import os
import re
import sys
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SHEET = "Page 1 Generation and Fuel Data"
COAL = ("ANT", "BIT", "LIG", "SUB", "RC", "WC")
GRIDS = {"ercot": "ERCO", "pjm": "PJM"}          # the page's grid: EIA's balancing authority code
NEED = ("Plant Id", "Reported Fuel Type Code", "Balancing Authority Code", "Physical Unit Label",
        "Electric Fuel Consumption Quantity", "Elec Fuel Consumption MMBtu", "YEAR")
SOURCE = "U.S. Energy Information Administration, Form EIA-923, page 1 (generation and fuel data)"
SOURCE_URL = "https://www.eia.gov/electricity/data/eia923/"


def workbook(zip_path):
    """(the workbook's name, its page 1 as a frame with EIA's headings on one line each)."""
    import pandas as pd
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if re.search(r"EIA923_Schedules_2_3_4_5_M_\d+_\d{4}.*\.xlsx$", n)]
        if len(names) != 1:
            raise RuntimeError(f"{zip_path} holds {len(names)} workbooks of schedules 2 to 5, not one; nothing written")
        raw = pd.read_excel(io.BytesIO(z.read(names[0])), SHEET, header=None)
    at = next((i for i in range(min(15, len(raw))) if str(raw.iloc[i, 0]).strip() == "Plant Id"), None)
    if at is None:
        raise RuntimeError(f"{names[0]}: no heading row in {SHEET!r}; nothing written")
    head = [" ".join(str(h).split()) for h in raw.iloc[at]]
    missing = [c for c in NEED if c not in head]
    if missing:
        raise RuntimeError(f"{names[0]}: {SHEET!r} has no column {missing}; nothing written")
    t = raw.iloc[at + 1:].copy()
    t.columns = head
    return os.path.basename(names[0]), t


def retrieved(zip_path):
    """The day the zip was retrieved and its address, from the run's manifest beside it ("" when there is none)."""
    manifest = os.path.join(os.path.dirname(zip_path), "manifest.csv")
    if not os.path.exists(manifest):
        return "", ""
    with open(manifest, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("file") == os.path.basename(zip_path):
                return row.get("retrieved_at", ""), row.get("url", "")
    return "", ""


def build(zip_path):
    import pandas as pd
    name, t = workbook(zip_path)
    years = sorted({int(y) for y in pd.to_numeric(t["YEAR"], errors="coerce").dropna().unique()})
    if len(years) != 1:
        raise RuntimeError(f"{name}: page 1 holds the years {years}, not one; nothing written")
    t = t[t["Reported Fuel Type Code"].isin(COAL) & (t["Physical Unit Label"].astype(str).str.strip().str.lower() == "short tons")].copy()
    t["tons"] = pd.to_numeric(t["Electric Fuel Consumption Quantity"], errors="coerce").fillna(0.0)
    t["mmbtu"] = pd.to_numeric(t["Elec Fuel Consumption MMBtu"], errors="coerce").fillna(0.0)
    grids = {}
    for grid, ba in GRIDS.items():
        g = t[t["Balancing Authority Code"] == ba]
        tons, mmbtu = float(g["tons"].sum()), float(g["mmbtu"].sum())
        if tons <= 0 or mmbtu <= 0:
            raise RuntimeError(f"{name}: no coal burned for electricity under balancing authority {ba}; nothing written")
        by = g.groupby("Reported Fuel Type Code")["tons"].sum()
        grids[grid] = {"balancing_authority": ba, "rows": int(len(g)), "plants": int(g["Plant Id"].nunique()),
                       "short_tons": round(tons), "mmbtu": round(mmbtu),
                       "mmbtu_per_short_ton": round(mmbtu / tons, 3),
                       "short_tons_by_fuel": {k: round(float(v)) for k, v in by.items() if v > 0}}
    when, url = retrieved(zip_path)
    return {
        "what": "ERW: the heat content of the coal burned for electricity in 2025 by the power plants of two balancing "
                "authorities, MMBtu a short ton: EIA's MMBtu over EIA's short tons, summed over the plants. Worked out "
                "by warehouse/derived/coal_heat_content.py from EIA's own workbook; the supply page sets it beside the "
                "one heat content its coal rows are turned into tons at.".replace("2025", str(years[0])),
        "by": "warehouse/derived/coal_heat_content.py",
        "source": SOURCE, "source_url": SOURCE_URL, "workbook": name, "file_url": url, "retrieved_at": when,
        "year": years[0], "sheet": SHEET, "fuels": list(COAL),
        "columns": {"mmbtu": "Elec Fuel Consumption MMBtu", "short_tons": "Electric Fuel Consumption Quantity"},
        "grids": grids,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--zip", required=True, help="EIA's f923_<year>.zip as a connector saved it")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    args = ap.parse_args(argv)
    if not os.path.exists(args.zip):
        print(f"{args.zip} is not there; nothing written", file=sys.stderr)
        return 1
    out = build(args.zip)
    target = os.path.join(args.site_dir, "data", "supply_coal_heat.json")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    for grid, g in out["grids"].items():
        print(f"{grid}: {g['mmbtu']:,} MMBtu over {g['short_tons']:,} short tons = {g['mmbtu_per_short_ton']} ({g['plants']} plants)")
    print(f"written {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
