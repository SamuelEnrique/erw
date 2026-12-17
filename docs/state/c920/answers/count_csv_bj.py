"""Chain 920, Part BJ, route 2: the headline figures of q1181 to q1200 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBJ.json).

Written from questions_bj.md and the tables' shapes (runs/c920/explore_bj1.out to explore_bj4.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1181: NOAA's weighted hourly temperature of each grid's five airports; December's mean over its UTC hours held, 2019 to 2025;
  2025 against the mean of 2019 to 2024's Decembers; December 2026 only counted (it is not complete).
- q1182: eia_heat_rates_annual holds heat rates by fuel only; the prime movers' tested heat rates (EIA's Table 8.2) are in
  eia_power_costs_annual: gas turbines against combined cycle, natural gas, MMBtu a MWh.
- q1183: EIA's capacity factors: natural gas combined cycle against coal (all), 2015 to 2025.
- q1184: EIA's power plant operating expenses of the major investor-owned utilities (Table 8.4), USD a MWh, as paid (nominal):
  operation plus maintenance, fuel apart.
- q1185: DUKES 5.16, the UK's pumped storage, out of storage against into it, MWh, 1996 to 2025.
- q1186: EIA-861's residential meters: AMI (smart), AMR (automated reading) and standard meters (neither; EIA renamed the
  heading in 2020), summed over the utilities; standard meters are those read by hand.
- q1187: EIA-861's efficiency programs, every sector: the year's incremental savings (MWh) and the programs' lifetime savings;
  the year's cost is customer incentives plus other costs (USD as paid).
- q1188: the Census Bureau's permits, housing units by structure type, the states and DC summed.
- q1189: EIA-861's delivery-only companies are Texas's wires companies only; homes they deliver to buy from retail providers.
  Other states' homes buying from another company are not in this table, so the national part is refused by name.
- q1190: the CEC's total system power by fuel (in-state and imports), MWh, 2009 to 2025.
- q1191: EIA's quarterly uranium report: production is held from the second quarter of 2025 only, so the first halves of
  2015 to 2025 are refused by name; facilities producing at each year's end from 2000.
- q1192: EIA's US gas processed (MMcf) and liquids extracted (thousand barrels); barrels a million cubic feet. Both are held
  to 2024 (2025 holds the extraction loss only), so the newest year is 2024, answered in part.
- q1193: EIA's US coal production by mine type: surface, underground and refuse recovery (all ranks).
- q1194: refused by name: Berkeley Lab's O&M cost points are not in the table (no project, no date).
- q1195: EIA's US pipeline and distribution use of natural gas (MMcf), 2001 to 2025; beside it the gas delivered to consumers, and
  (after round Y60's readers named the exports left out) the US dry production from EIA's supply and disposition table.
- q1196: the World Bank's access to electricity, % of people, each economy; no aggregates and no population are held, so
  the world's share is refused by name; counts of economies and each economy's gain in points.
- q1197: Eurostat's net solar photovoltaic capacity (RA420, net_capacity), the 27 EU countries and EU27_2020; additions are
  one year's capacity less the year before's.
- q1198: Statistics Mauritius: electricity sold and generated, 2017 to 2025.
- q1199: NCSI's table 11 holds distribution by governorate, not by customer, so homes against industry is refused by name;
  the total distributed, connections and production, 2023 to 2025.
- q1200: DUKES 5.13, the UK's imports over each interconnector, 2025; Norway against 2022.
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bj_cache.json"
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


# ---------------- BJ1. Winter and the plants
def q1181():
    s = collections.defaultdict(float); n = collections.Counter(); lo = {}
    for r in rows("noaa_grid_weather_hourly"):
        if r["variable"] != "temperature_f" or r["ts_utc"][5:7] != "12":
            continue
        g = r["entity"].split(":")[1]; y = r["ts_utc"][:4]; v = float(r["value"])
        s[(g, y)] += v; n[(g, y)] += 1
        if (g, y) not in lo or v < lo[(g, y)][0]:
            lo[(g, y)] = (v, r["ts_utc"])
    grids = sorted({g for g, _ in s})
    diff = {}
    for g in grids:
        m = {y: s[(g, y)] / n[(g, y)] for (gg, y) in s if gg == g and y <= "2025"}
        for y in sorted(m):
            put("q1181", f"dec_mean_{g}_{y}", m[y]); put("q1181", f"dec_hours_{g}_{y}", n[(g, y)])
        base = statistics.mean(m[y] for y in m if y < "2025")
        diff[g] = m["2025"] - base
        put("q1181", f"dec2025_minus_2019_2024_{g}", diff[g]); put("q1181", f"rank_cold_2025_{g}", ranks(m, "2025", False)[0])
        put("q1181", f"coldest_dec_{g}", ranks(m, "2025", False)[1])
        put("q1181", f"min_2025_{g}", lo[(g, "2025")][0]); put("q1181", f"min_2025_at_{g}", lo[(g, "2025")][1])
        if (g, "2026") in n:
            put("q1181", f"dec_hours_{g}_2026", n[(g, "2026")])
    put("q1181", "grids", len(grids)); put("q1181", "most_below", top(diff, False)); put("q1181", "most_above", top(diff))
    put("q1181", "grids_colder_than_usual", sum(1 for v in diff.values() if v < 0))


def q1182():
    t = collections.defaultdict(dict); op = {}
    for r in rows("eia_power_costs_annual"):
        if r["variable"] == "tested_heat_rate" and r["entity"].endswith(":natural_gas"):
            t[r["entity"].split(":")[2]][r["ts_utc"][:4]] = float(r["value"])
    for r in rows("eia_heat_rates_annual"):
        if r["entity"] == "eia_epa_heat_rate:natural_gas":
            op[r["ts_utc"][:4]] = float(r["value"])
    gt, cc = t["gas_turbine"], t["combined_cycle"]
    for y in sorted(gt):
        put("q1182", f"gt_{y}", gt[y]); put("q1182", f"cc_{y}", cc[y]); put("q1182", f"gt_over_cc_pct_{y}", pct(gt[y], cc[y]))
    for y in sorted(op):
        put("q1182", f"gas_operating_{y}", op[y])
    put("q1182", "gt_change_pct", pct(gt["2025"], gt["2015"])); put("q1182", "cc_change_pct", pct(cc["2025"], cc["2015"]))
    put("q1182", "ic_2025", t["internal_combustion"]["2025"]); put("q1182", "steam_2025", t["steam_generator"]["2025"])


def q1183():
    cf = collections.defaultdict(dict)
    for r in rows("eia_capacity_factors_annual"):
        if r["variable"] == "capacity_factor" and r["entity"] in ("eia_epa_cf:natural_gas:combined_cycle", "eia_epa_cf:coal:all"):
            cf[r["entity"].split(":")[1]][r["ts_utc"][:4]] = float(r["value"])
    gap = {}
    for y in sorted(cf["coal"]):
        gap[y] = cf["natural_gas"][y] - cf["coal"][y]
        put("q1183", f"cc_{y}", cf["natural_gas"][y]); put("q1183", f"coal_{y}", cf["coal"][y]); put("q1183", f"gap_{y}", gap[y])
    put("q1183", "gap_max_year", top(gap)); put("q1183", "gap_max", gap[top(gap)]); put("q1183", "years_cc_above", sum(1 for v in gap.values() if v > 0))
    put("q1183", "years", len(gap)); put("q1183", "coal_low_year", top(cf["coal"], False)); put("q1183", "cc_high_year", top(cf["natural_gas"]))


def q1184():
    e = collections.defaultdict(dict)
    for r in rows("eia_power_costs_annual"):
        if r["entity"].startswith("eia_epa:iou_plant_expense:"):
            e[(r["entity"].split(":")[2], r["variable"])][r["ts_utc"][:4]] = float(r["value"])
    for p in ("nuclear", "fossil_steam", "gas_turbine_and_small_scale", "hydro_electric"):
        om = {y: e[(p, "operation_expense")][y] + e[(p, "maintenance_expense")][y] for y in e[(p, "operation_expense")]}
        for y in sorted(om):
            put("q1184", f"om_{p}_{y}", om[y]); put("q1184", f"total_{p}_{y}", e[(p, "total_expense")][y])
            if (p, "fuel_expense") in e and y in e[(p, "fuel_expense")]:
                put("q1184", f"fuel_{p}_{y}", e[(p, "fuel_expense")][y])
        put("q1184", f"om_change_pct_{p}", pct(om["2025"], om["2015"]))
    put("q1184", "nuclear_om_over_gt_om_2025", (e[("nuclear", "operation_expense")]["2025"] + e[("nuclear", "maintenance_expense")]["2025"])
        / (e[("gas_turbine_and_small_scale", "operation_expense")]["2025"] + e[("gas_turbine_and_small_scale", "maintenance_expense")]["2025"]))


def q1185():
    d = collections.defaultdict(dict)
    for r in rows("desnz_uk_storage_annual"):
        d[(r["entity"].split(":")[1], r["variable"])][r["ts_utc"][:4]] = float(r["value"])
    o, i = d[("pumped_storage", "output")], d[("pumped_storage", "input")]
    for y in sorted(o):
        put("q1185", f"ps_out_{y}", o[y]); put("q1185", f"ps_in_{y}", i[y]); put("q1185", f"ps_return_pct_{y}", 100 * o[y] / i[y])
    put("q1185", "ps_out_change_pct", pct(o["2025"], o["1996"])); put("q1185", "ps_out_max_year", top(o)); put("q1185", "ps_out_min_year", top(o, False))
    put("q1185", "ps_mw_2025", d[("pumped_storage", "power_capacity")]["2025"]); put("q1185", "battery_out_2025", d[("battery_grid_scale", "output")]["2025"])
    put("q1185", "battery_in_2025", d[("battery_grid_scale", "input")]["2025"]); put("q1185", "battery_mw_2025", d[("battery_grid_scale", "power_capacity")]["2025"])
    bo = d[("battery_grid_scale", "output")]
    for y in sorted(bo):
        put("q1185", f"battery_out_{y}", bo[y])
    put("q1185", "first_year_battery_above", min(y for y in bo if bo[y] > o[y])); put("q1185", "battery_return_pct_2025", 100 * bo["2025"] / d[("battery_grid_scale", "input")]["2025"])


# ---------------- BJ2. Homes, bills and supply
def q1186():
    V = {"number_ami_advanced_metering_infrastructure_residential": "ami", "number_amr_automated_meter_reading_residential": "amr",
         "number_non_amr_ami_meters_residential": "std", "number_standard_non_amr_ami_meters_residential": "std", "total_numbers_of_meters_residential": "total"}
    s = collections.defaultdict(float); st = collections.Counter()
    for r in rows("eia861_advanced_meters"):
        k = V.get(r["variable"])
        if k:
            y = r["ts_utc"][:4]; v = float(r["value"])
            s[(k, y)] += v
            if k == "std" and y == "2025":
                st[r["x_state"]] += v
    for y in sorted({y for _, y in s}):
        for k in ("ami", "amr", "std", "total"):
            put("q1186", f"{k}_{y}", s[(k, y)])
        put("q1186", f"std_share_{y}", 100 * s[("std", y)] / s[("total", y)]); put("q1186", f"ami_share_{y}", 100 * s[("ami", y)] / s[("total", y)])
    put("q1186", "std_change_pct", pct(s[("std", "2025")], s[("std", "2015")]))
    o = sorted(st, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:5]):
        put("q1186", f"std_state{i + 1}", k); put("q1186", f"std_state{i + 1}_2025", st[k])
    put("q1186", "std_states_2025", sum(1 for v in st.values() if v > 0))


def q1187():
    s = collections.defaultdict(float); u = collections.defaultdict(set)
    for r in rows("eia861_energy_efficiency"):
        v = r["variable"]
        if v in ("annual_energy_savings_total", "life_energy_savings_total", "annual_customer_incentives_total", "annual_other_costs_total"):
            y = r["ts_utc"][:4]; s[(v, y)] += float(r["value"])
            if v == "annual_energy_savings_total" and float(r["value"]) > 0:
                u[y].add(r["x_utility_number"])
    for y in sorted({y for _, y in s}):
        cost = s[("annual_customer_incentives_total", y)] + s[("annual_other_costs_total", y)]
        put("q1187", f"savings_mwh_{y}", s[("annual_energy_savings_total", y)]); put("q1187", f"life_savings_mwh_{y}", s[("life_energy_savings_total", y)])
        put("q1187", f"cost_usd_{y}", cost); put("q1187", f"cost_per_first_year_mwh_{y}", cost / s[("annual_energy_savings_total", y)])
        put("q1187", f"cost_per_life_mwh_{y}", cost / s[("life_energy_savings_total", y)]); put("q1187", f"utilities_{y}", len(u[y]))
    put("q1187", "savings_change_pct", pct(s[("annual_energy_savings_total", "2025")], s[("annual_energy_savings_total", "2015")]))
    sv = {y: s[("annual_energy_savings_total", y)] for (v, y) in s if v == "annual_energy_savings_total"}
    put("q1187", "savings_max_year", top(sv)); put("q1187", "savings_min_year", top(sv, False))


def q1188():
    u = collections.defaultdict(float)
    for r in rows("census_bps_state_annual"):
        if r["variable"].startswith("units_"):
            u[(r["variable"][6:], r["ts_utc"][:4])] += float(r["value"])
    ys = sorted({y for _, y in u})
    tot = {y: sum(u[(t, y)] for t in ("1_unit", "2_units", "3_4_units", "5_plus_units")) for y in ys}
    for y in ys:
        put("q1188", f"units_{y}", tot[y]); put("q1188", f"five_plus_{y}", u[("5_plus_units", y)]); put("q1188", f"one_unit_{y}", u[("1_unit", y)])
        put("q1188", f"five_plus_share_{y}", 100 * u[("5_plus_units", y)] / tot[y])
    put("q1188", "units_change_pct", pct(tot["2025"], tot["2015"])); put("q1188", "units_max_year", top(tot)); put("q1188", "units_2025_vs_2024_pct", pct(tot["2025"], tot["2024"]))


def q1189():
    c = collections.defaultdict(float); co = collections.defaultdict(set)
    for r in rows("eia861_delivery_only"):
        if r["variable"] == "residential_customers":
            y = r["ts_utc"][:4]; c[y] += float(r["value"]); co[y].add(r["x_utility_number"])
    for y in sorted(c):
        put("q1189", f"res_customers_{y}", c[y]); put("q1189", f"companies_{y}", len(co[y]))
    put("q1189", "change_pct", pct(c["2025"], c["2020"]))


def q1190():
    t = collections.defaultdict(dict)
    for r in rows("cec_total_system_generation_annual"):
        if r["variable"] == "total_system_power":
            t[r["ts_utc"][:4]][r["entity"].split(":")[2]] = float(r["value"])
    sh = {}
    for y in sorted(t):
        tot = sum(t[y].values()); sh[y] = 100 * t[y]["coal"] / tot
        put("q1190", f"coal_mwh_{y}", t[y]["coal"]); put("q1190", f"total_mwh_{y}", tot); put("q1190", f"coal_share_{y}", sh[y])
    put("q1190", "coal_change_pct", pct(t["2025"]["coal"], t["2009"]["coal"])); put("q1190", "coal_share_min_year", top(sh, False))
    put("q1190", "solar_share_2025", 100 * t["2025"]["solar"] / sum(t["2025"].values()))


# ---------------- BJ3. Fuel, mines and plants
def q1191():
    p = {}; f = {}
    for r in rows("eia_uranium_production_quarterly"):
        if r["entity"] == "eia_u3o8:total":
            p[r["ts_utc"][:7]] = float(r["value"])
        elif r["entity"] == "eia_uranium_facilities:total":
            f[(r["ts_utc"][:7], r["freq"])] = float(r["value"])
    for q in sorted(p):
        put("q1191", f"lb_{q}", p[q])
    put("q1191", "quarters", len(p)); put("q1191", "h1_2026", p["2026-01"] + p["2026-04"])
    put("q1191", "q2_2026_vs_q2_2025_pct", pct(p["2026-04"], p["2025-04"]))
    put("q1191", "last4_quarters", sum(p[q] for q in ("2025-07", "2025-10", "2026-01", "2026-04")))
    for (t, fr), v in sorted(f.items()):
        put("q1191", f"facilities_{t[:4] if fr == 'P1Y' else t}", v)


def q1192():
    g = {}; l = {}
    for r in rows("eia_gas_plant_processing_annual"):
        if r["entity"] == "eia_gas_plant_processing:NA1180_NUS_2":
            g[r["ts_utc"][:4]] = float(r["value"])
        elif r["entity"] == "eia_gas_plant_processing:NA1720_NUS_1":
            l[r["ts_utc"][:4]] = float(r["value"])
    b = {y: 1000 * l[y] / g[y] for y in l if y in g}
    for y in sorted(b):
        put("q1192", f"bbl_per_mmcf_{y}", b[y])
    n = max(b)   # the newest year holding both: 2024 (2025 holds the extraction loss only)
    put("q1192", "newest_year", n); put("q1192", "processed_2025_held", "2025" in g)
    for y in ("2015", n):
        put("q1192", f"processed_mmcf_{y}", g[y]); put("q1192", f"liquids_kbbl_{y}", l[y])
    put("q1192", "bbl_change_pct", pct(b[n], b["2015"])); put("q1192", "bbl_max_year", top(b)); put("q1192", "liquids_change_pct", pct(l[n], l["2015"]))
    put("q1192", "processed_change_pct", pct(g[n], g["2015"])); put("q1192", "liquids_first_year", min(l))


def q1193():
    d = collections.defaultdict(dict)
    for r in rows("eia_coal_production_annual"):
        if r["entity"].startswith("eia_coal_production:US:TOT:") and r["variable"] in ("production", "mines"):
            d[(r["entity"].split(":")[3], r["variable"])][r["ts_utc"][:4]] = float(r["value"])
    sh = {}
    for y in sorted(d[("ALL", "production")]):
        sh[y] = 100 * d[("SUR", "production")][y] / d[("ALL", "production")][y]
        put("q1193", f"surface_share_{y}", sh[y])
        for t in ("SUR", "UND", "ALL"):
            put("q1193", f"{t.lower()}_tons_{y}", d[(t, "production")][y]); put("q1193", f"{t.lower()}_mines_{y}", d[(t, "mines")][y])
    put("q1193", "surface_share_max_year", top(sh)); put("q1193", "underground_change_pct", pct(d[("UND", "production")]["2024"], d[("UND", "production")]["2001"]))
    put("q1193", "surface_change_pct", pct(d[("SUR", "production")]["2024"], d[("SUR", "production")]["2001"]))


def q1194():
    """refused: Berkeley Lab's O&M points are not in the table (no project, no date); nothing is counted."""


