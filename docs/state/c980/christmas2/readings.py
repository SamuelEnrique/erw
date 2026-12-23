#!/usr/bin/env python3
"""The four readings, every region and Christmas. Usage: readings.py <cuts folder> <out folder>"""
import sys, os, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
D, O = sys.argv[1:3]; H, P, F = hourly(D)
day, T = {}, {}
for r, q in H.items():
    for d, v in q.groupby(q.index.date):
        if len(v) == 24:
            if v.temp.notna().sum() >= 20: T[(r, d)] = v.temp.mean()
            day[(r, d)] = v
pickle.dump((day, T), open(O + "/day.pkl", "wb"))
ok = lambda r, c: [d for (q, d), v in day.items() if q == r and v[c].notna().all() and (c != "dem" or (v.dem_missing.max() < .01 and clean(v.dem)))]
rows = []
for r in TZ:
    A = {c: ok(r, c) for c in ("dem", "gen", "net_in")}
    for y in YEARS:
        X = dt.date(y, 12, 25); o = {"region": r, "year": y, "temp": round(T.get((r, X), np.nan), 1)}
        for c in ("dem", "gen", "net_in"):
            m = matched(T, r, y, A[c]) if X in A[c] else None
            if not m: continue
            o[c + "_n"] = f"{len(m[0])}+{len(m[1])}"
            cols = [c] if c != "gen" else ["gen"] + [f for f in FUELS if f in day[(r, X)]]
            for k in cols:
                g = lambda d, k=k: day[(r, d)][k].fillna(0).sum() if k in day[(r, d)] else 0
                o[k + "_x"], o[k + "_o"] = g(X), avg(g, m)
        rows.append(o)
R = pd.DataFrame(rows); R.to_csv(O + "/readings.csv", index=False)
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40)
for c in ("dem", "coal", "natural_gas", "nuclear", "hydro", "wind", "solar"):
    R["p"] = (R[c + "_x"] / R[c + "_o"] - 1) * 100; print("==", c, "% of an ordinary December day at the same temperature"); z = R.pivot(index="region", columns="year", values="p").round(0); z["med"] = z.median(axis=1); print(z.to_string())
print("== net import, share of demand, points"); R["p"] = (R.net_in_x / R.dem_x - R.net_in_o / R.dem_o) * 100; z = R.pivot(index="region", columns="year", values="p").round(1); z["med"] = z.median(axis=1); print(z.to_string())
print("== all regions held that year, fuel shares of generation: Christmas, ordinary")
for y in YEARS:
    k = R[(R.year == y) & R.gen_x.notna()]; print(y, len(k), "regions |", " ".join(f"{f}:{k[f+'_x'].sum()/k.gen_x.sum():.1%}/{k[f+'_o'].sum()/k.gen_o.sum():.1%}" for f in FUELS[:6]), "| gen", f"{k.gen_x.sum()/k.gen_o.sum()-1:+.1%}", "| by fuel", " ".join(f"{f}{k[f+'_x'].sum()/k[f+'_o'].sum()-1:+.0%}" for f in FUELS[:6]))
