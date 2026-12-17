"""Chain 920, Part BY, route 2: the headline figures of q1481 to q1500 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBY.json).

Written from questions_by.md and the tables' shapes (vars_bw.py's listings vars_by1.out to vars_by3.out, and the tables' headers,
codes and first rows, read after the questions were committed) before route 1's code was written. Rounding is left to the sentences.
EIA-930's tables are counted by UTC day (ts_utc is the hour's start). By rule:
- q1481: each balancing authority's demand_mw, the highest hour of 1 to 15 December (UTC days) each year 2018 to 2026; a year counts
  for an authority with 300 or more of its 360 hours; an authority is counted when it holds 2026 and every year 2018 to 2025 and its
  2026 highest is above every one of theirs. A 2026 highest of more than 1.5 times the earlier record is counted apart, as suspect.
- q1482: interchange between Canada and New England (eia930:CAN-NE, MW sent from Canada to New England), the mean over the hours held
  of 1 to 14 December (UTC days), each year 2018 to 2026, with the hours held. Added before route 1 (the fall of 2025 asked which tie):
  the two ties from interchange_pair_daily, Hydro-Quebec's (eia930:HQT-ISNE, from HQT to ISNE) and New Brunswick's (eia930:ISNE-NBSO,
  turned to NBSO to ISNE), the mean MW over the Eastern days 1 to 14 December held (value over 24 hours), with which side reported.
- q1483: ERCOT's reserve price adders added to the real-time energy price, each hour of 1 to 12 December, Central days (06:00 UTC to
  06:00 UTC): to 4 December 2025 the on-line reserve price adder and the on-line reliability deployment adder (rtorpa_mean plus
  rtordpa_mean, the latter 0 where not held, before June 2015); the off-line adder is not added to the energy price. From 5 December
  2025 the ORDC adders ended and the reliability deployment price adder for energy (rtrdpa_mean) is the one adder. The mean over the
  hours held each year 2014 to 2026, and the highest hour.
- q1484: CAISO's day-ahead spinning reserve price (as_price_dam_sr), the mean over the hours of 1 to 16 December, Pacific days
  (08:00 UTC to 08:00 UTC), 2023 to 2026: the two regions' prices summed, AS_CAISO (the system, $0 in nearly every hour) and
  AS_CAISO_EXP (the system with the interties), as a resource inside CAISO is in both; each region's mean apart; hours holding both.
- q1485: the lower 48's CO2 from generation (eia930:US48): co2_emissions_coal and co2_emissions_natural_gas over
  co2_emissions_generated, summed over the hours holding all three from 1 January 00:00 to 18 November 00:00 UTC, each year 2019 to
  2026; tonnes from coal each year.
- q1486: CO2 per MWh consumed (intensity_demand_over_held_hours, the month's CO2 over its MWh in the hours held, written where 90% or
  more of the hours are held), November 2018 and November 2026, the seven ISO authorities and the lower 48; the lowest of 2026 and
  the largest fall among those holding both; the hours held of each.
- q1487: ERCOT's wind and solar output below what they could have made (wind_below_hsl_mwh plus solar_below_hsl_mwh) over what
  they could have made (wind_hsl_mwh plus solar_hsl_mwh), summed over the days holding all four: 1 to 14 December 2026, October
  2026 and November 2026; and each fuel apart.
- q1488: each balancing authority's net imports (total_interchange_mw negated: EIA's interchange is positive when power leaves) over
  its demand (demand_mw), summed over the hours holding both, 1 to 14 December (UTC days), 2025 and 2026; authorities with 300 or
  more of the 336 hours in both years; the five largest shares of 2026 with their 2025 shares.
- q1489: each state's net generation from coal and from natural gas (state_generation_mix_monthly), summed January to September,
  2008, 2016 and 2026; the 50 states and the District of Columbia; a state counts where coal's sum is larger.
- q1490: EIA-861, each utility (x_utility_number) summed over its states and parts: residential_sales and residential_revenue,
  rows holding both; the utility with the most residential MWh in 2025; its revenue per kWh in 2025 and 2015 (cents).
- q1491: SEDS total energy expenditures (TETCV) in 2024 over the population estimate of 1 July 2024 (the counties summed by state,
  vintage 2025); the 50 states and the District of Columbia; the highest and the lowest, and the US.
- q1492: SEDS natural gas consumed by the electric power sector (NGEIB) against total consumption less it (NGTCB minus NGEIB), 2004
  and 2024; a state counts where power plants burned more.
- q1493: EIA's coal consumption (product 7, all coal), China (CHN) over the world (WORL), 2000, 2014 and 2024, short tons.
- q1494: EIA's dry natural gas production (product 26), the newest year the world total holds; the five largest countries (x_area
  country); the US share of the world in that year and in 2015.
- q1495: EIA's products supplied, the US, the products at EIA's first level (finished motor gasoline, distillate fuel oil, jet fuel,
  hydrocarbon gas liquids, residual fuel oil, petroleum coke, still gas, asphalt and road oil, lubricants, the two petrochemical
  feedstocks, special naphthas, waxes, kerosene, aviation gasoline, miscellaneous products), thousand barrels in January to July
  over the days of those months, 2019 and 2026; the largest rise and fall in barrels a day; the total (MTTUPUS1) apart.
- q1496: CAISO's supply history, solar_mw and natural_gas_mw summed over the hours held of each Pacific month, June 2018 to May
  2025; months where solar's sum is larger.
- q1497: Berkeley Lab's queue requests by the year entered (q_year), 2010, 2015 and 2018: the share with status operational, by
  count and by MW (capacity_mw).
- q1498: ERCOT's storage by duration class: revenue_market_hub_usd (energy and ancillary services valued as the table says, real
  time at the hub average's price) summed February to August 2026 over the mean of the months' MW; and the monthly per-MW figures
  summed; resources and MW each class.
- q1499: EIA-860's boilers of data year 2025 with status operating whose first primary fuel is coal (ANT, BIT, LIG, SUB, RC, WC):
  the count, those in service before 1970 (x_inservice_year), and the state with the most.
- q1500: EIA-861 residential customers of parts A, C and D (the utility that delivers to the home: bundled or delivery only; part
  B's energy-only suppliers are left out), each state, 2015 and 2025; a state counts where one utility holds half or more of the
  state's sum.
"""
import calendar, collections, csv, datetime, json, os, re, statistics, sys, zoneinfo
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_by_cache.json"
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



