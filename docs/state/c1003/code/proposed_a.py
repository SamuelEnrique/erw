#!/usr/bin/env python3
"""Chain 1003, slug proposed_a: findings 1 to 8 of docs/reviews/review-2026-12-22-findings.md worked again from the warehouse tables.
Own code: nothing is taken from docs/state/c980/findings but figures.json, and that only at the end, to compare the points drawn.
Usage: python proposed_a.py            (reads C:/Users/Shared/Documents/erw/warehouse/output; writes nothing)"""
import json, os
os.environ.setdefault("POLARS_MAX_THREADS", "2")
import polars as pl
OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
STATED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "c980", "findings", "figures.json")
c = pl.col


def rows(table, cols, *where):
    q = pl.scan_csv(OUT + table + ".csv", comment_prefix="#", infer_schema_length=0).select(cols)
    for w in where:
        q = q.filter(w)
    d = q.collect()
    if "value" in d.columns:
        d = d.with_columns(c("value").cast(pl.Float64))
    if "ts_utc" in d.columns:
        d = d.with_columns(c("ts_utc").str.slice(0, 4).cast(pl.Int32).alias("y"), c("ts_utc").str.slice(5, 2).cast(pl.Int32).alias("m"))
    return d


def days(y, m):
    return 29 if m == 2 and y % 4 == 0 else [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]


S = ["entity", "variable", "ts_utc", "value"]
mine = {}

# 1. enrichment
u = rows("eia_uranium_supply_annual", S, c("variable").str.starts_with("enrichment"))
v = {(a, y): x for a, y, x in u.select("variable", "y", "value").iter_rows()}
print("1 RUSSIA")
for y in range(2020, 2026):
    t = v["enrichment_total", y]; r = v["enrichment_from_russia", y]; us = v["enrichment_from_united_states", y]
    print(f"  {y} Russia {r/t*100:.2f}  US {us/t*100:.2f}  foreign {v['enrichment_foreign_total', y]/t*100:.1f}  total {t/1e6:.2f} m SWU")
    mine["russia", y] = r / t * 100, us / t * 100
t = v["enrichment_total", 2025]; named = {k[0][16:]: x / t * 100 for k, x in v.items() if k[1] == 2025 and k[0].startswith("enrichment_from_")}
print("  2025 parts", {k: round(x, 2) for k, x in named.items()}, "the rest", round(100 - sum(named.values()), 2))

# 2. data centers and offices
print("2 OFFICES")
k = rows("census_c30_construction_monthly", S + ["x_column"], c("variable") == "value_put_in_place", c("entity").str.contains(r"data_center|general|financial|:office"))
print("  entities", sorted(set(k["entity"])), "to", k["ts_utc"].max())
v = {(e.split(":")[1], e.split(":")[2], y, m): x / 1e9 for e, y, m, x in k.select("entity", "y", "m", "value").iter_rows()}
ytd = lambda o, t, y, n: sum(v.get((o, t, y, m), 0) for m in range(1, n + 1))
for y in range(2014, 2027):
    dc = ytd("private", "data_center", y, 8); of = ytd("private", "general", y, 8) + ytd("private", "financial", y, 8); mine["offices", y] = dc, of
    print(f"  {y} Jan-Aug data centers {dc:.2f} offices {of:.2f} | parts plus data centers less private office total {dc+of-ytd('private','office',y,8):+.3f} | public office {ytd('public','office',y,8):.2f}")
dc, of = ytd("private", "data_center", 2019, 12), ytd("private", "general", 2019, 12) + ytd("private", "financial", 2019, 12)
print(f"  2019 whole year {of:.2f}/{dc:.2f} = {of/dc:.2f}; Jan-Aug {mine['offices',2019][1]/mine['offices',2019][0]:.2f}")
print("  months ahead since 2024:", [f"{y}-{m:02d}" for y in (2024, 2025, 2026) for m in range(1, 13) if ("private", "data_center", y, m) in v and v["private", "data_center", y, m] > v["private", "general", y, m] + v["private", "financial", y, m]])
print("  2025 whole:", round(ytd("private", "data_center", 2025, 12), 1), round(ytd("private", "general", 2025, 12) + ytd("private", "financial", 2025, 12), 1))

