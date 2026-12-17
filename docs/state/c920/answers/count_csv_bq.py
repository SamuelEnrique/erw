"""Chain 920, Part BQ, route 2: the headline figures of q1321 to q1340 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBQ.json).

Written from questions_bq.md and the tables' shapes (runs/c920/explore_bq1.out to explore_bq3.out and the probes probe_bq*.py,
read after the questions were committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1321: DOE's LEAD data (2022): homes below 80% of their area's median income (the brackets 0-30, 30-60 and 60-80%); energy
  burden as the bracket's homes times their average energy cost, summed, over the same homes times their average income, summed
  (the way LEAD's own burden is average cost over average income); the 50 states and DC; the count over 10%; beside it the count
  over 6% and the count of states whose poorest bracket (0-30%) is over 10%.
- q1322: refused by name: EIA's household survey as the ERW holds it (RECS 2020, tables CE4.1 and CE4.11) is national, by region,
  division, income and the like; no state is in it, so no count of states can be made.
- q1323: EIA's residential natural gas consumers by state (a count of accounts), 2014 and 2024; states (DC counted) with both;
  the count where 2024 is below 2014.
- q1324: refused by name: the table's smart meters (advanced metering infrastructure) end in 2019; 2020 to 2024 hold only all
  meters, so neither 2024 nor the share can be counted from it.
- q1325: EIA's SEDS total energy consumed by homes (TBtu, series TERCB), 2004 and 2024; the count where 2024 is below 2004;
  beside it the same per person (SEDS's resident population, TPOPP).
- q1326: EIA-861's reliability, IEEE standard: each utility's minutes without power per customer with major event days
  (SAIDI with MED), weighted by its customers, summed by state; the count over 480 minutes (eight hours), 2015 and 2025.
- q1327: DOE's OE-417 electric emergency reports whose customers affected (as the ERW parses them) are 50,000 or more, by the
  year of the event's date; the states named in the area affected (a piece between ';', ':' or ',' that is a state's name
  exactly; counties and cities left out); the count of states (DC counted), 2016 and 2025.
- q1328: LBNL's Tracking the Sun, residential systems: the median installed price (USD a kW DC, over 1,000 for USD a watt) by
  state; the count under $4 a watt among states priced, 2014 and 2024.
- q1329: EIA's net generation by state, January to September: wind (WND) plus utility-scale solar (SUN) over all sources (ALL,
  which leaves out small rooftop solar); states with all nine months of ALL; the count over 50%, 2019 and 2026.
- q1330: EIA's CO2 from power plants by state (all fuels), 2005 and 2024; the count where 2024 is below 2005.
- q1331: EIA-860's batteries: the MW of each battery operating (Operable sheet, status OP) by state, as of the October 2026
  list; at the end of 2020, the batteries of the list that began operating in or before 2020 and were still operable (or
  retired after 2020); the count of states (DC counted) at 1,000 MW or more.
- q1332: the US wind turbine database: turbines standing in each state (DC counted, territories out); at the end of 2010, those
  of the same list whose project year is 2010 or before (a turbine taken down before 2026 is not in it; turbines of unknown
  year are counted only now); the count at 1,000 or more.
- q1333: EIA's crude oil field production by state (thousand barrels), January to July, 2019 and 2026; states with all seven
  months of both; the count where 2026 is above 2019 (federal offshore waters apart).
- q1334: EIA's marketed natural gas production by state (MMcf), January to July, 2019 and 2026; states with all seven months
  of both; the count where 2026 is above 2019 (EIA's 'other states' and federal offshore apart).
- q1335: refused by name: the table's savings within the reporting year end in 2019; 2020 to 2024 hold only the savings
  expected over the programmes' lives, which are not a year's savings and cannot be set against a year's sales.
- q1336: AFDC's public electric charging locations by state, 2020 and 2025; the count at 1,000 or more.
- q1337: EIA's international electricity: generation from solar (product 116) and coal (product 30) by country, 2015 and 2024;
  countries with both figures that made any power from coal; the count where solar made more; beside it countries with solar
  and no coal.
- q1338: the World Bank's share of people with electricity, 2000 and 2024; the count under 50%.
- q1339: refused by name: Eurostat's non-household bands as the ERW holds them are each band's share of consumption; no price
  is in the table.
- q1340: Eurostat's public recharging points by EU country, 2020 and 2025; the count at 10,000 or more among the countries
  held each year, the missing ones named; beside it each country's latest year held.
"""
import calendar, collections, csv, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bq_cache.json"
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


