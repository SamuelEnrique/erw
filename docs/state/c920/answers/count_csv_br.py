"""Chain 920, Part BR, route 2: the headline figures of q1341 to q1360 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBR.json).

Written from questions_br.md and the tables' shapes (the explore outputs of earlier parts and the probes probe_br*.py, read
after the questions were committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1341: EIA-930's daily demand of each balancing authority (EIA's regions and US48 left out: they are sums); operators held
  in every year 2019 to 2026; each one's busiest day of 1 January to 13 December 2026 against its busiest day of 2019 to 2025;
  the count where 2026's is higher, each with both days and the rise. Beside it the same for the lower 48 (US48).
- q1342: the operators' demand summed over 1 January to 13 December, 2026 against 2019, over the days the lower 48 (US48)
  holds in 2026 (three are missing for every operator: 30 October, 5 and 6 November) and the same days of 2019; operators
  with every one of those days in both years; the count 10% or more above.
- q1343: EIA's retail sales by state (all sectors, MWh), January to September, 2026 against 2019; the 50 states and DC with all
  nine months of both; the count 10% or more above.
- q1344: the same, commercial against residential; the count where commercial is larger, 2019 and 2026, among states with all nine months of both sectors (the missing
  named).
- q1345: EIA's average price to industrial customers by state, January to September, each month's price weighted by its
  industrial sales (revenue over sales); the count at 100 USD a MWh (10 cents a kWh) or more, 2019 and 2026.
- q1346: EIA's residential customers by state, September 2019 and September 2026; the count 10% or more above.
- q1347: EIA's net summer capacity by state, all producers (TOT): natural gas (NG) over all sources (ALL); the count at 50% or
  more, 2004 and 2024.
- q1348: EIA-860M's operating generators (the October 2026 list): nameplate MW of generators whose operating year is 2026, by
  state; the count at 100 MW or more (the list's months reach October).
- q1349: the same list: nameplate MW of generators whose operating year is before 1970, by state; the count at 1,000 MW or
  more; beside it the same counting only status OP (operating, not standby or out of service).
- q1350: EIA's net summer capacity by state, all producers: solar (SOL) over all sources; the count at 10% or more, 2019 and
  2024.
- q1351: EIA's net-metering customers by state, residential, all technologies; the count at 100,000 or more, 2014 and 2024;
  beside it the photovoltaic share of the residential customers in the states in the last year the table splits them
  by technology (2019).
- q1352: DOE's AFDC vehicle registrations by state: plug-in hybrids (registrations_phev) against battery-electric
  (registrations_ev); the count where plug-in hybrids are more, 2020 and 2025.
- q1353: EIA's crude oil imports by country of origin, January to September; the countries (EIA's groups OPEC, non-OPEC and
  the Persian Gulf, and the US total, left out) with imports above zero in at least one month; 2019 and 2026. Puerto Rico,
  the Virgin Islands and the Netherlands Antilles are named apart. Names from the table's '# Series:' header line.
- q1354: EIA's daily Henry Hub spot price, 1 January to 8 December; the trading days at 4.00 USD per MMBtu or more, 2025 and 2026.
- q1355: EIA's daily Brent spot price over the same days; the trading days under 65 USD a barrel, 2025 and 2026.
- q1356: EIA's international electricity: nuclear (product 27) over all generation (product 2) by country (x_area country);
  the count at 20% or more, 2004 and 2024.
- q1357: the same table: countries whose generation (product 2) is 10 TWh or more that year; wind (37) plus solar (116) over
  it; the count at 25% or more, 2015 and 2024.
- q1358: the same table: countries with 10 TWh or more in 2014; the count whose 2024 generation is 1.5 times 2014's or more.
- q1359: Our World in Data's (Ember's) electricity demand and power-sector emissions by country (a three-letter ISO code;
  OWID's regions and groups left out); countries with 10 TWh or more of demand in 2015 and both measures in 2015 and 2025; the
  count where emissions fell and demand rose.
- q1360: NOAA CPC's population-weighted heating degree days by state, 1 January to 21 October; the 48 contiguous states; the
  count where 2026 is above 2025, above 2024, and above both (states with every day of the span each year: 295 in leap 2024).
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_br_cache.json"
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
CRUDE_GROUPS = ("MCRIMUS2", "MCRIMXX2", "MCRIMUSVV2", "MCRIMUSPG2")
CRUDE_TERR = ("MCRIMUSRQ2", "MCRIMUSVQ2", "MCRIMNA2")


# ---------------- BR1. Electricity use, state by state and grid by grid
D930 = {}


def d930():
    if not D930:
        for r in rows("eia930_daily_demand"):
            if r["variable"] == "demand_mwh" and flt(r["value"]) is not None:
                D930[(r["entity"].split(":")[1], r["ts_utc"][:10])] = float(r["value"])
    return D930


def q1341():
    d = d930()
    yrs = collections.defaultdict(set)
    for (b, day) in d:
        yrs[b].add(day[:4])
    ops = sorted(b for b in yrs if b not in REGIONS930 and all(str(y) in yrs[b] for y in range(2019, 2027)))
    put("q1341", "held", len(ops))
    put("q1341", "days_held_2026", sum(1 for (bb, day) in d if bb == "US48" and day[:4] == "2026" and day <= "2026-12-13"))
    hit = []
    for b in ops + ["US48"]:
        old = {day: v for (bb, day), v in d.items() if bb == b and "2019" <= day[:4] <= "2025"}
        new = {day: v for (bb, day), v in d.items() if bb == b and day[:4] == "2026" and day <= "2026-12-13"}
        od = top(old); nd = top(new)
        if b == "US48":
            put("q1341", "us48_2026_day", nd); put("q1341", "us48_2026_mwh", new[nd]); put("q1341", "us48_old_day", od); put("q1341", "us48_old_mwh", old[od])
            continue
        if new[nd] > old[od]:
            hit.append(b)
            put("q1341", f"{b}_2026_day", nd); put("q1341", f"{b}_2026_mwh", new[nd]); put("q1341", f"{b}_old_day", od); put("q1341", f"{b}_old_mwh", old[od])
            put("q1341", f"{b}_rise_pct", pct(new[nd], old[od]))
    put("q1341", "count", len(hit)); put("q1341", "list", " ".join(hit))
    put("q1341", "count_jul_aug", sum(1 for b in hit if R2["q1341"][f"{b}_2026_day"][5:7] in ("07", "08")))
    put("q1341", "count_rise_over_10", sum(1 for b in hit if R2["q1341"][f"{b}_rise_pct"] >= 10))
    h1 = [b for b in hit if R2["q1341"][f"{b}_rise_pct"] >= 1]
    put("q1341", "count_1pct", len(h1)); put("q1341", "list_1pct", " ".join(h1))
    for b in ("CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"):
        old = {day: v for (bb, day), v in d.items() if bb == b and "2019" <= day[:4] <= "2025"}
        new = {day: v for (bb, day), v in d.items() if bb == b and day[:4] == "2026" and day <= "2026-12-13"}
        put("q1341", f"{b}_vs_old_pct", pct(new[top(new)], old[top(old)])); put("q1341", f"{b}_new_day", top(new)); put("q1341", f"{b}_best_old_day", top(old))
    for y in range(2019, 2027):
        u = {day: v for (bb, day), v in d.items() if bb == "US48" and day[:4] == str(y) and day <= "2026-12-13"}
        put("q1341", f"us48_max_{y}", max(u.values())); put("q1341", f"us48_max_day_{y}", top(u))


def q1342():
    d = d930()
    days26 = [f"2026-{m:02d}-{k:02d}" for m in range(1, 13) for k in range(1, calendar.monthrange(2026, m)[1] + 1) if f"2026-{m:02d}-{k:02d}" <= "2026-12-13"]
    put("q1342", "days_missing_2026", " ".join(x for x in days26 if ("US48", x) not in d))
    days26 = [x for x in days26 if ("US48", x) in d]
    days19 = ["2019" + x[4:] for x in days26]
    bas = sorted({b for (b, day) in d} - set(REGIONS930))
    per = {}
    for b in bas:
        if all((b, x) in d for x in days26) and all((b, x) in d for x in days19):
            per[b] = pct(sum(d[(b, x)] for x in days26), sum(d[(b, x)] for x in days19))
    hit = sorted(b for b in per if per[b] >= 10)
    put("q1342", "held", len(per)); put("q1342", "count", len(hit)); put("q1342", "list", " ".join(hit))
    put("q1342", "count_fell", sum(1 for b in per if per[b] < 0)); put("q1342", "list_fell", " ".join(sorted(b for b in per if per[b] < 0)))
    for b in hit:
        put("q1342", f"{b}_pct", per[b])
    put("q1342", "us48_pct", pct(sum(d[("US48", x)] for x in days26), sum(d[("US48", x)] for x in days19)))
    put("q1342", "days", len(days26))


SALES = {}


def sales():
    if not SALES:
        for r in rows("eia_retail_sales_monthly"):
            a = r["entity"].split(":")
            if flt(r["value"]) is not None and r["ts_utc"][:4] >= "2001":
                SALES[(a[1], a[2], a[3], r["ts_utc"][:7])] = float(r["value"])
    return SALES


def ytd9(m, kind, s, sec, y):
    ks = [(kind, s, sec, f"{y}-{k:02d}") for k in range(1, 10)]
    return sum(m[k] for k in ks) if all(k in m for k in ks) else None


def q1343():
    m = sales(); per = {}
    for s in STATES51:
        a = ytd9(m, "retail_sales", s, "ALL", "2019"); b = ytd9(m, "retail_sales", s, "ALL", "2026")
        if a and b:
            per[s] = pct(b, a)
    hit = sorted(s for s in per if per[s] >= 10)
    put("q1343", "held", len(per)); put("q1343", "count", len(hit)); put("q1343", "list", " ".join(hit))
    put("q1343", "count_fell", sum(1 for s in per if per[s] < 0)); put("q1343", "list_fell", " ".join(sorted(s for s in per if per[s] < 0)))
    for s in hit:
        put("q1343", f"{s}_pct", per[s])
    put("q1343", "us_pct", pct(ytd9(m, "retail_sales", "US", "ALL", "2026"), ytd9(m, "retail_sales", "US", "ALL", "2019")))
    put("q1343", "top", top(per)); put("q1343", "top_pct", max(per.values()))
    for y in range(2019, 2027):
        put("q1343", f"us_twh_{y}", ytd9(m, "retail_sales", "US", "ALL", str(y)) / 1e6)


def q1344():
    m = sales()
    for y in ("2019", "2026"):
        st = [s for s in STATES51 if ytd9(m, "retail_sales", s, "COM", y) and ytd9(m, "retail_sales", s, "RES", y)]
        hit = sorted(s for s in st if ytd9(m, "retail_sales", s, "COM", y) > ytd9(m, "retail_sales", s, "RES", y))
        put("q1344", f"missing_{y}", " ".join(s for s in STATES51 if s not in st)); put("q1344", f"held_{y}", len(st)); put("q1344", f"count_{y}", len(hit)); put("q1344", f"list_{y}", " ".join(hit))
    for y in [str(x) for x in range(2001, 2026)]:
        ks = [f"{y}-{k:02d}" for k in range(1, 13)]
        put("q1344", f"us_com_year_twh_{y}", sum(m[("retail_sales", "US", "COM", k)] for k in ks) / 1e6)
        put("q1344", f"us_res_year_twh_{y}", sum(m[("retail_sales", "US", "RES", k)] for k in ks) / 1e6)
    gap = {y: R2["q1344"][f"us_res_year_twh_{y}"] - R2["q1344"][f"us_com_year_twh_{y}"] for y in [str(x) for x in range(2001, 2026)]}
    put("q1344", "year_gap_smallest", top(gap, False)); put("q1344", "year_gap_smallest_twh", min(gap.values()))
    for y in [str(x) for x in range(2019, 2027)]:
        put("q1344", f"us_com_twh_{y}", ytd9(m, "retail_sales", "US", "COM", y) / 1e6); put("q1344", f"us_res_twh_{y}", ytd9(m, "retail_sales", "US", "RES", y) / 1e6)


def q1345():
    m = sales(); p = {}
    for r in rows("eia_retail_electricity_prices"):
        a = r["entity"].split(":")
        if a[3] == "IND" and r["ts_utc"][:4] >= "2019" and flt(r["value"]) is not None:
            p[(a[2], r["ts_utc"][:7])] = float(r["value"])
    per = {}
    for y in [str(x) for x in range(2019, 2027)]:
        for s in STATES51 + ("US",):
            ks = [f"{y}-{k:02d}" for k in range(1, 10)]
            if all((s, k) in p and ("retail_sales", s, "IND", k) in m for k in ks):
                w = sum(m[("retail_sales", s, "IND", k)] for k in ks)
                if w > 0:
                    per[(s, y)] = sum(p[(s, k)] * m[("retail_sales", s, "IND", k)] for k in ks) / w
    counts("q1345", {k: v for k, v in per.items() if k[0] != "US" and k[1] in ("2019", "2026")}, ["2019", "2026"], 100.0)
    for y in [str(x) for x in range(2019, 2027)]:
        put("q1345", f"run_count_{y}", sum(1 for (s, yy), v in per.items() if yy == y and s != "US" and v >= 100)); put("q1345", f"run_us_{y}", per[("US", y)])
    for s in STATES51:
        put("q1345", f"{s}_cents_added", (per[(s, "2026")] - per[(s, "2019")]) / 10)
    for y in ("2019", "2026"):
        put("q1345", f"us_{y}", per[("US", y)])
    l26 = {k[0]: v for k, v in per.items() if k[1] == "2026" and k[0] != "US"}
    put("q1345", "top_2026", top(l26)); put("q1345", "top_2026_usd", max(l26.values()))
    put("q1345", "low_2026", top(l26, False)); put("q1345", "low_2026_usd", min(l26.values()))


def q1346():
    m = sales(); per = {}
    for s in STATES51 + ("US",):
        a = m.get(("customers", s, "RES", "2019-09")); b = m.get(("customers", s, "RES", "2026-09"))
        if a and b:
            per[s] = pct(b, a)
    st = sorted(s for s in per if s != "US"); hit = [s for s in st if per[s] >= 10]
    put("q1346", "held", len(st)); put("q1346", "count", len(hit)); put("q1346", "list", " ".join(hit))
    for s in hit:
        put("q1346", f"{s}_pct", per[s])
    put("q1346", "us_pct", per["US"]); put("q1346", "us_2019", m[("customers", "US", "RES", "2019-09")]); put("q1346", "us_2026", m[("customers", "US", "RES", "2026-09")])
    put("q1346", "count_fell", sum(1 for s in st if per[s] < 0)); put("q1346", "list_fell", " ".join(s for s in st if per[s] < 0))


# ---------------- BR2. Plants and cars, state by state
CAP = {}


def cap():
    if not CAP:
        for r in rows("eia_state_capacity_annual"):
            a = r["entity"].split(":")
            if a[2] == "TOT" and flt(r["value"]) is not None:
                CAP[(a[1], a[3], r["ts_utc"][:4])] = float(r["value"])
    return CAP


def share_counts(q, fuel, years, line):
    c = cap(); per = {}
    for y in years:
        for s in STATES51 + ("US",):
            if (s, "ALL", y) in c and c[(s, "ALL", y)] > 0:
                per[(s, y)] = 100 * c.get((s, fuel, y), 0.0) / c[(s, "ALL", y)]
    counts(q, {k: v for k, v in per.items() if k[0] != "US"}, years, line)
    for y in years:
        put(q, f"us_{y}", per[("US", y)])
    return per


def q1347():
    per = share_counts("q1347", "NG", ["2004", "2024"], 50.0)
    put("q1347", "top_2024", top({k[0]: v for k, v in per.items() if k[1] == "2024" and k[0] != "US"}))
    put("q1347", "top_2024_pct", max(v for k, v in per.items() if k[1] == "2024" and k[0] != "US"))


def q1350():
    per = share_counts("q1350", "SOL", ["2019", "2024"], 10.0)
    for s in R2["q1350"]["list_2024"].split():
        put("q1350", f"{s}_2024", per[(s, "2024")])


G860 = []


def g860():
    if not G860:
        G860.extend(r for r in rows("eia860m_operating_generators"))
    return G860


def q1348():
    mw = collections.defaultdict(float); n = collections.Counter(); months = set()
    for r in g860():
        if r["operating_year"] == "2026" and flt(r["capacity_mw"]) is not None:
            mw[r["state"]] += float(r["capacity_mw"]); n[r["state"]] += 1; months.add(int(r["operating_month"]))
    hit = sorted(s for s in mw if s in STATES51 and mw[s] >= 100)
    put("q1348", "count", len(hit)); put("q1348", "list", " ".join(hit)); put("q1348", "states_any", sum(1 for s in mw if s in STATES51))
    put("q1348", "us_mw", sum(mw.values())); put("q1348", "us_generators", sum(n.values())); put("q1348", "last_month", max(months))
    for s in order(mw)[:5]:
        put("q1348", f"{s}_mw", mw[s])
    put("q1348", "top5_share_pct", 100 * sum(mw[s] for s in order(mw)[:5]) / sum(mw.values()))


def q1349():
    mw = collections.defaultdict(float); op = collections.defaultdict(float)
    for r in g860():
        oy = flt(r["operating_year"])
        if oy is not None and oy < 1970 and flt(r["capacity_mw"]) is not None:
            mw[r["state"]] += float(r["capacity_mw"])
            if r["eia_status"] == "OP":
                op[r["state"]] += float(r["capacity_mw"])
    hit = sorted(s for s in mw if s in STATES51 and mw[s] >= 1000)
    put("q1349", "count", len(hit)); put("q1349", "list", " ".join(hit))
    put("q1349", "count_op", sum(1 for s in op if s in STATES51 and op[s] >= 1000))
    put("q1349", "us_gw", sum(mw.values()) / 1000); put("q1349", "us_op_gw", sum(op.values()) / 1000)
    for s in order(mw)[:5]:
        put("q1349", f"{s}_mw", mw[s])


def q1351():
    per = {}; pv = {}
    for r in rows("eia_net_metering_state_annual"):
        a = r["entity"].split(":")
        if a[3] == "RES" and r["variable"] == "customers" and r["ts_utc"][:4] >= "2014" and flt(r["value"]) is not None:
            if a[2] == "all_technologies":
                per[(a[1], r["ts_utc"][:4])] = float(r["value"])
            elif a[2] == "photovoltaic":
                pv[(a[1], r["ts_utc"][:4])] = float(r["value"])
    counts("q1351", {k: v for k, v in per.items() if k[0] in STATES51}, ["2014", "2024"], 100000.0)
    for y in ("2014", "2024"):
        put("q1351", f"sum_states_{y}", sum(v for k, v in per.items() if k[1] == y and k[0] in STATES51))
    pv_last = max(k[1] for k in pv); put("q1351", "pv_last_year", pv_last)
    put("q1351", "pv_share_last", 100 * sum(v for k, v in pv.items() if k[1] == pv_last and k[0] in STATES51) / sum(v for k, v in per.items() if k[1] == pv_last and k[0] in STATES51))
    l24 = {k[0]: v for k, v in per.items() if k[1] == "2024" and k[0] in STATES51}
    put("q1351", "CA_2024", l24["CA"]); put("q1351", "CA_share_2024", 100 * l24["CA"] / sum(l24.values()))


def q1352():
    v = {}
    for r in rows("afdc_vehicle_registrations_annual"):
        if r["variable"] in ("registrations_phev", "registrations_ev") and r["ts_utc"][:4] in ("2020", "2025") and flt(r["value"]) is not None:
            v[(r["entity"].split(":")[1], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2020", "2025"):
        st = sorted(s for s in STATES51 if (s, "registrations_phev", y) in v and (s, "registrations_ev", y) in v)
        hit = [s for s in st if v[(s, "registrations_phev", y)] > v[(s, "registrations_ev", y)]]
        put("q1352", f"held_{y}", len(st)); put("q1352", f"count_{y}", len(hit)); put("q1352", f"list_{y}", " ".join(hit))
        put("q1352", f"phev_{y}", sum(v[(s, "registrations_phev", y)] for s in st)); put("q1352", f"ev_{y}", sum(v[(s, "registrations_ev", y)] for s in st))


# ---------------- BR3. Fuel and its price
def series_names(table):
    """the '# Series:' header line: code = name, the name cut to the country (EIA's 'U.S. Imports from X of Crude Oil')."""
    with open(f"{OUT}/{table}.csv", encoding="utf-8") as f:
        for line in f:
            if line.startswith("# Series:"):
                out = {}
                for part in line[len("# Series:"):].split(";"):
                    k, _, v = part.strip().partition(" = ")
                    out[k] = re.sub(r"^U\.S\. Imports (from )?", "", v.replace(" of Crude Oil (Thousand Barrels per Day)", "")).strip()
                return out
            if not line.startswith("#"):
                return {}


def q1353():
    nmz = series_names("eia_crude_imports_by_country")
    m = collections.defaultdict(float); seen = collections.defaultdict(set)
    for r in rows("eia_crude_imports_by_country"):
        code = r["entity"].split(":")[1]; y = r["ts_utc"][:4]
        if y in ("2019", "2026") and "01" <= r["ts_utc"][5:7] <= "09" and flt(r["value"]) is not None:
            m[(code, y)] += float(r["value"]); seen[(code, y)].add(r["ts_utc"][5:7])
    for y in ("2019", "2026"):
        c = sorted(k for (k, yy) in m if yy == y and k not in CRUDE_GROUPS and k not in CRUDE_TERR and m[(k, y)] > 0)
        put("q1353", f"count_{y}", len(c)); put("q1353", f"list_{y}", "; ".join(sorted(nmz[k] for k in c)))
        put("q1353", f"territories_{y}", " ".join(k for k in CRUDE_TERR if m.get((k, y), 0) > 0))
        put("q1353", f"total_kbd_{y}", m[("MCRIMUS2", y)] / 9)
        put("q1353", f"months_total_{y}", len(seen[("MCRIMUS2", y)]))
        put("q1353", f"canada_share_{y}", 100 * m[("MCRIMUSCA2", y)] / m[("MCRIMUS2", y)])
    a = set(R2["q1353"]["list_2019"].split("; ")); b = set(R2["q1353"]["list_2026"].split("; "))
    put("q1353", "only_2019", "; ".join(sorted(a - b))); put("q1353", "only_2026", "; ".join(sorted(b - a)))


def spot(entity):
    out = {}
    for r in rows("eia_fuel_spot_prices"):
        if r["entity"] == entity and r["ts_utc"][:4] in ("2025", "2026") and r["ts_utc"][5:10] <= "12-08" and flt(r["value"]) is not None:
            out[r["ts_utc"][:10]] = float(r["value"])
    return out


def q1354():
    p = spot("eia:henry_hub")
    for y in ("2025", "2026"):
        d = [k for k in p if k[:4] == y]
        put("q1354", f"days_{y}", len(d)); put("q1354", f"count_{y}", sum(1 for k in d if p[k] >= 4.0))
        put("q1354", f"mean_{y}", sum(p[k] for k in d) / len(d)); put("q1354", f"max_{y}", max(p[k] for k in d)); put("q1354", f"max_day_{y}", top({k: p[k] for k in d}))
        put("q1354", f"last_{y}", max(d))


def q1355():
    p = spot("eia:brent")
    for y in ("2025", "2026"):
        d = [k for k in p if k[:4] == y]
        put("q1355", f"days_{y}", len(d)); put("q1355", f"count_{y}", sum(1 for k in d if p[k] < 65.0))
        put("q1355", f"mean_{y}", sum(p[k] for k in d) / len(d)); put("q1355", f"min_{y}", min(p[k] for k in d)); put("q1355", f"min_day_{y}", top({k: p[k] for k in d}, False))
        put("q1355", f"last_{y}", max(d))


# ---------------- BR4. The world, and the weather
W = {}


def world():
    if not W:
        for r in rows("eia_world_electricity_annual"):
            a = r["entity"].split(":")
            if r["x_area"] == "country" and r["variable"] == "generation" and a[2] in ("2", "27", "37", "116") and flt(r["value"]) is not None:
                W[(a[1], a[2], r["ts_utc"][:4])] = float(r["value"])
    return W


def q1356():
    g = world(); per = {}; anyn = collections.Counter()
    for (c, p, y) in list(g):
        if p == "27" and y in ("2004", "2024") and g.get((c, "2", y), 0) > 0:
            per[(c, y)] = 100 * g[(c, p, y)] / g[(c, "2", y)]
            anyn[y] += g[(c, p, y)] > 0
    counts("q1356", per, ["2004", "2024"], 20.0)
    for y in ("2004", "2024"):
        put("q1356", f"any_nuclear_{y}", anyn[y])
    a = set(R2["q1356"]["list_2004"].split()); b = set(R2["q1356"]["list_2024"].split())
    put("q1356", "only_2004", " ".join(sorted(a - b))); put("q1356", "only_2024", " ".join(sorted(b - a)))
    for c in sorted(a | b):
        put("q1356", f"{c}_2004", per.get((c, "2004"))) if (c, "2004") in per else None
        put("q1356", f"{c}_2024", per[(c, "2024")])


def q1357():
    g = world(); per = {}
    for y in ("2015", "2024"):
        for c in sorted({k[0] for k in g if k[1] == "2" and k[2] == y and g[k] >= 1e7}):
            per[(c, y)] = 100 * (g.get((c, "37", y), 0.0) + g.get((c, "116", y), 0.0)) / g[(c, "2", y)]
    counts("q1357", per, ["2015", "2024"], 25.0)
    for c in R2["q1357"]["list_2024"].split():
        put("q1357", f"{c}_2024", per[(c, "2024")])
    put("q1357", "count_10_2024", sum(1 for k, v in per.items() if k[1] == "2024" and v >= 10))
    put("q1357", "USA_2024", per[("USA", "2024")]); put("q1357", "USA_2015", per[("USA", "2015")])


def q1358():
    g = world()
    st = sorted(c for (c, p, y) in g if p == "2" and y == "2014" and g[(c, p, y)] >= 1e7 and (c, "2", "2024") in g)
    hit = [c for c in st if g[(c, "2", "2024")] >= 1.5 * g[(c, "2", "2014")]]
    put("q1358", "held", len(st)); put("q1358", "count", len(hit)); put("q1358", "list", " ".join(hit))
    put("q1358", "count_double", sum(1 for c in st if g[(c, "2", "2024")] >= 2 * g[(c, "2", "2014")]))
    put("q1358", "count_fell", sum(1 for c in st if g[(c, "2", "2024")] < g[(c, "2", "2014")]))
    for c in hit:
        put("q1358", f"{c}_ratio", g[(c, "2", "2024")] / g[(c, "2", "2014")])
    put("q1358", "USA_pct", pct(g[("USA", "2", "2024")], g[("USA", "2", "2014")])); put("q1358", "USA_twh_2024", g[("USA", "2", "2024")] / 1e6)
    for y in range(2014, 2025):
        put("q1358", f"CHN_run_{y}", g[("CHN", "2", str(y))] / 1e6); put("q1358", f"USA_run_{y}", g[("USA", "2", str(y))] / 1e6)
    add = {c: (g[(c, "2", "2024")] - g[(c, "2", "2014")]) / 1e6 for c in st}
    put("q1358", "added_top6", " ".join(order(add)[:6]))
    for c in order(add)[:6]:
        put("q1358", f"{c}_added_twh", add[c])
    put("q1358", "CHN_twh_2014", g[("CHN", "2", "2014")] / 1e6); put("q1358", "CHN_twh_2024", g[("CHN", "2", "2024")] / 1e6)


def q1359():
    v = {}
    for r in rows("owid_ember_electricity_annual"):
        iso = r["x_iso_code"]
        if len(iso) == 3 and not iso.startswith("OWID") and r["ts_utc"][:4] in ("2015", "2025") and flt(r["value"]) is not None:
            v[(iso, r["variable"], r["ts_utc"][:4])] = float(r["value"])
    base = sorted(c for (c, var, y) in v if var == "electricity_demand" and y == "2015" and v[(c, var, y)] >= 1e7)
    st = [c for c in base if all((c, var, y) in v for var in ("electricity_demand", "electricity_emissions") for y in ("2015", "2025"))]
    hit = [c for c in st if v[(c, "electricity_emissions", "2025")] < v[(c, "electricity_emissions", "2015")] and v[(c, "electricity_demand", "2025")] > v[(c, "electricity_demand", "2015")]]
    put("q1359", "base", len(base)); put("q1359", "held", len(st)); put("q1359", "count", len(hit)); put("q1359", "list", " ".join(hit))
    put("q1359", "missing_2025", " ".join(c for c in base if c not in st))
    put("q1359", "count_both_fell", sum(1 for c in st if v[(c, "electricity_emissions", "2025")] < v[(c, "electricity_emissions", "2015")] and v[(c, "electricity_demand", "2025")] <= v[(c, "electricity_demand", "2015")]))
    put("q1359", "count_co2_rose", sum(1 for c in st if v[(c, "electricity_emissions", "2025")] >= v[(c, "electricity_emissions", "2015")]))
    for c in hit:
        put("q1359", f"{c}_co2_pct", pct(v[(c, "electricity_emissions", "2025")], v[(c, "electricity_emissions", "2015")]))
        put("q1359", f"{c}_demand_pct", pct(v[(c, "electricity_demand", "2025")], v[(c, "electricity_demand", "2015")]))


def q1360():
    h = collections.defaultdict(float); n = collections.Counter()
    for r in rows("noaa_cpc_degree_days_daily"):
        if r["variable"] == "hdd" and r["ts_utc"][5:10] <= "10-21" and flt(r["value"]) is not None:
            k = (r["entity"].split(":")[1], r["ts_utc"][:4])
            h[k] += float(r["value"]); n[k] += 1
    full = {y: (datetime.date(int(y), 10, 21) - datetime.date(int(y), 1, 1)).days + 1 for y in ("2024", "2025", "2026")}
    st = sorted(s for s in STATES51 if all(n[(s, y)] == full[y] for y in full))
    a = [s for s in st if h[(s, "2026")] > h[(s, "2025")]]; b = [s for s in st if h[(s, "2026")] > h[(s, "2024")]]
    put("q1360", "held", len(st)); put("q1360", "count_vs_2025", len(a)); put("q1360", "list_vs_2025", " ".join(a))
    put("q1360", "count_vs_2024", len(b)); put("q1360", "list_vs_2024", " ".join(b))
    put("q1360", "count_both", len(set(a) & set(b))); put("q1360", "list_both", " ".join(sorted(set(a) & set(b))))
    for y in ("2024", "2025", "2026"):
        put("q1360", f"conus_{y}", h[("conus", y)]); put("q1360", f"days_{y}", n[("conus", y)])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1341, 1361)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBR.json")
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
    open(os.path.join(HERE, "count_check_br.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