def q1195():
    p = {}; t = {}
    for r in rows("eia_gas_other_uses_state_annual"):
        if r["entity"] == "eia_gas_other_uses:VGP:NUS":
            p[r["ts_utc"][:4]] = float(r["value"])
        elif r["entity"] == "eia_gas_other_uses:VGT:NUS":
            t[r["ts_utc"][:4]] = float(r["value"])
    for y in sorted(p):
        put("q1195", f"pipeline_mmcf_{y}", p[y]); put("q1195", f"pipeline_over_delivered_pct_{y}", 100 * p[y] / t[y])
    put("q1195", "change_pct", pct(p["2025"], p["2015"])); put("q1195", "max_year", top(p)); put("q1195", "min_year", top(p, False))
    put("q1195", "years", len(p)); put("q1195", "delivered_2025", t["2025"])
    dp = {r["ts_utc"][:4]: float(r["value"]) for r in rows("eia_gas_balance_annual") if r["entity"] == "eia_gas_balance:FPD:NUS"}
    for y in sorted(p):
        if y in dp:
            put("q1195", f"pipeline_over_production_pct_{y}", 100 * p[y] / dp[y])
    put("q1195", "production_2015", dp["2015"]); put("q1195", "production_2025", dp["2025"]); put("q1195", "production_change_pct", pct(dp["2025"], dp["2015"]))