def area_states(text):
    """OE-417's area affected: the pieces between ';', ':' and ',' that are a state's name exactly (counties and cities dropped)."""
    out = set()
    for p in re.split(r"[;:,]", text or ""):
        p = p.strip().rstrip(".")
        if p in NAMES:
            out.add(NAMES[p])
    return out


# ---------------- BQ1. The home, state by state
def q1321():
    v = collections.defaultdict(dict)
    for r in rows("doe_lead_energy_burden"):
        if r["x_level"] == "state" and r["geo"].startswith("US-"):
            v[r["geo"][3:]][r["variable"]] = float(r["value"])
    low = ("ami_0_30", "ami_30_60", "ami_60_80")
    per = {}; per030 = {}; cost = inc = hh = 0.0
    for s, d in v.items():
        c_ = sum(d[f"households:{b}"] * d[f"energy_cost_avg:{b}"] for b in low)
        i_ = sum(d[f"households:{b}"] * d[f"income_avg:{b}"] for b in low)
        per[(s, "2022")] = 100 * c_ / i_; per030[(s, "2022")] = d["energy_burden:ami_0_30"]
        if s in STATES51:
            cost += c_; inc += i_; hh += sum(d[f"households:{b}"] for b in low)
    counts("q1321", {k: x for k, x in per.items() if k[0] in STATES51}, ["2022"], 10.0, strict=True)
    put("q1321", "count_6_2022", sum(1 for k, x in per.items() if k[0] in STATES51 and x > 6))
    put("q1321", "list_6_2022", " ".join(sorted(k[0] for k, x in per.items() if k[0] in STATES51 and x > 6)))
    put("q1321", "count_poorest_2022", sum(1 for k, x in per030.items() if k[0] in STATES51 and x > 10))
    put("q1321", "list_poorest_under10_2022", " ".join(sorted(k[0] for k, x in per030.items() if k[0] in STATES51 and x <= 10)))
    m = {k[0]: x for k, x in per.items() if k[0] in STATES51}
    put("q1321", "highest", top(m)); put("q1321", "highest_pct", m[top(m)])
    put("q1321", "lowest", top(m, False)); put("q1321", "lowest_pct", m[top(m, False)])
    put("q1321", "us_low_pct", 100 * cost / inc); put("q1321", "us_low_households", hh)
    if ("PR", "2022") in per:
        put("q1321", "pr_low_pct", per[("PR", "2022")])


def q1322():
    put("q1322", "headings", " | ".join(sorted({r["x_heading"] for r in rows("eia_recs_households")})))
    put("q1322", "geos", " ".join(sorted({r["geo"] for r in rows("eia_recs_households")})))


def q1323():
    per = {}
    for r in rows("eia_gas_consumers_state_annual"):
        a = r["entity"].split(":")[1]
        if r["variable"] == "residential_consumers" and r["ts_utc"][:4] in ("2014", "2024") and flt(r["value"]) is not None:
            if a[0] == "S" and a[1:] in STATES51 or a == "NUS":
                per[(a[1:] if a != "NUS" else "US", r["ts_utc"][:4])] = float(r["value"])
    st = sorted(s for s in STATES51 if (s, "2014") in per and (s, "2024") in per)
    fell = [s for s in st if per[(s, "2024")] < per[(s, "2014")]]
    put("q1323", "held", len(st)); put("q1323", "count_fell", len(fell)); put("q1323", "list_fell", " ".join(fell))
    put("q1323", "us_2014", per[("US", "2014")]); put("q1323", "us_2024", per[("US", "2024")])
    put("q1323", "us_change_pct", pct(per[("US", "2024")], per[("US", "2014")]))
    ch = {s: pct(per[(s, "2024")], per[(s, "2014")]) for s in st}
    put("q1323", "most_fell", top(ch, False)); put("q1323", "most_fell_pct", ch[top(ch, False)])
    put("q1323", "most_rose", top(ch)); put("q1323", "most_rose_pct", ch[top(ch)])
    for s in fell:
        put("q1323", f"{s}_2014", per[(s, "2014")]); put("q1323", f"{s}_2024", per[(s, "2024")])


