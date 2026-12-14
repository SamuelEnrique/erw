"""Reproduces the card's numbers from its CSV (ERW Research, premium_years_count). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_premium_years_count.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("year")
level, way = float(d["level_usd_mwh"].iloc[0]), d["way"].iloc[0]
v = d["premium_usd_mwh"]
hit = {"above": v > level, "below": v < level, "at or above": v >= level, "at or below": v <= level}[way]
print("years=%d" % len(d))
print("years_counted=%d" % int(hit.sum()))
print("highest_usd_mwh=%.4f" % d["premium_usd_mwh"].max())
print("lowest_usd_mwh=%.4f" % d["premium_usd_mwh"].min())
print("latest_usd_mwh=%.4f" % d["premium_usd_mwh"].iloc[-1])
