"""Reproduces the card's numbers from its CSV (ERW Research, battery_spread_hubs). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_battery_spread_hubs.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
g = d.groupby("hub").agg(s=("sum_daily_gap_usd_mwh", "sum"), days=("days", "sum"))
g["gap"] = g["s"] / g["days"]
for hub, r in g.iterrows():
    print("%s_gap_usd_mwh=%.4f" % (hub.lower(), r["gap"]))
print("days=%d" % int(g["days"].iloc[0]))
print("widest_hub=%s" % g["gap"].idxmax())
print("widest_gap_usd_mwh=%.4f" % g["gap"].max())
print("narrowest_hub=%s" % g["gap"].idxmin())
print("narrowest_gap_usd_mwh=%.4f" % g["gap"].min())
print("hubs_apart_usd_mwh=%.4f" % (g["gap"].max() - g["gap"].min()))
print("widest_hub_widest_day_gap_usd_mwh=%.4f" % d[d["hub"] == g["gap"].idxmax()]["widest_day_gap_usd_mwh"].max())
