"""Chain 920, Part BV, route 2: the headline figures of q1421 to q1440 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBV.json).

Written from questions_bv.md and the tables' shapes (vars_bv.py and explore_bv.py, names and codes only, read after the questions
were committed) before route 1's code was written. One look at figures came before this file: California's and Wyoming's 2024
supply and disposition lines, read to learn the sign of net_interstate_trade (q1428), after questions_bv.md was committed. Rounding
is left to the sentences. EU27 is the 27 member states by Eurostat's codes (EL for Greece); EU27_2020 is Eurostat's own aggregate.
By rule:
- q1421: Eurostat's electricity trade with partner TOTAL; a country counts when its imports exceed its exports; countries holding
  both; each year 2010 to 2024; the largest net importer and exporter of 2024.
- q1422: the fossil share of gross available energy; a country counts under 50; each year 1990 to 2024; EU27_2020's own share.
- q1423: hard coal imports; the share from partner US of partner TOTAL, among countries whose TOTAL is above zero; a missing US row
  is a share of zero (Eurostat writes no row for nothing); a country counts at 10% or more; each year 2010 to 2024.
- q1424: hard coal imports from partner RU above zero, among countries holding a TOTAL row; each year 2010 to 2024.
- q1425: net_capacity_total of RA420 (solar photovoltaic) against CF (combustible fuels); countries holding both; a country counts
  when solar is the larger; each year 2010 to 2024.
- q1426: the electrification rate of final energy consumption (FC_E); a country counts at 25 or more; each year 1990 to 2023.
- q1427: industry's electricity use, activity TOTAL; countries holding 2019 and 2024; a country counts when 2024 is lower;
  the table holds no EU27_2020 row for TOTAL, so the countries held are summed instead.
- q1428: EIA's net_interstate_trade, the 50 states and DC; EIA's disposition adds it to sales, direct use, exports, losses and the
  unaccounted to reach total disposition (checked here state by state), so a negative value is a state that took in more from
  other states than it sent out (the identity is checked from 2007; from
  1990 to 2006 EIA's lines do not add to its total disposition, and 2004's count rests on EIA's net_interstate_trade as given); a state counts below zero; 2004, 2014 and 2024 (and every year for the run).
- q1429: the industrial sector's average price of all energy (TEICD, USD a million Btu, nominal), the 50 states and DC; a state
  counts when 2024 is above 2014, and separately above 2022.
- q1430: the average sales price of coal, market type TOT (open market and captive), entities whose area is a state code; states
  holding 2014 and 2024; a state counts when 2024 is higher; the US total each year.
- q1431: pipeline capacity at state borders where both ends are US states (DC among them) and differ; summed by the state at the
  receiving end (x_state_to) and year, rows EIA lists twice kept twice as the table keeps them; states holding a row in 2015 or
  2025; a state counts when 2025 is larger.
- q1432: crossings whose receiving end is Mexico, with capacity above zero; the count and the capacity each year 1990 to 2025;
  the sending states of 2025.
- q1433: short-form utilities (distinct x_utility_number) with any row marked Y for time-based programs, against all short-form
  utilities, each year held.
- q1434: refused as asked. MW signed in the year of agreement (mw_signed_in_year) is held for each grid and the US, never for a
  fuel; by fuel the table holds only MW signed in all years together at the end of 2025 (mw_signed). Given instead: the nine grids
  (seven ISOs, west, southeast) where batteries alone have signed more MW than solar alone in all, and the US's own figures.
- q1435: DESNZ renewable capacity, technology total, the nine English regions, Scotland, Wales and Northern Ireland (England, the
  UK, co-firing and other sites left out); a region counts when 2025 is at least twice 2015.
- q1436: StatCan's natural gas, line residential, the ten provinces; provinces holding 2014 and 2024; a province counts when 2024
  is lower; Canada (ca) as well.
- q1437: the regions' hourly temperature, October by UTC hour; a region's October held with 90% of its 744 hours or more; the
  mean of held hours; a region counts when October 2026 is above every held October 2018 to 2025.
- q1438: EIA-930 daily demand of the 13 regions and US48, 1 to 14 December; a year held with all 14 days; a region counts when
  2026 is above 2025 (and above 2019).
- q1439: the day-ahead forecast's daily mean absolute miss, level region, 1 to 14 December; a region counts with any day at 5% or
  more; each year 2018 to 2026; the days at 5% or more in all.
- q1440: the regions' net generation by hour, 1 December 00:00 to 15 December 23:00 UTC; wind's and coal's sums over held hours
  (MWh); a source with no row in an hour is zero; a region held with wind rows in 90% of the 360 hours or more; a region counts
  when wind is the larger; 2019 to 2026.
  Added after round Y72 (a reader doubted coal's fall): each region's hours held in 2019, 2025 and 2026, and for each year the
  hours in which all 13 regions report wind and coal, with wind's and coal's mean GW over those hours.
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys, zoneinfo
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bv_cache.json"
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

REG13 = ("CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX")
PROV10 = ("ab", "bc", "mb", "nb", "nl", "ns", "on", "pe", "qc", "sk")
UKREG = ("east_midlands", "east_of_england", "london", "north_east", "north_west", "northern_ireland", "scotland", "south_east",
         "south_west", "wales", "west_midlands", "yorkshire_humber")
GRIDS9 = ("caiso", "ercot", "iso_ne", "miso", "nyiso", "pjm", "southeast", "spp", "west")


def euyear(table, keep):
    """{(geo code, year): value} for rows keep(r) is true of."""
    d = {}
    for r in rows(table):
        if keep(r) and flt(r["value"]) is not None:
            d[(r["x_geo_code"], r["ts_utc"][:4])] = float(r["value"])
    return d


def eucount(q, d, years, test, listy):
    for y in years:
        held = [c for c in EU27 if (c, y) in d]
        hit = sorted(c for c in held if test(d[(c, y)]))
        put(q, f"held_{y}", len(held)); put(q, f"count_{y}", len(hit))
        if y in listy:
            put(q, f"list_{y}", " ".join(hit))


# ---------------- BV1. Europe's energy, the newest year
def q1421():
    imp = {}; exp = {}
    for r in rows("eurostat_electricity_trade_annual"):
        if r["x_partner"] == "TOTAL" and flt(r["value"]) is not None:
            (imp if r["variable"] == "imports" else exp)[(r["x_geo_code"], r["ts_utc"][:4])] = float(r["value"])
    net = {k: imp[k] - exp[k] for k in imp if k in exp}
    eucount("q1421", net, [str(y) for y in range(2010, 2025)], lambda v: v > 0, ("2014", "2024"))
    n24 = {c: net[(c, "2024")] for c in EU27 if (c, "2024") in net}
    put("q1421", "top_importer_2024", top(n24)); put("q1421", "top_importer_mwh_2024", n24[top(n24)])
    put("q1421", "top_exporter_2024", top(n24, False)); put("q1421", "top_exporter_mwh_2024", n24[top(n24, False)])
    for y in ("2014", "2024"):
        if ("EU27_2020", y) in net:
            put("q1421", f"eu27_net_mwh_{y}", net[("EU27_2020", y)])


def q1422():
    d = euyear("eurostat_fossil_share_annual", lambda r: True)
    eucount("q1422", d, [str(y) for y in range(1990, 2025)], lambda v: v < 50, ("1994", "2014", "2024"))
    for y in ("1994", "2014", "2024"):
        put("q1422", f"eu27_share_{y}", d[("EU27_2020", y)])
    d24 = {c: d[(c, "2024")] for c in EU27 if (c, "2024") in d}
    put("q1422", "lowest_2024", top(d24, False)); put("q1422", "lowest_share_2024", d24[top(d24, False)])
    put("q1422", "highest_2024", top(d24)); put("q1422", "highest_share_2024", d24[top(d24)])


def coal_partners():
    d = collections.defaultdict(float); held = set()
    for r in rows("eurostat_hard_coal_imports_annual"):
        v = flt(r["value"])
        if v is not None:
            d[(r["x_geo_code"], r["x_partner"], r["ts_utc"][:4])] = v
            if r["x_partner"] == "TOTAL":
                held.add((r["x_geo_code"], r["ts_utc"][:4]))
    return d, held


def q1423():
    d, held = coal_partners()
    sh = {(c, y): 100 * d[(c, "US", y)] / d[(c, "TOTAL", y)] for (c, y) in held if d[(c, "TOTAL", y)] > 0}
    eucount("q1423", sh, [str(y) for y in range(2010, 2025)], lambda v: v >= 10, ("2014", "2024"))
    for y in ("2014", "2021", "2024"):
        put("q1423", f"eu27_share_{y}", 100 * d[("EU27_2020", "US", y)] / d[("EU27_2020", "TOTAL", y)])
        put("q1423", f"eu27_us_t_{y}", d[("EU27_2020", "US", y)]); put("q1423", f"eu27_total_t_{y}", d[("EU27_2020", "TOTAL", y)])


def q1424():
    d, held = coal_partners()
    ru = {(c, y): d[(c, "RU", y)] for (c, y) in held}
    eucount("q1424", ru, [str(y) for y in range(2010, 2025)], lambda v: v > 0, ("2021", "2022", "2023", "2024"))
    for y in ("2021", "2022", "2023", "2024"):
        put("q1424", f"eu27_ru_t_{y}", d[("EU27_2020", "RU", y)])
        put("q1424", f"eu27_ru_share_{y}", 100 * d[("EU27_2020", "RU", y)] / d[("EU27_2020", "TOTAL", y)])


def q1425():
    sol = euyear("eurostat_electricity_capacity_annual", lambda r: r["variable"] == "net_capacity_total" and r["x_siec"] == "RA420")
    cf = euyear("eurostat_electricity_capacity_annual", lambda r: r["variable"] == "net_capacity_total" and r["x_siec"] == "CF")
    rat = {k: sol[k] - cf[k] for k in sol if k in cf}
    eucount("q1425", rat, [str(y) for y in range(2010, 2025)], lambda v: v > 0, [str(y) for y in range(2010, 2025)])
    for y in ("2019", "2024"):
        put("q1425", f"eu27_solar_mw_{y}", sol[("EU27_2020", y)]); put("q1425", f"eu27_cf_mw_{y}", cf[("EU27_2020", y)])


def q1426():
    d = euyear("eurostat_electrification_rate_annual", lambda r: r["x_nrg_bal"] == "FC_E")
    eucount("q1426", d, [str(y) for y in range(1990, 2024)], lambda v: v >= 25, ("2013", "2023"))
    for y in ("1993", "2013", "2023"):
        put("q1426", f"eu27_rate_{y}", d[("EU27_2020", y)])
    d23 = {c: d[(c, "2023")] for c in EU27 if (c, "2023") in d}
    put("q1426", "highest_2023", top(d23)); put("q1426", "highest_rate_2023", d23[top(d23)])
    put("q1426", "lowest_2023", top(d23, False)); put("q1426", "lowest_rate_2023", d23[top(d23, False)])


def q1427():
    d = euyear("eurostat_industry_electricity_annual", lambda r: r["x_nace_r2"] == "TOTAL")
    held = [c for c in EU27 if (c, "2019") in d and (c, "2024") in d]
    hit = sorted(c for c in held if d[(c, "2024")] < d[(c, "2019")])
    put("q1427", "held", len(held)); put("q1427", "count_lower", len(hit)); put("q1427", "list_lower", " ".join(hit))
    ch = {c: pct(d[(c, "2024")], d[(c, "2019")]) for c in held}
    put("q1427", "largest_fall", top(ch, False)); put("q1427", "largest_fall_pct", ch[top(ch, False)])
    for y in ("2019", "2024"):
        put("q1427", f"held_sum_mwh_{y}", sum(d[(c, y)] for c in held))
    put("q1427", "held_sum_change_pct", pct(sum(d[(c, "2024")] for c in held), sum(d[(c, "2019")] for c in held)))


# ---------------- BV2. America's states, the newest year
def q1428():
    d = collections.defaultdict(dict)
    for r in rows("eia_state_source_disposition_annual"):
        if flt(r["value"]) is not None:
            d[(r["entity"].split(":")[1], r["ts_utc"][:4])][r["variable"]] = float(r["value"])
    parts = ("total_elect_indust", "direct_use", "total_international_exports", "estimated_losses", "net_interstate_trade", "unaccounted")
    bad = collections.Counter(); tested = collections.Counter()
    for (s, y), v in d.items():
        if s in STATES51 and "total_disposition" in v:
            e = "from_2007" if y >= "2007" else "before_2007"
            tested[e] += 1
            bad[e] += abs(sum(v.get(p, 0.0) for p in parts) - v["total_disposition"]) > 1e-6 * max(1.0, v["total_disposition"]) + 1
    for e in ("before_2007", "from_2007"):
        put("q1428", f"identity_tested_{e}", tested[e]); put("q1428", f"identity_off_{e}", bad[e])
    net = {k: v["net_interstate_trade"] for k, v in d.items() if k[0] in STATES51 and "net_interstate_trade" in v}
    counts("q1428", net, [str(y) for y in range(1990, 2025)], 0, high=False)
    n24 = {s: net[(s, "2024")] for s in STATES51 if (s, "2024") in net}
    put("q1428", "top_taker_2024", top(n24, False)); put("q1428", "top_taker_mwh_2024", n24[top(n24, False)])
    put("q1428", "top_sender_2024", top(n24)); put("q1428", "top_sender_mwh_2024", n24[top(n24)])


def q1429():
    d = {}
    for r in rows("eia_seds_industrial_annual"):
        if r["x_series"] == "TEICD" and flt(r["value"]) is not None:
            d[(r["entity"].split(":")[2], r["ts_utc"][:4])] = float(r["value"])
    for base in ("2014", "2022"):
        held = [s for s in STATES51 if (s, base) in d and (s, "2024") in d]
        hit = sorted(s for s in held if d[(s, "2024")] > d[(s, base)])
        put("q1429", f"held_vs_{base}", len(held)); put("q1429", f"count_higher_vs_{base}", len(hit))
        put("q1429", f"list_higher_vs_{base}", " ".join(hit))
    for y in ("2014", "2022", "2024"):
        put("q1429", f"us_price_{y}", d[("US", y)])
    d24 = {s: d[(s, "2024")] for s in STATES51 if (s, "2024") in d}
    put("q1429", "highest_2024", top(d24)); put("q1429", "highest_price_2024", d24[top(d24)])
    put("q1429", "lowest_2024", top(d24, False)); put("q1429", "lowest_price_2024", d24[top(d24, False)])


def q1430():
    d = {}
    for r in rows("eia_coal_prices_annual"):
        p = r["entity"].split(":")
        if p[2] == "TOT" and flt(r["value"]) is not None and (p[1] in STATES51 or p[1] == "US"):
            d[(p[1], r["ts_utc"][:4])] = float(r["value"])
    held = [s for s in STATES51 if (s, "2014") in d and (s, "2024") in d]
    hit = sorted(s for s in held if d[(s, "2024")] > d[(s, "2014")])
    put("q1430", "held", len(held)); put("q1430", "count_higher", len(hit)); put("q1430", "list_higher", " ".join(hit))
    put("q1430", "held_2024", sum(1 for s in STATES51 if (s, "2024") in d))
    for y in [str(y) for y in range(2001, 2025)]:
        if ("US", y) in d:
            put("q1430", f"us_price_{y}", d[("US", y)])
    ch = {s: pct(d[(s, "2024")], d[(s, "2014")]) for s in held}
    put("q1430", "largest_rise", top(ch)); put("q1430", "largest_rise_pct", ch[top(ch)])
    put("q1430", "largest_fall", top(ch, False)); put("q1430", "largest_fall_pct", ch[top(ch, False)])


def s2s():
    for r in rows("eia_state_to_state_capacity"):
        v = flt(r["value"])
        if v is not None:
            yield r, v


def q1431():
    into = collections.defaultdict(float); held = set()
    for r, v in s2s():
        a, b = r["x_state_from"], r["x_state_to"]
        if a in NAMES and b in NAMES and NAMES[a] in STATES51 and NAMES[b] in STATES51 and a != b:
            into[(NAMES[b], r["ts_utc"][:4])] += v; held.add(NAMES[b])
    st = sorted(s for s in held if (s, "2015") in into or (s, "2025") in into)
    hit = sorted(s for s in st if into.get((s, "2025"), 0.0) > into.get((s, "2015"), 0.0))
    put("q1431", "held", len(st)); put("q1431", "count_more", len(hit)); put("q1431", "list_more", " ".join(hit))
    put("q1431", "count_less", sum(1 for s in st if into.get((s, "2025"), 0.0) < into.get((s, "2015"), 0.0)))
    for y in ("2015", "2025"):
        put("q1431", f"all_bcfd_{y}", sum(v for (s, yy), v in into.items() if yy == y))
    ch = {s: into.get((s, "2025"), 0.0) - into.get((s, "2015"), 0.0) for s in st}
    put("q1431", "largest_gain", top(ch)); put("q1431", "largest_gain_bcfd", ch[top(ch)])


def q1432():
    n = collections.Counter(); cap = collections.defaultdict(float); frm = collections.defaultdict(set)
    for r, v in s2s():
        if r["x_state_to"] == "Mexico" and v > 0:
            y = r["ts_utc"][:4]; n[y] += 1; cap[y] += v; frm[y].add(r["x_state_from"])
    for y in sorted(n):
        put("q1432", f"crossings_{y}", n[y]); put("q1432", f"bcfd_{y}", cap[y])
    put("q1432", "first_year", min(n)); put("q1432", "from_2025", " ".join(sorted(frm["2025"]))); put("q1432", "from_2015", " ".join(sorted(frm["2015"])))


def q1433():
    allu = collections.defaultdict(set); tb = collections.defaultdict(set)
    for r in rows("eia861_short_form"):
        y = r["ts_utc"][:4]; allu[y].add(r["x_utility_number"])
        if r["x_time_based_programs"] == "Y":
            tb[y].add(r["x_utility_number"])
    for y in sorted(allu):
        put("q1433", f"utilities_{y}", len(allu[y])); put("q1433", f"time_based_{y}", len(tb[y]))
        put("q1433", f"share_{y}", 100 * len(tb[y]) / len(allu[y]))


def q1434():
    """refused: mw_signed_in_year is held for each grid, not for each fuel. What is held: MW signed by fuel, cumulative, at the end of 2025."""
    cum = collections.defaultdict(float); yr = {}
    for r in rows("interconnection_agreements_by_grid"):
        p = r["entity"].split(":")
        if flt(r["value"]) is None:
            continue
        if r["variable"] == "mw_signed" and len(p) == 3:
            cum[(p[1], p[2])] += float(r["value"])
        if r["variable"] == "mw_signed_in_year" and len(p) == 2 and p[1] == "us":
            yr[r["ts_utc"][:4]] = float(r["value"])
        if r["variable"] == "mw_signed_in_year" and len(p) == 3:
            put("q1434", "fuel_rows_in_year", True)
    g = [k for k in GRIDS9 if any(kk == k for kk, _ in cum)]
    hit = sorted(k for k in g if cum[(k, "battery")] > cum[(k, "solar")])
    put("q1434", "grids_held", len(g)); put("q1434", "count_battery_over_solar_cum", len(hit)); put("q1434", "list_battery_over_solar_cum", " ".join(hit))
    put("q1434", "us_battery_mw_cum", cum[("us", "battery")]); put("q1434", "us_solar_mw_cum", cum[("us", "solar")])
    put("q1434", "us_solar_battery_mw_cum", cum[("us", "solar_battery")])
    for y in ("2020", "2025"):
        put("q1434", f"us_mw_signed_in_year_{y}", yr[y])


# ---------------- BV3. Neighbours
def q1435():
    d = {}
    for r in rows("desnz_regional_renewable_capacity_annual"):
        p = r["entity"].split(":")
        if p[2] == "total" and flt(r["value"]) is not None:
            d[(p[1], r["ts_utc"][:4])] = float(r["value"])
    held = [g for g in UKREG if (g, "2015") in d and (g, "2025") in d]
    rat = {g: d[(g, "2025")] / d[(g, "2015")] for g in held}
    hit = sorted(g for g in held if rat[g] >= 2)
    put("q1435", "held", len(held)); put("q1435", "count_doubled", len(hit)); put("q1435", "list_doubled", " ".join(hit))
    put("q1435", "highest_ratio", top(rat)); put("q1435", "highest_ratio_x", rat[top(rat)])
    put("q1435", "lowest_ratio", top(rat, False)); put("q1435", "lowest_ratio_x", rat[top(rat, False)])
    for y in ("2015", "2025"):
        put("q1435", f"uk_mw_{y}", d[("uk", y)]); put("q1435", f"scotland_mw_{y}", d[("scotland", y)])


def q1436():
    d = {}
    for r in rows("statcan_energy_balance_annual"):
        p = r["entity"].split(":")
        if p[2] == "natural_gas" and r["variable"] == "residential" and flt(r["value"]) is not None:
            d[(p[1], r["ts_utc"][:4])] = float(r["value"])
    held = [g for g in PROV10 if (g, "2014") in d and (g, "2024") in d]
    hit = sorted(g for g in held if d[(g, "2024")] < d[(g, "2014")])
    put("q1436", "held", len(held)); put("q1436", "count_lower", len(hit)); put("q1436", "list_lower", " ".join(hit))
    put("q1436", "not_held", " ".join(g for g in PROV10 if g not in held))
    for y in ("2014", "2024"):
        put("q1436", f"canada_mwh_{y}", d[("ca", y)])
    put("q1436", "canada_change_pct", pct(d[("ca", "2024")], d[("ca", "2014")]))


# ---------------- BV4. The grid this autumn and this December
def q1437():
    s = collections.defaultdict(float); n = collections.Counter()
    for r in rows("region_weather_hourly"):
        if r["ts_utc"][5:7] == "10" and flt(r["value"]) is not None:
            k = (r["entity"].split(":")[1], r["ts_utc"][:4]); s[k] += float(r["value"]); n[k] += 1
    m = {k: s[k] / n[k] for k in s if n[k] >= 0.9 * 744}
    hit = []; warmer25 = []
    for g in REG13:
        if (g, "2026") not in m:
            continue
        past = [m[(g, str(y))] for y in range(2018, 2026) if (g, str(y)) in m]
        put("q1437", f"oct_mean_2026_{g}", m[(g, "2026")]); put("q1437", f"past_octobers_{g}", len(past))
        if past and m[(g, "2026")] > max(past):
            hit.append(g)
        if (g, "2025") in m and m[(g, "2026")] > m[(g, "2025")]:
            warmer25.append(g)
    put("q1437", "held", sum(1 for g in REG13 if (g, "2026") in m)); put("q1437", "count_warmest", len(hit)); put("q1437", "list_warmest", " ".join(hit))
    put("q1437", "count_warmer_than_2025", len(warmer25)); put("q1437", "hours_2026_min", min(n[(g, "2026")] for g in REG13 if (g, "2026") in n))


def q1438():
    d = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eia930_daily_demand"):
        g = r["entity"].split(":")[1]; t = r["ts_utc"][:10]
        if (g in REG13 or g == "US48") and t[5:7] == "12" and t[8:10] <= "14" and flt(r["value"]) is not None:
            d[(g, t[:4])] += float(r["value"]); n[(g, t[:4])] += 1
    ok = {k: v for k, v in d.items() if n[k] == 14}
    for b in ("2025", "2019"):
        held = [g for g in REG13 if (g, "2026") in ok and (g, b) in ok]
        hit = sorted(g for g in held if ok[(g, "2026")] > ok[(g, b)])
        put("q1438", f"held_vs_{b}", len(held)); put("q1438", f"count_higher_vs_{b}", len(hit)); put("q1438", f"list_higher_vs_{b}", " ".join(hit))
        put("q1438", f"us48_change_pct_vs_{b}", pct(ok[("US48", "2026")], ok[("US48", b)]))
    for y in [str(y) for y in range(2019, 2027)]:
        if ("US48", y) in ok:
            put("q1438", f"us48_mwh_{y}", ok[("US48", y)])
    ch = {g: pct(ok[(g, "2026")], ok[(g, "2025")]) for g in REG13 if (g, "2026") in ok and (g, "2025") in ok}
    put("q1438", "largest_rise", top(ch)); put("q1438", "largest_rise_pct", ch[top(ch)])
    put("q1438", "largest_fall", top(ch, False)); put("q1438", "largest_fall_pct", ch[top(ch, False)])


def q1439():
    mx = {}; n = collections.Counter(); big = collections.Counter()
    for r in rows("eia930_forecast_error_daily"):
        t = r["ts_utc"][:10]; g = r["entity"].split(":")[1]
        if r["x_level"] == "region" and g in REG13 and t[5:7] == "12" and t[8:10] <= "14" and flt(r["value"]) is not None:
            k = (g, t[:4]); v = float(r["value"]); n[k] += 1; mx[k] = max(mx.get(k, v), v); big[t[:4]] += v >= 5
    for y in [str(y) for y in range(2018, 2027)]:
        g = [x for x in REG13 if (x, y) in mx]
        hit = sorted(x for x in g if mx[(x, y)] >= 5)
        put("q1439", f"held_{y}", len(g)); put("q1439", f"count_{y}", len(hit)); put("q1439", f"days_5pct_{y}", big[y])
        put("q1439", f"region_days_{y}", sum(n[(x, y)] for x in g))
        if y in ("2025", "2026"):
            put("q1439", f"list_{y}", " ".join(hit))
    m26 = {x: mx[(x, "2026")] for x in REG13 if (x, "2026") in mx}
    put("q1439", "worst_2026", top(m26)); put("q1439", "worst_pct_2026", m26[top(m26)])


def q1440():
    w = collections.defaultdict(float); c = collections.defaultdict(float); hw = collections.defaultdict(set)
    hr = collections.defaultdict(lambda: collections.defaultdict(dict))
    for r in rows("eia930_region_fuel_hourly"):
        t = r["ts_utc"]
        if t[5:7] != "12" or t[8:10] > "15" or r["variable"] not in ("net_generation_wind_mw", "net_generation_coal_mw"):
            continue
        v = flt(r["value"])
        if v is None:
            continue
        k = (r["entity"].split(":")[1], t[:4])
        hr[t[:13]][r["variable"][15:19]][k[0]] = v
        if r["variable"] == "net_generation_wind_mw":
            w[k] += v; hw[k].add(t[:13])
        else:
            c[k] += v
    for y in [str(y) for y in range(2019, 2027)]:
        g = [x for x in REG13 if len(hw[(x, y)]) >= 0.9 * 360]
        hit = sorted(x for x in g if w[(x, y)] > c[(x, y)])
        put("q1440", f"held_{y}", len(g)); put("q1440", f"count_{y}", len(hit))
        put("q1440", f"l48_wind_mwh_{y}", sum(w[(x, y)] for x in REG13)); put("q1440", f"l48_coal_mwh_{y}", sum(c[(x, y)] for x in REG13))
        if y in ("2019", "2025", "2026"):
            put("q1440", f"list_{y}", " ".join(hit))
    put("q1440", "hours_2026_min", min(len(hw[(x, "2026")]) for x in REG13))
    for y in ("2019", "2025", "2026"):
        for x in REG13:
            put("q1440", f"hours_{y}_{x}", len(hw[(x, y)]))
    for y in [str(y) for y in range(2019, 2027)]:
        full = [h for h in hr if h[:4] == y and all(x in hr[h]["wind"] and x in hr[h]["coal"] for x in REG13)]
        put("q1440", f"full_hours_{y}", len(full))
        if full:
            put("q1440", f"full_wind_gw_{y}", sum(sum(hr[h]["wind"].values()) for h in full) / len(full) / 1000)
            put("q1440", f"full_coal_gw_{y}", sum(sum(hr[h]["coal"].values()) for h in full) / len(full) / 1000)


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1421, 1441)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBV.json")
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
    open(os.path.join(HERE, "count_check_bv.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
