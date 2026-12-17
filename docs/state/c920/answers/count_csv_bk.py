"""Chain 920, Part BK, route 2: the headline figures of q1201 to q1220 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBK.json).

Written from questions_bk.md and the tables' shapes (runs/c920/explore_bk1.out to explore_bk5.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1201: Eurostat's electricity balance, households' final consumption; the table holds no 2025 for it, so 2024 stands for the
  newest year (answered in part); the EU is EU27_2020; each of the 27 countries, 2024 against 2021.
- q1202: CBECS 2018 holds buildings, not floor space, by their main heating source (answered in part); beside it the major
  fuels those buildings used.
- q1203: EIA-923's monthly fuel consumed, natural gas (fuel code NG), every plant, 2025; a month's total and its daily mean.
- q1204: DUKES 5.3, all generating companies, "other renewables" (the plant fuels: wood and other bioenergy; wind, solar and
  hydro are apart), MWh from the sheet's Mtoe; its share of all fuel used.
- q1205: DUKES 5.7 holds no batteries, so the batteries are refused by name; the de-rated total and its parts beside it.
- q1206: EIA's energy CO2 by state, transport (TC) against electric power (EC), all fuels (TO); the 50 states and DC.
- q1207: EPA's GHGRP, power plants' (subpart D) non-biogenic CO2; a plant is a GHGRP facility; 1,000,000 tonnes or more.
- q1208: EIA-923 Schedule 2, coal receipts in short tons, 2025, by the mine's state.
- q1209: Eurostat's gross electricity production, solid fossil fuels (C0000X0350-0370: hard coal, lignite and their
  products), the 27 countries and EU27_2020, 2024 against 2014.
- q1210: Berkeley Lab's 2025 capacity factors by plant, placed in a state by the plant's code in EIA-923's monthly file; each
  state's median, states with ten plants or more (answered from two tables).
- q1211: County Business Patterns, NAICS 518210, the states and DC summed; people a business is employment over
  establishments.
- q1212: MECS 2022, all manufacturing: net electricity's share of fuel consumed (TBtu, as EIA counts, some byproducts twice);
  each three-digit industry's net demand for electricity.
- q1213: EIA's interstate receipts (MIR, each state's total from other states, Z0S); gas passing through a state counts.
- q1214: USGS MCS 2026: world lithium mine production is held for 2024 and 2025 only, so 2021 is refused by name.
- q1215: WAPA's energy sold, all projects, by federal fiscal year (October to September); the first held is FY 2008.
- q1216: Statistics Austria's electricity balance: hydropower's transformation output (public plants and autoproducers) over
  all transformation output; pumped storage is not split out.
- q1217: STATEC: gross generation (L01); by plant type, net (SL03 to SL07); hydro includes Vianden's pumped storage, whose
  pumping (SSSL01) is given beside.
- q1218: Statbel's gross production, solar photovoltaic over the total, 2018 to 2025.
- q1219: ASUB's sales on Aland, all distributors (aland total), 1980 to 2025.
- q1220: EDF SEI, each island grid: renewables (bioenergy, hydro, solar, wind, geothermal) over its supply (Corsica's
  includes its links), 2018 and 2024.
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bk_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")
EU27 = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
        "PL", "PT", "RO", "SE", "SI", "SK")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def days(ym):
    return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]


def ytd(monthly, last_mm, years=None):
    """monthly: {ym: value}; the sum over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks) and (years is None or y in years):
            out[y] = sum(monthly[k] for k in ks)
    return out


def ytd_rate(monthly, last_mm):
    """monthly rates {ym: per day}; the day-weighted mean over months 01..last_mm of each year that holds all of them."""
    out = {}
    for y in sorted({k[:4] for k in monthly}):
        ks = [f"{y}-{m:02d}" for m in range(1, int(last_mm) + 1)]
        if all(k in monthly for k in ks):
            out[y] = sum(monthly[k] * days(k) for k in ks) / sum(days(k) for k in ks)
    return out


def ranks(d, y, high=True):
    """the rank of year y in d, 1 the highest (or the lowest), and the year holding rank 1."""
    order = sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))
    return order.index(y) + 1, order[0]


def series_years(q, d, key):
    for y in sorted(d):
        put(q, f"{key}_{y}", d[y])
    put(q, "first_year", min(d)); put(q, "years", len(d))


import datetime


def flt(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def top(d, high=True):
    return sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))[0]


def order(d, high=True):
    return sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))


