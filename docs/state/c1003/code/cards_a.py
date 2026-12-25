"""Chain 1003, slug cards_a: six of Research's cards worked again from the warehouse tables. Own code; nothing of the
cards' builders is imported. Run: python cards_a.py prices | lunch | days | hours | queue   (one part at a time)

Reads warehouse/output of the main checkout with polars, only the columns and rows needed. Compares every number with
site/data/findings/<card>.json. No figure of a held grid is read or printed: the grid card's panels are ERCOT, CAISO, SPP.
"""
import json
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("POLARS_MAX_THREADS", "2")
import numpy as np
import pandas as pd
import polars as pl

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
ROOT = "C:/Users/Shared/Documents/erw-c1003/"
CARDS = ROOT + "site/data/findings/"
TMP = ROOT + "runs/c1003/tmp/cards_a/"
os.makedirs(TMP, exist_ok=True)


def scan(t):
    return pl.scan_csv(OUT + t + ".csv", comment_prefix="#", infer_schema_length=0)


def card(name):
    return json.load(open(CARDS + name + ".json", encoding="utf-8"))


TALLY = {}


def same(card_name, what, mine, theirs, tol=1e-6):
    ok = (mine is None and theirs is None) or (mine is not None and theirs is not None and abs(mine - theirs) <= tol * max(1.0, abs(theirs)))
    t = TALLY.setdefault(card_name, [0, 0])
    t[0] += 1
    t[1] += ok
    if not ok:
        print("  DIFFERS", card_name, what, "mine", mine, "card", theirs)


def tally():
    for k, (n, ok) in TALLY.items():
        print(f"{k}: {n} compared, {ok} agree, {n - ok} differ")


# ---------------------------------------------------------------- prices
SERIES = {"ercot": ("ercot_rtm", "HB_HUBAVG", "America/Chicago"), "caiso": ("caiso_rtm", "TH_SP15_GEN-APND", "America/Los_Angeles"),
          "spp_s": ("spp_rtm", "SPPSOUTH_HUB", "America/Chicago"), "spp_n": ("spp_rtm", "SPPNORTH_HUB", "America/Chicago")}


def quarter_hours(key, with_2018=False):
    """Real-time 15-minute prices of a hub, history then live, one row an interval; prints where the two tables disagree."""
    m, node, tz = SERIES[key]
    f = TMP + f"q_{key}.parquet"
    if not os.path.exists(f):
        parts = []
        for t in ["ercot_all_hub_prices_history"] if key == "ercot" else ["iso_hub_prices_history", "iso_hub_prices_history_2018"]:
            parts.append(scan(t).filter((pl.col("market") == m) & (pl.col("node") == node)).select("ts_utc", "value").collect(engine="streaming").with_columns(src=pl.lit(t)))
        parts.append(scan("iso_rtm_hub_prices").filter((pl.col("market") == m) & (pl.col("node") == node)).select("ts_utc", "value").collect(engine="streaming").with_columns(src=pl.lit("live")))
        pl.concat(parts).write_parquet(f)
    d = pl.read_parquet(f).to_pandas()
    d["value"] = d["value"].astype(float)
    d["ts"] = pd.to_datetime(d["ts_utc"], utc=True)
    h, live = d[d["src"] != "live"], d[d["src"] == "live"]
    both = h.merge(live, on="ts_utc")
    print(f"{key}: history {len(h)}, live {len(live)}, in both {len(both)}, of which differ {(abs(both.value_x - both.value_y) > 0.005).sum()}")
    if not with_2018:
        h = h[h["src"] != "iso_hub_prices_history_2018"]
    d = pd.concat([h, live]).drop_duplicates("ts_utc").sort_values("ts")
    loc = d["ts"].dt.tz_convert(tz)
    d["y"], d["m"], d["d"] = loc.dt.year, loc.dt.strftime("%Y-%m"), loc.dt.strftime("%Y-%m-%d")
    return d


def henry():
    g = scan("eia_fuel_spot_prices").filter((pl.col("entity") == "eia:henry_hub") & (pl.col("variable") == "spot_price") & (pl.col("ts_utc") >= "2018-01-01")).select("ts_utc", "value").collect().to_pandas()
    g["value"] = g["value"].astype(float)
    g["day"] = g["ts_utc"].str[:10]
    return g