# 3. crude: thousand barrels in the month over days (Texas), a day-weighted year (Venezuela)
print("3 TEXAS")
x = rows("eia_crude_production_state_monthly", S, c("entity").str.contains("MCRFPTX"), c("variable") == "field_production")
tx = {(y, m): a / days(y, m) / 1000 for y, m, a in x.select("y", "m", "value").iter_rows()}
x = rows("eia_world_oil_monthly", S, c("entity") == "eia_intl:VEN:57", c("variable") == "production")
ve = {(y, m): a / 1000 for y, m, a in x.select("y", "m", "value").iter_rows()}
yr = lambda d, y: sum(d[y, m] * days(y, m) for m in range(1, 13)) / sum(days(y, m) for m in range(1, 13))
for y in range(2010, 2026):
    mine["texasoil", y] = yr(tx, y), yr(ve, y); print(f"  {y} Texas {yr(tx,y):.3f} Venezuela {yr(ve,y):.3f} ratio {yr(tx,y)/yr(ve,y):.2f}")
for y, m in sorted(ve):
    if y == 2026 or (y == 2025 and m > 8): print(f"  {y}-{m:02d} Texas {tx.get((y,m),float('nan')):.3f} Venezuela {ve[y,m]:.3f} ratio {tx.get((y,m),float('nan'))/ve[y,m]:.2f}")
top = sorted(((yr(ve, y), y) for y in range(1973, 2026)), reverse=True)[:4]; print("  Venezuela's highest years", [(b, round(a, 2)) for a, b in top])

# 4. a home and a prompt
print("4 PROMPT")
x = rows("eia_retail_sales_monthly", S, c("entity").is_in(["eia:customers:US:RES", "eia:retail_sales:US:RES"]) | c("entity").str.contains(r":US:RES$"))
v = {(a, y, m): b for a, y, m, b in x.select("variable", "y", "m", "value").iter_rows()}
for y in (2024, 2025):
    s = sum(v["retail_sales", y, m] for m in range(1, 13)); cu = sum(v["customers", y, m] for m in range(1, 13)) / 12; d = s * 1000 / cu / (366 if y == 2024 else 365)
    print(f"  {y} {s/1e6:.1f} TWh, {cu/1e6:.2f} m customers, {d:.3f} kWh a day; at 0.24 Wh {d*1000/.24:,.0f}; at 0.34 {d*1000/.34:,.0f}; at 0.10 {d*1000/.1:,.0f}")
mine["prompt"] = d
sm = rows("eia_small_scale_solar_monthly", S, c("entity").str.contains("US"))
print("  small-scale entities", sorted(set(sm["entity"]))[:14], set(sm["variable"]), sm["ts_utc"].max())
for e in sorted(set(sm["entity"])):
    for w in sorted(set(sm["variable"])):
        q = sm.filter((c("entity") == e) & (c("variable") == w) & (c("y") == 2025)); q4 = sm.filter((c("entity") == e) & (c("variable") == w) & (c("ts_utc").str.starts_with("2024-12") | c("ts_utc").str.starts_with("2025-12") | c("ts_utc").str.starts_with("2023-12")))
        if len(q) and e.split(":")[-1] in ("ALL", "RES", "US", "SUN", "99"): print("   ", e, w, len(q), round(q["value"].sum(), 1), q4.select("ts_utc", "value").rows())

# 5 and 8. EIA's countries
W = rows("eia_world_electricity_annual", S + ["node"], c("ts_utc").str.slice(0, 4) >= "2017", c("entity").str.contains(r"^eia_intl:[A-Z]{3}:(116|2|30|28|29|27)$"))
w = {(e.split(":")[1], e.split(":")[2], a, y): b for e, a, y, b in W.select("entity", "variable", "y", "value").iter_rows()}
print("5 CHINA");
for y in range(2018, 2025):
    a, b = w["CHN", "116", "capacity", y] / 1e3, w["USA", "116", "capacity", y] / 1e3; pa = w["CHN", "116", "capacity", y - 1] / 1e3; mine["chinasolar", y] = a, b
    print(f"  {y} China {a:.2f} (added {a-pa:.2f}) US {b:.2f}")