def q1324():
    put("q1324", "smart_last_year", max(r["ts_utc"][:4] for r in rows("eia_meters_state_annual") if ":advanced_meter_infrastructure:" in r["entity"]))
    put("q1324", "all_last_year", max(r["ts_utc"][:4] for r in rows("eia_meters_state_annual") if ":all_meters:" in r["entity"]))


def q1325():
    per = {}; pop = {}
    for r in rows("eia_seds_residential_annual"):
        y = r["ts_utc"][:4]
        if y in ("2004", "2024") and flt(r["value"]) is not None:
            s = r["entity"].split(":")[2]
            if r["x_series"] == "TERCB":
                per[(s, y)] = float(r["value"])
            elif r["x_series"] == "TPOPP":
                pop[(s, y)] = float(r["value"])
    st = sorted(s for s in STATES51 if (s, "2004") in per and (s, "2024") in per)
    less = [s for s in st if per[(s, "2024")] < per[(s, "2004")]]
    put("q1325", "held", len(st)); put("q1325", "count_less", len(less)); put("q1325", "list_more", " ".join(s for s in st if s not in less))
    pp = {s: (per[(s, "2024")] / pop[(s, "2024")]) / (per[(s, "2004")] / pop[(s, "2004")]) - 1 for s in st if (s, "2004") in pop and (s, "2024") in pop}
    put("q1325", "held_per_person", len(pp)); put("q1325", "count_less_per_person", sum(1 for x in pp.values() if x < 0))
    put("q1325", "list_more_per_person", " ".join(s for s in sorted(pp) if pp[s] >= 0))
    us = "US"
    put("q1325", "us_2004_tbtu", per[(us, "2004")]); put("q1325", "us_2024_tbtu", per[(us, "2024")])
    put("q1325", "us_change_pct", pct(per[(us, "2024")], per[(us, "2004")]))
    put("q1325", "us_per_person_change_pct", 100 * ((per[(us, "2024")] / pop[(us, "2024")]) / (per[(us, "2004")] / pop[(us, "2004")]) - 1))
    put("q1325", "us_pop_change_pct", pct(pop[(us, "2024")], pop[(us, "2004")]))
    ch = {s: pct(per[(s, "2024")], per[(s, "2004")]) for s in st}
    put("q1325", "most_fell", top(ch, False)); put("q1325", "most_fell_pct", ch[top(ch, False)])
    put("q1325", "most_rose", top(ch)); put("q1325", "most_rose_pct", ch[top(ch)])