def part_prices():
    c = card("gas_sets_price")
    g = henry()
    hh = g.groupby(g["day"].str[:7])["value"].mean()
    daily = g.set_index(pd.to_datetime(g["day"]))["value"]
    print("Henry Hub, yearly mean:", g.groupby(g["day"].str[:4])["value"].mean().round(3).to_dict(), "newest", g["day"].max())
    years = [int(y) for y in c["chart"]["x"]]
    for key, name in (("ercot", "ERCOT"), ("caiso", "CAISO"), ("spp_s", "SPP")):
        theirs = next(s for s in c["chart"]["series"] if s["name"] == name)
        d = quarter_hours(key, with_2018=(key == "spp_s"))
        n15 = d.groupby("y").size()
        d["hour"] = d["ts"].dt.floor("h")
        h = d.groupby("hour").agg(p=("value", "mean"), n=("value", "size"))
        loc = h.index.tz_convert(SERIES[key][2])
        h["y"], h["m"], h["day"] = loc.year, loc.strftime("%Y-%m"), pd.to_datetime(loc.strftime("%Y-%m-%d"))
        print(name, "hours with fewer than 4 quarters:", int((h.n < 4).sum()), "| quarters a year", n15.to_dict())
        h["gas"] = h["m"].map(hh)
        # the same share with each day's own gas price (last trading day's), not the month's mean
        dd = daily.reindex(pd.date_range(daily.index.min(), h["day"].max())).ffill()
        h["gas_d"] = h["day"].map(dd)
        extra = {}
        for i, y in enumerate(years):
            x = h[h.y == y]
            extra[y] = dict(hours=len(x), below7=round((x.p < 7 * x.gas).mean() * 100, 2) if len(x) else None, by_day=round((x.p < 7 * x.gas_d).mean() * 100, 2) if len(x) else None,
                            neg=round((x.p < 0).mean() * 100, 2) if len(x) else None, below25=round((x.p < 25).mean() * 100, 1) if len(x) else None,
                            gas15pct_cheaper=round((x.p < 7 * 0.85 * x.gas).mean() * 100, 1) if len(x) else None)
            for hr in ("6.5", "7", "8"):
                v = theirs["sensitivity"][hr][i]
                if v is None:
                    continue
                n = theirs["hours"][i]
                k = x.sort_index().iloc[:n]          # the card's own hours, if today's tables hold more
                same("gas_sets_price", f"{name} {y} {hr}", (k.p < float(hr) * k.gas).mean() * 100, v)
                if hr == "7":
                    same("gas_sets_price", f"{name} {y} hours", len(k), n)
        print(pd.DataFrame(extra).T.to_string())
        if name == "ERCOT":
            # the same test with what Texas power plants paid for gas (EIA, monthly, dollars a thousand cubic feet; 1.036 MMBtu each)
            t = scan("eia_gas_prices_state_monthly").filter(pl.col("geo") == "US-TX").select("entity", "variable", "ts_utc", "value", "unit").collect().to_pandas()
            print(t.groupby(["variable", "unit"]).ts_utc.agg(["min", "max", "size"]).to_string())
            t = t[t.variable.str.contains("electric")]
            tx = t.assign(v=t.value.astype(float) / 1.036, m=t.ts_utc.str[:7]).groupby("m").v.mean()
            h["tx"] = h.m.map(tx)
            print("with Texas plants' own gas price:", {y: (len(x), round((x.p < 7 * x.tx).mean() * 100, 1), "gas", round(x.tx.mean(), 2), "against", round(x.gas.mean(), 2)) for y, x in h[h.tx.notna() & (h.y >= 2019)].groupby("y")})
    tally()


# ---------------------------------------------------------------- lunch and lunch by grid
def measures(v, top):
    med, hi = np.percentile(v, 50), np.percentile(v, 99.9)
    return dict(n_intervals=len(v), median_usd_mwh=med, p999_usd_mwh=hi, worst_interval_multiple=hi / med,
                hours_top1pct=(v >= top).sum() / 4, hours_ge_1000=(v >= 1000).sum() / 4, hours_ge_250=(v >= 250).sum() / 4)


def ols(y, X, nw=None, cluster=None):
    """Own least squares: HC1 errors, or by cluster, or Newey-West with nw lags."""
    from scipy import stats
    n, k = X.shape
    A = np.linalg.inv(X.T @ X)
    b = A @ X.T @ y
    e = y - X @ b
    s = X * e[:, None]
    if cluster is not None:
        u = pd.DataFrame(s).groupby(np.asarray(cluster)).sum().to_numpy()
        G = len(u)
        V, dof = A @ (u.T @ u) @ A * G / (G - 1) * (n - 1) / (n - k), G - 1
    else:
        M = s.T @ s
        for l in range(1, (nw or 0) + 1):
            w = 1 - l / (nw + 1)
            Q = s[l:].T @ s[:-l]
            M = M + w * (Q + Q.T)
        V, dof = A @ M @ A * n / (n - k), n - k
    se = np.sqrt(np.diag(V))
    return b, se, 2 * stats.t.sf(abs(b / se), dof), 1 - (e @ e) / ((y - y.mean()) ** 2).sum(), X @ b


def fleet_units():
    """Batteries (prime mover BA) from EIA-860M's operating and retired sheets, by the month they start and stop."""
    a = scan("eia860m_operating_generators").filter(pl.col("prime_mover") == "BA").select("plant_id", "generator_id", "name", "state", "county", "balancing_authority", "nameplate_mw", "operating_year", "operating_month").collect().to_pandas()
    a["end"] = "9999-12"
    r = []
    for t in ("eia860m_retired_generators", "eia860m_retired_generators_all"):
        x = scan(t).filter(pl.col("prime_mover") == "BA").select("plant_id", "generator_id", "name", "state", "county", "balancing_authority", "nameplate_mw", "operating_year", "operating_month", "retirement_date").collect().to_pandas()
        x["end"] = x["retirement_date"].str[:7]
        r.append(x)
    r = pd.concat(r).drop_duplicates(["plant_id", "generator_id"])
    u = pd.concat([a, r])
    u["mw"] = u["nameplate_mw"].astype(float)
    u["start"] = u["operating_year"].astype(float).astype(int).astype(str) + "-" + u["operating_month"].astype(float).astype(int).astype(str).str.zfill(2)
    return u


