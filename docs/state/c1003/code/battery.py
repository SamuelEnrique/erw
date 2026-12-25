#!/usr/bin/env python3
"""Chain 1003, first helper: /cost-of-power/battery worked out again, with no code of the site or of battery_stack.py.
  battery.py inputs            the hub and reserve prices the model needs, cut from the warehouse tables to scratch files, with a
                               look at what they hold (doubled hours, short hours, repeated days)
  battery.py model GRID STRAT  one linear program a local day, 4 hours, written from the method note's rules alone
  battery.py variants          the runs at 92 percent and with the energy faded
  battery.py others            products, repeated days, ERCOT's awards, CAISO's 2025 case and events, the storage nodes
  battery.py extra             Winter Storm Uri under an offer cap; the CO2 row
  battery.py months            my months against battery_stack_monthly, and every figure of the page from my own arithmetic
Local days are the market's; an hour needs all four quarter hours; a day needs every hour of energy and of each product."""
import os, sys, math, datetime as dt
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("POLARS_MAX_THREADS", "4")
from zoneinfo import ZoneInfo
import numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
TMP = "C:/Users/Shared/Documents/erw-c1003/runs/c1003/tmp/battery/"
UTC = dt.timezone.utc
ETA = math.sqrt(0.86)
G = {"ercot": dict(tz="America/Chicago", node="HB_HUBAVG", hist="ercot_all_hub_prices_history", start=dt.date(2018, 1, 1), ast="ercot_as_prices", asent=None,
                   prod={"regup": "REGUP", "regdn": "REGDN", "rrs": "RRS", "ecrs": "ECRS", "nspin": "NSPIN"}),
     "caiso": dict(tz="America/Los_Angeles", node="TH_SP15_GEN-APND", hist="iso_hub_prices_history", start=dt.date(2023, 8, 1), ast="caiso_as_prices", asent="caiso:AS_CAISO_EXP",
                   prod={"regup": "as_price_dam_ru", "regdn": "as_price_dam_rd", "spin": "as_price_dam_sr", "nonspin": "as_price_dam_nr"})}

def scan(t): return pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0)

ALLP = ["regup", "regdn", "rrs", "ecrs", "nspin", "spin", "nonspin"]

def inputs():
    for g, s in G.items():
        parts = []
        for order, t in enumerate([s["hist"], "iso_rtm_hub_prices", "iso_dam_hub_prices"]):
            d = scan(t).filter((pl.col("node") == s["node"]) & pl.col("market").is_in([g + "_rtm", g + "_dam"])).select("market", "variable", "ts_utc", "value", "unit").collect()
            parts.append(d.with_columns(pl.lit(order).alias("o")))
            print(g, t, d.group_by("market", "variable", "unit").agg(pl.len(), pl.col("ts_utc").min().alias("a"), pl.col("ts_utc").max().alias("b")).sort("market").rows())
        e = pl.concat(parts).with_columns(pl.col("value").cast(pl.Float64))
        e = e.filter(pl.col("ts_utc") >= "2017-12-31")
        dup = e.group_by("market", "ts_utc").agg(pl.col("value").n_unique().alias("n"), (pl.col("value").max() - pl.col("value").min()).alias("gap"))
        print(g, "intervals two tables give two values:", dup.filter(pl.col("gap") > 0.005).group_by("market").agg(pl.len(), pl.col("gap").max()).rows())
        e.sort("o").unique(["market", "ts_utc"], keep="first").sort("market", "ts_utc").write_csv(TMP + f"energy_{g}.csv")
        a = scan(s["ast"])
        a = a.filter(pl.col("variable") == "mcpc_dam") if g == "ercot" else a.filter(pl.col("entity") == s["asent"])
        a = a.select("entity", "variable", "ts_utc", "value", "unit").collect().with_columns(pl.col("value").cast(pl.Float64))
        a = a.with_columns((pl.col("entity").str.split(":").list.get(1) if g == "ercot" else pl.col("variable")).alias("p"))
        print(g, a.group_by("p", "unit").agg(pl.len(), pl.col("ts_utc").n_unique().alias("hours"), pl.col("ts_utc").min().alias("a"), pl.col("ts_utc").max().alias("b"), pl.col("value").min().alias("lo"), pl.col("value").max().alias("hi")).sort("p").rows())
        a.select("p", "ts_utc", "value").write_csv(TMP + f"as_{g}.csv")