def q1326():
    sd = {}; cu = {}
    for r in rows("eia861_utility_reliability"):
        y = r["ts_utc"][:4]
        if y in ("2015", "2025") and r["variable"] in ("ieee_saidi_with_med", "ieee_customers") and flt(r["value"]) is not None:
            k = (r["entity"], r["x_state"], y)
            (sd if r["variable"] == "ieee_saidi_with_med" else cu)[k] = float(r["value"])
    num_ = collections.defaultdict(float); den = collections.defaultdict(float); nu = collections.Counter()
    for k, x in sd.items():
        if k in cu and cu[k] > 0:
            num_[(k[1], k[2])] += x * cu[k]; den[(k[1], k[2])] += cu[k]; nu[(k[1], k[2])] += 1
    per = {k: num_[k] / den[k] for k in den if k[0] in STATES51}
    counts("q1326", per, ["2015", "2025"], 480.0, strict=True)
    for y in ("2015", "2025"):
        n = sum(num_[k] for k in den if k[1] == y and k[0] in STATES51); d = sum(den[k] for k in den if k[1] == y and k[0] in STATES51)
        put("q1326", f"us_hours_{y}", n / d / 60); put("q1326", f"customers_{y}", d)
        put("q1326", f"utilities_{y}", sum(nu[k] for k in nu if k[1] == y and k[0] in STATES51))
        put("q1326", f"count_4h_{y}", sum(1 for k, x in per.items() if k[1] == y and x > 240))
        for s in sorted(k[0] for k in per if k[1] == y and per[k] > 480):
            put("q1326", f"{s}_hours_{y}", per[(s, y)] / 60)
    m = {k[0]: x for k, x in per.items() if k[1] == "2025"}
    put("q1326", "longest_2025", top(m)); put("q1326", "longest_2025_hours", m[top(m)] / 60)
    v = collections.defaultdict(dict)
    for r in rows("eia861_utility_reliability"):
        if r["variable"] in ("ieee_saidi_with_med", "ieee_saidi_without_med", "ieee_customers") and flt(r["value"]) is not None and r["x_state"] in STATES51:
            v[(r["entity"], r["x_state"], r["ts_utc"][:4])][r["variable"]] = float(r["value"])

    def agg(keys, var):
        n_ = collections.defaultdict(float); d_ = collections.defaultdict(float)
        for k in keys:
            d = v[k]
            if var in d and d.get("ieee_customers", 0) > 0:
                n_[(k[1], k[2])] += d[var] * d["ieee_customers"]; d_[(k[1], k[2])] += d["ieee_customers"]
        return n_, d_
    nw, dw = agg(v, "ieee_saidi_with_med"); no, do = agg(v, "ieee_saidi_without_med")
    for y in [str(x) for x in range(2015, 2026)]:
        put("q1326", f"run_with_{y}", sum(nw[k] for k in nw if k[1] == y) / sum(dw[k] for k in dw if k[1] == y) / 60)
        put("q1326", f"run_without_{y}", sum(no[k] for k in no if k[1] == y) / sum(do[k] for k in do if k[1] == y) / 60)
        hit = sorted(k[0] for k in dw if k[1] == y and nw[k] / dw[k] > 480)
        put("q1326", f"run_count8_{y}", len(hit)); put("q1326", f"run_list8_{y}", " ".join(hit))
        put("q1326", f"run_customers_{y}", sum(dw[k] for k in dw if k[1] == y))
    ok = {k for k, d in v.items() if "ieee_saidi_with_med" in d and d.get("ieee_customers", 0) > 0}
    both = {(k[0], k[1]) for k in ok if k[2] == "2015"} & {(k[0], k[1]) for k in ok if k[2] == "2025"}
    bn, bd = agg([k for k in v if (k[0], k[1]) in both], "ieee_saidi_with_med")
    put("q1326", "same_utilities", len(both))
    for y in ("2015", "2025"):
        put("q1326", f"same_hours_{y}", sum(bn[k] for k in bn if k[1] == y) / sum(bd[k] for k in bd if k[1] == y) / 60)
        put("q1326", f"same_count8_{y}", sum(1 for k in bd if k[1] == y and bn[k] / bd[k] > 480))


def q1327():
    hit = collections.defaultdict(set); ev = collections.Counter(); evd = collections.defaultdict(set)
    for r in rows("doe_oe417_events"):
        y = r["event_date"][:4]; c = flt(r["x_customers_affected"])
        if y in ("2016", "2025") and c is not None and c >= 50000:
            st = area_states(r["x_area_affected"])
            ev[y] += 1; evd[y].add((r["event_date"], r["x_area_affected"], c))
            for s in st:
                hit[y].add(s)
    for y in ("2016", "2025"):
        put("q1327", f"count_{y}", len([s for s in hit[y] if s in STATES51])); put("q1327", f"list_{y}", " ".join(sorted(s for s in hit[y] if s in STATES51)))
        put("q1327", f"pr_{y}", "PR" in hit[y]); put("q1327", f"rows_{y}", ev[y]); put("q1327", f"distinct_rows_{y}", len(evd[y]))
    n = collections.Counter(r["event_date"][:4] for r in rows("doe_oe417_events"))
    put("q1327", "all_rows_2016", n["2016"]); put("q1327", "all_rows_2025", n["2025"])


def q1328():
    per = {}
    for r in rows("lbnl_tracking_the_sun"):
        if r["x_segment"] == "RES" and r["variable"] == "price_median" and r["ts_utc"][:4] in ("2014", "2024") and flt(r["value"]) is not None:
            per[(r["geo"][3:], r["ts_utc"][:4])] = float(r["value"]) / 1000
    counts("q1328", per, ["2014", "2024"], 4.0, high=False)
    for k, x in sorted(per.items()):
        put("q1328", f"{k[0]}_{k[1]}", x)