def fast(table, keep):
    """[(entity, variable, ts_utc, value)] of the table's lines whose first four fields keep(e, v, t) is true of, with a number.
    The four fields hold no comma or quote in these tables (entity, variable, ts_utc, value)."""
    out = []
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        for l in f:
            if l.startswith("#") or l.startswith("entity,"):
                continue
            p = l.split(",", 4)
            if keep(p[0], p[1], p[2]):
                v = flt(p[3])
                if v is not None:
                    out.append((p[0], p[1], p[2], v))
    return out


def series(table, keep):
    out = []
    for r in rows(table):
        if keep(r):
            v = flt(r["value"])
            if v is not None:
                out.append((r["entity"], r["variable"], r["ts_utc"], v))
    return out


def in_dec(t, last):
    return t[5:7] == "12" and "01" <= t[8:10] <= f"{last:02d}"


# ---------------- BY1. December so far
def q1481():
    pk = collections.defaultdict(float); n = collections.Counter()
    for e, k, t, v in fast("eia930_ba_demand_hourly", lambda e, k, t: k == "demand_mw" and in_dec(t, 15)):
        key = (e, t[:4]); n[key] += 1; pk[key] = max(pk[key], v) if key in pk else v
    ok = {k: pk[k] for k in pk if n[k] >= 300}
    bas = sorted({e for (e, y) in ok})
    held = [b for b in bas if all((b, str(y)) in ok for y in range(2018, 2027))]
    rec = []; sus = []
    for b in held:
        prev = max(ok[(b, str(y))] for y in range(2018, 2026))
        if ok[(b, "2026")] > prev:
            (sus if ok[(b, "2026")] > 1.5 * prev else rec).append(b)
    put("q1481", "bas_2026", len([b for b in bas if (b, "2026") in ok])); put("q1481", "bas_all_years", len(held))
    put("q1481", "count_record", len(rec)); put("q1481", "list_record", " ".join(rec)); put("q1481", "list_suspect", " ".join(sus))
    for b in rec + sus:
        put("q1481", f"peak_2026_{b}", ok[(b, "2026")]); put("q1481", f"prev_record_{b}", max(ok[(b, str(y))] for y in range(2018, 2026)))


