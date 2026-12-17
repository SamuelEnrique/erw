"""Chain 920, Part BU, route 2: the headline figures of q1401 to q1420 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBU.json).

Written from questions_bu.md and the tables' shapes (explore_bu.py, names and codes only, read after the questions were committed)
before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1401: the Drought Monitor's d1 (percent of the state's area in moderate drought or worse); the 48 contiguous states; the map
  nearest 20 October of each year 2015 to 2026 (a tie to the earlier map); the count at 10 or more.
- q1402: WFIGS fires of 1,000 acres or more: final acres, or the incident's size where no final acres are given; the state of
  origin, the 50 states and DC; discovered (event_date) 1 January to 21 October of each year 2015 to 2026; the count of states
  with one or more fires of 10,000 acres or more. 2026's fires may still grow.
- q1403: FEMA's declarations of type major_disaster, by the declaration date (event_date), 1 January to 17 October of each year
  2015 to 2026; the 50 states and DC (territories and tribal-only rows counted apart); the count of states with one or more.
- q1404: USGS earthquakes of magnitude 3.0 or more whose place's state is Texas or Oklahoma, by the UTC year of event_date; each
  year 2010 to 2025, and 2026 to 22 October; the count of years Texas had more.
- q1405: USGS daily mean discharge at the 8 gauges; the mean over the days held from 1 January to 21 October of each year 2015 to
  2026; the median of 2015 to 2025's means; gauges holding days of 2026 (a gauge with none is named); the count where 2026 is
  below it.
- q1406: USCRN's monthly average daily solar radiation at the 8 stations; January to September, the day-weighted mean over the
  nine months; stations holding all nine months in both 2025 and 2026; the count higher in 2026.
- q1407: ERCOT's hourly load by weather zone and ERCOT's total (MW); the highest hour of 1 January to 30 November 2026 (Central
  days, hours by their UTC start) against the highest hour of each whole year 2015 to 2025; the count of the 8 zones where 2026's
  is higher than all; ERCOT's total beside.
- q1408: BOEM's oil by lease (kbbl), summed over leases each month, over the month's days (kbbl/d, so a long month does not win
  by its length); January to June 2026 against every month of 1996 to 2025; the count of 2026 months above all.
  Beside it, each year's first half (January to June, the barrels over the days) from 1996, and 2026's rank among them.
- q1409: ONRR's revenue: land class Federal, category Onshore, revenue type Royalties, commodity Oil, Gas or Natural gas liquids,
  by state (geo); the sum September 2025 to August 2026 against September 2024 to August 2025; states with royalties above zero in
  the earlier span; the count lower.
- q1410: EIA's international production of crude oil including lease condensate (product 57), kbbl/d, countries (x_area
  country); the day-weighted mean of January to June (the table's countries end at June 2026, though coverage gives July, the
  newest month of its consumption rows); countries at 100 or more in 2025; the count higher in 2026; the countries' sum beside.
- q1411: EIA's international consumption of petroleum (product 54), kbbl/d, countries; January to July day-weighted; countries at
  500 or more in 2025 (EIA gives monthly consumption to July 2026 for a few countries only, so only those are counted, and
  the answer says so); the count lower in 2026.
- q1412: the World Bank's nine energy series (crude oil average, Brent, Dubai, WTI; coal Australian, South African; natural gas
  Europe, US; LNG Japan); September 2026 against September 2025 and September 2022; the counts lower.
  Beside it, each price's mean of March to September 2025 and 2026 (the seven months, each held), the count lower, and
  Brent less WTI in September 2026.
- q1413: refused: the table holds EIA's series of LNG exports by vessel for 32 countries only (China, South Korea, Spain,
  France and Germany are not among them), so no count of destinations can be made from it; the share of the vessel total those
  32 series hold, over each twelve months to July, is given as the reason.
- q1414: EIA's pipeline exports to Mexico (MMcf) over the month's days; each month January to July 2026 against every month before
  it; the count above all before.
- q1415: Eurostat's crude imports by partner (t); the 27 EU countries (Greece EL); partner US over partner TOTAL, summed over
  January to June (each country's newest month runs from June, Greece's, to September, so June is the last month all give);
  countries holding all six months of TOTAL in both years and a TOTAL above zero; the count at 10% or more, 2026 and 2019.
  Beside it, Eurostat's own EU27_2020 aggregate: partner US over TOTAL, January to June, 2019 and 2026 (six months each);
  and the tonnes of Germany, France and Ireland; and the aggregate's share for each first half from 2016 held whole.
- q1416: the same table; partner RU summed January to June; the count of EU countries above zero, 2026 and 2021, among those
  holding all six months of TOTAL.
- q1417: StatCan's deliveries to the United States (deliveries_us) by province, January to July; provinces with deliveries above
  zero in 2025; the count lower in 2026; Canada's total beside.
- q1418: StatCan's generation by hydraulic turbine, all classes, by province, January to July; provinces with hydropower above
  zero in 2025 and every month held in both years; the count lower in 2026; Canada beside.
- q1419: the ERW's interchange between EIA's region pairs (x_level region), value from A to B; summed over January to November;
  pairs holding all eleven months in both 2019 and 2026 and a sum not zero in both; the count whose sign changed.
- q1420: HIFLD's transmission lines: voltage 765 kV or more (x_voltage_kv), lines HIFLD marks DC (x_volt_class or x_type) left
  out; by status (under construction, in service, other); the count and kilometres of each.
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys, zoneinfo
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bu_cache.json"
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

STATES48 = tuple(s for s in STATES51 if s not in ("AK", "HI", "DC"))
EU27B = tuple(c for c in EU27)
YEARS15 = [str(y) for y in range(2015, 2027)]


def month_days(ym):
    return [f"{ym}-{d:02d}" for d in range(1, calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1] + 1)]


def dwmean(monthly, y, mm):
    """the day-weighted mean of months 01..mm of year y, None unless every month is held."""
    ks = [f"{y}-{m:02d}" for m in range(1, mm + 1)]
    if not all(k in monthly for k in ks):
        return None
    return sum(monthly[k] * days(k) for k in ks) / sum(days(k) for k in ks)


# ---------------- BU1. The year's weather and the land
def q1401():
    d1 = {}; dates = collections.defaultdict(set)
    for r in rows("usdm_drought_state_weekly"):
        if r["variable"] == "d1" and flt(r["value"]) is not None:
            d1[(r["entity"].split(":")[1], r["ts_utc"][:10])] = float(r["value"]); dates[r["ts_utc"][:4]].add(r["ts_utc"][:10])
    for y in YEARS15:
        t = datetime.date(int(y), 10, 20)
        m = sorted(dates[y], key=lambda x: (abs((datetime.date.fromisoformat(x) - t).days), x))[0]
        held = [s for s in STATES48 if (s, m) in d1]
        hit = sorted(s for s in held if d1[(s, m)] >= 10)
        put("q1401", f"map_{y}", m); put("q1401", f"held_{y}", len(held)); put("q1401", f"count_{y}", len(hit))
        if y in ("2025", "2026"):
            put("q1401", f"list_{y}", " ".join(hit))


def q1402():
    st = collections.defaultdict(set); n = collections.Counter()
    for r in rows("wfigs_wildfires"):
        a = flt(r["x_final_acres"]); a = a if a is not None else flt(r["x_incident_size_acres"])
        d = r["event_date"][:10]; s = r["x_state"][3:]
        if a is not None and a >= 10000 and s in STATES51 and d[5:] <= "10-21":
            st[d[:4]].add(s); n[d[:4]] += 1
    for y in YEARS15:
        put("q1402", f"count_{y}", len(st[y])); put("q1402", f"fires_{y}", n[y])
    put("q1402", "list_2026", " ".join(sorted(st["2026"]))); put("q1402", "list_2025", " ".join(sorted(st["2025"])))


def q1403():
    st = collections.defaultdict(set); other = collections.defaultdict(set); dn = collections.defaultdict(set)
    for r in rows("fema_disaster_declarations"):
        d = r["event_date"][:10]
        if r["event_type"] == "major_disaster" and d[5:] <= "10-17":
            if r["x_state"] in STATES51:
                st[d[:4]].add(r["x_state"]); dn[d[:4]].add(r["x_disaster_number"])
            else:
                other[d[:4]].add(r["x_state"])
    for y in YEARS15:
        put("q1403", f"count_{y}", len(st[y])); put("q1403", f"declarations_{y}", len(dn[y])); put("q1403", f"territories_{y}", len(other[y]))
    put("q1403", "list_2026", " ".join(sorted(st["2026"]))); put("q1403", "none_2026", " ".join(s for s in STATES51 if s not in st["2026"]))


def q1404():
    n = collections.Counter()
    for r in rows("usgs_comcat_earthquakes_south_central"):
        m = flt(r["x_magnitude"])
        if m is not None and m >= 3.0 and r["x_place_state"] in ("Texas", "Oklahoma"):
            n[(r["x_place_state"], r["event_date"][:4])] += 1
    ys = [str(y) for y in range(2010, 2027)]
    for y in ys:
        put("q1404", f"tx_{y}", n[("Texas", y)]); put("q1404", f"ok_{y}", n[("Oklahoma", y)])
    put("q1404", "count_tx_more_2010_2025", sum(1 for y in ys[:-1] if n[("Texas", y)] > n[("Oklahoma", y)]))
    put("q1404", "years_tx_more", " ".join(y for y in ys if n[("Texas", y)] > n[("Oklahoma", y)]))


def q1405():
    v = collections.defaultdict(list); nm = {}
    for r in rows("usgs_streamflow_daily"):
        d = r["ts_utc"][:10]
        if flt(r["value"]) is not None and d[5:] <= "10-21":
            v[(r["entity"], d[:4])].append(float(r["value"])); nm[r["entity"]] = r["x_plant"]
    hit = []; none26 = []; held = []
    for g in sorted(nm):
        mean = {y: sum(v[(g, y)]) / len(v[(g, y)]) for y in YEARS15 if v[(g, y)]}
        if "2026" not in mean:
            none26.append(nm[g]); continue
        held.append(nm[g])
        med = statistics.median([mean[y] for y in YEARS15[:-1] if y in mean])
        k = nm[g].replace(" ", "_")
        put("q1405", f"{k}_2026", mean["2026"]); put("q1405", f"{k}_median", med); put("q1405", f"{k}_pct", pct(mean["2026"], med))
        put("q1405", f"{k}_days_2026", len(v[(g, "2026")]))
        if mean["2026"] < med:
            hit.append(nm[g])
    put("q1405", "held", len(held)); put("q1405", "count", len(hit)); put("q1405", "list", "; ".join(sorted(hit))); put("q1405", "no_2026", "; ".join(sorted(none26)))


def q1406():
    m = collections.defaultdict(dict); nm = {}
    for r in rows("noaa_uscrn_solar_monthly"):
        if flt(r["value"]) is not None:
            m[r["entity"]][r["ts_utc"][:7]] = float(r["value"]); nm[r["entity"]] = r["node"]
    hit = []; held = []
    for e in sorted(m):
        a, b = dwmean(m[e], "2025", 9), dwmean(m[e], "2026", 9)
        if a is None or b is None:
            continue
        held.append(nm[e]); k = nm[e].replace(" ", "_")
        put("q1406", f"{k}_2025", a); put("q1406", f"{k}_2026", b)
        if b > a:
            hit.append(nm[e])
    put("q1406", "held", len(held)); put("q1406", "count", len(hit)); put("q1406", "list", "; ".join(sorted(hit)))
    put("q1406", "missing", "; ".join(sorted(set(nm.values()) - set(held))))


# ---------------- BU2. Texas's grid
def q1407():
    mx = collections.defaultdict(float)
    CTZ = zoneinfo.ZoneInfo("America/Chicago")
    for r in rows("ercot_zone_load_hourly"):
        v = flt(r["value"])
        if v is None:
            continue
        t = datetime.datetime.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).astimezone(CTZ)
        y = t.strftime("%Y")
        if y == "2026" and t.month == 12:
            continue
        k = (r["entity"].split(":")[1], y)
        mx[k] = max(mx[k], v)
    zones = sorted({z for (z, y) in mx if z != "system"})
    hit = []
    for z in zones + ["system"]:
        prev = max(mx[(z, y)] for y in YEARS15[:-1] if (z, y) in mx)
        py = max((y for y in YEARS15[:-1] if (z, y) in mx), key=lambda y: (mx[(z, y)], y))
        put("q1407", f"{z}_2026", mx[(z, "2026")]); put("q1407", f"{z}_prev_max", prev); put("q1407", f"{z}_prev_year", py)
        if z != "system" and mx[(z, "2026")] > prev:
            hit.append(z)
    put("q1407", "zones", len(zones)); put("q1407", "count", len(hit)); put("q1407", "list", " ".join(hit))
    put("q1407", "system_record", mx[("system", "2026")] > max(mx[("system", y)] for y in YEARS15[:-1]))


# ---------------- BU3. Oil and gas
def q1408():
    s = collections.defaultdict(float)
    for r in rows("boem_ogor_lease_production_monthly"):
        if r["variable"] == "oil_production" and flt(r["value"]) is not None:
            s[r["ts_utc"][:7]] += float(r["value"])
    pd_ = {k: s[k] / days(k) for k in s}
    prev = max(v for k, v in pd_.items() if k < "2026-01")
    pk = max((k for k in pd_ if k < "2026-01"), key=lambda k: (pd_[k], k))
    ms = [f"2026-{m:02d}" for m in range(1, 7)]
    for k in ms:
        put("q1408", f"kbd_{k}", pd_[k])
    put("q1408", "prev_max_kbd", prev); put("q1408", "prev_max_month", pk)
    put("q1408", "count", sum(1 for k in ms if pd_[k] > prev)); put("q1408", "list", " ".join(k for k in ms if pd_[k] > prev))
    h1 = {}
    for y in range(1996, 2027):
        ks = [f"{y}-{m:02d}" for m in range(1, 7)]
        if all(k in s for k in ks):
            h1[str(y)] = sum(s[k] for k in ks) / sum(days(k) for k in ks)
            put("q1408", f"kbd_h1_{y}", h1[str(y)])
    put("q1408", "h1_years", len(h1)); put("q1408", "h1_rank_2026", 1 + sum(1 for y in h1 if h1[y] > h1["2026"]))
    put("q1408", "h1_second", max((y for y in h1 if y != "2026"), key=lambda y: (h1[y], y)))


def q1409():
    s = collections.defaultdict(float)
    for r in rows("onrr_revenue_monthly"):
        if (r["x_land_class"] == "Federal" and r["x_land_category"] == "Onshore" and r["x_revenue_type"] == "Royalties"
                and r["x_commodity"] in ("Oil", "Gas", "Natural gas liquids") and r["geo"].startswith("US-") and flt(r["value"]) is not None):
            ym = r["ts_utc"][:7]
            span = "a" if "2025-09" <= ym <= "2026-08" else ("b" if "2024-09" <= ym <= "2025-08" else None)
            if span:
                s[(r["geo"][3:], span)] += float(r["value"])
    held = sorted(st for (st, sp) in s if sp == "b" and s[(st, "b")] > 0)
    hit = sorted(st for st in held if s[(st, "a")] < s[(st, "b")])
    put("q1409", "held", len(held)); put("q1409", "count", len(hit)); put("q1409", "list", " ".join(hit))
    for st in held:
        put("q1409", f"{st}_a", s[(st, "a")]); put("q1409", f"{st}_b", s[(st, "b")])
    put("q1409", "total_a", sum(s[(st, "a")] for st in held)); put("q1409", "total_b", sum(s[(st, "b")] for st in held))


def world(product, variable):
    m = collections.defaultdict(dict); nm = {}
    for r in rows("eia_world_oil_monthly"):
        a = r["entity"].split(":")
        if r["variable"] == variable and a[2] == product and r["x_area"] == "country" and flt(r["value"]) is not None:
            m[a[1]][r["ts_utc"][:7]] = float(r["value"]); nm[a[1]] = r["node"].split(",")[0]
    return m, nm


def q1410():
    m, nm = world("57", "production")
    held = sorted(c for c in m if dwmean(m[c], "2025", 6) is not None and dwmean(m[c], "2025", 6) >= 100 and dwmean(m[c], "2026", 6) is not None)
    hit = sorted(c for c in held if dwmean(m[c], "2026", 6) > dwmean(m[c], "2025", 6))
    put("q1410", "held", len(held)); put("q1410", "count", len(hit)); put("q1410", "list", " ".join(hit))
    for c in held:
        put("q1410", f"{c}_2025", dwmean(m[c], "2025", 6)); put("q1410", f"{c}_2026", dwmean(m[c], "2026", 6))
    put("q1410", "world_2025", sum(dwmean(m[c], "2025", 6) for c in m if dwmean(m[c], "2025", 6) is not None and dwmean(m[c], "2026", 6) is not None))
    put("q1410", "world_2026", sum(dwmean(m[c], "2026", 6) for c in m if dwmean(m[c], "2025", 6) is not None and dwmean(m[c], "2026", 6) is not None))


def q1411():
    m, nm = world("54", "consumption")
    held = sorted(c for c in m if dwmean(m[c], "2025", 7) is not None and dwmean(m[c], "2025", 7) >= 500 and dwmean(m[c], "2026", 7) is not None)
    hit = sorted(c for c in held if dwmean(m[c], "2026", 7) < dwmean(m[c], "2025", 7))
    put("q1411", "held", len(held)); put("q1411", "count", len(hit)); put("q1411", "list", " ".join(hit))
    for c in held:
        put("q1411", f"{c}_2025", dwmean(m[c], "2025", 7)); put("q1411", f"{c}_2026", dwmean(m[c], "2026", 7))


WB9 = ("crude_oil_average", "crude_oil_brent", "crude_oil_dubai", "crude_oil_wti", "coal_australian", "coal_south_african",
       "natural_gas_europe", "natural_gas_us", "liquefied_natural_gas_japan")


def q1412():
    p = {}
    for r in rows("wb_commodity_prices_monthly"):
        k = r["entity"].split(":")[1]
        if k in WB9 and r["ts_utc"][:7] in ("2022-09", "2025-09", "2026-09") and flt(r["value"]) is not None:
            p[(k, r["ts_utc"][:4])] = float(r["value"])
    for k in WB9:
        for y in ("2022", "2025", "2026"):
            put("q1412", f"{k}_{y}", p[(k, y)])
    put("q1412", "count_lower_2025", sum(1 for k in WB9 if p[(k, "2026")] < p[(k, "2025")]))
    put("q1412", "count_lower_2022", sum(1 for k in WB9 if p[(k, "2026")] < p[(k, "2022")]))
    put("q1412", "higher_2025", " ".join(k for k in WB9 if p[(k, "2026")] >= p[(k, "2025")]))
    ms = collections.defaultdict(dict)
    for r in rows("wb_commodity_prices_monthly"):
        k = r["entity"].split(":")[1]; ym = r["ts_utc"][:7]
        if k in WB9 and ym[:4] in ("2025", "2026") and "03" <= ym[5:] <= "09" and flt(r["value"]) is not None:
            ms[(k, ym[:4])][ym] = float(r["value"])
    for k in WB9:
        for y in ("2025", "2026"):
            assert len(ms[(k, y)]) == 7, (k, y)
            put("q1412", f"{k}_mar_sep_{y}", sum(ms[(k, y)].values()) / 7)
    put("q1412", "count_lower_mar_sep", sum(1 for k in WB9 if sum(ms[(k, "2026")].values()) < sum(ms[(k, "2025")].values())))
    put("q1412", "brent_wti_gap_2026_09", p[("crude_oil_brent", "2026")] - p[("crude_oil_wti", "2026")])


def q1413():
    """refused: the table holds EIA's vessel series of 32 countries only; the share of the vessel total they hold is the evidence."""
    v = collections.defaultdict(float); tot = collections.defaultdict(float); cs = set()
    pre = "Liquefied U.S. Natural Gas Exports by Vessel to "
    for r in rows("eia_gas_trade_country_monthly"):
        if r["variable"] != "volume" or flt(r["value"]) is None:
            continue
        ym = r["ts_utc"][:7]
        for y in ("2016", "2021", "2026"):
            if f"{int(y) - 1}-08" <= ym <= f"{y}-07":
                if r["node"].startswith(pre):
                    v[y] += float(r["value"]); cs.add(r["node"][len(pre):].split(" (")[0].strip())
                elif r["node"] == "Liquefied U.S. Natural Gas Exports by Vessel (MMcf)":
                    tot[y] += float(r["value"])
    put("q1413", "series_held", len(cs))
    for y in ("2016", "2021", "2026"):
        put("q1413", f"share_named_{y}", 100 * v[y] / tot[y])