# ---------------- BQ2. Power and fuel, state by state
def q1329():
    m = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eia_state_generation_monthly"):
        a = r["entity"].split(":")
        if a[2] in STATES51 + ("US",) and a[3] in ("ALL", "WND", "SUN") and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "09" and flt(r["value"]) is not None:
            m[(a[2], a[3], r["ts_utc"][:4])] += float(r["value"])
            if a[3] == "ALL":
                n[(a[2], r["ts_utc"][:4])] += 1
    per = {}
    for (s, y), k in n.items():
        if k == 9 and s in STATES51:
            per[(s, y)] = 100 * (m[(s, "WND", y)] + m[(s, "SUN", y)]) / m[(s, "ALL", y)]
    counts("q1329", per, ["2019", "2026"], 50.0, strict=True)
    for y in ("2019", "2026"):
        put("q1329", f"us_share_{y}", 100 * (m[("US", "WND", y)] + m[("US", "SUN", y)]) / m[("US", "ALL", y)])
        put("q1329", f"count_25_{y}", sum(1 for k, x in per.items() if k[1] == y and x > 25))
        for s in sorted(k[0] for k, x in per.items() if k[1] == y and x > 50):
            put("q1329", f"{s}_{y}", per[(s, y)])


def q1330():
    per = {}
    for r in rows("eia_power_co2_state_annual"):
        a = r["entity"].split(":")
        if a[2] == "ALL" and r["variable"] == "co2" and r["ts_utc"][:4] in ("2005", "2024") and flt(r["value"]) is not None:
            per[(a[1], r["ts_utc"][:4])] = float(r["value"])
    st = sorted(s for s in STATES51 if (s, "2005") in per and (s, "2024") in per)
    less = [s for s in st if per[(s, "2024")] < per[(s, "2005")]]
    put("q1330", "held", len(st)); put("q1330", "count_less", len(less)); put("q1330", "list_more", " ".join(s for s in st if s not in less))
    put("q1330", "count_half", sum(1 for s in st if per[(s, "2024")] <= 0.5 * per[(s, "2005")]))
    put("q1330", "list_half", " ".join(s for s in st if per[(s, "2024")] <= 0.5 * per[(s, "2005")]))
    if ("US", "2005") in per:
        put("q1330", "us_2005_mt", per[("US", "2005")] / 1e6); put("q1330", "us_2024_mt", per[("US", "2024")] / 1e6)
        put("q1330", "us_change_pct", pct(per[("US", "2024")], per[("US", "2005")]))
    s51_05 = sum(per[(s, "2005")] for s in st); s51_24 = sum(per[(s, "2024")] for s in st)
    put("q1330", "sum_states_change_pct", pct(s51_24, s51_05))
    for s in st:
        if s not in less:
            put("q1330", f"{s}_change_pct", pct(per[(s, "2024")], per[(s, "2005")]))


def q1331():
    now = collections.defaultdict(float); then = collections.defaultdict(float)
    for r in rows("eia860_storage_generators"):
        if r["x_technology"] != "Batteries" or flt(r["capacity_mw"]) is None:
            continue
        s = r["x_state"]; mw = float(r["capacity_mw"]); oy = flt(r["x_operating_year"]); ry = flt(r["x_retirement_year"])
        if r["x_sheet"] == "Operable" and r["x_eia_status"] == "OP":
            now[s] += mw
        if oy is not None and oy <= 2020 and (r["x_sheet"] == "Operable" or (r["x_eia_status"] == "RE" and ry is not None and ry > 2020)):
            then[s] += mw
    for k, d in (("2026", now), ("2020", then)):
        hit = sorted(s for s in d if s in STATES51 and d[s] >= 1000)
        put("q1331", f"count_{k}", len(hit)); put("q1331", f"list_{k}", " ".join(hit))
        put("q1331", f"us_gw_{k}", sum(d[s] for s in d if s in STATES51) / 1000)
        put("q1331", f"states_any_{k}", sum(1 for s in d if s in STATES51 and d[s] > 0))
        put("q1331", f"count_100_{k}", sum(1 for s in d if s in STATES51 and d[s] >= 100))
        for s in hit:
            put("q1331", f"{s}_mw_{k}", d[s])
    put("q1331", "top2_share_2026", 100 * sum(sorted((now[s] for s in now if s in STATES51), reverse=True)[:2]) / sum(now[s] for s in now if s in STATES51))


