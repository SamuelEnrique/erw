"""Reproduces the card's numbers from its CSV (ERW Research, battery_half_revenue_texas). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_battery_half_revenue_texas.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip).sort_values("rank")
total = d["revenue_usd"].sum()
run = d["revenue_usd"].cumsum()
n_half = int((run < total / 2).sum()) + 1
half = d[d["rank"] <= n_half]
print("discharge_hours=%d" % len(d))
print("revenue_total_usd=%.2f" % total)
print("half_hours=%d" % n_half)
print("half_days=%d" % half["day"].nunique())
print("half_threshold_price=%.2f" % half["price_usd_mwh"].min())
print("top_price=%.2f" % d["price_usd_mwh"].max())
