#!/usr/bin/env python3
"""Readings (b) fuels, (c) flows and (d) CO2, by the fit of fit.py. Usage: others.py <folder> <b|c|d>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fit import *
O, part = sys.argv[1:3]; day, T = pickle.load(open(O + "/day.pkl", "rb")); xm = [dt.date(y, 12, 25) for y in YEARS]
def run(V, TT):
    ex, loo, ds, rng = fit(V, TT); x = {}
    for d in xm:
        if d in V and d in TT and (e := ex(d)) is not None: x[d.year] = (float(np.sum(V[d])), float(np.sum(e)))
    return x, float(np.std(loo if loo.ndim == 1 else loo.mean(axis=1))) * 100, len(ds)
# the Lower 48's temperature: the regions' own, weighted by their median December demand
W8 = {r: np.nanmedian([v.dem.mean() for (q, d), v in day.items() if q == r and ordinary(d)]) for r in TZ}
NT = {d: sum(T[(r, d)] * W8[r] for r in TZ if (r, d) in T) / sum(W8[r] for r in TZ if (r, d) in T) for d in {d for _, d in T} if sum(W8[r] for r in TZ if (r, d) in T) > .97 * sum(W8.values())}
show = lambda n, x, sd, k: print(f"{n:28}", " ".join(f"{(x[y][0]/x[y][1]-1)*100:+7.1f}" if y in x else "      ." for y in YEARS), f"| all {(sum(a for a,_ in x.values())/sum(b for _,b in x.values())-1)*100:+.1f}% median {np.median([a/b-1 for a,b in x.values()])*100:+.1f}% | one ordinary day's sd {sd:.1f}% days {k}") if x else print(n, "none")
if part == "b":
    # every region and fuel by its own temperature, hour by hour; a Christmas hour not held is left out of both sides
    tot, reg = {}, {}
    for r in TZ:
        TT = {d: t for (q, d), t in T.items() if q == r}; fs = [f for f in FUELS[:6] if any(q == r and f in v for (q, d), v in day.items())]
        for f in ["gen"] + fs:
            V = {d: v[f].values if f == "gen" else v[f].fillna(0).values for (q, d), v in day.items() if q == r and clean(v.gen)}
            ex, loo, ds, rng = fit(V, TT)
            for d in xm:
                v = day.get((r, d))
                if v is None or d not in TT or (e := ex(d)) is None: continue
                k = v.gen.notna().values
                if k.sum() < 18: continue
                x = np.nansum(np.where(k, v[f].fillna(0).values, 0)); z = np.sum(np.where(k, e, 0)); reg[(r, f, d.year)] = (x / 1000, z / 1000)
                q = tot.setdefault(f, {}).setdefault(d.year, [0, 0, 0]); q[0] += x / 1000; q[1] += z / 1000; q[2] += 1
    print("LOWER 48: Christmas / expected, GWh, regions held"); 
    for f in tot: print(f"{f:12}", " ".join(f"{y}:{a:.0f}/{b:.0f}({n})" for y, (a, b, n) in sorted(tot[f].items())), f"| all {sum(a for a,b,n in tot[f].values())/sum(b for a,b,n in tot[f].values())-1:+.1%} | by year", " ".join(f"{a/b-1:+.0%}" for y, (a, b, n) in sorted(tot[f].items())))
    G = tot["gen"]; print("share of the fall:", {f: f"{sum(b-a for a,b,n in tot[f].values())/sum(b-a for a,b,n in G.values()):.0%}" for f in tot})
    for f in list(tot)[1:]: print("share of generation", f, f"{sum(a for a,b,n in tot[f].values())/sum(a for a,b,n in G.values()):.1%} against {sum(b for a,b,n in tot[f].values())/sum(b for a,b,n in G.values()):.1%}")
    for f in ["gen"] + FUELS[:6]:
        print("--", f)
        for r in TZ:
            x = {y: reg[(r, f, y)] for y in YEARS if (r, f, y) in reg}
            if x and sum(b for a, b in x.values()) > .03 * sum(reg[(r, "gen", y)][1] for y in x): show(NAMES[r], x, 0, len(x))
    pickle.dump((tot, reg), open(O + "/fuel_fit.pkl", "wb"))
if part == "c":
    p = pd.read_csv(O + "/pair.csv", names=["e", "ts", "v"]); p["ts"] = ts(p.ts).dt.tz_convert("America/New_York"); p["d"] = p.ts.dt.date
    g = p.groupby(["e", "d"]).v.agg(["sum", "count", lambda s: s.abs().sum()]); g.columns = ["net", "n", "abs"]; g = g[g.n == 24]
    us = [e for e in p.e.unique() if all(k in TZ for k in e[7:].split("-"))]
    A = g[g.index.get_level_values(0).isin(us)].reset_index(); full = A.groupby("d").e.count(); A = A[A.d.map(full) >= full.median() - 1]
    show("power moved between regions", *run((A.groupby("d")["abs"].sum() / 1000).to_dict(), NT))
    for e in us:
        q = g.loc[e]; V = (q["net"] / 1000).to_dict(); m = np.mean([V[d] for d in V if ordinary(d)])
        if abs(m) < 8: continue
        x, sd, k = run(V, NT); print(f"{e[7:]:11} ordinary {m:+7.0f} GWh | Christmas/expected", " ".join(f"{x[y][0]:.0f}/{x[y][1]:.0f}" for y in x), f"| sd {sd:.0f}%")
    for r in TZ:
        V = {d: v.net_in.sum() / 1000 for (q, d), v in day.items() if q == r and v.net_in.notna().all()}; TT = {d: t for (q, d), t in T.items() if q == r}; x, sd, k = run(V, TT)
        print(f"net in {NAMES[r]:13}", " ".join(f"{x[y][0]:+.0f}/{x[y][1]:+.0f}" for y in x))
if part == "d":
    c = pd.read_csv(O + "/co2.csv", names=["e", "var", "ts", "v"]); c["d"] = ts(c.ts).dt.tz_convert("America/New_York").dt.date
    for e, v in [("US48", "generated"), ("US48", "coal"), ("US48", "natural_gas")] + [(b, "generated") for b in ("CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP")]:
        q = c[(c.e == "eia930:" + e) & (c["var"] == "co2_emissions_" + v)].groupby("d").v.agg(["sum", "count"]); q = q[q["count"] == 24]["sum"] / 1000
        R = {"CISO": "CAL", "ERCO": "TEX", "ISNE": "NE", "MISO": "MIDW", "NYIS": "NY", "PJM": "MIDA", "SWPP": "CENT"}.get(e); TT = {d: t for (r, d), t in T.items() if r == R} if R else NT
        x, sd, k = run(q.to_dict(), TT); show(e + " " + v, x, sd, k)
        if e == "US48": print(" " * 28, "thousand tCO2", " ".join(f"{x[y][0]:.0f}/{x[y][1]:.0f}" for y in x))
    q = pd.read_csv(O + "/us48_daily.csv", names=["t", "v"]); V = {dt.date.fromisoformat(t[:10]): v / 1000 for t, v in zip(q.t, q.v)}; x, sd, k = run(V, NT); show("US48 demand, EIA daily", x, sd, k); print(" " * 28, "GWh", " ".join(f"{x[y][0]:.0f}/{x[y][1]:.0f}" for y in x))
    print("Lower 48 temperature on Christmas", {y: round(NT[dt.date(y,12,25)], 0) for y in YEARS if dt.date(y,12,25) in NT})