def q1482():
    s = collections.defaultdict(float); n = collections.Counter()
    for e, k, t, v in fast("eia930_region_pair_hourly", lambda e, k, t: e == "eia930:CAN-NE" and in_dec(t, 14)):
        s[t[:4]] += v; n[t[:4]] += 1
    for y in sorted(s):
        put("q1482", f"hours_{y}", n[y]); put("q1482", f"mean_mw_{y}", s[y] / n[y])
    tie = collections.defaultdict(float); nd = collections.Counter(); side = collections.defaultdict(set)
    din = collections.Counter()
    for r in rows("interchange_pair_daily"):
        if r["entity"] in ("eia930:HQT-ISNE", "eia930:ISNE-NBSO") and in_dec(r["ts_utc"], 14):
            k = ("hqt" if "HQT" in r["entity"] else "nbso", r["ts_utc"][:4]); sg = 1 if k[0] == "hqt" else -1
            tie[k] += sg * float(r["value"]) / 24; nd[k] += 1; side[k].add(r["x_basis"])
            if k[0] == "hqt":
                din[k[1]] += float(r["value"]) > 0
    for k in sorted(tie):
        put("q1482", f"{k[0]}_days_{k[1]}", nd[k]); put("q1482", f"{k[0]}_mean_mw_{k[1]}", tie[k] / nd[k]); put("q1482", f"{k[0]}_basis_{k[1]}", " ".join(sorted(side[k])))
        if k[0] == "hqt":
            put("q1482", f"hqt_days_in_{k[1]}", din[k[1]])


def q1483():
    h = collections.defaultdict(dict)
    for e, k, t, v in fast("ercot_rtm_price_adders", lambda e, k, t: k in ("rtorpa_mean", "rtordpa_mean", "rtrdpa_mean") and (
            (t[5:7] == "12" and "01T06" <= t[8:13] and t[8:10] <= "13"))):
        if t[8:13] < "13T06":
            h[t[:13]][k] = v
    s = collections.defaultdict(float); n = collections.Counter(); mx = {}
    for t, d in h.items():
        if "rtorpa_mean" in d:
            a = d["rtorpa_mean"] + d.get("rtordpa_mean", 0.0)
        elif "rtrdpa_mean" in d:
            a = d["rtrdpa_mean"]
        else:
            continue
        y = t[:4]; s[y] += a; n[y] += 1; mx[y] = max(mx.get(y, a), a)
    for y in sorted(s):
        put("q1483", f"hours_{y}", n[y]); put("q1483", f"mean_{y}", s[y] / n[y]); put("q1483", f"max_{y}", mx[y])


def q1484():
    h = collections.defaultdict(dict)
    for e, k, t, v in fast("caiso_as_prices", lambda e, k, t: k == "as_price_dam_sr" and t[5:7] == "12"):
        if f"{t[:4]}-12-01T08" <= t[:13] < f"{t[:4]}-12-17T08":
            h[t[:13]][e] = v
    s = collections.defaultdict(float); a = collections.defaultdict(float); x = collections.defaultdict(float); n = collections.Counter()
    for t, d in h.items():
        if len(d) == 2:
            y = t[:4]; a[y] += d["caiso:AS_CAISO"]; x[y] += d["caiso:AS_CAISO_EXP"]; s[y] += d["caiso:AS_CAISO"] + d["caiso:AS_CAISO_EXP"]; n[y] += 1
    for y in sorted(s):
        put("q1484", f"hours_{y}", n[y]); put("q1484", f"mean_{y}", s[y] / n[y]); put("q1484", f"mean_caiso_{y}", a[y] / n[y])
        put("q1484", f"mean_exp_{y}", x[y] / n[y])


