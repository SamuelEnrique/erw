#!/usr/bin/env python3
"""Chain 980 part A: is the late Christmas morning the weather? Each Christmas's morning climb against ordinary working days
of the same region with the same 3 to 9 am temperature (within 4 degF, November to January, same winter and the two beside it),
and against December's Saturdays and Sundays.
Usage: warm_check.py <regional pickle> <folder of tYYYY.csv> <noaa_region_stations.csv>"""
import sys, glob, os, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from regions import TZ; from morning import half
s, m, reg = pd.read_pickle(sys.argv[1])
st = pd.read_csv(sys.argv[3], comment=None, skiprows=sum(1 for l in open(sys.argv[3], encoding="utf-8") if l[0] == "#"))
st = st[st.variable == "station_weight"][["node", "x_region", "value"]].rename(columns={"value": "w"})
t = pd.concat([pd.read_csv(f, names=["e", "ts", "f"]) for f in sorted(glob.glob(sys.argv[2] + "/t20*.csv"))])
t["node"] = t.e.str[5:]; t = t.merge(st, on="node"); t["ts"] = pd.to_datetime(t.ts, utc=True)
t["wf"] = t.w * t.f; g = t.groupby(["x_region", "ts"])[["wf", "w"]].sum(); T = (g.wf / g.w)
D, F = {}, {}
for r, tz in TZ.items():
    x = s[r]
    for d, v in x.groupby(x.index.date):
        if len(v) == 24: D[(r, d)] = v.values
    q = T[r]; q.index = q.index.tz_convert(tz); q = q[(q.index.hour >= 3) & (q.index.hour < 9)]
    for d, v in q.groupby(q.index.date): F[(r, d)] = v.mean()
def ordinary(d):
    return d.weekday() < 5 and not (d.month == 11 and d.day >= 22) and not (d.month == 12 and d.day >= 22) and not (d.month == 1 and (d.day <= 5 or (d.weekday() == 0 and 15 <= d.day <= 21)))
print("region | " + " | ".join(str(y) for y in range(2019, 2026)) + "   minutes later than ordinary working days at the same morning temperature (days matched)")
for r in TZ:
    o = []
    for y in range(2019, 2026):
        X = dt.date(y, 12, 25); 
        if (r, X) not in F: o.append("no temp"); continue
        P = [half(v) for (q, d), v in D.items() if q == r and ordinary(d) and d.month in (11, 12, 1) and dt.date(y - 1, 11, 1) <= d <= dt.date(y + 2, 1, 31) and abs(F.get((r, d), 999) - F[(r, X)]) <= 4]
        o.append(f"{half(D[(r, X)]) - np.mean(P):+.0f} ({len(P)}; later than {np.mean(half(D[(r, X)]) > np.array(P)):.0%})" if len(P) > 4 else f"few ({len(P)})")
    print(r, "|", " | ".join(o))
print("\n2025: morning temperature, Christmas and mean of Thursdays 4, 11, 18; and the climb against each December weekend day, hours")
for r in TZ:
    w = [half(D[(r, dt.date(2025, 12, k))]) / 60 for k in (6, 7, 13, 14, 20, 21)]; c = half(D[(r, dt.date(2025, 12, 25))]) / 60
    print(f"{r:5} {F[(r, dt.date(2025,12,25))]:.0f}F vs {np.mean([F[(r, dt.date(2025,12,k))] for k in (4,11,18)]):.0f}F | xmas {c:.1f}h weekends {[round(z,1) for z in w]} later than {sum(c>z for z in w)} of 6")
print("\nTexas, thousand MW, hours 0 to 13"); 
for d in ("2025-12-04", "2025-12-11", "2025-12-18", "2025-12-25", "2024-12-25", "2023-12-25"): print(d, *[f"{v/1000:.1f}" for v in D[("TEX", dt.date.fromisoformat(d))][:14]])