def fleet(u, ba, months):
    x = u[u.balancing_authority == ba]
    return {m: x.loc[(x.start <= m) & (x.end > m), "mw"].sum() for m in months}


def loads():
    e = scan("ercot_zone_load_hourly").filter((pl.col("node") == "ERCOT") & (pl.col("ts_utc") >= "2018-12-31")).select("ts_utc", "value").collect(engine="streaming").to_pandas()
    e["m"] = pd.to_datetime(e.ts_utc, utc=True).dt.tz_convert("America/Chicago").dt.strftime("%Y-%m")
    out = {"ercot": e.assign(v=e.value.astype(float)).groupby("m").v.mean().to_dict()}
    print("ERCOT load, newest hour", e.ts_utc.max())
    d = scan("eia930_daily_demand").filter(pl.col("entity").is_in(["eia930:CISO", "eia930:SWPP"]) & (pl.col("variable") == "demand_mwh")).select("entity", "ts_utc", "value").collect(engine="streaming").to_pandas()
    d["v"] = d.value.astype(float) / 24
    for ba, k in (("eia930:CISO", "caiso"), ("eia930:SWPP", "spp_n")):
        out[k] = d[d.entity == ba].groupby(d.ts_utc.str[:7]).v.mean().to_dict()
    return out


def caiso_charge_by_month():
    """Mean MW the batteries take in, by Pacific month, from CAISO's own supply (batteries below zero)."""
    f = []
    for t in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
        f.append(scan(t).filter(pl.col("variable") == "batteries_mw").select("ts_utc", "value").collect(engine="streaming"))
    d = pl.concat(f).to_pandas().drop_duplicates("ts_utc", keep="last")
    d["v"] = (-d.value.astype(float)).clip(lower=0)
    d["m"] = pd.to_datetime(d.ts_utc, utc=True).dt.tz_convert("America/Los_Angeles").dt.strftime("%Y-%m")
    return d.groupby("m").v.mean().to_dict()


def design(T, keep):
    mo = T.index.str[5:7].astype(int)
    return np.column_stack([np.ones(len(T))] + [T[k] for k in keep] + [(mo == i).astype(float) for i in range(2, 13)])