def q1414():
    v = {}
    for r in rows("eia_gas_trade_country_monthly"):
        if r["variable"] == "volume" and r["node"] == "U.S. Natural Gas Pipeline Exports to Mexico (MMcf)" and flt(r["value"]) is not None:
            v[r["ts_utc"][:7]] = float(r["value"]) / days(r["ts_utc"][:7])
    ms = [f"2026-{m:02d}" for m in range(1, 8)]
    hit = [k for k in ms if v[k] > max(x for kk, x in v.items() if kk < k)]
    for k in ms:
        put("q1414", f"mmcfd_{k}", v[k])
    put("q1414", "count", len(hit)); put("q1414", "list", " ".join(hit))
    put("q1414", "prev_max_2025", max(x for kk, x in v.items() if kk < "2026-01")); put("q1414", "max_2026", max(v[k] for k in ms))
    put("q1414", "first_month", min(v))


def eu_crude():
    t = collections.defaultdict(float); n = collections.Counter(); p = collections.defaultdict(float)
    for r in rows("eurostat_crude_imports_monthly"):
        g = r["x_geo_code"]; ym = r["ts_utc"][:7]; v = flt(r["value"])
        if g in EU27B and v is not None and ym[5:] <= "06" and ym[:4] in ("2019", "2021", "2025", "2026"):
            if r["x_partner"] == "TOTAL":
                t[(g, ym[:4])] += v; n[(g, ym[:4])] += 1
            elif r["x_partner"] in ("US", "RU"):
                p[(g, r["x_partner"], ym[:4])] += v
    return t, n, p


