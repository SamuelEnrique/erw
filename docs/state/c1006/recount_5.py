from lib import *
def aeo():
    "item 76: total electricity use in each case, 2025 to 2050"
    d = q("SELECT node, x_scenario s, EXTRACT(YEAR FROM ts_utc) y, value v, unit FROM {eia_aeo_electricity} WHERE x_region='0-0' AND unit='MWh' AND EXTRACT(YEAR FROM ts_utc) IN (2025,2030,2050) AND x_table='8' AND (LOWER(node) LIKE '%total%' OR LOWER(node) LIKE '%sales%' OR LOWER(node) LIKE '%use%')")
    o = [str(sorted(d.node.unique()))[:3000]]
    for n in d.node.unique():
        w = d[d.node == n].pivot_table(index="s", columns="y", values="v")
        if 2050 in w and w[2025].min() > 3.5e9: r = (w[2050] / w[2025] - 1) * 100; o.append(f"{n}: n {len(w)} 2025 {w[2025].min()/1e6:.0f}-{w[2025].max()/1e6:.0f} growth {r.min():.1f} ({r.idxmin()}) to {r.max():.1f} ({r.idxmax()}) base {r.get('cb2026')}")
    return "\n".join(o)
def ireland():
    "item 65: Ireland's data centres, homes and all use, 2024"
    dc = q("SELECT EXTRACT(YEAR FROM ts_utc) y, value/1e6 v FROM {eurostat_data_centre_electricity_annual} WHERE geo='IE' ORDER BY y")
    e = q("SELECT entity, variable, node, unit, EXTRACT(YEAR FROM ts_utc) y, value v FROM {eurostat_electricity_consumption_annual} WHERE geo='IE' AND EXTRACT(YEAR FROM ts_utc) IN (2020,2024) ORDER BY variable, y")
    return dc.to_string() + "\n" + e.drop(columns="entity").to_string()
def poor():
    "item 7: share of income on home energy, 2022, weighted by homes"
    d = q("SELECT geo, variable, value v FROM {doe_lead_energy_burden} WHERE x_level='state' AND geo!='US-PR'"); d[["m", "b"]] = d.variable.str.split(":", expand=True); w = d.pivot(index=["geo", "b"], columns="m", values="v").reset_index(); o = [str(w.geo.nunique())]
    for b, g in w.groupby("b"): n = g.households; o.append(f"{b} homes {n.sum()/1e6:.1f}m cost {(g.energy_cost_avg*n).sum()/n.sum():.0f} income {(g.income_avg*n).sum()/n.sum():.0f} share {(g.energy_cost_avg*n).sum()/(g.income_avg*n).sum()*100:.1f}% nulls {g[['energy_cost_avg','income_avg','households']].isna().sum().sum()}")
    return "\n".join(o)
def diesel():
    "item 4: diesel by year, with the live set's newest weeks"
    s = live("eia_retail_fuel_prices", "eia:EMD_EPD2D_PTE_NUS_DPG"); f = ser("eia_retail_fuel_prices", "eia:EMD_EPD2D_PTE_NUS_DPG"); j = pd.concat([f, s]); j = j[~j.index.duplicated(keep="last")].sort_index()
    a = j.groupby(j.index.year).agg(["mean", "count"]).round(3); m = {y: round(j[(j.index.year == y) & (j.index.dayofyear <= 356)].mean(), 3) for y in (2022, 2025, 2026)}
    c = q("SELECT DISTINCT entity, node FROM {eia_steo_forecasts} WHERE LOWER(node) LIKE '%consumer price index%' OR entity LIKE '%CICPIUS%'")
    return f"{a.sort_values('mean').tail(4)}\nsame part of year {m} last {j.index[-1].date()} {j.iloc[-1]} high week {j.idxmax().date()} {j.max()}\n{c}"
def cpi():
    s = q("SELECT entity, EXTRACT(YEAR FROM ts_utc) y, AVG(value) v, COUNT(*) n FROM {eia_steo_forecasts} WHERE entity LIKE '%CPI%' AND EXTRACT(YEAR FROM ts_utc) IN (2008,2011,2012,2014,2022,2025,2026) GROUP BY 1,2 ORDER BY 1,2"); return s.to_string()
def homeuse():
    "item 14: what the average home buys"
    d = q("SELECT variable, EXTRACT(YEAR FROM ts_utc) y, SUM(value) v, COUNT(*) n FROM {eia_retail_sales_monthly} WHERE entity LIKE '%:US:RES' AND EXTRACT(YEAR FROM ts_utc) BETWEEN 2007 AND 2025 GROUP BY 1,2"); w = d.pivot(index="y", columns="variable", values=["v", "n"]); return str({y: (round(r[('v', 'retail_sales')] * 1000 / (r[('v', 'customers')] / r[('n', 'customers')])), int(r[('n', 'customers')])) for y, r in w.dropna().iterrows()})
