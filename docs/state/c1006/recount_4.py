from lib import *
def aeo():
    "item 76: total electricity use in each case"
    d = q("SELECT DISTINCT entity e, node, x_scenario s, unit FROM {eia_aeo_electricity} WHERE unit LIKE '%Wh%' AND (node LIKE '%Total%' ) AND x_region='0-0' AND entity LIKE '%ref%'")
    n = q("SELECT DISTINCT x_scenario s, x_scenario_name nm FROM {eia_aeo_electricity}")
    return n.to_string() + "\n" + d.to_string()
def ell():
    "item 73"
    d = q("SELECT CAST(ts_utc AS STRING) t, variable, value v, x_month_as_written m, x_document f FROM {ercot_large_load_status} WHERE ts_utc>='2026-03-01' ORDER BY t, variable"); return d.to_string()
def sub():
    "item 161: growth 2019 to 2025 by sub-region, with coverage"
    d = q("SELECT entity, node, variable, EXTRACT(YEAR FROM ts_utc) y, value v FROM {subregion_demand_growth} WHERE variable IN ('avg_mw','hours_used','hours_in_year') AND EXTRACT(YEAR FROM ts_utc) IN (2019,2025)")
    w = d.pivot(index=["entity", "node"], columns=["variable", "y"], values="v"); a = w["avg_mw"].dropna(); g = (a[2025] / a[2019] - 1) * 100; c = (w["hours_used"] / w["hours_in_year"]).loc[a.index]
    o = [f"areas {len(a)} >=10: {(g>=10).sum()} fell {(g<0).sum()} median {g.median():.1f} weighted {(a[2025].sum()/a[2019].sum()-1)*100:.1f} coverage<95%: {(c.min(axis=1)<.95).sum()}"]
    t = pd.DataFrame({"g": g, "a19": a[2019], "a25": a[2025], "c19": c[2019], "c25": c[2025]}).sort_values("g", ascending=False); return "\n".join(o) + "\n" + t.head(14).round(2).to_string() + "\n" + t.tail(4).round(2).to_string() + str(t.index.get_level_values(0).str.split(":").str[1].value_counts().to_dict())
def vepco():
    "item 139"
    d = q("SELECT entity, node, variable, EXTRACT(YEAR FROM ts_utc) y, COUNT(*) n, SUM(value) v FROM {eia861m_utility_sales_monthly} WHERE node LIKE 'Virginia Electric%' AND variable LIKE 'commercial%' AND EXTRACT(MONTH FROM ts_utc)<=7 GROUP BY 1,2,3,4 ORDER BY 3,1,4"); return d[d.y.isin([2019, 2025, 2026])].to_string()
def poor():
    "item 7"
    d = q("SELECT variable, value v, COUNT(*) OVER (PARTITION BY variable) n, entity FROM {doe_lead_energy_burden} WHERE entity IN ('doe_lead:US','doe_lead:USA')"); 
    if not len(d): d = q("SELECT variable, COUNT(*) n, STRING_AGG(DISTINCT x_level) l, STRING_AGG(DISTINCT x_bracket) b FROM {doe_lead_energy_burden} WHERE x_level='state' GROUP BY 1 ORDER BY 1")
    return d.to_string()
def prices():
    "item 2: homes' price January to September, 2026 against 2025, by state"
    p = q("SELECT geo, EXTRACT(YEAR FROM ts_utc) y, EXTRACT(MONTH FROM ts_utc) m, value p FROM {eia_retail_electricity_prices} WHERE entity LIKE 'eia:retail_price:%:RES' AND EXTRACT(YEAR FROM ts_utc)>=2025 AND EXTRACT(MONTH FROM ts_utc)<=9")
    s = q("SELECT geo, EXTRACT(YEAR FROM ts_utc) y, EXTRACT(MONTH FROM ts_utc) m, value s FROM {eia_retail_sales_monthly} WHERE entity LIKE 'eia:retail_sales:%:RES' AND EXTRACT(YEAR FROM ts_utc)>=2025 AND EXTRACT(MONTH FROM ts_utc)<=9")
    x = p.merge(s, on=["geo", "y", "m"]); x["r"] = x.p * x.s; g = x.groupby(["geo", "y"]).agg(r=("r", "sum"), s=("s", "sum"), n=("m", "count")).unstack(); a = g["r"] / g["s"]; full = (g["n"] == 9).all(axis=1); c = (a[2026] / a[2025] - 1) * 100
    k = c[full].drop("US", errors="ignore").sort_values(); return f"areas {len(k)} DC in {'US-DC' in k.index} not full {g.index[~full].tolist()} rose {(k>0).sum()} fell {k[k<0].round(1).to_dict()} top {k.tail(4).round(1).to_dict()} low {k.head(4).round(1).to_dict()} US {a.loc['US'].round(2).to_dict()} {c['US']:.2f}% OH {c['US-OH']:.1f}"
run([aeo, ell, sub, vepco, poor, prices])