def q1332():
    now = collections.Counter(); then = collections.Counter(); unk = 0; tot = 0
    for r in rows("uswtdb_wind_turbines"):
        s = r["state"]; py = flt(r["project_year"])
        if s not in STATES51:
            continue
        tot += 1; now[s] += 1
        if py is None or py < 1:
            unk += 1
        elif py <= 2010:
            then[s] += 1
    for k, d in (("2026", now), ("2010", then)):
        hit = sorted(s for s in d if d[s] >= 1000)
        put("q1332", f"count_{k}", len(hit)); put("q1332", f"list_{k}", " ".join(hit)); put("q1332", f"turbines_{k}", sum(d.values()))
        put("q1332", f"states_any_{k}", len(d))
        for s in hit:
            put("q1332", f"{s}_{k}", d[s])
    put("q1332", "unknown_year", unk)
    put("q1332", "outside_states", sum(1 for r in rows("uswtdb_wind_turbines") if r["state"] not in STATES51))


def ytd_states(table, var, code_prefix, mm):
    m = collections.defaultdict(float); n = collections.Counter()
    for r in rows(table):
        if r["variable"] != var or r["ts_utc"][:4] not in ("2019", "2026") or r["ts_utc"][5:7] > mm or flt(r["value"]) is None:
            continue
        a = r["entity"].split(":")
        if not a[2].startswith(code_prefix):
            continue
        if a[1][0] == "S" and a[1][1:] in STATES51 and a[2] == code_prefix + a[1][1:]:
            k = a[1][1:]
        elif a[1] == "NUS":
            k = "US"
        elif a[1][0] == "R":
            k = a[1]
        else:
            continue
        m[(k, r["ts_utc"][:4])] += float(r["value"]); n[(k, r["ts_utc"][:4])] += 1
    return {k: v for k, v in m.items() if n[k] == int(mm)}


def growth(q, per, unit_div, unit):
    st = sorted(s for s in STATES51 if (s, "2019") in per and (s, "2026") in per)
    more = [s for s in st if per[(s, "2026")] > per[(s, "2019")]]
    put(q, "held", len(st)); put(q, "count_more", len(more)); put(q, "list_more", " ".join(more)); put(q, "list_less", " ".join(s for s in st if s not in more))
    for s in st:
        put(q, f"{s}_change_pct", pct(per[(s, "2026")], per[(s, "2019")]))
    put(q, f"us_2019_{unit}", per[("US", "2019")] / unit_div); put(q, f"us_2026_{unit}", per[("US", "2026")] / unit_div)
    put(q, "us_change_pct", pct(per[("US", "2026")], per[("US", "2019")]))
    gain = {s: per[(s, "2026")] - per[(s, "2019")] for s in st}
    put(q, "most_added", top(gain)); put(q, f"most_added_{unit}", gain[top(gain)] / unit_div)
    for k in sorted({k[0] for k in per if k[0].startswith("R")}):
        if (k, "2019") in per and (k, "2026") in per:
            put(q, f"{k}_change_pct", pct(per[(k, "2026")], per[(k, "2019")]))


def q1333():
    growth("q1333", ytd_states("eia_crude_production_state_monthly", "field_production", "MCRFP", "07"), 1000, "million_bbl")


def q1334():
    growth("q1334", ytd_states("eia_gas_production_state_monthly", "marketed_production", "N9050", "07"), 1e6, "tcf")


def q1335():
    put("q1335", "reporting_year_last", max(r["ts_utc"][:4] for r in rows("eia_energy_efficiency_state_annual") if ":reporting_year:" in r["entity"]))
    put("q1335", "life_cycle_last", max(r["ts_utc"][:4] for r in rows("eia_energy_efficiency_state_annual") if ":expected_life_cycle_of_programs:" in r["entity"]))