op = rows("eia860m_operating_generators", ["plant_id", "generator_id", "capacity_mw", "net_summer_mw", "technology_group", "technology", "operating_year", "operating_month", "eia_status", "state", "energy_source"])
re = rows("eia860m_retired_generators_all", ["plant_id", "generator_id", "capacity_mw", "net_summer_mw", "technology_group", "technology", "operating_year", "retirement_date", "state", "energy_source"])
f = lambda d: d.with_columns(c("capacity_mw").cast(pl.Float64), c("net_summer_mw").cast(pl.Float64, strict=False), c("operating_year").cast(pl.Float64, strict=False).cast(pl.Int32))
op, re = f(op), f(re)
so = op.filter((c("technology_group") == "solar") & (c("state") != "PR"))
print("  US utility-scale solar in today's list, by start year, summer GW: to 2024", round(so.filter(c("operating_year") <= 2024)["net_summer_mw"].sum() / 1e3, 1), "to 2025", round(so.filter(c("operating_year") <= 2025)["net_summer_mw"].sum() / 1e3, 1))

# 6. coal's share
print("6 GERMANY")
x = rows("smard_germany_monthly", S)
g = {}
for a, y, m, b in x.select("variable", "y", "m", "value").iter_rows(): g.setdefault((y, m), {})[a] = b
x = rows("eia_state_generation_monthly", S, c("entity").str.contains(r"generation:US:(COW|ALL|DPV|HPS)$"))
a = {}
for e, y, m, b in x.select("entity", "y", "m", "value").iter_rows(): a.setdefault((y, m), {})[e.split(":")[-1]] = b
de = lambda ms, pumped=False: sum(g[k].get("generation_lignite", 0) + g[k].get("generation_hard_coal", 0) for k in ms) / sum(b for k in ms for n, b in g[k].items() if n.startswith("generation_") and (pumped or "pumped" not in n)) * 100
de_load = lambda ms: sum(g[k].get("generation_lignite", 0) + g[k].get("generation_hard_coal", 0) for k in ms) / sum(g[k]["grid_load"] for k in ms) * 100
us = lambda ms, roofs=False: sum(a[k]["COW"] for k in ms) / sum(a[k]["ALL"] + (a[k]["DPV"] if roofs else 0) for k in ms) * 100
for y in range(2015, 2026):
    ms = [(y, m) for m in range(1, 13)]; mine["germany", y] = de(ms), us(ms)
    print(f"  {y} Germany {de(ms):.2f} (pumped in {de(ms,True):.2f}; of load {de_load(ms):.2f}) US {us(ms):.2f} (roofs in {us(ms,True):.2f})")
for y in (2025, 2026):
    ms = [(y, m) for m in range(1, 10)]; print(f"  Jan-Sep {y} Germany {de(ms):.2f} of load {de_load(ms):.2f} US {us(ms):.2f}")
for n in ("DEU", "USA"): print("  EIA's world table, 2024", n, round(w[n, "30", "generation", 2024] / w[n, "2", "generation", 2024] * 100, 2))

# 7. gas by the year a unit started
print("7 GAS")
print("  statuses of gas in the operating list", op.filter(c("technology_group") == "natural_gas").group_by("eia_status").agg(pl.len(), c("capacity_mw").sum()).rows())
ga, gr = op.filter(c("technology_group") == "natural_gas"), re.filter(c("technology_group") == "natural_gas")
both = set(op.select("plant_id", "generator_id").iter_rows()) & set(re.select("plant_id", "generator_id").iter_rows()); print("  in both lists", len(both), list(both)[:5])
by = {}
for y in range(1995, 2027):
    o_, r_ = ga.filter(c("operating_year") == y), gr.filter(c("operating_year") == y)
    by[y] = (o_["capacity_mw"].sum() + r_["capacity_mw"].sum()) / 1e3, (o_["net_summer_mw"].sum() + r_["net_summer_mw"].sum()) / 1e3, r_["capacity_mw"].sum() / 1e3
    mine["gas2002", y] = by[y][0]