def q1485():
    h = collections.defaultdict(dict)
    want = ("co2_emissions_coal", "co2_emissions_natural_gas", "co2_emissions_generated")
    for e, k, t, v in fast("eia930_all_emissions", lambda e, k, t: e == "eia930:US48" and k in want and t[5:10] < "11-18" and t[:4] >= "2019"):
        h[t[:13]][k] = v
    c = collections.defaultdict(float); g = collections.defaultdict(float); tot = collections.defaultdict(float); n = collections.Counter()
    for t, d in h.items():
        if all(k in d for k in want):
            y = t[:4]; c[y] += d["co2_emissions_coal"]; g[y] += d["co2_emissions_natural_gas"]; tot[y] += d["co2_emissions_generated"]; n[y] += 1
    for y in sorted(n):
        put("q1485", f"hours_{y}", n[y]); put("q1485", f"coal_t_{y}", c[y]); put("q1485", f"total_t_{y}", tot[y])
        put("q1485", f"coal_share_{y}", 100 * c[y] / tot[y]); put("q1485", f"gas_share_{y}", 100 * g[y] / tot[y])


ISO7 = ("CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP")


def q1486():
    v = {}; hh = {}
    for e, k, t, x in fast("carbon_intensity_monthly", lambda e, k, t: k in ("intensity_demand_over_held_hours", "intensity_demand_hours_held") and t[5:7] == "11" and t[:4] in ("2018", "2026")):
        (v if k == "intensity_demand_over_held_hours" else hh)[(e.split(":")[1], t[:4])] = x
    for b in ISO7 + ("US48",):
        for y in ("2018", "2026"):
            if (b, y) in v:
                put("q1486", f"kg_{b}_{y}", v[(b, y)])
            if (b, y) in hh:
                put("q1486", f"hours_{b}_{y}", hh[(b, y)])
    i26 = {b: v[(b, "2026")] for b in ISO7 if (b, "2026") in v}
    put("q1486", "lowest_2026", top(i26, False)); put("q1486", "held_2026", " ".join(sorted(i26)))
    ch = {b: pct(v[(b, "2026")], v[(b, "2018")]) for b in ISO7 if (b, "2026") in v and (b, "2018") in v}
    put("q1486", "both", " ".join(sorted(ch))); put("q1486", "largest_fall", top(ch, False))
    for b in ch:
        put("q1486", f"change_pct_{b}", ch[b])


def q1487():
    d = collections.defaultdict(dict)
    for e, k, t, v in fast("ercot_wind_solar_hsl_daily", lambda e, k, t: k in ("wind_below_hsl_mwh", "solar_below_hsl_mwh", "wind_hsl_mwh", "solar_hsl_mwh")):
        d[t[:10]][k] = v
    spans = {"dec": lambda t: "2026-12-01" <= t <= "2026-12-14", "oct": lambda t: t[:7] == "2026-10", "nov": lambda t: t[:7] == "2026-11"}
    for nm, f in spans.items():
        ds = [t for t in d if f(t) and len(d[t]) == 4]
        wb = sum(d[t]["wind_below_hsl_mwh"] for t in ds); sb = sum(d[t]["solar_below_hsl_mwh"] for t in ds)
        wh = sum(d[t]["wind_hsl_mwh"] for t in ds); sh = sum(d[t]["solar_hsl_mwh"] for t in ds)
        put("q1487", f"days_{nm}", len(ds)); put("q1487", f"share_{nm}", 100 * (wb + sb) / (wh + sh))
        put("q1487", f"wind_share_{nm}", 100 * wb / wh); put("q1487", f"solar_share_{nm}", 100 * sb / sh)
        put("q1487", f"unmade_mwh_{nm}", wb + sb)