# ---------------- BJ4. Abroad
def q1196():
    a = collections.defaultdict(dict); nm = {}
    for r in rows("wb_electricity_access_annual"):
        a[r["entity"][3:]][r["ts_utc"][:4]] = float(r["value"]); nm[r["entity"][3:]] = r["node"]
    both = {k: v["2024"] - v["2000"] for k, v in a.items() if "2000" in v and "2024" in v}
    put("q1196", "economies_2024", sum(1 for v in a.values() if "2024" in v)); put("q1196", "economies_both", len(both))
    put("q1196", "full_2024", sum(1 for v in a.values() if v.get("2024") == 100.0)); put("q1196", "full_2000", sum(1 for v in a.values() if v.get("2000") == 100.0))
    put("q1196", "under_half_2024", sum(1 for v in a.values() if "2024" in v and v["2024"] < 50)); put("q1196", "under_half_2000", sum(1 for v in a.values() if "2000" in v and v["2000"] < 50))
    o = sorted(both, key=lambda k: (-both[k], k))
    for i, k in enumerate(o[:5]):
        put("q1196", f"gain{i + 1}", nm[k]); put("q1196", f"gain{i + 1}_pts", both[k]); put("q1196", f"gain{i + 1}_2000", a[k]["2000"]); put("q1196", f"gain{i + 1}_2024", a[k]["2024"])
    lo = top({k: v["2024"] for k, v in a.items() if "2024" in v}, False)
    put("q1196", "lowest_2024", nm[lo]); put("q1196", "lowest_2024_pct", a[lo]["2024"])