# ---------------- BK1. Winter, heat and the home
def q1201():
    h = collections.defaultdict(dict)
    for r in rows("eurostat_electricity_consumption_annual"):
        if r["variable"] == "households":
            h[r["x_geo_code"]][r["ts_utc"][:4]] = float(r["value"])
    eu = h["EU27_2020"]
    for y in ("2019", "2021", "2022", "2023", "2024"):
        put("q1201", f"eu_households_{y}", eu[y])
    put("q1201", "eu_change_pct", pct(eu["2024"], eu["2021"])); put("q1201", "newest_year", max(eu)); put("q1201", "held_2025", "2025" in eu)
    ch = {g: pct(h[g]["2024"], h[g]["2021"]) for g in EU27 if "2024" in h.get(g, {}) and "2021" in h.get(g, {}) and h[g]["2021"] > 0}
    o = order(ch, False)
    for i, g in enumerate(o[:3]):
        put("q1201", f"fall{i + 1}", g); put("q1201", f"fall{i + 1}_pct", ch[g])
    put("q1201", "rise_top", o[-1]); put("q1201", "rise_top_pct", ch[o[-1]]); put("q1201", "countries", len(ch)); put("q1201", "countries_fell", sum(1 for v in ch.values() if v < 0))


def q1202():
    b = {}; c = {}
    for r in rows("eia_cbecs_commercial_buildings"):
        if r["entity"].startswith("cbecs:primary_space_heating_energy_source_"):
            k = r["entity"][len("cbecs:primary_space_heating_energy_source_"):]
            if r["variable"] == "buildings":
                b[k] = float(r["value"])
            elif r["variable"] == "consumption_sum_major_fuels":
                c[k] = float(r["value"])
        elif r["entity"] == "cbecs:all" and r["variable"] == "buildings":
            put("q1202", "buildings_all", float(r["value"]))
    for k in sorted(b):
        put("q1202", f"buildings_{k}", b[k]); put("q1202", f"buildings_share_{k}", 100 * b[k] / R2["q1202"]["buildings_all"])
    for k in sorted(c):
        put("q1202", f"energy_tbtu_{k}", c[k])
    put("q1202", "heated_buildings", sum(b.values())); put("q1202", "gas_over_elec", b["natural_gas"] / b["electricity"])
    put("q1202", "energy_share_gas_heated", 100 * c["natural_gas"] / sum(c.values()))


def q1203():
    g = collections.Counter(); e = collections.Counter()
    for r in rows("eia923_plant_fuel_monthly"):
        if r["variable"] in ("fuel_consumed", "fuel_consumed_electric") and r["entity"].split(":")[3] == "NG":
            (g if r["variable"] == "fuel_consumed" else e)[r["ts_utc"][:7]] += float(r["value"])
    for m in sorted(g):
        put("q1203", f"tbtu_{m}", g[m]); put("q1203", f"tbtu_electric_{m}", e[m]); put("q1203", f"tbtu_per_day_{m}", g[m] / days(m))
    pd_ = {m: g[m] / days(m) for m in g}
    put("q1203", "top_month", top(g)); put("q1203", "low_month", top(g, False)); put("q1203", "top_over_low_pct", pct(g[top(g)], g[top(g, False)]))
    put("q1203", "top_day_month", top(pd_)); put("q1203", "low_day_month", top(pd_, False)); put("q1203", "top_over_low_day_pct", pct(pd_[top(pd_)], pd_[top(pd_, False)]))
    put("q1203", "year_tbtu", sum(g.values())); put("q1203", "december_tbtu", g["2025-12"]); put("q1203", "months", len(g))


def q1204():
    v = collections.defaultdict(dict)
    for r in rows("desnz_uk_fuel_used_generation_annual"):
        if r["entity"].startswith("desnz_fuel:all:"):
            v[r["entity"].split(":")[2]][r["ts_utc"][:4]] = float(r["value"])
    o, t = v["other_renewables"], v["total"]
    for y in sorted(o):
        put("q1204", f"other_renewables_mwh_{y}", o[y]); put("q1204", f"other_renewables_share_{y}", 100 * o[y] / t[y])
    put("q1204", "change_pct", pct(o["2025"], o["2010"])); put("q1204", "max_year", top(o)); put("q1204", "coal_2025", v["coal"]["2025"])
    put("q1204", "gas_2025", v["gas"]["2025"]); put("q1204", "other_renewables_over_coal_2025", o["2025"] / v["coal"]["2025"] if v["coal"]["2025"] else -1)


