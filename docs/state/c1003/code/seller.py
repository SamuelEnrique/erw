#!/usr/bin/env python3
"""Chain 1003, page /cost-of-power/seller: an independent recount from the warehouse's tables and EIA's own workbook.
Shares no code with the site or the builders. ERCOT (solar, wind, gas peaker) and CAISO (solar), main hubs, real time.

  python docs/state/c1003/code/seller.py            prints every figure recounted beside the page's

Reads: EIA's hourly workbook columns (runs/c1003/tmp/seller/erco.csv, ciso.csv, cut from the 22 December workbooks by
tmp/seller/wb.py), the hubs' prices (tmp/seller/hubavg.csv, sp15.csv, cut from the price tables by tmp/seller/px.py),
CAISO's own solar and wind (tmp/seller/caisofuel.csv, cut from caiso_fuel_supply and its history by tmp/seller/cz.py),
eia860m_operating_generators, eia860m_retired_generators, eia_fuel_spot_prices, and site/data/merchant_snapshot.json to compare with.
"""
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
TMP = os.path.join(ROOT, "runs", "c1003", "tmp", "seller")
TZ = {"ercot": "America/Chicago", "caiso": "America/Los_Angeles"}
BA = {"ercot": "ERCO", "caiso": "CISO"}


def table(name):
    n = 0
    with open(OUT + name + ".csv", encoding="utf8") as f:
        for line in f:
            if not line.startswith("#"):
                break
            n += 1
    return pd.read_csv(OUT + name + ".csv", skiprows=n, low_memory=False)


def prices(iso):
    """Hourly real-time mean by the hour's start; an hour with fewer than four quarters is not used."""
    d = pd.read_csv(os.path.join(TMP, "hubavg.csv" if iso == "ercot" else "sp15.csv"))
    d = d[d["market"].str.endswith("rtm") & (d["freq"] == "PT15M")].drop_duplicates("ts_utc")
    t = pd.to_datetime(d["ts_utc"], utc=True)
    g = pd.Series(d["value"].astype(float).values, index=t).groupby(t.dt.floor("h").values)
    s = g.agg(["mean", "size"])
    s = s[s["size"] == 4]["mean"]
    s.index = pd.DatetimeIndex(s.index).tz_localize("UTC") if s.index.tz is None else s.index
    return s


def fleet(iso):
    d = pd.read_csv(os.path.join(TMP, BA[iso].lower() + ".csv"), low_memory=False)
    end = pd.to_datetime(d["UTC time"])
    start = end - pd.Timedelta(hours=1)               # EIA stamps an hour by its end
    if iso == "caiso":                                # EIA's late hours, docs/methods/eia930_caiso_break.md
        late = (end >= "2023-11-01 00:00") & (end <= "2025-12-02 23:00")
        start = start.where(~late, start - pd.Timedelta(hours=1))
    f = pd.DataFrame({"solar": d["Adjusted SUN Gen"].values, "wind": d["Adjusted WND Gen"].values},
                     index=pd.DatetimeIndex(start).tz_localize("UTC"))
    return f[~f.index.duplicated()]


def capacity(iso):
    """MW of nameplate by month, of plants running on the month's first day."""
    op, re_ = table("eia860m_operating_generators"), table("eia860m_retired_generators")
    op["gone"] = "9999-12"
    re_["gone"] = re_["retirement_date"].str[:7]
    g = pd.concat([op, re_], ignore_index=True)
    g = g[g["balancing_authority"] == BA[iso]]
    g["on"] = g["operating_year"].astype(int).astype(str) + "-" + g["operating_month"].astype(int).astype(str).str.zfill(2)
    out = {}
    for m in pd.period_range("2018-07", "2026-12", freq="M").strftime("%Y-%m"):
        x = g[(g["on"] <= m) & (g["gone"] > m)]
        out[m] = {"solar": x.loc[x["energy_source"] == "SUN", "nameplate_mw"].sum(), "wind": x.loc[x["energy_source"] == "WND", "nameplate_mw"].sum()}
    return out