def q1336():
    per = {}
    for r in rows("afdc_station_counts_annual"):
        if r["variable"] == "ev_locations" and r["ts_utc"][:4] in ("2020", "2025") and flt(r["value"]) is not None:
            per[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    counts("q1336", {k: v for k, v in per.items() if k[0] in STATES51}, ["2020", "2025"], 1000.0)
    for y in ("2020", "2025"):
        put("q1336", f"us_{y}", per[("US", y)] if ("US", y) in per else sum(v for k, v in per.items() if k[1] == y and k[0] in STATES51))
        put("q1336", f"sum_states_{y}", sum(v for k, v in per.items() if k[1] == y and k[0] in STATES51))
    put("q1336", "count_500_2025", sum(1 for k, v in per.items() if k[1] == "2025" and k[0] in STATES51 and v >= 500))


# ---------------- BQ3. The world at the year's end
def q1337():
    g = {}
    for r in rows("eia_world_electricity_annual"):
        if r["x_area"] == "country" and r["variable"] == "generation" and r["ts_utc"][:4] in ("2015", "2024") and flt(r["value"]) is not None:
            a = r["entity"].split(":")
            if a[2] in ("30", "116"):
                g[(a[1], a[2], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2015", "2024"):
        both = sorted({k[0] for k in g if k[2] == y and (k[0], "30", y) in g and (k[0], "116", y) in g})
        coal = [c for c in both if g[(c, "30", y)] > 0]
        hit = [c for c in coal if g[(c, "116", y)] > g[(c, "30", y)]]
        put("q1337", f"held_{y}", len(both)); put("q1337", f"coal_countries_{y}", len(coal))
        put("q1337", f"count_{y}", len(hit)); put("q1337", f"list_{y}", " ".join(hit))
        put("q1337", f"no_coal_some_sun_{y}", sum(1 for c in both if g[(c, "30", y)] == 0 and g[(c, "116", y)] > 0))
        put("q1337", f"world_solar_twh_{y}", sum(g[(c, "116", y)] for c in both) / 1e6); put("q1337", f"world_coal_twh_{y}", sum(g[(c, "30", y)] for c in both) / 1e6)
    for c in sorted(set(put_ for put_ in R2["q1337"]["list_2024"].split())):
        put("q1337", f"{c}_solar_twh_2024", g[(c, "116", "2024")] / 1e6); put("q1337", f"{c}_coal_twh_2024", g[(c, "30", "2024")] / 1e6)


def q1338():
    per = {}; nm = {}; pop_reg = {}
    for r in rows("wb_electricity_access_annual"):
        if r["ts_utc"][:4] in ("2000", "2024") and flt(r["value"]) is not None:
            c = r["entity"].split(":")[1]
            per[(c, r["ts_utc"][:4])] = float(r["value"]); nm[c] = r["x_region"]
    counts("q1338", per, ["2000", "2024"], 50.0, high=False)
    for y in ("2000", "2024"):
        hit = [c for c in R2["q1338"][f"list_{y}"].split()]
        put("q1338", f"africa_{y}", sum(1 for c in hit if nm[c] == "Sub-Saharan Africa"))
    both = sorted(c for (c, y) in per if y == "2000" and (c, "2024") in per)
    put("q1338", "held_both", len(both))
    put("q1338", "left_list", " ".join(c for c in both if per[(c, "2000")] < 50 <= per[(c, "2024")]))
    l24 = {c: v for (c, y), v in per.items() if y == "2024"}
    put("q1338", "lowest_2024", top(l24, False)); put("q1338", "lowest_2024_pct", min(l24.values()))
    put("q1338", "under50_2024_no_2000", " ".join(c for c in R2["q1338"]["list_2024"].split() if (c, "2000") not in per))
    put("q1338", "count_100_2024", sum(1 for (c, y), v in per.items() if y == "2024" and v >= 100))


def q1339():
    put("q1339", "variables", " ".join(sorted({r["variable"] for r in rows("eurostat_nonhousehold_bands_annual")})))


def q1340():
    per = {}
    for r in rows("eurostat_ev_recharging_annual"):
        if r["variable"] == "recharging_points" and r["geo"] in EU27 and flt(r["value"]) is not None:
            per[(r["geo"], r["ts_utc"][:4])] = float(r["value"])
    counts("q1340", per, ["2020", "2025"], 10000.0)
    for y in ("2020", "2025"):
        put("q1340", f"missing_{y}", " ".join(c for c in EU27 if (c, y) not in per))
        put("q1340", f"sum_{y}", sum(v for k, v in per.items() if k[1] == y))
    last = {}
    for (c, y), v in per.items():
        if c not in last or y > last[c][0]:
            last[c] = (y, v)
    put("q1340", "count_latest_held", sum(1 for c in last if last[c][1] >= 10000))
    put("q1340", "list_latest_held", " ".join(sorted(c for c in last if last[c][1] >= 10000)))
    for c in sorted(last):
        put("q1340", f"{c}_latest_year", last[c][0]); put("q1340", f"{c}_latest", last[c][1])
    put("q1340", "held_countries", len(last))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1321, 1341)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBQ.json")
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
    open(os.path.join(HERE, "count_check_bq.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