def q1205():
    v = collections.defaultdict(dict)
    for r in rows("desnz_uk_derated_capacity_annual"):
        if r["entity"].startswith("desnz_cap:all:") and r["variable"] == "derated_capacity":
            v[r["entity"].split(":")[2]][r["ts_utc"][:4]] = float(r["value"])
    put("q1205", "battery_item_held", any("batter" in k for k in v))
    for k in ("total", "pumped_hydro", "solar", "offshore_wind", "onshore_wind", "ccgt_stations", "nuclear_stations"):
        if k in v:
            put("q1205", f"{k}_2020", v[k]["2020"]); put("q1205", f"{k}_2025", v[k]["2025"])
    put("q1205", "total_change_pct", pct(v["total"]["2025"], v["total"]["2020"]))


# ---------------- BK2. Plants, fuel and emissions
def q1206():
    v = {}
    for r in rows("eia_co2_state_annual"):
        p = r["entity"].split(":")
        if p[2] in ("TC", "EC") and p[3] == "TO" and r["ts_utc"][:4] in ("2005", "2022"):
            v[(p[1], p[2], r["ts_utc"][:4])] = float(r["value"])
    states = sorted({s for s, _, _ in v if s != "US"})
    for y in ("2005", "2022"):
        n = [s for s in states if (s, "TC", y) in v and (s, "EC", y) in v and v[(s, "TC", y)] > v[(s, "EC", y)]]
        put("q1206", f"states_transport_above_{y}", len(n)); put("q1206", f"states_held_{y}", sum(1 for s in states if (s, "TC", y) in v and (s, "EC", y) in v))
        put("q1206", f"us_transport_{y}", v[("US", "TC", y)]); put("q1206", f"us_electric_{y}", v[("US", "EC", y)])
    put("q1206", "us_transport_above_2022", v[("US", "TC", "2022")] > v[("US", "EC", "2022")])
    put("q1206", "us_transport_above_2005", v[("US", "TC", "2005")] > v[("US", "EC", "2005")])
    sw = [s for s in states if v.get((s, "TC", "2022"), 0) > v.get((s, "EC", "2022"), 0) and v.get((s, "TC", "2005"), 0) <= v.get((s, "EC", "2005"), 0)]
    put("q1206", "switched", len(sw))


def q1207():
    c = collections.defaultdict(float); nm = {}
    for r in rows("epa_ghgrp_power_co2"):
        if r["variable"] == "co2_non_biogenic":
            c[(r["entity"], r["ts_utc"][:4])] += float(r["value"])
    for y in [str(x) for x in range(2010, 2024)]:
        ys = [v for (e, yy), v in c.items() if yy == y]
        big = [v for v in ys if v >= 1e6]
        put("q1207", f"plants_1mt_{y}", len(big)); put("q1207", f"reporters_{y}", len(ys)); put("q1207", f"co2_1mt_{y}", sum(big)); put("q1207", f"co2_all_{y}", sum(ys))
    a, b = R2["q1207"]["plants_1mt_2023"], R2["q1207"]["plants_1mt_2010"]
    put("q1207", "change_pct", pct(a, b)); put("q1207", "share_co2_1mt_2023", 100 * R2["q1207"]["co2_1mt_2023"] / R2["q1207"]["co2_all_2023"])


def q1208():
    t = 0.0; wy = 0.0; st = collections.Counter(); n = 0
    for r in rows("eia923_fuel_receipts"):
        if r["x_fuel_group"] == "Coal" and r["x_quantity_unit"] == "short_ton":
            q = float(r["x_quantity"]); t += q; n += 1
            st[r["x_coalmine_state"] or "(none)"] += q
            if r["x_coalmine_state"] == "WY":
                wy += q
    put("q1208", "coal_tons", t); put("q1208", "wy_tons", wy); put("q1208", "wy_share", 100 * wy / t); put("q1208", "receipts", n)
    for i, k in enumerate(order(st)[:5]):
        put("q1208", f"state{i + 1}", k); put("q1208", f"state{i + 1}_tons", st[k])