def q1488():
    dm = {}; ti = {}
    for e, k, t, v in fast("eia930_ba_demand_hourly", lambda e, k, t: k == "demand_mw" and in_dec(t, 14) and t[:4] in ("2025", "2026")):
        dm[(e, t[:13])] = v
    for e, k, t, v in fast("eia930_ba_supply_hourly", lambda e, k, t: k == "total_interchange_mw" and in_dec(t, 14) and t[:4] in ("2025", "2026")):
        ti[(e, t[:13])] = v
    s = collections.defaultdict(float); d = collections.defaultdict(float); n = collections.Counter()
    for (e, t), v in ti.items():
        if (e, t) in dm:
            s[(e, t[:4])] += -v; d[(e, t[:4])] += dm[(e, t)]; n[(e, t[:4])] += 1
    sh = {}
    for e in sorted({e for (e, y) in n}):
        if n[(e, "2025")] >= 300 and n[(e, "2026")] >= 300 and d[(e, "2025")] > 0 and d[(e, "2026")] > 0:
            sh[e] = (100 * s[(e, "2026")] / d[(e, "2026")], 100 * s[(e, "2025")] / d[(e, "2025")])
    put("q1488", "bas", len(sh))
    o = sorted(sh, key=lambda e: (-sh[e][0], e))
    for i, e in enumerate(o[:5]):
        put("q1488", f"top{i + 1}", e); put("q1488", f"top{i + 1}_share_2026", sh[e][0]); put("q1488", f"top{i + 1}_share_2025", sh[e][1])
    put("q1488", "count_import_half_2026", len([e for e in sh if sh[e][0] >= 50]))


# ---------------- BY2. America and the world over the years
def q1489():
    c = collections.defaultdict(float); g = collections.defaultdict(float)
    for e, k, t, v in fast("state_generation_mix_monthly", lambda e, k, t: k in ("net_generation_coal_mwh", "net_generation_natural_gas_mwh") and t[:4] in ("2008", "2016", "2026") and t[5:7] <= "09"):
        st = e.split(":")[1]
        if st in STATES51:
            (c if k == "net_generation_coal_mwh" else g)[(st, t[:4])] += v
    for y in ("2008", "2016", "2026"):
        hit = sorted(st for st in STATES51 if c.get((st, y), 0.0) > g.get((st, y), 0.0))
        put("q1489", f"count_{y}", len(hit)); put("q1489", f"list_{y}", " ".join(hit))


def q1490():
    s = collections.defaultdict(dict); nm = {}
    for r in rows("eia861_utility_sales"):
        if r["variable"] in ("residential_sales", "residential_revenue") and r["ts_utc"][:4] in ("2015", "2025"):
            v = flt(r["value"])
            if v is not None:
                s[(r["entity"], r["ts_utc"][:4])][r["variable"]] = v
                nm[(r["x_utility_number"], r["ts_utc"][:4])] = r["node"]
    mwh = collections.defaultdict(float); usd = collections.defaultdict(float)
    for (e, y), d in s.items():
        if len(d) == 2:
            u = e.split(":")[1]; mwh[(u, y)] += d["residential_sales"]; usd[(u, y)] += d["residential_revenue"]
    u25 = {u: mwh[(u, y)] for (u, y) in mwh if y == "2025"}
    t = top(u25)
    put("q1490", "top_2025", t); put("q1490", "top_name_2025", nm[(t, "2025")]); put("q1490", "top_mwh_2025", mwh[(t, "2025")])
    put("q1490", "top_cents_2025", 100 * usd[(t, "2025")] / (1000 * mwh[(t, "2025")]))
    put("q1490", "top_mwh_2015", mwh[(t, "2015")]); put("q1490", "top_cents_2015", 100 * usd[(t, "2015")] / (1000 * mwh[(t, "2015")]))
    put("q1490", "second_2025", order(u25)[1])


