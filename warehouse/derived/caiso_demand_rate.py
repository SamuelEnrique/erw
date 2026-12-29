#!/usr/bin/env python3
"""California's CO2 rate of demand, the ERW's way and EIA's own (chain 1010, item LIB-15).

Energy Research Warehouse (ERW). The ERW's rate of demand is EIA's "CO2 Emissions Consumed" over EIA's demand. EIA's
own rate, in its workbooks, is the same CO2 over "consumed electricity": the sum of generation by source plus
imports less exports. For California the two denominators differ, so the two rates do. This script sets them side
by side for the newest year the ERW's table holds, so that the pages can say by how much from a file.

    python warehouse/derived/caiso_demand_rate.py --in-dir <the folder of the ERW's tables> [--workbook <CISO.xlsx>] [--site-dir site]

It only READS: the ERW's table carbon_intensity_hourly (California's hours of intensity_demand, which fix the hours
compared) and one saved copy of EIA's workbook for California, the file the emissions connector downloaded from
https://www.eia.gov/electricity/gridmonitor/knownissues/xls/CISO.xlsx (by default the newest copy with bytes in it
under the raw folder beside the tables). It makes no request, calls no model, writes no table, and writes one small
file, site/data/caiso_demand_rate.json.

The rule. The hours are those of the newest calendar year (UTC, by the hour's start) in which the ERW's table holds
California's intensity_demand and the workbook holds its adjusted demand, its CO2 consumed and its consumed
electricity, each above zero where it divides. The workbook's "UTC time" is the hour's end; one hour is taken off.
Each rate is the year's CO2 over the year's MWh (the hours are weighted by their energy), in kg per MWh. Nothing is
filled. The ERW's own hourly value is set beside the workbook's CO2 over demand as a check that the table divides
by EIA's demand.
"""

import argparse
import csv
import datetime as dt
import glob
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
TABLE, ROWS = "carbon_intensity_hourly", "eia930:CISO,intensity_demand,"
BOOK_URL = "https://www.eia.gov/electricity/gridmonitor/knownissues/xls/CISO.xlsx"
SHEET = "Published Hourly Data"
COLS = {"t": "UTC time", "demand": "Adjusted demand", "co2": "CO2 Emissions Consumed", "consumed": "Consumed Electricity"}
OUT_NAME = "caiso_demand_rate.json"
STAMP = "%Y-%m-%dT%H:%M:%SZ"


def table_hours(folder):
    """{hour start: the ERW's own intensity_demand} for California, and the table's header lines on where it came from."""
    path = os.path.join(folder, TABLE + ".csv")
    if not os.path.exists(path):
        sys.exit(f"caiso_demand_rate: {path} is not held; nothing is written")
    out, said = {}, []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                if line.startswith("# Retrieved:") or line.startswith("# Derived from:"):
                    said.append(line[2:].strip()[:300])
            elif line.startswith(ROWS):
                c = line.split(",", 4)
                if c[3] != "":
                    out[c[2]] = float(c[3])
    if not out:
        sys.exit(f"caiso_demand_rate: {TABLE} holds no row of {ROWS}; nothing is written")
    return out, said[:2]


def newest_book(folder):
    """The newest saved copy of California's workbook with bytes in it, under the raw folder beside the tables."""
    raw = os.path.join(os.path.dirname(os.path.abspath(folder)), "raw", "eia930_emissions")
    books = sorted(p for p in glob.glob(os.path.join(raw, "*", "*_CISO.xlsx")) if os.path.getsize(p) > 1_000_000)
    if not books:
        sys.exit(f"caiso_demand_rate: no saved copy of California's workbook under {raw}; nothing is written")
    return books[-1]