def q1209():
    c = collections.defaultdict(dict); tot = collections.defaultdict(dict)
    for r in rows("eurostat_electricity_production_annual"):
        if r["x_siec"] == "C0000X0350-0370":
            c[r["x_geo_code"]][r["ts_utc"][:4]] = float(r["value"])
        elif r["x_siec"] == "TOTAL":
            tot[r["x_geo_code"]][r["ts_utc"][:4]] = float(r["value"])
    v24 = {g: c[g]["2024"] for g in EU27 if "2024" in c.get(g, {})}
    o = order(v24)
    for i, g in enumerate(o[:5]):
        put("q1209", f"rank{i + 1}", g); put("q1209", f"rank{i + 1}_mwh_2024", v24[g]); put("q1209", f"rank{i + 1}_mwh_2014", c[g]["2014"])
        put("q1209", f"rank{i + 1}_share_2024", 100 * v24[g] / tot[g]["2024"]); put("q1209", f"rank{i + 1}_change_pct", pct(v24[g], c[g]["2014"]))
    eu = c["EU27_2020"]
    put("q1209", "eu_2024", eu["2024"]); put("q1209", "eu_2014", eu["2014"]); put("q1209", "eu_change_pct", pct(eu["2024"], eu["2014"]))
    put("q1209", "eu_share_2024", 100 * eu["2024"] / tot["EU27_2020"]["2024"]); put("q1209", "eu_share_2014", 100 * eu["2014"] / tot["EU27_2020"]["2014"])
    put("q1209", "top_share_of_eu_2024", 100 * v24[o[0]] / eu["2024"]); put("q1209", "countries_zero_2024", sum(1 for v in v24.values() if v == 0))


def q1210():
    cf = {}
    for r in rows("lbnl_wind_capacity_factors"):
        cf[r["entity"].split(":")[1]] = float(r["value"])
    st = {}
    for r in rows("eia923_plant_fuel_monthly"):
        p = r["entity"].split(":")[1]
        if p in cf and p not in st:
            st[p] = r["geo"][3:]
    by = collections.defaultdict(list)
    for p, v in cf.items():
        if p in st:
            by[st[p]].append(v)
    med = {s: statistics.median(v) for s, v in by.items() if len(v) >= 10}
    o = order(med)
    for i, s in enumerate(o[:5]):
        put("q1210", f"rank{i + 1}", s); put("q1210", f"rank{i + 1}_median", med[s]); put("q1210", f"rank{i + 1}_plants", len(by[s]))
    put("q1210", "lowest", o[-1]); put("q1210", "lowest_median", med[o[-1]]); put("q1210", "states_10", len(med))
    put("q1210", "plants", len(cf)); put("q1210", "plants_placed", sum(1 for p in cf if p in st)); put("q1210", "us_median", statistics.median(cf.values()))


# ---------------- BK3. Data, factories and federal power
def q1211():
    s = collections.defaultdict(float)
    for r in rows("census_cbp_hosting_annual"):
        s[(r["variable"], r["ts_utc"][:4])] += float(r["value"])
    for y in [str(x) for x in range(2012, 2024)]:
        put("q1211", f"establishments_{y}", s[("establishments", y)]); put("q1211", f"employment_{y}", s[("employment", y)])
        put("q1211", f"per_establishment_{y}", s[("employment", y)] / s[("establishments", y)])
        put("q1211", f"payroll_per_employee_{y}", s[("annual_payroll", y)] / s[("employment", y)])
    put("q1211", "establishments_change_pct", pct(s[("establishments", "2023")], s[("establishments", "2012")]))
    put("q1211", "employment_change_pct", pct(s[("employment", "2023")], s[("employment", "2012")]))


def q1212():
    v = {}; nm = {}
    for r in rows("eia_mecs_manufacturing"):
        if r["entity"].startswith("mecs:us_"):
            v[(r["entity"][8:], r["variable"])] = float(r["value"]); nm[r["entity"][8:]] = r["node"]
    put("q1212", "fuel_total_tbtu", v[("total", "fuel_total")]); put("q1212", "net_electricity_tbtu", v[("total", "fuel_net_electricity")])
    put("q1212", "electricity_share", 100 * v[("total", "fuel_net_electricity")] / v[("total", "fuel_total")])
    put("q1212", "natural_gas_share", 100 * v[("total", "fuel_natural_gas")] / v[("total", "fuel_total")])
    put("q1212", "elec_net_demand_total", v[("total", "elec_net_demand")])
    three = {k: x for (k, var), x in v.items() if var == "elec_net_demand" and len(k) == 3 and k.isdigit()}
    o = order(three)
    for i, k in enumerate(o[:5]):
        put("q1212", f"rank{i + 1}", nm[k]); put("q1212", f"rank{i + 1}_mwh", three[k]); put("q1212", f"rank{i + 1}_share", 100 * three[k] / v[("total", "elec_net_demand")])
    put("q1212", "industries_3digit", len(three)); put("q1212", "sum_3digit_over_total", sum(three.values()) / v[("total", "elec_net_demand")])