def q1491():
    ex = {}
    for e, k, t, v in fast("eia_seds_state_energy", lambda e, k, t: e.startswith("eia_seds:TETCV:") and t[:4] == "2024"):
        ex[e.split(":")[2]] = v
    pop = collections.defaultdict(float)
    for r in rows("census_county_population"):
        if r["variable"] == "population_estimate" and r["ts_utc"][:4] == "2024":
            st = NAMES.get(r["x_state"])
            if st in STATES51:
                pop[st] += float(r["value"])
    per = {st: ex[st] / pop[st] for st in STATES51 if st in ex and pop[st] > 0}
    put("q1491", "held", len(per)); put("q1491", "highest", top(per)); put("q1491", "lowest", top(per, False))
    put("q1491", "highest_usd", per[top(per)]); put("q1491", "lowest_usd", per[top(per, False)])
    put("q1491", "us_usd", ex["US"] / sum(pop[st] for st in STATES51))
    for i, st in enumerate(order(per)[:5]):
        put("q1491", f"top{i + 1}", st); put("q1491", f"top{i + 1}_usd", per[st])


def q1492():
    d = {}
    for e, k, t, v in fast("eia_seds_state_energy", lambda e, k, t: (e.startswith("eia_seds:NGEIB:") or e.startswith("eia_seds:NGTCB:")) and t[:4] in ("2004", "2024")):
        d[(e.split(":")[1], e.split(":")[2], t[:4])] = v
    for y in ("2004", "2024"):
        held = [st for st in STATES51 if ("NGEIB", st, y) in d and ("NGTCB", st, y) in d]
        hit = sorted(st for st in held if d[("NGEIB", st, y)] > d[("NGTCB", st, y)] - d[("NGEIB", st, y)])
        put("q1492", f"held_{y}", len(held)); put("q1492", f"count_{y}", len(hit)); put("q1492", f"list_{y}", " ".join(hit))
        put("q1492", f"us_power_share_{y}", 100 * d[("NGEIB", "US", y)] / d[("NGTCB", "US", y)])


def q1493():
    d = {}
    for e, k, t, v in fast("eia_world_coal_annual", lambda e, k, t: e in ("eia_intl:CHN:7", "eia_intl:WORL:7", "eia_intl:USA:7", "eia_intl:IND:7") and k == "consumption"):
        d[(e.split(":")[1], t[:4])] = v
    for y in ("2000", "2014", "2024"):
        put("q1493", f"china_share_{y}", 100 * d[("CHN", y)] / d[("WORL", y)]); put("q1493", f"china_t_{y}", d[("CHN", y)])
        put("q1493", f"world_t_{y}", d[("WORL", y)]); put("q1493", f"india_share_{y}", 100 * d[("IND", y)] / d[("WORL", y)])
        put("q1493", f"us_share_{y}", 100 * d[("USA", y)] / d[("WORL", y)])


def q1494():
    d = {}
    for r in rows("eia_world_oil_gas_annual"):
        if r["variable"] == "production" and r["entity"].endswith(":26") and r["x_area"] in ("country", "region"):
            v = flt(r["value"])
            if v is not None:
                c = r["entity"].split(":")[1]
                if r["x_area"] == "country" or c == "WORL":
                    d[(c, r["ts_utc"][:4])] = v
    yn = max(y for (c, y) in d if c == "WORL")
    put("q1494", "newest_year", yn)
    cs = {c: d[(c, yn)] for (c, y) in d if y == yn and c != "WORL"}
    for i, c in enumerate(order(cs)[:5]):
        put("q1494", f"top{i + 1}", c); put("q1494", f"top{i + 1}_bcf", cs[c])
    put("q1494", "world_bcf", d[("WORL", yn)])
    put("q1494", "us_share_newest", 100 * d[("USA", yn)] / d[("WORL", yn)]); put("q1494", "us_share_2015", 100 * d[("USA", "2015")] / d[("WORL", "2015")])
    put("q1494", "us_bcf_2015", d[("USA", "2015")])