def q1415():
    t, n, p = eu_crude()
    for y in ("2019", "2026"):
        held = sorted(g for g in EU27B if n[(g, y)] == 6 and t[(g, y)] > 0)
        sh = {g: 100 * p[(g, "US", y)] / t[(g, y)] for g in held}
        hit = sorted(g for g in held if sh[g] >= 10)
        put("q1415", f"held_{y}", len(held)); put("q1415", f"count_{y}", len(hit)); put("q1415", f"list_{y}", " ".join(hit))
        for g in held:
            put("q1415", f"{g}_{y}", sh[g])
    put("q1415", "missing_2026", " ".join(g for g in EU27B if n[(g, "2026")] != 6))
    e = collections.defaultdict(float); en = collections.Counter()
    for r in rows("eurostat_crude_imports_monthly"):
        ym = r["ts_utc"][:7]; v = flt(r["value"])
        if r["x_geo_code"] == "EU27_2020" and r["x_partner"] in ("TOTAL", "US") and v is not None and ym[5:] <= "06":
            e[(r["x_partner"], ym[:4])] += v; en[(r["x_partner"], ym[:4])] += 1
    for y in [str(x) for x in range(2016, 2027)]:
        if en[("TOTAL", y)] == 6 and en[("US", y)] == 6:
            put("q1415", f"EU27_run_{y}", 100 * e[("US", y)] / e[("TOTAL", y)])
    for y in ("2019", "2026"):
        assert en[("TOTAL", y)] == 6 and en[("US", y)] == 6, y
        put("q1415", f"EU27_us_t_{y}", e[("US", y)]); put("q1415", f"EU27_total_t_{y}", e[("TOTAL", y)]); put("q1415", f"EU27_{y}", 100 * e[("US", y)] / e[("TOTAL", y)])
        for g in ("DE", "FR", "IE"):
            put("q1415", f"{g}_us_t_{y}", p[(g, "US", y)]); put("q1415", f"{g}_total_t_{y}", t[(g, y)])


