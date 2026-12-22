#!/usr/bin/env python3
"""Reading (a): the hours of Christmas Day against an average December day and against an ordinary Sunday, each region on its own clock.
Prints the evening by year and region, the noise (every ordinary Sunday left out in turn), a second route (real Sundays within 5 degF,
the same year and the two beside it) and Christmas Eve, Thanksgiving-free; writes hours.csv. Usage: evening.py <folder> <out csv>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fit import *; from collections import defaultdict
O = sys.argv[1]; day, T = pickle.load(open(O + "/day.pkl", "rb")); EVE, AM = slice(17, 21), slice(8, 12)
res, noise, r2 = {}, defaultdict(list), {}
for r in TZ:
    TT = {d: t for (q, d), t in T.items() if q == r}; V = {d: v.dem.values for (q, d), v in day.items() if q == r and clean(v.dem) and v.dem_missing.max() < .01}
    days = [d for d in V if ordinary(d) and d in TT and 2018 <= d.year <= 2025]; n = {y: sum(d.year == y for d in days) for y in range(2018, 2026)}; days = [d for d in days if n[d.year] >= 8]; ys = sorted({d.year for d in days})
    A = np.array([X(TT[d], d.weekday() == 5, d.weekday() == 6, d.year, ys) for d in days]); B = np.array([V[d] for d in days]); G = np.linalg.pinv(A.T @ A); b = G @ A.T @ B; lo, hi = min(TT[d] for d in days), max(TT[d] for d in days)
    h = np.einsum("ij,jk,ik->i", A, G, A)
    for i, d in enumerate(days):
        if d.weekday() == 6: noise[d].append((r, B[i], B[i] - (B[i] - A[i] @ b) / (1 - h[i])))
    for y in YEARS:
        d = dt.date(y, 12, 25)
        if d in V and d in TT and y in ys and lo - 2 <= TT[d] <= hi + 2:
            res[(r, y)] = (V[d], X(TT[d], 1 / 7, 1 / 7, y, ys) @ b, X(TT[d], 0, 1, y, ys) @ b)
            S = [V[q] for q in days if q.weekday() == 6 and abs(q.year - y) <= 1 and abs(TT[q] - TT[d]) <= 5]
            if len(S) >= 2: r2[(r, y)] = (V[d], np.mean(S, axis=0))
pc = lambda k, i, s: (sum(v[0][s].sum() for v in k) / sum(v[i][s].sum() for v in k) - 1) * 100
print("year regions | against a Sunday: 8 am to noon, 5 to 9 pm | against an average December day: the same | route 2 (real Sundays) the same (regions)")
for y in YEARS:
    k = [v for (r, z), v in res.items() if z == y]; q = [v for (r, z), v in r2.items() if z == y]
    print(y, dt.date(y, 12, 25).strftime("%a"), len(k), f"| {pc(k,2,AM):+.1f} {pc(k,2,EVE):+.1f} | {pc(k,1,AM):+.1f} {pc(k,1,EVE):+.1f} |", f"{pc(q,1,AM):+.1f} {pc(q,1,EVE):+.1f} ({len(q)})" if q else ".")
k = list(res.values()); print("all", len(k), f"| {pc(k,2,AM):+.1f} {pc(k,2,EVE):+.1f} | {pc(k,1,AM):+.1f} {pc(k,1,EVE):+.1f} | route 2 {pc(list(r2.values()),1,AM):+.1f} {pc(list(r2.values()),1,EVE):+.1f} ({len(r2)})")
N = [[(sum(a[s].sum() for _, a, e in v) / sum(e[s].sum() for _, a, e in v) - 1) * 100 for s in (AM, EVE)] for v in noise.values() if len(v) >= 9]
N = np.array(N); print(f"noise: {len(N)} ordinary Sundays left out in turn: morning sd {N[:,0].std():.1f}, evening sd {N[:,1].std():.1f}, lowest evening {N[:,1].min():+.1f}; evening less morning sd {(N[:,1]-N[:,0]).std():.1f}, lowest {(N[:,1]-N[:,0]).min():+.1f}")
print("evening less than an ordinary Sunday's in", sum(v[0][EVE].sum() < v[2][EVE].sum() for v in k), "of", len(k), "region-Christmases")
for r in TZ:
    z = [res[(r, y)] for y in YEARS if (r, y) in res]; e = [(v[0][EVE].sum() / v[2][EVE].sum() - 1) * 100 for v in z]; m = [(v[0][AM].sum() / v[2][AM].sum() - 1) * 100 for v in z]
    print(f"{NAMES[r]:13} evening median {np.median(e):+.0f}% range {min(e):+.0f} {max(e):+.0f} lower in {sum(q<0 for q in e)} of {len(e)} | morning median {np.median(m):+.0f}%")
C, W, S = [sum(v[i] for v in k) for i in range(3)]; full = {y for y in YEARS if sum(1 for (r, z) in res if z == y) == 13}
f = 100 / W.mean()
with open(sys.argv[2], "w", newline="\n") as h:
    h.write("hour_beginning_local,christmas,ordinary_sunday,average_december_day,christmas_vs_sunday_pct,christmas_vs_average_pct\n")
    for i in range(24): h.write(f"{i},{C[i]*f:.2f},{S[i]*f:.2f},{W[i]*f:.2f},{(C[i]/S[i]-1)*100:.2f},{(C[i]/W[i]-1)*100:.2f}\n")
print("index, average December day's mean hour = 100"); print(open(sys.argv[2]).read()); print("hour of the biggest gap to a Sunday, by year:", {y: int(np.argmin(sum(v[0] for (r, z), v in res.items() if z == y) / sum(v[2] for (r, z), v in res.items() if z == y))) for y in YEARS})
import json                                                              # the still's numbers, one region a line
J = {}
for r in TZ:
    e = [(res[(r, y)][0][EVE].sum() / res[(r, y)][2][EVE].sum() - 1) * 100 for y in YEARS if (r, y) in res]; z = [(r2[(r, y)][0][EVE].sum() / r2[(r, y)][1][EVE].sum() - 1) * 100 for y in YEARS if (r, y) in r2]
    J[r] = dict(name=NAMES[r], median=round(float(np.median(e)), 2), lower=int(sum(q < 0 for q in e)), n=len(e), low=round(float(min(e)), 1), high=round(float(max(e)), 1), route2=round(float(np.median(z)), 1) if z else None, n2=len(z))
json.dump(J, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "evening.json"), "w", newline="\n"), indent=1); print("route 2 by region:", {v["name"]: (v["route2"], v["n2"]) for v in J.values()})