def book_meta(path):
    """What the connector's manifest says of the saved copy: when it was read and EIA's own date of the file."""
    man = os.path.join(os.path.dirname(path), "manifest.csv")
    out = {"url": BOOK_URL, "sheet": SHEET, "bytes": os.path.getsize(path)}
    if os.path.exists(man):
        with open(man, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r.get("file") == os.path.basename(path):
                    out.update(retrieved_at=r.get("retrieved_at", ""), last_modified=r.get("last_modified", ""), sha256=r.get("sha256", ""))
    return out


def book_hours(path, year):
    """{hour start: (adjusted demand MWh, CO2 consumed t, consumed electricity MWh)} of one year, streamed from the workbook."""
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    if SHEET not in wb.sheetnames:
        sys.exit(f"caiso_demand_rate: {path} has no sheet {SHEET}; nothing is written")
    rows = wb[SHEET].iter_rows(values_only=True)
    hdr = list(next(rows))
    missing = [c for c in COLS.values() if c not in hdr]
    if missing:
        sys.exit(f"caiso_demand_rate: columns {missing} are not in the workbook; EIA changed the layout; nothing is written")
    i = {k: hdr.index(c) for k, c in COLS.items()}
    out = {}
    for r in rows:
        t = r[i["t"]]
        if t is None:
            continue
        if not isinstance(t, dt.datetime):
            try:
                t = dt.datetime.strptime(str(t)[:19], "%Y-%m-%d %H:%M:%S")
            except ValueError:
                continue
        start = t - dt.timedelta(hours=1)
        if start.year != year:
            continue
        try:
            d, c, e = float(r[i["demand"]]), float(r[i["co2"]]), float(r[i["consumed"]])
        except (TypeError, ValueError):
            continue
        if d > 0 and e > 0:
            out[start.strftime(STAMP)] = (d, c, e)
    return out


def rates(hours):
    co2, d, e = sum(v[1] for v in hours), sum(v[0] for v in hours), sum(v[2] for v in hours)
    return {"hours": len(hours), "erw_kg_per_mwh": round(1000 * co2 / d, 2), "eia_kg_per_mwh": round(1000 * co2 / e, 2), "eia_more_pct": round(100 * (d / e - 1), 2)}


def work(folder, book):
    held, said = table_hours(folder)
    year = int(max(held)[:4])
    in_book = book_hours(book, year)
    both = sorted(t for t in held if t[:4] == str(year) and t in in_book)
    if len(both) < 24 * 30:
        sys.exit(f"caiso_demand_rate: only {len(both)} hours of {year} are in both the table and the workbook; nothing is written")
    months = {}
    for t in both:
        months.setdefault(t[:7], []).append(in_book[t])
    gap = statistics.mean(abs(held[t] - 1000 * in_book[t][1] / in_book[t][0]) for t in both)
    every = sorted(in_book)
    return {
        "entity": "eia930:CISO", "year": year, "first_hour": both[0], "last_hour": both[-1],
        **rates([in_book[t] for t in both]),
        "table_gap_kg_per_mwh": round(gap, 3),
        "months": [{"month": m, **rates(v)} for m, v in sorted(months.items())],
        "workbook_every_hour": {"last_hour": every[-1], **rates([in_book[t] for t in every])},
        "workbook": book_meta(book),
        "table": {"table": TABLE, "series": ROWS.rstrip(","), "said": said},
    }


def document(figures):
    return {
        "file": "caiso_demand_rate",
        "what": "California's CO2 rate of demand for the newest year of the ERW's table, two ways: EIA's CO2 consumed over EIA's demand (the ERW's rate) and "
                "over EIA's consumed electricity (EIA's own rate in its workbook), kg CO2 per MWh, the hours weighted by their energy, and by how many "
                "percent EIA's stands above the ERW's; the same by month.",
        "built": dt.datetime.now(dt.timezone.utc).strftime(STAMP),
        "by": "warehouse/derived/caiso_demand_rate.py",
        **figures,
    }


def main():
    ap = argparse.ArgumentParser(description="ERW: California's CO2 rate of demand, the ERW's way and EIA's own, for the pages")
    ap.add_argument("--in-dir", required=True, help="the folder that holds carbon_intensity_hourly (it is only read)")
    ap.add_argument("--workbook", help="a saved copy of EIA's workbook for California (default: the newest under the raw folder beside the tables)")
    ap.add_argument("--site-dir", default=os.path.join(ROOT, "site"))
    a = ap.parse_args()
    out = document(work(a.in_dir, a.workbook or newest_book(a.in_dir)))
    path = os.path.join(a.site_dir, "data", OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"caiso_demand_rate: {out['year']}, {out['hours']} hours: ERW {out['erw_kg_per_mwh']}, EIA {out['eia_kg_per_mwh']}, EIA more by {out['eia_more_pct']} percent; {os.path.getsize(path)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
