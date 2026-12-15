"""Reproduces the card's numbers from its CSV (ERW Research, spot_price_years). Python 3, pandas."""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "erw_2026_research_spot_price_years.csv"
skip = sum(1 for line in open(path, encoding="utf-8") if line.startswith("#"))
d = pd.read_csv(path, skiprows=skip)
m = d.groupby("year")["usd"].mean().sort_index()      # the plain mean of each year's trading days
n = d.groupby("year")["usd"].size().sort_index()
print("years=%d" % len(m))
print("first_year=%d" % m.index[0])
print("last_year=%d" % m.index[-1])
print("mean_last_usd=%.6f" % m.iloc[-1])
for y in m.index:
    print("mean_%d=%.6f" % (y, m[y]))
    print("days_%d=%d" % (y, n[y]))
step = m.diff().dropna()      # each year less the year before
pct = (m.diff() / m.shift(1) * 100).dropna()
big = step.abs().idxmax()
print("largest_change_from=%d" % (big - 1))
print("largest_change_to=%d" % big)
print("largest_change_usd=%.6f" % step[big])
print("largest_change_pct=%.6f" % pct[big])
p = pct.abs().idxmax()
print("largest_pct_from=%d" % (p - 1))
print("largest_pct_to=%d" % p)
print("largest_pct_change_pct=%.6f" % pct[p])
print("largest_pct_change_usd=%.6f" % step[p])
print("highest_year=%d" % m.idxmax())
print("highest_usd=%.6f" % m.max())
print("lowest_year=%d" % m.idxmin())
print("lowest_usd=%.6f" % m.min())
