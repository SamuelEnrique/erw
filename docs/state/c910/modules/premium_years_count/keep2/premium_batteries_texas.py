"""Reproduces the card's numbers from its CSV (ERW Research, premium_batteries_texas). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_premium_batteries_texas.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
full = d[d["partial"] == 0].sort_values("year")
last = full.iloc[-1]
peak = full.loc[full["premium_usd_mwh"].idxmax()]
first = full[full["battery_mw"] >= 100].iloc[0]
print("last_full_year=%d" % last["year"])
print("premium_last=%.4f" % last["premium_usd_mwh"])
print("battery_last=%.1f" % last["battery_mw"])
print("premium_peak_year=%d" % peak["year"])
print("first_fleet_year=%d" % first["year"])
print("premium_first_fleet=%.4f" % first["premium_usd_mwh"])
print("change_from_first_fleet=%.4f" % (last["premium_usd_mwh"] - first["premium_usd_mwh"]))
