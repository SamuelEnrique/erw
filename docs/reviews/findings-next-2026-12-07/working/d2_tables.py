#!/usr/bin/env python3
"""Part D, item D2 (chain 805): the report's tables, printed as markdown from d2_result.csv (so no figure is retyped).
Read only; prints."""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "d2_result.csv")
NAMES = {"ercot": "ERCOT", "caiso": "CAISO"}
FUEL = {"solar": "Solar", "wind": "Wind", "natural_gas": "Natural gas"}


def main():
    with open(PATH, encoding="utf-8") as f:
        skip = 0
        for line in f:
            if not line.startswith("#"):
                break
            skip += 1
    r = pd.read_csv(PATH, skiprows=skip, keep_default_na=False)
    r["table_share_pct"] = pd.to_numeric(r["table_share_pct"], errors="coerce")
    for grid in ("ercot", "caiso"):
        for fuel in ("solar", "wind", "natural_gas"):
            g = r[(r["grid"] == grid) & (r["fuel"] == fuel) & (r["basis"] == "wb20261004")]
            print(f"\n### {NAMES[grid]}, {FUEL[fuel].lower()}: percent of installed capacity in the 100 hours (basis wb20261004, the stored table's own input)\n")
            print("| Year | Table, stored | By net load, recomputed | By demand | Capacity, net-load hours, MW | Capacity, demand hours, MW | Hours in both sets | Hours used of due |")
            print("|---|---|---|---|---|---|---|---|")
            for x in g.itertuples():
                y = f"{x.year} (part year)" if x.part_year else str(x.year)
                print(f"| {y} | {x.table_share_pct:.3f} | {x.net_load_share_pct:.3f} | {x.demand_share_pct:.3f} | {x.net_load_capacity_mw:,.1f} | {x.demand_capacity_mw:,.1f} | {x.hours_in_both_sets} | {x.hours_used:,} of {x.hours_due:,} |")
    print("\n### The three bases, ERCOT: the same figures from each hourly input\n")
    print("| Year | Fuel | wb20261004 net load | wb20261130 net load | csv20261206 net load | wb20261004 demand | wb20261130 demand | csv20261206 demand |")
    print("|---|---|---|---|---|---|---|---|")
    e = r[r["grid"] == "ercot"]
    for (year, fuel), g in e.groupby(["year", "fuel"], sort=True):
        g = g.set_index("basis")
        part = " (part year, each basis to its own last hour)" if g["part_year"].max() else ""
        print(f"| {year}{part} | {FUEL[fuel]} | " + " | ".join(f"{g.loc[b, 'net_load_share_pct']:.3f}" for b in ("wb20261004", "wb20261130", "csv20261206")) + " | "
              + " | ".join(f"{g.loc[b, 'demand_share_pct']:.3f}" for b in ("wb20261004", "wb20261130", "csv20261206")) + " |")
    same = True
    for (year, fuel), g in e[e["year"] <= 2025].groupby(["year", "fuel"]):
        same &= g["net_load_share_pct"].nunique() == 1 and g["demand_share_pct"].nunique() == 1
    print(f"\nERCOT 2019 to 2025: the three bases give the same net-load and demand figures in every year and fuel: {same}")
    c = r[(r["grid"] == "caiso") & (r["year"] <= 2025)]
    same = True
    for (year, fuel), g in c.groupby(["year", "fuel"]):
        same &= g["net_load_share_pct"].nunique() == 1 and g["demand_share_pct"].nunique() == 1
    print(f"CAISO 2019 to 2025: the two workbook bases give the same figures in every year and fuel: {same}")
    print("\n### Local hour of day of each set, hour:count (basis wb20261004)\n")
    print("| Grid | Year | 100 hours of highest net load | 100 hours of highest demand |")
    print("|---|---|---|---|")
    for grid in ("ercot", "caiso"):
        g = r[(r["grid"] == grid) & (r["fuel"] == "solar") & (r["basis"] == "wb20261004")]
        for x in g.itertuples():
            y = f"{x.year} (part year)" if x.part_year else str(x.year)
            print(f"| {NAMES[grid]} | {y} | {x.net_load_hours_local} | {x.demand_hours_local} |")
    d = r[(r["basis"] == "wb20261004") & (r["year"] <= 2025)].copy()
    d["gap"] = (d["net_load_share_pct"] - d["table_share_pct"]).abs()
    print("\n### Largest gap between the recomputed net-load figure and the stored figure, full years 2019 to 2025 (basis wb20261004), percentage points\n")
    for (grid, fuel), g in d.groupby(["grid", "fuel"]):
        print(f"- {NAMES[grid]} {FUEL[fuel].lower()}: {g['gap'].max():.3f} (smallest {g['gap'].min():.3f})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