def q1197():
    c = collections.defaultdict(dict)
    for r in rows("eurostat_renewable_capacity_annual"):
        if r["variable"] == "net_capacity" and r["x_siec"] == "RA420":
            c[r["x_geo_code"]][r["ts_utc"][:4]] = float(r["value"])
    add = {g: c[g]["2024"] - c[g]["2023"] for g in EU27 if g in c and "2024" in c[g] and "2023" in c[g]}
    o = sorted(add, key=lambda g: (-add[g], g))
    for i, g in enumerate(o[:5]):
        put("q1197", f"rank{i + 1}", g); put("q1197", f"rank{i + 1}_mw", add[g])
    eu = c["EU27_2020"]
    put("q1197", "eu_added_2024", eu["2024"] - eu["2023"]); put("q1197", "eu_added_2023", eu["2023"] - eu["2022"]); put("q1197", "eu_2024", eu["2024"])
    put("q1197", "eu_added_change_pct", pct(eu["2024"] - eu["2023"], eu["2023"] - eu["2022"])); put("q1197", "countries", len(add))
    put("q1197", "top_share_pct", 100 * add[o[0]] / (eu["2024"] - eu["2023"])); put("q1197", "sum_countries_added", sum(add.values()))


def q1198():
    d = collections.defaultdict(dict)
    for r in rows("statsmu_mauritius_electricity_annual"):
        d[r["variable"]][r["ts_utc"][:4]] = float(r["value"])
    s, g = d["electricity_sold"], d["generation_total"]
    for y in sorted(s):
        put("q1198", f"sold_{y}", s[y]); put("q1198", f"generated_{y}", g[y]); put("q1198", f"renewable_share_{y}", d["renewable_share"][y])
    put("q1198", "sold_change_pct", pct(s["2025"], s["2017"])); put("q1198", "sold_min_year", top(s, False)); put("q1198", "sold_max_year", top(s))
    put("q1198", "generated_change_pct", pct(g["2025"], g["2017"]))


