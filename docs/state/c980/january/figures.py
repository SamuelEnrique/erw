#!/usr/bin/env python3
"""The figures of January's posts (chain 980 part H), each worked from a public table of the ERW, with a second route where one is held.

Usage: python figures.py <folder of the warehouse's csv files> <out.json>. Stops on a state missing, a year not whole, or a second route that differs by more than 1%."""
import json, os, sys
import pandas as pd
D, OUT = sys.argv[1], sys.argv[2]; S50 = "AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split(); META = {}
KEEP = {"entity", "variable", "ts_utc", "value", "geo", "source", "retrieved_at", "node", "x_mer_fuel_type"}
def R(t):
    p = os.path.join(D, t + ".csv"); n = 0
    with open(p, encoding="utf-8") as f:
        for l in f:
            if l[0] != "#": break
            n += 1
    d = pd.read_csv(p, skiprows=n, dtype=str, keep_default_na=False, na_filter=False, usecols=lambda c: c in KEEP); d["value"] = pd.to_numeric(d["value"], errors="coerce"); d["y"], d["m"] = d.ts_utc.str[:4].astype(int), d.ts_utc.str[5:7].astype(int)
    META[t] = {"retrieved": d.retrieved_at.max()[:10], "to": d.ts_utc.max()[:10], "source": sorted(d.source.unique())[:3]}; return d
def need(ok, what):
    if not ok: raise SystemExit("stopped: " + what)
def near(a, b, what, tol=.01): need(abs(a / b - 1) <= tol, f"{what}: {a} against {b}"); return round((a / b - 1) * 100, 3)
def by_state(x, whole=None):
    g = x.groupby("s").value.agg(["sum", "size"]); g = g[g.index.isin(S50)]
    if whole: need(set(g.index) == set(S50) and (g["size"] == whole).all(), f"months missing {g[g['size'] != whole].index.tolist()}")
    return g["sum"]
o, second = {}, {}
mix = R("state_generation_mix_monthly"); mix["s"] = mix.entity.str[-2:]; mix = mix[mix.variable.str.startswith("net_generation")]; mix["f"] = mix.variable.str[15:-4]
gen = R("eia_state_generation_monthly"); k = gen.entity.str.split(":"); gen["s"], gen["f"] = k.str[2], k.str[3]
def shares(y): need((mix[(mix.y == y) & (mix.s == "TX") & (mix.f == "coal")].m.nunique()) == 12, f"months of {y}"); q = mix[(mix.y == y) & mix.s.isin(S50)].pivot_table(index="s", columns="f", values="value", aggfunc="sum").fillna(0); need(len(q) == 50, "states"); return q
CODE = {"coal": "COW", "natural_gas": "NG", "nuclear": "NUC", "hydro": "HYC", "wind": "WND", "solar": "SUN"}
o["coal_top"] = {}
for y in (2001, 2025):
    q = shares(y); top = q.drop(columns=["not_itemized"], errors="ignore").idxmax(axis=1); o["coal_top"][y] = {"states": sorted(top[top == "coal"].index), "tops": top.value_counts().to_dict(), "top": top.to_dict()}
    r = gen[(gen.y == y) & gen.s.isin(S50) & gen.f.isin(list(CODE.values()) + ["PET"])].pivot_table(index="s", columns="f", values="value", aggfunc="sum").fillna(0).idxmax(axis=1); need(sorted(r[r == "COW"].index) == o["coal_top"][y]["states"], f"coal states of {y} by the second table"); second[f"coal_top_{y}"] = "the same states"
