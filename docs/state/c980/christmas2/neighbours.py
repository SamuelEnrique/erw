#!/usr/bin/env python3
"""Is the quiet evening Christmas's own? The same sum (5 to 9 pm against an ordinary Sunday at the day's own temperature) for the days round
it, and Christmas evening's place among the evenings of its December, raw. Usage: neighbours.py <folder>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fit import *
O = sys.argv[1]; day, T = pickle.load(open(O + "/day.pkl", "rb")); S = slice(17, 21); fits, VV = {}, {}
for r in TZ:
    TT = {d: t for (q, d), t in T.items() if q == r}; V = {d: v.dem.values for (q, d), v in day.items() if q == r and clean(v.dem) and v.dem_missing.max() < .01}; VV[r] = V
    days = [d for d in V if ordinary(d) and d in TT and 2018 <= d.year <= 2025]; n = {y: sum(d.year == y for d in days) for y in range(2018, 2026)}; days = [d for d in days if n[d.year] >= 8]; ys = sorted({d.year for d in days})
    A = np.array([X(TT[d], d.weekday() == 5, d.weekday() == 6, d.year, ys) for d in days]); fits[r] = (np.linalg.pinv(A) @ np.array([V[d] for d in days]), ys, min(TT[d] for d in days), max(TT[d] for d in days), TT)
print("5 to 9 pm against an ordinary Sunday at the same temperature, %"); 
for m, k in ((12, 22), (12, 23), (12, 24), (12, 25), (12, 26), (12, 27), (12, 28), (12, 31)):
    o = []
    for y in YEARS:
        a = b = c = 0
        for r in TZ:
            B, ys, lo, hi, TT = fits[r]; d = dt.date(y, m, k)
            if d in VV[r] and d in TT and y in ys and lo - 2 <= TT[d] <= hi + 2: a += VV[r][d][S].sum(); b += (X(TT[d], 0, 1, y, ys) @ B)[S].sum(); c += 1
        o.append(f"{(a/b-1)*100:+.1f}({c})" if c > 5 else ".")
    print(f"{m}-{k}", " ".join(o))
print("Christmas evening's place among December's evenings, the 13 regions summed, raw (1 = lowest)")
for y in YEARS:
    e = {}
    for k in range(1, 32):
        d = dt.date(y, 12, k); v = [VV[r].get(d) for r in TZ]
        if all(x is not None for x in v): e[d] = sum(x[S].sum() for x in v)
    X_ = dt.date(y, 12, 25); print(y, (sorted(e.values()).index(e[X_]) + 1 if X_ in e else "not whole"), "of", len(e), "lowest", [str(d)[5:] for d in sorted(e, key=e.get)[:3]])