def q1199():
    d = collections.defaultdict(dict)
    for r in rows("ncsi_oman_electricity_annual"):
        d[(r["entity"].split(":")[2], r["variable"])][r["ts_utc"][:4]] = float(r["value"])
    for y in ("2023", "2024", "2025"):
        put("q1199", f"distribution_{y}", d[("total", "distribution")][y]); put("q1199", f"connections_{y}", d[("total", "connections")][y])
        put("q1199", f"production_{y}", d[("total", "production")][y])
    put("q1199", "distribution_change_pct", pct(d[("total", "distribution")]["2025"], d[("total", "distribution")]["2023"]))
    put("q1199", "connections_change_pct", pct(d[("total", "connections")]["2025"], d[("total", "connections")]["2023"]))
    gv = {k: v["2025"] for (k, var), v in d.items() if var == "distribution" and k != "total" and "2025" in v}
    put("q1199", "top_governorate", top(gv)); put("q1199", "top_governorate_share", 100 * gv[top(gv)] / d[("total", "distribution")]["2025"])
    for src in ("gas", "solar", "wind", "diesel", "other"):
        if (src, "production_by_source") in d and "2025" in d[(src, "production_by_source")]:
            put("q1199", f"source_{src}_2025", d[(src, "production_by_source")]["2025"])


