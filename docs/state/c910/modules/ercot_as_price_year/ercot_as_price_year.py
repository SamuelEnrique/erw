"""Reproduces the card's numbers from its CSV (ERW Research, ercot_as_price_year). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_ercot_as_price_year.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
ya, yb = sorted(d["year"].unique())
a, b = d[d["year"] == ya], d[d["year"] == yb]
ma, mb = a["mcpc_dam_mean"].mean(), b["mcpc_dam_mean"].mean()
print("year_a=%d" % ya)
print("mean_a=%.6f" % ma)
print("days_a=%d" % len(a))
print("hours_a=%d" % a["hours"].sum())
print("year_b=%d" % yb)
print("mean_b=%.6f" % mb)
print("days_b=%d" % len(b))
print("hours_b=%d" % b["hours"].sum())
print("change_usd=%.6f" % (mb - ma))
if ma != 0:
    print("change_pct=%.6f" % ((mb - ma) / ma * 100))
