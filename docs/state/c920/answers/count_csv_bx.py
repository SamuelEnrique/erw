"""Chain 920, Part BX, route 2: the headline figures of q1461 to q1480 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBX.json).

Written from questions_bx.md and the tables' shapes (vars_bw.py's listings vars_bx1.out and vars_bx2.out, and explore_bx.py, names
and codes only, read after the questions were committed) before route 1's code was written. Rounding is left to the sentences. By rule:
- q1461: ERCOT's hub average (HB_HUBAVG), the day-ahead daily mean (da_mean), 1 to 15 December; the plain mean of days held, each
  year 2015 to 2026; ranks among years holding all 15 days.
- q1462: CAISO's supply by source each hour, 1 December 00:00 to 16 December 00:00 Pacific (08:00 UTC); hours holding all 13
  sources; imports' share of the 13 summed as CAISO gives them (batteries positive discharging, as the table's header says), and
  gas's and solar's; 2025 and 2026; and imports' share each Pacific month, June 2025 to 15 December 2026. Added after round Y74 (an
  engineer asked whether CAISO's count of imports changed): CAISO's imports a day each month (hours with all 13 sources), beside
  EIA-930's daily total interchange for CISO (eia930_daily_total_interchange), negated so imports are positive, the mean a day held.
- q1463: SPP's curtailed wind (curtailed_wind_mwh) of area SPP by Central day, 1 to 14 December, each year held; SWPW's apart;
  ranks among years holding all 14 days. Added after round Y74 (readers asked for a share): EIA-930's SPP wind output
  (eia930_ba_wind_solar_hourly, eia930:SWPP, net_generation_wind_mw) summed over the hours of 1 to 14 December, Central days, each
  year held (from 2018); the share curtailed is the curtailed MWh over the curtailed and the made summed.
- q1464: ERCOT's batteries (eia930:ERCO), energy discharged each Central day, 1 to 14 December, 2024 to 2026; the commonest
  peak discharge hour; the days the table does not hold are named.
- q1465: generation out of service (outage_mw_total), SPP's Total and CAISO's, the mean over the hours held, 1 to 15 December
  (UTC days), each year held.
- q1466: the seven airports' hourly temperature, 1 to 15 December 2026 (UTC days); each one's coldest hour and its hours below
  32 F.
- q1467: storage_capacity's battery units with status operating in balancing authority CISO: nameplate MW in all, those with
  operating year 2024 or before, 2025 or before, and 2026; California's state total and the US total.
- q1468: ERCOT settlement points' real-time basis to the hub average (rtm_basis), 28 September to 15 December 2026, the plain mean
  over points and days by the table's resource class.
- q1469: the sub-regions' average demand (avg_mw) of 2019 and 2025, sub-regions holding both; a sub-region counts at 10% growth or
  more; added after round Y74, the top three's averages each year 2019 to 2024, and the ten that grew the most.
- q1470: the queues' MW withdrawn by year (entity iso_queue:<grid>), CAISO and SPP summed (ERCOT's summary holds no withdrawn row:
  ERCOT is refused for this part); full years to 2025 (2026 runs to the October snapshots, apart); the year with the most; 2025.
- q1471: Berkeley Lab's median months from request to operation by grid, projects operating in 2015 and in 2025.
- q1472: AVERT's CO2 avoided per MWh of utility-scale solar (co2_rate_avoided_utility_pv) by region, 2017 and 2023; the national
  figure apart.
- q1473: AVERT's marginal CO2 rate each hour of 2023, by local hour of the day (Central for Texas, Pacific for California); the
  mean by hour.
- q1474: EIA's coal shipped to the electric power sector in 2024, rows with a named origin and destination (the U.S. (All States)
  rows left out), by mode and by origin.
- q1475: County Business Patterns, nonresidential building construction (2362), employment by state, 2012 and 2023; a state
  counts at 25% growth or more.
- q1476: Berkeley Lab's hybrid PPAs, the battery's adder in real 2024 USD per MWh of solar (x_bess_adder_usd_mwh_pv), by the PPA's
  execution date (event_date) before 2022 or from 2022; mean and median. Added after round Y74 (readers asked for the battery's size):
  among the same PPAs, the medians of the battery-to-solar ratio (x_bess_pv_ratio), the adder per MWh stored
  (x_bess_adder_usd_mwh_stored) and the adder per MW of battery a month (x_bess_adder_usd_mw_month); and by the year signed, the
  count and the medians of the adder per MWh of solar, per MW a month and of the ratio.
- q1477: CAISO's supply each hour, 1 June 00:00 to 1 December 00:00 Pacific; hours when batteries_mw exceeds natural_gas_mw; 2025
  and 2026.
- q1478: DOE's GRIP selections, federal dollars (x_federal_usd); single-state projects summed by state; multi-state projects apart.
- q1479: EIA's average sales price of coal, the US by rank, 2014 and 2024 (nominal dollars).
- q1480: the lower 48's batteries (eia930:US48), energy discharged each Eastern day, 1 to 15 December; days of 2026 above 2025's
  highest day of the span; the days the table does not hold are named.
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys, zoneinfo
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bx_cache.json"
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


import re


def flt(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def top(d, high=True):
    return sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))[0]


def order(d, high=True):
    return sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))


STATES51 = ("AK", "AL", "AR", "AZ", "CA", "CO", "CT", "DC", "DE", "FL", "GA", "HI", "IA", "ID", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME", "MI", "MN",
            "MO", "MS", "MT", "NC", "ND", "NE", "NH", "NJ", "NM", "NV", "NY", "OH", "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VA", "VT", "WA",
            "WI", "WV", "WY")
NAMES = {"Alaska": "AK", "Alabama": "AL", "Arkansas": "AR", "Arizona": "AZ", "California": "CA", "Colorado": "CO", "Connecticut": "CT",
         "District of Columbia": "DC", "Delaware": "DE", "Florida": "FL", "Georgia": "GA", "Hawaii": "HI", "Iowa": "IA", "Idaho": "ID", "Illinois": "IL",
         "Indiana": "IN", "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Massachusetts": "MA", "Maryland": "MD", "Maine": "ME", "Michigan": "MI",
         "Minnesota": "MN", "Missouri": "MO", "Mississippi": "MS", "Montana": "MT", "North Carolina": "NC", "North Dakota": "ND", "Nebraska": "NE",
         "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM", "Nevada": "NV", "New York": "NY", "Ohio": "OH", "Oklahoma": "OK", "Oregon": "OR",
         "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT",
         "Virginia": "VA", "Vermont": "VT", "Washington": "WA", "Wisconsin": "WI", "West Virginia": "WV", "Wyoming": "WY", "Puerto Rico": "PR"}


def counts(q, per, years, line, high=True, strict=False):
    """per: {(place, year): value}; the count and list at or over the line (over it if strict; under it if not high), each year."""
    for y in years:
        st = sorted(s for (s, yy) in per if yy == y)
        if high:
            hit = sorted(s for s in st if (per[(s, y)] > line if strict else per[(s, y)] >= line))
        else:
            hit = sorted(s for s in st if per[(s, y)] < line)
        put(q, f"held_{y}", len(st)); put(q, f"count_{y}", len(hit)); put(q, f"list_{y}", " ".join(hit))


def series(table, keep):
    """[(entity, variable, ts_utc, value)] of rows keep(r) is true of, with a number."""
    out = []
    for r in rows(table):
        if keep(r):
            v = flt(r["value"])
            if v is not None:
                out.append((r["entity"], r["variable"], r["ts_utc"], v))
    return out


def dec(ts, last):
    """the day of a ts_utc if it falls on 1 December to `last` December, else None."""
    return ts[:10] if ts[5:7] == "12" and "01" <= ts[8:10] <= f"{last:02d}" else None


# ---------------- BX1. December so far
def q1461():
    d = collections.defaultdict(list)
    for e, k, t, v in series("ercot_hub_prices_daily", lambda r: r["entity"] == "ercot:HB_HUBAVG" and r["variable"] == "da_mean"):
        if dec(t, 15):
            d[t[:4]].append(v)
    for y in sorted(d):
        put("q1461", f"days_{y}", len(d[y])); put("q1461", f"da_mean_{y}", sum(d[y]) / len(d[y]))
    full = {y: sum(v) / len(v) for y, v in d.items() if len(v) == 15}
    put("q1461", "rank_2026_high", ranks(full, "2026")[0]); put("q1461", "highest_year", ranks(full, "2026")[1])
    put("q1461", "lowest_year", ranks(full, "2026", False)[1])


CAISO_SRC = ("batteries_mw", "biogas_mw", "biomass_mw", "coal_mw", "geothermal_mw", "imports_mw", "large_hydro_mw", "natural_gas_mw", "nuclear_mw", "other_mw",
             "small_hydro_mw", "solar_mw", "wind_mw")


def caiso_hours(a, b):
    """{hour ts: {variable: MW}} for a <= ts_utc[:16] < b."""
    h = collections.defaultdict(dict)
    for r in rows("caiso_fuel_supply"):
        t = r["ts_utc"][:16]
        if a <= t < b and flt(r["value"]) is not None:
            h[t][r["variable"]] = float(r["value"])
    return h


def q1462():
    for y in ("2025", "2026"):
        h = caiso_hours(f"{y}-12-01T08:00", f"{y}-12-16T08:00")
        full = [t for t in h if all(k in h[t] for k in CAISO_SRC)]
        imp = sum(h[t]["imports_mw"] for t in full); tot = sum(sum(h[t][k] for k in CAISO_SRC) for t in full)
        put("q1462", f"hours_{y}", len(full)); put("q1462", f"imports_mwh_{y}", imp); put("q1462", f"supply_mwh_{y}", tot)
        put("q1462", f"imports_share_{y}", 100 * imp / tot)
        put("q1462", f"gas_share_{y}", 100 * sum(h[t]["natural_gas_mw"] for t in full) / tot)
        put("q1462", f"solar_share_{y}", 100 * sum(h[t]["solar_mw"] for t in full) / tot)
    h = caiso_hours("2025-06-01T07:00", "2026-12-16T08:00"); mi = collections.defaultdict(float); mt = collections.defaultdict(float); mh = collections.Counter()
    for t in h:
        if all(k in h[t] for k in CAISO_SRC):
            lt = datetime.datetime.fromisoformat(t + ":00+00:00").astimezone(zoneinfo.ZoneInfo("America/Los_Angeles"))
            m = f"{lt.year}-{lt.month:02d}"; mi[m] += h[t]["imports_mw"]; mt[m] += sum(h[t][k] for k in CAISO_SRC); mh[m] += 1
    for m in sorted(mi):
        put("q1462", f"imports_share_month_{m}", 100 * mi[m] / mt[m]); put("q1462", f"caiso_imports_mwh_day_{m}", 24 * mi[m] / mh[m])
    ei = collections.defaultdict(float); en = collections.Counter()
    for e, k, t, v in series("eia930_daily_total_interchange", lambda r: r["entity"] == "eia930:CISO" and r["variable"] == "total_interchange_mwh"):
        if "2025-06" <= t[:7] <= "2026-12":
            ei[t[:7]] += v; en[t[:7]] += 1
    for m in sorted(ei):
        put("q1462", f"eia_net_imports_mwh_day_{m}", -ei[m] / en[m]); put("q1462", f"eia_days_{m}", en[m])


def q1463():
    d = collections.defaultdict(list); s = collections.defaultdict(float)
    for e, k, t, v in series("spp_curtailment_daily", lambda r: r["variable"] == "curtailed_wind_mwh"):
        if dec(t, 14):
            if e == "spp:SPP":
                d[t[:4]].append(v)
            else:
                s[t[:4]] += v
    for y in sorted(d):
        put("q1463", f"days_{y}", len(d[y])); put("q1463", f"wind_mwh_{y}", sum(d[y]))
    for y in sorted(s):
        put("q1463", f"swpw_wind_mwh_{y}", s[y])
    full = {y: sum(v) for y, v in d.items() if len(v) == 14}
    put("q1463", "rank_2026_high", ranks(full, "2026")[0]); put("q1463", "highest_year", ranks(full, "2026")[1])
    g = collections.defaultdict(float); gh = collections.Counter()
    for e, k, t, v in series("eia930_ba_wind_solar_hourly", lambda r: r["entity"] == "eia930:SWPP" and r["variable"] == "net_generation_wind_mw" and r["ts_utc"][5:7] in ("11", "12")):
        lt = datetime.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(zoneinfo.ZoneInfo("America/Chicago"))
        if lt.month == 12 and lt.day <= 14:
            g[str(lt.year)] += v; gh[str(lt.year)] += 1
    sh = {}
    for y in sorted(g):
        put("q1463", f"wind_made_mwh_{y}", g[y]); put("q1463", f"wind_hours_{y}", gh[y])
        if y in full:
            sh[y] = 100 * full[y] / (full[y] + g[y]); put("q1463", f"share_pct_{y}", sh[y])
    put("q1463", "share_rank_2026_high", ranks(sh, "2026")[0]); put("q1463", "share_highest_year", ranks(sh, "2026")[1])


def cycle(ent, var, last):
    d = collections.defaultdict(list)
    for e, k, t, v in series("storage_daily_cycle", lambda r: r["entity"] == ent and r["variable"] == var):
        if dec(t, last):
            d[t[:4]].append((t[:10], v))
    return d


def missing(d, y, last):
    have = {t for t, _ in d.get(y, [])}
    return ";".join(f"{y}-12-{n:02d}" for n in range(1, last + 1) if f"{y}-12-{n:02d}" not in have) or "none"


def q1464():
    d = cycle("eia930:ERCO", "mwh_discharged", 14)
    for y in sorted(d):
        put("q1464", f"missing_{y}", missing(d, y, 14))
        put("q1464", f"days_{y}", len(d[y])); put("q1464", f"discharged_mwh_{y}", sum(v for _, v in d[y]))
        put("q1464", f"mean_mwh_day_{y}", sum(v for _, v in d[y]) / len(d[y]))
    h = cycle("eia930:ERCO", "peak_discharge_hour", 14)
    for y in sorted(h):
        put("q1464", f"modal_peak_hour_{y}", collections.Counter(v for _, v in h[y]).most_common(1)[0][0])


def q1465():
    for ent, key in (("spp:Total", "spp"), ("caiso:ISO", "caiso")):
        d = collections.defaultdict(list)
        for e, k, t, v in series("generation_outages_hourly", lambda r: r["entity"] == ent and r["variable"] == "outage_mw_total"):
            if dec(t, 15):
                d[t[:4]].append(v)
        for y in sorted(d):
            put("q1465", f"{key}_hours_{y}", len(d[y])); put("q1465", f"{key}_mean_mw_{y}", sum(d[y]) / len(d[y]))


def q1466():
    d = collections.defaultdict(list)
    for e, k, t, v in series("weather_obs_hourly", lambda r: r["variable"] == "temperature_f"):
        if dec(t, 15) and t[:4] == "2026":
            d[e.split(":")[1]].append((v, t))
    for s in sorted(d):
        mn = min(d[s]); put("q1466", f"min_f_{s}", mn[0]); put("q1466", f"min_at_{s}", mn[1])
        put("q1466", f"hours_{s}", len(d[s])); put("q1466", f"below32_{s}", len([1 for v, _ in d[s] if v < 32]))
    allmin = min((min(d[s]), s) for s in d)
    put("q1466", "coldest_station", allmin[1]); put("q1466", "coldest_f", allmin[0][0])


def q1467():
    ca = collections.defaultdict(float); n = collections.Counter(); st = collections.defaultdict(float)
    for r in rows("storage_capacity"):
        if r["status"] != "operating" or flt(r["capacity_mw"]) is None:
            continue
        mw = float(r["capacity_mw"]); oy = r["operating_year"]
        if r["balancing_authority"] == "CISO":
            ca["all"] += mw; n["all"] += 1
            for y in ("2024", "2025"):
                if oy and oy <= y:
                    ca[y] += mw
            if oy == "2026":
                ca["2026"] += mw; n["2026"] += 1
            if oy == "":
                ca["no_year"] += mw
        if r["state"] == "CA":
            st["CA"] += mw
        st["US"] += mw
    for k in ("all", "2024", "2025", "2026", "no_year"):
        put("q1467", f"ciso_mw_{k}", ca[k])
    put("q1467", "ciso_units", n["all"]); put("q1467", "ciso_units_2026", n["2026"])
    put("q1467", "ca_state_mw", st["CA"]); put("q1467", "us_mw", st["US"])
    put("q1467", "growth_pct_2024_to_now", pct(ca["all"], ca["2024"])); put("q1467", "growth_pct_2025_to_now", pct(ca["all"], ca["2025"]))


def q1468():
    d = collections.defaultdict(list); pts = collections.defaultdict(set)
    for r in rows("node_basis_daily"):
        if r["variable"] == "rtm_basis" and "2026-09-28" <= r["ts_utc"][:10] <= "2026-12-15" and flt(r["value"]) is not None:
            d[r["x_class"]].append(float(r["value"])); pts[r["x_class"]].add(r["entity"])
    for c in sorted(d):
        put("q1468", f"mean_basis_{c}", sum(d[c]) / len(d[c])); put("q1468", f"points_{c}", len(pts[c])); put("q1468", f"rows_{c}", len(d[c]))
    four = {c: sum(d[c]) / len(d[c]) for c in ("solar", "wind", "storage", "gas")}
    put("q1468", "lowest_of_four", top(four, False)); put("q1468", "highest_of_four", top(four))


# ---------------- BX2. America's grid over the years
def q1469():
    d = {}
    for e, k, t, v in series("subregion_demand_growth", lambda r: r["variable"] == "avg_mw"):
        d[(e, t[:4])] = v
    both = sorted({e for (e, y) in d if (e, "2019") in d and (e, "2025") in d})
    g = {e: pct(d[(e, "2025")], d[(e, "2019")]) for e in both}
    put("q1469", "held", len(both)); put("q1469", "count_10", len([e for e in both if g[e] >= 10]))
    put("q1469", "count_fell", len([e for e in both if g[e] < 0]))
    for i, e in enumerate(order(g)[:3]):
        put("q1469", f"top{i + 1}", e); put("q1469", f"top{i + 1}_pct", g[e]); put("q1469", f"top{i + 1}_mw_2025", d[(e, "2025")])
        put("q1469", f"top{i + 1}_mw_2019", d[(e, "2019")])
        for y in ("2020", "2021", "2022", "2023", "2024"):
            put("q1469", f"top{i + 1}_mw_{y}", d[(e, y)])
    for i, e in enumerate(order(g)[:10]):
        put("q1469", f"rank{i + 1}", e); put("q1469", f"rank{i + 1}_pct", g[e])


def q1470():
    d = {}
    for e, k, t, v in series("iso_queue_snapshot_summary", lambda r: r["variable"] == "withdrawn_mw" and r["entity"].count(":") == 1):
        d[(e.split(":")[1], t[:4])] = v
    ys = sorted({y for (g, y) in d})
    tot = {y: sum(d.get((g, y), 0.0) for g in ("caiso", "spp")) for y in ys if y <= "2025"}
    put("q1470", "ercot_withdrawn_rows", len([1 for (g, y) in d if g == "ercot"])); put("q1470", "mw_2026_to_oct", sum(d.get((g, "2026"), 0.0) for g in ("caiso", "spp")))
    put("q1470", "top_year", top(tot)); put("q1470", "top_year_mw", tot[top(tot)])
    put("q1470", "mw_2025", tot.get("2025", 0.0)); put("q1470", "mw_2024", tot.get("2024", 0.0))
    for g in ("caiso", "spp"):
        dg = {y: d[(g, y)] for y in ys if (g, y) in d and y <= "2025"}
        put("q1470", f"top_year_{g}", top(dg)); put("q1470", f"top_mw_{g}", dg[top(dg)]); put("q1470", f"mw_2025_{g}", dg.get("2025", 0.0))


def q1471():
    d = {}
    for e, k, t, v in series("interconnection_durations_summary", lambda r: r["variable"] in ("median_months", "projects")):
        d[(e.split(":")[1], k, t[:4])] = v
    for g in sorted({g for (g, k, y) in d}):
        for y in ("2015", "2025"):
            if (g, "median_months", y) in d:
                put("q1471", f"median_{g}_{y}", d[(g, "median_months", y)]); put("q1471", f"projects_{g}_{y}", d[(g, "projects", y)])


def q1472():
    d = {}
    for e, k, t, v in series("epa_avert_co2_rates_annual", lambda r: r["variable"] == "co2_rate_avoided_utility_pv"):
        d[(e.split(":")[1], t[:4])] = v
    for y in ("2017", "2023"):
        dy = {g: v for (g, yy), v in d.items() if yy == y and g != "national"}
        put("q1472", f"top_{y}", top(dy)); put("q1472", f"top_rate_{y}", dy[top(dy)])
        put("q1472", f"low_{y}", top(dy, False)); put("q1472", f"low_rate_{y}", dy[top(dy, False)])
        put("q1472", f"national_{y}", d[("national", y)]); put("q1472", f"held_{y}", len(dy))
    put("q1472", "count_fell", len([g for (g, y) in d if y == "2023" and g != "national" and (g, "2017") in d and d[(g, "2023")] < d[(g, "2017")]]))


def q1473():
    for ent, tz, key in (("avert:texas", "America/Chicago", "tx"), ("avert:california", "America/Los_Angeles", "ca")):
        h = collections.defaultdict(list)
        for e, k, t, v in series("epa_avert_marginal_co2_hourly", lambda r: r["entity"] == ent):
            lt = datetime.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(zoneinfo.ZoneInfo(tz))
            if lt.year == 2023:
                h[lt.hour].append(v)
        m = {hr: sum(v) / len(v) for hr, v in h.items()}
        put("q1473", f"{key}_low_hour", top(m, False)); put("q1473", f"{key}_low_rate", m[top(m, False)])
        put("q1473", f"{key}_high_hour", top(m)); put("q1473", f"{key}_high_rate", m[top(m)])
        put("q1473", f"{key}_hours", sum(len(v) for v in h.values()))


def q1474():
    mode = collections.defaultdict(float); org = collections.defaultdict(float); agg = collections.defaultdict(float)
    for r in rows("eia_coal_distribution_quarterly"):
        v = flt(r["value"])
        if v is None or r["x_consumer_type"] != "Electric Power Sector":
            continue
        if r["x_origin"] == "U.S. (All States)" or r["x_destination"] == "U.S. (All States)":
            if r["x_origin"] == "U.S. (All States)" and r["x_destination"] == "U.S. (All States)":
                agg[r["x_mode"]] += v
            continue
        mode[r["x_mode"]] += v; org[r["x_origin"]] += v
    tot = sum(mode.values())
    put("q1474", "total_tons", tot)
    for m in sorted(mode):
        put("q1474", f"share_{m.split()[0].lower()}", 100 * mode[m] / tot)
    put("q1474", "top_origin", top(org)); put("q1474", "top_origin_share", 100 * org[top(org)] / tot)
    put("q1474", "second_origin", order(org)[1]); put("q1474", "second_origin_share", 100 * org[order(org)[1]] / tot)
    put("q1474", "agg_rows_tons", sum(agg.values()))


def q1475():
    d = {}
    for e, k, t, v in series("census_cbp_construction_annual", lambda r: r["variable"] == "employment" and r["entity"].startswith("census_cbp_2362:")):
        d[(e.split(":")[1], t[:4])] = v
    both = sorted({s for (s, y) in d if (s, "2012") in d and (s, "2023") in d})
    g = {s: pct(d[(s, "2023")], d[(s, "2012")]) for s in both}
    put("q1475", "held", len(both)); put("q1475", "count_25", len([s for s in both if g[s] >= 25]))
    put("q1475", "top", top(g)); put("q1475", "top_pct", g[top(g)])
    ab = {s: d[(s, "2023")] - d[(s, "2012")] for s in both}
    put("q1475", "top_jobs", top(ab)); put("q1475", "top_jobs_added", ab[top(ab)])
    put("q1475", "us_2012", sum(d[(s, "2012")] for s in both)); put("q1475", "us_2023", sum(d[(s, "2023")] for s in both))
    put("q1475", "count_fell", len([s for s in both if g[s] < 0]))


def q1476():
    a = collections.defaultdict(list); x = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows("lbnl_hybrid_ppa_prices"):
        v = flt(r["x_bess_adder_usd_mwh_pv"])
        if v is not None and r["event_date"][:4].isdigit():
            k = "from2022" if r["event_date"][:4] >= "2022" else "before2022"
            a[k].append(v); yy = r["event_date"][:4]
            a["y" + yy].append(v)
            if flt(r["x_bess_adder_usd_mw_month"]) is not None:
                x["y" + yy]["mw_month"].append(flt(r["x_bess_adder_usd_mw_month"]))
            if flt(r["x_bess_pv_ratio"]) is not None:
                x["y" + yy]["ratio"].append(flt(r["x_bess_pv_ratio"]))
            for c, nm in (("x_bess_pv_ratio", "ratio"), ("x_bess_adder_usd_mwh_stored", "stored"), ("x_bess_adder_usd_mw_month", "mw_month")):
                if flt(r[c]) is not None:
                    x[k][nm].append(flt(r[c]))
    for k in sorted(a):
        if k.startswith("y"):
            put("q1476", f"n_{k}", len(a[k])); put("q1476", f"median_{k}", statistics.median(a[k]))
            put("q1476", f"median_mw_month_{k}", statistics.median(x[k]["mw_month"])); put("q1476", f"median_ratio_{k}", statistics.median(x[k]["ratio"]))
            continue
        put("q1476", f"n_{k}", len(a[k])); put("q1476", f"mean_{k}", sum(a[k]) / len(a[k])); put("q1476", f"median_{k}", statistics.median(a[k]))
        for nm in ("ratio", "stored", "mw_month"):
            put("q1476", f"median_{nm}_{k}", statistics.median(x[k][nm])); put("q1476", f"n_{nm}_{k}", len(x[k][nm]))


def q1477():
    for y in ("2025", "2026"):
        h = caiso_hours(f"{y}-06-01T07:00", f"{y}-12-01T08:00")
        full = [t for t in h if "batteries_mw" in h[t] and "natural_gas_mw" in h[t]]
        hit = [t for t in full if h[t]["batteries_mw"] > h[t]["natural_gas_mw"]]
        put("q1477", f"hours_{y}", len(full)); put("q1477", f"batt_above_gas_{y}", len(hit))
        put("q1477", f"max_batt_mw_{y}", max(h[t]["batteries_mw"] for t in full))
        mo = collections.Counter(t[:7] for t in hit)
        put("q1477", f"top_month_{y}", sorted(mo, key=lambda k: (-mo[k], k))[0] if mo else "none")


def q1478():
    st = collections.defaultdict(float); multi = 0.0; nm = 0; tot = 0.0; n = 0
    for r in rows("doe_grip_selections"):
        v = flt(r["x_federal_usd"])
        if v is None:
            continue
        tot += v; n += 1
        ss = [x for x in r["x_states"].split(";") if x]
        if len(ss) == 1:
            st[ss[0]] += v
        else:
            multi += v; nm += 1
    put("q1478", "total_usd", tot); put("q1478", "projects", n); put("q1478", "multi_state_usd", multi); put("q1478", "multi_state_projects", nm)
    for i, s in enumerate(order(st)[:3]):
        put("q1478", f"top{i + 1}", s); put("q1478", f"top{i + 1}_usd", st[s])
    put("q1478", "states_single", len(st))


def q1479():
    d = {}
    for e, k, t, v in series("eia_coal_price_rank_annual", lambda r: r["entity"].startswith("eia_coal_price_rank:US:")):
        d[(e.split(":")[2], t[:4])] = v
    for rk in ("LIG", "SUB", "BIT", "ANT", "TOT"):
        for y in ("2014", "2024"):
            if (rk, y) in d:
                put("q1479", f"{rk.lower()}_{y}", d[(rk, y)])
        if (rk, "2014") in d and (rk, "2024") in d:
            put("q1479", f"{rk.lower()}_pct", pct(d[(rk, "2024")], d[(rk, "2014")]))


def q1480():
    d = cycle("eia930:US48", "mwh_discharged", 15)
    for y in sorted(d):
        put("q1480", f"missing_{y}", missing(d, y, 15))
        put("q1480", f"days_{y}", len(d[y])); put("q1480", f"max_mwh_{y}", max(v for _, v in d[y])); put("q1480", f"sum_mwh_{y}", sum(v for _, v in d[y]))
    if "2025" in d and "2026" in d:
        m25 = max(v for _, v in d["2025"])
        put("q1480", "days_2026_above_2025_max", len([1 for _, v in d["2026"] if v > m25]))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1461, 1481)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBX.json")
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
    open(os.path.join(HERE, "count_check_bx.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