def monthly(iso, fuel):
    p, f, cap = prices(iso), fleet(iso), capacity(iso)
    h = pd.DataFrame({"p": p}).join(f[fuel].rename("g"), how="left")
    h = h[h.index >= "2018-07-01"]
    h["m"] = h.index.tz_convert(TZ[iso]).strftime("%Y-%m")
    h = h[h["m"].isin(cap)]
    h["mw"] = h["m"].map(lambda m: cap[m][fuel])
    rows = {}
    for m, x in h.groupby("m"):
        a = pd.Timestamp(m + "-01", tz=TZ[iso])
        need = round((a + pd.DateOffset(months=1) - a).total_seconds() / 3600)
        y = x.dropna()
        w = y["g"].clip(lower=0)
        if not len(y):
            continue
        rows[m] = dict(share=len(y) / need, rev=(y["g"] * y["p"]).sum() / y["mw"].iloc[0], mwh=y["g"].sum() / y["mw"].iloc[0], flat=y["p"].mean(),
                       n=len(y), sp=y["p"].sum(), g=w.sum(), pg=(w * y["p"]).sum(), neg=int((y["p"] < 0).sum()), mw=y["mw"].iloc[0])
    return pd.DataFrame(rows).T


def crf(r, n):
    return r / (1 - (1 + r) ** -n)


def span(t, a, b):
    x = t.loc[a:b]
    years = len(x) / 12
    return dict(rev=x["rev"].sum() / 1000 / years, mwh=x["mwh"].sum() / years, capture=x["rev"].sum() / x["mwh"].sum(), flat=x["flat"].mean(),
                neg=x["neg"].sum() / years, price=x["pg"].sum() / x["g"].sum(), hourflat=x["sp"].sum() / x["n"].sum(), months=len(x), low=x["share"].min())


def equity_npv(rev_kw, capex, fom, life, deg, rate=0.12, debt=0.6, i=0.08, tax=0.21):
    """NPV to equity per kW after a flat federal tax, 5-year MACRS, losses used as they arise."""
    macrs = [0.2, 0.32, 0.192, 0.1152, 0.1152, 0.0576]
    bal, pay = capex * debt, capex * debt * crf(i, life)
    v = -capex * (1 - debt)
    for y in range(1, life + 1):
        interest = bal * i
        dep = capex * macrs[y - 1] if y <= 6 else 0
        r = rev_kw * (1 - deg) ** (y - 1)
        v += (r - fom - pay - tax * (r - fom - interest - dep)) / (1 + rate) ** y
        bal -= pay - interest
    return v


def show(d):
    return "  ".join(f"{k} {v:,.3f}" for k, v in d.items())


