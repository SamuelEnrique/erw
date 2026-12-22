#!/usr/bin/env python3
"""Chain 980 part A: a third route for the hand check, standard library only, none of the other scripts' code.
Reads the cut of eia930_ba_demand_hourly (ba,region,ts,value,...), sums a region hour by hour on a fixed winter clock, and
prints the half-climb time of Christmas 2025 and of 4, 11 and 18 December. Usage: hand_check.py <ba_demand.csv>"""
import sys, collections
OFF = {"NY": 5, "TEX": 6, "FLA": 5, "CAL": 8, "MIDW": 6}
D = collections.defaultdict(float)
for l in open(sys.argv[1]):
    b, r, ts, v, *_ = l.split(",")
    if r in OFF and ts.startswith("2025-12"): D[(r, (int(ts[8:10]) - 1) * 24 + int(ts[11:13]) - OFF[r])] += float(v)
def half(r, day):
    v = [D[(r, (day - 1) * 24 + h)] for h in range(24)]
    i = min(range(7), key=lambda h: v[h]); j = max(range(i, 13), key=lambda h: v[h]); t = (v[i] + v[j]) / 2
    k = next(h for h in range(i, j) if v[h] < t <= v[h + 1]); return 60 * (k + (t - v[k]) / (v[k + 1] - v[k]))
for r in OFF:
    x, n = half(r, 25), [half(r, d) for d in (4, 11, 18)]
    print(r, f"Christmas {int(x//60)}:{int(x%60):02d}, Thursdays", [f"{int(a//60)}:{int(a%60):02d}" for a in n], f"later {x - sum(n)/3:.0f} min")