def part_lunch():
    c1, c2 = card("batteries_lunch"), card("batteries_lunch_grids")
    u = fleet_units()
    g = henry()
    hh = g.groupby(g["day"].str[:7])["value"].mean().to_dict()
    L = loads()
    chg = caiso_charge_by_month()
    held = scan("storage_buildout_monthly").filter((pl.col("variable") == "battery_operating_mw") & pl.col("entity").is_in(["iso:ercot", "iso:caiso", "iso:spp"])).select("entity", "ts_utc", "value").collect().to_pandas()
    for key, ba, ent, p in (("ercot", "ERCO", "iso:ercot", 0), ("caiso", "CISO", "iso:caiso", 1), ("spp_n", "SWPP", "iso:spp", 2)):
        panel = next(x for x in c2["chart"]["panels"] if x["grid"] == ent[4:])
        d = quarter_hours(key)
        d = d[d.y >= 2019]
        top = np.percentile(d.value, 99)
        months = [m for m in panel["single"]["x"]]
        fl = fleet(u, ba, months)
        h = held[held.entity == ent].assign(m=lambda x: x.ts_utc.str[:7], v=lambda x: x.value.astype(float)).set_index("m").v.to_dict()
        R = {m: measures(x.value.to_numpy(), top) for m, x in d.groupby("m")}
        Y = {y: measures(x.value.to_numpy(), top) for y, x in d.groupby("y")}
        print("\n==", key, "top 1 percent at", round(top, 2), "last", d.ts.max(), len(d))
        print(pd.DataFrame(Y).T.round(2).to_string())
        n = c2["numbers"]
        cards = [("batteries_lunch_grids", panel["values"], c2["chart"]["x"])]
        for nm, vals, xs in cards:
            for k in ("worst_interval_multiple", "hours_ge_1000", "hours_top1pct", "hours_ge_250"):
                for m, v in zip(xs, vals[k]):
                    if v is not None and m < "2026-12":
                        same(nm, f"{key} {m} {k}", R[m][k], v)
            for m, v in zip(xs, panel["fleet"]):
                if v is not None:
                    same(nm, f"{key} fleet {m} (units of EIA-860M)", fl[m], v, 1e-4)
                    same(nm, f"{key} fleet {m} (table)", h.get(m), v)
        if key == "ercot":
            for s, k in zip(c1["chart"]["series"][:2], ("worst_interval_multiple", "hours_ge_1000")):
                for m, v in zip(c1["chart"]["x"], s["values"]):
                    if m < "2026-12":
                        same("batteries_lunch", f"{m} {k}", R[m][k], v)
            q = c1["numbers"]
            for tag, y in (("first", 2019), ("last", 2025)):
                for k, kk in (("multiple", "worst_interval_multiple"), ("hours1000", "hours_ge_1000"), ("p999", "p999_usd_mwh"), ("median", "median_usd_mwh"), ("hours_top1", "hours_top1pct")):
                    same("batteries_lunch", f"{y} {k}", Y[y][kk], q[f"{k}_{tag}"], 2e-4 if k == "hours_top1" else 1e-6)
        # the fit
        T = pd.DataFrame(R).T
        T["gw"] = pd.Series(fl) / 1000
        T["load"] = pd.Series(L[key]) / 1000
        T["hh"] = pd.Series(hh)
        T["chg"] = pd.Series(chg) / 1000
        T["t"] = np.arange(len(T)) / 12
        T = T[(T.index <= "2026-11")].dropna(subset=["gw", "load", "hh"])
        pre = "ercot" if key == "ercot" else ent[4:]
        for k, s in (("worst_interval_multiple", "multiple"), ("hours_ge_1000", "hours1000"), ("hours_top1pct", "top1")):
            b, se, pv, r2, _ = ols(T[k].to_numpy(float), design(T, ["gw", "load", "hh"]).astype(float))
            for stat, v in (("coef", b[1]), ("se", se[1]), ("p", pv[1])):
                same("batteries_lunch_grids", f"{key} fit {s} {stat}", v, n[f"{pre}_reg_{s}_{stat}"], 5e-3)
                if key == "ercot":
                    same("batteries_lunch", f"fit {s} {stat}", v, c1["numbers"][f"reg_{s}_{stat}"], 5e-3)
            print(f"{k}: {b[1]:.3f} se {se[1]:.3f} p {pv[1]:.4f} r2 {r2:.3f} n {len(T)}")

            def alt(words, X, keep):
                bb, ss, pp, rr, _ = ols(X[k].to_numpy(float), design(X, keep).astype(float))
                print(f"   {words}: {bb[1]:.3f} se {ss[1]:.3f} p {pp[1]:.3f} n {len(X)}")
            if key == "ercot":
                alt("without February 2021", T[T.index != "2021-02"], ["gw", "load", "hh"])
                alt("with a straight line in time", T, ["gw", "load", "hh", "t"])
                alt("2022 on (offer cap 5,000)", T[T.index >= "2022-01"], ["gw", "load", "hh"])
            if key == "caiso":
                X = T.assign(load=T.load - T.chg)
                alt("load without the batteries' charging", X, ["gw", "load", "hh"])
                alt("with a straight line in time", T, ["gw", "load", "hh", "t"])
            if key == "ercot":
                pf = T.assign(gw=T.gw + np.where(T.index >= "2025-10", 0.2, 0))
                alt("with Pine Forest's 200 MW from October 2025", pf, ["gw", "load", "hh"])
        print("fleet at December of each year", {m: round(v) for m, v in fl.items() if m.endswith("-12") or m == months[0] or m == "2026-11"})
        if key == "spp_n":
            d8 = quarter_hours("spp_n", with_2018=True)
            print("SPP North with iso_hub_prices_history_2018:", {int(y): (len(x), round(np.percentile(x.value, 99.9) / np.percentile(x.value, 50), 1), (x.value >= 1000).sum() / 4) for y, x in d8.groupby("y")})
    x = u[(u.name.str.contains("Pine Forest|Desert Bloom", regex=True)) & (u.end > "2026-11")]
    print(x[["name", "state", "county", "balancing_authority", "mw", "start"]].to_string())
    a = u[(u.state == "TX") & (u.end > "2026-11")].groupby("balancing_authority").mw.agg(["sum", "size"])
    print("Texas batteries by authority\n", a)
    tally()