def q1416():
    t, n, p = eu_crude()
    for y in ("2021", "2026"):
        held = sorted(g for g in EU27B if n[(g, y)] == 6)
        hit = sorted(g for g in held if p[(g, "RU", y)] > 0)
        put("q1416", f"held_{y}", len(held)); put("q1416", f"count_{y}", len(hit)); put("q1416", f"list_{y}", " ".join(hit))
        put("q1416", f"ru_t_{y}", sum(p[(g, "RU", y)] for g in held))


# ---------------- BU4. Canada's power
def q1417():
    s = collections.defaultdict(float); n = collections.Counter()
    for r in rows("statcan_electricity_trade_monthly"):
        ym = r["ts_utc"][:7]
        if r["variable"] == "deliveries_us" and ym[:4] in ("2025", "2026") and ym[5:] <= "07" and flt(r["value"]) is not None:
            k = (r["entity"].split(":")[1], ym[:4]); s[k] += float(r["value"]); n[k] += 1
    held = sorted(pv for (pv, y) in s if y == "2025" and pv != "ca" and s[(pv, "2025")] > 0 and n[(pv, "2025")] == 7 and n[(pv, "2026")] == 7)
    hit = sorted(pv for pv in held if s[(pv, "2026")] < s[(pv, "2025")])
    put("q1417", "held", len(held)); put("q1417", "count", len(hit)); put("q1417", "list", " ".join(hit))
    for pv in held + ["ca"]:
        put("q1417", f"{pv}_2025", s[(pv, "2025")]); put("q1417", f"{pv}_2026", s[(pv, "2026")])