def q1213():
    rc = collections.defaultdict(dict)
    for r in rows("eia_gas_interstate_annual"):
        e = r["entity"]
        if e.startswith("eia_gas_interstate:MIR:S") and e.endswith("-Z0S"):
            rc[e.split(":")[2][1:3]][r["ts_utc"][:4]] = float(r["value"])
    v24 = {s: x["2024"] for s, x in rc.items() if "2024" in x}
    o = order(v24)
    for i, s in enumerate(o[:5]):
        put("q1213", f"rank{i + 1}", s); put("q1213", f"rank{i + 1}_mmcf_2024", v24[s]); put("q1213", f"rank{i + 1}_mmcf_2014", rc[s].get("2014", -1))
    v14 = {s: x["2014"] for s, x in rc.items() if "2014" in x}
    put("q1213", "top_2014", top(v14)); put("q1213", "top_2014_mmcf", v14[top(v14)]); put("q1213", "states_2024", len(v24))
    put("q1213", "top_change_pct", pct(v24[o[0]], rc[o[0]]["2014"]))


def q1214():
    p = collections.defaultdict(dict)
    for r in rows("usgs_mcs_critical_minerals"):
        if r["entity"].startswith("usgs_mcs:lithium:") and r["variable"] == "production":
            p[r["entity"].split(":")[2]][r["ts_utc"][:4]] = float(r["value"])
    w = p["world_total"]
    put("q1214", "world_2025", w["2025"]); put("q1214", "world_2024", w["2024"]); put("q1214", "world_change_pct", pct(w["2025"], w["2024"]))
    put("q1214", "years_held", ";".join(sorted(w))); put("q1214", "held_2021", "2021" in w)
    c25 = {k: x["2025"] for k, x in p.items() if k != "world_total" and "2025" in x}
    o = order(c25)
    for i, k in enumerate(o[:4]):
        put("q1214", f"rank{i + 1}", k); put("q1214", f"rank{i + 1}_t_2025", c25[k]); put("q1214", f"rank{i + 1}_t_2024", p[k].get("2024", -1))
    put("q1214", "top_share_2025", 100 * c25[o[0]] / w["2025"]); put("q1214", "mali_2024", p["mali"]["2024"]); put("q1214", "mali_2025", p["mali"]["2025"])


def q1215():
    e = {}
    for r in rows("wapa_energy_sales_annual"):
        if r["entity"] == "wapa_proj:wapa_total" and r["variable"] == "energy_sold":
            e[str(int(r["ts_utc"][:4]) + 1)] = float(r["value"])
    for y in sorted(e):
        put("q1215", f"mwh_fy{y}", e[y])
    put("q1215", "first_fy", min(e)); put("q1215", "last_fy", max(e)); put("q1215", "change_pct", pct(e[max(e)], e[min(e)]))
    put("q1215", "min_fy", top(e, False)); put("q1215", "max_fy", top(e))


# ---------------- BK4. Abroad
def q1216():
    h = collections.defaultdict(float); t = {}
    for r in rows("statat_austria_electricity_annual"):
        if r["variable"] == "transformation_output" and r["entity"].endswith(":hydropower"):
            h[r["ts_utc"][:4]] += float(r["value"])
        elif r["entity"] == "statat_ele:at" and r["variable"] == "transformation_output":
            t[r["ts_utc"][:4]] = float(r["value"])
    sh = {y: 100 * h[y] / t[y] for y in t if y in h}
    for y in sorted(sh):
        put("q1216", f"hydro_share_{y}", sh[y]); put("q1216", f"hydro_mwh_{y}", h[y])
    put("q1216", "total_2024", t["2024"]); put("q1216", "total_1970", t["1970"]); put("q1216", "share_min_year", top(sh, False)); put("q1216", "share_max_year", top(sh))
    put("q1216", "hydro_change_pct", pct(h["2024"], h["1970"]))