def worldoil():
    "item 124: world crude output, the falls over three months"
    s = ser("eia_world_oil_monthly", "eia_intl:WORL:57", "production"); d = s.diff(3).sort_values(); return f"{s['2025-10':].round(0).to_dict()}\n{d.head(5)}\nfirst {s.index[0]} n {len(s)} 1y before {s['2025-02':'2025-07'].round(0).tolist()}"
def wb():
    "item 154: Brent up, US gas down"
    e = q("SELECT DISTINCT entity, node, unit FROM {wb_commodity_prices_monthly} WHERE LOWER(node) LIKE '%brent%' OR LOWER(node) LIKE '%natural gas%' OR LOWER(entity) LIKE '%brent%' OR LOWER(entity) LIKE '%gas%'"); o = [e.to_string()]
    for x in e.entity:
        s = ser("wb_commodity_prices_monthly", x); a, b = s["2026-03":"2026-09"], s["2025-03":"2025-09"]; o.append(f"{x} n {len(a)} {len(b)} {a.mean():.2f} {b.mean():.2f} {(a.mean()/b.mean()-1)*100:.1f}% last {s.index[-1].date()}")
    return "\n".join(o)
def imports():
    "item 21: crude imports, Canada and the Gulf, January to September"
    d = q("SELECT entity, EXTRACT(YEAR FROM ts_utc) y, AVG(value) v, COUNT(*) n FROM {eia_crude_imports_by_country} WHERE EXTRACT(MONTH FROM ts_utc)<=9 AND EXTRACT(YEAR FROM ts_utc) IN (2001,2009,2025,2026) AND (entity LIKE '%NUS-NCA%' OR entity LIKE '%NUS-Z00%' OR entity LIKE '%NUS-ME0%' OR entity LIKE '%-NPG%' OR entity LIKE '%NUS-NP%') GROUP BY 1,2 ORDER BY 1,2"); return d.to_string()
def old():
    "item 51: capacity 50 years old against capacity from 2021 on"
    d = q("SELECT operating_year y, technology_group g, SUM(capacity_mw)/1000 gw, COUNT(*) n, COUNT(DISTINCT entity_id) u FROM {eia860m_operating_generators} GROUP BY 1,2"); d["y"] = pd.to_numeric(d.y, errors="coerce"); t = d.gw.sum()
    a = d[d.y >= 2021]; b = d[d.y <= 1976]; return f"all {t:.0f} rows {d.n.sum()} {d.u.sum()} new {a.gw.sum():.1f} {a.gw.sum()/t:.1%} old {b.gw.sum():.1f} {b.gw.sum()/t:.1%} new by {a.groupby('g').gw.sum().round(1).to_dict()} old by {b.groupby('g').gw.sum().round(1).to_dict()}"
def gasplans():
    "item 62: gas units planned for 2027 to 2030 and built 2021 to 2026"
    c = q("SELECT * FROM {eia860m_planned_generators} LIMIT 1").columns.tolist(); d = q("SELECT eia_status_label l, EXTRACT(YEAR FROM planned_operation_date) y, SUM(capacity_mw)/1000 gw, COUNT(*) n FROM {eia860m_planned_generators} WHERE technology_group='natural_gas' GROUP BY 1,2 ORDER BY 2,1") if "planned_operation_date" in c else None; return str(c) + "\n" + (d.to_string() if d is not None else "")
def grids():
    "item 133: electricity served in 2025 against 2019, by grid operator"
    d = q("SELECT entity, EXTRACT(YEAR FROM ts_utc) y, SUM(value)/1e6 v, COUNT(*) n FROM {eia930_daily_demand} WHERE entity IN ('eia930:ERCO','eia930:US48') AND EXTRACT(YEAR FROM ts_utc) IN (2019,2025) GROUP BY 1,2"); w = d.pivot(index="entity", columns="y", values=["v", "n"]); w["pct"] = (w[("v", 2025)] / w[("v", 2019)] - 1) * 100; return w.round(1).to_string()
def jobs():
    "item 22"
    d = q("SELECT entity, value v, x_sector s, x_subsector sub, x_industry i FROM {doe_useer_employment} WHERE geo='US' AND EXTRACT(YEAR FROM ts_utc)=2025 AND (x_industry IS NULL OR x_industry IN ('total','all'))"); return d.sort_values("v").to_string()[:3500]
def battlive():
    "item 34, the newest evenings"
    b, g = live("caiso_fuel_supply", "caiso:ISO"), None; return str(len(b))
run([aeo, ireland, poor, diesel, cpi, homeuse, worldoil, wb, imports, old, gasplans, grids, jobs])