PRODUCTS = ("MGFUPUS1", "MDIUPUS1", "MKJUPUS1", "MNGUPUS1", "MREUPUS1", "MCKUPUS1", "MSGUPUS1", "MAPUPUS1", "MLUUPUS1", "MNFUPUS1", "MOTUPUS1",
            "MNSUPUS1", "MWXUPUS1", "MKEUPUS1", "MGAUPUS1", "MMSUPUS1")


def q1495():
    d = collections.defaultdict(float); n = collections.Counter()
    for e, k, t, v in fast("eia_product_supplied_monthly", lambda e, k, t: k == "product_supplied" and t[:4] in ("2019", "2026") and t[5:7] <= "07"):
        p = e.split(":")[1]
        if p in PRODUCTS + ("MTTUPUS1",):
            d[(p, t[:4])] += v; n[(p, t[:4])] += 1
    dd = {y: sum(calendar.monthrange(int(y), m)[1] for m in range(1, 8)) for y in ("2019", "2026")}
    ch = {}
    for p in PRODUCTS + ("MTTUPUS1",):
        if n[(p, "2019")] == 7 and n[(p, "2026")] == 7:
            a = d[(p, "2019")] / dd["2019"]; b = d[(p, "2026")] / dd["2026"]
            put("q1495", f"kbd_2019_{p}", a); put("q1495", f"kbd_2026_{p}", b)
            if p != "MTTUPUS1":
                ch[p] = b - a
    put("q1495", "products_held", len(ch)); put("q1495", "largest_rise", top(ch)); put("q1495", "largest_fall", top(ch, False))
    put("q1495", "count_rose", len([p for p in ch if ch[p] > 0]))
    e2 = collections.defaultdict(float); m2 = collections.Counter()
    for e, k, t, v in fast("eia_product_supplied_monthly", lambda e, k, t: k == "product_supplied" and e.split(":")[1] in ("METUPUS1", "MNGUPUS1")):
        e2[(e.split(":")[1], t[:4])] += v; m2[(e.split(":")[1], t[:4])] += 1
    yl = max(y for (p, y) in m2 if p == "METUPUS1" and m2[(p, y)] == 12 and m2[("MNGUPUS1", y)] == 12)
    e3 = collections.defaultdict(float); m3 = collections.Counter()
    for e, k, t, v in fast("eia_product_supplied_monthly", lambda e, k, t: k == "product_supplied" and e.split(":")[1] in ("MNGUPUS1", "MGFUPUS1") and "2019" <= t[:4] <= "2026" and t[5:7] <= "07"):
        e3[(e.split(":")[1], t[:4])] += v; m3[(e.split(":")[1], t[:4])] += 1
    for (p, y) in sorted(e3):
        if m3[(p, y)] == 7:
            put("q1495", f"janjul_kbd_{y}_{p}", e3[(p, y)] / sum(calendar.monthrange(int(y), m)[1] for m in range(1, 8)))
    put("q1495", "ethane_last_year", int(yl)); put("q1495", "ethane_share_of_hgl_last_year", 100 * e2[("METUPUS1", yl)] / e2[("MNGUPUS1", yl)])


def q1496():
    s = collections.defaultdict(float); g = collections.defaultdict(float)
    tz = zoneinfo.ZoneInfo("America/Los_Angeles")
    for e, k, t, v in fast("caiso_fuel_supply_history", lambda e, k, t: k in ("solar_mw", "natural_gas_mw")):
        lt = datetime.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(tz)
        m = f"{lt.year}-{lt.month:02d}"
        (s if k == "solar_mw" else g)[m] += v
    ms = sorted(m for m in s if m in g)
    hit = [m for m in ms if s[m] > g[m]]
    put("q1496", "months", len(ms)); put("q1496", "count", len(hit)); put("q1496", "list", " ".join(hit))
    for m in hit:
        put("q1496", f"solar_over_gas_{m}", s[m] / g[m])


