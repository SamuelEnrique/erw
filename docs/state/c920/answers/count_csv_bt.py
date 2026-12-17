"""Chain 920, Part BT, route 2: the headline figures of q1381 to q1400 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBT.json).

Written from questions_bt.md and the tables' shapes (explore_bt.py, read after the questions were committed) before route 1's
code was written. Rounding is left to the sentences.
By rule:
- q1381: NCEI's storm events: event types winter storm, ice storm and blizzard, by the month of NCEI's local begin time; the 50
  states and DC (marine zones, lakes and territories left out); the count of states with one or more, January 2026 and January
  2025, and each January 2015 to 2026; the events counted beside.
- q1382: NOAA's state climate months: January's average temperature less the 1901 to 2000 mean of January; the 48 contiguous
  states; the count below it, January 2026 and January 2025, and each January 2000 to 2026; the contiguous US beside.
- q1383: ERCOT's real-time settlement point price at the hub average (HB_HUBAVG), every interval held averaged over the day in
  Central time; winter is December to February; the days at 100 dollars a MWh or more, each winter from 2015 to 2016 to 2025 to 2026.
- q1384: EIA-930's daily total interchange of each balancing authority (EIA's regions and US48 left out), positive when it sends
  more than it takes; summed over the winter's days; operators holding every day; the count with a negative sum, each winter
  2019 to 2020 to 2025 to 2026.
- q1385: EIA-930's hourly generation by fuel in EIA's 13 regions, coal, summed over January's hours (MWh); January 2026 against
  January 2025; the count of regions higher; the lower 48 beside.
- q1386: EIA's natural gas delivered to homes by state (MMcf); January 2026 against the highest January of 2001 to 2025; the 50
  states and DC; the count above it.
- q1387: EIA's electricity sold to homes by state (retail sales, residential); the same rule as q1386.
- q1388: EIA's Monthly Energy Review: total primary energy consumption (TETCBUS) and total renewable energy consumption (RETCBUS),
  each month January to August 2026 against the same month of 2025; the count of months higher.
- q1389: EIA's cost of natural gas delivered to power plants by state (USD a million Btu), September 2026 against September 2025;
  states holding both; the count higher; the US beside.
- q1390: EIA's coal stocks at power plants of the electric power sector by state (code 98) at the end of July; states with a stock
  above zero in July 2025; the count lower in July 2026.
- q1391: refused: EIA's capacity factors as the ERW holds them run from January 2023 to December 2025.
- q1392: EIA's LNG exports by terminal (MMcf), January to September 2026 against the same months of 2025; a month with no row
  ships nothing; terminals that shipped in either span; the count higher in 2026.
- q1393: EIA's net generation by state and fuel: utility-scale solar (SUN, small-scale DPV left out) against coal (COW), summed over
  January to September; a state with no coal row has none; the 50 states and DC holding every month's total; 2026 and 2019.
- q1394: the same table: natural gas (NG) over all fuels (ALL), January to September; the count at a half or more; 2026 and 2019.
- q1395: CAISO's daily curtailment of solar and wind (MWh, both summed); 1 January to 12 December 2026 and 2025; the days at 10,000
  MWh or more.
- q1396: EIA-860M's operating generators (the list as held is October 2026's): nameplate MW by state of generators whose
  operating year is 2026 (January to October) against 2025 (the whole year); the count of states where 2026 is larger.
- q1397: EIA-860M's planned generators (October 2026's list): nameplate MW by state with a planned operation date in December 2026;
  the count of states at 100 MW or more; December's share of the MW dated November and December 2026.
- q1398: EIA-860M's retired generators (August 2026's list): coal generators (energy source BIT, SUB, LIG, RC, WC, ANT, SC) by state
  of the year of the retirement date; the count of states with one or more, 2025 and 2015, and each year 2015 to 2025.
- q1399: Eurostat's monthly electricity available for the internal market (AIM) of the 27 EU countries, January 2026 against
  January 2025; the count higher.
- q1400: EIA's net imports of crude oil and products by partner (kbbl/d); partners with an ISO alpha-3 code (EIA's areas left out);
  the count negative (a net export from the US), July 2026 and July 2010, and each July between.
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys, zoneinfo
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bt_cache.json"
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
CT = zoneinfo.ZoneInfo("America/Chicago")


def month_days(ym):
    return [f"{ym}-{d:02d}" for d in range(1, calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1] + 1)]


def winter_days(y):
    return month_days(f"{y}-12") + month_days(f"{y + 1}-01") + month_days(f"{y + 1}-02")


# ---------------- BT1. Winter on the grid and in the weather
def q1381():
    ev = collections.defaultdict(set); n = collections.Counter()
    for r in rows("noaa_ncei_storm_events"):
        if r["event_type"] in ("winter_storm", "ice_storm", "blizzard") and r["x_begin_local"][5:7] == "01" and r["x_geo"][3:] in STATES51:
            y = r["x_begin_local"][:4]
            ev[y].add(r["x_geo"][3:]); n[y] += 1
    for y in [str(x) for x in range(2015, 2027)]:
        put("q1381", f"count_{y}", len(ev[y])); put("q1381", f"events_{y}", n[y])
    put("q1381", "list_2026", " ".join(sorted(ev["2026"]))); put("q1381", "list_2025", " ".join(sorted(ev["2025"])))
    put("q1381", "only_2026", " ".join(sorted(ev["2026"] - ev["2025"])))


def q1382():
    t = {}
    for r in rows("noaa_climdiv_state_monthly"):
        if r["variable"] == "temp_avg" and r["ts_utc"][5:7] == "01" and flt(r["value"]) is not None and flt(r["x_mean_1901_2000"]) is not None:
            t[(r["geo"][3:] or "US", r["ts_utc"][:4])] = float(r["value"]) - float(r["x_mean_1901_2000"])
    for y in [str(x) for x in range(2000, 2027)]:
        held = [s for s in STATES48 if (s, y) in t]
        hit = sorted(s for s in held if t[(s, y)] < 0)
        put("q1382", f"held_{y}", len(held)); put("q1382", f"count_{y}", len(hit))
        if ("US", y) in t:
            put("q1382", f"us_dev_{y}", t[("US", y)])
    for y in ("2025", "2026"):
        put("q1382", f"list_{y}", " ".join(sorted(s for s in STATES48 if (s, y) in t and t[(s, y)] < 0)))
    d = {s: t[(s, "2026")] for s in STATES48 if (s, "2026") in t}
    put("q1382", "coldest", top(d, False)); put("q1382", "coldest_dev", d[top(d, False)])


def q1383():
    s = collections.defaultdict(float); c = collections.Counter()
    for r in rows("ercot_all_hub_prices_history"):
        if r["entity"] == "ercot:HB_HUBAVG" and r["market"] == "ercot_rtm" and flt(r["value"]) is not None:
            t = datetime.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).astimezone(CT)
            k = t.strftime("%Y-%m-%d"); s[k] += float(r["value"]); c[k] += 1
    for y in range(2015, 2026):
        ds = [d for d in winter_days(y) if c[d]]
        hit = [d for d in ds if s[d] / c[d] >= 100]
        put("q1383", f"held_{y}", len(ds)); put("q1383", f"count_{y}", len(hit))
        put("q1383", f"mean_{y}", sum(s[d] for d in ds) / sum(c[d] for d in ds))
        put("q1383", f"max_{y}", max(s[d] / c[d] for d in ds)); put("q1383", f"max_day_{y}", sorted(ds, key=lambda d: (-s[d] / c[d], d))[0])
    put("q1383", "list_2025", " ".join(d for d in winter_days(2025) if c[d] and s[d] / c[d] >= 100))
    dec = [d for d in month_days("2026-12") if c[d] == 96]
    put("q1383", "held_dec2026", len(dec)); put("q1383", "last_dec2026", dec[-1]); put("q1383", "count_dec2026", sum(1 for d in dec if s[d] / c[d] >= 100))
    put("q1383", "mean_dec2026", sum(s[d] for d in dec) / sum(c[d] for d in dec)); put("q1383", "max_dec2026", max(s[d] / c[d] for d in dec))
    put("q1383", "max_day_dec2026", sorted(dec, key=lambda d: (-s[d] / c[d], d))[0])


def q1384():
    d = {}
    for r in rows("eia930_daily_total_interchange"):
        b = r["entity"].split(":")[1]
        if b not in REGIONS930 and flt(r["value"]) is not None:
            d[(b, r["ts_utc"][:10])] = float(r["value"])
    bas = sorted({b for b, _ in d})
    for y in range(2019, 2026):
        w = winter_days(y)
        held = [b for b in bas if all((b, x) in d for x in w)]
        tot = {b: sum(d[(b, x)] for x in w) for b in held}
        hit = sorted(b for b in held if tot[b] < 0)
        put("q1384", f"held_{y}", len(held)); put("q1384", f"count_{y}", len(hit)); put("q1384", f"list_{y}", " ".join(hit))
        if y == 2025:
            for b in ("ERCO", "PJM", "MISO", "SWPP", "ISNE", "NYIS", "CISO", "TVA", "SOCO", "DUK", "BPAT", "FPL"):
                if b in tot:
                    put("q1384", f"{b}_gwh", tot[b] / 1000)


def q1385():
    g = collections.defaultdict(float); h = collections.Counter()
    for r in rows("eia930_region_fuel_hourly"):
        if r["variable"] == "net_generation_coal_mw" and r["ts_utc"][:7] in ("2025-01", "2026-01") and flt(r["value"]) is not None:
            k = (r["entity"].split(":")[1], r["ts_utc"][:4]); g[k] += float(r["value"]); h[k] += 1
    regs = sorted({k[0] for k in g if k[0] != "US48"})
    held = [x for x in regs if (x, "2025") in g and (x, "2026") in g]
    hit = sorted(x for x in held if g[(x, "2026")] > g[(x, "2025")])
    put("q1385", "held", len(held)); put("q1385", "count", len(hit)); put("q1385", "list", " ".join(hit))
    put("q1385", "hours_min", min(h[(x, y)] for x in held for y in ("2025", "2026")))
    for x in held:
        put("q1385", f"{x}_2026_gwh", g[(x, "2026")] / 1000); put("q1385", f"{x}_2025_gwh", g[(x, "2025")] / 1000)
    us = {y: sum(g[(x, y)] for x in held) for y in ("2025", "2026")}
    put("q1385", "sum_2026_gwh", us["2026"] / 1000); put("q1385", "sum_2025_gwh", us["2025"] / 1000); put("q1385", "sum_pct", pct(us["2026"], us["2025"]))


# ---------------- BT2. Homes in the cold
def january_record(q, table, pick):
    v = {}
    for r in rows(table):
        k = pick(r)
        if k and r["ts_utc"][5:7] == "01" and flt(r["value"]) is not None:
            v[(k, r["ts_utc"][:4])] = float(r["value"])
    held = [s for s in STATES51 if (s, "2026") in v and all((s, str(y)) in v for y in range(2001, 2026))]
    best = {s: max(v[(s, str(y))] for y in range(2001, 2026)) for s in held}
    hit = sorted(s for s in held if v[(s, "2026")] > best[s])
    put(q, "held", len(held)); put(q, "count", len(hit)); put(q, "list", " ".join(hit))
    if ("US", "2026") in v:
        us = [v[("US", str(y))] for y in range(2001, 2026) if ("US", str(y)) in v]
        put(q, "us_2026", v[("US", "2026")]); put(q, "us_best_before", max(us)); put(q, "us_2025", v[("US", "2025")])
        put(q, "us_rank_2026", 1 + sum(1 for x in us if x > v[("US", "2026")]))
    put(q, "us_sum_states_2026", sum(v[(s, "2026")] for s in held)); put(q, "us_sum_states_2025", sum(v[(s, "2025")] for s in held))
    yr = {y: sum(v[(s, str(y))] for s in held) for y in range(2001, 2027)}
    put(q, "sum_rank_2026", 1 + sum(1 for y in range(2001, 2026) if yr[y] > yr[2026])); put(q, "sum_best_year", str(max(range(2001, 2027), key=lambda y: (yr[y], -y))))


def q1386():
    january_record("q1386", "eia_gas_consumption_state_monthly",
                   lambda r: (r["geo"][3:] if r["geo"].startswith("US-") else ("US" if r["geo"] == "US" else None)) if r["variable"] == "consumption_residential" else None)


def q1387():
    def pick(r):
        a = r["entity"].split(":")
        return a[2] if len(a) == 4 and a[1] == "retail_sales" and a[3] == "RES" else None
    january_record("q1387", "eia_retail_sales_monthly", pick)


def q1388():
    v = {}
    for r in rows("eia_primary_energy_monthly"):
        if r["entity"] in ("eia:TETCBUS", "eia:RETCBUS") and flt(r["value"]) is not None:
            v[(r["entity"][4:], r["ts_utc"][:7])] = float(r["value"])
    for e in ("TETCBUS", "RETCBUS"):
        ms = [m for m in range(1, 13) if (e, f"2026-{m:02d}") in v and (e, f"2025-{m:02d}") in v]
        hit = [m for m in ms if v[(e, f"2026-{m:02d}")] > v[(e, f"2025-{m:02d}")]]
        put("q1388", f"{e}_held", len(ms)); put("q1388", f"{e}_count", len(hit)); put("q1388", f"{e}_months", " ".join(f"{m:02d}" for m in hit))
        a = sum(v[(e, f"2026-{m:02d}")] for m in ms); b = sum(v[(e, f"2025-{m:02d}")] for m in ms)
        put("q1388", f"{e}_2026", a); put("q1388", f"{e}_2025", b); put("q1388", f"{e}_pct", pct(a, b))
        for m in ms:
            put("q1388", f"{e}_pct_{m:02d}", pct(v[(e, f"2026-{m:02d}")], v[(e, f"2025-{m:02d}")]))
    put("q1388", "renew_share_2026", 100 * put_get("q1388", "RETCBUS_2026") / put_get("q1388", "TETCBUS_2026"))
    put("q1388", "renew_share_2025", 100 * put_get("q1388", "RETCBUS_2025") / put_get("q1388", "TETCBUS_2025"))


def put_get(q, k):
    return R2[q][k]


# ---------------- BT3. Power plants' fuel
def q1389():
    v = {}
    for r in rows("eia_power_plant_fuel_costs"):
        a = r["entity"].split(":")
        if r["variable"] == "cost_per_mmbtu" and len(a) == 4 and a[3] == "NG" and r["ts_utc"][:7] in ("2025-09", "2026-09") and flt(r["value"]) is not None:
            v[(a[2], r["ts_utc"][:4])] = float(r["value"])
    held = [s for s in STATES51 if (s, "2025") in v and (s, "2026") in v]
    hit = sorted(s for s in held if v[(s, "2026")] > v[(s, "2025")])
    put("q1389", "held", len(held)); put("q1389", "count", len(hit)); put("q1389", "list", " ".join(hit))
    put("q1389", "list_lower", " ".join(sorted(s for s in held if v[(s, "2026")] < v[(s, "2025")])))
    if ("US", "2026") in v:
        put("q1389", "us_2026", v[("US", "2026")]); put("q1389", "us_2025", v[("US", "2025")]); put("q1389", "us_pct", pct(v[("US", "2026")], v[("US", "2025")]))
    ch = {s: pct(v[(s, "2026")], v[(s, "2025")]) for s in held}
    put("q1389", "most_up", top(ch)); put("q1389", "most_up_pct", ch[top(ch)]); put("q1389", "most_down", top(ch, False)); put("q1389", "most_down_pct", ch[top(ch, False)])


def q1390():
    v = {}
    for r in rows("eia_power_fuel_stocks_monthly"):
        a = r["entity"].split(":")
        if len(a) == 4 and a[2] == "98" and a[3] == "COL" and r["ts_utc"][:7] in ("2025-07", "2026-07") and flt(r["value"]) is not None:
            v[(a[1], r["ts_utc"][:4])] = float(r["value"])
    held = [s for s in STATES51 if (s, "2025") in v and (s, "2026") in v and v[(s, "2025")] > 0]
    hit = sorted(s for s in held if v[(s, "2026")] < v[(s, "2025")])
    put("q1390", "held", len(held)); put("q1390", "count", len(hit)); put("q1390", "list", " ".join(hit))
    put("q1390", "list_more", " ".join(sorted(s for s in held if v[(s, "2026")] > v[(s, "2025")])))
    if ("US", "2026") in v:
        put("q1390", "us_2026_mt", v[("US", "2026")] / 1e6); put("q1390", "us_2025_mt", v[("US", "2025")] / 1e6); put("q1390", "us_pct", pct(v[("US", "2026")], v[("US", "2025")]))


def q1391():
    ys = sorted({r["ts_utc"][:7] for r in rows("eia_capacity_factors_monthly")})
    put("q1391", "first_month", ys[0]); put("q1391", "last_month", ys[-1])


def q1392():
    v = collections.defaultdict(float); held = set()
    for r in rows("eia_lng_exports_monthly"):
        if r["variable"] == "export_volume" and flt(r["value"]) is not None and r["ts_utc"][:4] in ("2025", "2026") and int(r["ts_utc"][5:7]) <= 9:
            t = r["entity"].split("_")[3].split("-")[0]
            v[(t, r["ts_utc"][:4])] += float(r["value"]); held.add(t)
    ts = sorted(t for t in held if v[(t, "2025")] > 0 or v[(t, "2026")] > 0)
    hit = sorted(t for t in ts if v[(t, "2026")] > v[(t, "2025")])
    put("q1392", "held", len(ts)); put("q1392", "count", len(hit)); put("q1392", "list", " ".join(hit))
    put("q1392", "new_2026", " ".join(t for t in ts if v[(t, "2025")] == 0))
    for t in ts:
        put("q1392", f"{t}_2026_bcf", v[(t, "2026")] / 1000); put("q1392", f"{t}_2025_bcf", v[(t, "2025")] / 1000)
    a = sum(v[(t, "2026")] for t in ts); b = sum(v[(t, "2025")] for t in ts)
    put("q1392", "all_2026_bcf", a / 1000); put("q1392", "all_2025_bcf", b / 1000); put("q1392", "all_pct", pct(a, b))


# ---------------- BT4. What made the electricity
GEN = {}


def gen():
    if not GEN:
        for r in rows("eia_state_generation_monthly"):
            a = r["entity"].split(":")
            if len(a) == 4 and r["ts_utc"][:4] in ("2019", "2026") and int(r["ts_utc"][5:7]) <= 9 and flt(r["value"]) is not None:
                GEN[(a[2], a[3], r["ts_utc"][:7])] = float(r["value"])
    return GEN


def gen_sum(s, f, y):
    g = gen()
    return sum(g.get((s, f, f"{y}-{m:02d}"), 0.0) for m in range(1, 10))


def gen_held(s, y):
    return all((s, "ALL", f"{y}-{m:02d}") in gen() for m in range(1, 10))


def q1393():
    for y in ("2019", "2026"):
        held = [s for s in STATES51 if gen_held(s, y)]
        hit = sorted(s for s in held if gen_sum(s, "SUN", y) > gen_sum(s, "COW", y))
        put("q1393", f"held_{y}", len(held)); put("q1393", f"count_{y}", len(hit)); put("q1393", f"list_{y}", " ".join(hit))
        put("q1393", f"no_coal_{y}", len([s for s in held if gen_sum(s, "COW", y) == 0]))
        put("q1393", f"us_sun_{y}_twh", gen_sum("US", "SUN", y) / 1e6); put("q1393", f"us_cow_{y}_twh", gen_sum("US", "COW", y) / 1e6)
    put("q1393", "both_coal_2026", " ".join(s for s in put_get("q1393", "list_2026").split() if gen_sum(s, "COW", "2026") > 0))
    for y in ("2019", "2026"):
        big = [s for s in STATES51 if gen_held(s, y) and gen_sum(s, "COW", y) >= 1e6]
        put("q1393", f"bigcoal_{y}", len(big)); put("q1393", f"bigcoal_solar_{y}", " ".join(s for s in big if gen_sum(s, "SUN", y) > gen_sum(s, "COW", y)))
    tx = collections.defaultdict(float)
    for r in rows("eia_state_generation_monthly"):
        a = r["entity"].split(":")
        if len(a) == 4 and a[2] == "TX" and a[3] in ("SUN", "COW") and "2019" <= r["ts_utc"][:4] <= "2026" and flt(r["value"]) is not None:
            tx[(a[3], r["ts_utc"][:7])] = float(r["value"])
    for y in range(2019, 2027):
        for fu in ("SUN", "COW"):
            put("q1393", f"tx_{fu.lower()}_{y}_twh", sum(tx[(fu, f"{y}-{m:02d}")] for m in range(1, 10)) / 1e6)
    put("q1393", "tx_months_solar_2026", " ".join(f"{m:02d}" for m in range(1, 10) if tx[("SUN", f"2026-{m:02d}")] > tx[("COW", f"2026-{m:02d}")]))
    put("q1393", "tx_sun_2025_year_twh", sum(tx[("SUN", f"2025-{m:02d}")] for m in range(1, 13)) / 1e6)
    put("q1393", "tx_cow_2025_year_twh", sum(tx[("COW", f"2025-{m:02d}")] for m in range(1, 13)) / 1e6)


def q1394():
    for y in ("2019", "2026"):
        held = [s for s in STATES51 if gen_held(s, y)]
        sh = {s: 100 * gen_sum(s, "NG", y) / gen_sum(s, "ALL", y) for s in held}
        hit = sorted(s for s in held if sh[s] >= 50)
        put("q1394", f"held_{y}", len(held)); put("q1394", f"count_{y}", len(hit)); put("q1394", f"list_{y}", " ".join(hit))
        put("q1394", f"us_share_{y}", 100 * gen_sum("US", "NG", y) / gen_sum("US", "ALL", y))
        if y == "2026":
            put("q1394", "top", top(sh)); put("q1394", "top_share", sh[top(sh)])
            put("q1394", "TX_share_2026", sh["TX"]); put("q1394", "FL_share_2026", sh["FL"]); put("q1394", "PA_share_2026", sh["PA"])


def q1395():
    v = collections.defaultdict(float); seen = collections.defaultdict(set)
    for r in rows("caiso_curtailment_daily"):
        if r["variable"] in ("curtailed_solar_mwh", "curtailed_wind_mwh") and flt(r["value"]) is not None:
            v[r["ts_utc"][:10]] += float(r["value"]); seen[r["ts_utc"][:10]].add(r["variable"])
    for y in ("2025", "2026"):
        ds = [d for d in v if d[:4] == y and d[5:] <= "12-12"]
        hit = [d for d in ds if v[d] >= 10000]
        put("q1395", f"held_{y}", len(ds)); put("q1395", f"count_{y}", len(hit)); put("q1395", f"total_{y}_gwh", sum(v[d] for d in ds) / 1000)
        put("q1395", f"max_{y}", max(v[d] for d in ds)); put("q1395", f"max_day_{y}", sorted(ds, key=lambda d: (-v[d], d))[0])
        put("q1395", f"months_{y}", " ".join(sorted({d[5:7] for d in hit})))
        for m in range(1, 13):
            put("q1395", f"count_{y}_{m:02d}", sum(1 for d in hit if int(d[5:7]) == m))


# ---------------- BT5. The year's new plants and closures
def q1396():
    v = collections.defaultdict(float); n = collections.Counter(); mo = set()
    for r in rows("eia860m_operating_generators"):
        y = r["operating_year"]
        if y in ("2025", "2026") and flt(r["capacity_mw"]) is not None and r["state"] in STATES51:
            v[(r["state"], y)] += float(r["capacity_mw"]); n[y] += 1
            if y == "2026":
                mo.add(r["operating_month"])
    st = sorted({s for s, _ in v})
    hit = sorted(s for s in st if v[(s, "2026")] > v[(s, "2025")])
    put("q1396", "states_any", len(st)); put("q1396", "count", len(hit)); put("q1396", "list", " ".join(hit))
    put("q1396", "last_month_2026", max(mo, key=lambda m: int(float(m))))
    put("q1396", "us_2026_gw", sum(v[(s, "2026")] for s in st) / 1000); put("q1396", "us_2025_gw", sum(v[(s, "2025")] for s in st) / 1000)
    put("q1396", "gens_2026", n["2026"]); put("q1396", "gens_2025", n["2025"])
    for s in ("TX", "CA", "AZ", "OH", "VA"):
        put("q1396", f"{s}_2026_mw", v[(s, "2026")]); put("q1396", f"{s}_2025_mw", v[(s, "2025")])


def q1397():
    v = collections.defaultdict(float); n = collections.Counter(); tech = collections.defaultdict(float)
    for r in rows("eia860m_planned_generators"):
        m = r["planned_operation_date"][:7]
        if m in ("2026-11", "2026-12") and flt(r["capacity_mw"]) is not None:
            v[(r["state"], m)] += float(r["capacity_mw"]); n[m] += 1
            if m == "2026-12":
                tech[r["technology_group"] or r["energy_source"]] += float(r["capacity_mw"])
    st = sorted({s for s, m in v if m == "2026-12"})
    hit = sorted(s for s in st if v[(s, "2026-12")] >= 100)
    put("q1397", "states_any", len(st)); put("q1397", "count", len(hit)); put("q1397", "list", " ".join(hit))
    dec = sum(v[(s, "2026-12")] for s in st); nov = sum(v[(s, m)] for s, m in list(v) if m == "2026-11")
    put("q1397", "dec_gw", dec / 1000); put("q1397", "nov_gw", nov / 1000); put("q1397", "dec_share", 100 * dec / (dec + nov))
    put("q1397", "gens_dec", n["2026-12"]); put("q1397", "gens_nov", n["2026-11"])
    for t in order(tech)[:4]:
        put("q1397", f"tech_{t}_gw", tech[t] / 1000)
    d = {s: v[(s, "2026-12")] for s in st}
    put("q1397", "top", top(d)); put("q1397", "top_mw", d[top(d)])


COAL = ("BIT", "SUB", "LIG", "RC", "WC", "ANT", "SC")


def q1398():
    v = collections.defaultdict(set); mw = collections.defaultdict(float)
    for r in rows("eia860m_retired_generators_all"):
        if r["energy_source"] in COAL and r["state"] in STATES51 and r["retirement_date"]:
            y = r["retirement_date"][:4]
            v[y].add(r["state"]); mw[y] += float(r["capacity_mw"] or 0)
    for y in [str(x) for x in range(2015, 2027)]:
        put("q1398", f"count_{y}", len(v[y])); put("q1398", f"gw_{y}", mw[y] / 1000)
    put("q1398", "list_2025", " ".join(sorted(v["2025"]))); put("q1398", "list_2015", " ".join(sorted(v["2015"])))
    pv = collections.defaultdict(set); pmw = collections.defaultdict(float); pn = collections.Counter()
    for r in rows("eia860m_operating_generators"):
        if r["energy_source"] in COAL and r["state"] in STATES51 and r["planned_retirement_date"][:4] in ("2026", "2027"):
            y = r["planned_retirement_date"][:4]
            pv[y].add(r["state"]); pmw[y] += float(r["capacity_mw"] or 0); pn[y] += 1
    for y in ("2026", "2027"):
        put("q1398", f"planned_gw_{y}", pmw[y] / 1000); put("q1398", f"planned_units_{y}", pn[y]); put("q1398", f"planned_list_{y}", " ".join(sorted(pv[y])))


# ---------------- BT6. The world
def q1399():
    v = {}
    for r in rows("eurostat_electricity_monthly"):
        if r["variable"] == "flow:AIM" and r["ts_utc"][:7] in ("2025-01", "2026-01") and flt(r["value"]) is not None:
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    held = [c for c in EU27 if (c, "2025") in v and (c, "2026") in v]
    hit = sorted(c for c in held if v[(c, "2026")] > v[(c, "2025")])
    put("q1399", "held", len(held)); put("q1399", "count", len(hit)); put("q1399", "list", " ".join(hit))
    put("q1399", "missing", " ".join(c for c in EU27 if c not in held))
    if ("EU27_2020", "2026") in v:
        put("q1399", "eu_pct", pct(v[("EU27_2020", "2026")], v[("EU27_2020", "2025")])); put("q1399", "eu_2026_twh", v[("EU27_2020", "2026")] / 1e6)
    ch = {c: pct(v[(c, "2026")], v[(c, "2025")]) for c in held}
    put("q1399", "most_up", top(ch)); put("q1399", "most_up_pct", ch[top(ch)]); put("q1399", "most_down", top(ch, False)); put("q1399", "most_down_pct", ch[top(ch, False)])
    for c in ("DE", "FR", "IT", "ES", "PL"):
        if c in ch:
            put("q1399", f"{c}_pct", ch[c])


def q1400():
    v = {}
    for r in rows("eia_net_imports_monthly"):
        p = r["x_partner"]
        if r["variable"] == "net_imports_crude_and_products" and re.fullmatch(r"[A-Z]{3}", p) and r["ts_utc"][5:7] == "07" and flt(r["value"]) is not None:
            v[(p, r["ts_utc"][:4])] = float(r["value"])
        if r["variable"] == "net_imports_crude_and_products" and p == "NUS-Z00" and r["ts_utc"][5:7] == "07" and flt(r["value"]) is not None:
            v[("WORLD", r["ts_utc"][:4])] = float(r["value"])
    for y in [str(x) for x in range(2010, 2027)]:
        ps = [p for (p, yy) in v if yy == y and p != "WORLD"]
        hit = sorted(p for p in ps if v[(p, y)] < 0)
        put("q1400", f"held_{y}", len(ps)); put("q1400", f"count_{y}", len(hit))
        if ("WORLD", y) in v:
            put("q1400", f"world_{y}", v[("WORLD", y)])
    put("q1400", "list_2026_top", " ".join(sorted((p for (p, yy) in v if yy == "2026" and p != "WORLD" and v[(p, yy)] < 0), key=lambda p: (v[(p, "2026")], p))[:8]))
    for p in ("CAN", "MEX", "NLD", "CHN", "JPN", "SAU"):
        if (p, "2026") in v:
            put("q1400", f"{p}_2026", v[(p, "2026")])
        if (p, "2010") in v:
            put("q1400", f"{p}_2010", v[(p, "2010")])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1381, 1401)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBT.json")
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
    open(os.path.join(HERE, "count_check_bt.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
