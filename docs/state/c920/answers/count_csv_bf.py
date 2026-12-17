"""Chain 920, Part BF, route 2: the headline figures of q1101 to q1120 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBF.json).

Written from questions_bf.md and the tables' shapes (runs/c920/shapes_bf1.txt, shapes_bf2.txt, vars_bf.txt, probe_bf1.out,
probe_bf2.out, read after the questions were committed) before route 1's code was written. Rounding is left to the sentences.
Refused as asked, by name:
- q1116: utility_service_territories holds the counties each utility serves, not their area; the utility in the most counties given.
- q1118: the CER's months hold Canada's trade with the US as a whole; by province only exports, by year (to 2025). Canada's
  imports from the US, January to July, given.
- q1120: DOSM's table holds Malaysia's use at home, in commerce and in all, not industry by name; the local use, the homes'
  and commerce's given. Local use is the homes' and commerce's sum exactly (2026), so DOSM's commerce holds industry too.
Answered in part, by name:
- q1107 to q1110, q1117: EIA-860's lists are its annual of data year 2025 (read October 2026), not a list of October 2026.
- q1115: LBNL's projects end with 2024 (its update of 2025); 2024 against 2014 and 2015 given, PV only.
And by rule:
- q1101: GFZ's Kp, 1 January to 21 October (UTC) of each year; the year's highest three-hour Kp.
- q1102: USCRN's monthly mean daily radiation, January to September, the day-weighted mean; stations holding 2026 and at least
  five such years.
- q1103: the hourly temperature at each station, 1 January to 6 November (UTC) of each year.
- q1104: EIA's US crude at tank farms and pipelines (MCRSFUS1), end of July.
- q1105, q1106: Central time (the US daylight rule); SPP's day-ahead clearing prices of its region SPP (SWPW, in the files
  from April 2026, kept apart), the mean of the hours; ERCOT's planned
  day-ahead quantities, 3 September to 12 October 2026.
- q1107: generators on EIA-860's Operable sheet whose first energy source is natural gas.
- q1108: batteries on the Operable sheet; beside solar means at a plant that also holds a generator on the solar Operable sheet.
- q1109: onshore turbines on the Operable sheet, the turbine-weighted mean hub height; states with 100 turbines or more.
- q1111: ORNL's EHA units (the fleet in operation, its edition of 2026); 100 years or more means first year 1926 or before.
- q1112: EPA NEEDS' active units whose fuels include natural gas; older than 50 years means on line 1975 or before.
- q1117: coal boilers operating in EIA-860 (2025) and the SO2 controls each names (operating); scrubbers are EIA's FGD codes
  SP, SD, TR, VE, CD, JB, PA, MA; capacity from EIA-860M's coal generators of October 2026, linked by plant and generator.
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bf_cache.json"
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




import statistics

COAL = ("BIT", "SUB", "LIG", "RC", "WC", "ANT", "SGC")
FGD = ("SP", "SD", "TR", "VE", "CD", "JB", "PA", "MA")   # EIA-860's flue gas desulfurization (scrubber) codes; DSI, LIJ and the rest are not scrubbers


def flt(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def central(ts):
    """a UTC timestamp 'YYYY-MM-DDTHH:MM:SSZ' as the US Central local date-time string, by the US daylight rule of 2007 on."""
    import datetime
    t = datetime.datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")
    y = t.year
    mar = datetime.datetime(y, 3, 8 + (6 - datetime.date(y, 3, 8).weekday()) % 7, 8)
    nov = datetime.datetime(y, 11, 1 + (6 - datetime.date(y, 11, 1).weekday()) % 7, 7)
    off = 5 if mar <= t < nov else 6
    return (t - datetime.timedelta(hours=off)).strftime("%Y-%m-%d %H:%M")


# ---------------- BF1. The sky, the cold and the oil in store
def q1101():
    mx = {}
    for r in rows("gfz_kp_index_3h"):
        d = r["ts_utc"][5:10]
        if not ("01-01" <= d <= "10-21") or not r["value"]:
            continue
        y = r["ts_utc"][:4]; v = float(r["value"])
        if y not in mx or v > mx[y][0]:
            mx[y] = (v, r["ts_utc"][:16])
    m = {y: mx[y][0] for y in mx}
    put("q1101", "max_kp_2026", m["2026"]); put("q1101", "max_kp_2026_first_ts", mx["2026"][1])
    put("q1101", "years", len(m)); put("q1101", "first_year", min(m))
    put("q1101", "years_stronger_than_2026", sum(1 for y in m if m[y] > m["2026"]))
    put("q1101", "years_equal_to_2026", sum(1 for y in m if m[y] == m["2026"] and y != "2026"))
    for y in ("2024", "2025"):
        put("q1101", f"max_kp_{y}", m[y])
    put("q1101", "strongest_year", ranks(m, "2026")[1]); put("q1101", "max_kp_all", max(m.values()))


def q1102():
    mon = collections.defaultdict(dict); name = {}
    for r in rows("noaa_uscrn_solar_monthly"):
        if r["value"] and "01" <= r["ts_utc"][5:7] <= "09":
            mon[r["entity"]][r["ts_utc"][:7]] = float(r["value"]); name[r["entity"]] = (r["node"], r["geo"])
    tops = []; best = None; n26 = 0
    for e in sorted(mon):
        m = ytd_rate(mon[e], "09")
        if "2026" not in m or len(m) < 5:
            continue
        n26 += 1
        rk, top = ranks(m, "2026")
        if rk == 1:
            tops.append(e)
        if best is None or m["2026"] > best[1]:
            best = (e, m["2026"])
    put("q1102", "stations_2026_with_5_years", n26); put("q1102", "stations_sunniest_2026", len(tops))
    put("q1102", "sunniest_2026_names", "; ".join(name[e][0] for e in tops))
    put("q1102", "highest_2026_station", name[best[0]][0]); put("q1102", "highest_2026_mj_m2_day", best[1])


def q1103():
    mn = {}
    for r in rows("noaa_station_weather_hourly"):
        if r["variable"] != "temperature_f" or not r["value"]:
            continue
        d = r["ts_utc"][5:10]
        if not ("01-01" <= d <= "11-06"):
            continue
        y = r["ts_utc"][:4]; v = float(r["value"])
        k = (v, r["ts_utc"][:16], r["entity"])
        if y not in mn or k < mn[y][0]:
            mn[y] = (k, r["node"], r["ba"], r["geo"])
    for y in sorted(mn):
        put("q1103", f"min_f_{y}", mn[y][0][0])
    put("q1103", "min_2026_ts", mn["2026"][0][1]); put("q1103", "min_2026_station", mn["2026"][1])
    put("q1103", "min_2026_ba", mn["2026"][2]); put("q1103", "min_2026_geo", mn["2026"][3])
    m = {y: mn[y][0][0] for y in mn}
    put("q1103", "rank_2026_coldest", ranks(m, "2026", high=False)[0]); put("q1103", "coldest_year", ranks(m, "2026", high=False)[1])
    put("q1103", "years", len(m))


def q1104():
    m = {}
    for r in rows("eia_crude_tank_farm_stocks_monthly"):
        if r["entity"].endswith(":MCRSFUS1") and r["ts_utc"][5:7] == "07" and r["value"]:
            m[r["ts_utc"][:4]] = float(r["value"])
    series_years("q1104", m, "us_july_kbbl")
    put("q1104", "rank_2026_high", ranks(m, "2026")[0]); put("q1104", "rank_2026_low", ranks(m, "2026", high=False)[0])
    put("q1104", "highest_year", ranks(m, "2026")[1]); put("q1104", "lowest_year", ranks(m, "2026", high=False)[1])
    put("q1104", "change_vs_2025_pct", pct(m["2026"], m["2025"]))


def q1105():
    s = collections.defaultdict(list)
    for r in rows("spp_as_prices"):
        if not r["value"]:
            continue
        c = central(r["ts_utc"])
        if c[:7] in ("2025-09", "2026-09"):
            reg = r["entity"].split(":")[1]
            s[(r["variable"].replace("as_price_dam_", "") + ("" if reg == "SPP" else "_" + reg), c[:4])].append(float(r["value"]))
    for (v, y), x in sorted(s.items()):
        put("q1105", f"{v}_mean_{y}", sum(x) / len(x)); put("q1105", f"{v}_hours_{y}", len(x))
    for v in ("regup", "regdn"):
        a = s[(v, "2026")]; b = s[(v, "2025")]
        put("q1105", f"{v}_change_pct", pct(sum(a) / len(a), sum(b) / len(b)))


def q1106():
    s = collections.defaultdict(list)
    for r in rows("ercot_as_quantities"):
        c = central(r["ts_utc"])
        if "2026-09-03" <= c[:10] <= "2026-10-12" and r["value"]:
            s[r["entity"].split(":")[1]].append(float(r["value"]))
    tot = 0.0
    for k in sorted(s):
        put("q1106", f"{k}_mean_mw", sum(s[k]) / len(s[k])); put("q1106", f"{k}_hours", len(s[k]))
        put("q1106", f"{k}_max_mw", max(s[k])); put("q1106", f"{k}_min_mw", min(s[k]))
        tot += sum(s[k]) / len(s[k])
    put("q1106", "all_services_mean_mw", tot)
    put("q1106", "largest_service", max(s, key=lambda k: (sum(s[k]) / len(s[k]), k)))


# ---------------- BF2. The plants that keep the lights on
def q1107():
    n = collections.Counter(); mw = collections.Counter(); st = collections.Counter()
    for r in rows("eia860_multifuel_generators"):
        if r["x_sheet"] != "Operable" or r["x_energy_source_1"] != "NG":
            continue
        c = float(r["capacity_mw"] or 0)
        n["ng"] += 1; mw["ng"] += c
        if r["x_switch_between_oil_and_natural_gas"] == "Y":
            n["switch"] += 1; mw["switch"] += c
            if r["x_switch_when_operating"] == "Y":
                n["running"] += 1; mw["running"] += c; st[r["x_state"]] += c
    for k in ("ng", "switch", "running"):
        put("q1107", f"{k}_generators", n[k]); put("q1107", f"{k}_mw", mw[k])
    put("q1107", "running_share_of_switch_mw_pct", 100 * mw["running"] / mw["switch"])
    top = sorted(st, key=lambda s: (-st[s], s))
    for i, s in enumerate(top[:3]):
        put("q1107", f"top{i + 1}_state", s); put("q1107", f"top{i + 1}_state_mw", st[s])


def q1108():
    solar = {r["x_plant_code"] for r in rows("eia860_solar_generators") if r["x_sheet"] == "Operable"}
    mwh = collections.Counter(); mw = collections.Counter(); co = 0.0; n = 0
    for r in rows("eia860_storage_generators"):
        if r["x_sheet"] != "Operable" or r["x_technology"] != "Batteries":
            continue
        e = float(r["x_nameplate_energy_capacity_mwh"] or 0)
        n += 1; mwh[r["x_state"]] += e; mw[r["x_state"]] += float(r["capacity_mw"] or 0)
        if r["x_plant_code"] in solar:
            co += e
    us = sum(mwh.values())
    put("q1108", "batteries", n); put("q1108", "us_mwh", us); put("q1108", "us_mw", sum(mw.values()))
    put("q1108", "at_solar_plants_mwh", co); put("q1108", "at_solar_plants_pct", 100 * co / us)
    mw2 = collections.Counter(); e2 = collections.Counter()
    for r in rows("eia860m_operating_generators"):
        if r["technology"] == "Batteries":
            mw2[r["state"]] += float(r["nameplate_mw"] or 0); e2[r["state"]] += float(r["energy_capacity_mwh"] or 0)
    for s in ("CA", "TX", "AZ"):
        put("q1108", f"m860_{s}_mw", mw2[s]); put("q1108", f"m860_{s}_mwh", e2[s]); put("q1108", f"m860_{s}_hours", e2[s] / mw2[s])
    put("q1108", "m860_us_mw", sum(mw2.values())); put("q1108", "m860_us_mwh", sum(e2.values()))
    top = sorted(mwh, key=lambda s: (-mwh[s], s))
    for i, s in enumerate(top[:3]):
        put("q1108", f"top{i + 1}_state", s); put("q1108", f"top{i + 1}_mwh", mwh[s]); put("q1108", f"top{i + 1}_mw", mw[s])
        put("q1108", f"top{i + 1}_share_pct", 100 * mwh[s] / us)


def q1109():
    h = collections.Counter(); t = collections.Counter(); tall = None
    for r in rows("eia860_wind_generators"):
        if r["x_sheet"] != "Operable" or r["x_technology"] != "Onshore Wind Turbine":
            continue
        hh = flt(r["x_turbine_hub_height_feet"]); nt = flt(r["x_number_of_turbines"])
        if not hh or not nt:
            continue
        h[r["x_state"]] += hh * nt; t[r["x_state"]] += nt
        if tall is None or hh > tall[0]:
            tall = (hh, r["name"], r["x_state"])
    m = {s: h[s] / t[s] for s in t}
    put("q1109", "us_mean_hub_ft", sum(h.values()) / sum(t.values())); put("q1109", "turbines", sum(t.values()))
    big = {s: m[s] for s in m if t[s] >= 100}
    top = sorted(big, key=lambda s: (-big[s], s))
    for i, s in enumerate(top[:3]):
        put("q1109", f"top{i + 1}_state", s); put("q1109", f"top{i + 1}_mean_hub_ft", big[s]); put("q1109", f"top{i + 1}_turbines", t[s])
    low = sorted(big, key=lambda s: (big[s], s))[0]
    put("q1109", "lowest_state", low); put("q1109", "lowest_mean_hub_ft", big[low])
    put("q1109", "tallest_plant_hub_ft", tall[0]); put("q1109", "tallest_plant", tall[1]); put("q1109", "tallest_plant_state", tall[2])
    put("q1109", "states_100_turbines", len(big))


def q1110():
    tot = 0.0; bi = 0.0; st = collections.Counter(); y25 = [0.0, 0.0]; rep = 0
    for r in rows("eia860_solar_generators"):
        if r["x_sheet"] != "Operable" or r["x_technology"] != "Solar Photovoltaic":
            continue
        c = float(r["capacity_mw"] or 0); tot += c
        if r["x_bifacial"] in ("Y", "N"):
            rep += 1
        if r["x_operating_year"] == "2025":
            y25[0] += c
        if r["x_bifacial"] == "Y":
            bi += c; st[r["x_state"]] += c
            if r["x_operating_year"] == "2025":
                y25[1] += c
    put("q1110", "pv_mw", tot); put("q1110", "bifacial_mw", bi); put("q1110", "bifacial_pct", 100 * bi / tot)
    put("q1110", "generators_answering_bifacial", rep)
    put("q1110", "pv_mw_2025", y25[0]); put("q1110", "bifacial_mw_2025", y25[1]); put("q1110", "bifacial_pct_2025", 100 * y25[1] / y25[0])
    top = sorted(st, key=lambda s: (-st[s], s))
    for i, s in enumerate(top[:3]):
        put("q1110", f"top{i + 1}_state", s); put("q1110", f"top{i + 1}_bifacial_mw", st[s])


def q1111():
    u = [r for r in rows("ornl_eha_hydropower_units") if flt(r["first_year"])]
    o = min(int(float(r["first_year"])) for r in u)
    old = sorted((r for r in u if int(float(r["first_year"])) == o), key=lambda r: r["entity_id"])
    put("q1111", "oldest_year", o); put("q1111", "oldest_units", len(old))
    put("q1111", "oldest_names", "; ".join(r["name"] for r in old)); put("q1111", "oldest_owner", old[0]["plant_owner"])
    put("q1111", "oldest_mw", sum(float(r["capacity_mw"] or 0) for r in old))
    put("q1111", "oldest_county_fips", old[0]["county_fips"])
    c = [r for r in u if int(float(r["first_year"])) <= 1926]
    put("q1111", "units_1926_or_before", len(c)); put("q1111", "mw_1926_or_before", sum(float(r["capacity_mw"] or 0) for r in c))
    put("q1111", "units_with_year", len(u)); put("q1111", "units", sum(1 for _ in rows("ornl_eha_hydropower_units")))
    put("q1111", "plants_1926_or_before", len({r["eha_plant_id"] for r in c}))


def q1112():
    old = collections.Counter(); allg = collections.Counter()
    for r in rows("epa_needs_units"):
        if r["x_needs_sheet"] != "active" or "Natural Gas" not in r["x_fuels"]:
            continue
        s = r["geo"][3:]; c = float(r["capacity_mw"] or 0); allg[s] += c
        if flt(r["x_online_year"]) and int(float(r["x_online_year"])) <= 1975:
            old[s] += c
    put("q1112", "us_gas_mw", sum(allg.values())); put("q1112", "us_old_gas_mw", sum(old.values()))
    put("q1112", "us_old_pct", 100 * sum(old.values()) / sum(allg.values()))
    top = sorted(old, key=lambda s: (-old[s], s))
    for i, s in enumerate(top[:3]):
        put("q1112", f"top{i + 1}_state", s); put("q1112", f"top{i + 1}_old_mw", old[s]); put("q1112", f"top{i + 1}_old_pct_of_state", 100 * old[s] / allg[s]); put("q1112", f"top{i + 1}_all_mw", allg[s])
    o2 = collections.Counter(); a2 = collections.Counter(); st2 = collections.Counter()
    for r in rows("eia860m_operating_generators"):
        if r["technology_group"] == "natural_gas":
            c = float(r["nameplate_mw"] or 0); a2[r["state"]] += c
            if r["operating_year"] and int(r["operating_year"]) <= 1975:
                o2[r["state"]] += c
                if r["state"] == "NY":
                    st2[r["energy_source"]] += c
    for s in ("NY", "TX"):
        put("q1112", f"m860_{s}_old_mw", o2[s]); put("q1112", f"m860_{s}_all_mw", a2[s]); put("q1112", f"m860_{s}_old_pct", 100 * o2[s] / a2[s])
    put("q1112", "m860_us_old_mw", sum(o2.values())); put("q1112", "m860_us_all_mw", sum(a2.values())); put("q1112", "m860_us_old_pct", 100 * sum(o2.values()) / sum(a2.values()))
    put("q1112", "m860_NY_old_ng_primary_mw", st2["NG"])
    oil = 0.0
    for r in rows("epa_needs_units"):
        if r["x_needs_sheet"] == "active" and r["geo"] == "US-NY" and "Natural Gas" in r["x_fuels"] and "Oil" in r["x_fuels"] and r["x_plant_type"] == "O/G Steam" \
                and flt(r["x_online_year"]) and int(float(r["x_online_year"])) <= 1975:
            oil += float(r["capacity_mw"] or 0)
    put("q1112", "NY_old_steam_listing_oil_mw", oil)


# ---------------- BF3. What could be built, and who serves whom
def q1113():
    st = collections.Counter(); n = collections.Counter(); stat = collections.Counter()
    for r in rows("ornl_hydropower_pipeline"):
        if r["project_type"] != "PSH":
            continue
        c = float(r["capacity_mw"] or 0); st[r["state"]] += c; n[r["state"]] += 1; stat[r["status"]] += c
    put("q1113", "psh_projects", sum(n.values())); put("q1113", "psh_mw", sum(st.values()))
    for k in sorted(stat):
        put("q1113", f"psh_mw_{k}", stat[k])
    top = sorted(st, key=lambda s: (-st[s], s))
    for i, s in enumerate(top[:3]):
        put("q1113", f"top{i + 1}_state", s); put("q1113", f"top{i + 1}_mw", st[s]); put("q1113", f"top{i + 1}_projects", n[s])
    pm = collections.Counter(); pn = collections.Counter()
    for r in rows("ornl_hydropower_pipeline"):
        if r["project_type"] == "PSH":
            k = r["permit_status"].lower().replace(" ", "_"); pm[k] += float(r["capacity_mw"] or 0); pn[k] += 1
    for k in sorted(pm):
        put("q1113", f"permit_{k}_mw", pm[k]); put("q1113", f"permit_{k}_projects", pn[k])
    ps = [float(r["nameplate_mw"] or 0) for r in rows("eia860m_operating_generators") if r["technology"] == "Hydroelectric Pumped Storage"]
    put("q1113", "running_psh_mw", sum(ps)); put("q1113", "running_psh_generators", len(ps))


def q1114():
    R = list(rows("ornl_npd_potential"))
    b = max(R, key=lambda r: (float(r["capacity_mw"]), r["entity_id"]))
    put("q1114", "dams", len(R)); put("q1114", "total_mw", sum(float(r["capacity_mw"]) for r in R))
    put("q1114", "top_name", b["name"]); put("q1114", "top_state", b["state"]); put("q1114", "top_river", b["river"])
    put("q1114", "top_mw", float(b["capacity_mw"])); put("q1114", "top_mwh_year", float(b["potential_mwh_year"]))
    put("q1114", "top_owner", b["operator"]); put("q1114", "top_regulator", b["federal_regulator"])
    put("q1114", "dams_over_10_mw", sum(1 for r in R if float(r["capacity_mw"]) > 10))


def q1115():
    y = collections.defaultdict(list)
    for r in rows("lbnl_solar_projects"):
        if r["technology"] == "PV" and r["capacity_mw"]:
            y[r["cod_year"]].append(float(r["capacity_mw"]))
    put("q1115", "last_year", max(y)); put("q1115", "projects_2025", len(y.get("2025", [])))
    put("q1115", "min_mw", min(min(v) for v in y.values()))
    for k in ("2020", "2021", "2022", "2023"):
        put("q1115", f"median_mw_{k}", statistics.median(y[k]))
    for k in ("2014", "2015", "2024"):
        put("q1115", f"median_mw_{k}", statistics.median(y[k])); put("q1115", f"projects_{k}", len(y[k]))
        put("q1115", f"mean_mw_{k}", sum(y[k]) / len(y[k]))


def q1116():
    c = collections.defaultdict(set); nm = {}
    for r in rows("utility_service_territories"):
        c[r["x_utility_number"]].add((r["x_state"], r["x_county"])); nm[r["x_utility_number"]] = r["name"]
    top = sorted(c, key=lambda u: (-len(c[u]), u))
    for i, u in enumerate(top[:3]):
        put("q1116", f"top{i + 1}_utility", nm[u]); put("q1116", f"top{i + 1}_counties", len(c[u]))
        put("q1116", f"top{i + 1}_states", len({s for s, _ in c[u]}))
    put("q1116", "utilities", len(c))


def q1117():
    ctl = {}
    for r in rows("eia860_emission_controls"):
        if r["x_so2_control_id"] and r["x_status"] == "OP":
            ctl.setdefault((r["x_plant_code"], r["x_so2_control_id"]), set()).add(r["x_equipment_type"])
    fit = {}; nb = collections.Counter()
    for r in rows("eia860_boilers"):
        if r["x_primary_fuel_1"] not in COAL or r["x_boiler_status"].upper() != "OP":
            continue
        ids = [i for i in r["x_so2_control_ids"].split(";") if i]
        ty = set().union(*[ctl.get((r["x_plant_code"], i), set()) for i in ids]) if ids else set()
        k = "scrubber" if ty & set(FGD) else ("other_so2" if ty else "none")
        nb[k] += 1
        for g in r["x_generator_ids"].split(";"):
            if g:
                o = fit.get((r["x_plant_code"], g), "none")
                rank_ = {"none": 0, "other_so2": 1, "scrubber": 2}
                fit[(r["x_plant_code"], g)] = k if rank_[k] > rank_[o] else o
    for k in ("scrubber", "other_so2", "none"):
        put("q1117", f"boilers_{k}", nb[k])
    mw = collections.Counter(); st = collections.Counter(); stall = collections.Counter()
    for r in rows("eia860m_operating_generators"):
        if r["technology_group"] != "coal":
            continue
        c = float(r["nameplate_mw"] or 0); k = fit.get((r["plant_id"], r["generator_id"]), "unlinked")
        mw[k] += c; stall[r["state"]] += c
        if k == "scrubber":
            st[r["state"]] += c
    tot = sum(mw.values())
    put("q1117", "coal_mw", tot)
    for k in ("scrubber", "other_so2", "none", "unlinked"):
        put("q1117", f"coal_mw_{k}", mw[k]); put("q1117", f"coal_pct_{k}", 100 * mw[k] / tot)
    top = sorted(st, key=lambda s: (-st[s], s))
    for i, s in enumerate(top[:3]):
        put("q1117", f"top{i + 1}_state", s); put("q1117", f"top{i + 1}_scrubbed_mw", st[s]); put("q1117", f"top{i + 1}_pct_of_state", 100 * st[s] / stall[s])


# ---------------- BF4. Abroad
def q1118():
    m = collections.defaultdict(dict)
    for r in rows("cer_electricity_trade"):
        if r["entity"] == "cer_trade:CA" and r["freq"] == "P1M" and r["value"]:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    for v in ("imports", "exports"):
        d = ytd(m[v], "07")
        series_years("q1118", d, f"{v}_jan_jul_mwh")
        put("q1118", f"{v}_change_pct", pct(d["2026"], d["2025"]))
        put("q1118", f"{v}_rank_2026_high", ranks(d, "2026")[0])
    put("q1118", "imports_highest_year", ranks(ytd(m["imports"], "07"), "2026")[1])


def q1119():
    m = collections.defaultdict(dict)
    for r in rows("statbank_moldova_electricity_monthly"):
        if r["value"]:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    imp = ytd(m["imports"], "08"); gic = ytd(m["gross_inland_consumption"], "08"); pro = ytd(m["production"], "08")
    series_years("q1119", imp, "imports_jan_aug_mwh")
    for y in sorted(imp):
        put("q1119", f"imports_share_of_gic_pct_{y}", 100 * imp[y] / gic[y])
    put("q1119", "rank_2026_high", ranks(imp, "2026")[0]); put("q1119", "highest_year", ranks(imp, "2026")[1])
    put("q1119", "change_vs_2025_pct", pct(imp["2026"], imp["2025"]))
    put("q1119", "production_2026_mwh", pro["2026"]); put("q1119", "gic_2026_mwh", gic["2026"])


def q1120():
    m = collections.defaultdict(dict)
    for r in rows("dosm_malaysia_electricity_monthly"):
        if r["value"]:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    loc = ytd(m["consumption_local"], "06")
    series_years("q1120", loc, "local_jan_jun_mwh")
    put("q1120", "rank_2026_high", ranks(loc, "2026")[0]); put("q1120", "change_vs_2025_pct", pct(loc["2026"], loc["2025"]))
    put("q1120", "change_vs_2018_pct", pct(loc["2026"], loc["2018"]))
    put("q1120", "local_minus_domestic_commercial_2026", loc["2026"] - ytd(m["consumption_local_domestic"], "06")["2026"] - ytd(m["consumption_local_commercial"], "06")["2026"])
    for v in ("consumption_local_domestic", "consumption_local_commercial"):
        d = ytd(m[v], "06")
        put("q1120", f"{v}_2026", d["2026"]); put("q1120", f"{v}_2025", d["2025"]); put("q1120", f"{v}_change_pct", pct(d["2026"], d["2025"]))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1101, 1121)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBF.json")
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
    open(os.path.join(HERE, "count_check_bf.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
