"""Reproduces the card's numbers from its CSV (ERW Research, interconnection_time_grids). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_interconnection_time_grids.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
med = {}
for grid, x in d.groupby("grid", sort=False):
    k = grid.lower()
    med[grid] = x["months"].median()
    print("%s_projects=%d" % (k, len(x)))
    print("%s_median_months=%.6f" % (k, med[grid]))
    print("%s_p25_months=%.6f" % (k, x["months"].quantile(0.25)))
    print("%s_p75_months=%.6f" % (k, x["months"].quantile(0.75)))
print("medians_apart_months=%.6f" % (max(med.values()) - min(med.values())))
