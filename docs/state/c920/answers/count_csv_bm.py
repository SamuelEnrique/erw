"""Chain 920, Part BM, route 2: the headline figures of q1241 to q1260 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBM.json).

Written from questions_bm.md and the tables' shapes (runs/c920/explore_bm1.out to explore_bm4.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1241: EIA's fuel stocks at power plants, the electric power sector (98), petroleum liquids (PEL, thousand barrels), the end of
  July 2019 and 2026; the states (two-letter codes, Puerto Rico among them), not the US or the census regions.
- q1242: CAISO's curtailment: from 2026 the hourly MWh by reason, summed over solar and wind and every reason, by the local hour
  (America/Los_Angeles) of each interval's start, January to October 2026; the day totals (solar and wind) of January to October
  2021 and 2026 for the comparison.
- q1243: DfE Northern Ireland, the total's imports, exports and net imports, January to June 2018 and 2026.
- q1244: C&SD Hong Kong, consumption by domestic, commercial and industrial users, January to August 2019 and 2026; the most
  more in MWh.
- q1245: EMI's monthly table holds generation and demand by island, not by fuel: refused by name; the South Island's share of
  generation beside it.
- q1246: Census C30, value put in place, not seasonally adjusted, August 2019 and 2026: private electric, state and local
  power, federal power (public power is the two); the seasonally adjusted annual rates beside.
- q1247: EIA-860 (data year 2025), storage generators whose technology is Batteries, operating; the largest by nameplate MW;
  hours are the nameplate energy (MWh) over the nameplate power (MW).
- q1248: EIA's underground storage, total capacity (MMcf), the states' series N5290<state>2, July 2016 and July 2026.
- q1249: EIA's Electric Power Annual table 4.8, nuclear's capacity factor each month of 2025.
- q1250: EIA's US refinery utilization (MOPUEUS2), January to July 2026; the same month of 2019.
- q1251: October 2026 holds refiners' acquisition costs only, no streams: answered in part from September 2026, the newest
  month with streams; first purchase prices (domestic streams) and landed costs (imports) apart.
- q1252: EIA's LNG exports by terminal: the export price weighted by each terminal's volume, terminals with both, September
  2025 and 2026.
- q1253: EIA-411's last release (November 2016): winter capacity margins of the assessment areas, the winter beginning in
  October 2025 against the newest winter held; the contiguous US and EIA's Balance of Eastern Region apart.
- q1254: Energy Trends 6.1, solar photovoltaics generated, April to June 2016 and 2026, over all generating companies'
  generation in Energy Trends 5.1 (a second table).
- q1255: Energy Trends 4.1, imports of liquefied natural gas, April to June 2019 and 2026, against all imports.
- q1256: SFOE, nuclear generation over national generation, January to August 2019 and 2026 (2026 provisional).
- q1257: DOSM, local consumption, commercial and domestic (the two make local consumption), January to June 2019 and 2026;
  the fastest in percent.
- q1258: BCRP's table holds production by department, not by source: refused by name; the total beside it.
- q1259: Eurostat, inland consumption observed, January to September 2021 and 2026, the EU countries holding all nine months
  of both; the most less in MWh, and in percent beside.
- q1260: Eurostat, Germany's brown coal (C0200), production (IPRD), tonnes; 2026 is held to July, so January to July of each
  year (answered in part).
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bm_cache.json"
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
import re
from zoneinfo import ZoneInfo


def flt(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def top(d, high=True):
    return sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))[0]


def order(d, high=True):
    return sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))


def mon_sum(t, keep, y, m_last):
    """sum of value over months 01..m_last of year y for rows passing keep; also the months seen."""
    s = 0.0; ms = set()
    for r in rows(t):
        if r["ts_utc"][:4] == y and r["ts_utc"][5:7] <= m_last and keep(r):
            s += float(r["value"]); ms.add(r["ts_utc"][:7])
    return s, len(ms)


# ---------------- BM1. Winter, the holidays and the home
def q1241():
    v = collections.defaultdict(dict)
    for r in rows("eia_power_fuel_stocks_monthly"):
        p = r["entity"].split(":")
        if p[2] == "98" and p[3] == "PEL" and r["ts_utc"][:7] in ("2019-07", "2026-07"):
            v[p[1]][r["ts_utc"][:4]] = float(r["value"])
    st = {k: x for k, x in v.items() if len(k) == 2 and k != "US"}
    s26 = {k: x["2026"] for k, x in st.items() if "2026" in x}
    o = order(s26)
    for i, k in enumerate(o[:5]):
        put("q1241", f"rank{i + 1}", k); put("q1241", f"rank{i + 1}_kbbl_2026", s26[k]); put("q1241", f"rank{i + 1}_kbbl_2019", st[k].get("2019", -1))
    put("q1241", "us_kbbl_2026", v["US"]["2026"]); put("q1241", "us_kbbl_2019", v["US"]["2019"]); put("q1241", "us_change_pct", pct(v["US"]["2026"], v["US"]["2019"]))
    put("q1241", "top_share_us_2026", 100 * s26[o[0]] / v["US"]["2026"]); put("q1241", "states_2026", len(s26))
    s19 = {k: x["2019"] for k, x in st.items() if "2019" in x}
    put("q1241", "top_2019", top(s19))


def q1242():
    tz = ZoneInfo("America/Los_Angeles")
    h = collections.defaultdict(float); day = collections.defaultdict(float)
    for r in rows("caiso_curtailment_intervals"):
        v = r["variable"]; y = r["ts_utc"][:4]; m = r["ts_utc"][5:7]
        if v.endswith("_day_mwh") and y in ("2021", "2026") and m <= "10":
            day[(y, v.split("_")[1])] += float(r["value"])
        elif v.endswith("_mwh") and not v.endswith("_day_mwh") and y == "2026":
            t = datetime.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).astimezone(tz)
            if t.year == 2026 and t.month <= 10:
                h[t.hour] += float(r["value"])
    hi = top(h)
    put("q1242", "top_hour_local", hi); put("q1242", "top_hour_mwh", h[hi]); put("q1242", "hourly_total_2026", sum(h.values()))
    put("q1242", "top_hour_share", 100 * h[hi] / sum(h.values())); put("q1242", "hours_10_to_15_share", 100 * sum(h[k] for k in range(10, 16)) / sum(h.values()))
    put("q1242", "night_mwh_20_to_5", sum(h[k] for k in list(range(20, 24)) + list(range(0, 6))))
    for y in ("2021", "2026"):
        put("q1242", f"solar_day_mwh_{y}", day[(y, "solar")]); put("q1242", f"wind_day_mwh_{y}", day[(y, "wind")])
        put("q1242", f"total_day_mwh_{y}", day[(y, "solar")] + day[(y, "wind")])
    put("q1242", "total_change_pct", pct(day[("2026", "solar")] + day[("2026", "wind")], day[("2021", "solar")] + day[("2021", "wind")]))


def q1243():
    v = collections.defaultdict(float)
    for r in rows("dfe_ni_electricity_monthly"):
        if r["entity"] == "dfe_ni:gb-nir:total" and r["ts_utc"][:4] in ("2018", "2026") and r["ts_utc"][5:7] <= "06":
            v[(r["variable"], r["ts_utc"][:4])] += float(r["value"])
    for (var, y), x in sorted(v.items()):
        put("q1243", f"{var}_{y}", x)
    put("q1243", "imports_change_pct", pct(v[("imports", "2026")], v[("imports", "2018")]))
    put("q1243", "net_imports_share_2026", 100 * v[("net_imports", "2026")] / (v[("renewable_generation", "2026")] + v[("non_renewable_generation", "2026")] + v[("net_imports", "2026")]))


def q1244():
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows("censtatd_hk_electricity"):
        if r["variable"] in ("consumption_domestic", "consumption_commercial", "consumption_industrial", "consumption_total", "consumption_street_lighting") \
                and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "08":
            v[(r["variable"], r["ts_utc"][:4])] += float(r["value"]); n[(r["variable"], r["ts_utc"][:4])] += 1
    g = {k: v[(f"consumption_{k}", "2026")] - v[(f"consumption_{k}", "2019")] for k in ("domestic", "commercial", "industrial")}
    for k in ("domestic", "commercial", "industrial", "total"):
        put("q1244", f"{k}_2019", v[(f"consumption_{k}", "2019")]); put("q1244", f"{k}_2026", v[(f"consumption_{k}", "2026")])
        put("q1244", f"{k}_change_pct", pct(v[(f"consumption_{k}", "2026")], v[(f"consumption_{k}", "2019")]))
    put("q1244", "most_more", top(g)); put("q1244", "most_more_mwh", g[top(g)]); put("q1244", "months_2026", n[("consumption_total", "2026")])


def q1245():
    v = collections.defaultdict(float)
    for r in rows("emi_nz_generation_demand_monthly"):
        if r["variable"] == "generation" and r["ts_utc"][:4] in ("2015", "2026") and r["ts_utc"][5:7] <= "09":
            v[(r["entity"], r["ts_utc"][:4])] += float(r["value"])
    put("q1245", "fuel_held", False)
    for y in ("2015", "2026"):
        put("q1245", f"generation_nz_{y}", v[("emi:nz", y)]); put("q1245", f"south_island_share_{y}", 100 * v[("emi:si", y)] / v[("emi:nz", y)])


# ---------------- BM2. Plants, fuel and building
def q1246():
    v = {}
    for r in rows("census_c30_construction_monthly"):
        if r["ts_utc"][:7] in ("2019-08", "2026-08") and r["entity"] in ("census_c30:private:electric", "census_c30:public:power", "census_c30:state_local:power",
                                                                        "census_c30:federal:power", "census_c30:private:power_inc_gas_and_oil", "census_c30:private:data_center"):
            v[(r["entity"].split(":", 1)[1], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    parts = ("private:electric", "state_local:power", "federal:power")
    for k in parts + ("public:power", "private:power_inc_gas_and_oil", "private:data_center"):
        for y in ("2019", "2026"):
            put("q1246", f"{k}_{y}", v[(k, "value_put_in_place", y)]); put("q1246", f"{k}_saar_{y}", v[(k, "value_put_in_place_saar", y)])
        put("q1246", f"{k}_change_pct", pct(v[(k, "value_put_in_place", "2026")], v[(k, "value_put_in_place", "2019")]))
    tot = {y: v[("private:electric", "value_put_in_place", y)] + v[("public:power", "value_put_in_place", y)] for y in ("2019", "2026")}
    put("q1246", "electric_total_2019", tot["2019"]); put("q1246", "electric_total_2026", tot["2026"]); put("q1246", "electric_total_change_pct", pct(tot["2026"], tot["2019"]))
    g = {k: v[(k, "value_put_in_place", "2026")] - v[(k, "value_put_in_place", "2019")] for k in parts}
    gp = {k: pct(v[(k, "value_put_in_place", "2026")], v[(k, "value_put_in_place", "2019")]) for k in parts}
    put("q1246", "most_grown_usd", top(g)); put("q1246", "most_grown_pct", top(gp))


def q1247():
    b = []
    for r in rows("eia860_storage_generators"):
        mw = flt(r["capacity_mw"]); e = flt(r["x_nameplate_energy_capacity_mwh"])
        if mw and r["x_technology"] == "Batteries":
            b.append((mw, r["entity_id"], r))
    op = sorted([x for x in b if x[2]["status"] == "operating"], key=lambda x: (-x[0], x[1]))
    o = op[0][2]
    put("q1247", "largest_id", o["entity_id"]); put("q1247", "largest_name", o["name"]); put("q1247", "largest_state", o["x_state"]); put("q1247", "largest_mw", op[0][0])
    put("q1247", "largest_mwh", flt(o["x_nameplate_energy_capacity_mwh"])); put("q1247", "largest_hours", flt(o["x_nameplate_energy_capacity_mwh"]) / op[0][0])
    put("q1247", "largest_year", o["x_operating_year"]); put("q1247", "operating_batteries", len(op))
    put("q1247", "second_name", op[1][2]["name"]); put("q1247", "second_mw", op[1][0])
    hrs = [flt(x[2]["x_nameplate_energy_capacity_mwh"]) / x[0] for x in op if flt(x[2]["x_nameplate_energy_capacity_mwh"])]
    put("q1247", "median_hours_operating", statistics.median(hrs))
    allb = sorted(b, key=lambda x: (-x[0], x[1]))
    put("q1247", "largest_any_status_name", allb[0][2]["name"]); put("q1247", "largest_any_status_mw", allb[0][0]); put("q1247", "largest_any_status", allb[0][2]["status"])


def q1248():
    v = collections.defaultdict(dict)
    for r in rows("eia_gas_storage_capacity_monthly"):
        m = re.fullmatch(r"eia_gas_storage_capacity:N5290([A-Z]{2})2", r["entity"])
        if m and r["variable"] == "total_capacity" and r["ts_utc"][:7] in ("2016-07", "2026-07"):
            v[m.group(1)][r["ts_utc"][:4]] = float(r["value"])
    st = {k: x["2026"] - x["2016"] for k, x in v.items() if k != "US" and "2016" in x and "2026" in x}
    o = order(st)
    for i, k in enumerate(o[:3]):
        put("q1248", f"rank{i + 1}", k); put("q1248", f"rank{i + 1}_mmcf_added", st[k]); put("q1248", f"rank{i + 1}_2016", v[k]["2016"]); put("q1248", f"rank{i + 1}_2026", v[k]["2026"])
    put("q1248", "most_lost", o[-1]); put("q1248", "most_lost_mmcf", st[o[-1]]); put("q1248", "states", len(st))
    put("q1248", "us_2016", v["US"]["2016"]); put("q1248", "us_2026", v["US"]["2026"]); put("q1248", "us_change_mmcf", v["US"]["2026"] - v["US"]["2016"])


def q1249():
    c = {}
    for r in rows("eia_capacity_factors_monthly"):
        if r["entity"] == "eia_epa_cf:nuclear:all" and r["variable"] == "capacity_factor" and r["ts_utc"][:4] == "2025":
            c[r["ts_utc"][:7]] = float(r["value"])
    lo, hi = top(c, False), top(c)
    for m in sorted(c):
        put("q1249", f"cf_{m}", c[m])
    put("q1249", "low_month", lo); put("q1249", "high_month", hi); put("q1249", "low_cf", c[lo]); put("q1249", "high_cf", c[hi]); put("q1249", "mean_cf", statistics.mean(c.values()))


def q1250():
    u = {}
    for r in rows("eia_refinery_utilization_monthly"):
        if r["entity"] == "eia_refinery_utilization:MOPUEUS2" and r["variable"] == "utilization" and r["ts_utc"][:4] in ("2019", "2026"):
            u[r["ts_utc"][:7]] = float(r["value"])
    m26 = {m: x for m, x in u.items() if m[:4] == "2026" and m[5:7] <= "07"}
    hi = top(m26)
    put("q1250", "top_month", hi); put("q1250", "top_util", m26[hi]); put("q1250", "same_month_2019", u["2019" + hi[4:]])
    put("q1250", "low_month", top(m26, False)); put("q1250", "low_util", m26[top(m26, False)]); put("q1250", "months_2026", len(m26))
    put("q1250", "mean_2026", statistics.mean(m26.values())); put("q1250", "mean_2019_same", statistics.mean(u[f"2019-{m[5:7]}"] for m in m26))


# ---------------- BM3. Money and trade
def q1251():
    p = {}; months = collections.defaultdict(set)
    for r in rows("eia_crude_stream_prices"):
        if r["variable"] in ("first_purchase_price", "landed_cost"):
            months[r["ts_utc"][:7]].add(r["variable"])
            if r["ts_utc"][:7] == "2026-09":
                p[(r["variable"], r["node"])] = float(r["value"])
    oct_ = any(m == "2026-10" for m in months)
    put("q1251", "streams_held_2026_10", oct_)
    fp = {k[1]: x for k, x in p.items() if k[0] == "first_purchase_price"}; lc = {k[1]: x for k, x in p.items() if k[0] == "landed_cost"}
    put("q1251", "fp_high", top(fp)); put("q1251", "fp_high_usd", fp[top(fp)]); put("q1251", "fp_low", top(fp, False)); put("q1251", "fp_low_usd", fp[top(fp, False)])
    put("q1251", "fp_gap_usd", fp[top(fp)] - fp[top(fp, False)]); put("q1251", "fp_streams", len(fp))
    put("q1251", "lc_high", top(lc)); put("q1251", "lc_high_usd", lc[top(lc)]); put("q1251", "lc_low", top(lc, False)); put("q1251", "lc_low_usd", lc[top(lc, False)]); put("q1251", "lc_streams", len(lc))
    put("q1251", "wti_usd", fp["West Texas Intermediate"])


def q1252():
    vol = collections.defaultdict(dict); pr = collections.defaultdict(dict)
    for r in rows("eia_lng_exports_monthly"):
        if r["ts_utc"][:7] in ("2025-09", "2026-09"):
            term = r["entity"].split("_")[3].split("-")[0][1:]
            (vol if r["variable"] == "export_volume" else pr)[r["ts_utc"][:4]][term] = float(r["value"])
    for y in ("2025", "2026"):
        both = [t for t in pr[y] if t in vol[y] and vol[y][t] > 0]
        put("q1252", f"price_weighted_{y}", sum(pr[y][t] * vol[y][t] for t in both) / sum(vol[y][t] for t in both))
        put("q1252", f"volume_priced_{y}", sum(vol[y][t] for t in both)); put("q1252", f"volume_all_{y}", sum(vol[y].values())); put("q1252", f"terminals_priced_{y}", len(both))
        put("q1252", f"price_high_{y}", top(pr[y])); put("q1252", f"price_low_{y}", top(pr[y], False))
    put("q1252", "change_pct", pct(R2["q1252"]["price_weighted_2026"], R2["q1252"]["price_weighted_2025"]))


def q1253():
    w = collections.defaultdict(dict)
    for r in rows("eia411_capacity_margins_annual"):
        if r["variable"] == "winter_capacity_margin":
            w[r["entity"].split(":")[1]][r["ts_utc"][:4]] = float(r["value"])
    newest = max(y for a in w.values() for y in a)
    ch = {a: x[newest] - x["2025"] for a, x in w.items() if "2025" in x and newest in x and a not in ("contiguous_u_s", "balance_of_eastern_region")}
    o = order(ch, False)
    put("q1253", "newest_winter", newest); put("q1253", "areas", len(ch)); put("q1253", "most_shrink", o[0]); put("q1253", "most_shrink_pts", ch[o[0]])
    put("q1253", "most_shrink_2025", w[o[0]]["2025"]); put("q1253", f"most_shrink_{newest}", w[o[0]][newest])
    put("q1253", "us_2025", w["contiguous_u_s"]["2025"]); put("q1253", f"us_{newest}", w["contiguous_u_s"][newest])
    put("q1253", "thinnest_newest", top({a: w[a][newest] for a in ch}, False)); put("q1253", "thinnest_newest_pct", min(w[a][newest] for a in ch))


def q1254():
    v = {}
    for r in rows("desnz_uk_renewables_quarterly"):
        if r["entity"] == "desnz_et61:solar_photovoltaics" and r["ts_utc"][:7] in ("2016-04", "2026-04"):
            v[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    t = {}
    for r in rows("desnz_uk_electricity_quarterly"):
        if r["entity"] == "desnz_et51:all_generating_companies:total_all_generating_companies" and r["variable"] == "generated" and r["ts_utc"][:7] in ("2016-04", "2026-04"):
            t[r["ts_utc"][:4]] = float(r["value"])
    for y in ("2016", "2026"):
        put("q1254", f"solar_mwh_{y}", v[("generated", y)]); put("q1254", f"solar_mw_{y}", v[("capacity", y)]); put("q1254", f"all_generated_{y}", t[y])
        put("q1254", f"solar_share_{y}", 100 * v[("generated", y)] / t[y])
    put("q1254", "solar_change_pct", pct(v[("generated", "2026")], v[("generated", "2016")]))


def q1255():
    v = {}
    for r in rows("desnz_uk_gas_quarterly"):
        if r["ts_utc"][:7] in ("2019-04", "2026-04") and r["variable"] in ("imports", "imports_of_liquefied_natural_gas", "total_supply", "indigenous_production", "total_demand"):
            v[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2019", "2026"):
        put("q1255", f"lng_{y}", v[("imports_of_liquefied_natural_gas", y)]); put("q1255", f"imports_{y}", v[("imports", y)])
        put("q1255", f"lng_share_imports_{y}", 100 * v[("imports_of_liquefied_natural_gas", y)] / v[("imports", y)])
        put("q1255", f"production_{y}", v[("indigenous_production", y)]); put("q1255", f"demand_{y}", v[("total_demand", y)])
    put("q1255", "lng_change_pct", pct(v[("imports_of_liquefied_natural_gas", "2026")], v[("imports_of_liquefied_natural_gas", "2019")]))


# ---------------- BM4. Abroad
def q1256():
    v = collections.defaultdict(float)
    for r in rows("bfe_switzerland_electricity_monthly"):
        if r["variable"] in ("nuclear_generation", "national_generation") and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "08":
            v[(r["variable"], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2019", "2026"):
        put("q1256", f"nuclear_{y}", v[("nuclear_generation", y)]); put("q1256", f"generation_{y}", v[("national_generation", y)])
        put("q1256", f"nuclear_share_{y}", 100 * v[("nuclear_generation", y)] / v[("national_generation", y)])
    put("q1256", "nuclear_change_pct", pct(v[("nuclear_generation", "2026")], v[("nuclear_generation", "2019")]))


def q1257():
    v = collections.defaultdict(float)
    for r in rows("dosm_malaysia_electricity_monthly"):
        if r["variable"] in ("consumption_local", "consumption_local_commercial", "consumption_local_domestic") and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "06":
            v[(r["variable"], r["ts_utc"][:4])] += float(r["value"])
    s = {}
    for y in ("2019", "2026"):
        s[("commercial", y)] = v[("consumption_local_commercial", y)]; s[("domestic", y)] = v[("consumption_local_domestic", y)]; s[("local", y)] = v[("consumption_local", y)]
    g = {k: pct(s[(k, "2026")], s[(k, "2019")]) for k in ("commercial", "domestic")}
    for k in ("commercial", "domestic", "local"):
        put("q1257", f"{k}_2019", s[(k, "2019")]); put("q1257", f"{k}_2026", s[(k, "2026")]); put("q1257", f"{k}_change_pct", pct(s[(k, "2026")], s[(k, "2019")]))
    put("q1257", "fastest", top(g)); put("q1257", "two_sectors_make_local", all(abs(s[("commercial", y)] + s[("domestic", y)] - s[("local", y)]) < 1 for y in ("2019", "2026")))


def q1258():
    v = collections.defaultdict(float)
    for r in rows("bcrp_peru_electricity_monthly"):
        if r["entity"] == "bcrp_pe:total" and r["ts_utc"][:4] in ("2016", "2026") and r["ts_utc"][5:7] <= "06":
            v[r["ts_utc"][:4]] += float(r["value"])
    put("q1258", "source_held", False); put("q1258", "production_2016", v["2016"]); put("q1258", "production_2026", v["2026"]); put("q1258", "change_pct", pct(v["2026"], v["2016"]))


EU = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK")


def q1259():
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eurostat_gas_balance_monthly"):
        g = r["entity"].split(":")[1]
        if r["variable"] == "inland_consumption_observed" and r["ts_utc"][:4] in ("2021", "2026") and r["ts_utc"][5:7] <= "09" and (g in EU or g == "EU27_2020"):
            v[(g, r["ts_utc"][:4])] += float(r["value"]); n[(g, r["ts_utc"][:4])] += 1
    full = [g for g in EU if n[(g, "2021")] == 9 and n[(g, "2026")] == 9 and v[(g, "2021")] > 0]
    d = {g: v[(g, "2026")] - v[(g, "2021")] for g in full}; dp = {g: pct(v[(g, "2026")], v[(g, "2021")]) for g in full}
    o = order(d, False)
    for i, g in enumerate(o[:3]):
        put("q1259", f"fall{i + 1}", g); put("q1259", f"fall{i + 1}_mwh", d[g]); put("q1259", f"fall{i + 1}_pct", dp[g]); put("q1259", f"fall{i + 1}_2021", v[(g, "2021")])
    put("q1259", "most_fall_pct", top(dp, False)); put("q1259", "most_fall_pct_value", dp[top(dp, False)]); put("q1259", "countries", len(full))
    put("q1259", "countries_fell", sum(1 for g in full if d[g] < 0)); put("q1259", "eu_2021", v[("EU27_2020", "2021")]); put("q1259", "eu_2026", v[("EU27_2020", "2026")])
    put("q1259", "eu_change_pct", pct(v[("EU27_2020", "2026")], v[("EU27_2020", "2021")]))


def q1260():
    v = {}
    for r in rows("eurostat_solid_fuels_monthly"):
        if r["entity"] == "eurostat_sff:DE:C0200" and r["variable"] == "flow:IPRD":
            v[r["ts_utc"][:7]] = float(r["value"])
    m26 = sorted(m for m in v if m[:4] == "2026"); mm = [m[5:7] for m in m26]
    put("q1260", "months_2026", len(m26)); put("q1260", "last_month_2026", m26[-1])
    tot = {}
    for y in range(2016, 2027):
        ks = [f"{y}-{m}" for m in mm]
        if all(k in v for k in ks):
            tot[str(y)] = sum(v[k] for k in ks); put("q1260", f"lignite_t_{y}", tot[str(y)])
    put("q1260", "change_pct", pct(tot["2026"], tot["2016"])); put("q1260", "change_vs_2025_pct", pct(tot["2026"], tot["2025"])); put("q1260", "least_year", top(tot, False))
    put("q1260", "may_equals_june_2026", v["2026-05"] == v["2026-06"])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1241, 1261)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBM.json")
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
    open(os.path.join(HERE, "count_check_bm.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
