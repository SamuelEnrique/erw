"""Reproduces the card's numbers from its CSV (ERW Research, premium_years). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_premium_years.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("year")
a, b = d["premium_usd_mwh"].iloc[0], d["premium_usd_mwh"].iloc[1]
print("premium_a=%.4f" % a)
print("premium_b=%.4f" % b)
print("change_usd=%.4f" % (b - a))