# ---------------------------------------------------------------- batteries and curtailment, by the day
def part_days():
    c = card("batteries_curtailment")
    k = scan("caiso_curtailment_daily").filter(pl.col("ts_utc") >= "2025-08-01").select("ts_utc", "variable", "value").collect().to_pandas()
    print("variables:", sorted(k.variable.unique()))
    print("repeated day and variable:", int(k.duplicated(["ts_utc", "variable"]).sum()))
    k["d"], k["v"] = k.ts_utc.str[:10], k.value.astype(float)
    P = k.pivot(index="d", columns="variable", values="v")
    b = scan("caiso_battery_storage").filter(pl.col("variable") == "batteries_mw").select("ts_utc", "value").collect(engine="streaming").to_pandas()
    print("battery rows", len(b), "distinct", b.ts_utc.nunique())
    b["v"] = b.value.astype(float)
    b["d"] = pd.to_datetime(b.ts_utc, utc=True).dt.tz_convert("America/Los_Angeles").dt.strftime("%Y-%m-%d")
    B = b.groupby("d").agg(chg=("v", lambda x: -x[x < 0].sum() / 12), n=("v", "size"))
    f = scan("caiso_fuel_supply").filter(pl.col("variable").is_in(["solar_mw", "batteries_mw"])).select("ts_utc", "variable", "value").collect().to_pandas()
    f["v"] = f.value.astype(float)
    f["d"] = pd.to_datetime(f.ts_utc, utc=True).dt.tz_convert("America/Los_Angeles").dt.strftime("%Y-%m-%d")
    S = f[f.variable == "solar_mw"].groupby("d").agg(sol=("v", "sum"), nh=("v", "size"))
    H = f[f.variable == "batteries_mw"].groupby("d").agg(chg_h=("v", lambda x: -x[x < 0].sum()))
    D = P.join(B, how="inner").join(S, how="inner").join(H, how="left")
    D = D[(D.n >= 276) & (D.nh >= 23)]
    D["cur"] = D.curtailed_solar_mwh + D.curtailed_wind_mwh
    pts = {p["label"]: p for p in c["chart"]["points"]}
    print("days mine", len(D), "card", len(pts), "missing from mine", sorted(set(pts) - set(D.index))[:5], "new", sorted(set(D.index) - set(pts)))
    alld = pd.date_range("2025-08-24", max(pts)).strftime("%Y-%m-%d")
    print("days of the span not on the card:", [x for x in alld if x not in pts])
    D = D.loc[[d for d in D.index if d in pts]]
    for d, r in D.iterrows():
        same("batteries_curtailment", d + " x", r.chg / 1000, pts[d]["x"])
        same("batteries_curtailment", d + " y", r.cur / 1000, pts[d]["y"])
        same("batteries_curtailment", d + " solar", r.sol / 1000, pts[d]["solar"])
    n = c["numbers"]
    med = D.chg.median()
    for a, v in (("mean_curtailed_mwh", D.cur.mean()), ("mean_charging_mwh", D.chg.mean()), ("median_charging_mwh", med), ("curtailed_low_charging_days", D.cur[D.chg <= med].mean()),
                 ("curtailed_high_charging_days", D.cur[D.chg > med].mean()), ("corr_curtailed_charging", D.cur.corr(D.chg))):
        same("batteries_curtailment", a, v, n[a])
        print(a, round(v, 3))
    y = D.cur.to_numpy()
    M = pd.get_dummies(D.index.str[:7], drop_first=True).to_numpy(float)
    one = np.ones(len(D))
    G = lambda s: s.to_numpy() / 1000
    before = D.sol + D.curtailed_solar_mwh
    wind = D.wind_generation_mwh.fillna(D.wind_generation_mwh.mean()) + D.curtailed_wind_mwh
    print("days with no wind output held:", int(D.wind_generation_mwh.isna().sum()))
    for words, X, tag in (("charging alone", [G(D.chg)], "charging"), ("+ solar", [G(D.chg), G(D.sol)], "charging_solar"), ("+ solar + month", [G(D.chg), G(D.sol), M], "charging_solar_month"),
                          ("solar BEFORE curtailment + month", [G(D.chg), G(before), M], None), ("month only", [G(D.chg), M], None),
                          ("solar and wind before curtailment + month", [G(D.chg), G(before), G(wind), M], None)):
        X = np.column_stack([one] + X)
        b_, se, p, r2, _ = ols(y, X)
        _, nw, pnw, _, _ = ols(y, X, nw=5)
        print(f"{words}: {b_[1]:.1f} se {se[1]:.1f} p {p[1]:.2g} nw {nw[1]:.1f} p {pnw[1]:.2g} r2 {r2:.3f} | second {b_[2]:.1f} se {se[2]:.1f}" if X.shape[1] > 2 else f"{words}: {b_[1]:.1f} se {se[1]:.1f} r2 {r2:.3f}")
        if tag:
            for s, v in (("coef", b_[1]), ("se", se[1]), ("r2", r2)):
                same("batteries_curtailment", tag + s, v, n[f"{tag}_{s}"], 1e-5)
    ys = D.curtailed_solar_mwh.to_numpy()
    for words, X in (("solar curtailment only, delivered solar", [G(D.chg), G(D.sol), M]), ("solar curtailment only, solar before curtailment", [G(D.chg), G(before), M])):
        b_, se, p, r2, _ = ols(ys, np.column_stack([one] + X))
        print(f"{words}: {b_[1]:.1f} se {se[1]:.1f} p {p[1]:.2g}")
    by = D.assign(low=D.chg <= med).groupby(D.index.str[:7]).agg(days=("cur", "size"), low=("low", "sum"), cur=("cur", "mean"), chg=("chg", "mean"))
    print(by.round(0).to_string())
    tally()


