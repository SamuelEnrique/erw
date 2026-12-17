"""Chain 920, Part BN, route 2: the headline figures of q1261 to q1280 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBN.json).

Written from questions_bn.md and the tables' shapes (runs/c920/explore_bn1.out to explore_bn4.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1261: EIA-861M, each utility's residential revenue over residential sales, January to July 2019 and 2026, summed over its
  states (cents a kWh); the utilities with a million residential customers or more in July 2026 and all seven months both years.
- q1262: EIA-861 net metering, residential photovoltaic installations by state, 2024 and 2025 (EIA counts installations from 2021,
  customers before); energy sold back and installations paired with a battery beside.
- q1263: EIA's residential natural gas price by state (dollars per thousand cubic feet), the mean of January to July 2019 and 2026,
  the states with all seven months both years (EIA withholds some states' months).
- q1264: the Census Bureau's building permits, new housing units of every building size summed, by state, 2019 and 2025.
- q1265: EIA-861 reliability, IEEE SAIDI with major event days (minutes a customer a year), 2015 and 2025, each utility's state
  report with a million customers or more in 2025.
- q1266: EIA's weekly retail prices, diesel less regular gasoline, the weeks of 7 December 2026 and 9 December 2019 (ISO week 50),
  the regions EIA gives both fuels for.
- q1267: AFDC, DC fast charging ports by state at the end of 2024 and 2025.
- q1268: AFDC, battery-electric vehicles registered, the US row, 2020 and 2025; the fastest growth among states with 1,000 or more
  in 2020.
- q1269: EIA's weekly total motor gasoline stocks (thousand barrels), ISO week 49 of every year held (4 December 2026).
- q1270: AFDC station counts, the US row, the stations of each fuel but electricity, 2015 and 2025.
- q1271: EIA-923 fuel receipts of 2025, natural gas, cost weighted by MMBtu over the receipts with a cost (EIA withholds the cost
  of non-regulated plants), by the plant's state.
- q1272: USEER 2026, the national rows, each technology's total (sector and subsector, "other" left out), 2024 and 2025.
- q1273: EIA-860's wind table holds hub height, not blade or rotor size: refused by name; hub height of 2010 and 2025 beside.
- q1274: the US Large-Scale Solar Photovoltaic Database, AC capacity by project year, 2015 and 2025.
- q1275: DESNZ (DUKES 5.10), the load factor of nuclear stations, 2015 and 2025; combined-cycle gas beside.
- q1276: Statistics Denmark, wind power over electricity production and over total supply, 2005 and 2025.
- q1277: Kazakhstan's balance, output and its renewable rows (hydro, wind, solar, biogas), 2022 and 2025; the rest is output less
  them (the plant classes changed between 2024 and 2025, so they are not compared).
- q1278: the IMF's price of Australian coal (USD a tonne), November 2019, 2025 and 2026.
- q1279: ANEEL's register, solar plants (UFV) in operation, operating capacity by main state.
- q1280: the CER's gas pipelines, each one's key point and direction with the most throughput in January to June 2026 (cubic
  metres a day, the mean of the days), against the same key point in January to June 2019.
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bn_cache.json"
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


def flt(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def top(d, high=True):
    return sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))[0]


def order(d, high=True):
    return sorted(d, key=lambda k: (-d[k], k) if high else (d[k], k))


# ---------------- BN1. The home and the bill
def q1261():
    rev = collections.defaultdict(float); sal = collections.defaultdict(float); cus = collections.defaultdict(float); nm = {}; ms = collections.defaultdict(set)
    for r in rows("eia861m_utility_sales_monthly"):
        y = r["ts_utc"][:4]; m = r["ts_utc"][5:7]; u = r["x_utility_number"]
        if "2017" <= y <= "2026" and m <= "07" and r["variable"] in ("residential_revenue", "residential_sales"):
            v = flt(r["value"])
            if v is None:
                continue
            (rev if r["variable"] == "residential_revenue" else sal)[(u, y)] += v; ms[(u, y)].add(m)
            (rev if r["variable"] == "residential_revenue" else sal)[("ALL", y)] += v
        if r["ts_utc"][:7] == "2026-07" and r["variable"] == "residential_customers" and flt(r["value"]) is not None:
            cus[u] += float(r["value"]); nm[u] = r["node"]
    big = [u for u in cus if cus[u] >= 1e6 and len(ms[(u, "2026")]) == 7 and len(ms[(u, "2019")]) == 7 and sal[(u, "2026")] > 0 and sal[(u, "2019")] > 0]
    p26 = {u: rev[(u, "2026")] / sal[(u, "2026")] / 10 for u in big}; p19 = {u: rev[(u, "2019")] / sal[(u, "2019")] / 10 for u in big}
    o = order(p26)
    put("q1261", "utilities", len(big))
    for i, u in enumerate(o[:3]):
        put("q1261", f"rank{i + 1}", u); put("q1261", f"rank{i + 1}_name", nm[u]); put("q1261", f"rank{i + 1}_cents_2026", p26[u]); put("q1261", f"rank{i + 1}_cents_2019", p19[u])
        put("q1261", f"rank{i + 1}_change_pct", pct(p26[u], p19[u])); put("q1261", f"rank{i + 1}_homes_2026_07", cus[u])
    put("q1261", "lowest", o[-1]); put("q1261", "lowest_name", nm[o[-1]]); put("q1261", "lowest_cents_2026", p26[o[-1]])
    for y in range(2017, 2027):
        y = str(y)
        put("q1261", f"us_cents_{y}", rev[("ALL", y)] / sal[("ALL", y)] / 10)
        for i, u in enumerate(o[:2]):
            put("q1261", f"rank{i + 1}_cents_{y}", rev[(u, y)] / sal[(u, y)] / 10)
            put("q1261", f"rank{i + 1}_times_us_{y}", R2["q1261"][f"rank{i + 1}_cents_{y}"] / R2["q1261"][f"us_cents_{y}"])
    g = {u: pct(p26[u], p19[u]) for u in big}
    put("q1261", "most_risen", top(g)); put("q1261", "most_risen_name", nm[top(g)]); put("q1261", "most_risen_pct", g[top(g)])


def q1262():
    c = collections.defaultdict(float)
    V = ("photovoltaic_installations_residential", "photovoltaic_energy_sold_back_mwh_residential", "battery_pv_paired_installations_residential")
    for r in rows("eia861_net_metering"):
        if r["variable"] in V and r["ts_utc"][:4] in ("2024", "2025") and flt(r["value"]) is not None:
            c[(r["variable"], r["x_state"], r["ts_utc"][:4])] += float(r["value"])
    st = {s_ for v_, s_, _ in c if v_ == V[0]}
    pv = lambda s_, y: c[(V[0], s_, y)]
    add = {s_: pv(s_, "2025") - pv(s_, "2024") for s_ in st}
    o = order(add)
    for i, s_ in enumerate(o[:3]):
        put("q1262", f"rank{i + 1}", s_); put("q1262", f"rank{i + 1}_added", add[s_]); put("q1262", f"rank{i + 1}_2025", pv(s_, "2025")); put("q1262", f"rank{i + 1}_2024", pv(s_, "2024"))
    for y in ("2024", "2025"):
        put("q1262", f"us_{y}", sum(pv(s_, y) for s_ in st))
        put("q1262", f"us_sold_back_mwh_{y}", sum(c[(V[1], s_, y)] for s_ in st)); put("q1262", f"us_with_battery_{y}", sum(c[(V[2], s_, y)] for s_ in st))
        put("q1262", f"ca_sold_back_mwh_{y}", c[(V[1], "CA", y)]); put("q1262", f"ca_{y}", pv("CA", y))
    put("q1262", "states", len(st)); put("q1262", "us_added", R2["q1262"]["us_2025"] - R2["q1262"]["us_2024"]); put("q1262", "states_fell", sum(1 for s_ in st if add[s_] < 0))
    put("q1262", "most_homes_2025", top({s_: pv(s_, "2025") for s_ in st}))
    V4 = ("photovoltaic_installations_residential", "photovoltaic_capacity_mw_residential")
    e = collections.defaultdict(float); cst = set()
    for r in rows("eia861_net_metering"):
        if r["variable"] in V4 and "2021" <= r["ts_utc"][:4] <= "2025" and flt(r["value"]) is not None:
            e[(r["variable"], r["x_state"], r["ts_utc"][:4])] += float(r["value"])
            if r["variable"] == V4[1] and r["ts_utc"][:4] in ("2024", "2025"):
                cst.add(r["x_state"])
    for x in ("CA", "PR", "FL"):
        for y in range(2021, 2026):
            put("q1262", f"installations_{x}_{y}", e[(V4[0], x, str(y))])
            if y > 2021:
                put("q1262", f"added_{x}_{y}", e[(V4[0], x, str(y))] - e[(V4[0], x, str(y - 1))])
    ma = {x: e[(V4[1], x, "2025")] - e[(V4[1], x, "2024")] for x in cst}; om = order(ma)
    for i, x in enumerate(om[:3]):
        put("q1262", f"mw_rank{i + 1}", x); put("q1262", f"mw_rank{i + 1}_added", ma[x])
    put("q1262", "pr_mw_rank", om.index("PR") + 1); put("q1262", "pr_mw_2024", e[(V4[1], "PR", "2024")]); put("q1262", "pr_mw_2025", e[(V4[1], "PR", "2025")])


def q1263():
    p = collections.defaultdict(dict); nm = {}
    for r in rows("eia_gas_prices_state_monthly"):
        if r["variable"] == "price_residential" and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "07" and flt(r["value"]) is not None:
            a = r["entity"].split(":")[2]; p[(a, r["ts_utc"][:4])][r["ts_utc"][5:7]] = float(r["value"]); nm[a] = r["node"].split(" Price of")[0]
    full = [a for a in nm if a != "NUS" and len(p[(a, "2026")]) == 7 and len(p[(a, "2019")]) == 7]
    m26 = {a: statistics.mean(p[(a, "2026")].values()) for a in full}; m19 = {a: statistics.mean(p[(a, "2019")].values()) for a in full}
    o = order(m26)
    for i, a in enumerate(o[:3]):
        put("q1263", f"rank{i + 1}", nm[a]); put("q1263", f"rank{i + 1}_2026", m26[a]); put("q1263", f"rank{i + 1}_2019", m19[a]); put("q1263", f"rank{i + 1}_change_pct", pct(m26[a], m19[a]))
    put("q1263", "lowest", nm[o[-1]]); put("q1263", "lowest_2026", m26[o[-1]]); put("q1263", "states", len(full))
    us26 = statistics.mean(p[("NUS", "2026")].values()); us19 = statistics.mean(p[("NUS", "2019")].values())
    put("q1263", "us_2026", us26); put("q1263", "us_2019", us19); put("q1263", "us_change_pct", pct(us26, us19))


def q1264():
    u = collections.defaultdict(float)
    for r in rows("census_bps_state_annual"):
        if r["variable"].startswith("units_") and r["ts_utc"][:4] in ("2019", "2025"):
            u[(r["node"], r["ts_utc"][:4])] += float(r["value"])
    st = {s for s, _ in u}
    ch = {s: u[(s, "2025")] - u[(s, "2019")] for s in st}
    o = order(ch)
    for i, s in enumerate(o[:3]):
        put("q1264", f"more{i + 1}", s); put("q1264", f"more{i + 1}_units", ch[s]); put("q1264", f"more{i + 1}_2025", u[(s, "2025")]); put("q1264", f"more{i + 1}_2019", u[(s, "2019")])
    for i, s in enumerate(o[::-1][:3]):
        put("q1264", f"fewer{i + 1}", s); put("q1264", f"fewer{i + 1}_units", ch[s]); put("q1264", f"fewer{i + 1}_2025", u[(s, "2025")]); put("q1264", f"fewer{i + 1}_2019", u[(s, "2019")])
    put("q1264", "us_2019", sum(u[(s, "2019")] for s in st)); put("q1264", "us_2025", sum(u[(s, "2025")] for s in st)); put("q1264", "areas", len(st))
    put("q1264", "areas_fewer", sum(1 for s in st if ch[s] < 0))


def q1265():
    v = collections.defaultdict(dict); nm = {}
    for r in rows("eia861_utility_reliability"):
        y = r["ts_utc"][:4]
        if y in ("2015", "2025") and r["variable"] in ("ieee_saidi_with_med", "ieee_customers") and flt(r["value"]) is not None:
            v[r["entity"]][(r["variable"], y)] = float(r["value"]); nm[r["entity"]] = r["node"]
    big = [e for e, d in v.items() if d.get(("ieee_customers", "2025"), 0) >= 1e6 and ("ieee_saidi_with_med", "2015") in d and ("ieee_saidi_with_med", "2025") in d]
    ch = {e: v[e][("ieee_saidi_with_med", "2025")] - v[e][("ieee_saidi_with_med", "2015")] for e in big}
    o = order(ch)
    for i, e in enumerate(o[:3]):
        put("q1265", f"rank{i + 1}", e); put("q1265", f"rank{i + 1}_name", nm[e]); put("q1265", f"rank{i + 1}_min_2015", v[e][("ieee_saidi_with_med", "2015")])
        put("q1265", f"rank{i + 1}_min_2025", v[e][("ieee_saidi_with_med", "2025")]); put("q1265", f"rank{i + 1}_customers_2025", v[e][("ieee_customers", "2025")])
    put("q1265", "utilities", len(big)); put("q1265", "rose", sum(1 for e in big if ch[e] > 0)); put("q1265", "fell_most", o[-1]); put("q1265", "fell_most_min", ch[o[-1]])


# ---------------- BN2. The drive and the holidays
RG = {"NUS": "U.S.", "R1X": "New England", "R1Y": "Central Atlantic", "R1Z": "Lower Atlantic", "R20": "Midwest", "R30": "Gulf Coast", "R40": "Rocky Mountain", "R50": "West Coast", "SCA": "California"}


def q1266():
    p = {}
    for r in rows("eia_regional_retail_fuel_prices"):
        if r["ts_utc"][:10] in ("2019-12-09", "2026-12-07"):
            k = r["entity"].split(":")[1].split("_"); p[(k[3], k[1], r["ts_utc"][:4])] = float(r["value"])
    gap = {(a, y): p[(a, "EPD2D", y)] - p[(a, "EPMR", y)] for a in RG for y in ("2019", "2026")}
    for a in RG:
        for y in ("2019", "2026"):
            put("q1266", f"gap_{a}_{y}", gap[(a, y)]); put("q1266", f"diesel_{a}_{y}", p[(a, "EPD2D", y)]); put("q1266", f"gasoline_{a}_{y}", p[(a, "EPMR", y)])
    g26 = {a: gap[(a, "2026")] for a in RG if a != "NUS"}
    put("q1266", "widest_2026", top(g26)); put("q1266", "narrowest_2026", top(g26, False))
    put("q1266", "regions_wider", sum(1 for a in g26 if gap[(a, "2026")] > gap[(a, "2019")]))


def q1267():
    v = {}
    for r in rows("afdc_ev_charging_state_annual"):
        if r["variable"] in ("ev_dcfast_ports", "ev_ports") and r["ts_utc"][:4] in ("2024", "2025"):
            v[(r["entity"].split(":")[1], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    st = {s for s, _, _ in v}
    add = {s: v[(s, "ev_dcfast_ports", "2025")] - v[(s, "ev_dcfast_ports", "2024")] for s in st}
    o = order(add)
    for i, s in enumerate(o[:3]):
        put("q1267", f"rank{i + 1}", s); put("q1267", f"rank{i + 1}_added", add[s]); put("q1267", f"rank{i + 1}_2025", v[(s, "ev_dcfast_ports", "2025")])
    for y in ("2024", "2025"):
        put("q1267", f"us_dcfast_{y}", sum(v[(s, "ev_dcfast_ports", y)] for s in st)); put("q1267", f"us_ports_{y}", sum(v[(s, "ev_ports", y)] for s in st))
    put("q1267", "areas", len(st)); put("q1267", "rank1_share_added", 100 * add[o[0]] / sum(add.values()))


def q1268():
    v = {}
    for r in rows("afdc_vehicle_registrations_annual"):
        if r["variable"] in ("registrations_ev", "registrations_phev", "registrations_gasoline") and r["ts_utc"][:4] in ("2020", "2025"):
            v[(r["entity"].split(":")[1], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for k in ("ev", "phev", "gasoline"):
        for y in ("2020", "2025"):
            put("q1268", f"us_{k}_{y}", v[("US", f"registrations_{k}", y)])
    put("q1268", "us_ev_change_pct", pct(v[("US", "registrations_ev", "2025")], v[("US", "registrations_ev", "2020")]))
    st = {s for s, _, _ in v if s != "US"}
    g = {s: pct(v[(s, "registrations_ev", "2025")], v[(s, "registrations_ev", "2020")]) for s in st if v[(s, "registrations_ev", "2020")] >= 1000}
    o = order(g)
    for i, s in enumerate(o[:3]):
        put("q1268", f"fastest{i + 1}", s); put("q1268", f"fastest{i + 1}_pct", g[s]); put("q1268", f"fastest{i + 1}_2020", v[(s, "registrations_ev", "2020")]); put("q1268", f"fastest{i + 1}_2025", v[(s, "registrations_ev", "2025")])
    put("q1268", "states_1000", len(g))
    add = {s: v[(s, "registrations_ev", "2025")] - v[(s, "registrations_ev", "2020")] for s in st}
    put("q1268", "most_added", top(add)); put("q1268", "most_added_n", add[top(add)])


def q1269():
    s = {}
    for r in rows("eia_petroleum_stocks_weekly"):
        if r["entity"] == "eia:WGTSTUS1":
            d = datetime.date.fromisoformat(r["ts_utc"][:10])
            if d.isocalendar()[1] == 49:
                s[str(d.year)] = (r["ts_utc"][:10], float(r["value"]))
    v = {y: x[1] for y, x in s.items()}
    put("q1269", "date_2026", s["2026"][0]); put("q1269", "kbbl_2026", v["2026"]); put("q1269", "years", len(v)); put("q1269", "first_year", min(v))
    o = order(v)
    put("q1269", "rank_2026_high", o.index("2026") + 1); put("q1269", "most_year", o[0]); put("q1269", "most_kbbl", v[o[0]]); put("q1269", "least_year", o[-1]); put("q1269", "least_kbbl", v[o[-1]])
    for y in ("2019", "2025"):
        put("q1269", f"kbbl_{y}", v[y])
    put("q1269", "mean_2016_2025", statistics.mean(v[str(y)] for y in range(2016, 2026)))


FUELS = ("biodiesel", "cng", "e85", "hydrogen", "lng", "propane", "renewable_diesel")


def q1270():
    v = {}
    for r in rows("afdc_station_counts_annual"):
        if r["entity"] == "afdc_st:US" and r["ts_utc"][:4] in ("2015", "2025") and r["variable"].startswith("stations_"):
            v[(r["variable"][9:], r["ts_utc"][:4])] = float(r["value"])
    for f_ in FUELS:
        for y in ("2015", "2025"):
            put("q1270", f"{f_}_{y}", v.get((f_, y), -1))
    t = {y: sum(v.get((f_, y), 0) for f_ in FUELS) for y in ("2015", "2025")}
    put("q1270", "nonelectric_2015", t["2015"]); put("q1270", "nonelectric_2025", t["2025"]); put("q1270", "nonelectric_change_pct", pct(t["2025"], t["2015"]))
    g = {f_: v[(f_, "2025")] - v[(f_, "2015")] for f_ in FUELS if (f_, "2015") in v and (f_, "2025") in v}
    put("q1270", "most_grown", top(g)); put("q1270", "most_grown_n", g[top(g)]); put("q1270", "most_fallen", top(g, False)); put("q1270", "most_fallen_n", g[top(g, False)])
    put("q1270", "stations_total_2025", v[("total", "2025")]); put("q1270", "stations_total_2015", v[("total", "2015")])


# ---------------- BN3. Plants, power and work
def q1271():
    c = collections.defaultdict(float); e = collections.defaultdict(float); w = collections.defaultdict(float)
    for r in rows("eia923_fuel_receipts"):
        if r["x_fuel_group"] == "Natural Gas":
            mm = float(r["x_quantity"]) * float(r["x_average_heat_content"]); s = r["x_plant_state"]
            fc = flt(r["x_fuel_cost"])
            if fc is None:
                w[s] += mm
            else:
                c[s] += fc * mm; e[s] += mm
    pr = {s: c[s] / e[s] / 100 for s in e if e[s] > 0}
    o = order(pr)
    for i, s in enumerate(o[:3]):
        put("q1271", f"high{i + 1}", s); put("q1271", f"high{i + 1}_usd", pr[s]); put("q1271", f"high{i + 1}_mmbtu", e[s])
    for i, s in enumerate(o[::-1][:3]):
        put("q1271", f"low{i + 1}", s); put("q1271", f"low{i + 1}_usd", pr[s]); put("q1271", f"low{i + 1}_mmbtu", e[s])
    put("q1271", "us_usd", sum(c.values()) / sum(e.values()) / 100); put("q1271", "states", len(pr))
    put("q1271", "withheld_share", 100 * sum(w.values()) / (sum(w.values()) + sum(e.values())))


def q1272():
    v = {}
    for r in rows("doe_useer_employment"):
        if r["geo"] == "US" and r["x_industry"] == "total":
            v[(r["x_sector"], r["x_subsector"], r["ts_utc"][:4])] = float(r["value"])
    subs = {(a, b) for a, b, _ in v if b not in ("total", "other")}
    g = {k: v[k + ("2025",)] - v[k + ("2024",)] for k in subs if k + ("2024",) in v and k + ("2025",) in v}
    o = order(g)
    for i, k in enumerate(o[:3]):
        put("q1272", f"rank{i + 1}", ":".join(k)); put("q1272", f"rank{i + 1}_added", g[k]); put("q1272", f"rank{i + 1}_2025", v[k + ("2025",)]); put("q1272", f"rank{i + 1}_2024", v[k + ("2024",)])
    put("q1272", "lost_most", ":".join(o[-1])); put("q1272", "lost_most_n", g[o[-1]])
    sec = {a for a, b, _ in v if b == "total"}
    for a in sorted(sec):
        put("q1272", f"sector_{a}_2024", v[(a, "total", "2024")]); put("q1272", f"sector_{a}_2025", v[(a, "total", "2025")])
    put("q1272", "subsectors", len(g))


def q1273():
    h = collections.defaultdict(list)
    cols = None
    for r in rows("eia860_wind_generators"):
        cols = cols or list(r)
        if r["x_operating_year"][:4] in ("2010", "2025") and flt(r["x_turbine_hub_height_feet"]):
            h[r["x_operating_year"][:4]].append(float(r["x_turbine_hub_height_feet"]))
    put("q1273", "blade_or_rotor_held", any("rotor" in c or "blade" in c for c in cols))
    for y in ("2010", "2025"):
        put("q1273", f"hub_mean_ft_{y}", statistics.mean(h[y])); put("q1273", f"generators_{y}", len(h[y]))


def q1274():
    v = collections.defaultdict(list)
    for r in rows("uspvdb_solar_facilities"):
        if r["project_year"] in ("2015", "2025") and flt(r["capacity_ac_mw"]) is not None:
            v[r["project_year"]].append(float(r["capacity_ac_mw"]))
    for y in ("2015", "2025"):
        put("q1274", f"mean_mw_{y}", statistics.mean(v[y])); put("q1274", f"median_mw_{y}", statistics.median(v[y])); put("q1274", f"facilities_{y}", len(v[y])); put("q1274", f"total_mw_{y}", sum(v[y]))
    put("q1274", "mean_ratio", R2["q1274"]["mean_mw_2025"] / R2["q1274"]["mean_mw_2015"])


def q1275():
    v = {}
    for r in rows("desnz_uk_plant_loads_annual"):
        if r["variable"] == "load_factor" and r["entity"] in ("desnz_pl:nuclear", "desnz_pl:ccgt"):
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    nu = {y: x for (k, y), x in v.items() if k == "nuclear"}
    for y in ("2015", "2024", "2025"):
        put("q1275", f"nuclear_{y}", nu[y]); put("q1275", f"ccgt_{y}", v[("ccgt", y)])
    put("q1275", "nuclear_best_year", top(nu)); put("q1275", "nuclear_best", nu[top(nu)]); put("q1275", "nuclear_least_year", top(nu, False)); put("q1275", "nuclear_least", nu[top(nu, False)])
    put("q1275", "nuclear_first_year", min(nu))


# ---------------- BN4. Abroad
def q1276():
    v = {}
    for r in rows("dst_dk_electricity_supply_annual"):
        if r["ts_utc"][:4] in ("2005", "2025"):
            v[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    for y in ("2005", "2025"):
        put("q1276", f"wind_{y}", v[("wind_power_supply", y)]); put("q1276", f"production_{y}", v[("electricity_production", y)]); put("q1276", f"supply_{y}", v[("electricity_total_supply", y)])
        put("q1276", f"wind_share_production_{y}", 100 * v[("wind_power_supply", y)] / v[("electricity_production", y)])
        put("q1276", f"wind_share_supply_{y}", 100 * v[("wind_power_supply", y)] / v[("electricity_total_supply", y)])
        put("q1276", f"solar_{y}", v.get(("solar_power_supply", y), 0.0))


def q1277():
    v = {}
    for r in rows("stat_kz_kazakhstan_electricity_annual"):
        if r["variable"] == "generation" and r["ts_utc"][:4] in ("2022", "2025"):
            v[(r["entity"].split(":")[2], r["ts_utc"][:4])] = float(r["value"])
    ren = ("hydro", "wind", "solar", "biogas")
    for k in ("output",) + ren:
        for y in ("2022", "2025"):
            put("q1277", f"{k}_{y}", v[(k, y)])
        put("q1277", f"{k}_change", v[(k, "2025")] - v[(k, "2022")])
    oth = {y: v[("output", y)] - sum(v[(k, y)] for k in ren) for y in ("2022", "2025")}
    put("q1277", "other_2022", oth["2022"]); put("q1277", "other_2025", oth["2025"]); put("q1277", "other_change", oth["2025"] - oth["2022"])
    put("q1277", "output_change_pct", pct(v[("output", "2025")], v[("output", "2022")]))
    put("q1277", "classes_sum_output_2022", v[("chpp_main", "2022")] + v[("chpp_secondary", "2022")] + v[("tpp_main", "2022")] + v[("tpp_secondary", "2022")])


def q1278():
    p = {}
    for r in rows("imf_commodity_prices"):
        if r["entity"] == "imf:PCPS:PCOALAU":
            p[r["ts_utc"][:7]] = float(r["value"])
    for m in ("2019-11", "2025-11", "2026-11"):
        put("q1278", f"usd_t_{m}", p[m])
    put("q1278", "change_vs_2019_pct", pct(p["2026-11"], p["2019-11"])); put("q1278", "change_vs_2025_pct", pct(p["2026-11"], p["2025-11"]))
    put("q1278", "max_month", top(p)); put("q1278", "max_usd_t", p[top(p)]); put("q1278", "min_month", top(p, False)); put("q1278", "min_usd_t", p[top(p, False)])


def q1279():
    c = collections.defaultdict(float); n = collections.Counter()
    for r in rows("aneel_siga_plants"):
        if r["x_generation_type"] == "UFV" and r["status"] == "operating" and flt(r["x_capacity_operating_mw"]):
            c[r["geo"]] += float(r["x_capacity_operating_mw"]); n[r["geo"]] += 1
    o = order(c); tot = sum(c.values())
    for i, s in enumerate(o[:3]):
        put("q1279", f"rank{i + 1}", s); put("q1279", f"rank{i + 1}_mw", c[s]); put("q1279", f"rank{i + 1}_share", 100 * c[s] / tot); put("q1279", f"rank{i + 1}_plants", n[s])
    put("q1279", "brazil_solar_mw", tot); put("q1279", "brazil_solar_plants", sum(n.values())); put("q1279", "states", len(c))


def q1280():
    s = collections.defaultdict(float); n = collections.Counter()
    gas = ("transcanada_tc_canadian_mainline_pipeline", "westcoast_or_bc_pipeline_system", "foothills_system", "maritimes_northeast_pipeline_m_np_system", "alliance_pipeline")
    for r in rows("cer_pipeline_throughput"):
        p = r["entity"].split(":")
        if r["variable"] == "throughput" and p[1] in gas and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "06":
            s[(r["entity"], r["ts_utc"][:4])] += float(r["value"]); n[(r["entity"], r["ts_utc"][:4])] += 1
    m = {k: s[k] / n[k] for k in s}
    best = {}
    for (e, y), x in m.items():
        p = e.split(":")[1]
        if y == "2026" and (p not in best or x > m[(best[p], "2026")]):
            best[p] = e
    o = sorted(best, key=lambda p: -m[(best[p], "2026")])
    for i, p in enumerate(o):
        e = best[p]
        put("q1280", f"rank{i + 1}", e); put("q1280", f"rank{i + 1}_m3d_2026", m[(e, "2026")]); put("q1280", f"rank{i + 1}_m3d_2019", m.get((e, "2019"), -1))
        put("q1280", f"rank{i + 1}_days_2026", n[(e, "2026")])
    put("q1280", "pipelines", len(o))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1261, 1281)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBN.json")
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
    open(os.path.join(HERE, "count_check_bn.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