print("  nameplate, summer, of which retired:", {y: tuple(round(q, 2) for q in t) for y, t in by.items()})
for a_, b_ in ((2019, 2025), (2020, 2026), (2019, 2026)): print(f"  {a_} to {b_}: nameplate {sum(by[y][0] for y in range(a_, b_+1)):.2f}, summer {sum(by[y][1] for y in range(a_, b_+1)):.2f}")
run = 0
for y in range(2025, 1994, -1):
    run += by[y][0]
    if run > by[2002][0]: print(f"  back from 2025 the sum first passes 2002 with {y}: {run:.1f}"); break
print("  technologies started 2002", ga.filter(c("operating_year") == 2002).group_by("technology").agg(c("capacity_mw").sum()).rows())
print("  last month of 2026", op.filter(c("operating_year") == 2026)["operating_month"].cast(pl.Float64).max(), "Puerto Rico 2002", ga.filter((c("operating_year") == 2002) & (c("state") == "PR"))["capacity_mw"].sum())
print("  oldest retirements of gas", gr["retirement_date"].drop_nulls().str.slice(0, 4).value_counts().sort("retirement_date").head(12).rows())
print("  all gas in service, GW nameplate", round(ga["capacity_mw"].sum() / 1e3, 1))

# 8. countries near 37.0
print("8 MICROSOFT")
use = {k[0]: (b / 1e6, w.get((k[0], "2", "consumption", 2023), 0) / 1e6) for k, b in w.items() if k[1] == "2" and k[2] == "consumption" and k[3] == 2024}
print("  2024 and 2023, between 32 and 42:", {k: (round(a, 2), round(b, 2)) for k, (a, b) in sorted(use.items(), key=lambda t: t[1]) if 32 < a < 42})
print("  Denmark's losses", w.get(("DNK", "2", "distribution_losses", 2024), 0) / 1e6, "| Microsoft over Denmark", 37.026353 / use["DNK"][0], "| mean of FY24 and FY25", (29.82954 + 37.026353) / 2, "over Denmark", (29.82954 + 37.026353) / 2 / use["DNK"][0])

# compare with what the pictures drew
F = json.load(open(STATED, encoding="utf8"))["figures"]; n = bad = 0
def cmp(what, stated, own, dp):
    global n, bad
    n += 1
    if abs(stated - own) > 0.5 * 10 ** -dp + 1e-9: bad += 1; print(f"  differs: {what} stated {stated} own {own:.4f}")
for y in range(2020, 2026): cmp(f"russia {y}", F["russia"]["russia_pct"][str(y)], mine["russia", y][0], 1); cmp(f"us swu {y}", F["russia"]["us_pct"][str(y)], mine["russia", y][1], 1)
for a_, b_ in F["russia"]["countries_2025_pct"].items(): cmp("swu " + a_, b_, named[a_.lower().replace(" ", "_")], 1)
for y in range(2014, 2027):
    q = F["offices"]["jan_aug"]; cmp(f"dc {y}", q["data_centers"][str(y)], mine["offices", y][0], 1); cmp(f"offices {y}", q["general"][str(y)] + q["financial"][str(y)], mine["offices", y][1], 0.7)
for y in range(2010, 2026): cmp(f"texas {y}", F["texasoil"]["texas"][str(y)], mine["texasoil", y][0], 1.9); cmp(f"venezuela {y}", F["texasoil"]["venezuela"][str(y)], mine["texasoil", y][1], 1.9)
for y in range(2018, 2025): cmp(f"china {y}", F["chinasolar"]["china"][str(y)], mine["chinasolar", y][0], 1); cmp(f"us solar {y}", F["chinasolar"]["us"][str(y)], mine["chinasolar", y][1], 1)
for y in range(2015, 2026): cmp(f"germany {y}", F["germany"]["germany"][str(y)], mine["germany", y][0], 1); cmp(f"us coal {y}", F["germany"]["us"][str(y)], mine["germany", y][1], 1)
for y in range(1995, 2027): cmp(f"gas {y}", F["gas2002"]["gw"][str(y)], mine["gas2002", y], 1)
for a_ in ("IRL", "BGR", "DNK", "MAR", "NZL"): cmp("use " + a_, F["countries_use_2024_twh"][a_], use[a_][0], 1)
cmp("home", F["prompt"]["home_kwh_a_day"], mine["prompt"], 2)
print("compared", n, "differ", bad)
