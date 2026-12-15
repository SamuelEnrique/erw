"""Reproduces the card's numbers from its CSV (ERW Research, battery_month_revenue). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_battery_month_revenue.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip, dtype={"month": str}).sort_values("month").reset_index(drop=True)
v = d["revenue_total_usd_per_mw"]
hi, lo = v.idxmax(), v.idxmin()
print("months=%d" % len(d))
print("first_month=%s" % d["month"].iloc[0])
print("last_month=%s" % d["month"].iloc[-1])
print("duration_hours=%d" % d["duration_hours"].iloc[0])
print("high_month=%s" % d["month"][hi])
print("high_usd_per_mw=%.4f" % v[hi])
print("low_month=%s" % d["month"][lo])
print("low_usd_per_mw=%.4f" % v[lo])
print("gap_usd_per_mw=%.4f" % (v[hi] - v[lo]))
if v[hi] > 0:
    print("low_below_high_pct=%.6f" % ((v[hi] - v[lo]) / v[hi] * 100))
print("sum_usd_per_mw=%.4f" % v.sum())
print("mean_usd_per_mw=%.4f" % v.mean())
for m, x in zip(d["month"], v):
    print("usd_per_mw_%s=%.4f" % (m, x))