def hours_of(day, tz):
    z = ZoneInfo(tz)
    a = dt.datetime.combine(day, dt.time(), z).astimezone(UTC); b = dt.datetime.combine(day + dt.timedelta(1), dt.time(), z).astimezone(UTC)
    return [a + dt.timedelta(hours=k) for k in range(int((b - a).total_seconds() // 3600))]
iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")

def need(g, p, day):
    if g == "caiso": return 1.0 if p in ("regup", "regdn") else 0.5
    rtc = day >= dt.date(2025, 12, 5)
    if p == "ecrs": return None if day < dt.date(2023, 6, 10) else 1.0 if rtc else 2.0
    if p == "nspin": return 4.0 if day >= dt.date(2022, 12, 9) else 1.0
    return 0.5 if rtc else 1.0

def solve(p, res, D):
    """p: hourly energy price; res: {product: (prices, hours, up)}. Variables per hour: charge, discharge, stored at the end, awards."""
    from scipy.optimize import linprog, milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix
    T = len(p); K = list(res); n = T * (3 + len(K))
    C, Di, S = (lambda t: t), (lambda t: T + t), (lambda t: 2 * T + t)
    R = lambda k, t: (3 + k) * T + t
    c = np.zeros(n); c[:T] = p; c[T:2 * T] = -np.asarray(p)
    for k, q in enumerate(K): c[(3 + k) * T:(4 + k) * T] = -np.asarray(res[q][0])
    Ae = lil_matrix((T, n)); be = np.zeros(T)
    for t in range(T):
        Ae[t, S(t)] = 1; Ae[t, C(t)] = -ETA; Ae[t, Di(t)] = 1 / ETA
        if t: Ae[t, S(t - 1)] = -1
    rows, b = [], []
    for t in range(T):
        up = {R(k, t): 1.0 for k, q in enumerate(K) if res[q][2]}; dn = {R(k, t): 1.0 for k, q in enumerate(K) if not res[q][2]}
        rows.append({Di(t): 1.0, **up}); b.append(1); rows.append({C(t): 1.0, **dn}); b.append(1)
        e = {R(k, t): res[q][1] / ETA for k, q in enumerate(K) if res[q][2]}; f = {R(k, t): res[q][1] * ETA for k, q in enumerate(K) if not res[q][2]}
        rows.append({**e, S(t): -1.0}); b.append(0); rows.append({**f, S(t): 1.0}); b.append(D)
        if t: rows.append({**e, S(t - 1): -1.0}); b.append(0); rows.append({**f, S(t - 1): 1.0}); b.append(D)
        else: rows.append(e); b.append(0)
    rows.append({Di(t): 1 / ETA for t in range(T)}); b.append(D)
    A = lil_matrix((len(rows), n))
    for i, r in enumerate(rows):
        for j, v in r.items(): A[i, j] = v
    ub = np.ones(n); ub[2 * T:3 * T] = D
    r = linprog(c, A_ub=A.tocsr(), b_ub=b, A_eq=Ae.tocsr(), b_eq=be, bounds=np.c_[np.zeros(n), ub], method="highs")
    assert r.status == 0, r.message
    x = r.x
    if any(p[t] < 0 and x[C(t)] > 1e-7 and x[Di(t)] > 1e-7 for t in range(T)):  # a switch: charge or discharge
        from scipy.sparse import hstack, vstack, csr_matrix
        N = n + T; top = hstack([A.tocsr(), csr_matrix((A.shape[0], T))]); eq = hstack([Ae.tocsr(), csr_matrix((T, T))]); sw = lil_matrix((2 * T, N))
        for t in range(T): sw[t, C(t)] = 1; sw[t, n + t] = -1; sw[T + t, Di(t)] = 1; sw[T + t, n + t] = 1
        r = milp(np.r_[c, np.zeros(T)], constraints=[LinearConstraint(top, -np.inf, b), LinearConstraint(eq, 0, 0), LinearConstraint(sw.tocsr(), -np.inf, np.r_[np.zeros(T), np.ones(T)])],
                 integrality=np.r_[np.zeros(n), np.ones(T)], bounds=Bounds(0, np.r_[ub, np.ones(T)])); assert r.status == 0; x = r.x
    en = float(sum(p[t] * (x[Di(t)] - x[C(t)]) for t in range(T)))
    return en, {q: float(np.dot(res[q][0], x[(3 + k) * T:(4 + k) * T])) for k, q in enumerate(K)}, float(x[T:2 * T].sum()), float(x[S(T - 1)])

def model(g, strat, D=4.0, a=None, z=None, tag=""):
    s = G[g]; mk = g + ("_rtm" if strat == "foresight" else "_dam"); per = 4 if strat == "foresight" else 1
    e = pl.read_csv(TMP + f"energy_{g}.csv").filter(pl.col("market") == mk).with_columns(pl.col("ts_utc").str.slice(0, 13).alias("h")).group_by("h").agg(pl.len().alias("n"), pl.col("value").mean())
    E = {h: v for h, n, v in e.iter_rows() if n == per}; print("hours not whole:", e.filter(pl.col("n") != per).height)
    A = {(p, t[:13]): v for p, t, v in pl.read_csv(TMP + f"as_{g}.csv").iter_rows()}
    last = max(k[1] for k in A); day = a or s["start"]; end = z or dt.date.fromisoformat(last[:10]); out = []
    while day <= end:
        H = [iso(t)[:13] for t in hours_of(day, s["tz"])]
        P = [q for q in s["prod"] if need(g, q, day) is not None]
        noe = any(h not in E for h in H); noa = any((s["prod"][q], h) not in A for q in P for h in H)
        # ERCOT began to buy ECRS during 10 June 2023: the hours before it are not hours of the product
        if noe or noa: out.append((day.isoformat(), "energy" if noe else "ancillary", None, None, None, None, len(H)) + (None,) * 7)
        else:
            en, pr, dis, left = solve([E[h] for h in H], {q: ([A[(s["prod"][q], h)] for h in H], need(g, q, day), q != "regdn") for q in P}, D)
            out.append((day.isoformat(), "held", en, sum(pr.values()), dis, left, len(H)) + tuple(pr.get(q, 0.0) for q in ALLP))
        day += dt.timedelta(1)
    d = pl.DataFrame(out, schema=["day", "state", "energy", "ancillary", "mwh", "left", "hours"] + ALLP, orient="row", infer_schema_length=None); d.write_csv(TMP + f"days_{g}_{strat}_{int(D)}{tag}.csv")
    print(g, strat, d.group_by("state").len().rows(), "left out:", d.filter(pl.col("state") != "held").select("day", "state").rows()[:40])

def table(g, pre):
    t = "live_%s_" % g; import glob
    d = pl.concat([pl.read_csv(f, schema_overrides={"value": pl.Float64}) for f in sorted(glob.glob(TMP + t + "*.csv")) if os.path.getsize(f) > 60])
    d = d.filter(pl.col("variable").str.starts_with(pre)).with_columns(pl.col("ts_utc").str.slice(0, 7).alias("m"), pl.col("variable").str.slice(len(pre)).alias("k"))
    return {(m, k): v for m, k, v in d.select("m", "k", "value").iter_rows()}

def irr_npv(rev_kw, capex=1110.0, share=.2, i=.08, n=20, fom=22.0, deg=.026, hurdle=.12, tax=.21, life=20):
    debt = capex * share; pay = debt * i / (1 - (1 + i) ** -n); bal = debt; dep = [.2, .32, .192, .1152, .1152, .0576]; fl = [-(capex - debt)]
    for y in range(1, life + 1):
        it = bal * i; bal -= pay - it; r = rev_kw * (1 - deg) ** (y - 1)
        ti = r - fom - it - (capex * dep[y - 1] if y <= 6 else 0); fl.append(r - fom - pay - tax * ti)
    f = lambda h: sum(x / (1 + h) ** k for k, x in enumerate(fl)); g = [-.99 + .0005 * k for k in range(22000)]
    v = [f(h) for h in g]; roots = [round(100 * g[k], 1) for k in range(1, len(g)) if v[k - 1] * v[k] < 0]
    return f(hurdle), roots, fl

def months():
    for g in ("ercot", "caiso"):
        d = pl.read_csv(TMP + f"days_{g}_foresight_4.csv", infer_schema_length=None).with_columns(pl.col("day").str.slice(0, 7).alias("m"))
        mine = {r[0]: r[1:] for r in d.group_by("m").agg((pl.col("state") == "held").sum().alias("n"), pl.col("energy").sum(), pl.col("ancillary").sum(), pl.col("mwh").sum(), pl.len()).sort("m").iter_rows()}
        t = table(g, "foresight_4h_"); worst = []
        for m, (n, e, a, mwh, k) in mine.items():
            if (m, "revenue_total_usd_per_mw") not in t: print(g, m, "not in the live set"); continue
            worst.append((abs(e + a - t[m, "revenue_total_usd_per_mw"]), m, e + a, t[m, "revenue_total_usd_per_mw"], abs(e - t[m, "revenue_energy_usd_per_mw"]), n - t[m, "days_held"]))
        worst.sort(reverse=True); print(g, len(worst), "months; the widest total gaps (USD/MW):", [(w[1], round(w[0], 4)) for w in worst[:5]], "energy split widest:", max(w[4] for w in worst), "days differ:", [w[1] for w in worst if w[5]])
        T = {m: (e, a) for m, (n, e, a, mwh, k) in mine.items() if (m, "revenue_total_usd_per_mw") in t and n / __import__("calendar").monthrange(int(m[:4]), int(m[5:]))[1] >= .9}
        ms = sorted(T)
        for y in sorted({m[:4] for m in ms}):
            q = [T[m] for m in ms if m[:4] == y]; print("  ", y, len(q), "months: energy %.2f ancillary %.2f total %.2f" % (sum(x[0] for x in q) / 1e3, sum(x[1] for x in q) / 1e3, sum(sum(x) for x in q) / 1e3))
        l12 = ms[-12:]; e12, a12 = sum(T[m][0] for m in l12) / 1e3, sum(T[m][1] for m in l12) / 1e3; r = e12 + a12
        print("  last twelve", l12[0], l12[-1], "%.4f energy %.4f ancillary %.4f share %.1f" % (r, e12, a12, 100 * a12 / r))
        l36 = sorted(ms[-36:], key=lambda m: sum(T[m])); print("  36 from", ms[-36], "ranks 3 to 5:", [(m, round(sum(T[m]) * 100)) for m in l36[2:5]])
        ds = round(1110 * 1000 * .2 * .08 / (1 - 1.08 ** -20) * 100); print("  debt a year", ds, "coverage %.3f" % ((r * 1e5 - 22e5) / ds), "toll at 1.25: %.3f" % ((1.25 * ds + 22e5) / 1.2e6))
        cal = lambda S: sum(sum(sum(S[m]) for m in S if m[5:] == "%02d" % k) / sum(1 for m in S if m[5:] == "%02d" % k) for k in range(1, 13)) / 1e3
        print("  every month held: %.2f" % cal(T))
        npv, roots, fl = irr_npv(r); print("  NPV %.2f roots %s last flow %.2f before tax %.2f" % (npv, roots, fl[-1], irr_npv(r, tax=0)[0]))
        for nm, kw in {"capex 620": dict(capex=620), "capex 1600": dict(capex=1600), "fom 12": dict(fom=12), "fom 53.44": dict(fom=53.44), "share 60": dict(share=.6), "deg 0": dict(deg=0), "life 15": dict(life=15, n=15)}.items(): print("    ", nm, "%.2f" % irr_npv(r, **kw)[0], end=";")
        print()
        if g == "ercot":
            ev = {"uri": ("2021-02-07", "2021-02-24"), "elliott": ("2022-12-19", "2022-12-29"), "heat": ("2023-08-01", "2023-09-10")}; allm = sum(sum(x) for x in T.values())
            print("  February 2021 share of all %.1f, months held %d" % (100 * sum(T["2021-02"]) / allm, len(T)))
            dd = {r[0]: ((r[1] or 0) + (r[2] or 0)) for r in d.select("day", "energy", "ancillary").iter_rows()}; cut = {k: {x: v for x, v in dd.items() if a <= x <= b} for k, (a, b) in ev.items()}
            for nm, ks in {"uri": ["uri"], "elliott": ["elliott"], "heat": ["heat"], "all": list(ev)}.items():
                S = {m: list(x) for m, x in T.items()}
                for k in ks:
                    for x, v in cut[k].items(): S[x[:7]][0] -= v
                print("  less", nm, "%.2f" % cal(S), "window %.2f" % (sum(sum(cut[k].values()) for k in ks) / 1e3))
        for y in ("2021", "2025", "2024"):
            q = [sum(T[m]) for m in ms if m[:4] == y]
            if len(q) == 12: print("  NPV at", y, "%.2f million" % (irr_npv(sum(q) / 1e3)[0] / 10))

def variants():
    """Efficiency 92 (the sensitivity's high case), and the energy faded with the power kept (the note under the degradation field)."""
    global ETA
    a, z = dt.date(2025, 11, 1), dt.date(2026, 10, 31); keep = ETA
    ETA = math.sqrt(.92); model("ercot", "foresight", 4.0, a, z, "_rte92"); model("caiso", "foresight", 4.0, dt.date(2025, 12, 1), dt.date(2026, 11, 30), "_rte92"); ETA = keep
    tot = lambda t: (lambda d: (d["energy"].sum() + d["ancillary"].sum()) / 1e3)(pl.read_csv(TMP + t, infer_schema_length=None))
    for g in ("ercot", "caiso"): v = tot(f"days_{g}_foresight_4_rte92.csv"); print(g, "at 92 percent %.4f, NPV %.2f" % (v, irr_npv(v)[0]))
    a, z = dt.date(2025, 10, 1), dt.date(2026, 9, 30); base = None
    for y in (1, 2, 10, 20):
        model("ercot", "foresight", 4 * .974 ** (y - 1), a, z, f"_fade{y}"); v = tot(f"days_ercot_foresight_{int(4 * .974 ** (y - 1))}_fade{y}.csv"); base = base or v; print("  year", y, "%.4f, %.2f percent of the first" % (v, 100 * v / base))
    print("  before tax at 1.1 percent a year: %.2f" % irr_npv(80.4016, deg=.011, tax=0)[0])

def others():
    for g in ("ercot", "caiso"):
        d = pl.read_csv(TMP + f"days_{g}_foresight_4.csv", infer_schema_length=None).with_columns(pl.col("day").str.slice(0, 7).alias("m"), pl.col("day").str.slice(0, 4).alias("y"))
        t = table(g, "foresight_4h_"); P = G[g]["prod"]; lo, hi = ("2025-11", "2026-10") if g == "ercot" else ("2025-12", "2026-11")
        mo = d.filter(pl.col("m") <= hi).group_by("m").agg([pl.col(q).sum() for q in P]).sort("m"); w = {q: max((abs(v - t.get((m, f"revenue_{q}_usd_per_mw"), 0)), m) for m, v in mo.select("m", q).iter_rows()) for q in P}
        print(g, "widest month gap by product, USD/MW:", w)
        print("  last twelve by product, USD for 100 MW:", {q: round(100 * d.filter((pl.col("m") >= lo) & (pl.col("m") <= hi))[q].sum()) for q in P})
        for y, r in d.filter(pl.col("m") <= hi).group_by("y").agg([pl.col(q).sum() * 100 for q in P]).sort("y").rows_by_key("y", unique=True).items(): print("  ", y, [round(v) for v in r])
        # days that are the day before's, hour for hour
        A = {}; [A.setdefault(p, {}).__setitem__(t_[:13], v) for p, t_, v in pl.read_csv(TMP + f"as_{g}.csv").iter_rows()]
        E = {}; [E.setdefault(mk, {}).__setitem__(t_, v) for mk, t_, v in pl.read_csv(TMP + f"energy_{g}.csv").select("market", "ts_utc", "value").iter_rows()]
        def same(series, fmt):
            out = []; day = G[g]["start"]
            while day <= dt.date(2026, 11, 30):
                H1 = hours_of(day, G[g]["tz"]); H0 = hours_of(day - dt.timedelta(1), G[g]["tz"])
                a = [series.get(fmt(h)) for h in H1]; b = [series.get(fmt(h)) for h in H0]
                if len(a) == len(b) and None not in a and a == b and len(set(a)) > 1: out.append(day.isoformat())
                day += dt.timedelta(1)
            return out
        print("  days equal to the day before:", {**{p: same(v, lambda h: iso(h)[:13]) for p, v in A.items()}, **{k: same(v, iso) for k, v in E.items()}})
    a = scan("ercot_storage_dam_awards_monthly").filter(pl.col("entity").is_in(["ercot:esr_fleet", "ercot:esr_class_4h_and_over"])).select("entity", "variable", "ts_utc", "value").collect()
    a = {(e, v, m[:7]): float(x) for e, v, m, x in a.iter_rows()}; f = "ercot:esr_fleet"; ms = sorted({k[2] for k in a if k[0] == f})
    print("awards, fleet: days held of days in the month", [(m, a.get((f, "days_held", m)), a.get((f, "days_in_month", m)), round(a.get((f, "mw", m), 0))) for m in ms[-14:]])
    t = table("ercot", "foresight_4h_"); w = ["2026-%02d" % k for k in range(1, 9)]; prod = ["ancillary", "regup", "regdn", "rrs", "ecrs", "nspin"]
    for p in prod: up = sum(t[m, f"revenue_{p}_usd_per_mw"] for m in w) * 100; lo_ = sum(a[f, f"revenue_{p}_usd_per_mw", m] for m in w) * 100; print("  ", p, round(up), round(lo_), "%.1f" % (100 * lo_ / up))
    print("  energy", round(sum(t[m, "revenue_energy_usd_per_mw"] for m in w) * 100), "per kW-month", [round(sum(x[m] for m in w) / 8e3, 4) for x in ({m: t[m, "revenue_ancillary_usd_per_mw"] for m in w}, {m: a[f, "revenue_ancillary_usd_per_mw", m] for m in w})])
    c = "ercot:esr_class_4h_and_over"; print("  class 4h+:", round(sum(a.get((c, "revenue_ancillary_usd_per_mw", m), 0) for m in w[1:]) * 100), "fleet", round(sum(a[f, "revenue_ancillary_usd_per_mw", m] for m in w[1:]) * 100), "model", round(sum(t[m, "revenue_ancillary_usd_per_mw"] for m in w[1:]) * 100), [(m, a.get((c, "mw", m))) for m in w])
    d = pl.read_csv(TMP + "days_caiso_dayahead_4.csv", infer_schema_length=None).filter(pl.col("day").str.starts_with("2025") & (pl.col("state") == "held")); print("CAISO day-ahead 2025: energy %.2f regulation %.2f per kW, days %d" % (d["energy"].sum() / 1e3, (d["regup"].sum() + d["regdn"].sum()) / 1e3, d.height))
    d = pl.read_csv(TMP + "days_caiso_foresight_4.csv", infer_schema_length=None)
    for x, z in [("2023-08-15", "2023-08-17"), ("2023-08-28", "2023-08-30"), ("2024-07-03", "2024-07-11"), ("2024-07-15", "2024-07-15"), ("2024-07-24", "2024-07-25"), ("2024-08-05", "2024-08-07"), ("2024-09-04", "2024-09-09"), ("2025-01-20", "2025-01-21"), ("2026-09-09", "2026-09-10"), ("2026-10-05", "2026-10-08")]:
        q = d.filter((pl.col("day") >= x) & (pl.col("day") <= z)); print("  event", x, z, "%.2f" % ((q["energy"].sum() + q["ancillary"].sum()) / 1e3))
    # the storage nodes' band: the page's twelve months, weighted by days, and one month again from the daily table
    n = scan("node_basis_summary").filter((pl.col("entity") == "ercot:HB_HUBAVG") & pl.col("variable").str.starts_with("dam_storage_")).select("variable", "ts_utc", "value").collect(); n = {(v[12:], m[:7]): float(x) for v, m, x in n.iter_rows()}
    w = ["2025-11", "2025-12"] + ["2026-%02d" % k for k in range(1, 11)]; dd = sum(n["days", m] for m in w); print("nodes", dd, {k: round(sum(n[k, m] * n["days", m] for m in w) / dd, 2) for k in ("spread_4h_p10", "spread_4h_p50", "spread_4h_p90", "hub_spread_4h", "share_wider_pct")})

def extra():
    """Winter Storm Uri with prices cut at an offer cap, and the CO2 row from the page's own dispatch file."""
    s = G["ercot"]; E = dict(pl.read_csv(TMP + "energy_ercot.csv").filter(pl.col("market") == "ercot_rtm").group_by(pl.col("ts_utc").str.slice(0, 13)).agg(pl.col("value").mean()).iter_rows())
    A = {(p, t[:13]): x for p, t, x in pl.read_csv(TMP + "as_ercot.csv").iter_rows()}
    print("reserve prices over 9,000 in February 2021, hours by product:", {q: sum(1 for (p, t), x in A.items() if p == q and x > 9000) for q in s["prod"].values()}, "elsewhere:", sum(1 for (p, t), x in A.items() if x > 9000 and t[:7] != "2021-02"))
    for cap in (1e9, 9000, 5000):
        r = 0
        for k in range(18):
            day = dt.date(2021, 2, 7) + dt.timedelta(k); H = [iso(t)[:13] for t in hours_of(day, s["tz"])]; Q = [q for q in s["prod"] if need("ercot", q, day) is not None]
            en, pr, _, _ = solve([min(E[h], cap) for h in H], {q: ([min(A[s["prod"][q], h], cap) for h in H], need("ercot", q, day), q != "regdn") for q in Q}, 4.0); r += en + sum(pr.values())
        print("  Uri window, prices cut at", cap, "%.2f per kW" % (r / 1e3))
    c = scan("carbon_intensity_hourly").filter((pl.col("entity") == "eia930:ERCO") & (pl.col("variable") == "intensity_demand") & (pl.col("ts_utc") >= "2025-10-31")).select("ts_utc", "value").collect(); I = {t[:13]: float(v) for t, v in c.iter_rows()}
    d = pl.read_csv("C:/Users/Shared/Documents/erw-c1003/site/public/battery/erw_2026_battery_dispatch.csv", comment_prefix="#", infer_schema_length=None).filter(pl.col("in_last_twelve") == 1)
    kg = 0; n = 0; out = []
    for (day,), q in d.group_by("local_day", maintain_order=True):
        r = [(I.get(h.replace(" ", "T")[:13]), a, b, z) for h, a, b, z in q.select("hour_utc", "charge_mw", "discharge_mw", "soc_mwh").iter_rows()]
        if any(i is None and (a > 1e-9 or b > 1e-9) for i, a, b, z in r): out.append(day); continue
        ch = sum(a for _, a, _, _ in r); ci = sum(i * a for i, a, _, _ in r if a > 1e-9); dc = sum(i * b for i, _, b, _ in r if b > 1e-9); left = r[-1][3] / ETA
        kg += dc - ci + (left * ci / ch if ch else 0); n += 1
    print("  CO2 at the average rate: %.0f t for 100 MW over %d days, left out %s" % (kg / 10, n, out))

if __name__ == "__main__":
    if sys.argv[1] == "inputs": inputs()
    elif sys.argv[1] == "model": model(sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 4.0)
    elif sys.argv[1] == "months":
        months()
    elif sys.argv[1] == "variants": variants()
    elif sys.argv[1] == "others": others()
    elif sys.argv[1] == "extra": extra()
