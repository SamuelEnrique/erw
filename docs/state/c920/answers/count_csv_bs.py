"""Chain 920, Part BS, route 2: the headline figures of q1361 to q1380 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBS.json).

Written from questions_bs.md and the tables' shapes (explore_bs.py, read after the questions were committed) before route 1's
code was written. Rounding is left to the sentences.
By rule:
- q1361: EIA's average price to homes (residential, revenue over sales) by state, September 2026 against September 2025; the 50
  states and DC; the count 10% or more above, the count that fell, and the same count for each September 2019 to 2026.
- q1362: EIA's price of natural gas delivered to homes by state, the plain mean of January to July (the table holds no volumes);
  states with all seven months of both years; the count where 2026 is above 2022; beside it the count above 2025.
- q1363: the price to homes, September 2026 against September 2023; the count where 2026 is lower, in dollars as paid.
- q1364: EIA's weekly price of regular gasoline in its nine regional series (PADD 1, 1A, 1B, 1C, 2, 3, 4, 5, and 5 without
  California), the week of 7 December 2026 against the week of 8 December 2025 (the same week); the count cheaper; beside it the
  states and cities EIA prices.
- q1365: the US weekly price of regular gasoline, the weeks of 2026 to 7 December, of 2025 to 8 December and of 2024 to 9 December;
  the weeks under 3.00 dollars a gallon.
- q1366: EIA-930's daily demand of each balancing authority (EIA's regions and US48 left out); the operators holding every day of
  December that year; the count whose least-used day of December is the 25th, each year 2019 to 2025; the lower 48 beside.
- q1367: the same, November, Thanksgiving Day (26 November 2026, 27 November 2025), over the days the lower 48 holds (5 and 6
  November 2026 are missing for every operator).
- q1368: the same table: each operator's busiest day of December 2025 to February 2026 against its busiest day of June to August
  2025; operators holding every day of both; the count where winter's is higher.
- q1369: EIA-861's reliability reports under the IEEE standard: each utility's minutes without power a customer, storms counted
  (SAIDI with major event days), weighted by its customers across the states it reports in; utilities with 100,000 customers
  or more; the count at 1,440 minutes (a full day) or more, 2024 and 2025.
- q1370: the same reports: interruptions a customer, storms counted (SAIFI with major event days), weighted by customers, by
  state; the count over 2, 2015 and 2025, and each year between.
- q1371: NOAA's state climate months: the average temperature less the 1901 to 2000 mean of the month, averaged over January to
  September; the 48 contiguous states; the count above zero, 2026 and 2019 (and 2025).
- q1372: NOAA CPC's population-weighted cooling degree days by state, 1 January to 21 October (29 February left out, 294 days);
  the 48 contiguous states; the count where 2026 is above 2025 (and above 2024).
- q1373: the US wind turbine database (October 2026): turbines by state whose project year is 2025, and 2015; the count of
  states with any. Turbines since taken down are not in the database.
- q1374: the US solar facilities database (October 2026): facilities of 100 MW AC or more by state; the count of states with any,
  and with any whose project year is 2019 or before.
- q1375: the NRC's daily power reactor status: reactors at 0% power each day; the days of 1 January to 11 December with 10 or
  more, 2026 and 2025.
- q1376: DOE's AFDC registrations of battery-electric cars by state, 2020 and 2025; the count where 2025 is three times 2020 or
  more.
- q1377: EIA-860M's operating generators (October 2026): the MW of generators whose operating year is 2026 by state and
  technology group; the count of states whose largest group is storage (and each other group).
- q1378 and q1379: refused: the Ember table as held holds demand and emissions only.
- q1380: Eurostat's household electricity (total final consumption) by country, 2010 and 2024; the 27 EU countries; the count
  where 2024 is lower.
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bs_cache.json"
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



REGIONS930 = ("CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48")
STATES48 = tuple(s for s in STATES51 if s not in ("AK", "HI", "DC"))
PADD = {"R10": "the East Coast", "R1X": "New England", "R1Y": "the Central Atlantic", "R1Z": "the Lower Atlantic", "R20": "the Midwest",
        "R30": "the Gulf Coast", "R40": "the Rocky Mountains", "R50": "the West Coast", "R5XCA": "the West Coast without California"}


# ---------------- BS1. What homes pay, against a year before
PRICE = {}


def res_price():
    if not PRICE:
        for r in rows("eia_retail_electricity_prices"):
            a = r["entity"].split(":")
            if len(a) == 4 and a[3] == "RES" and r["variable"] == "retail_price" and flt(r["value"]) is not None:
                PRICE[(a[2], r["ts_utc"][:7])] = float(r["value"])
    return PRICE


def q1361():
    p = res_price()
    st = [s for s in STATES51 if (s, "2026-09") in p and (s, "2025-09") in p]
    ch = {s: pct(p[(s, "2026-09")], p[(s, "2025-09")]) for s in st}
    hit = sorted(s for s in st if ch[s] >= 10)
    put("q1361", "held", len(st)); put("q1361", "count", len(hit)); put("q1361", "list", " ".join(hit))
    put("q1361", "count_fell", sum(1 for s in st if ch[s] < 0)); put("q1361", "list_fell", " ".join(sorted(s for s in st if ch[s] < 0)))
    put("q1361", "us_2026", p[("US", "2026-09")]); put("q1361", "us_2025", p[("US", "2025-09")]); put("q1361", "us_pct", pct(p[("US", "2026-09")], p[("US", "2025-09")]))
    for s in order(ch)[:5]:
        put("q1361", f"{s}_pct", ch[s])
    put("q1361", "lowest", top(ch, False)); put("q1361", "lowest_pct", ch[top(ch, False)])
    for y in [str(x) for x in range(2019, 2027)]:
        if all((s, f"{y}-09") in p and (s, f"{int(y) - 1}-09") in p for s in STATES51):
            put("q1361", f"run_count_{y}", sum(1 for s in STATES51 if pct(p[(s, f"{y}-09")], p[(s, f"{int(y) - 1}-09")]) >= 10))


    for y in ("2025", "2026"):
        for m in range(1, 13):
            k, k0 = f"{y}-{m:02d}", f"{int(y) - 1}-{m:02d}"
            if ("US", k) in p and ("US", k0) in p:
                put("q1361", f"us_yoy_{k}", pct(p[("US", k)], p[("US", k0)]))
            if y == "2026" and m <= 9:
                put("q1361", f"count10_{k}", sum(1 for s in STATES51 if (s, k) in p and (s, k0) in p and pct(p[(s, k)], p[(s, k0)]) >= 10))
    sales = {}
    for r in rows("eia_retail_sales_monthly"):
        a = r["entity"].split(":")
        if len(a) == 4 and a[1] == "retail_sales" and a[3] == "RES" and flt(r["value"]) is not None:
            sales[(a[2], r["ts_utc"][:7])] = float(r["value"])

    def twelve(s, y):
        ks = [f"{int(y) - 1}-{m:02d}" for m in range(10, 13)] + [f"{y}-{m:02d}" for m in range(1, 10)]
        if all((s, k) in p and (s, k) in sales for k in ks):
            return sum(p[(s, k)] * sales[(s, k)] for k in ks) / sum(sales[(s, k)] for k in ks)
    for y in ("2025", "2026"):
        st = [s for s in STATES51 if twelve(s, y) and twelve(s, str(int(y) - 1))]
        c = {s: pct(twelve(s, y), twelve(s, str(int(y) - 1))) for s in st}
        put("q1361", f"twelve_held_{y}", len(st)); put("q1361", f"twelve_count10_{y}", sum(1 for s in st if c[s] >= 10))
        put("q1361", f"twelve_list10_{y}", " ".join(sorted(s for s in st if c[s] >= 10))); put("q1361", f"twelve_fell_{y}", " ".join(sorted(s for s in st if c[s] < 0)))
        put("q1361", f"twelve_us_{y}", pct(twelve("US", y), twelve("US", str(int(y) - 1))))
        if y == "2026":
            put("q1361", "twelve_missing_2026", " ".join(s for s in STATES51 if s not in st))
            for s in ("OH", "DC", "PA", "VA", "MD", "NY", "CT", "NV"):
                if s in c:
                    put("q1361", f"twelve_{s}", c[s])


def q1362():
    g = {}
    for r in rows("eia_gas_prices_state_monthly"):
        a = r["entity"].split(":")
        if r["variable"] == "price_residential" and a[1] == "PRS" and flt(r["value"]) is not None:
            g[(a[2], r["ts_utc"][:7])] = float(r["value"])
    per = {}
    for code in sorted({k[0] for k in g}):
        s = "US" if code == "NUS" else code[1:]
        for y in ("2022", "2025", "2026"):
            ks = [f"{y}-{m:02d}" for m in range(1, 8)]
            if all((code, k) in g for k in ks):
                per[(s, y)] = sum(g[(code, k)] for k in ks) / 7
    st = [s for s in STATES51 if (s, "2026") in per and (s, "2022") in per]
    hit = sorted(s for s in st if per[(s, "2026")] > per[(s, "2022")])
    put("q1362", "held", len(st)); put("q1362", "count", len(hit)); put("q1362", "list", " ".join(hit))
    put("q1362", "missing", " ".join(s for s in STATES51 if s not in st))
    for y in ("2022", "2025", "2026"):
        put("q1362", f"us_{y}", per[("US", y)])
    st25 = [s for s in STATES51 if (s, "2026") in per and (s, "2025") in per]
    put("q1362", "held_2025", len(st25)); put("q1362", "count_above_2025", sum(1 for s in st25 if per[(s, "2026")] > per[(s, "2025")]))
    ch = {s: pct(per[(s, "2026")], per[(s, "2022")]) for s in st}
    put("q1362", "most", top(ch)); put("q1362", "most_pct", ch[top(ch)]); put("q1362", "least", top(ch, False)); put("q1362", "least_pct", ch[top(ch, False)])


def q1363():
    p = res_price()
    st = [s for s in STATES51 if (s, "2026-09") in p and (s, "2023-09") in p]
    hit = sorted(s for s in st if p[(s, "2026-09")] < p[(s, "2023-09")])
    put("q1363", "held", len(st)); put("q1363", "count", len(hit)); put("q1363", "list", " ".join(hit))
    for s in hit:
        put("q1363", f"{s}_2023", p[(s, "2023-09")]); put("q1363", f"{s}_2026", p[(s, "2026-09")])
    put("q1363", "us_2023", p[("US", "2023-09")]); put("q1363", "us_2026", p[("US", "2026-09")])
    put("q1363", "count_up_10", sum(1 for s in st if pct(p[(s, "2026-09")], p[(s, "2023-09")]) >= 10))


FUEL = {}


def fuel():
    if not FUEL:
        for r in rows("eia_regional_retail_fuel_prices"):
            if r["entity"].startswith("eia:EMM_EPMR_PTE_") and flt(r["value"]) is not None:
                FUEL[(r["entity"].split("_")[3], r["ts_utc"][:10])] = (float(r["value"]), r["node"])
    return FUEL


def q1364():
    f = fuel()
    a, b = "2026-12-07", "2025-12-08"
    held = [k for k in PADD if (k, a) in f and (k, b) in f]
    hit = [k for k in held if f[(k, a)][0] < f[(k, b)][0]]
    put("q1364", "held", len(held)); put("q1364", "count", len(hit)); put("q1364", "list", " ".join(hit))
    for k in held:
        put("q1364", f"{k}_2026", f[(k, a)][0]); put("q1364", f"{k}_2025", f[(k, b)][0])
    put("q1364", "us_2026", f[("NUS", a)][0]); put("q1364", "us_2025", f[("NUS", b)][0])
    other = sorted({k[0] for k in f if k[0] not in PADD and k[0] != "NUS" and (k[0], a) in f and (k[0], b) in f})
    put("q1364", "areas_other", len(other)); put("q1364", "areas_other_cheaper", sum(1 for k in other if f[(k, a)][0] < f[(k, b)][0]))
    put("q1364", "newest_week", max(k[1] for k in f if k[0] == "NUS"))


def q1365():
    f = fuel()
    for y, last in (("2026", "2026-12-07"), ("2025", "2025-12-08"), ("2024", "2024-12-09")):
        w = {d: v[0] for (k, d), v in f.items() if k == "NUS" and d[:4] == y and d <= last}
        put("q1365", f"weeks_{y}", len(w)); put("q1365", f"count_{y}", sum(1 for v in w.values() if v < 3))
        put("q1365", f"mean_{y}", sum(w.values()) / len(w)); put("q1365", f"low_{y}", min(w.values())); put("q1365", f"low_week_{y}", top(w, False))
        put("q1365", f"high_{y}", max(w.values())); put("q1365", f"high_week_{y}", top(w))
        put("q1365", f"under3_weeks_{y}", " ".join(sorted(d for d, v in w.items() if v < 3)))


# ---------------- BS2. The holidays and the winter on the grid
D930 = {}


def d930():
    if not D930:
        for r in rows("eia930_daily_demand"):
            if r["variable"] == "demand_mwh" and flt(r["value"]) is not None:
                D930[(r["entity"].split(":")[1], r["ts_utc"][:10])] = float(r["value"])
    return D930


def month_days(ym):
    return [f"{ym}-{d:02d}" for d in range(1, calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1] + 1)]


def q1366():
    d = d930()
    bas = sorted({b for (b, _) in d if b not in REGIONS930})
    for y in range(2019, 2026):
        ds = month_days(f"{y}-12")
        held = [b for b in bas if all((b, x) in d for x in ds)]
        hit = [b for b in held if top({x: d[(b, x)] for x in ds}, False) == f"{y}-12-25"]
        put("q1366", f"held_{y}", len(held)); put("q1366", f"count_{y}", len(hit)); put("q1366", f"list_{y}", " ".join(hit))
        u = {x: d[("US48", x)] for x in ds}
        put("q1366", f"us48_low_{y}", top(u, False)); put("q1366", f"us48_xmas_pct_{y}", pct(u[f"{y}-12-25"], sum(u.values()) / len(u)))


def q1367():
    d = d930()
    bas = sorted({b for (b, _) in d if b not in REGIONS930})
    for y, tg in (("2026", "2026-11-26"), ("2025", "2025-11-27")):
        ds = [x for x in month_days(f"{y}-11") if ("US48", x) in d]
        held = [b for b in bas if all((b, x) in d for x in ds)]
        hit = [b for b in held if top({x: d[(b, x)] for x in ds}, False) == tg]
        put("q1367", f"days_{y}", len(ds)); put("q1367", f"held_{y}", len(held)); put("q1367", f"count_{y}", len(hit)); put("q1367", f"list_{y}", " ".join(hit))
        u = {x: d[("US48", x)] for x in ds}
        put("q1367", f"us48_low_{y}", top(u, False)); put("q1367", f"us48_tg_pct_{y}", pct(u[tg], sum(u.values()) / len(u)))


def q1368():
    d = d930()
    bas = sorted({b for (b, _) in d if b not in REGIONS930}) + ["US48"]
    win = month_days("2025-12") + month_days("2026-01") + month_days("2026-02")
    summ = month_days("2025-06") + month_days("2025-07") + month_days("2025-08")
    held = [b for b in bas if b != "US48" and all((b, x) in d for x in win + summ)]
    hit = []
    for b in held + ["US48"]:
        w = {x: d[(b, x)] for x in win}; s = {x: d[(b, x)] for x in summ}
        r = pct(w[top(w)], s[top(s)])
        if b == "US48":
            put("q1368", "us48_pct", r); put("q1368", "us48_winter_day", top(w)); put("q1368", "us48_summer_day", top(s))
        elif r > 0:
            hit.append(b); put("q1368", f"{b}_pct", r); put("q1368", f"{b}_winter_day", top(w))
    put("q1368", "held", len(held)); put("q1368", "count", len(hit)); put("q1368", "list", " ".join(hit))
    for y in range(2019, 2026):
        w = month_days(f"{y}-12") + month_days(f"{y + 1}-01") + month_days(f"{y + 1}-02"); sm = month_days(f"{y}-06") + month_days(f"{y}-07") + month_days(f"{y}-08")
        hd = [b for b in bas if b != "US48" and all((b, x) in d for x in w + sm)]
        ws = {b: max(d[(b, x)] for x in w) for b in hd + ["US48"]}; ss = {b: max(d[(b, x)] for x in sm) for b in hd + ["US48"]}
        big = [b for b in hd if ss[b] >= 100000]
        put("q1368", f"run_held_{y}", len(hd)); put("q1368", f"run_count_{y}", sum(1 for b in hd if ws[b] > ss[b]))
        put("q1368", f"run_big_held_{y}", len(big)); put("q1368", f"run_big_list_{y}", " ".join(b for b in big if ws[b] > ss[b]))
        put("q1368", f"run_us48_pct_{y}", pct(ws["US48"], ss["US48"]))


# ---------------- BS3. Power cuts
REL = {}


def rel():
    if not REL:
        for r in rows("eia861_utility_reliability"):
            if r["variable"] in ("ieee_saidi_with_med", "ieee_saifi_with_med", "ieee_customers") and flt(r["value"]) is not None:
                REL.setdefault((r["entity"], r["x_state"], r["ts_utc"][:4]), {"name": r["node"]})[r["variable"]] = float(r["value"])
    return REL


def q1369():
    v = rel()
    for y in ("2024", "2025"):
        cu = collections.defaultdict(float); mi = collections.defaultdict(float); nm = {}; sts = collections.defaultdict(set)
        for (e, s, yy), d in v.items():
            if yy == y and "ieee_saidi_with_med" in d and d.get("ieee_customers", 0) > 0:
                u = e.split(":")[1]
                cu[u] += d["ieee_customers"]; mi[u] += d["ieee_saidi_with_med"] * d["ieee_customers"]; nm[u] = d["name"]; sts[u].add(s)
        big = [u for u in cu if cu[u] >= 100000]
        hit = sorted((u for u in big if mi[u] / cu[u] >= 1440), key=lambda u: (-mi[u] / cu[u], u))
        put("q1369", f"held_{y}", len(big)); put("q1369", f"count_{y}", len(hit))
        put("q1369", f"list_{y}", " | ".join(nm[u] for u in hit))
        put("q1369", f"customers_hit_{y}", sum(cu[u] for u in hit))
        for u in hit[:8]:
            put("q1369", f"{y}_{u}_hours", mi[u] / cu[u] / 60)
        put("q1369", f"count_12h_{y}", sum(1 for u in big if mi[u] / cu[u] >= 720))


def q1370():
    v = rel()
    num_ = collections.defaultdict(float); den = collections.defaultdict(float)
    for (e, s, y), d in v.items():
        if "ieee_saifi_with_med" in d and d.get("ieee_customers", 0) > 0 and s in STATES51:
            num_[(s, y)] += d["ieee_saifi_with_med"] * d["ieee_customers"]; den[(s, y)] += d["ieee_customers"]
    per = {k: num_[k] / den[k] for k in den}
    counts("q1370", per, ["2015", "2025"], 2.0, strict=True)
    for y in [str(x) for x in range(2015, 2026)]:
        put("q1370", f"run_count_{y}", sum(1 for (s, yy), x in per.items() if yy == y and x > 2))
        put("q1370", f"run_us_{y}", sum(num_[k] for k in den if k[1] == y) / sum(den[k] for k in den if k[1] == y))


# ---------------- BS4. The weather
def q1371():
    t = collections.defaultdict(dict)
    for r in rows("noaa_climdiv_state_monthly"):
        if r["variable"] == "temp_avg" and flt(r["value"]) is not None and flt(r["x_mean_1901_2000"]) is not None:
            t[(r["geo"][3:] or "US", r["ts_utc"][:4])][r["ts_utc"][5:7]] = (float(r["value"]), float(r["x_mean_1901_2000"]))
    ms = [f"{m:02d}" for m in range(1, 10)]
    for y in ("2019", "2025", "2026"):
        held = [s for s in STATES48 if all(m in t[(s, y)] for m in ms)]
        dev = {s: sum(t[(s, y)][m][0] - t[(s, y)][m][1] for m in ms) / 9 for s in held}
        hit = sorted(s for s in held if dev[s] > 0)
        put("q1371", f"held_{y}", len(held)); put("q1371", f"count_{y}", len(hit)); put("q1371", f"list_{y}", " ".join(hit))
        put("q1371", f"us_dev_{y}", sum(t[("US", y)][m][0] - t[("US", y)][m][1] for m in ms) / 9)
        if y == "2026":
            put("q1371", "warmest", top(dev)); put("q1371", "warmest_dev", dev[top(dev)]); put("q1371", "coolest", top(dev, False)); put("q1371", "coolest_dev", dev[top(dev, False)])
            put("q1371", "list_cooler", " ".join(sorted(s for s in held if dev[s] <= 0)))
    for y in range(2000, 2027):
        if all(m in t[("US", str(y))] for m in ms):
            put("q1371", f"run_us_dev_{y}", sum(t[("US", str(y))][m][0] - t[("US", str(y))][m][1] for m in ms) / 9)


def q1372():
    c = collections.defaultdict(float); n = collections.Counter()
    for r in rows("noaa_cpc_degree_days_daily"):
        e = r["entity"].split(":")[1]
        if r["variable"] == "cdd" and e in STATES48 and flt(r["value"]) is not None and r["ts_utc"][5:10] <= "10-21" and not (r["ts_utc"][:10] == "2024-02-29"):
            c[(e, r["ts_utc"][:4])] += float(r["value"]); n[(e, r["ts_utc"][:4])] += 1
    for y in ("2024", "2025"):
        held = [s for s in STATES48 if n[(s, "2026")] == 294 and n[(s, y)] == 294]
        hit = sorted(s for s in held if c[(s, "2026")] > c[(s, y)])
        put("q1372", f"held_vs_{y}", len(held)); put("q1372", f"count_vs_{y}", len(hit)); put("q1372", f"list_vs_{y}", " ".join(hit))
    for s in ("TX", "FL", "AZ", "NY", "OH"):
        for y in ("2024", "2025", "2026"):
            put("q1372", f"{s}_{y}", c[(s, y)])


# ---------------- BS5. Plants, reactors and cars
def q1373():
    n = collections.Counter(); mw = collections.defaultdict(float); off = collections.Counter()
    for r in rows("uswtdb_wind_turbines"):
        if r["project_year"] in ("2015", "2025") and r["state"] not in STATES51:
            off[(r["state"], r["offshore"], r["project_year"])] += 1
        if r["project_year"] in ("2015", "2025") and r["state"] in STATES51:
            n[(r["state"], r["project_year"])] += 1
            if flt(r["turbine_capacity_kw"]) is not None:
                mw[(r["state"], r["project_year"])] += float(r["turbine_capacity_kw"]) / 1000
    for y in ("2015", "2025"):
        st = sorted(s for (s, yy) in n if yy == y)
        put("q1373", f"count_{y}", len(st)); put("q1373", f"list_{y}", " ".join(st))
        put("q1373", f"turbines_{y}", sum(n[(s, y)] for s in st)); put("q1373", f"mw_{y}", sum(mw[(s, y)] for s in st))
        tops = sorted(st, key=lambda s: (-n[(s, y)], s))[:3]
        put("q1373", f"top3_{y}", " ".join(tops))
        for s in tops:
            put("q1373", f"{s}_turbines_{y}", n[(s, y)])
        put("q1373", f"not_state_{y}", " ".join(f"{k[0]}/{k[1]}:{c}" for k, c in sorted(off.items()) if k[2] == y))


def q1374():
    big = collections.Counter(); old = collections.Counter(); mw = collections.defaultdict(float)
    for r in rows("uspvdb_solar_facilities"):
        c = flt(r["capacity_ac_mw"])
        if c is not None and c >= 100:
            big[r["state"]] += 1; mw[r["state"]] += c
            if flt(r["project_year"]) is not None and float(r["project_year"]) <= 2019:
                old[r["state"]] += 1
    put("q1374", "count_2026", len(big)); put("q1374", "list_2026", " ".join(sorted(big)))
    put("q1374", "count_2019", len(old)); put("q1374", "list_2019", " ".join(sorted(old)))
    put("q1374", "farms_2026", sum(big.values())); put("q1374", "farms_2019", sum(old.values()))
    for s in order(big)[:3]:
        put("q1374", f"{s}_farms", big[s]); put("q1374", f"{s}_mw", mw[s])
    put("q1374", "top3", " ".join(order(big)[:3]))


def q1375():
    z = collections.Counter(); held = collections.Counter()
    for r in rows("nrc_reactor_status"):
        if r["variable"] == "power_pct" and flt(r["value"]) is not None:
            held[r["ts_utc"][:10]] += 1
            if float(r["value"]) == 0:
                z[r["ts_utc"][:10]] += 1
    for y in ("2025", "2026"):
        ds = [d for d in held if d[:4] == y and d[5:] <= "12-11"]
        put("q1375", f"days_{y}", len(ds)); put("q1375", f"count_{y}", sum(1 for d in ds if z[d] >= 10))
        m = {d: z[d] for d in ds}
        put("q1375", f"most_{y}", m[top(m)]); put("q1375", f"most_day_{y}", top(m))
        put("q1375", f"mean_{y}", sum(m.values()) / len(m)); put("q1375", f"reactors_{y}", max(held[d] for d in ds))


def q1376():
    v = {}
    for r in rows("afdc_vehicle_registrations_annual"):
        if r["variable"] == "registrations_ev" and flt(r["value"]) is not None:
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    st = [s for s in STATES51 if (s, "2020") in v and (s, "2025") in v and v[(s, "2020")] > 0]
    x = {s: v[(s, "2025")] / v[(s, "2020")] for s in st}
    hit = sorted(s for s in st if x[s] >= 3)
    put("q1376", "held", len(st)); put("q1376", "count", len(hit)); put("q1376", "list", " ".join(hit))
    put("q1376", "us_2020", v[("US", "2020")]); put("q1376", "us_2025", v[("US", "2025")])
    put("q1376", "most", top(x)); put("q1376", "most_x", x[top(x)]); put("q1376", "least", top(x, False)); put("q1376", "least_x", x[top(x, False)])
    put("q1376", "CA_2020", v[("CA", "2020")]); put("q1376", "CA_2025", v[("CA", "2025")])


def q1377():
    mw = collections.defaultdict(float)
    for r in rows("eia860m_operating_generators"):
        if r["operating_year"] == "2026" and flt(r["capacity_mw"]) is not None and r["state"] in STATES51:
            mw[(r["state"], r["technology_group"])] += float(r["capacity_mw"])
    st = sorted({s for s, _ in mw})
    lead = {s: top({g: x for (ss, g), x in mw.items() if ss == s}) for s in st}
    for g in sorted(set(lead.values())):
        hit = sorted(s for s in st if lead[s] == g)
        put("q1377", f"count_{g}", len(hit)); put("q1377", f"list_{g}", " ".join(hit))
    put("q1377", "held", len(st))
    tot = collections.defaultdict(float)
    for (s, g), x in mw.items():
        tot[g] += x
    for g in tot:
        put("q1377", f"us_{g}_mw", tot[g])


# ---------------- BS6. The world
def q1378():
    put("q1378", "status", "refused: the Ember table as held (owid_ember_electricity_annual) holds demand and emissions only, no source")


def q1379():
    put("q1379", "status", "refused: the Ember table as held (owid_ember_electricity_annual) holds demand and emissions only, no source")


def q1380():
    v = {}
    for r in rows("eurostat_household_electricity_annual"):
        if r["variable"] == "total" and flt(r["value"]) is not None:
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    st = [c for c in EU27 if (c, "2010") in v and (c, "2024") in v]
    hit = sorted(c for c in st if v[(c, "2024")] < v[(c, "2010")])
    put("q1380", "held", len(st)); put("q1380", "count", len(hit)); put("q1380", "list", " ".join(hit))
    put("q1380", "missing", " ".join(c for c in EU27 if c not in st))
    put("q1380", "eu_2010", v[("EU27_2020", "2010")] / 1e6); put("q1380", "eu_2024", v[("EU27_2020", "2024")] / 1e6)
    ch = {c: pct(v[(c, "2024")], v[(c, "2010")]) for c in st}
    put("q1380", "most_fall", top(ch, False)); put("q1380", "most_fall_pct", ch[top(ch, False)]); put("q1380", "most_rise", top(ch)); put("q1380", "most_rise_pct", ch[top(ch)])
    for c in ("DE", "FR", "IT", "ES"):
        if c in ch:
            put("q1380", f"{c}_pct", ch[c])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1361, 1381)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBS.json")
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
    open(os.path.join(HERE, "count_check_bs.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
