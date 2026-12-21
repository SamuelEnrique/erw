#!/usr/bin/env python3
"""Chain 980 part A: each region's day of least electricity drawn from the grid, 2019 to 2025, two routes.
Route 1: the authorities' hourly demand, each region on its own clock, days whole. Route 2: EIA's own daily total for the
region (eia930_daily_demand, Eastern days, the two clock-change days scaled to 24 hours; days under 40% of the median, a fault, left out).
Usage: quietest.py <regional pickle> <region_daily.csv> <out folder>"""
import sys, os, json, csv, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
from dateutil.easter import easter
from regions import TZ
s, m, _ = pd.read_pickle(sys.argv[1]); eia = pd.read_csv(sys.argv[2]); eia["d"] = pd.to_datetime(eia.day).dt.date; rows = []
def rank(q, d): return int((q < q[d]).sum() + 1) if d in q.index else ""
for r in TZ:
    x, mm = s[r], m[r]; g = x.groupby(x.index.date); a = g.mean()[g.count() >= 23]; bad = mm.groupby(mm.index.date).sum(); a = a[bad.reindex(a.index) == 0]
    e = eia[eia.region == r].set_index("d").mwh
    for y in range(2019, 2026):
        p = a[[d.year == y for d in a.index]]; q = e[[d.year == y for d in e.index]]; q = q[q > .4 * q.median()].copy()
        for d in q.index:
            if d.weekday() == 6 and d.month == 3 and 8 <= d.day <= 14: q[d] *= 24 / 23
            if d.weekday() == 6 and d.month == 11 and d.day <= 7: q[d] *= 24 / 25
        X, Z = dt.date(y, 12, 25), easter(y)
        rows.append([r, y, p.idxmin(), f"{p.idxmin():%a}", rank(p, X), rank(p, Z), round(100 * (p.nsmallest(2).iloc[1] / p.min() - 1), 2), q.idxmin(), f"{q.idxmin():%a}", rank(q, X), rank(q, Z)])
H = ["region", "year", "quietest_day", "weekday", "christmas_rank", "easter_rank", "runner_up_above_pct", "eia_daily_quietest_day", "eia_daily_weekday", "eia_daily_christmas_rank", "eia_daily_easter_rank"]
csv.writer(open(os.path.join(sys.argv[3], "quietest_days.csv"), "w", newline="")).writerows([H] + rows)
z = pd.DataFrame(rows, columns=H); k = z[z.year == 2025]; print(k.to_string(index=False))
print("same month both routes 2025:", sum(a.month == b.month for a, b in zip(k.quietest_day, k.eia_daily_quietest_day)), "of 13")
for n, c in (("route 1", "quietest_day"), ("route 2", "eia_daily_quietest_day")):
    print(n, "of 91 region-years: Christmas", sum(d == dt.date(y, 12, 25) for d, y in zip(z[c], z.year)), "Easter", sum(d == easter(y) for d, y in zip(z[c], z.year)), "spring", sum(d.month in (3, 4, 5) for d in z[c]), "weekend", sum(d.weekday() > 4 for d in z[c]), "| most often same day-of-year in a region:", int(z.assign(k=[f"{d:%m%d}" for d in z[c]]).groupby(["region", "k"]).size().max()))
