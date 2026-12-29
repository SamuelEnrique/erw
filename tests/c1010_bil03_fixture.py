"""Chain 1010, item BIL-03: the months the consumption view's ranking reads, copied out of the ERW's table.

Energy Research Warehouse (ERW). Reads `eia_retail_sales_monthly.csv` (EIA, Form EIA-861M: retail sales of electricity
by state and class, MWh) from the folder named, and writes the commercial and the industrial sales of every state code
the table holds for the 24 months that end with the table's newest month. Nothing is filled in: a month the table does
not hold is null. The file is what tests/test_c1010_bil03.py draws the page from; that test compares it with the table
wherever the table is held.

    python tests/c1010_bil03_fixture.py --in-dir <the folder of the ERW's tables>

It only reads the table and writes tests/fixtures/c1010_bil03_retail_sales.json (about 100 KB).
"""
import argparse
import csv
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TABLE = "eia_retail_sales_monthly"
OUT = os.path.join(ROOT, "tests", "fixtures", "c1010_bil03_retail_sales.json")
CLASSES = ("COM", "IND")


def back(month, k):
    """The month `k` months before `month` (YYYY-MM)."""
    n = int(month[:4]) * 12 + int(month[5:]) - 1 - k
    return f"{n // 12:04d}-{n % 12 + 1:02d}"


def read(path):
    """({(state, class, month): MWh}, the table's own header lines) for the commercial and industrial retail sales."""
    rows, head = {}, []
    with open(path, encoding="utf-8", newline="") as f:
        def body():
            for line in f:
                if line.startswith("#"):
                    head.append(line.rstrip("\r\n"))
                else:
                    yield line
        for r in csv.DictReader(body()):
            if r["variable"] != "retail_sales" or r["value"] == "":
                continue
            p = r["entity"].split(":")
            if len(p) == 4 and p[3] in CLASSES:
                rows[(p[2], p[3], r["ts_utc"][:7])] = float(r["value"])
    return rows, head


def build(path):
    rows, head = read(path)
    if not rows:
        raise SystemExit(f"{path}: no commercial or industrial retail sales read")
    latest = max(k[2] for k in rows)
    months = [back(latest, k) for k in range(23, -1, -1)]
    states = sorted({k[0] for k in rows})
    return {
        "what": "Commercial and industrial retail sales of electricity by state code, MWh, the 24 months to the table's newest: the months the consumption view's ranking reads (chain 1010, item BIL-03)",
        "table": TABLE,
        "source": "U.S. Energy Information Administration, Form EIA-861M, https://www.eia.gov/electricity/data/eia861m/",
        "table_header": [h for h in head if h.startswith("# Retrieved:") or h.startswith("# Rebuilt")],
        "unit": "MWh",
        "months": months,
        "sales": {st: {c: [rows.get((st, c, m)) for m in months] for c in CLASSES} for st in states},
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in-dir", required=True, help="the folder that holds eia_retail_sales_monthly.csv (it is only read)")
    a = ap.parse_args()
    path = os.path.join(a.in_dir, TABLE + ".csv")
    if not os.path.exists(path):
        print(f"{path} is not there: nothing written", file=sys.stderr)
        return 1
    out = build(path)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, separators=(",", ":"))
        f.write("\n")
    print(f"{OUT}: {len(out['sales'])} state codes, {out['months'][0]} to {out['months'][-1]}, {os.path.getsize(OUT):,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