q = shares(2025); o["nuclear_share"] = (q.nuclear / q.sum(axis=1) * 100).round(2).to_dict(); tot = q.sum(axis=1) / 1e6; g2 = by_state(gen[(gen.y == 2025) & (gen.f == "ALL")]) / 1e6
second["generation_2025_worst_state_pct"] = round(float(((tot / g2 - 1) * 100).abs().max()), 3)
w = R("eia_world_electricity_annual"); w["c"], w["p"] = w.entity.str.split(":").str[1], w.entity.str.split(":").str[2]; W = w[(w.y == 2024) & (w.variable == "generation") & (w.p == "2") & (w.c.str.len() == 3)].set_index("c").value / 1e6; s24 = shares(2024).sum(axis=1) / 1e6
near(s24["TX"], gen[(gen.y == 2024) & (gen.s == "TX") & (gen.f == "ALL")].value.sum() / 1e6, "Texas 2024"); o["generation_2024_twh"] = {"states": s24.round(1).to_dict(), "countries": W[W > 1].round(1).to_dict()}
c = R("eia_crude_production_state_monthly"); wm = R("eia_world_oil_monthly"); wm["c"], wm["p"] = wm.entity.str.split(":").str[1], wm.entity.str.split(":").str[2]; wm = wm[(wm.p == "57") & (wm.variable == "production")]
days = lambda x: pd.to_datetime(x.ts_utc.str[:10]).dt.days_in_month
def crude(code): x = c[c.entity.str.endswith(code) & (c.variable == "field_production_per_day") & c.y.between(2010, 2025)]; need((x.groupby("y").size() == 12).all(), code); return x.assign(d=days(x)).groupby("y").apply(lambda z: (z.value * z.d).sum() / z.d.sum())
def country(cc): x = wm[(wm.c == cc) & wm.y.between(2010, 2025)]; need((x.groupby("y").size() == 12).all(), cc); return x.assign(d=days(x)).groupby("y").apply(lambda z: (z.value * z.d).sum() / z.d.sum())
nm, tx = crude("MCRFPNM"), crude("MCRFPTX"); mx = country("MEX"); wa = R("eia_world_oil_gas_annual"); wa["c"], wa["p"] = wa.entity.str.split(":").str[1], wa.entity.str.split(":").str[2]
a25 = wa[(wa.p == "57") & (wa.variable == "production") & (wa.y == 2025) & (wa.c.str.len() == 3)].set_index("c").value; second["mexico_2025_pct"] = near(mx[2025], a25["MEX"], "Mexico's oil"); v = c[c.entity.str.contains("SNM") & (c.variable == "field_production") & (c.y == 2025)].value.sum() / 365; second["new_mexico_2025_pct"] = near(nm[2025], v, "New Mexico's oil")
o["oil"] = {"new_mexico": nm.round(0).to_dict(), "mexico": mx.round(0).to_dict(), "texas_2025": round(tx[2025]), "countries_2025": a25.sort_values(ascending=False).head(12).round(0).to_dict()}
g = R("eia_gas_production_state_monthly"); pa = g[(g.entity == "eia_gas_production:SPA:NA1160_SPA_") & (g.variable == "dry_production") & (g.y >= 2010)]; n = pa.groupby("y").size(); pa = pa[pa.y.isin(n[n == 12].index)].groupby("y").value.sum() / 1e3
ca = wa[(wa.c == "CAN") & (wa.p == "26") & (wa.variable == "production") & (wa.y >= 2010)].set_index("y").value; o["gas"] = {"pennsylvania": pa.round(0).to_dict(), "canada": ca.round(0).to_dict(), "countries_2024": wa[(wa.p == "26") & (wa.variable == "production") & (wa.y == 2024) & (wa.c.str.len() == 3)].set_index("c").value.sort_values(ascending=False).head(12).round(0).to_dict()}
second["us_dry_gas_2024_pct"] = near(g[(g.entity == "eia_gas_production:NUS:N9070US") & (g.y == 2024)].value.sum() / 1e3, wa[(wa.c == "USA") & (wa.p == "26") & (wa.y == 2024) & (wa.variable == "production")].value.iloc[0], "US dry gas")
r = R("eia_retail_sales_monthly"); k = r.entity.str.split(":"); r["s"], r["k"] = k.str[2], k.str[3]; sale = lambda y, k, v="retail_sales": by_state(r[(r.y == y) & (r.k == k) & (r.variable == v)], 12)
o["sales_change_2010_2025"] = ((sale(2025, "ALL") / sale(2010, "ALL") - 1) * 100).round(1).to_dict(); o["sales_change_2019_2025"] = ((sale(2025, "ALL") / sale(2019, "ALL") - 1) * 100).round(1).to_dict()
hc = sale(2025, "RES", "customers") / 12; o["home_kwh_2025"] = (sale(2025, "RES") * 1e3 / hc).round(0).to_dict()
h = R("home_solar_net_metering_annual"); h["s"] = h.entity.str[-2:]; hs = h[(h.y == 2025) & (h.variable == "systems")].set_index("s").value; miss = [s for s in S50 if s not in hs.index]; o["solar_homes_pct_2025"] = (hs / hc * 100).dropna().round(2).to_dict(); o["solar_missing"] = miss
us = r[(r.y == 2025) & (r.k == "RES") & (r.s == "US") & (r.variable == "customers")].value.mean(); o["solar_us"] = {"systems": int(hs["US"]), "pct": round(hs["US"] / us * 100, 2)}
e = R("afdc_vehicle_registrations_annual"); e["s"] = e.entity.str[-2:]; t = e.groupby(["s", "y"]).value.sum().unstack(); ev = e[e.variable == "registrations_ev"].pivot_table(index="s", columns="y", values="value"); p = ev[2025] / t[2025] * 100; o["ev"] = {"pct_2025": p.round(3).to_dict(), "us": ev.loc["US"].to_dict()}
need(abs(ev[2025].drop("US").sum() / ev.loc["US", 2025] - 1) < .01, "electric cars add up")
f = R("afdc_ev_charging_state_annual"); f["s"] = f.entity.str[-2:].str.upper(); f = f[(f.variable == "ev_dcfast_ports") & (f.y == 2025)].set_index("s").value; o["ev_per_fast_port_2025"] = (ev[2025] / f).dropna().round(1).to_dict()
b = R("eia_state_source_disposition_annual"); b["s"] = b.entity.str[-2:]; b = b[b.y == 2024].pivot_table(index="s", columns="variable", values="value"); o["bought_in_pct_2024"] = (-b.net_interstate_trade / (b.total_elect_indust + b.direct_use.fillna(0)) * 100).drop("US").round(1).to_dict(); o["trade_twh_2024"] = (b.net_interstate_trade / 1e6).drop("US").round(1).to_dict()
c2 = R("eia_power_co2_state_annual"); c2 = c2[c2.entity.str.endswith(":ALL") & (c2.variable == "co2")]; c2["s"] = c2.entity.str.split(":").str[1]; c2 = c2.pivot_table(index="s", columns="y", values="value"); o["co2_change_2005_2024"] = ((c2[2024] / c2[2005] - 1) * 100).round(1).to_dict(); o["co2_mt"] = {y: round(c2.loc["US", y] / 1e6) for y in (2005, 2024)}
gc = R("eia_gas_consumers_state_annual"); gc = gc[(gc.variable == "residential_consumers") & (gc.y == 2024)]; gc["s"] = gc.geo.str[-2:]; o["gas_homes_pct_2024"] = (gc.set_index("s").value / (sale(2024, "RES", "customers") / 12) * 100).dropna().round(1).to_dict()
p = os.path.join(D, "uswtdb_wind_turbines.csv"); n = sum(1 for l in open(p, encoding="utf-8") if l[0] == "#"); u = pd.read_csv(p, skiprows=n, usecols=["state", "retrieved_at"], low_memory=False); o["turbines"] = u.state.value_counts().to_dict(); META["uswtdb_wind_turbines"] = {"retrieved": u.retrieved_at.max()[:10]}
q5 = shares(2025); pg = R("eia923_plant_fuel_monthly"); pg = pg[pg.variable == "net_generation"].copy(); pg["plant"], pg["s"] = pg.entity.str.split(":").str[1], pg.geo.str[-2:]
z = pg.groupby(["s", "plant"]).agg(mwh=("value", "sum"), name=("node", "last")).reset_index(); fu = pg.groupby(["plant", "x_mer_fuel_type"]).value.sum().sort_values().reset_index().groupby("plant").last().x_mer_fuel_type; need(set(pg.m) == set(range(1, 13)), "plants' months"); top = z.sort_values("mwh").groupby("s").tail(1).set_index("s"); st = q5.sum(axis=1)
o["one_plant_2025"] = {s: {"plant": top["name"][s], "pct": round(top.mwh[s] / st[s] * 100, 1), "twh": round(top.mwh[s] / 1e6, 1), "fuel": fu[top.plant[s]]} for s in S50}
second["plants_add_up_pct"] = near(z[z.s.isin(S50)].mwh.sum(), st.sum(), "the plants against the states", .06); second["seabrook_pct"] = near(top.mwh["NH"], q5.loc["NH", "nuclear"], "New Hampshire's one reactor")
o["solar_farms_twh"] = {k: {y: round(shares(y).solar[k] / 1e6, 1) for y in range(2018, 2026)} for k in ("TX", "CA")}; o["hydro_pct_2025"] = (q5.hydro / st * 100).round(3).to_dict(); o["wind_pct_2024"] = (shares(2024).wind / shares(2024).sum(axis=1) * 100).round(3).to_dict()
rl = R("eia861_utility_reliability"); P5 = range(2021, 2026); ab = lambda k: rl[rl.variable == k].set_index(["entity", "y"]).value; reach = {}
rel = pd.concat([pd.DataFrame({"m": ab(f"{k}_saidi_with_med"), "c": ab(f"{k}_customers")}) for k in ("ieee", "other")]).dropna().reset_index(); rel["s"] = rel.entity.str.split(":").str[2].str[:2]; rel["mc"] = rel.m * rel.c; q = rel[rel.s.isin(S50)].groupby(["s", "y"])[["mc", "c"]].sum(); H = (q.mc / q.c / 60).unstack()
us = rel.groupby("y")[["mc", "c"]].sum(); o["outages_2021_2025"] = {"states": {s: {"hours": round(H.loc[s, list(P5)].mean(), 2), "median": round(H.loc[s, list(P5)].median(), 2), "years": H.loc[s, list(P5)].round(1).to_dict(), "customers_2025": int(q.c[s, 2025])} for s in S50}, "us_hours": (us.mc / us.c / 60).round(2).to_dict(), "customers": us.c.to_dict()}
T = w[(w.y == 2024) & (w.variable == "generation")].pivot_table(index="c", columns="p", values="value") / 1e6; EU = "AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE".split(); need(T.loc[EU, "2"].notna().all(), "the EU's 27"); second["eu_2024_pct"] = near(T.loc[EU, "2"].sum(), T.loc["EU27", "2"], "the EU")
o["china_power_2024"] = {"china": T.loc["CHN", "2"], "us": T.loc["USA", "2"], "eu": T.loc[EU, "2"].sum(), "india": T.loc["IND", "2"], "japan": T.loc["JPN", "2"], "world": T.loc["WORL", "2"]}
L = T[T.index.str.len() == 3]; q4 = shares(2024); ws = (q4.wind / q4.sum(axis=1) * 100); o["wind"] = {"twh_2024": L["37"].nlargest(9).round(1).to_dict(), "texas_twh": q4.loc["TX", "wind"] / 1e6, "iowa_twh": q4.loc["IA", "wind"] / 1e6, "state_pct_2024": ws.nlargest(6).round(1).to_dict(), "country_pct_2024": (L["37"] / L["2"] * 100).nlargest(6).round(1).to_dict()}
o["nuclear_state_2024_twh"] = (q4.nuclear / 1e6).round(1).to_dict(); o["nuclear_2024_twh"] = {"countries": L["27"].nlargest(9).round(1).to_dict(), "illinois": q4.loc["IL", "nuclear"] / 1e6}
k2 = R("eia_world_coal_annual"); k2["c"], k2["p"] = k2.entity.str.split(":").str[1], k2.entity.str.split(":").str[2]; k2 = k2[(k2.variable == "consumption") & (k2.p == "7")].pivot_table(index="c", columns="y", values="value") / 1e6; o["coal_use"] = {"china_pct_of_world": (k2.loc["CHN"] / k2.loc["WORL"] * 100).dropna().round(1).to_dict(), "top_2024": k2[2024][k2.index.str.len() == 3].nlargest(8).round(0).to_dict(), "world_2024": k2.loc["WORL", 2024]}; second["world_coal_2024_pct"] = near(k2[2024][k2.index.str.len() == 3].sum(), k2.loc["WORL", 2024], "the world's coal")
o["ev"]["count"] = ev[2025].to_dict(); x = ev[2025].drop("US").sort_values(ascending=False); o["ev"]["top"] = x.head(9).to_dict(); o["ev"]["california_over_next_seven"] = x.iloc[0] / x.iloc[1:8].sum()
json.dump({"figures": o, "second_route": second, "tables": META}, open(OUT, "w", encoding="utf-8", newline="\n"), indent=1, default=float); print(json.dumps(second)); print({k: META[k] for k in META})