# ---------------------------------------------------------------- batteries and curtailment, by the hour
def part_hours():
    c = card("batteries_curtailment_hourly")
    i = scan("caiso_curtailment_intervals").select("variable", "ts_utc", "value", "freq").collect(engine="streaming").to_pandas()
    i["v"] = i.value.astype(float)
    i["yr"] = i.ts_utc.str[:4]
    print(i.groupby(["freq", "variable"]).agg(n=("v", "size"), a=("ts_utc", "min"), b=("ts_utc", "max")).to_string())
    print("repeated rows", int(i.duplicated(["variable", "ts_utc", "freq"]).sum()))
    day = i[i.freq == "P1D"].pivot(index="ts_utc", columns="variable", values="v")
    day.index = day.index.str[:10]
    x = i[i.freq != "P1D"].copy()
    x["mwh"] = np.where(x.freq == "PT5M", x.v / 12, x.v)
    x["h"] = pd.to_datetime(x.ts_utc, utc=True).dt.floor("h")
    # is "_mw" or "_mwh" without a reason ever beside its reasons (a total beside its parts)?
    x["reason"] = x.variable.str.contains("local|system|economic|self|exceptional|other")
    z = x.groupby(["ts_utc", "reason"]).size().unstack(fill_value=0)
    print("intervals with a plain row beside a row by reason:", int(((z.get(True, 0) > 0) & (z.get(False, 0) > 0)).sum()))
    cur = x.groupby("h").mwh.sum()
    f = []
    for t in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
        f.append(scan(t).select("ts_utc", "variable", "value").with_columns(pl.col("value").cast(pl.Float64, strict=False)).collect(engine="streaming"))
    f = pl.concat(f).unique(["ts_utc", "variable"], keep="last", maintain_order=True)
    print("supply variables", sorted(f["variable"].unique().to_list()))
    W = f.pivot(on="variable", index="ts_utc", values="value").to_pandas().set_index("ts_utc").dropna()
    W.index = pd.to_datetime(W.index, utc=True)
    W = W.sort_index()
    dem = W.sum(axis=1)
    T = pd.DataFrame({"chg": (-W.batteries_mw).clip(lower=0), "nl": dem - W.solar_mw - W.wind_mw, "sol": W.solar_mw, "wind": W.wind_mw, "bat": W.batteries_mw})
    T["bad"] = (W.natural_gas_mw < -100) | (W.wind_mw < -100) | (W.small_hydro_mw > 2000) | (dem < 10000)
    loc = T.index.tz_convert("America/Los_Angeles")
    T["d"], T["h"] = loc.strftime("%Y-%m-%d"), loc.hour
    T["cur"] = cur.reindex(T.index).fillna(0)
    T = T[T.d.isin(day.index) & (T.d >= "2019-01-01")]
    q = T.groupby("d").agg(n=("h", "size"), bad=("bad", "max"))
    bad = set(q.index[(q.n < 23) | q.bad])
    print("days left out", sorted(bad), "| hours a day", q.n.value_counts().to_dict())
    T = T[~T.d.isin(bad)].copy()
    s = T.groupby("d").cur.sum()
    tot = day.filter(like="_day_").sum(axis=1)
    print("day totals against hours, largest gap", (s - tot.reindex(s.index)).abs().max())
    dt = scan("caiso_curtailment_daily").filter(pl.col("variable").is_in(["curtailed_solar_mwh", "curtailed_wind_mwh"])).select("ts_utc", "value").collect().to_pandas()
    dt = dt.assign(v=dt.value.astype(float)).groupby(dt.ts_utc.str[:10]).v.sum()
    gap = (s - dt.reindex(s.index)).dropna()
    print("against caiso_curtailment_daily:", len(gap), "days, over 1 MWh:", int((gap.abs() > 1).sum()), gap[gap.abs() > 1].sort_values().round(1).to_dict() if (gap.abs() > 1).sum() < 30 else gap.abs().describe())
    alld = pd.date_range("2019-01-01", T.d.max()).strftime("%Y-%m-%d")
    miss = [z for z in alld if z not in set(T.d)]
    print("days of the span not in it:", len(miss), pd.Series([m[:7] for m in miss]).value_counts().sort_index().to_dict())
    # the clock: the mean hour of curtailment against solar output, by year, and the lag that fits best
    for y in range(2019, 2027):
        t = T[T.d.str[:4] == str(y)]
        a = np.average(t.h, weights=t.cur)
        b = np.average(t.h, weights=t.sol.clip(lower=0))
        cs = t.groupby("h").cur.mean().reindex(range(24)).to_numpy()
        night = t.cur[(t.sol < 50)].sum() / t.cur.sum() * 100
        first = [int(k) for k in range(24) if cs[k] > 0.02 * cs.max()]
        print(y, "centre of curtailment", round(a, 2), "of solar", round(b, 2), "| share of it with solar under 50 MW", round(night, 2), "| hours over 2 percent of the top hour", first[0], first[-1])
    n = c["numbers"]
    T["y"] = T.d.str[:4].astype(int)
    u = fleet_units()
    ms = sorted(T.d.str[:7].unique())
    fl = fleet(u, "CISO", ms)
    dm = T.groupby("d").chg.max()
    cal = dm.reindex(pd.date_range(dm.index.min(), dm.index.max()).strftime("%Y-%m-%d"))
    T["trail"] = T.d.map(cal.rolling(30, min_periods=20).max().shift(1))
    T["fleet"] = T.d.str[:7].map(fl)
    T.loc[T.d >= "2026-12", "fleet"] = np.nan
    r = lambda s: s.round(1)
    T["cur"], T["chg"], T["nl"], T["trail"] = r(T.cur), r(T.chg), r(T.nl), r(T.trail)
    same("batteries_curtailment_hourly", "hours", len(T), n["n_hours"])
    same("batteries_curtailment_hourly", "days", T.d.nunique(), n["n_days"])
    same("batteries_curtailment_hourly", "charging hours pct", (T.chg > 0).mean() * 100, n["charging_hours_pct"])
    same("batteries_curtailment_hourly", "curtailed in charging hours", T.cur[T.chg > 0].sum() / T.cur.sum() * 100, n["curtailed_mwh_in_charging_hours_pct"])
    same("batteries_curtailment_hourly", "r", T.cur.corr(T.chg), n["corr_curtailed_charging"])
    y = T.cur.to_numpy()
    one = np.ones(len(T))
    hd = np.stack([(T.h == k).to_numpy(float) for k in range(1, 24)], 1)
    md = np.stack([(T.d.str[:7] == m).to_numpy(float) for m in ms[1:]], 1)
    N, C = T.nl.to_numpy() / 1000, T.chg.to_numpy() / 1000
    nb = N - y / 1000
    for words, X, tag in (("charging", [C], "charging"), ("+ net load", [C, N, N * N], "charging_netload"), ("+ hour, month", [C, N, N * N, hd, md], "charging_netload_fe"),
                          ("net load before curtailment", [C, nb, nb * nb, hd, md], "before_curtailment")):
        b, se, p, r2, _ = ols(y, np.column_stack([one] + X), cluster=T.d.to_numpy())
        print(words, round(b[1] / 1000, 4), round(se[1] / 1000, 4), "p", p[1], "r2", round(r2, 3))
        for s_, v in (("coef", b[1] / 1000), ("se", se[1] / 1000), ("r2", r2)):
            same("batteries_curtailment_hourly", tag + s_, v, n[f"{tag}_{s_}"], 1e-5)
    T["pred"] = ols(y, np.column_stack([one, N, N * N, hd, md]), cluster=T.d.to_numpy())[4]
    T["predb"] = ols(y, np.column_stack([one, nb, nb * nb, hd, md]), cluster=T.d.to_numpy())[4]
    rows = []
    for yr, t in T.groupby("y"):
        k = t[t.chg > 0]
        sat = t[(t.chg > 0) & (t.chg >= 0.9 * t.trail)]
        on = sat[sat.cur >= 1]
        row = dict(hours=len(t), charging_hours=len(k), curtailed_mwh=t.cur.sum(), obs_charging_mw=k.cur.mean(), pred_charging_mw=k.pred.mean(), resid_charging_mw=(k.cur - k.pred).mean(),
                   peak_charging_mw=t.chg.max(), sat_hours=len(sat), sat_curt_hours=len(on), sat_curt_mwh=on.cur.sum(), sat_curt_share_pct=on.cur.sum() / t.cur.sum() * 100,
                   peak_pct_fleet=(t.chg / t.fleet).max() * 100)
        for a, v in row.items():
            same("batteries_curtailment_hourly", f"{yr} {a}", v, n[f"y{yr}_{a}"], 1e-3 if a == "peak_pct_fleet" else 1e-5)
        row["resid_before"] = (k.cur - k.predb).mean()
        row["resid_not_charging"] = (t[t.chg <= 0].cur - t[t.chg <= 0].pred).mean()
        row["days"] = t.d.nunique()
        rows.append({"y": yr, **row})
    print(pd.DataFrame(rows).round(1).to_string())
    # the full fit's charging coefficient, one year at a time (net load as delivered, then before curtailment)
    for yr in sorted(T.y.unique()):
        w = (T.y == yr).to_numpy()
        mm = md[w][:, md[w].std(axis=0) > 0]
        mm = mm[:, 1:] if yr > 2019 else mm
        got = []
        for a in (N, nb):
            b, se, pv, _, _ = ols(y[w], np.column_stack([one[w], C[w], a[w], a[w] ** 2, hd[w], mm]), cluster=T.d.to_numpy()[w])
            got.append(f"{b[1] / 1000:.3f} (se {se[1] / 1000:.3f})")
        print("year by itself", yr, "charging coefficient", got)
    # "net load alone" truly alone (no hour, no month); the fit's mirror at night; and the daylight hours fitted by themselves
    T["pa"] = ols(y, np.column_stack([one, N, N * N]), cluster=T.d.to_numpy())[4]
    dl = ((T.h >= 7) & (T.h <= 18)).to_numpy()
    X = np.column_stack([one, N, N * N, hd, md])[dl]
    X = X[:, [0] + [j for j in range(1, X.shape[1]) if X[:, j].std() > 0]]
    X = X[:, [j for j in range(X.shape[1]) if j != 3]]          # one hour of the day is the base
    T.loc[dl, "pd"] = ols(y[dl], X, cluster=T.d.to_numpy()[dl])[4]
    for yr, t in T.groupby("y"):
        k, o = t[t.chg > 0], t[t.chg <= 0]
        w = k[(k.h >= 7) & (k.h <= 18)]
        print(yr, "charging hours: observed", round(k.cur.mean()), "| net load, hour, month", round(k.pred.mean()), "| net load alone", round(k.pa.mean()), "| sum of residuals, charging and other hours (GWh)", round((k.cur - k.pred).sum() / 1000, 1), round((o.cur - o.pred).sum() / 1000, 1),
              "| other hours: observed", round(o.cur.mean()), "predicted", round(o.pred.mean()), "| daylight fit, charging hours 7 to 18: observed less predicted", round((w.cur - w.pd).mean()))
    t = T[T.y == 2025].groupby("h")[["chg", "cur", "pred"]].mean()
    for s_, col in zip(c["chart"]["series"], ("cur", "pred", "chg")):
        for h, v in enumerate(s_["values"]):
            same("batteries_curtailment_hourly", f"chart {col} {h}", t[col][h], v, 1e-5)
    print(t.round(0).T.to_string())
    T.to_parquet(TMP + "hours.parquet")
    tally()


