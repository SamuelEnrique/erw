#!/usr/bin/env python3
"""Each Christmas against the average December day it would have been at its own temperature, 2019 to 2025.
For a region (or the Lower 48) and a quantity: least squares over the days of 1 to 21 December, 2018 to 2025, on the day's mean
temperature (straight pieces, bends at 35, 50 and 62 degF), Saturday, Sunday, and a level for each December (8 days held at least; a Christmas more than 2 degF
outside the days fitted is left out). The expected day is that
year's level at Christmas Day's temperature with the weekend weighted 2 in 7. Noise: the same sum on every ordinary December day
left out in turn (its own weekday kept). Usage: fit.py <folder with day.pkl and co2.csv>"""
import sys, os, pickle, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
O = sys.argv[1]; day, T = pickle.load(open(O + "/day.pkl", "rb"))
KN = (35, 50, 62)
def X(temp, sat, sun, y, ys): return np.concatenate([[temp / 10], [max(0, temp - k) / 10 for k in KN], [sat, sun], [float(y == z) for z in ys]])
def fit(V, TT):
    """V {date: value or array}; returns expected(y) and placebo gaps"""
    days = [d for d in V if ordinary(d) and d in TT and 2018 <= d.year <= 2025]; n = {y: sum(d.year == y for d in days) for y in range(2018, 2026)}; days = [d for d in days if n[d.year] >= 8]; ys = sorted({d.year for d in days})
    A = np.array([X(TT[d], d.weekday() == 5, d.weekday() == 6, d.year, ys) for d in days]); B = np.array([V[d] for d in days], float)
    G = np.linalg.pinv(A.T @ A); b = G @ A.T @ B; h = np.einsum("ij,jk,ik->i", A, G, A); res = B - A @ b
    loo = (res.T / (1 - h)).T / B.mean(axis=0)
    lo, hi = min(TT[d] for d in days), max(TT[d] for d in days)
    def exp(d): return X(TT[d], 1 / 7, 1 / 7, d.year, ys) @ b if d.year in ys and lo - 2 <= TT[d] <= hi + 2 else None
    return exp, loo, days, (lo, hi)
if __name__ == "__main__":
    pd.set_option("display.width", 200); out = {}
    xm = [dt.date(y, 12, 25) for y in YEARS]
    print("== demand by region, % against the expected day"); tab = {}
    hx, he = {}, {}
    for r in TZ:
        V = {d: v.dem.values for (q, d), v in day.items() if q == r and clean(v.dem) and v.dem_missing.max() < .01}; TT = {d: t for (q, d), t in T.items() if q == r}
        ex, loo, ds, rng = fit(V, TT)
        for d in xm:
            if d in V and d in TT and ex(d) is not None: hx[(r, d.year)], he[(r, d.year)] = V[d], ex(d)
        tab[NAMES[r]] = [round((hx[(r, y)].sum() / he[(r, y)].sum() - 1) * 100, 1) if (r, y) in hx else None for y in YEARS] + [len(ds), round(loo.mean(axis=1).std() * 100, 1), f"{rng[0]:.0f} to {rng[1]:.0f}", " ".join(f"{TT[d]:.0f}" for d in xm if d in TT)]
    print(pd.DataFrame(tab, index=[*YEARS, "days", "sd", "range", "xmasT"]).T.to_string())
    print("\n== the country, regions held each year, each on its own clock: % by hour 0..23")
    al = []
    for y in YEARS:
        R = [r for r in TZ if (r, y) in hx]; a, b = sum(hx[(r, y)] for r in R), sum(he[(r, y)] for r in R); al.append((a / b - 1) * 100)
        print(y, len(R), f"{a.sum()/b.sum()-1:+.1%}", " ".join(f"{z:.0f}" for z in al[-1]))
    print("median", " ".join(f"{z:.1f}" for z in np.median(al, axis=0)))
    R7 = sum(hx[k] for k in hx) ; E7 = sum(he[k] for k in he); print("pooled Christmas", (R7 / 7e3).round(0).tolist()); print("pooled expected ", (E7 / 7e3).round(0).tolist())
    pickle.dump((hx, he), open(O + "/dem_fit.pkl", "wb"))
