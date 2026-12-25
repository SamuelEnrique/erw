from lib import *
def aeo():
    "item 76: electricity use in each case, 2025 to 2050"
    d = q("SELECT node, x_scenario s, EXTRACT(YEAR FROM ts_utc) y, value v FROM {eia_aeo_electricity} WHERE unit='MWh' AND EXTRACT(YEAR FROM ts_utc) IN (2025,2050) AND value>3.5e9"); o = []
    for n, g in d.groupby("node"):
        w = g.drop_duplicates(["s", "y"]).pivot(index="s", columns="y", values="v")
        if 2025 in w and 2050 in w:
            r = (w[2050] / w[2025] - 1) * 100; o.append(f"{n}: cases {r.notna().sum()} 2025 {w[2025].min()/1e6:.0f} growth {r.min():.1f} ({r.idxmin()}) to {r.max():.1f} ({r.idxmax()}) base {r.get('cb2026')}")
    return "\n".join(o)
def ercotpeak():
    "items 73 and 133: ERCOT's busiest hour, and growth without Texas"
    t = [x for x in open(ROOT / "runs/c1006/tables_org_next.txt").read().split() if "demand" in x or x.startswith("eia930_ba") or x == "eia930_region_data"]
    a = q("SELECT entity, variable, EXTRACT(YEAR FROM ts_utc) y, value v FROM {eia930_demand_growth} WHERE entity='eia930:ERCO' AND variable IN ('peak_mw','max_demand_mw','peak_demand_mw','avg_demand_mw')")
    d = q("SELECT EXTRACT(YEAR FROM ts_utc) y, entity, SUM(value)/1e6 v, COUNT(*) n, MIN(value) mn, COUNTIF(value=0) z FROM {eia930_daily_demand} WHERE entity IN ('eia930:ERCO','eia930:US48') GROUP BY 1,2 ORDER BY 2,1")
    s = q("SELECT DISTINCT variable FROM {eia930_demand_growth} WHERE variable LIKE '%peak%' LIMIT 10")
    return str(t) + a.to_string() + "\n" + d.to_string() + "\n" + str(s.variable.tolist())
def ercotretail():
    "item 133, a second source: sales to customers in the whole of Texas and the US, 2019 and 2025"
    return q("SELECT geo, entity, EXTRACT(YEAR FROM ts_utc) y, SUM(value)/1e6 v, COUNT(*) n FROM {eia_retail_sales_monthly} WHERE entity IN ('eia:retail_sales:TX:ALL','eia:retail_sales:US:ALL') AND EXTRACT(YEAR FROM ts_utc) IN (2019,2025) GROUP BY 1,2,3 ORDER BY 2,3").to_string()
def homeuse():
    "item 14"
    d = q("SELECT variable, EXTRACT(YEAR FROM ts_utc) y, SUM(value) v, AVG(NULLIF(value,0)) a, COUNT(*) n FROM {eia_retail_sales_monthly} WHERE entity LIKE '%:US:RES' AND EXTRACT(YEAR FROM ts_utc) BETWEEN 2008 AND 2025 GROUP BY 1,2"); s = d[d.variable == "retail_sales"].set_index("y"); c = d[d.variable == "customers"].set_index("y")
    return str({y: round(s.v[y] * 1000 / c.a[y]) for y in sorted(s.index)})
def gulf():
    "item 124: who cut, February to May 2026"
    d = q("SELECT entity, node, EXTRACT(MONTH FROM ts_utc) m, value v FROM {eia_world_oil_monthly} WHERE x_area='country' AND entity LIKE 'eia_intl:%:57' AND EXTRACT(YEAR FROM ts_utc)=2026"); w = d.pivot(index="node", columns="m", values="v"); c = (w[5] - w[2]).sort_values()
    return f"{c.head(10).round(0).to_dict()} rises {c.tail(4).round(0).to_dict()} sum of all {c.sum():.0f} first eight {c.head(8).sum():.0f}"
def lngten():
    "item 48: January to July, both years, and 2024"
    r = ser("eia_gas_consumption_state_monthly", "eia_gas_consumption:VRS:NUS"); t = q("SELECT CAST(ts_utc AS STRING) t, SUM(value) v FROM {eia_lng_exports_monthly} WHERE variable='export_volume' GROUP BY 1"); l = pd.Series(t.v.values, index=pd.to_datetime(t.t.str[:19])).sort_index()
    x = q("SELECT variable, EXTRACT(YEAR FROM ts_utc) y, value v, node FROM {eia_gas_balance_annual} WHERE geo='US' AND EXTRACT(YEAR FROM ts_utc)>=2024 AND LOWER(variable) LIKE '%export%'")
    return "\n".join(f"{y} LNG {l[y].sum()/1e6:.2f} homes {r[y].sum()/1e6:.2f} ratio {l[y].sum()/r[y].sum():.3f} | Jan-Jul {l[f'{y}-01':f'{y}-07'].sum()/r[f'{y}-01':f'{y}-07'].sum():.3f}" for y in ("2023", "2024", "2025", "2026")) + "\n" + x.to_string()
def realprice():
    "items 2 and 4: after inflation"
    c = q("SELECT EXTRACT(YEAR FROM ts_utc) y, AVG(value) v, COUNT(*) n FROM {eia_steo_forecasts} WHERE entity='eia_steo:CICPIUS' GROUP BY 1 ORDER BY 1").set_index("y"); s = ser("eia_retail_fuel_prices", "eia:EMD_EPD2D_PTE_NUS_DPG"); a = s.groupby(s.index.year).mean(); a[2026] = 5.196
    r = (a * c.v[2026] / c.v).dropna().sort_values(ascending=False); return f"diesel in 2026 dollars {r.head(8).round(2).to_dict()}; CPI 2025 {c.loc[2025].to_dict()} 2026 {c.loc[2026].to_dict()}"
def old():
    "item 51, plants marked operating"
    d = q("SELECT eia_status s, operating_year y, SUM(capacity_mw)/1000 gw FROM {eia860m_operating_generators} GROUP BY 1,2"); d["y"] = pd.to_numeric(d.y); d = d[d.s == "OP"]; return f"OP {d.gw.sum():.0f} new {d[d.y>=2021].gw.sum():.1f} old {d[d.y<=1976].gw.sum():.1f} to 1975 {d[d.y<=1975].gw.sum():.1f}"
def gasbuilt():
    "item 62: gas switched on, by year"
    return q("SELECT operating_year y, SUM(capacity_mw)/1000 gw FROM {eia860m_operating_generators} WHERE technology_group='natural_gas' AND CAST(operating_year AS INT64)>=2019 GROUP BY 1 ORDER BY 1").to_string()
def newbatt():
    "item 34: 11 December on, live set"
    u = [l.split("=", 1)[1].strip().strip('"') for l in (ROOT / ".env").read_text(encoding="utf-8").splitlines() if l.startswith("SUPABASE_DB_URL=")][0]
    with psycopg.connect(u, connect_timeout=20) as c:
        c.execute("set transaction read only"); r = c.execute("select ts_utc, variable, value from series where table_name='caiso_fuel_supply' and variable in ('batteries_mw','natural_gas_mw') and ts_utc>='2026-12-10' and extract(hour from ts_utc at time zone 'America/Los_Angeles')=19 order by 1,2").fetchall()
    return "\n".join(f"{a.astimezone().date()} {b} {float(v):.0f}" for a, b, v in r)
run([aeo, ercotpeak, ercotretail, homeuse, gulf, lngten, realprice, old, gasbuilt, newbatt])
