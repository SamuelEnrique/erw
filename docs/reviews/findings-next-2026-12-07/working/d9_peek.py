"""Part D, second run: the shape of the large tables the reading list's scripts read, before extracts are planned.
Reads only (chunks of text); prints rows, columns and the count of each variable.

Run: python d9_peek.py > d9_peek.out 2>&1
"""
import os

import pandas as pd

TABLES = "C:/Users/Shared/Documents/erw/warehouse/output"
BIG = ["boem_ogor_lease_production_monthly", "eia_coal_receipts_annual", "eia_state_generation_monthly", "eia861m_utility_sales_monthly",
       "eia923_plant_fuel_annual", "eia_retail_sales_monthly", "ercot_zone_prices_history"]


def skip_of(path):
    n, head = 0, []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
            head.append(line.rstrip("\n")[:200])
    return n, head


for t in BIG:
    p = f"{TABLES}/{t}.csv"
    skip, head = skip_of(p)
    cols = list(pd.read_csv(p, skiprows=skip, nrows=0, dtype=str).columns)
    use = [c for c in ("variable", "market") if c in cols]
    rows, counts = 0, {}
    for ch in pd.read_csv(p, skiprows=skip, usecols=use, dtype=str, keep_default_na=False, chunksize=500_000):
        rows += len(ch)
        for k, v in ch.groupby(use).size().items():
            counts[k] = counts.get(k, 0) + int(v)
    print(f"{t}: {os.path.getsize(p):,} bytes; {skip} '#' lines; {rows:,} rows; {len(cols)} columns: {cols}")
    print(f"   {head[0]}")
    print(f"   by {use}: {counts}")