def q1217():
    v = collections.defaultdict(dict)
    for r in rows("statec_lu_electricity_generation_annual"):
        v[r["entity"].split(":")[2]][r["ts_utc"][:4]] = float(r["value"])
    g = v["l01"]
    put("q1217", "gross_2024", g["2024"]); put("q1217", "gross_max_year", top(g)); put("q1217", "gross_max", g[top(g)]); put("q1217", "gross_vs_max_pct", pct(g["2024"], g[top(g)]))
    for k, nm in (("sl03", "hydro"), ("sl04", "wind"), ("sl05", "solar"), ("sl06", "thermal"), ("sl07", "chp"), ("sssl01", "pumping"), ("l02", "net")):
        if "2024" in v.get(k, {}):
            put("q1217", f"{nm}_2024", v[k]["2024"])
    net = v["l02"]
    put("q1217", "net_max_year", top(net)); put("q1217", "net_max", net[top(net)])


def q1218():
    v = collections.defaultdict(dict)
    for r in rows("statbel_be_electricity_production_annual"):
        v[r["entity"].split(":", 2)[2]][r["ts_utc"][:4]] = float(r["value"])
    s, t = v["renewables_and_biofuels:solar_photovoltaic"], v["total"]
    for y in sorted(s):
        put("q1218", f"solar_mwh_{y}", s[y]); put("q1218", f"solar_share_{y}", 100 * s[y] / t[y]); put("q1218", f"total_mwh_{y}", t[y])
    put("q1218", "solar_change_pct", pct(s["2025"], s["2018"])); put("q1218", "nuclear_share_2025", 100 * v["nuclear_energy:nuclear_energy"]["2025"] / t["2025"])
    w = {y: v["renewables_and_biofuels:wind_offshore"].get(y, 0) + v["renewables_and_biofuels:wind_onshore"].get(y, 0) for y in t} if "renewables_and_biofuels:wind_onshore" in v else {}
    if w:
        put("q1218", "wind_share_2025", 100 * w["2025"] / t["2025"])


def q1219():
    s = {}
    for r in rows("asub_aland_electricity_sales_annual"):
        if r["entity"] == "asub:ax:aland:total":
            s[r["ts_utc"][:4]] = float(r["value"])
    put("q1219", "sales_2025", s["2025"]); put("q1219", "sales_1980", s["1980"]); put("q1219", "change_pct", pct(s["2025"], s["1980"]))
    put("q1219", "max_year", top(s)); put("q1219", "max", s[top(s)]); put("q1219", "years", len(s)); put("q1219", "vs_max_pct", pct(s["2025"], s[top(s)]))


def q1220():
    v = collections.defaultdict(dict)
    for r in rows("edf_sei_islands_electricity_annual"):
        p = r["entity"].split(":")
        v[(p[1], p[2])][r["ts_utc"][:4]] = float(r["value"])
    REN = ("bioenergy", "hydro", "solar", "wind", "geothermal")
    terr = sorted({t for t, _ in v})
    sh = {}
    for t in terr:
        for y in ("2018", "2024"):
            if y in v.get((t, "total"), {}):
                ren = sum(v[(t, k)].get(y, 0) for k in REN if (t, k) in v)
                sh[(t, y)] = 100 * ren / v[(t, "total")][y]
                put("q1220", f"ren_share_{t}_{y}", sh[(t, y)])
    s24 = {t: sh[(t, "2024")] for t in terr if (t, "2024") in sh}
    o = order(s24)
    put("q1220", "top", o[0]); put("q1220", "top_2024", s24[o[0]]); put("q1220", "top_2018", sh.get((o[0], "2018"), -1)); put("q1220", "lowest", o[-1])
    put("q1220", "territories", len(s24))
    ch = {t: s24[t] - sh[(t, "2018")] for t in s24 if (t, "2018") in sh}
    put("q1220", "most_gain", top(ch)); put("q1220", "most_gain_pts", ch[top(ch)])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1201, 1221)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBK.json")
    r1 = {a_["id"]: a_ for a_ in json.load(open(p, encoding="utf-8"))["answers"]} if os.path.exists(p) else {}
    out = []; bad = 0; n_ = 0
    for q in sorted(R2, key=lambda z: int(z[1:])):
        for k, v in sorted(R2[q].items()):
            e_ = r1.get(q, {}).get("figures", {}).get(k)
            n_ += 1
            if isinstance(v, (str, bool)):
                ok_ = e_ == v
            else:
                ok_ = e_ is not None and not isinstance(e_, (str, bool)) and abs(float(e_) - v) <= 1e-6 * max(1.0, abs(v))
            bad += not ok_
            out.append(f"{q} {k}: route 2 {v!r}  route 1 {e_!r}  {'equal' if ok_ else 'DIFFERS'}")
    out.append(f"{n_} figures recounted, {bad} differ")
    open(os.path.join(HERE, "count_check_bk.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