if __name__ == "__main__":
    keep = {}
    for iso, fuel, capex, fom, life, deg in (("ercot", "solar", 1375, 12.5, 35, 0.007), ("ercot", "wind", 2100, 32.25, 30, 0.0), ("caiso", "solar", 1375, 12.5, 35, 0.007)):
        t = monthly(iso, fuel)
        t.to_csv(os.path.join(TMP, f"recount_{iso}_{fuel}.csv"))
        keep[iso, fuel] = t
        print(f"\n== {iso} {fuel}: {len(t)} months {t.index[0]} to {t.index[-1]}; months under 95 percent of hours: {t[t['share'] < 0.95]['share'].round(3).to_dict()}")
        ds = capex * 0.6 * crf(0.08, life)
        print(f"debt a kW {ds:.4f}")
        for name, a, b in (("Nov 2025 to Oct 2026", "2025-11", "2026-10"), ("Dec 2025 to Nov 2026", "2025-12", "2026-11"), ("2023 to 2025", "2023-01", "2025-12"), ("2019 to 2025", "2019-01", "2025-12"), ("2024 to 2025", "2024-01", "2025-12")):
            if a >= t.index[0]:
                s = span(t, a, b)
                print(f"{name}: {show(s)}  coverage {(s['rev'] - fom) / ds:.3f}")
                if a == "2025-11":
                    print(f"   NPV a kW after tax {equity_npv(s['rev'], capex, fom, life, deg):.2f}; price for 1.25 coverage {(1.25 * ds + fom) * 1000 / s['mwh']:.2f}")
                    lo, hi = 0.0, 500.0
                    for _ in range(80):
                        mid = (lo + hi) / 2
                        lo, hi = (mid, hi) if equity_npv(mid * s["mwh"] / 1000, capex, fom, life, deg) < 0 else (lo, mid)
                    print(f"   break-even contract price {mid:.3f}")
        for y in range(int(t.index[0][:4]), 2027):
            x = t[t.index.str.startswith(str(y)) & (t.index <= "2026-10") & (t["share"] >= 0.9)]
            if len(x):
                print(f"{y}: {len(x)} months, revenue {x['rev'].sum() / 1000:.2f}, capture {x['pg'].sum() / x['g'].sum():.2f} against {x['sp'].sum() / x['n'].sum():.2f} = {100 * (x['pg'].sum() / x['g'].sum()) / (x['sp'].sum() / x['n'].sum()):.0f} percent")
        x = t[(t["share"] >= 0.9) & (t.index <= "2026-10")]
        w = x["rev"].astype(float).nsmallest(3)
        print(f"worst months of {len(x)}: " + "; ".join(f"{m} {v * 100:,.0f} USD for 100 MW, coverage {(v / 1000 - fom / 12) / (ds / 12):.2f}" for m, v in w.items()))
    # the gas peaker, ERCOT: Henry Hub of the day, or the last trading day's before it
    g = table("eia_fuel_spot_prices")
    g = g[(g["entity"] == "eia:henry_hub") & (g["variable"] == "spot_price")]
    hh = pd.Series(g["value"].astype(float).values, index=pd.to_datetime(g["ts_utc"].str[:10])).sort_index()
    p = prices("ercot")
    p = p[p.index >= "2018-07-01"]
    day = pd.DatetimeIndex(p.index.tz_convert(TZ["ercot"]).strftime("%Y-%m-%d"))
    gas = hh.reindex(hh.index.union(day.unique())).ffill().reindex(day).values
    cost = gas * 10.725 + 4.25
    run = p.values > cost
    m = p.index.tz_convert(TZ["ercot"]).strftime("%Y-%m")
    k = pd.DataFrame({"m": m, "rev": np.where(run, p.values - cost, 0), "run": run}).groupby("m").sum()
    k.to_csv(os.path.join(TMP, "recount_ercot_peaker.csv"))
    print("\n== ercot peaker, last twelve months to Oct 2026:", round(k.loc["2025-11":"2026-10", "rev"].sum() / 1000, 3), "USD a kW,", int(k.loc["2025-11":"2026-10", "run"].sum()), "hours")
    # against the page's own file, every month
    s = json.load(open(os.path.join(ROOT, "site", "data", "merchant_snapshot.json"), encoding="utf8"))["isos"]
    for (iso, fuel), t in keep.items():
        bad = []
        for mth, r in s[iso]["months"].items():
            if fuel in r and mth in t.index and mth <= "2026-10":
                e = t.loc[mth, "rev"] / r[fuel]["revenue_per_mw"] - 1 if r[fuel]["revenue_per_mw"] else 0
                if abs(e) > 0.005:
                    bad.append((mth, round(100 * e, 2), round(r[fuel]["energy_per_mw"], 1), round(t.loc[mth, "mwh"], 1)))
        print(f"{iso} {fuel}: months whose revenue differs from the page's file by over half a percent: {bad}")
    d = [(mth, round(k.loc[mth, "rev"], 1), r["peaker"]["revenue_per_mw"]) for mth, r in s["ercot"]["months"].items() if mth in k.index and mth <= "2026-10" and abs(k.loc[mth, "rev"] - r["peaker"]["revenue_per_mw"]) > 1]
    print("ercot peaker months that differ by over USD 1 a MW:", d)

    # California: EIA's hourly file counts about 88 percent of CAISO's own solar, while the nameplate it is divided by
    # holds the Arizona and Nevada plants too. Two other ways of the same year, side by side with the page's.
    own = pd.read_csv(os.path.join(TMP, "caisofuel.csv")).drop_duplicates(["variable", "ts_utc"]).pivot(index="ts_utc", columns="variable", values="value")
    own.index = pd.to_datetime(own.index, utc=True)
    op = table("eia860m_operating_generators")
    op = op[op["balancing_authority"] == "CISO"]
    op["on"] = op["operating_year"].astype(int).astype(str) + "-" + op["operating_month"].astype(int).astype(str).str.zfill(2)
    h = pd.DataFrame({"p": prices("caiso")}).join(fleet("caiso")).join(own)
    h["m"] = h.index.tz_convert(TZ["caiso"]).strftime("%Y-%m")
    print("\n== California, revenue a kW and MWh a MW, three ways")
    for src, fuel in (("SUN", "solar"), ("WND", "wind")):
        g = op[op["energy_source"] == src]
        for a, b in (("2025-01", "2025-12"), ("2025-11", "2026-10")):
            x = h[(h["m"] >= a) & (h["m"] <= b)]
            for words, col, plants in (("the page's way", fuel, g), ("EIA over plants in California", fuel, g[g["state"] == "CA"]), ("CAISO's own over all plants", fuel + "_mw", g)):
                y = x[[col, "p", "m"]].dropna()
                per = y[col] / y["m"].map({m: plants.loc[plants["on"] <= m, "nameplate_mw"].sum() for m in y["m"].unique()})
                print(f"{fuel} {a} to {b}, {words}: {(per * y['p']).sum() / 1000:.2f}, {per.sum():.0f}, {len(y)} of {len(x)} hours")
