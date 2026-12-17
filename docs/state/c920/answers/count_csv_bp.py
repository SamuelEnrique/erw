"""Chain 920, Part BP, route 2: the headline figures of q1301 to q1320 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBP.json).

Written from questions_bp.md and the tables' shapes (runs/c920/explore_bp1.out and explore_bp2.out, read after the questions
were committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1301: EIA's price of natural gas delivered to residential consumers by state (USD per thousand cubic feet), the plain mean
  of January to July of each year from 2019, states (DC counted) with all seven months; the count at $20 or more.
- q1302: the average home's electricity bill: EIA's residential price (USD a MWh) times residential sales, summed over January to
  September, over the mean of the nine months' residential customers, over 9 (USD a month); the 48 contiguous states with every
  month of all three series; the count at $150 or more, each year from 2019.
- q1303: EIA-861M, residential revenue over residential sales (cents a kWh), January to July, each utility summed over its
  states, behind-the-meter rows left out; utilities with all seven months and a mean of 100,000 residential customers or more;
  the count at 25 cents or more, 2019 and 2026.
- q1304: EIA's average commercial price by state, September of each year from 2019; the count at 15 cents or more.
- q1305: EIA's natural gas delivered to residential consumers by state (MMcf), January to July, 2019 and 2026; the states with
  all fourteen months; the count that burned more in 2026.
- q1306: NOAA's statewide average temperature, January to September 2026, against the table's 1901 to 2000 mean for each month
  (x_mean_1901_2000), the plain mean of the nine months' differences; the 48 contiguous states and the contiguous US.
- q1307: NOAA's statewide precipitation, January to September 2026, the nine months' sum against the sum of the 1901 to 2000
  monthly means; the count drier than that sum.
- q1308: AFDC's registrations by state, battery-electric over the sum of the twelve fuel columns; the count at 2% (one in
  fifty) or more, each year from 2016; DC counted.
- q1309: NYISO's hourly load, the New York City zone (N.Y.C.), the highest hour of 1 to 11 December in New York's own time,
  each year from 2019; the years whose peak was above 2026's.
- q1310: IESO's Ontario demand (not market demand), hourly, 1 January to 22 October in Ontario's own time, 2025 and 2026; the
  hours above 20,000 MW.
- q1311: EIA's state electricity profiles, net summer capacity, all sectors, by energy source (the top-level sources, not their
  sub-kinds), 2014 and 2024; the states whose largest source is wind or solar.
- q1312: EIA-860M's planned generators as the ERW sums them (September 2026 file), MW planned to start in 2027, by state and
  energy source, every status; the states whose largest source is batteries (MWH).
- q1313: EIA's state profiles, net metering, residential capacity, all technologies (the table splits technologies only to
  2019, when photovoltaic was 99.0% of the national figure), each year from 2019; the count above 1,000 MW (1 GW).
- q1314: EIA's coal production by state, all coal and all mining, 2001 and 2024; the states with any.
- q1315: the day-ahead price at each hub held (CAISO, ERCOT, SPP: MISO is paused and holds no November or December), the plain
  mean of the hours of 1 to 14 November and of 1 to 14 December 2026, days in US Central time; hubs with 12 days or more in each
  span; the count above $50 a MWh.
- q1316: the ERW's scarcity hours (scarcity_hours_by_grid): hours whose hub price was $1,000 a MWh or more, real time and day
  ahead, CAISO (SP15) and ERCOT (the hub average), January to November of 2024, 2025 and 2026.
- q1317: Ember's electricity as Our World in Data publishes it, as the ERW holds it: demand and emissions only, no generation by
  source. Refused by name.
- q1318: Eurostat's households' electricity as the ERW holds it (nrg_d_hhq): use by purpose, no prices. Refused by name.
- q1319: Eurostat's monthly electricity (nrg_cb_pem), net production from wind (RA300) and from the sun (RA400), January to
  August, 2019 and 2026; EU countries with all sixteen months of both; the count where the sun made more.
- q1320: the same table, imports and exports, January to August, 2019 and 2026; EU countries with all sixteen months of both;
  the count importing more than they exported.
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bp_cache.json"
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


import datetime
from zoneinfo import ZoneInfo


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
LOWER48 = tuple(s for s in STATES51 if s not in ("AK", "HI", "DC"))


def counts(q, per, years, line, high=True):
    """per: {(state, year): value}; the count and list at or over (or under) the line, each year."""
    for y in years:
        st = sorted(s for (s, yy) in per if yy == y)
        hit = sorted(s for s in st if (per[(s, y)] >= line if high else per[(s, y)] < line))
        put(q, f"held_{y}", len(st)); put(q, f"count_{y}", len(hit)); put(q, f"list_{y}", " ".join(hit))


# ---------------- BP1. The home's bills, state by state
def q1301():
    m = collections.defaultdict(dict)
    for r in rows("eia_gas_prices_state_monthly"):
        if r["variable"] == "price_residential" and flt(r["value"]) is not None:
            a = r["entity"].split(":")[2]
            if a[0] == "S" and a[1:] in STATES51 or a == "NUS":
                m[a[1:] if a != "NUS" else "US"][r["ts_utc"][:7]] = float(r["value"])
    per = {}
    for s, d in m.items():
        for y in range(2019, 2027):
            ks = [f"{y}-{mm:02d}" for mm in range(1, 8)]
            if all(k in d for k in ks):
                per[(s, str(y))] = statistics.mean(d[k] for k in ks)
    ys = [str(y) for y in range(2019, 2027)]
    counts("q1301", {k: v for k, v in per.items() if k[0] != "US"}, ys, 20.0)
    for y in ys:
        put("q1301", f"us_{y}", per[("US", y)])
    put("q1301", "us_change_pct", pct(per[("US", "2026")], per[("US", "2019")]))


def q1302():
    s = collections.defaultdict(dict); c = collections.defaultdict(dict); p = collections.defaultdict(dict)
    for r in rows("eia_retail_sales_monthly"):
        a = r["entity"].split(":")
        if a[3] == "RES" and a[2] in STATES51 + ("US",) and r["ts_utc"][5:7] <= "09" and flt(r["value"]) is not None:
            (s if r["variable"] == "retail_sales" else c)[a[2]][r["ts_utc"][:7]] = float(r["value"])
    for r in rows("eia_retail_electricity_prices"):
        a = r["entity"].split(":")
        if a[3] == "RES" and a[2] in STATES51 + ("US",) and r["ts_utc"][5:7] <= "09" and flt(r["value"]) is not None:
            p[a[2]][r["ts_utc"][:7]] = float(r["value"])
    per = {}
    for st in s:
        for y in range(2019, 2027):
            ks = [f"{y}-{mm:02d}" for mm in range(1, 10)]
            if all(k in s[st] and k in c[st] and k in p[st] for k in ks):
                per[(st, str(y))] = sum(p[st][k] * s[st][k] for k in ks) / statistics.mean(c[st][k] for k in ks) / 9
    ys = [str(y) for y in range(2019, 2027)]
    counts("q1302", {k: v for k, v in per.items() if k[0] in LOWER48}, ys, 150.0)
    for y in ys:
        put("q1302", f"us_{y}", per[("US", y)])
    d = {k[0]: v for k, v in per.items() if k[1] == "2026" and k[0] in STATES51}
    put("q1302", "most_2026", top(d)); put("q1302", "most_2026_usd", d[top(d)]); put("q1302", "least_2026", top(d, False)); put("q1302", "least_2026_usd", d[top(d, False)])
    put("q1302", "us_change_pct", pct(per[("US", "2026")], per[("US", "2019")]))


def q1303():
    rv = collections.defaultdict(float); sl = collections.defaultdict(float); cu = collections.defaultdict(list); nm = {}; mo = collections.defaultdict(set)
    for r in rows("eia861m_utility_sales_monthly"):
        y = r["ts_utc"][:4]
        if r["x_ownership"] == "Behind the Meter" or r["ts_utc"][5:7] > "07" or y not in ("2019", "2026"):
            continue
        v = flt(r["value"])
        if v is None:
            continue
        u = r["x_utility_number"]; nm[u] = r["node"]
        if r["variable"] == "residential_revenue":
            rv[(u, y)] += v; mo[(u, y)].add(r["ts_utc"][:7])
        elif r["variable"] == "residential_sales":
            sl[(u, y)] += v
        elif r["variable"] == "residential_customers":
            cu[(u, y, r["ts_utc"][:7])].append(v)
    homes = collections.defaultdict(list)
    for (u, y, ym), v in cu.items():
        homes[(u, y)].append(sum(v))
    for y in ("2019", "2026"):
        big = sorted(u for (u, yy) in homes if yy == y and len(mo[(u, y)]) == 7 and statistics.mean(homes[(u, y)]) >= 100000 and sl[(u, y)] > 0)
        c = {u: rv[(u, y)] / sl[(u, y)] / 10 for u in big}
        hi = order({u: c[u] for u in big if c[u] >= 25})
        put("q1303", f"utilities_{y}", len(big)); put("q1303", f"count_{y}", len(hi)); put("q1303", f"list_{y}", "; ".join(f"{nm[u]} ({u})" for u in hi))
        put("q1303", f"dearest_{y}", nm[top(c)]); put("q1303", f"dearest_{y}_c", c[top(c)])


def q1304():
    p = {}
    for r in rows("eia_retail_electricity_prices"):
        a = r["entity"].split(":")
        if a[3] == "COM" and r["ts_utc"][5:7] == "09" and "2019" <= r["ts_utc"][:4] <= "2026" and flt(r["value"]) is not None and a[2] in STATES51 + ("US",):
            p[(a[2], r["ts_utc"][:4])] = float(r["value"]) / 10
    ys = [str(y) for y in range(2019, 2027)]
    counts("q1304", {k: v for k, v in p.items() if k[0] != "US"}, ys, 15.0)
    for y in ys:
        put("q1304", f"us_{y}", p[("US", y)])


def q1305():
    m = collections.defaultdict(dict)
    for r in rows("eia_gas_consumption_state_monthly"):
        a = r["entity"].split(":")
        if a[1] == "VRS" and flt(r["value"]) is not None:
            m[a[2]][r["ts_utc"][:7]] = float(r["value"])
    t = {}
    for a, d in m.items():
        s = a[1:] if a.startswith("S") else ("US" if a == "NUS" else None)
        if s is None or (s not in STATES51 and s != "US"):
            continue
        for y in ("2019", "2025", "2026"):
            ks = [f"{y}-{mm:02d}" for mm in range(1, 8)]
            if all(k in d for k in ks):
                t[(s, y)] = sum(d[k] for k in ks)
    st = sorted(s for s in STATES51 if (s, "2019") in t and (s, "2026") in t)
    more = sorted(s for s in st if t[(s, "2026")] > t[(s, "2019")])
    put("q1305", "states", len(st)); put("q1305", "count_more", len(more)); put("q1305", "list_more", " ".join(more))
    ch = {s: pct(t[(s, "2026")], t[(s, "2019")]) for s in st if t[(s, "2019")] > 0}
    put("q1305", "most_rise", top(ch)); put("q1305", "most_rise_pct", ch[top(ch)]); put("q1305", "most_fall", top(ch, False)); put("q1305", "most_fall_pct", ch[top(ch, False)])
    put("q1305", "us_change_pct", pct(t[("US", "2026")], t[("US", "2019")]))
    more25 = sorted(s for s in st if (s, "2025") in t and t[(s, "2026")] > t[(s, "2025")])
    put("q1305", "count_more_than_2025", len(more25))


# ---------------- BP2. The weather and the car
def _climdiv(var):
    v = collections.defaultdict(dict); n = collections.defaultdict(dict); nm = {}
    for r in rows("noaa_climdiv_state_monthly"):
        if r["variable"] == var and r["ts_utc"][:4] == "2026" and r["ts_utc"][5:7] <= "09" and flt(r["value"]) is not None and flt(r["x_mean_1901_2000"]) is not None:
            v[r["entity"]][r["ts_utc"][5:7]] = float(r["value"]); n[r["entity"]][r["ts_utc"][5:7]] = float(r["x_mean_1901_2000"]); nm[r["entity"]] = r["node"]
    return {e: (sum(v[e].values()), sum(n[e].values()), nm[e]) for e in v if len(v[e]) == 9 and len(n[e]) == 9}


def q1306():
    d = _climdiv("temp_avg")
    st = {e: x for e, x in d.items() if e != "noaa_climdiv:110"}
    dif = {x[2]: (x[0] - x[1]) / 9 for e, x in st.items()}
    warm = sorted(s for s in dif if dif[s] > 0)
    put("q1306", "states", len(st)); put("q1306", "count_warmer", len(warm)); put("q1306", "cooler", "; ".join(sorted(s for s in dif if dif[s] <= 0)))
    put("q1306", "most", top(dif)); put("q1306", "most_f", dif[top(dif)]); put("q1306", "least", top(dif, False)); put("q1306", "least_f", dif[top(dif, False)])
    us = d["noaa_climdiv:110"]; put("q1306", "us_f", us[0] / 9); put("q1306", "us_normal_f", us[1] / 9); put("q1306", "us_above_f", (us[0] - us[1]) / 9)
    put("q1306", "count_1f_or_more", sum(1 for s in dif if dif[s] >= 1)); put("q1306", "count_2f_or_more", sum(1 for s in dif if dif[s] >= 2))


def q1307():
    d = _climdiv("precip")
    st = {e: x for e, x in d.items() if e != "noaa_climdiv:110"}
    pc_ = {x[2]: 100 * (x[0] / x[1] - 1) for e, x in st.items()}
    dry = sorted(s for s in pc_ if pc_[s] < 0)
    put("q1307", "states", len(st)); put("q1307", "count_drier", len(dry)); put("q1307", "list_drier", "; ".join(dry))
    put("q1307", "driest", top(pc_, False)); put("q1307", "driest_pct", pc_[top(pc_, False)]); put("q1307", "wettest", top(pc_)); put("q1307", "wettest_pct", pc_[top(pc_)])
    us = d["noaa_climdiv:110"]; put("q1307", "us_in", us[0]); put("q1307", "us_normal_in", us[1]); put("q1307", "us_pct", 100 * (us[0] / us[1] - 1))
    put("q1307", "count_drier_20pct", sum(1 for s in pc_ if pc_[s] <= -20))


def q1308():
    v = collections.defaultdict(float); ev = {}
    for r in rows("afdc_vehicle_registrations_annual"):
        s = r["entity"].split(":")[1]; y = r["ts_utc"][:4]
        if flt(r["value"]) is None:
            continue
        v[(s, y)] += float(r["value"])
        if r["variable"] == "registrations_ev":
            ev[(s, y)] = float(r["value"])
    sh = {k: 100 * ev[k] / v[k] for k in ev if v[k] > 0}
    ys = [str(y) for y in range(2016, 2026)]
    counts("q1308", {k: x for k, x in sh.items() if k[0] in STATES51}, ys, 2.0)
    for y in ys:
        put("q1308", f"us_share_{y}", sh[("US", y)])
    d = {k[0]: x for k, x in sh.items() if k[1] == "2025" and k[0] in STATES51}
    put("q1308", "most_2025", top(d)); put("q1308", "most_2025_pct", d[top(d)]); put("q1308", "least_2025", top(d, False)); put("q1308", "least_2025_pct", d[top(d, False)])


def q1309():
    tz = ZoneInfo("America/New_York"); pk = {}; at = {}
    for r in rows("nyiso_zone_load_hourly"):
        if r["entity"] != "nyiso:N.Y.C." or flt(r["value"]) is None:
            continue
        t = datetime.datetime.fromisoformat(r["ts_utc"].replace("Z", "+00:00")).astimezone(tz)
        if t.month == 12 and t.day <= 11:
            y = str(t.year); x = float(r["value"])
            if y not in pk or x > pk[y]:
                pk[y] = x; at[y] = t.strftime("%Y-%m-%d %H:%M")
    for y in sorted(pk):
        put("q1309", f"peak_{y}", pk[y]); put("q1309", f"peak_at_{y}", at[y])
    put("q1309", "years", len(pk)); put("q1309", "years_above_2026", sum(1 for y in pk if y != "2026" and pk[y] > pk["2026"]))
    put("q1309", "rank_2026_high", order(pk).index("2026") + 1); put("q1309", "highest_year", top(pk))


def q1310():
    tz = ZoneInfo("America/Toronto"); n = collections.Counter(); h = collections.Counter(); mx = {}
    for r in rows("ieso_ontario_demand_hourly"):
        if r["variable"] != "ontario_demand" or flt(r["value"]) is None:
            continue
        t = datetime.datetime.fromisoformat(r["ts_utc"].replace("Z", "+00:00")).astimezone(tz)
        if (t.month, t.day) <= (10, 22):
            y = str(t.year); x = float(r["value"]); h[y] += 1
            if x > 20000:
                n[y] += 1
            if y not in mx or x > mx[y]:
                mx[y] = x
    for y in sorted(h):
        put("q1310", f"hours_{y}", h[y]); put("q1310", f"hours_over_20000_{y}", n[y]); put("q1310", f"max_{y}", mx[y])


# ---------------- BP3. Plants, state by state
FUELS = ("BAT", "COL", "HYC", "NG", "NUC", "OBM", "OOG", "OT", "PET", "SOL", "WND", "WOO", "HPS", "GEO")


def q1311():
    cap = collections.defaultdict(dict)
    for r in rows("eia_state_capacity_annual"):
        a = r["entity"].split(":")
        if a[2] == "TOT" and a[3] in FUELS and r["ts_utc"][:4] in ("2014", "2024") and a[1] in STATES51 and flt(r["value"]) is not None:
            cap[(a[1], r["ts_utc"][:4])][a[3]] = float(r["value"])
    for y in ("2014", "2024"):
        big = {s: top(cap[(s, y)]) for (s, yy) in cap if yy == y}
        ws = sorted(s for s in big if big[s] in ("WND", "SOL"))
        put("q1311", f"states_{y}", len(big)); put("q1311", f"count_{y}", len(ws)); put("q1311", f"list_{y}", " ".join(f"{s}:{big[s]}" for s in ws))
        put("q1311", f"gas_largest_{y}", sum(1 for s in big if big[s] == "NG")); put("q1311", f"coal_largest_{y}", sum(1 for s in big if big[s] == "COL"))


def q1312():
    mw = collections.defaultdict(lambda: collections.defaultdict(float))
    for r in rows("generator_pipeline_by_grid"):
        a = r["entity"].split(":")
        if r["ts_utc"][:7] == "2026-09" and len(a) == 6 and a[5] == "2027" and r["variable"] == "planned_mw" and flt(r["value"]) is not None:
            mw[a[2]][a[3]] += float(r["value"])
    big = {s: top(d) for s, d in mw.items() if sum(d.values()) > 0}
    bat = sorted(s for s in big if big[s] == "MWH")
    put("q1312", "states", len(big)); put("q1312", "count_batteries", len(bat)); put("q1312", "list_batteries", " ".join(bat))
    put("q1312", "count_solar", sum(1 for s in big if big[s] == "SUN")); put("q1312", "count_gas", sum(1 for s in big if big[s] == "NG")); put("q1312", "count_wind", sum(1 for s in big if big[s] == "WND"))
    put("q1312", "batteries_mw", sum(d.get("MWH", 0) for d in mw.values())); put("q1312", "all_mw", sum(sum(d.values()) for d in mw.values()))


def q1313():
    cap = {}; pv = {}
    for r in rows("eia_net_metering_state_annual"):
        a = r["entity"].split(":")
        if a[3] == "RES" and r["variable"] == "capacity" and flt(r["value"]) is not None:
            if a[2] == "all_technologies":
                cap[(a[1], r["ts_utc"][:4])] = float(r["value"])
            elif a[2] == "photovoltaic":
                pv[(a[1], r["ts_utc"][:4])] = float(r["value"])
    ys = [str(y) for y in range(2019, 2025)]
    counts("q1313", {k: v for k, v in cap.items() if k[0] in STATES51}, ys, 1000.0)
    for y in ys:
        put("q1313", f"us_{y}_mw", cap[("US", y)])
    put("q1313", "us_pv_share_2019", 100 * pv[("US", "2019")] / cap[("US", "2019")]); put("q1313", "pv_last_year", max(k[1] for k in pv))
    d = {k[0]: v for k, v in cap.items() if k[1] == "2024" and k[0] in STATES51}
    put("q1313", "most_2024", top(d)); put("q1313", "most_2024_mw", d[top(d)])


def q1314():
    p = {}
    for r in rows("eia_coal_production_annual"):
        a = r["entity"].split(":")
        if a[2] == "TOT" and a[3] == "ALL" and r["variable"] == "production" and flt(r["value"]) is not None:
            p[(a[1], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2001", "2024"):
        st = sorted(s for (s, yy) in p if yy == y and s in STATES51 and p[(s, y)] > 0)
        put("q1314", f"count_{y}", len(st)); put("q1314", f"list_{y}", " ".join(st))
    stopped = sorted(s for (s, yy) in p if yy == "2001" and s in STATES51 and p[(s, "2001")] > 0 and p.get((s, "2024"), 0) == 0)
    put("q1314", "stopped", " ".join(stopped))
    put("q1314", "us_2001", p[("US", "2001")]); put("q1314", "us_2024", p[("US", "2024")]); put("q1314", "us_change_pct", pct(p[("US", "2024")], p[("US", "2001")]))


# ---------------- BP4. Prices and the world at the year's end
def q1315():
    s = collections.defaultdict(list)
    for r in rows("iso_dam_hub_prices"):
        if flt(r["value"]) is None:
            continue
        ts = r["ts_utc"][:10]; t = datetime.datetime.fromisoformat(r["ts_utc"].replace("Z", "+00:00"))
        # the hour's own day in US Central time, the same day for every hub
        d = t.astimezone(ZoneInfo("America/Chicago"))
        if d.year == 2026 and d.month in (11, 12) and d.day <= 14:
            s[(r["entity"], d.month)].append(float(r["value"]))
    hubs = sorted({e for e, m in s if len(s[(e, 11)]) >= 12 * 24 and len(s[(e, 12)]) >= 12 * 24})
    put("q1315", "hub_list", " ".join(hubs))
    for m, k in ((11, "nov"), (12, "dec")):
        mean = {e: statistics.mean(s[(e, m)]) for e in hubs}
        over = sorted(e for e in hubs if mean[e] > 50)
        put("q1315", f"count_{k}", len(over)); put("q1315", f"list_{k}", " ".join(over)); put("q1315", f"dearest_{k}", top(mean)); put("q1315", f"dearest_{k}_usd", mean[top(mean)])
        put("q1315", f"cheapest_{k}", top(mean, False)); put("q1315", f"cheapest_{k}_usd", mean[top(mean, False)])
    put("q1315", "hubs", len(hubs))


def q1316():
    h = collections.Counter()
    for r in rows("scarcity_hours_by_grid"):
        if r["variable"] in ("rt_hour_ge_1000", "da_hour_ge_1000") and r["ts_utc"][5:7] <= "11" and r["ts_utc"][:4] in ("2024", "2025", "2026") and flt(r["value"]):
            h[(r["entity"], r["variable"], r["ts_utc"][:4])] += float(r["value"])
    for (e, v, y), n in sorted(h.items()):
        put("q1316", f"{e.split(':')[1]}_{v[:2]}_{y}", n)
    for e in ("iso:caiso", "iso:ercot"):
        for v in ("rt", "da"):
            for y in ("2024", "2025", "2026"):
                R2["q1316"].setdefault(f"{e.split(':')[1]}_{v}_{y}", 0.0)


def q1317():
    put("q1317", "variables", " ".join(sorted({r["variable"] for r in rows("owid_ember_electricity_annual")})))


def q1318():
    put("q1318", "variables", " ".join(sorted({r["variable"] for r in rows("eurostat_household_electricity_annual")})))


def _eumonth(vars_):
    v = collections.defaultdict(float); n = collections.Counter()
    for r in rows("eurostat_electricity_monthly"):
        if r["variable"] in vars_ and r["x_geo_code"] in EU27 and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "08" and flt(r["value"]) is not None:
            v[(r["x_geo_code"], r["ts_utc"][:4], r["variable"])] += float(r["value"]); n[(r["x_geo_code"], r["ts_utc"][:4], r["variable"])] += 1
    return v, n


def q1319():
    v, n = _eumonth(("net_production:RA300", "net_production:RA400"))
    for y in ("2019", "2026"):
        ok = sorted(g for g in EU27 if n[(g, y, "net_production:RA300")] == 8 and n[(g, y, "net_production:RA400")] == 8)
        sun = sorted(g for g in ok if v[(g, y, "net_production:RA400")] > v[(g, y, "net_production:RA300")])
        put("q1319", f"held_{y}", len(ok)); put("q1319", f"count_{y}", len(sun)); put("q1319", f"list_{y}", " ".join(sun))
        put("q1319", f"eu_solar_twh_{y}", sum(v[(g, y, "net_production:RA400")] for g in ok) / 1e6); put("q1319", f"eu_wind_twh_{y}", sum(v[(g, y, "net_production:RA300")] for g in ok) / 1e6)


def q1320():
    v, n = _eumonth(("flow:IMP", "flow:EXP"))
    for y in ("2019", "2026"):
        ok = sorted(g for g in EU27 if n[(g, y, "flow:IMP")] == 8 and n[(g, y, "flow:EXP")] == 8)
        imp = sorted(g for g in ok if v[(g, y, "flow:IMP")] > v[(g, y, "flow:EXP")])
        put("q1320", f"held_{y}", len(ok)); put("q1320", f"count_{y}", len(imp)); put("q1320", f"list_{y}", " ".join(imp))
        net = {g: (v[(g, y, "flow:IMP")] - v[(g, y, "flow:EXP")]) / 1e6 for g in ok}
        put("q1320", f"most_net_importer_{y}", top(net)); put("q1320", f"most_net_importer_{y}_twh", net[top(net)])
        put("q1320", f"most_net_exporter_{y}", top(net, False)); put("q1320", f"most_net_exporter_{y}_twh", net[top(net, False)])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1301, 1321)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBP.json")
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
    open(os.path.join(HERE, "count_check_bp.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