def q1497():
    n = collections.Counter(); o = collections.Counter(); mw = collections.defaultdict(float); mo = collections.defaultdict(float)
    for r in rows("lbnl_interconnection_queue"):
        y = r["q_year"][:4]
        if y in ("2010", "2015", "2018"):
            n[y] += 1; m = flt(r["capacity_mw"]) or 0.0; mw[y] += m
            if r["q_status"] == "operational":
                o[y] += 1; mo[y] += m
    for y in ("2010", "2015", "2018"):
        put("q1497", f"requests_{y}", n[y]); put("q1497", f"operational_{y}", o[y]); put("q1497", f"share_count_{y}", 100 * o[y] / n[y])
        put("q1497", f"share_mw_{y}", 100 * mo[y] / mw[y]); put("q1497", f"gw_{y}", mw[y] / 1000)


def q1498():
    d = collections.defaultdict(dict)
    for e, k, t, v in fast("ercot_storage_rt_monthly", lambda e, k, t: k in ("revenue_market_hub_usd", "revenue_market_hub_usd_per_mw", "mw", "resources")):
        d[(e.split(":")[1], t[:7])][k] = v
    for c in ("esr_class_under_2h", "esr_class_2_to_4h", "esr_class_4h_and_over", "esr_fleet"):
        ms = sorted(m for (cc, m) in d if cc == c)
        usd = sum(d[(c, m)]["revenue_market_hub_usd"] for m in ms); mwm = sum(d[(c, m)]["mw"] for m in ms) / len(ms)
        put("q1498", f"months_{c}", len(ms)); put("q1498", f"usd_per_mw_{c}", usd / mwm)
        put("q1498", f"sum_monthly_per_mw_{c}", sum(d[(c, m)]["revenue_market_hub_usd_per_mw"] for m in ms)); put("q1498", f"mean_mw_{c}", mwm)
        put("q1498", f"resources_aug_{c}", d[(c, ms[-1])]["resources"])


COAL = ("ANT", "BIT", "LIG", "SUB", "RC", "WC")


def q1499():
    n = 0; old = collections.Counter(); allst = collections.Counter(); yrs = []
    for r in rows("eia860_boilers"):
        if r["status"] == "operating" and r["x_primary_fuel_1"] in COAL:
            n += 1; allst[r["x_state"]] += 1
            y = flt(r["x_inservice_year"])
            if y is not None:
                yrs.append(y)
                if y < 1970:
                    old[r["x_state"]] += 1
    put("q1499", "count", n); put("q1499", "before_1970", sum(old.values())); put("q1499", "with_year", len(yrs))
    put("q1499", "state_most_before_1970", top(old)); put("q1499", "state_most_before_1970_n", old[top(old)])
    put("q1499", "state_most", top(allst)); put("q1499", "state_most_n", allst[top(allst)]); put("q1499", "median_year", statistics.median(yrs))


def q1500():
    c = collections.defaultdict(float)
    for r in rows("eia861_utility_sales"):
        if r["variable"] == "residential_customers" and r["ts_utc"][:4] in ("2015", "2025") and r["x_part"] in ("A", "C", "D"):
            v = flt(r["value"])
            if v is not None and r["x_state"] in STATES51:
                c[(r["x_state"], r["ts_utc"][:4], r["x_utility_number"])] += v
    for y in ("2015", "2025"):
        hit = []; held = 0
        for st in STATES51:
            us = {u: v for (s_, yy, u), v in c.items() if s_ == st and yy == y}
            if us and sum(us.values()) > 0:
                held += 1
                if max(us.values()) >= 0.5 * sum(us.values()):
                    hit.append(st)
        put("q1500", f"held_{y}", held); put("q1500", f"count_{y}", len(hit)); put("q1500", f"list_{y}", " ".join(hit))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1481, 1501)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBY.json")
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
    open(os.path.join(HERE, "count_check_by.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
