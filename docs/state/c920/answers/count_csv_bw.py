"""Chain 920, Part BW, route 2: the headline figures of q1441 to q1460 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBW.json).

Written from questions_bw.md and the tables' shapes (vars_bw.py and explore_bw.py, names and codes only, read after the questions
were committed) before route 1's code was written. Rounding is left to the sentences. EU27 is the 27 member states by Eurostat's
codes (EL for Greece); EU27_2020 is Eurostat's own aggregate. By rule:
- q1441: Eurostat's import origin concentration index, natural gas (G3000); a country counts at 0.5 or more; countries held each
  year 2015 to 2024; the least concentrated and those at 1 (one origin), 2021 and 2024.
- q1442: the same index, crude oil (O4100_TOT); a country counts at exactly 1; each year 2015 to 2024.
- q1443: Eurostat's diversity index of energy supply; countries holding 2014 and 2024; a country counts when 2024 is higher; the
  most and least diverse of 1994, 2014 and 2024.
- q1444: fresh nuclear fuel production (tonnes of heavy metal), EU27_2020's own figure and the countries above zero, each year
  2009 to 2024.
- q1445: DESNZ installed capacity at 31 December by connection, the UK's lines (uk:distribution, uk:transmission, uk:all); solar's
  and the totals, 2011 and 2025; the fuel with the most distribution-connected capacity (totals left out).
- q1446: the major power producers' de-rated capacity, item total, England and Wales, Scotland and Northern Ireland; Scotland's
  share of the three summed, 1999, 2015 and 2025; each country's last year with coal-fired capacity above zero.
- q1447: eGRID2023's CO2 output rate (kg a MWh) of the 27 subregions (Alaska, Hawaii and Puerto Rico among them); the highest,
  the lowest, and those above 500; the subregions' CO2 over their generation as a national rate.
- q1448: eGRID's resource mix shares; a subregion counts when wind and solar's shares summed exceed coal's (a share with no row
  is zero); again among subregions where coal is above 5%; the national shares weighted by generation.
- q1449: EPA's inventory, emissions with electricity's distributed to its users (distributed:total), the five sectors (U.S.
  territories left out); the change from 2005 to 2022 in tonnes and percent.
- q1450: GHGRP emissions of the onshore oil and gas production segment summed by basin, 2015 and 2023.
- q1451: EIA-861's utility winter and summer peak demand summed by state (non-coincident: each utility's own peak); the 50 states
  and DC; a state counts when the winter sum is above the summer sum; 2015, 2020 and 2025.
- q1452: EIA-861's energy losses over total disposition, summed over the 50 states and DC, and by state, 2015, 2020 and 2025.
- q1453: the Quarterly Services Survey's total revenue, not seasonally adjusted: data processing and hosting (518) against
  electric power (2211), the fourth quarters (2014-10, 2019-10, 2024-10) and the years 2014 and 2024; the quarters 518 is above.
- q1454: EIA-923 net generation of the coal fuels (fuel type COL), summed by plant; a plant counts above zero; each year.
- q1455: TRI total releases of the three mercury entries (Mercury, Mercury compounds, Mercury And Mercury Compounds), pounds, by
  sector and year; the Electric Utilities' sites reporting.
- q1456: EIA-923 net generation of distillate fuel oil (DFO), summed by plant; a plant counts above zero; each year; all plants'
  own totals (ALL:ALL) for scale.
- q1457: EIA-930 daily total interchange of CAISO (CISO), positive when it exports; 1 to 14 December; a year held with all 14
  days; net imports are minus the sum; days with net imports.
- q1458: the same of ERCOT (ERCO), 1 January to 14 December; days with net exports; the net sum.
- q1459: the ERW's daily CO2 intensity of the lower 48's generation (US48), 1 to 29 November; the plain mean of days held.
- q1460: CAISO's total batteries (batteries_mw), five-minute; 1 September 00:00 to 1 December 00:00 Pacific (07:00 to 08:00
  UTC); discharge is the positive MW times 5/60, charging the negative; intervals held against the 26,220 the span holds.
Added after route 2's first run, before route 1 was written: q1457's missing days and the mean net import a day over the days
held (2026 holds 13 of the 14 days, 2023 12); q1460's Pacific days with no interval (each year holds 25,920 of 26,220).
Added after route 1's first run: q1446's last year of each country's mixed or dual fired line above zero (DESNZ keeps plants that
can burn coal and another fuel there, apart from coal_fired).
Added after round Y73 (the run of years for the kept finding): q1453's revenue of 518 and 2211 for every whole year from 2004 to 2024.
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys, zoneinfo
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bw_cache.json"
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


def euyear(table, keep, var="value"):
    """{(geo code, year): value} for rows keep(r) is true of."""
    d = {}
    for r in rows(table):
        if keep(r) and flt(r[var]) is not None:
            d[(r["x_geo_code"], r["ts_utc"][:4])] = float(r[var])
    return d


def eucount(q, d, years, test, listy):
    for y in years:
        held = [c for c in EU27 if (c, y) in d]
        hit = sorted(c for c in held if test(d[(c, y)]))
        put(q, f"held_{y}", len(held)); put(q, f"count_{y}", len(hit))
        if y in listy:
            put(q, f"list_{y}", " ".join(hit))


# ---------------- BW1. Europe's suppliers and its fuel
def q1441():
    d = euyear("eurostat_import_concentration_annual", lambda r: r["x_siec"] == "G3000")
    eucount("q1441", d, [str(y) for y in range(2015, 2025)], lambda v: v >= 0.5, ("2021", "2024"))
    for y in ("2021", "2024"):
        dy = {c: d[(c, y)] for c in EU27 if (c, y) in d}
        put("q1441", f"lowest_{y}", top(dy, False)); put("q1441", f"lowest_index_{y}", dy[top(dy, False)])
        put("q1441", f"ones_{y}", " ".join(sorted(c for c in dy if dy[c] == 1)))
    for c in ("DE", "FR", "IT", "ES", "NL", "PL", "AT", "HU"):
        for y in ("2021", "2024"):
            if (c, y) in d:
                put("q1441", f"index_{c}_{y}", d[(c, y)])


def q1442():
    d = euyear("eurostat_import_concentration_annual", lambda r: r["x_siec"] == "O4100_TOT")
    eucount("q1442", d, [str(y) for y in range(2015, 2025)], lambda v: v == 1, ("2015", "2021", "2024"))
    d24 = {c: d[(c, "2024")] for c in EU27 if (c, "2024") in d}
    put("q1442", "lowest_2024", top(d24, False)); put("q1442", "lowest_index_2024", d24[top(d24, False)])
    put("q1442", "at_half_2024", len([c for c in d24 if d24[c] >= 0.5]))


def q1443():
    d = euyear("eurostat_supply_diversity_annual", lambda r: True)
    both = [c for c in EU27 if (c, "2014") in d and (c, "2024") in d]
    hit = sorted(c for c in both if d[(c, "2024")] > d[(c, "2014")])
    put("q1443", "held", len(both)); put("q1443", "count", len(hit)); put("q1443", "list", " ".join(hit))
    for y in ("1994", "2014", "2024"):
        dy = {c: d[(c, y)] for c in EU27 if (c, y) in d}
        if dy:
            put("q1443", f"most_{y}", top(dy)); put("q1443", f"most_index_{y}", dy[top(dy)])
            put("q1443", f"least_{y}", top(dy, False)); put("q1443", f"least_index_{y}", dy[top(dy, False)])
            put("q1443", f"held_{y}", len(dy))


def q1444():
    d = euyear("eurostat_nuclear_fuel_cycle_annual", lambda r: r["variable"] == "fresh_fuel_production")
    for y in [str(y) for y in range(2009, 2025)]:
        if ("EU27_2020", y) in d:
            put("q1444", f"eu27_t_{y}", d[("EU27_2020", y)])
        mk = sorted(c for c in EU27 if (c, y) in d and d[(c, y)] > 0)
        put("q1444", f"makers_{y}", " ".join(mk))
        put("q1444", f"sum_t_{y}", sum(d[(c, y)] for c in EU27 if (c, y) in d))
    for c in EU27:
        for y in ("2014", "2024"):
            if (c, y) in d and d[(c, y)] > 0:
                put("q1444", f"t_{c}_{y}", d[(c, y)])


# ---------------- BW2. Britain
def q1445():
    d = {}
    for r in rows("desnz_uk_capacity_by_connection_annual"):
        if flt(r["value"]) is not None:
            d[(r["entity"].split(":", 1)[1], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2011", "2025"):
        for k in ("uk:distribution:solar", "uk:transmission:solar", "uk:all:solar", "uk:distribution:total", "uk:all:total"):
            if (k, y) in d:
                put("q1445", f"{k.replace(':', '_')}_{y}", d[(k, y)])
        dist = {k.split(":")[2]: v for (k, yy), v in d.items() if yy == y and k.startswith("uk:distribution:") and not k.endswith(":total")}
        put("q1445", f"top_distribution_fuel_{y}", top(dist)); put("q1445", f"top_distribution_mw_{y}", dist[top(dist)])


def q1446():
    d = {}
    for r in rows("desnz_uk_mpp_capacity_countries_annual"):
        if r["variable"] == "derated_capacity" and flt(r["value"]) is not None:
            _, ctry, item = r["entity"].split(":")
            d[(ctry, item, r["ts_utc"][:4])] = float(r["value"])
    C = ("england_wales", "scotland", "northern_ireland")
    for y in ("1999", "2015", "2025"):
        tot = sum(d[(c, "total", y)] for c in C)
        put("q1446", f"scotland_share_{y}", 100 * d[("scotland", "total", y)] / tot)
        for c in C:
            put("q1446", f"total_mw_{c}_{y}", d[(c, "total", y)])
    for c in C:
        ys = sorted(y for (cc, it, y), v in d.items() if cc == c and it == "coal_fired" and v > 0)
        put("q1446", f"last_coal_year_{c}", ys[-1] if ys else "none")
        if ys:
            put("q1446", f"coal_mw_{c}_{ys[-1]}", d[(c, "coal_fired", ys[-1])])
        ym = sorted(y for (cc, it, y), v in d.items() if cc == c and it == "mixed_or_dual_fired" and v > 0)
        put("q1446", f"last_mixed_year_{c}", ym[-1] if ym else "none")


# ---------------- BW3. America's plants, emissions and utilities
def egrid():
    d = {}
    for r in rows("egrid_subregions_annual"):
        if flt(r["value"]) is not None:
            d[(r["entity"].split(":")[1], r["variable"])] = float(r["value"])
    return d


def q1447():
    d = egrid()
    rate = {s: v for (s, k), v in d.items() if k == "co2_rate"}
    put("q1447", "held", len(rate))
    put("q1447", "highest", top(rate)); put("q1447", "highest_rate", rate[top(rate)])
    put("q1447", "lowest", top(rate, False)); put("q1447", "lowest_rate", rate[top(rate, False)])
    put("q1447", "count_above_500", len([s for s in rate if rate[s] > 500]))
    put("q1447", "list_above_500", " ".join(sorted(s for s in rate if rate[s] > 500)))
    put("q1447", "us_rate", sum(d[(s, "co2_emissions")] for s in rate) * 1000 / sum(d[(s, "net_generation")] for s in rate))
    for s in order(rate)[:5] + order(rate, False)[:5]:
        put("q1447", f"rate_{s}", rate[s])


def q1448():
    d = egrid()
    subs = sorted({s for (s, k) in d if k == "share_coal" or k == "share_wind"})
    ws = {s: d.get((s, "share_wind"), 0.0) + d.get((s, "share_solar"), 0.0) for s in subs}
    co = {s: d.get((s, "share_coal"), 0.0) for s in subs}
    hit = sorted(s for s in subs if ws[s] > co[s])
    put("q1448", "held", len(subs)); put("q1448", "count", len(hit)); put("q1448", "list", " ".join(hit))
    burn = [s for s in subs if co[s] > 0.05]
    hb = sorted(s for s in burn if ws[s] > co[s])
    put("q1448", "held_coal_5pct", len(burn)); put("q1448", "count_coal_5pct", len(hb)); put("q1448", "list_coal_5pct", " ".join(hb))
    tw = sum((d.get((s, "share_wind"), 0.0) + d.get((s, "share_solar"), 0.0)) * d[(s, "net_generation")] for s in subs)
    tc = sum(d.get((s, "share_coal"), 0.0) * d[(s, "net_generation")] for s in subs)
    tg = sum(d[(s, "net_generation")] for s in subs)
    put("q1448", "us_wind_solar_share", tw / tg); put("q1448", "us_coal_share", tc / tg)


def q1449():
    d = {}
    for r in rows("epa_ghg_inventory_annual"):
        if r["variable"] == "distributed:total" and flt(r["value"]) is not None:
            d[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    S5 = ("residential", "commercial", "industry", "transportation", "agriculture")
    ch = {s: d[(s, "2022")] - d[(s, "2005")] for s in S5}
    pc_ = {s: pct(d[(s, "2022")], d[(s, "2005")]) for s in S5}
    for s in S5:
        for y in ("1990", "2005", "2022"):
            put("q1449", f"t_{s}_{y}", d[(s, y)])
        put("q1449", f"pct_{s}", pc_[s])
    put("q1449", "most_fall_t", top(ch, False)); put("q1449", "most_fall_pct", top(pc_, False))


def q1450():
    d = collections.defaultdict(float)
    for r in rows("epa_ghgrp_facility_emissions"):
        if r["variable"] == "emissions_onshore_production" and flt(r["value"]) is not None:
            d[(r["x_basin"], r["ts_utc"][:4])] += float(r["value"])
    for y in ("2015", "2023"):
        dy = {b: v for (b, yy), v in d.items() if yy == y}
        put("q1450", f"top_{y}", top(dy)); put("q1450", f"top_t_{y}", dy[top(dy)])
        put("q1450", f"total_t_{y}", sum(dy.values())); put("q1450", f"basins_{y}", len(dy))
        put("q1450", f"second_{y}", order(dy)[1]); put("q1450", f"second_t_{y}", dy[order(dy)[1]])
    for b in ("430 - Permian Basin", "160 - Appalachian Basin", "395 - Williston Basin", "220 - Gulf Coast Basin (LA, TX)"):
        for y in ("2015", "2023"):
            put("q1450", f"t_{b[:3]}_{y}", d.get((b, y), 0.0))


def op861():
    d = collections.defaultdict(float)
    for r in rows("eia861_operational_data"):
        v = flt(r["value"])
        if v is not None and r["variable"] in ("winter_peak_demand", "summer_peak_demand", "energy_losses", "total_disposition"):
            d[(r["x_state"], r["variable"], r["ts_utc"][:4])] += v
    return d


def q1451():
    d = op861()
    for y in ("2015", "2020", "2025"):
        st = [s for s in STATES51 if (s, "winter_peak_demand", y) in d and (s, "summer_peak_demand", y) in d]
        hit = sorted(s for s in st if d[(s, "winter_peak_demand", y)] > d[(s, "summer_peak_demand", y)])
        put("q1451", f"held_{y}", len(st)); put("q1451", f"count_{y}", len(hit)); put("q1451", f"list_{y}", " ".join(hit))
    for s in ("TX", "WA", "OR", "TN", "NC", "VA", "GA", "ID", "MT"):
        for y in ("2015", "2025"):
            if (s, "winter_peak_demand", y) in d:
                put("q1451", f"ratio_{s}_{y}", d[(s, "winter_peak_demand", y)] / d[(s, "summer_peak_demand", y)])


def q1452():
    d = op861()
    for y in ("2015", "2020", "2025"):
        L = sum(d[(s, "energy_losses", y)] for s in STATES51 if (s, "energy_losses", y) in d)
        T = sum(d[(s, "total_disposition", y)] for s in STATES51 if (s, "total_disposition", y) in d)
        put("q1452", f"us_loss_pct_{y}", 100 * L / T); put("q1452", f"us_losses_mwh_{y}", L)
    sh = {s: 100 * d[(s, "energy_losses", "2025")] / d[(s, "total_disposition", "2025")] for s in STATES51
          if (s, "energy_losses", "2025") in d and d.get((s, "total_disposition", "2025"), 0) > 0}
    put("q1452", "held_2025", len(sh))
    for i, s in enumerate(order(sh)[:3]):
        put("q1452", f"top{i + 1}_2025", s); put("q1452", f"top{i + 1}_pct_2025", sh[s])
    put("q1452", "lowest_2025", top(sh, False)); put("q1452", "lowest_pct_2025", sh[top(sh, False)])


def q1453():
    d = {}
    for r in rows("census_qss_utilities_hosting_quarterly"):
        if r["variable"] == "total_revenue" and flt(r["value"]) is not None:
            d[(r["entity"].split(":")[1], r["ts_utc"][:7])] = float(r["value"])
    for n in ("518", "2211", "2212", "22"):
        for q in ("2014-10", "2019-10", "2024-10"):
            if (n, q) in d:
                put("q1453", f"rev_{n}_{q}", d[(n, q)])
    for y in [str(y) for y in range(2004, 2025)]:
        for n in ("518", "2211"):
            qs = [f"{y}-{m}" for m in ("01", "04", "07", "10")]
            if all((n, q) in d for q in qs):
                put("q1453", f"year_{n}_{y}", sum(d[(n, q)] for q in qs))
    put("q1453", "ratio_2024_10", d[("518", "2024-10")] / d[("2211", "2024-10")])
    put("q1453", "ratio_2014_10", d[("518", "2014-10")] / d[("2211", "2014-10")])
    first = sorted(q for (n, q) in d if n == "518" and (("2211", q) in d) and d[("518", q)] > d[("2211", q)])
    put("q1453", "first_quarter_above", first[0] if first else "none"); put("q1453", "quarters_above", len(first))


def plants923(test):
    gen = collections.defaultdict(float)
    for r in rows("eia923_plant_fuel_annual"):
        if r["variable"] != "net_generation":
            continue
        p = r["entity"].split(":")
        if test(p[2], p[3]) and flt(r["value"]) is not None:
            gen[(p[1], r["ts_utc"][:4])] += float(r["value"])
    return gen


def q1454():
    g = plants923(lambda f2, ft: ft == "COL")
    for y in [str(y) for y in range(2001, 2025)]:
        ps = [p for (p, yy) in g if yy == y and g[(p, yy)] > 0]
        put("q1454", f"plants_{y}", len(ps)); put("q1454", f"mwh_{y}", sum(g[(p, y)] for p in ps))


def q1456():
    g = plants923(lambda f2, ft: f2 == "DFO")
    for y in [str(y) for y in range(2001, 2025)]:
        ps = [p for (p, yy) in g if yy == y and g[(p, yy)] > 0]
        put("q1456", f"plants_{y}", len(ps)); put("q1456", f"mwh_{y}", sum(g[(p, y)] for p in ps))
    tot = collections.defaultdict(float)
    for r in rows("eia923_plant_fuel_annual"):
        p = r["entity"].split(":")
        if r["variable"] == "net_generation" and p[2] == "ALL" and r["ts_utc"][:4] in ("2014", "2024") and flt(r["value"]) is not None:
            tot[r["ts_utc"][:4]] += float(r["value"])
    for y in ("2014", "2024"):
        put("q1456", f"all_mwh_{y}", tot[y])


def q1455():
    d = collections.defaultdict(float); n = collections.defaultdict(set)
    for r in rows("epa_tri_energy_releases_annual"):
        if "ercur" in r["x_chemical"] and r["variable"] == "total_releases" and flt(r["value"]) is not None:
            d[(r["x_sector"], r["ts_utc"][:4])] += float(r["value"])
            n[(r["x_sector"], r["ts_utc"][:4])].add(r["x_trifd"])
    for y in [str(y) for y in range(2015, 2024)]:
        put("q1455", f"utility_lb_{y}", d[("Electric Utilities", y)]); put("q1455", f"utility_sites_{y}", len(n[("Electric Utilities", y)]))
        put("q1455", f"all_energy_lb_{y}", sum(v for (s, yy), v in d.items() if yy == y))
    for s in ("Coal Mining", "Petroleum", "Natural Gas Processing", "Petroleum Bulk Terminals"):
        put("q1455", f"lb_{s.replace(' ', '_').lower()}_2023", d[(s, "2023")])


# ---------------- BW4. The grid this autumn and this December
def ti(ba):
    d = {}
    for r in rows("eia930_daily_total_interchange"):
        if r["entity"] == f"eia930:{ba}" and flt(r["value"]) is not None:
            d[r["ts_utc"][:10]] = float(r["value"])
    return d


def q1457():
    d = ti("CISO")
    for y in range(2019, 2027):
        ds = [f"{y}-12-{k:02d}" for k in range(1, 15)]
        held = [k for k in ds if k in d]
        put("q1457", f"days_{y}", len(held))
        put("q1457", f"missing_{y}", " ".join(k[5:] for k in ds if k not in d))
        if held:
            put("q1457", f"mean_import_mwh_{y}", -sum(d[k] for k in held) / len(held))
        if len(held) == 14:
            put("q1457", f"net_import_mwh_{y}", -sum(d[k] for k in held))
            put("q1457", f"import_days_{y}", len([k for k in held if d[k] < 0]))


def q1458():
    d = ti("ERCO")
    for y in range(2019, 2027):
        ds = [k for k in d if k[:4] == str(y) and k[5:] <= "12-14"]
        put("q1458", f"days_{y}", len(ds)); put("q1458", f"export_days_{y}", len([k for k in ds if d[k] > 0]))
        put("q1458", f"net_export_mwh_{y}", sum(d[k] for k in ds))


def q1459():
    d = {}
    for r in rows("carbon_intensity_daily"):
        if r["entity"] == "eia930:US48" and r["variable"] == "intensity_generation" and flt(r["value"]) is not None:
            d[r["ts_utc"][:10]] = float(r["value"])
    for y in range(2018, 2027):
        held = [d[k] for k in d if k[:7] == f"{y}-11" and k[8:] <= "29"]
        put("q1459", f"days_{y}", len(held))
        if held:
            put("q1459", f"mean_kg_{y}", sum(held) / len(held)); put("q1459", f"min_kg_{y}", min(held)); put("q1459", f"max_kg_{y}", max(held))


def q1460():
    dis = collections.defaultdict(float); chg = collections.defaultdict(float); n = collections.Counter()
    pdays = collections.defaultdict(set)
    span = {"2025": ("2025-09-01T07:00", "2025-12-01T08:00"), "2026": ("2026-09-01T07:00", "2026-12-01T08:00")}
    for r in rows("caiso_battery_storage"):
        if r["variable"] != "batteries_mw" or flt(r["value"]) is None:
            continue
        t = r["ts_utc"][:16]
        for y, (a, b) in span.items():
            if a <= t < b:
                v = float(r["value"]); n[y] += 1
                pdays[y].add(datetime.datetime.fromisoformat(r["ts_utc"].replace("Z", "+00:00")).astimezone(zoneinfo.ZoneInfo("America/Los_Angeles")).date().isoformat())
                if v > 0:
                    dis[y] += v * 5 / 60
                else:
                    chg[y] += -v * 5 / 60
    for y in span:
        tz = zoneinfo.ZoneInfo("America/Los_Angeles")
        want = [(datetime.date(int(y), 9, 1) + datetime.timedelta(days=i)).isoformat() for i in range(91)]
        put("q1460", f"missing_days_{y}", " ".join(k[5:] for k in want if k not in pdays[y]))
    for y in span:
        put("q1460", f"intervals_{y}", n[y]); put("q1460", f"discharge_mwh_{y}", dis[y]); put("q1460", f"charge_mwh_{y}", chg[y])
    put("q1460", "expected_intervals", (91 * 24 + 1) * 12)


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1441, 1461)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBW.json")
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
    open(os.path.join(HERE, "count_check_bw.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
