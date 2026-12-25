from lib import *
def cents():
    "item 140: exact ratio"
    k = {n: ser("census_c30_construction_monthly", f"census_c30:{n}", "value_put_in_place") for n in ("public:power", "private:electric", "private:data_center")}
    f = lambda n, y: k[n][(k[n].index.year == y) & (k[n].index.month <= 8)].sum()
    return str({y: round(f("private:data_center", y) / (f("public:power", y) + f("private:electric", y)) * 100, 2) for y in (2014, 2019, 2024, 2025, 2026)})
def plans():
    "item 62: the list's month, and the sums"
    d = q("SELECT vintage, eia_status st, eia_status_label l, SUM(capacity_mw)/1000 gw, COUNT(DISTINCT entity_id) u, COUNT(*) n FROM {eia860m_planned_generators} WHERE technology_group='natural_gas' AND EXTRACT(YEAR FROM planned_operation_date) BETWEEN 2027 AND 2030 GROUP BY 1,2,3"); return d.to_string() + f"\ntotal {d.gw.sum():.1f} building {d[d.l.str.contains('nder construction, |complete, but')].gw.sum():.1f} not applied {d[d.l.str.contains('not initiated')].gw.sum():.1f}"
def spot():
    "item 154: both prices, 1 March to 22 December, both years, and whole years to 22 December"
    o = []
    for x in ("eia:henry_hub", "eia:brent"):
        j = pd.concat([ser("eia_fuel_spot_prices", x), live("eia_fuel_spot_prices", x)]); j = j[~j.index.duplicated(keep="last")].sort_index()
        for a in ("03-01", "01-01"): p, r = j[f"2026-{a}":"2026-12-22"], j[f"2025-{a}":"2025-12-22"]; o.append(f"{x} from {a}: 2026 {p.mean():.2f} (n {len(p)}) 2025 {r.mean():.2f} (n {len(r)}) {(p.mean()/r.mean()-1)*100:.1f}%")
    return "\n".join(o)
run([cents, plans, spot])
