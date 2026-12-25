from lib import *
S = "DE DC FL GA MD NC SC VA WV AL KY MS TN AR LA OK TX".split(); N = "CT ME MA NH RI VT".split()
def bills():
    "item 8: New England against the South, 2025, homes"
    d = q("SELECT entity, variable, CAST(ts_utc AS STRING) t, value v FROM {eia_retail_sales_monthly} WHERE entity LIKE '%:RES' AND EXTRACT(YEAR FROM ts_utc)=2025")
    p = q("SELECT geo, CAST(ts_utc AS STRING) t, value p FROM {eia_retail_electricity_prices} WHERE entity LIKE 'eia:retail_price:%:RES' AND EXTRACT(YEAR FROM ts_utc)=2025")
    d["st"] = d.entity.str.split(":").str[2]; p["st"] = p.geo.str[3:]; o = []
    x = d[d.variable != "customers"].merge(p, on=["st", "t"]); c = d[d.variable == "customers"].groupby("st").v.agg(["mean", "count"])
    o.append(str(d.variable.unique()) + str(p.groupby("st").size().value_counts().to_dict()))
    for nm, g in (("South", S), ("New England", N), ("AL", ["AL"]), ("MA", ["MA"])):
        y = x[x.st.isin(g)]; u = y.v.sum(); r = (y.v * y.p).sum(); n = c.loc[g, "mean"].sum()
        o.append(f"{nm} states {y.st.nunique()} rows {len(y)} of {12*len(g)} customers {n/1e6:.2f}m kWh {u*1000/n:.0f} price c {r/u/10:.2f} bill ${r/n:.0f}")
    return "\n".join(o)
def outage():
    "item 6: minutes without power, 2015 to 2025, customers weighted"
    d = q("SELECT entity, x_state st, variable, EXTRACT(YEAR FROM ts_utc) y, value v FROM {eia861_utility_reliability} WHERE variable IN ('ieee_saidi_with_med','ieee_saidi_without_med','ieee_customers')")
    w = d.pivot_table(index=["entity", "st", "y"], columns="variable", values="v", aggfunc="first").reset_index(); o = ["dups %d" % d.duplicated(["entity", "variable", "y"]).sum()]
    a = w.dropna(subset=["ieee_saidi_with_med", "ieee_customers"]); b = w.dropna(subset=["ieee_saidi_without_med", "ieee_customers"])
    f = lambda z, k: (z[k] * z.ieee_customers).sum() / z.ieee_customers.sum() / 60
    for y in range(2015, 2026): o.append(f"{y} with {f(a[a.y==y],'ieee_saidi_with_med'):.2f} without {f(b[b.y==y],'ieee_saidi_without_med'):.2f} customers {a[a.y==y].ieee_customers.sum()/1e6:.0f}m utilities {len(a[a.y==y])}")
    z = a[a.y == 2025]; s = z.groupby("st").apply(lambda g: f(g, "ieee_saidi_with_med")).sort_values(); o.append(str(s.tail(5).round(1).to_dict()) + str(s.head(3).round(1).to_dict()))
    o.append(z.sort_values("ieee_saidi_with_med").tail(4).to_string()); return "\n".join(o)
def gasbill():
    "item 29: January 2026, gas bill of a home with gas against the average electricity bill"
    g = ser("eia_gas_consumption_state_monthly", "eia_gas_consumption:VRS:NUS"); p = ser("eia_gas_prices_state_monthly", "eia_gas_price:PRS:NUS")
    n = q("SELECT EXTRACT(YEAR FROM ts_utc) y, SUM(value) v, COUNT(*) k, STRING_AGG(DISTINCT geo) g FROM {eia_gas_consumers_state_annual} WHERE variable='residential_consumers' AND EXTRACT(YEAR FROM ts_utc)>=2022 GROUP BY y ORDER BY y")
    e = q("SELECT entity, variable, value v FROM {eia_retail_sales_monthly} WHERE entity LIKE '%:US:RES' AND CAST(ts_utc AS STRING) LIKE '2026-01%'"); ep = q("SELECT value v FROM {eia_retail_electricity_prices} WHERE entity='eia:retail_price:US:RES' AND CAST(ts_utc AS STRING) LIKE '2026-01%'")
    return f"gas MMcf {g['2026-01'].iloc[0]} price {p['2026-01'].iloc[0]} homes\n{n.drop(columns='g')}\nhas US row {n.g.iloc[-1].count('US,') } bill per home {g['2026-01'].iloc[0]*1000*p['2026-01'].iloc[0]/n.v.iloc[-1]:.1f}\n{e}\n{ep}\nJan gas bills by year at 2024 customers " + str({y: round(g[f'{y}-01'].iloc[0]*1000*p[f'{y}-01'].iloc[0]/n.v.iloc[-1]) for y in range(2019, 2027)})
def gen(st, fuels, m):
    d = q(f"SELECT entity, CAST(ts_utc AS STRING) t, value v FROM {{eia_state_generation_monthly}} WHERE entity IN ({','.join(repr('eia:generation:%s:%s' % (st, f)) for f in fuels)})")
    d["y"] = d.t.str[:4].astype(int); d["m"] = d.t.str[5:7].astype(int); d["f"] = d.entity.str.split(":").str[3]
    z = d[d.m <= m].groupby(["y", "f"]).v.agg(["sum", "count"]).unstack(); return z
def txsun():
    "item 36: Texas sun and coal, January to September"
    f = q("SELECT DISTINCT entity FROM {eia_state_generation_monthly} WHERE entity LIKE 'eia:generation:TX:%'").entity.str.split(":").str[3].tolist()
    z = gen("TX", ["SUN", "COW", "DPV", "TSN"], 9); return str(f) + "\n" + (z.tail(6) / 1).to_string()
def ussun():
    "item 43: US wind and solar farms against nuclear"
    return gen("US", ["SUN", "WND", "NUC"], 9).tail(4).to_string() + "\n" + gen("US", ["SUN", "WND", "NUC"], 12).tail(3).to_string()
def coal():
    "item 31: units closed January to October 2026"
    r = q("SELECT technology_group g, technology, status, eia_status_label l, status_date, retirement_date, capacity_mw mw, vintage, name, state, entity_id FROM {eia860m_retired_generators_all} WHERE retirement_date>='2025-01-01'")
    o = [str(r.vintage.unique()) + str(r.retirement_date.max())]
    r["y"] = r.retirement_date.astype(str).str[:4]; o.append(r.groupby(["y", "g"]).mw.agg(["sum", "count"]).to_string())
    c = q("SELECT table_catalog FROM (SELECT 'x' table_catalog)"); a = q("SELECT planned_retirement_year y, planned_retirement_month m, technology_group g, COUNT(*) n, SUM(capacity_mw) mw FROM {eia860m_operating_generators} WHERE LOWER(technology_group) LIKE '%coal%' AND planned_retirement_year IS NOT NULL GROUP BY 1,2,3 ORDER BY 1,2")
    o.append(a.head(8).to_string()); return "\n".join(o)
run([bills, outage, gasbill, txsun, ussun, coal])
