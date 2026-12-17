"""Chain 920, Part AQ, route 2: the headline figures of q801 to q820 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAQ.json).

Written from questions_aq.md and the tables' shapes and parts (runs/c920/shapes_aq.txt, read after the questions were committed)
before route 1's code was written, as rounds Y19 to Y40 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A superlative is taken over the whole table; part of a year is set only against the same part of other years.
- Every part column of a table was listed whole before a figure was defined, and the months each year holds before a span of years.
- A comparison of months or quarters gives the figure per day beside the total when they differ in length.
Refused as asked, by name, where the table does not hold what the question asks:
- q811: the 50 states and DC are ranked; Puerto Rico, in the table, is given apart.
- q812: eia861_distributed_generation holds distributed generation that is not net metered, by utility, with no count of homes;
  most home panels are net metered. The figures are the residential solar capacity outside net metering, by state, 2025.
- q818: caiso_outlook_demand holds 39 days of 2018 to 2024, all from June to October; no shortest day. The figures are the days.
Answered in part:
- q801: the table has no total of oil products: distillate fuel oil (heating oil and diesel, EIA's EPD0), the newest month held
  against the same month a year before.
- q802: Eurostat's EU27_2020 imports from all partners (TOTAL), as Eurostat gives them.
- q802: the EU27_2020 aggregate holds no partner row for December 2019 or 2020 (and no total for December 2019): December 2020
  is compared as a total only; the partners against December 2021, the last before the war in Ukraine.
- q816: the fastest growth in percent is taken over the states with at least 5,000 MW in the first year.
- q813: Scotland's and Great Britain's series include the unallocated consumption from 2015 and not before: the nine regions of
  England and Wales are compared from 2005; Scotland and Great Britain from 2015 only.
- q805: Britain's electricity supplied (all generating companies plus net imports, DESNZ table 5.1c), not its use.
- q806: the ERW measures each grid's stress in several ways, not one: here the highest demand of the year, and the steepest
  three-hour evening rise of net load as a share of the year's peak. 2026 is the year to date.
- q807: the extra is the mean price of the peak block (16:00 to 21:00 local) less the mean of all intervals, at ERCOT's hub average,
  year to date (1 January to the last interval held) so 2026 is set against the same span of other years.
- q808: balancing authorities only (x_level ba); a pair's flow is the sum of its daily net flows, 1 to 14 December.
- q809: the table has no temperature: the day-ahead forecast (the file published the morning before, horizons 15 to 38 hours)
  against the actual, in the winters' (December to February, Central) 50 hours of highest load, against all of the winter,
  and against April, May and October.
- q810: EIA-860M's battery generators as of October 2026: 2026 is January to October; planned and under construction for 2026 apart.
- q811: the monthly sample's utilities only, sellers behind the meter left out (their customers also buy from a utility).
- q814: AEO2026 names no Reference case: every case; "factories" are the manufacturing industries, the one purchased electricity
  series of each (18), not nonmanufacturing; the bulk chemical hydrogen line left out.
- q819: the December 2025 CDR's capability counted for winter 2026/27 (x_winter_2026_2027), by ERCOT's fuel.
- q820: the monthly table holds October and November 2026 only.

Usage: python count_csv_aq.py [--only q801,q805,...]   Writes count_check_aq.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_aq_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_aq_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
CT = ZoneInfo("America/Chicago")
EU27 = "AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK".split()


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def utc(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)


# ---------------- QA
def q801():
    v = {}
    for r in rows("eia_petroleum_stocks_state_monthly"):
        if r["x_product"] == "EPD0" and r["value"] != "":
            v[(r["x_area"], r["geo"], r["ts_utc"][:7])] = float(r["value"])
    st = {(a, g) for a, g, _ in v if a.startswith("S") and g.startswith("US-")}
    m = max(t for a, g, t in v if (a, g) in st)
    y0 = f"{int(m[:4]) - 1}{m[4:]}"
    ch = {g: (v[(a, g, m)], v[(a, g, y0)]) for a, g in st if (a, g, m) in v and (a, g, y0) in v}
    put("q801", "month", m); put("q801", "states_compared", len(ch))
    f = min(ch, key=lambda g: (ch[g][0] - ch[g][1], g))
    put("q801", "top_fall_state", f); put("q801", "top_fall_now_kbbl", ch[f][0]); put("q801", "top_fall_before_kbbl", ch[f][1])
    put("q801", "top_fall_kbbl", ch[f][0] - ch[f][1]); put("q801", "top_fall_pct", 100 * (ch[f][0] / ch[f][1] - 1))
    pc = {g: 100 * (a / b - 1) for g, (a, b) in ch.items() if b > 0}
    p = min(pc, key=lambda g: (pc[g], g))
    put("q801", "top_pct_state", p); put("q801", "top_pct", pc[p])
    put("q801", "states_fell", sum(1 for g in ch if ch[g][0] < ch[g][1]))
    put("q801", "us_now_kbbl", v[("NUS", "US", m)]); put("q801", "us_before_kbbl", v[("NUS", "US", y0)])
    put("q801", "us_pct", 100 * (v[("NUS", "US", m)] / v[("NUS", "US", y0)] - 1))


def q802():
    v = {}
    for r in rows("eurostat_gas_imports_monthly"):
        if r["x_geo_code"] == "EU27_2020" and r["x_siec"] == "G3000" and r["value"] != "":
            v[(r["x_partner"], r["ts_utc"][:7])] = float(r["value"])
    y = max(int(t[:4]) for p, t in v if p == "TOTAL" and t[5:7] == "12")
    put("q802", "newest_december", y)
    put("q802", f"total_dec_{y}_mwh", v[("TOTAL", f"{y}-12")]); put("q802", "total_dec_2020_mwh", v[("TOTAL", "2020-12")])
    put("q802", "total_change_pct", 100 * (v[("TOTAL", f"{y}-12")] / v[("TOTAL", "2020-12")] - 1))
    for p in ("RU", "US", "NO"):
        put("q802", f"{p.lower()}_dec_{y}_mwh", v.get((p, f"{y}-12"), 0.0))
        put("q802", f"{p.lower()}_share_pct_{y}", 100 * v.get((p, f"{y}-12"), 0.0) / v[("TOTAL", f"{y}-12")])
        put("q802", f"{p.lower()}_dec_2021_mwh", v.get((p, "2021-12"), 0.0))
        put("q802", f"{p.lower()}_share_pct_2021", 100 * v.get((p, "2021-12"), 0.0) / v[("TOTAL", "2021-12")])
    put("q802", "total_dec_2021_mwh", v[("TOTAL", "2021-12")])
    put("q802", "decembers_with_partners", ",".join(sorted(t[:4] for pp, t in v if pp == "RU" and t[5:7] == "12")))


def q803():
    q = collections.defaultdict(float); pl = collections.defaultdict(set)
    for r in rows("eia_coal_receipts_annual"):
        if r["variable"] == "quantity" and r["entity"].split(":")[4] == "TOT" and r["value"] != "":
            y = int(r["ts_utc"][:4]); q[y] += float(r["value"]); pl[y].add(r["x_plant_id"])
    n = max(q)
    put("q803", "newest_year", n)
    for y in (n, n - 10, 2008):
        put("q803", f"short_tons_{y}", q[y]); put("q803", f"plants_{y}", len(pl[y]))
    put("q803", "change_pct_ten_years", 100 * (q[n] / q[n - 10] - 1))
    put("q803", "top_year", max(q, key=lambda y: (q[y], y)))


def q804():
    v = {}
    for r in rows("eurostat_household_electricity_annual"):
        if r["variable"] in ("total", "space_heating") and r["value"] != "":
            v[(r["x_geo_code"], r["variable"], int(r["ts_utc"][:4]))] = float(r["value"])
    y = max(t for g, k, t in v if g == "EU27_2020" and k == "total")
    c = {g: v[(g, "total", y)] for g in EU27 if (g, "total", y) in v}
    od = sorted(c, key=lambda g: (-c[g], g))
    eu = v[("EU27_2020", "total", y)]
    put("q804", "year", y); put("q804", "countries_held", len(c)); put("q804", "eu_mwh", eu)
    for i, k in enumerate(("top", "second", "third")):
        put("q804", f"{k}_country", od[i]); put("q804", f"{k}_mwh", c[od[i]]); put("q804", f"{k}_share_pct", 100 * c[od[i]] / eu)
    put("q804", "top_heating_share_pct", 100 * v[(od[0], "space_heating", y)] / c[od[0]])
    put("q804", "eu_heating_share_pct", 100 * v[("EU27_2020", "space_heating", y)] / eu)


def q805():
    v = collections.defaultdict(float)
    for r in rows("desnz_uk_electricity_quarterly"):
        if r["variable"] == "supplied" and r["entity"] in ("desnz_et51:all_generating_companies:total_all_generating_companies",
                                                           "desnz_et51:all_generating_companies:net_imports") and r["value"] != "":
            v[r["ts_utc"][:7]] += float(r["value"])
    days = lambda y, m0: (datetime.date(y + (m0 == 10), (m0 + 2) % 12 + 1, 1) - datetime.date(y, m0, 1)).days
    pct = {}
    for y in range(2016, 2026):
        a, b = v[f"{y}-01"], v[f"{y}-07"]
        pct[y] = (100 * (a / b - 1), 100 * ((a / days(y, 1)) / (b / days(y, 7)) - 1))
    put("q805", "q1_2025_mwh", v["2025-01"]); put("q805", "q3_2025_mwh", v["2025-07"])
    put("q805", "q1_2025_days", days(2025, 1)); put("q805", "q3_2025_days", days(2025, 7))
    put("q805", "winter_over_summer_pct_2025", pct[2025][0]); put("q805", "winter_over_summer_per_day_pct_2025", pct[2025][1])
    put("q805", "mean_per_day_pct_2016_2025", statistics.mean(p[1] for p in pct.values()))
    put("q805", "per_day_pct_2016", pct[2016][1])
    put("q805", "q1_2026_mwh", v["2026-01"])


# ---------------- QB
def q806():
    v = {}
    for r in rows("grid_stress_yearly"):
        if r["variable"] in ("peak_demand_mw", "evening_ramp_3h_max_share_of_peak_pct") and r["value"] != "":
            v[(r["entity"].split(":")[1], r["variable"], int(r["ts_utc"][:4]))] = float(r["value"])
    grids = sorted({g for g, _, _ in v})
    put("q806", "grids", len(grids)); n26 = 0; r26 = 0
    for g in grids:
        for k, s in (("peak_demand_mw", "peak"), ("evening_ramp_3h_max_share_of_peak_pct", "ramp")):
            ys = {y: x for (gg, kk, y), x in v.items() if gg == g and kk == k}
            t = max(ys, key=lambda y: (ys[y], y))
            put("q806", f"{g}_{s}_top_year", t); put("q806", f"{g}_{s}_top", ys[t])
            if 2026 in ys:
                put("q806", f"{g}_{s}_2026", ys[2026])
            if t == 2026:
                n26 += s == "peak"; r26 += s == "ramp"
    put("q806", "grids_peak_top_2026", n26); put("q806", "grids_ramp_top_2026", r26)


def q807():
    v = {}
    for r in rows("ercot_peak_premium_annual"):
        if r["entity"] == "ercot:HB_HUBAVG" and r["value"] != "" and r["variable"] in (
                "ytd_peak_mean", "ytd_all_mean", "peak_mean", "all_mean", "ytd_peak_median", "ytd_all_median", "ytd_n_scarcity"):
            v[(r["variable"], int(r["ts_utc"][:4]))] = float(r["value"])
    ys = sorted({y for _, y in v})
    ytd = {y: v[("ytd_peak_mean", y)] - v[("ytd_all_mean", y)] for y in ys if ("ytd_peak_mean", y) in v}
    full = {y: v[("peak_mean", y)] - v[("all_mean", y)] for y in ys if y < max(ys)}
    put("q807", "ytd_extra_2026", ytd[2026]); put("q807", "ytd_extra_2025", ytd[2025]); put("q807", "ytd_extra_2024", ytd[2024])
    put("q807", "ytd_peak_mean_2026", v[("ytd_peak_mean", 2026)]); put("q807", "ytd_all_mean_2026", v[("ytd_all_mean", 2026)])
    put("q807", "ytd_peak_mean_2025", v[("ytd_peak_mean", 2025)]); put("q807", "ytd_all_mean_2025", v[("ytd_all_mean", 2025)])
    t = max(ytd, key=lambda y: (ytd[y], y)); put("q807", "ytd_top_year", t); put("q807", "ytd_top_extra", ytd[t])
    f = max(full, key=lambda y: (full[y], y)); put("q807", "full_top_year", f); put("q807", "full_top_extra", full[f])
    put("q807", "full_extra_2025", full[2025])
    put("q807", "ytd_rank_2026", sorted(ytd, key=lambda y: -ytd[y]).index(2026) + 1); put("q807", "years", len(ytd))
    # round Y41 (chart rows): the premium by median, and the intervals at or above 1,000 USD/MWh, year to date, every year
    for y in ys:
        put("q807", f"ytd_extra_{y}", ytd[y])
        put("q807", f"ytd_median_extra_{y}", v[("ytd_peak_median", y)] - v[("ytd_all_median", y)])
        put("q807", f"ytd_n_scarcity_{y}", v[("ytd_n_scarcity", y)])


def q808():
    s = collections.defaultdict(float); d = collections.defaultdict(set)
    for r in rows("interchange_pair_daily"):
        if r["x_level"] == "ba" and r["ts_utc"][5:7] == "12" and int(r["ts_utc"][8:10]) <= 14 and r["ts_utc"][:4] in ("2025", "2026") \
                and r["value"] != "":
            y = int(r["ts_utc"][:4]); s[(y, r["entity"])] += float(r["value"]); d[y].add(r["ts_utc"][:10])
    for y in (2026, 2025):
        put("q808", f"days_{y}", len(d[y]))
        ps = {e: x for (yy, e), x in s.items() if yy == y}
        od = sorted(ps, key=lambda e: (-abs(ps[e]), e))
        for i in range(3):
            put("q808", f"pair{i + 1}_{y}", od[i].split(":")[1]); put("q808", f"pair{i + 1}_{y}_mwh", ps[od[i]])
    t = R2["q808"]["pair1_2026"]
    put("q808", "top2026_in_2025_mwh", s[(2025, "eia930:" + t)])


def q809():
    act = {}; fc = {}
    for r in rows("spp_mtlf_hourly"):
        if r["entity"] != "spp:SPP" or r["value"] == "":
            continue
        if r["variable"] == "load_actual_mw":
            k = r["ts_utc"]
            if k not in act or r["vintage"] > act[k][0]:
                act[k] = (r["vintage"], float(r["value"]))
        elif r["variable"] == "load_forecast_mtlf_mw" and 15 <= int(r["x_horizon_hours"]) <= 38:
            k = r["ts_utc"]
            if k not in fc or r["vintage"] > fc[k][0]:
                fc[k] = (r["vintage"], float(r["value"]))
    pairs = collections.defaultdict(list)
    for k in fc:
        if k in act and act[k][1] > 0:
            lt = utc(k).astimezone(CT)
            a, f = act[k][1], fc[k][1]
            if lt.month in (12, 1, 2):
                w = lt.year if lt.month == 12 else lt.year - 1
                pairs[f"winter_{w}_{w + 1}"].append((a, f))
            elif lt.month in (4, 5, 10):
                pairs[f"mild_{lt.year}"].append((a, f))
    for w in (2023, 2024, 2025):
        p = pairs[f"winter_{w}_{w + 1}"]; top = sorted(p, key=lambda x: (-x[0], x[1]))[:50]
        put("q809", f"winter_{w}_hours", len(p))
        put("q809", f"winter_{w}_mape_pct", 100 * statistics.mean(abs(f - a) / a for a, f in p))
        put("q809", f"winter_{w}_top50_mape_pct", 100 * statistics.mean(abs(f - a) / a for a, f in top))
        put("q809", f"winter_{w}_top50_bias_pct", 100 * statistics.mean((f - a) / a for a, f in top))
        put("q809", f"winter_{w}_top_load_mw", top[0][0])
    for y in (2024, 2025, 2026):
        p = pairs[f"mild_{y}"]
        put("q809", f"mild_{y}_hours", len(p)); put("q809", f"mild_{y}_mape_pct", 100 * statistics.mean(abs(f - a) / a for a, f in p))


def q810():
    a = collections.defaultdict(float); n = collections.Counter(); e = collections.defaultdict(float)
    for r in rows("storage_capacity"):
        if r["capacity_mw"] == "":
            continue
        if r["status"] in ("operating", "retired") and r["operating_year"] in ("2024", "2025", "2026"):
            k = r["operating_year"]
            a[k] += float(r["capacity_mw"]); n[k] += 1
            if r["energy_capacity_mwh"] != "":
                e[k] += float(r["energy_capacity_mwh"])
        elif r["status"] in ("planned", "under_construction") and r["planned_year"][:4] == "2026":
            a["rest_2026"] += float(r["capacity_mw"]); n["rest_2026"] += 1
    for k in ("2024", "2025", "2026", "rest_2026"):
        put("q810", f"mw_{k}", a[k]); put("q810", f"units_{k}", n[k])
    for k in ("2025", "2026"):
        put("q810", f"mwh_{k}", e[k])
    put("q810", "change_2026_vs_2025_pct", 100 * (a["2026"] / a["2025"] - 1))


# ---------------- QC
def q811():
    s = collections.defaultdict(float); c = collections.defaultdict(float); ys = set()
    for r in rows("eia861m_utility_sales_monthly"):
        if r["ts_utc"][5:7] == "12" and r["x_ownership"] != "Behind the Meter" and r["value"] != "" and \
                r["variable"] in ("residential_sales", "residential_customers"):
            y = int(r["ts_utc"][:4]); ys.add(y)
            (s if r["variable"] == "residential_sales" else c)[(y, r["x_state"])] += float(r["value"])
    y = max(ys)
    k = {st: 1000 * s[(yy, st)] / c[(yy, st)] for (yy, st) in c if yy == y and c[(yy, st)] > 0 and st != "PR"}
    put("q811", "pr_kwh", 1000 * s[(y, "PR")] / c[(y, "PR")])
    od = sorted(k, key=lambda x: (-k[x], x))
    put("q811", "december", y); put("q811", "states", len(k))
    put("q811", "top_state", od[0]); put("q811", "top_kwh", k[od[0]]); put("q811", "top_kwh_per_day", k[od[0]] / 31)
    put("q811", "second_state", od[1]); put("q811", "second_kwh", k[od[1]])
    put("q811", "bottom_state", od[-1]); put("q811", "bottom_kwh", k[od[-1]]); put("q811", "bottom_kwh_per_day", k[od[-1]] / 31)
    put("q811", "median_kwh", statistics.median(k.values()))
    put("q811", "all_kwh", 1000 * sum(s[(yy, st)] for (yy, st) in c if yy == y) / sum(x for (yy, st), x in c.items() if yy == y))
    put("q811", "top_ratio_to_bottom", k[od[0]] / k[od[-1]])


def q812():
    v = collections.defaultdict(float); ys = set()
    for r in rows("eia861_distributed_generation"):
        if r["variable"] == "pv_capacity_residential" and r["value"] != "":
            y = int(r["ts_utc"][:4]); ys.add(y); v[(y, r["x_state"])] += float(r["value"])
    y = max(ys); k = {st: x for (yy, st), x in v.items() if yy == y}
    t = max(k, key=lambda s_: (k[s_], s_))
    put("q812", "year", y); put("q812", "states", len(k)); put("q812", "top_state", t); put("q812", "top_mw", k[t])
    put("q812", "us_mw", sum(k.values()))


def q813():
    reg = "east_midlands east_of_england london north_east north_west south_east south_west west_midlands yorkshire_humber wales".split()
    v = {}
    for r in rows("desnz_gb_regional_consumption_annual"):
        if r["value"] != "":
            a, it = r["entity"].split(":")[1:]
            v[(a, it, int(r["ts_utc"][:4]))] = float(r["value"])
    y0 = min(y for _, _, y in v); y1 = max(y for _, _, y in v)
    ch = {a: 100 * (v[(a, "consumption_total", y1)] / v[(a, "consumption_total", y0)] - 1) for a in reg}
    od = sorted(ch, key=lambda a: (ch[a], a))
    put("q813", "first_year", y0); put("q813", "last_year", y1)
    put("q813", "top_cut_region", od[0]); put("q813", "top_cut_pct", ch[od[0]])
    put("q813", "top_cut_first_mwh", v[(od[0], "consumption_total", y0)]); put("q813", "top_cut_last_mwh", v[(od[0], "consumption_total", y1)])
    put("q813", "least_cut_region", od[-1]); put("q813", "least_cut_pct", ch[od[-1]])
    for a in ("great_britain_inc_unallocated", "scotland_inc_unallocated"):
        put("q813", f"{a}_pct_2015_{y1}", 100 * (v[(a, "consumption_total", y1)] / v[(a, "consumption_total", 2015)] - 1))
    ch15 = {a: 100 * (v[(a, "consumption_total", y1)] / v[(a, "consumption_total", 2015)] - 1) for a in reg}
    put("q813", f"top_cut_region_2015_{y1}", min(ch15, key=lambda a: (ch15[a], a)))
    put("q813", "england_pct", 100 * (v[("england", "consumption_total", y1)] / v[("england", "consumption_total", y0)] - 1))
    for a in (od[0], "england"):
        for y in (y0, y1):
            put("q813", f"{a}_domestic_kwh_per_meter_{y}", 1000 * v[(a, "consumption_domestic", y)] / v[(a, "meters_domestic", y)])


MANUF = ["Aluminum Industry : Energy Use : Purchased Electricity",
         "Bulk Chemical : Energy Use : Heat and Power : Purchased Electricity",
         "Cement Industry : Energy Use : Purchased Electricity",
         "Metal-based Durables : Computers : Use : Purchased Electricity",
         "Metal-based Durables : Electrical Equipment : Use : Purchased Electricity",
         "Metal-based Durables : Fabricated Metal Products : Use : Purchased Electricity",
         "Metal-based Durables : Machinery : Use : Purchased Electricity",
         "Metal-based Durables : Transportation Equipment : Use : Purchased Electricity",
         "Food Industry : Energy Use : Purchased Electricity",
         "Glass Industry : Energy Use : Purchased Electricity",
         "Iron and Steel : Energy Use : Purchased Electricity",
         "Other Manufacturing : Light Chemicals : Use : Purchased Electricity",
         "Other Manufacturing : Miscellaneous Finished Goods : Use : Purchased Electricity",
         "Other Manufacturing : Other Primary Metals : Use : Purchased Electricity",
         "Other Manufacturing : Other Non-Metallic Minerals : Use : Purchased Electricity",
         "Other Manufacturing : Plastics : Use : Purchased Electricity",
         "Paper Industry : Energy Use : Purchased Electricity",
         "Refining Industry : Total Energy Use : Purchased Electricity"]


def q814():
    v = collections.defaultdict(float); seen = collections.defaultdict(set)
    for r in rows("eia_aeo_industrial"):
        if r["node"] in MANUF and r["ts_utc"][:4] in ("2025", "2030", "2050") and r["value"] != "":
            k = (r["x_scenario"], int(r["ts_utc"][:4])); v[k] += float(r["value"]); seen[k].add(r["node"])
    cases = sorted({c for c, _ in v})
    put("q814", "cases", len(cases)); put("q814", "series", len(MANUF))
    put("q814", "series_all_held", all(len(seen[k]) == len(MANUF) for k in v))
    g = {c: 100 * (v[(c, 2030)] / v[(c, 2025)] - 1) for c in cases}
    lo = min(g, key=lambda c: (g[c], c)); hi = max(g, key=lambda c: (g[c], c))
    put("q814", "low_case", lo); put("q814", "low_pct", g[lo]); put("q814", "high_case", hi); put("q814", "high_pct", g[hi])
    put("q814", "cb2026_2025_tbtu", v[("cb2026", 2025)]); put("q814", "cb2026_2030_tbtu", v[("cb2026", 2030)]); put("q814", "cb2026_pct", g["cb2026"])
    put("q814", "cb2026_2050_tbtu", v[("cb2026", 2050)])
    put("q814", "higheldmd_pct", g["higheldmd"])
    put("q814", "cases_up", sum(1 for c in cases if g[c] > 0))


# ---------------- QD
def q815():
    g = []; blank = 0
    for r in rows("eia860m_operating_generators"):
        if r["operating_year"] == "" or r["capacity_mw"] == "":
            blank += 1; continue
        g.append((int(r["operating_year"]), int(r["operating_month"] or 0), r["name"], r["state"], r["technology"], float(r["capacity_mw"])))
    o = min(g, key=lambda x: (x[0], x[1], x[2]))
    put("q815", "generators", len(g)); put("q815", "left_out", blank)
    put("q815", "oldest_year", o[0]); put("q815", "oldest_month", o[1]); put("q815", "oldest_name", o[2]); put("q815", "oldest_state", o[3])
    put("q815", "oldest_technology", o[4]); put("q815", "oldest_mw", o[5])
    put("q815", "oldest_year_count", sum(1 for x in g if x[0] == o[0]))
    put("q815", "before_1920", sum(1 for x in g if x[0] < 1920))
    put("q815", "median_year", statistics.median(x[0] for x in g))
    s = sorted(g, key=lambda x: x[0]); tot = sum(x[5] for x in s); c = 0
    for x in s:
        c += x[5]
        if c >= tot / 2:
            put("q815", "mw_median_year", x[0]); break
    put("q815", "since_2015_pct_units", 100 * sum(1 for x in g if x[0] >= 2015) / len(g))
    put("q815", "since_2015_pct_mw", 100 * sum(x[5] for x in g if x[0] >= 2015) / tot)


def q816():
    v = {}
    for r in rows("eia_state_capacity_annual"):
        p = r["entity"].split(":")
        if p[2] == "TOT" and p[3] == "ALL" and r["value"] != "":
            v[(p[1], int(r["ts_utc"][:4]))] = float(r["value"])
    y1 = max(y for _, y in v); y0 = y1 - 10
    st = [s for s, y in v if y == y1 and (s, y0) in v and s != "US"]
    ch = {s: v[(s, y1)] - v[(s, y0)] for s in st}
    t = max(ch, key=lambda s: (ch[s], s)); b = min(ch, key=lambda s: (ch[s], s))
    pc = {s: 100 * (v[(s, y1)] / v[(s, y0)] - 1) for s in st if v[(s, y0)] >= 5000}
    put("q816", "states_5gw_first_year", len(pc))
    tp = max(pc, key=lambda s: (pc[s], s))
    put("q816", "first_year", y0); put("q816", "last_year", y1); put("q816", "states", len(st))
    put("q816", "top_state", t); put("q816", "top_mw", ch[t]); put("q816", "top_first_mw", v[(t, y0)]); put("q816", "top_last_mw", v[(t, y1)])
    put("q816", "top_pct_state", tp); put("q816", "top_pct", pc[tp])
    put("q816", "most_fall_state", b); put("q816", "most_fall_mw", ch[b])
    put("q816", "us_mw_change", v[("US", y1)] - v[("US", y0)]); put("q816", "top_share_of_us_change_pct", 100 * ch[t] / (v[("US", y1)] - v[("US", y0)]))
    put("q816", "states_fell", sum(1 for s in st if ch[s] < 0))


def q817():
    o = collections.defaultdict(float); c = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eia_nuclear_outages_facility_daily"):
        if r["value"] != "" and r["variable"] in ("outage", "capacity") and r["ts_utc"][:4] in ("2025", "2026"):
            d = r["ts_utc"][:10]
            if r["variable"] == "outage":
                o[d] += float(r["value"]); n[d] += 1
            else:
                c[d] += float(r["value"])
    sh = {d: 100 * o[d] / c[d] for d in c if c[d] > 0}
    put("q817", "nyd_2026_pct", sh["2026-01-01"]); put("q817", "nyd_2026_out_mw", o["2026-01-01"]); put("q817", "nyd_2026_cap_mw", c["2026-01-01"])
    put("q817", "nyd_2026_plants", n["2026-01-01"])
    for y in ("2025", "2026"):
        ds = [d for d in sh if d[:4] == y]
        put("q817", f"days_{y}", len(ds)); put("q817", f"median_pct_{y}", statistics.median(sh[d] for d in ds))
        put("q817", f"last_day_{y}", max(ds))
    put("q817", "xmas_2025_pct", sh["2025-12-25"])
    ds = sorted(d for d in sh if d[:4] == "2026"); put("q817", "nyd_rank_2026_from_low", sorted(ds, key=lambda d: (sh[d], d)).index("2026-01-01") + 1)


def q818():
    ds = sorted({r["ts_utc"][:10] for r in rows("caiso_outlook_demand")})
    put("q818", "days", len(ds)); put("q818", "first_day", ds[0]); put("q818", "last_day", ds[-1])
    put("q818", "months", ",".join(sorted({d[5:7] for d in ds})))


def q819():
    w = collections.defaultdict(float); i = collections.defaultdict(float); u = collections.Counter()
    for r in rows("ercot_cdr_units"):
        f = r["x_fuel"]
        if r["x_winter_2026_2027"] != "":
            w[f] += float(r["x_winter_2026_2027"]); u[f] += 1
        if r["capacity_mw"] != "":
            i[f] += float(r["capacity_mw"])
    tot = sum(w.values())
    put("q819", "winter_total_mw", tot)
    for f in ("STORAGE", "GAS"):
        put("q819", f"{f.lower()}_winter_mw", w[f]); put("q819", f"{f.lower()}_winter_share_pct", 100 * w[f] / tot)
        put("q819", f"{f.lower()}_installed_mw", i[f]); put("q819", f"{f.lower()}_units", u[f])
    # round Y41 (chart rows): installed and counted by fuel and ERCOT's status, the operating units apart from the planned
    ws = collections.defaultdict(float); iss = collections.defaultdict(float)
    for r in rows("ercot_cdr_units"):
        if r["x_fuel"] in ("STORAGE", "GAS"):
            k = (r["x_fuel"].lower(), r["status"])
            if r["x_winter_2026_2027"] != "":
                ws[k] += float(r["x_winter_2026_2027"])
            if r["capacity_mw"] != "":
                iss[k] += float(r["capacity_mw"])
    sea = collections.defaultdict(float)
    for r in rows("ercot_cdr_units"):
        if r["x_fuel"] in ("STORAGE", "GAS"):
            for y in range(2026, 2031):
                c = f"x_winter_{y}_{y + 1}"
                if r[c] != "":
                    sea[(r["x_fuel"].lower(), y)] += float(r[c])
    for fu in ("storage", "gas"):
        for y in range(2026, 2031):
            put("q819", f"{fu}_winter_{y}_{y + 1}_mw", sea[(fu, y)])
    for fu in ("storage", "gas"):
        for stt in ("operating", "planned"):
            put("q819", f"{fu}_{stt}_installed_mw", iss[(fu, stt)]); put("q819", f"{fu}_{stt}_winter_mw", ws[(fu, stt)])
            put("q819", f"{fu}_{stt}_counted_pct", 100 * ws[(fu, stt)] / iss[(fu, stt)])
    put("q819", "storage_counted_of_installed_pct", 100 * w["STORAGE"] / i["STORAGE"])
    put("q819", "gas_counted_of_installed_pct", 100 * w["GAS"] / i["GAS"])


def q820():
    v = {}
    for r in rows("ercot_wind_solar_hsl_monthly"):
        if r["entity"] == "ercot:system" and r["value"] != "":
            v[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    ms = sorted({m for _, m in v})
    put("q820", "months", ",".join(ms))
    for m in ms:
        for k in ("wind_below_hsl_mwh", "solar_below_hsl_mwh", "wind_below_hsl_share_pct", "solar_below_hsl_share_pct"):
            put("q820", f"{k}_{m}", v[(k, m)])
        put("q820", f"both_below_mwh_{m}", v[("wind_below_hsl_mwh", m)] + v[("solar_below_hsl_mwh", m)])
    t = max(ms, key=lambda m: (R2["q820"][f"both_below_mwh_{m}"], m)); put("q820", "top_month", t)


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(801, 821)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))   # after each question, so a failure keeps the ones before it

    p = os.path.join(HERE, "answersAQ.json")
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
    open(os.path.join(HERE, "count_check_aq.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
