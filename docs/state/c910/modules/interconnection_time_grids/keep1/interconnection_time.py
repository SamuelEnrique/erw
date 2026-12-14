"""Reproduces the card's numbers from its CSV (ERW Research, interconnection_time). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_interconnection_time.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
print("projects=%d" % len(d))
print("median_months=%.3f" % d["months"].median())
print("p25_months=%.3f" % d["months"].quantile(0.25))
print("p75_months=%.3f" % d["months"].quantile(0.75))
