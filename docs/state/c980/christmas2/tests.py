#!/usr/bin/env python3
"""The objections put to readings (a), (b) and (d): against an ordinary Sunday, against the noise of ordinary days, and by a second
route (the mean of real December days within 4 degF, the same year and the years beside it, no fit). Usage: tests.py <folder>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fit import *; import fit as F
O = sys.argv[1]; day, T = pickle.load(open(O + "/day.pkl", "rb")); xm = [dt.date(y, 12, 25) for y in YEARS]
def exp2(V, TT, sat, sun):
    days = [d for d in V if ordinary(d) and d in TT and 2018 <= d.year <= 2025]; n = {y: sum(d.year == y for d in days) for y in range(2018, 2026)}; days = [d for d in days if n[d.year] >= 8]; ys = sorted({d.year for d in days})
    A = np.array([X(TT[d], d.weekday() == 5, d.weekday() == 6, d.year, ys) for d in days]); b = np.linalg.pinv(A) @ np.array([V[d] for d in days], float); lo, hi = min(TT[d] for d in days), max(TT[d] for d in days)
    return lambda d: X(TT[d], sat, sun, d.year, ys) @ b if d.year in ys and lo - 2 <= TT[d] <= hi + 2 else None
def route2(V, TT, d):
    P = [q for q in V if ordinary(q) and q in TT and abs(q.year - d.year) <= 1 and abs(TT[q] - TT[d]) <= 4]; a, b = [V[q] for q in P if q.weekday() < 5], [V[q] for q in P if q.weekday() > 4]
    return (5 * np.mean(a, axis=0) + 2 * np.mean(b, axis=0)) / 7 if len(a) > 2 and len(b) > 0 else None
c = {}
for f in ("dem", "gen", "natural_gas", "coal", "nuclear"):
    for r in TZ:
        TT = {d: t for (q, d), t in T.items() if q == r}
        if f != "dem" and not any(q == r and f in v for (q, d), v in day.items()): continue
        V = {d: v[f].fillna(0).values for (q, d), v in day.items() if q == r and (clean(v.dem) and v.dem_missing.max() < .01 if f == "dem" else clean(v.gen))}
        W, S = exp2(V, TT, 1 / 7, 1 / 7), exp2(V, TT, 0, 1)
        for d in xm:
            if d in V and d in TT and (w := W(d)) is not None: z = route2(V, TT, d); c[(f, r, d.year)] = (V[d], w, S(d), z)
def tot(f, i, ys=YEARS, need=None): k = [v for (g, r, y), v in c.items() if g == f and y in ys and (i != 3 or v[3] is not None)]; return sum(v[0] for v in k), sum(v[i] for v in k), len(k)
for f in ("dem", "gen", "natural_gas", "coal", "nuclear"):
    print(f"{f:12}", *(f"{n}: {tot(f,i)[0].sum()/tot(f,i)[1].sum()-1:+.1%} ({tot(f,i)[2]})" for n, i in (("average December day", 1), ("ordinary Sunday", 2), ("route 2, real days", 3))), "| by year", " ".join(f"{(a:=tot(f,1,[y]))[0].sum()/a[1].sum()-1:+.0%}" for y in YEARS), "| Sunday by year", " ".join(f"{(a:=tot(f,2,[y]))[0].sum()/a[1].sum()-1:+.0%}" for y in YEARS), "| route 2 by year", " ".join(f"{(a:=tot(f,3,[y]))[0].sum()/a[1].sum()-1:+.0%}({a[2]})" if tot(f,3,[y])[2] else "." for y in YEARS))
g = [(r, y, v[0].sum() / v[1].sum() - 1, v[0].sum() / v[2].sum() - 1) for (f, r, y), v in c.items() if f == "natural_gas"]
print("gas lower than the average December day in", sum(z[2] < 0 for z in g), "of", len(g), "region-Christmases; than a Sunday", sum(z[3] < 0 for z in g))
print("nuclear within 5% in", sum(abs(v[0].sum() / v[1].sum() - 1) < .05 for (f, r, y), v in c.items() if f == "nuclear" and v[1].sum() > 24000), "of", sum(1 for (f, r, y), v in c.items() if f == "nuclear" and v[1].sum() > 24000))
for r in TZ:
    z = [q for q in g if q[0] == r]; s = [v for (f, q, y), v in c.items() if f == "natural_gas" and q == r]; r2 = [v for v in s if v[3] is not None]
    print(f"{NAMES[r]:13} gas pooled {sum(v[0].sum() for v in s)/sum(v[1].sum() for v in s)-1:+.0%} median {np.median([q[2] for q in z]):+.0%} lower in {sum(q[2]<0 for q in z)} of {len(z)} range {min(q[2] for q in z):+.0%} {max(q[2] for q in z):+.0%} | Sunday {np.median([q[3] for q in z]):+.0%} | route 2 {np.median([v[0].sum()/v[3].sum()-1 for v in r2]) if r2 else float('nan'):+.0%} ({len(r2)}) | GWh a day {np.mean([v[1].sum() for v in s])/1000:.0f}")
print("by hour, demand against an ordinary Sunday:", " ".join(f"{z:+.1f}" for z in np.median([(tot('dem',2,[y])[0]/tot('dem',2,[y])[1]-1)*100 for y in YEARS], axis=0)))
print("by hour, gas against the average day:", " ".join(f"{z:+.0f}" for z in (tot('natural_gas',1)[0]/tot('natural_gas',1)[1]-1)*100))
print("hour of the day's highest demand, own clocks: Christmas", [int(np.argmax(tot('dem',1,[y])[0])) for y in YEARS], "expected", [int(np.argmax(tot('dem',1,[y])[1])) for y in YEARS])
W8 = {r: np.nanmedian([v.dem.mean() for (q, d), v in day.items() if q == r and ordinary(d)]) for r in TZ}
NT = {d: sum(T[(r, d)] * W8[r] for r in TZ if (r, d) in T) / sum(W8[r] for r in TZ if (r, d) in T) for d in {d for _, d in T} if sum(W8[r] for r in TZ if (r, d) in T) > .97 * sum(W8.values())}
q = pd.read_csv(O + "/co2.csv", names=["e", "var", "ts", "v"]); q = q[(q.e == "eia930:US48") & (q["var"] == "co2_emissions_generated")]; q["d"] = ts(q.ts).dt.tz_convert("America/New_York").dt.date; q = q.groupby("d").v.agg(["sum", "count"]); V = (q[q["count"] == 24]["sum"] / 1000).to_dict()
W, S = exp2(V, NT, 1 / 7, 1 / 7), exp2(V, NT, 0, 1)
print("CO2, thousand t:", {d.year: (round(V[d]), round(float(W(d))), f"{V[d]/W(d)-1:+.0%}", "Sunday", f"{V[d]/S(d)-1:+.0%}", "route 2", f"{V[d]/z-1:+.0%}" if (z := route2(V, NT, d)) is not None else ".") for d in xm if W(d) is not None}, "| mean fewer", round(np.mean([W(d) - V[d] for d in xm if W(d) is not None])))
lows = {y: sorted((V[d], str(d)) for d in V if d.year == y and d.month == 12)[:2] for y in YEARS}; print("lowest CO2 days of each December:", lows)
import json                                                              # the still's numbers, one region a line
J = {}
for r in TZ:
    q = [(y, z * 100) for (s, y, z, _) in g if s == r]; s = [v for (f, p, y), v in c.items() if f == "natural_gas" and p == r]; b = [(v[0].sum() / v[3].sum() - 1) * 100 for v in s if v[3] is not None]; e = [z for _, z in q]
    J[r] = dict(name=NAMES[r], median=round(float(np.median(e)), 2), lower=int(sum(z < 0 for z in e)), n=len(e), low=round(float(min(e)), 1), high=round(float(max(e)), 1), route2=round(float(np.median(b)), 1) if b else None, n2=len(b), gwh_less=round(float(np.mean([v[1].sum() - v[0].sum() for v in s])) / 1000, 1))
json.dump(J, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gas.json"), "w", newline="\n"), indent=1); print(json.dumps(J))
