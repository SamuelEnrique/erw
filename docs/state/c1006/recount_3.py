from lib import *
def coal():
    "item 31: coal closures in 2026, by every 860M file held"
    o = []
    for t in [x for x in open(ROOT / "runs/c1006/tables_org_next.txt").read().split() if x.startswith("eia860m_retired")]:
        r = q(f"SELECT vintage, technology_group g, COUNT(*) n, SUM(capacity_mw) mw, MAX(CAST(retirement_date AS STRING)) last FROM {{{t}}} WHERE CAST(retirement_date AS STRING)>='2026' GROUP BY 1,2")
        o.append(t + "\n" + r.to_string())
    a = q("SELECT SUBSTR(CAST(planned_retirement_date AS STRING),1,7) m, technology_group g, technology, COUNT(*) n, SUM(capacity_mw) mw, MAX(vintage) v FROM {eia860m_operating_generators} WHERE CAST(planned_retirement_date AS STRING) <'2027-01-02' GROUP BY 1,2,3 ORDER BY 1")
    o.append(a.to_string())
    x = q("SELECT technology_group g, COUNT(*) n, SUM(capacity_mw) mw FROM {eia860m_operating_generators} GROUP BY 1 ORDER BY 3 DESC"); o.append(x.to_string())
    y = q("SELECT EXTRACT(YEAR FROM retirement_date) y, COUNT(*) n, SUM(capacity_mw) mw FROM {eia860m_retired_generators_all} WHERE LOWER(energy_source_label) LIKE '%coal%' OR LOWER(technology_group) LIKE '%coal%' OR LOWER(technology) LIKE '%coal%' GROUP BY 1 ORDER BY 1 DESC LIMIT 14"); o.append(y.to_string())
    return "\n".join(o)
def pub():
    "item 140: is the 102.9 private electric plus public power?"
    k = {n: ser("census_c30_construction_monthly", f"census_c30:{n}", "value_put_in_place") / 1e9 for n in ("public:power", "private:electric", "private:data_center")}
    return "\n".join(f"{y} " + str({n: round(s[(s.index.year == y) & (s.index.month <= 8)].sum(), 1) for n, s in k.items()}) for y in (2019, 2025, 2026))
def outage():
    "item 6: without Puerto Rico"
    d = q("SELECT entity, x_state st, variable, EXTRACT(YEAR FROM ts_utc) y, value v FROM {eia861_utility_reliability} WHERE variable IN ('ieee_saidi_with_med','ieee_saidi_without_med','ieee_customers') AND x_state!='PR'")
    w = d.pivot_table(index=["entity", "st", "y"], columns="variable", values="v").reset_index(); o = []
    for y in range(2015, 2026):
        r = []
        for k in ("ieee_saidi_with_med", "ieee_saidi_without_med"):
            z = w[w.y == y].dropna(subset=[k, "ieee_customers"]); r.append(round((z[k] * z.ieee_customers).sum() / z.ieee_customers.sum() / 60, 2))
        o.append((y, *r, round(z.ieee_customers.sum() / 1e6)))
    return str(o)
def batt():
    "item 34: 7 to 8 pm Pacific, batteries against gas, by day"
    f = "SELECT CAST(ts_utc AS STRING) t, variable, value v FROM {%s} WHERE variable IN ('batteries_mw','natural_gas_mw','imports_mw') AND EXTRACT(HOUR FROM ts_utc) IN (2,3) AND ts_utc>='2024-12-31'"
    d = pd.concat([q(f % "caiso_fuel_supply"), q(f % "caiso_fuel_supply_history")]); d["t"] = pd.to_datetime(d.t.str[:19], utc=True); du = d.duplicated(["t", "variable"]).sum(); d = d.drop_duplicates(["t", "variable"])
    d["l"] = d.t.dt.tz_convert("America/Los_Angeles"); d = d[d.l.dt.hour == 19]; w = d.pivot(index="l", columns="variable", values="v").dropna(); o = [f"dups {du}"]
    for y in (2025, 2026):
        x = w[(w.index.year == y) & (w.index.strftime("%m-%d") <= "12-10")]; b = x.batteries_mw > x.natural_gas_mw
        o.append(f"{y} days {len(x)} won {b.sum()} ({b.mean():.1%}) batt {x.batteries_mw.mean():.0f} gas {x.natural_gas_mw.mean():.0f} imports {x.imports_mw.mean():.0f} last {x.index[-1].date()} same value next day {(x.batteries_mw.diff()==0).sum()} zero {(x.batteries_mw==0).sum()} by month {b.groupby(b.index.month).agg(['sum','count']).values.tolist()}")
    return "\n".join(o)
def quakes():
    "item 67: earthquakes of 2.5 and over"
    d = q("SELECT x_place_state s, EXTRACT(YEAR FROM event_date) y, COUNT(*) n, COUNT(DISTINCT event_id) u, COUNTIF(x_magnitude>=3) m3, COUNTIF(event_type!='earthquake') other, MAX(CAST(event_date AS STRING)) last, MIN(x_magnitude) mn FROM {usgs_comcat_earthquakes_south_central} WHERE x_magnitude>=2.5 AND x_place_state IN ('Oklahoma','Texas','New Mexico') GROUP BY 1,2 ORDER BY 1,2")
    return d[d.y >= 2010].to_string()
def ireland():
    "item 65"
    t = [x for x in open(ROOT / "runs/c1006/tables_org_next.txt").read().split() if x.startswith("eurostat_elec")]
    d = q("SELECT geo, value v FROM {eurostat_data_centre_electricity_annual} WHERE EXTRACT(YEAR FROM ts_utc)=2024")
    return str(t) + str(len(d)) + str((d.v > 0).sum())
def host():
    "item 158: hosting firms against power companies, revenue"
    d = q("SELECT entity, variable, EXTRACT(YEAR FROM ts_utc) y, SUM(value)/1e9 v, COUNT(*) n FROM {census_qss_utilities_hosting_quarterly} WHERE entity IN ('census_qss:518','census_qss:2211') AND variable='total_revenue' GROUP BY 1,2,3 ORDER BY 3,1")
    return d.pivot(index="y", columns="entity", values=["v", "n"]).round(1).to_string()
def oil():
    "item 72: years of oil left"
    r = ser("eia_crude_reserves_annual", "eia_crude_reserves:R01:NUS"); p = ser("eia_crude_reserves_annual", "eia_crude_reserves:R10:NUS"); x = r / p
    return f"{len(r)} {len(p)} 1977 {x.iloc[0]:.1f} 2021 {x.iloc[-1]:.1f} min {x.idxmin().year} {x.min():.1f} max {x.idxmax().year} {x.max():.1f}; reserves {r.iloc[0]} {r.iloc[-1]}; pumped 78-21 {p['1978':].sum()/1e6:.1f}bn = {p['1978':].sum()/r.iloc[0]:.2f}x; pumped p2021 {p.iloc[-1]} missing years {set(range(1977,2022))-set(r.index.year)}"
run([coal, pub, outage, batt, quakes, ireland, host, oil])
