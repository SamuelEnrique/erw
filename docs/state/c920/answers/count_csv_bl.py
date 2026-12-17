"""Chain 920, Part BL, route 2: the headline figures of q1221 to q1240 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBL.json).

Written from questions_bl.md and the tables' shapes (runs/c920/explore_bl1.out to explore_bl4.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1221: EIA's weekly residential propane price, the US (W_EPLLPA_PRS_NUS_DPG); each year's October week nearest the 19th.
- q1222: EIA-930, the lower 48 (US48): wind's net generation over all net generation, each UTC hour from 1 to 13 December 2026.
- q1223: Energy Trends 5.1 holds electricity generated and supplied by fuel, not used by homes: refused by name; the UK's
  supplied total, January to March 2026 against 2016, beside it.
- q1224: EIA-861M, each sampled utility's commercial sales summed over its states, January to July 2019 against 2026; utilities
  held in both; grown most in MWh.
- q1225: ERCOT's batteries (the ERW's day-ahead awards table, the fleet): energy sold a day ahead each month, December 2025 (26
  days held) to August 2026, and a day's mean.
- q1226: EIA's nuclear outages: each day the outages summed over the capacity summed; days of 2016 and 2026 from 1 January to 21
  October with 10% or more out.
- q1227: EIA-860M's retired generators: retired in 2025, the earliest operating year (then month, then id).
- q1228: DOE-417 reports of 2016 and 2025: customers affected summed by the first event type each report lists (DOE's words
  change between years; a report can repeat an event).
- q1229: EIA's wood pellet tonnages are not taken: refused by name; the export price beside it.
- q1230: EIA-923 summed by balancing authority (the ERW's table): 2025 against 2023; plants with no code left out.
- q1231: public large-load statements in megawatts, by the state the row names (rows naming several states apart); the
  statements counted, and each entity's largest figure summed (the same load can be stated by more than one entity).
- q1232: the table holds the shares of consumption by band, not prices: refused by name.
- q1233: EIA's coal export tonnages are not taken: refused by name; the countries with a price beside it.
- q1234: StatCan 25-10-0021, Canada's exports of electricity to the United States, and imports, 2005 to 2025.
- q1235: StatCan 25-10-0020, all classes: wind over all generation, Canada; the province with the most wind.
- q1236: DESNZ's nations' tables: Scotland's electricity transferred to England, net of receipts; to Northern Ireland beside it.
- q1237: DESNZ's regional renewables: solar by region (England's regions, Scotland, Wales, Northern Ireland), 2025 against 2015.
- q1238: EPE: consumption summed over classes and sectors by state, then by Brazil's five regions (IBGE's grouping of the
  states), 2025 against 2015.
- q1239: CBS: net production from natural gas over net production, January to July 2016 and 2026.
- q1240: Energy-Charts: lignite and hard coal over public net production (storage's consumption left out), each country and
  the four together, 1 January to 22 October 2020 and 2026, over the days held.
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bl_cache.json"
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


# ---------------- BL1. Winter, the holidays and the home
def q1221():
    w = {}
    for r in rows("eia_heating_fuel_prices_weekly"):
        if r["entity"] == "eia_heating_price:W_EPLLPA_PRS_NUS_DPG" and r["ts_utc"][5:7] == "10":
            w[r["ts_utc"][:10]] = float(r["value"])
    by = {}
    for d in sorted(w):
        y = d[:4]; k = abs(int(d[8:10]) - 19)
        if y not in by or k < abs(int(by[y][8:10]) - 19):
            by[y] = d
    p = {y: w[by[y]] for y in by}
    for y in sorted(p):
        put("q1221", f"propane_{y}", p[y]); put("q1221", f"week_{y}", by[y])
    put("q1221", "years", len(p)); put("q1221", "rank_2026_cheap", order(p, False).index("2026") + 1); put("q1221", "cheapest_year", top(p, False))
    put("q1221", "dearest_year", top(p)); put("q1221", "change_vs_2025_pct", pct(p["2026"], p["2025"])); put("q1221", "change_vs_2022_pct", pct(p["2026"], p["2022"]))


def q1222():
    wd = {}; tot = {}
    for r in rows("eia930_all_generation"):
        if r["entity"] == "eia930:US48" and "2026-12-01" <= r["ts_utc"][:10] <= "2026-12-13":
            v = flt(r["value"])
            if v is None:
                continue
            if r["variable"] == "net_generation_wind_mw":
                wd[r["ts_utc"]] = v
            elif r["variable"] == "net_generation_mw":
                tot[r["ts_utc"]] = v
    sh = {h: 100 * wd[h] / tot[h] for h in wd if h in tot and tot[h] > 0}
    hi, lo = top(sh), top(sh, False)
    put("q1222", "hours", len(sh)); put("q1222", "max_hour", hi); put("q1222", "max_share", sh[hi]); put("q1222", "max_wind_mw", wd[hi]); put("q1222", "max_total_mw", tot[hi])
    put("q1222", "min_hour", lo); put("q1222", "min_share", sh[lo]); put("q1222", "mean_share", 100 * sum(wd[h] for h in sh) / sum(tot[h] for h in sh))
    put("q1222", "hours_above_20", sum(1 for v in sh.values() if v >= 20))


def q1223():
    v = {}
    for r in rows("desnz_uk_electricity_quarterly"):
        if r["entity"] == "desnz_et51:all_generating_companies:total_all_generating_companies" and r["ts_utc"][:7] in ("2016-01", "2026-01"):
            v[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    put("q1223", "homes_held", False)
    for (var, y), x in sorted(v.items()):
        put("q1223", f"{var}_q1_{y}", x)
    put("q1223", "supplied_change_pct", pct(v[("supplied", "2026")], v[("supplied", "2016")]))


def q1224():
    s = collections.defaultdict(float); n = collections.Counter(); nm = {}
    for r in rows("eia861m_utility_sales_monthly"):
        if r["variable"] == "commercial_sales" and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "07":
            u = r["entity"].split(":")[1]; y = r["ts_utc"][:4]
            s[(u, y)] += float(r["value"]); n[(u, y)] += 1; nm[u] = r["node"]
    both = {u for u, y in s if y == "2019" and (u, "2026") in s}
    gain = {u: s[(u, "2026")] - s[(u, "2019")] for u in both}
    o = order(gain)
    for i, u in enumerate(o[:5]):
        put("q1224", f"rank{i + 1}", u); put("q1224", f"rank{i + 1}_name", nm[u]); put("q1224", f"rank{i + 1}_mwh_2019", s[(u, "2019")])
        put("q1224", f"rank{i + 1}_mwh_2026", s[(u, "2026")]); put("q1224", f"rank{i + 1}_gain_mwh", gain[u]); put("q1224", f"rank{i + 1}_gain_pct", pct(s[(u, "2026")], s[(u, "2019")]))
    put("q1224", "utilities_both", len(both)); put("q1224", "top_fall", o[-1]); put("q1224", "top_fall_mwh", gain[o[-1]])
    put("q1224", "all_2019", sum(s[(u, "2019")] for u in both)); put("q1224", "all_2026", sum(s[(u, "2026")] for u in both))


def q1225():
    v = collections.defaultdict(dict)
    for r in rows("ercot_storage_dam_awards_monthly"):
        if r["entity"] == "ercot:esr_fleet" and r["variable"] in ("energy_sold_mwh", "days_held", "energy_sold_usd", "mw"):
            v[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    e, dh = v["energy_sold_mwh"], v["days_held"]
    ms = [m for m in sorted(e) if "2025-12" <= m <= "2026-08"]
    pd_ = {m: e[m] / dh[m] for m in ms}
    for m in ms:
        put("q1225", f"sold_mwh_{m}", e[m]); put("q1225", f"days_{m}", dh[m]); put("q1225", f"sold_per_day_{m}", pd_[m]); put("q1225", f"mw_{m}", v["mw"][m])
    t = top({m: e[m] for m in ms}); td = top(pd_)
    put("q1225", "top_month", t); put("q1225", "top_vs_dec_pct", pct(e[t], e["2025-12"])); put("q1225", "top_day_month", td); put("q1225", "top_day_vs_dec_pct", pct(pd_[td], pd_["2025-12"]))
    put("q1225", "low_month", top({m: e[m] for m in ms}, False))


# ---------------- BL2. Plants, outages and fuel
def q1226():
    cap = collections.defaultdict(float); out = collections.defaultdict(float)
    for r in rows("eia_nuclear_outages_facility_daily"):
        d = r["ts_utc"][:10]
        if (d[:4] in ("2016", "2026")) and d[5:] <= "10-21":
            if r["variable"] == "capacity":
                cap[d] += float(r["value"])
            elif r["variable"] == "outage":
                out[d] += float(r["value"])
    sh = {d: 100 * out[d] / cap[d] for d in cap if cap[d] > 0}
    for y in ("2016", "2026"):
        ds = [d for d in sh if d[:4] == y]
        put("q1226", f"days_{y}", len(ds)); put("q1226", f"days_10pct_{y}", sum(1 for d in ds if sh[d] >= 10)); put("q1226", f"mean_share_{y}", sum(sh[d] for d in ds) / len(ds))
        m = top({d: sh[d] for d in ds}); put("q1226", f"max_day_{y}", m); put("q1226", f"max_share_{y}", sh[m]); put("q1226", f"max_mw_{y}", out[m])
        put("q1226", f"days_20pct_{y}", sum(1 for d in ds if sh[d] >= 20))


def q1227():
    g = []
    for r in rows("eia860m_retired_generators_all"):
        if r["retirement_date"][:4] == "2025" and flt(r["operating_year"]):
            g.append((int(float(r["operating_year"])), int(float(r["operating_month"] or 0)), r["entity_id"], r))
    g.sort(key=lambda x: (x[0], x[1], x[2]))
    o = g[0][3]
    put("q1227", "oldest_id", o["entity_id"]); put("q1227", "oldest_name", o["name"]); put("q1227", "oldest_operating_year", g[0][0]); put("q1227", "oldest_state", o["state"])
    put("q1227", "oldest_technology", o["technology"]); put("q1227", "oldest_mw", float(o["capacity_mw"])); put("q1227", "oldest_retired", o["retirement_date"][:7])
    put("q1227", "oldest_years_run", int(o["retirement_date"][:4]) - g[0][0]); put("q1227", "retired_2025", len(g))
    put("q1227", "same_year_as_oldest", sum(1 for x in g if x[0] == g[0][0])); put("q1227", "before_1960", sum(1 for x in g if x[0] < 1960))
    put("q1227", "mw_2025", sum(float(x[3]["capacity_mw"]) for x in g)); put("q1227", "median_operating_year", statistics.median(x[0] for x in g))


def q1228():
    c = collections.defaultdict(float); n = collections.Counter()
    for r in rows("doe_oe417_events"):
        y = r["event_date"][:4]
        if y in ("2016", "2025"):
            n[y] += 1
            ca = flt(r["x_customers_affected"])
            if ca:
                c[(y, r["event_type"])] += ca
    for y in ("2016", "2025"):
        d = {t: v for (yy, t), v in c.items() if yy == y}
        o = order(d)
        put("q1228", f"reports_{y}", n[y]); put("q1228", f"customers_all_{y}", sum(d.values()))
        for i, t in enumerate(o[:3]):
            put("q1228", f"rank{i + 1}_{y}", t); put("q1228", f"rank{i + 1}_customers_{y}", d[t])
        put("q1228", f"top_share_{y}", 100 * d[o[0]] / sum(d.values()))


def q1229():
    e = collections.defaultdict(list)
    for r in rows("eia_wood_pellets_monthly"):
        if r["variable"] == "export_price" and r["ts_utc"][5:7] <= "05" and r["ts_utc"][:4] in ("2016", "2026"):
            e[r["ts_utc"][:4]].append(float(r["value"]))
    put("q1229", "tonnage_held", False)
    for y in ("2016", "2026"):
        put("q1229", f"export_price_mean_{y}", statistics.mean(e[y])); put("q1229", f"export_price_months_{y}", len(e[y]))


def q1230():
    g = collections.defaultdict(dict)
    for r in rows("eia_annual_generation_ba"):
        if r["variable"] == "net_generation_mwh" and r["entity"] != "eia923:none":
            g[r["entity"].split(":")[1]][r["ts_utc"][:4]] = float(r["value"])
    ch = {b: g[b]["2025"] - g[b]["2023"] for b in g if "2023" in g[b] and "2025" in g[b]}
    fell = {b: v for b, v in ch.items() if v < 0}
    o = order(fell, False)
    put("q1230", "bas_both", len(ch)); put("q1230", "bas_fell", len(fell))
    for i, b in enumerate(o[:5]):
        put("q1230", f"fall{i + 1}", b); put("q1230", f"fall{i + 1}_mwh", ch[b]); put("q1230", f"fall{i + 1}_pct", pct(g[b]["2025"], g[b]["2023"])); put("q1230", f"fall{i + 1}_2023", g[b]["2023"])
    gr = order(ch)
    put("q1230", "rise1", gr[0]); put("q1230", "rise1_mwh", ch[gr[0]]); put("q1230", "sum_fall_mwh", sum(fell.values()))


# ---------------- BL3. Data, money and trade
def q1231():
    mx = collections.defaultdict(float); cnt = collections.Counter()
    for r in rows("large_load_public"):
        if r["row_kind"] == "mw" and flt(r["mw"]):
            st = r["state"]; cnt[st] += 1
            k = (st, r["parties"]); mx[k] = max(mx[k], float(r["mw"]))
    mw = collections.defaultdict(float); ent = collections.Counter()
    for (st, p), v in mx.items():
        mw[st] += v; ent[st] += 1
    single = {s: c for s, c in cnt.items() if "," not in s and s}
    o = order(single)
    for i, s in enumerate(o[:3]):
        put("q1231", f"rank{i + 1}", s); put("q1231", f"rank{i + 1}_statements", single[s]); put("q1231", f"rank{i + 1}_entities", ent[s]); put("q1231", f"rank{i + 1}_mw", mw[s])
    put("q1231", "statements_mw", sum(cnt.values())); put("q1231", "states_single", len(single)); put("q1231", "multi_state_statements", sum(c for s, c in cnt.items() if "," in s))
    tx = [float(r["mw"]) for r in rows("large_load_public") if r["row_kind"] == "mw" and r["state"] == o[0] and flt(r["mw"])]
    put("q1231", "rank1_max_statement_mw", max(tx)); put("q1231", "rank1_median_statement_mw", statistics.median(tx))
    om = order({s: mw[s] for s in single})
    put("q1231", "top_mw_state", om[0]); put("q1231", "top_mw", mw[om[0]])


def q1232():
    v = collections.defaultdict(dict)
    for r in rows("eurostat_nonhousehold_bands_annual"):
        if r["x_nrg_cons"] == "MWH_LT20":
            v[r["x_geo_code"]][r["ts_utc"][:4]] = float(r["value"])
    put("q1232", "prices_held", False); put("q1232", "eu_aggregate_held", "EU27_2020" in v)
    put("q1232", "countries_smallest_band_2025", sum(1 for g in v if "2025" in v[g]))


def q1233():
    c = collections.defaultdict(set)
    for r in rows("eia_coal_trade_price_annual"):
        p = r["entity"].split(":")
        if p[1] == "Exports" and r["ts_utc"][:4] in ("2015", "2025"):
            c[r["ts_utc"][:4]].add(p[3])
    put("q1233", "tonnage_held", False); put("q1233", "countries_priced_2015", len(c["2015"])); put("q1233", "countries_priced_2025", len(c["2025"]))


def q1234():
    e = {}; i = {}
    for r in rows("statcan_power_disposition_annual"):
        if r["entity"] == "statcan_pd:ca":
            if r["variable"] == "total_exports_of_electricity_to_the_united_states":
                e[r["ts_utc"][:4]] = float(r["value"])
            elif r["variable"] == "total_imports_of_electricity_from_the_united_states":
                i[r["ts_utc"][:4]] = float(r["value"])
    for y in sorted(e):
        put("q1234", f"exports_{y}", e[y])
    for y in sorted(i):
        put("q1234", f"imports_{y}", i[y])
    put("q1234", "max_year", top(e)); put("q1234", "min_year", top(e, False)); put("q1234", "vs_max_pct", pct(e["2025"], e[top(e)]))
    put("q1234", "net_2025", e["2025"] - i["2025"]); put("q1234", "years_imports_above", sum(1 for y in e if y in i and i[y] > e[y]))


def q1235():
    v = collections.defaultdict(dict)
    for r in rows("statcan_generation_class_annual"):
        p = r["entity"].split(":")
        if p[2] == "all" and r["variable"] in ("wind_power_turbine", "total_all_types_of_electricity_generation"):
            v[(p[1], r["variable"])][r["ts_utc"][:4]] = float(r["value"])
    w, t = v[("ca", "wind_power_turbine")], v[("ca", "total_all_types_of_electricity_generation")]
    for y in sorted(w):
        put("q1235", f"wind_share_{y}", 100 * w[y] / t[y]); put("q1235", f"wind_mwh_{y}", w[y])
    pv = {p: v[(p, "wind_power_turbine")]["2025"] for p, var in v if var == "wind_power_turbine" and p != "ca" and "2025" in v[(p, "wind_power_turbine")]}
    put("q1235", "top_province", top(pv)); put("q1235", "top_province_mwh", pv[top(pv)]); put("q1235", "top_province_share_of_ca", 100 * pv[top(pv)] / w["2025"])


# ---------------- BL4. Abroad
def q1236():
    v = collections.defaultdict(dict)
    for r in rows("desnz_uk_nations_electricity_annual"):
        if r["entity"].startswith("desnz:scotland:transfer_to_") or r["entity"] == "desnz:scotland:consumption_total":
            v[r["entity"].split(":")[2]][r["ts_utc"][:4]] = float(r["value"])
    for k in sorted(v):
        for y in ("2010", "2025"):
            if y in v[k]:
                put("q1236", f"{k}_{y}", v[k][y])
    e = v["transfer_to_england"]
    put("q1236", "england_change_pct", pct(e["2025"], e["2010"])); put("q1236", "england_max_year", top(e)); put("q1236", "england_max", e[top(e)])
    put("q1236", "england_over_consumption_2025", 100 * e["2025"] / v["consumption_total"]["2025"])


def q1237():
    v = collections.defaultdict(dict)
    for r in rows("desnz_regional_renewables_annual"):
        p = r["entity"].split(":")
        if p[2] == "solar":
            v[p[1]][r["ts_utc"][:4]] = float(r["value"])
    reg = {k: x["2025"] for k, x in v.items() if k not in ("uk", "england", "other_sites") and "2025" in x}
    o = order(reg)
    for i, k in enumerate(o[:3]):
        put("q1237", f"rank{i + 1}", k); put("q1237", f"rank{i + 1}_2025", reg[k]); put("q1237", f"rank{i + 1}_2015", v[k].get("2015", -1))
    put("q1237", "top_share_uk_2025", 100 * reg[o[0]] / v["uk"]["2025"]); put("q1237", "uk_2025", v["uk"]["2025"]); put("q1237", "uk_2015", v["uk"]["2015"])
    r15 = {k: x["2015"] for k, x in v.items() if k not in ("uk", "england", "other_sites") and "2015" in x}
    put("q1237", "top_2015", top(r15)); put("q1237", "regions", len(reg))


BR_REGION = {"ac": "N", "am": "N", "ap": "N", "pa": "N", "ro": "N", "rr": "N", "to": "N", "al": "NE", "ba": "NE", "ce": "NE", "ma": "NE", "pb": "NE", "pe": "NE", "pi": "NE",
             "rn": "NE", "se": "NE", "df": "CO", "go": "CO", "ms": "CO", "mt": "CO", "es": "SE", "mg": "SE", "rj": "SE", "sp": "SE", "pr": "S", "rs": "S", "sc": "S"}


def q1238():
    s = collections.defaultdict(float)
    for r in rows("epe_brazil_consumption_monthly"):
        if r["variable"] == "consumption" and r["ts_utc"][:4] in ("2015", "2025"):
            s[(r["entity"].split(":")[2], r["ts_utc"][:4])] += float(r["value"])
    reg = collections.defaultdict(float)
    for (st, y), v in s.items():
        reg[(BR_REGION[st], y)] += v
    rg = {k: reg[(k, "2025")] - reg[(k, "2015")] for k in ("N", "NE", "CO", "SE", "S")}
    o = order(rg)
    for k in ("N", "NE", "CO", "SE", "S"):
        put("q1238", f"region_{k}_2015", reg[(k, "2015")]); put("q1238", f"region_{k}_2025", reg[(k, "2025")]); put("q1238", f"region_{k}_pct", pct(reg[(k, "2025")], reg[(k, "2015")]))
    put("q1238", "top_region_abs", o[0]); put("q1238", "top_region_pct", top({k: pct(reg[(k, "2025")], reg[(k, "2015")]) for k in rg}))
    st = {x: s[(x, "2025")] - s[(x, "2015")] for x, y in s if y == "2015" and (x, "2025") in s}
    put("q1238", "top_state_abs", top(st)); put("q1238", "top_state_abs_mwh", st[top(st)])
    put("q1238", "brazil_2015", sum(reg[(k, "2015")] for k in rg)); put("q1238", "brazil_2025", sum(reg[(k, "2025")] for k in rg))


def q1239():
    v = collections.defaultdict(float)
    for r in rows("cbs_netherlands_electricity_monthly"):
        if r["variable"] in ("net_natural_gas", "net_production", "net_coal", "net_wind") and r["ts_utc"][:4] in ("2016", "2026") and r["ts_utc"][5:7] <= "07":
            v[(r["variable"], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2016", "2026"):
        put("q1239", f"gas_mwh_{y}", v[("net_natural_gas", y)]); put("q1239", f"production_mwh_{y}", v[("net_production", y)])
        put("q1239", f"gas_share_{y}", 100 * v[("net_natural_gas", y)] / v[("net_production", y)]); put("q1239", f"coal_share_{y}", 100 * v[("net_coal", y)] / v[("net_production", y)])
        put("q1239", f"wind_share_{y}", 100 * v[("net_wind", y)] / v[("net_production", y)])
    put("q1239", "gas_change_pct", pct(v[("net_natural_gas", "2026")], v[("net_natural_gas", "2016")]))


def q1240():
    v = collections.defaultdict(float)
    for r in rows("energy_charts_southeast_europe_daily"):
        if r["variable"] == "public_net_energy" and r["ts_utc"][:4] in ("2020", "2026") and r["ts_utc"][5:10] <= "10-22":
            c, t = r["entity"].split(":")[1:3]
            if t.endswith("_consumption"):
                continue
            y = r["ts_utc"][:4]; x = float(r["value"])
            v[(c, y, "all")] += x
            if t in ("fossil_brown_coal_lignite", "fossil_hard_coal"):
                v[(c, y, "coal")] += x
    for c in ("bg", "gr", "hu", "ro"):
        for y in ("2020", "2026"):
            put("q1240", f"coal_share_{c}_{y}", 100 * v[(c, y, "coal")] / v[(c, y, "all")]); put("q1240", f"coal_mwh_{c}_{y}", v[(c, y, "coal")])
    for y in ("2020", "2026"):
        put("q1240", f"coal_share_all_{y}", 100 * sum(v[(c, y, "coal")] for c in ("bg", "gr", "hu", "ro")) / sum(v[(c, y, "all")] for c in ("bg", "gr", "hu", "ro")))
    fall = {c: R2["q1240"][f"coal_share_{c}_2026"] - R2["q1240"][f"coal_share_{c}_2020"] for c in ("bg", "gr", "hu", "ro")}
    put("q1240", "most_fall", top(fall, False)); put("q1240", "most_fall_pts", fall[top(fall, False)])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1221, 1241)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBL.json")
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
    open(os.path.join(HERE, "count_check_bl.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
