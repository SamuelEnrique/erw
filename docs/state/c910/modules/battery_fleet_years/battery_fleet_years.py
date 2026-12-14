"""Reproduces the card's numbers from its CSV (ERW Research, battery_fleet_years). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_battery_fleet_years.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"month": str})
ends = d[d["kind"] == "year-end"].sort_values("year").reset_index(drop=True)
late = d[d["kind"] == "latest month held"]
a, b = ends["battery_operating_mw"].iloc[0], ends["battery_operating_mw"].iloc[-1]
print("year_ends=%d" % len(ends))
print("first_year=%d" % ends["year"].iloc[0])
print("first_mw=%.4f" % a)
print("last_year=%d" % ends["year"].iloc[-1])
print("last_mw=%.4f" % b)
print("change_mw=%.4f" % (b - a))
if a > 0:
    print("times=%.6f" % (b / a))
for y, v in zip(ends["year"], ends["battery_operating_mw"]):
    print("mw_%d=%.4f" % (y, v))
if len(late):
    print("latest_month=%s" % late["month"].iloc[0])
    print("latest_mw=%.4f" % late["battery_operating_mw"].iloc[0])
