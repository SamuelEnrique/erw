from lib import *
def lng():
    "item 48: LNG shipped abroad against gas homes burned"
    r = ser("eia_gas_consumption_state_monthly", "eia_gas_consumption:VRS:NUS", "consumption_residential")
    t = q("SELECT entity, CAST(ts_utc AS STRING) t, value v FROM {eia_lng_exports_monthly} WHERE variable='export_volume'")
    t["y"] = t.t.str[:4]; byt = t.groupby("y").v.agg(["sum", "count"]); m = t.groupby("y").t.nunique()
    b = q("SELECT DISTINCT entity, variable, node FROM {eia_gas_balance_annual} WHERE geo='US' AND (LOWER(node) LIKE '%liquefied%' OR LOWER(node) LIKE '%lng%' OR LOWER(node) LIKE '%residential%')")
    a = q("SELECT entity, CAST(ts_utc AS STRING) t, value v FROM {eia_gas_balance_annual} WHERE geo='US' AND LOWER(node) LIKE '%liquefied%' AND EXTRACT(YEAR FROM ts_utc)>=2022")
    w = q("SELECT DISTINCT entity, variable FROM {gas_balance_weekly}")
    ry = r.groupby(r.index.year).agg(["sum", "count"])
    return "\n".join(map(str, [ry.tail(6), byt.tail(5), m.tail(3), b, a, w, r["2026"].sum()]))
def spr():
    "item 1: the emergency reserve, live set"
    s = live("eia_petroleum_stocks_weekly", "eia:WCSSTUS1"); f = ser("eia_petroleum_stocks_weekly", "eia:WCSSTUS1")
    j = pd.concat([f, s]); j = j[~j.index.duplicated(keep="last")].sort_index()
    gaps = pd.Series(j.index).diff().dt.days.value_counts().to_dict()
    return f"n {len(j)} first {j.index[0].date()} {j.iloc[0]} last {j.index[-1].date()} {j.iloc[-1]} min {j.idxmin().date()} {j.min()} max {j.idxmax().date()} {j.max()} max2026 {j['2026'].idxmax().date()} {j['2026'].max()} prev low before 2026 {j[:'2025'].idxmin().date()} {j[:'2025'].min()} min 1983-2025 {j['1983':'2025'].idxmin().date()} {j['1983':'2025'].min()} gaps {gaps} weeks lower than last {(j<j.iloc[-1]).sum()}\n{j.tail(4)}"
def easter():
    "item 5: quietest day of each year, lower 48"
    d = q("SELECT DISTINCT entity FROM {eia930_daily_demand} WHERE entity LIKE '%US48%' OR entity LIKE '%lower%'")
    s = ser("eia930_daily_demand", d.entity.iloc[0]); from dateutil.easter import easter as E
    o = [str(d.entity.tolist())]
    for y in range(2019, 2027):
        x = s[str(y)]; r = x.rank(method="min").astype(int); e = pd.Timestamp(E(y)); c = pd.Timestamp(y, 12, 25)
        nb = q(f"SELECT CAST(ts_utc AS STRING) t, COUNT(*) n FROM {{eia930_daily_demand}} WHERE ts_utc IN ('{y}-04-01','{e.date()}') GROUP BY t").values.tolist()
        o.append(f"{y} days {len(x)} easter {e.date()} rank {r.get(e)} {x.get(e)} xmas rank {r.get(c)} {x.get(c)} lowest {[(i.date().isoformat(), i.day_name()[:3], round(v)) for i, v in x.nsmallest(5).items()]} areas {nb}")
    return "\n".join(o)
def china():
    "item 145: China's added generation"
    c = ser("eia_world_electricity_annual", "eia_intl:CHN:2", "generation") / 1e6; u = ser("eia_world_electricity_annual", "eia_intl:USA:2", "generation") / 1e6
    return f"China {c['2012':].round(0).to_dict()}\nUS {u['2012':].round(0).to_dict()}\nadded {c['2024'].iloc[0]-c['2014'].iloc[0]:.0f} US2024 {u['2024'].iloc[0]:.0f}; Chinas 9 yr {c['2024'].iloc[0]-c['2015'].iloc[0]:.0f}"
def c30():
    "item 140: data centres against power construction, private"
    k = {n: ser("census_c30_construction_monthly", f"census_c30:private:{n}", "value_put_in_place") / 1e9 for n in ("data_center", "electric", "power_inc_gas_and_oil", "office")}
    p = q("SELECT DISTINCT entity FROM {census_c30_construction_monthly} WHERE (entity LIKE '%data%' OR entity LIKE '%power%' OR entity LIKE '%electric%')").entity.tolist()
    o = [str(p)]
    for y in range(2014, 2027):
        a = {n: s[(s.index.year == y) & (s.index.month <= 8)] for n, s in k.items()}
        o.append(f"{y} n {len(a['data_center'])} dc {a['data_center'].sum():.1f} electric {a['electric'].sum():.1f} ratio {a['data_center'].sum()/a['electric'].sum():.3f} vs power incl gas {a['data_center'].sum()/a['power_inc_gas_and_oil'].sum():.3f}")
    return "\n".join(o)
run([lng, spr, easter, china, c30])