def q1200():
    d = collections.defaultdict(dict)
    for r in rows("desnz_uk_interconnector_flows_annual"):
        if r["variable"] in ("imports", "exports", "net_imports"):
            d[(r["entity"].split(":")[1], r["variable"])][r["ts_utc"][:4]] = float(r["value"])
    nb = ("belgium", "denmark", "france", "ireland_northern_ireland", "ireland_wales", "netherlands", "norway")
    im = {k: d[(k, "imports")]["2025"] for k in nb}
    o = sorted(im, key=lambda k: (-im[k], k))
    for i, k in enumerate(o):
        put("q1200", f"rank{i + 1}", k); put("q1200", f"imports_{k}_2025", im[k]); put("q1200", f"net_{k}_2025", d[(k, "net_imports")]["2025"])
    put("q1200", "uk_imports_2025", d[("uk_total", "imports")]["2025"]); put("q1200", "uk_net_2025", d[("uk_total", "net_imports")]["2025"])
    nw = d[("norway", "imports")]
    for y in sorted(nw):
        put("q1200", f"norway_imports_{y}", nw[y]); put("q1200", f"norway_net_{y}", d[("norway", "net_imports")][y])
    put("q1200", "norway_change_pct", pct(nw["2025"], nw["2022"])); put("q1200", "norway_first_year", min(nw))
    put("q1200", "top_share_pct", 100 * im[o[0]] / d[("uk_total", "imports")]["2025"])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1181, 1201)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBJ.json")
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
    open(os.path.join(HERE, "count_check_bj.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