def q1418():
    s = collections.defaultdict(float); n = collections.Counter()
    for r in rows("statcan_electricity_generation_monthly"):
        ym = r["ts_utc"][:7]; a = r["entity"].split(":")
        if a[2:] == ["all", "hydraulic_turbine"] and ym[:4] in ("2025", "2026") and ym[5:] <= "07" and flt(r["value"]) is not None:
            k = (a[1], ym[:4]); s[k] += float(r["value"]); n[k] += 1
    held = sorted(pv for (pv, y) in s if y == "2025" and pv != "ca" and s[(pv, "2025")] > 0 and n[(pv, "2025")] == 7 and n[(pv, "2026")] == 7)
    hit = sorted(pv for pv in held if s[(pv, "2026")] < s[(pv, "2025")])
    put("q1418", "held", len(held)); put("q1418", "count", len(hit)); put("q1418", "list", " ".join(hit))
    for pv in held + ["ca"]:
        put("q1418", f"{pv}_2025", s[(pv, "2025")]); put("q1418", f"{pv}_2026", s[(pv, "2026")])


# ---------------- BU5. The wires
def q1419():
    s = collections.defaultdict(float); n = collections.Counter()
    for r in rows("interchange_pair_monthly"):
        ym = r["ts_utc"][:7]
        if r["x_level"] == "region" and ym[:4] in ("2019", "2026") and ym[5:] <= "11" and flt(r["value"]) is not None:
            k = (r["entity"].split(":")[1], ym[:4]); s[k] += float(r["value"]); n[k] += 1
    pairs = sorted(pr for (pr, y) in s if y == "2019" and n[(pr, "2019")] == 11 and n[(pr, "2026")] == 11 and s[(pr, "2019")] != 0 and s[(pr, "2026")] != 0)
    hit = sorted(pr for pr in pairs if (s[(pr, "2019")] > 0) != (s[(pr, "2026")] > 0))
    put("q1419", "held", len(pairs)); put("q1419", "count", len(hit)); put("q1419", "list", " ".join(hit))
    for pr in pairs:
        put("q1419", f"{pr}_2019", s[(pr, "2019")]); put("q1419", f"{pr}_2026", s[(pr, "2026")])


def q1420():
    c = collections.Counter(); km = collections.defaultdict(float); dc = 0
    for r in rows("hifld_transmission_lines"):
        v = flt(r["x_voltage_kv"])
        if v is None or v < 765:
            continue
        if r["x_volt_class"] == "DC" or r["x_type"].startswith("DC"):
            dc += 1; continue
        st = r["status"] or "other"
        c[st] += 1; km[st] += flt(r["x_length_km"]) or 0.0
    for st in ("under_construction", "operating", "other"):
        put("q1420", f"count_{st}", c[st]); put("q1420", f"km_{st}", km[st])
    put("q1420", "dc_left_out", dc)


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1401, 1421)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBU.json")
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
    open(os.path.join(HERE, "count_check_bu.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