# ---------------------------------------------------------------- the queue
def part_queue():
    c = card("queue_divorce")
    q = scan("lbnl_interconnection_queue").select("entity_id", "lbnl_entity", "q_id", "q_status", "type_clean", "capacity_mw", "mw_1", "mw_2", "mw_3", "q_year", "region", "wd_date", "on_date", "service", "project_type").collect().to_pandas()
    q["yr"] = pd.to_numeric(q.q_year)
    q["mw"] = pd.to_numeric(q.capacity_mw, errors="coerce")
    print("status", q.q_status.value_counts(dropna=False).to_dict())
    print("no year", int(q.yr.isna().sum()), "| project_type", q.project_type.value_counts(dropna=False).to_dict())
    a = q[(q.yr >= 2000) & (q.yr <= 2020)].copy()
    print("without MW", int(a.mw.isna().sum()), "| zero MW", int((a.mw == 0).sum()))
    a["tech"] = a.type_clean.where(a.type_clean.isin(["Solar", "Wind", "Gas", "Coal"]), "Other")

    def table(d):
        r = {}
        for t in ["All technologies", "Other", "Wind", "Gas", "Solar", "Coal"]:
            x = d if t == "All technologies" else d[d.tech == t]
            s = x.groupby("q_status").mw.sum()
            w, o = s.get("withdrawn", 0), s.get("operational", 0)
            r[t] = dict(n=len(x), gw=x.mw.sum() / 1000, Withdrawn=w / x.mw.sum() * 100, Operating=o / x.mw.sum() * 100, Active=s.get("active", 0) / x.mw.sum() * 100,
                        Suspended=s.get("suspended", 0) / x.mw.sum() * 100, ended=w / (w + o) * 100, ended_gw=(w + o) / 1000)
        return r
    r = table(a)
    ch = c["chart"]
    for i, t in enumerate(ch["x"]):
        for s in ch["series"][:4]:
            same("queue_divorce", f"{t} {s['name']}", r[t][s["name"]], s["values"][i])
        same("queue_divorce", f"{t} gw", r[t]["gw"], ch["requested_gw"][i])
        same("queue_divorce", f"{t} n", r[t]["n"], ch["projects"][i])
        same("queue_divorce", f"{t} ended", r[t]["ended"], ch["withdrawn_of_ended_pct"][i])
    print(pd.DataFrame(r).T.round(2).to_string())
    key = ["lbnl_entity", "q_id"]
    rep = a[a.duplicated(key, keep=False) & a.q_id.notna() & (a.q_id != "")]
    print("rows that share an operator and a number:", len(rep), "extra rows", int(a[a.q_id.notna() & (a.q_id != "")].duplicated(key).sum()), rep.groupby("lbnl_entity").size().to_dict())
    # of a repeated pair keep one row: the one with the greater MW, a withdrawal or an operation over a request still open
    a["ord"] = a.q_status.map({"operational": 1, "withdrawn": 0}).fillna(2)
    one = a.sort_values(["mw"], ascending=False)
    blank = one[(one.q_id == "") | one.q_id.isna()]
    for words, how in (("greater MW kept", "first"), ("smaller MW kept", "last")):
        o = pd.concat([one[~((one.q_id == "") | one.q_id.isna())].drop_duplicates(key, keep=how), blank])
        print(words, "\n", pd.DataFrame(table(o)).T.round(2).to_string())
    n = a.groupby("q_status").size()
    print("by count: withdrawn of ended", round(n["withdrawn"] / (n["withdrawn"] + n["operational"]) * 100, 2), "| of all", round(n["withdrawn"] / len(a) * 100, 2), "| waiting", round((n["active"] + n.get("suspended", 0)) / len(a) * 100, 2))
    oth = a[a.tech == "Other"].groupby("type_clean").apply(lambda x: pd.Series(dict(n=len(x), gw=x.mw.sum() / 1000, ended=x.mw[x.q_status == "withdrawn"].sum() / max(1, x.mw[x.q_status.isin(["withdrawn", "operational"])].sum()) * 100)), include_groups=False)
    print(oth.sort_values("gw", ascending=False).round(1).to_string())
    tally()


if __name__ == "__main__":
    {"prices": part_prices, "lunch": part_lunch, "days": part_days, "hours": part_hours, "queue": part_queue}[sys.argv[1]]()
