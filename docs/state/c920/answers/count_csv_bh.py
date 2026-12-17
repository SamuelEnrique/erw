"""Chain 920, Part BH, route 2: the headline figures of q1141 to q1160 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBH.json).

Written from questions_bh.md and the tables' shapes (runs/c920/explore_bh1.out to explore_bh6.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1141: EIA's residential prices, the week of 19 October 2026; states only (geo US-xx), heating oil and propane apart.
- q1142: NVE's filling of all Norway (nve:no:no) by ISO week; each year's highest to the newest week of 2026 held (week 42).
- q1143: NCEI's billion-dollar disasters typed winter storm or freeze; costs adjusted for prices (CPI), by the month they began.
- q1144: EIA's US total consumption; the table holds no sector, so homes against power plants are refused by name.
- q1145: SOI's national row; 2023 the credit split in two; 2015 to 2022 the one residential energy credit.
- q1146: Eurostat counts recharging points, not power; points added = 2025 less 2024 where both are held.
- q1147: EIA's purchases by US or foreign origin; the countries of origin are not held, so they are refused by name.
- q1148: the table holds rigs only, not wells: refused by name.
- q1149: EPA's batch volume (gallons; natural gas in ethanol-equivalent gallons), every category whose name holds Natural Gas.
- q1150: LBNL's PPAs executed from 1 January 2023; wind in 2025 dollars, solar in 2024 dollars, as LBNL gives them.
- q1151: Atlantic storms 2000 to 2025; days from the first to the last fix at tropical or subtropical storm strength or more.
- q1152: BSEE's incidents (the table holds 2018 and 2020 to 2024); per day uses each month's days over the years held.
- q1153: the NRC's findings issued 2015 to 2024, by site; more serious than green: white, yellow, red or greater than green.
- q1154: grid_all_alerts in December, January and February; days counted once a source; DOE OE-417 events by NERC region.
- q1155: the ERW's demand growth table, average demand 2019 against 2025, the seven grid operators and the lower 48.
- q1156 to q1160: the annual rows as published; Eurostat's zeros are named, not counted as use.
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bh_cache.json"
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


# ---------------- BH1. Winter at home
def q1141():
    W = "2026-10-19"
    st = collections.defaultdict(dict); us = {}
    for r in rows("eia_heating_fuel_prices_weekly"):
        if r["variable"] != "residential_price" or r["ts_utc"][:10] not in (W, "2025-10-20"):
            continue
        fuel = "oil" if "Heating Oil" in r["node"] else "propane" if "Propane" in r["node"] else None
        if fuel is None:
            continue
        if r["geo"].startswith("US-") and r["ts_utc"][:10] == W:
            st[fuel][r["geo"][3:]] = float(r["value"])
        if r["node"].startswith("U.S."):
            us[(fuel, r["ts_utc"][:4])] = float(r["value"])
    for fuel in ("oil", "propane"):
        d = st[fuel]
        hi, lo = top(d), top(d, False)
        put("q1141", f"{fuel}_states", len(d)); put("q1141", f"{fuel}_max_state", hi); put("q1141", f"{fuel}_max", d[hi])
        put("q1141", f"{fuel}_min_state", lo); put("q1141", f"{fuel}_min", d[lo]); put("q1141", f"{fuel}_gap", d[hi] - d[lo])
        put("q1141", f"{fuel}_ratio", d[hi] / d[lo]); put("q1141", f"{fuel}_us_2026", us[(fuel, "2026")])
        if (fuel, "2025") in us:
            put("q1141", f"{fuel}_us_2025", us[(fuel, "2025")])
        for s in d:
            put("q1141", f"{fuel}_{s}", d[s])
    hist = {}
    for r in rows("eia_heating_fuel_prices_weekly"):
        if r["node"].startswith("U.S. Weekly No. 2 Heating Oil Residential"):
            hist[r["ts_utc"][:10]] = float(r["value"])
    o = sorted(hist, key=lambda k: (-hist[k], k))
    put("q1141", "oil_us_weeks", len(hist)); put("q1141", "oil_us_first_week", min(hist)); put("q1141", "oil_us_rank_2026_10_19", o.index("2026-10-19") + 1)
    prev = [k for k in o if k < "2026-01-01"][0]
    put("q1141", "oil_us_most_before_2026_week", prev); put("q1141", "oil_us_most_before_2026", hist[prev])
    put("q1141", "oil_us_change_pct", pct(hist["2026-10-19"], hist["2025-10-20"]))
    for k in sorted(hist):
        put("q1141", f"oil_us_w_{k}", hist[k])
    oct3 = {k[:4]: k for k in sorted(hist) if k[5:7] == "10" and 16 <= int(k[8:]) <= 22}
    for y in sorted(oct3):
        put("q1141", f"oil_us_oct3_{y}", hist[oct3[y]]); put("q1141", f"oil_us_oct3_week_{y}", oct3[y])
    put("q1141", "oil_us_oct3_years", len(oct3))
    wh = {}
    for r in rows("eia_heating_fuel_prices_weekly"):
        if r["node"].startswith("U.S. No. 2 Heating Oil Wholesale"):
            wh[r["ts_utc"][:10]] = float(r["value"])
    put("q1141", "oil_wholesale_us_2026", wh["2026-10-19"]); put("q1141", "oil_wholesale_us_2025", wh["2025-10-20"])
    put("q1141", "oil_wholesale_change_pct", pct(wh["2026-10-19"], wh["2025-10-20"]))


def q1142():
    f = collections.defaultdict(dict)
    for r in rows("nve_norway_reservoirs_weekly"):
        if r["entity"] == "nve:no:no" and r["variable"] == "filling_share":
            y, w = r["x_iso_week"][:4], int(r["x_iso_week"][6:])
            f[y][w] = float(r["value"])
    last = max(f["2026"])
    put("q1142", "last_week_2026", last); put("q1142", "years", len(f))
    peakw = collections.Counter(); upto = {}; atw = {}
    for y in sorted(f):
        if y < "2026":
            w = max(sorted(f[y]), key=lambda k: f[y][k])
            peakw[w] += 1
            put("q1142", f"peak_{y}", f[y][w]); put("q1142", f"peak_week_{y}", w)
        upto[y] = max(v for k, v in f[y].items() if k <= last)
        if last in f[y]:
            atw[y] = f[y][last]
    put("q1142", "usual_peak_week", top(peakw)); put("q1142", "usual_peak_week_years", peakw[top(peakw)])
    ws = sorted(w for w, n in peakw.items() for _ in range(n)); put("q1142", "median_peak_week", ws[len(ws) // 2])
    put("q1142", "max_2026_to_last", upto["2026"]); put("q1142", "max_week_2026", max(sorted(f["2026"]), key=lambda k: f["2026"][k]))
    put("q1142", "rank_low_max_to_last_2026", sorted(upto, key=lambda y: (upto[y], y)).index("2026") + 1)
    put("q1142", "lowest_max_to_last_year", top(upto, False))
    put("q1142", "second_lowest_max_to_last_year", sorted(upto, key=lambda y: (upto[y], y))[1])
    put("q1142", "second_lowest_max_to_last", upto[sorted(upto, key=lambda y: (upto[y], y))[1]])
    put("q1142", "at_last_week_2026", atw["2026"]); put("q1142", "rank_low_at_last_week_2026", sorted(atw, key=lambda y: (atw[y], y)).index("2026") + 1)
    put("q1142", "median_at_last_week_1995_2025", statistics.median(v for y, v in atw.items() if y < "2026"))
    put("q1142", "years_at_last_week", len(atw))
    put("q1142", "at_last_week_2025", atw["2025"])
    for y in ("2025", "2026"):
        for w in sorted(f[y]):
            put("q1142", f"fill_{y}_w{w:02d}", f[y][w])
    for w in range(1, 53):
        v = [f[y][w] for y in f if "1995" <= y <= "2025" and w in f[y]]
        put("q1142", f"median_w{w:02d}", statistics.median(v)); put("q1142", f"median_w{w:02d}_years", len(v))
        put("q1142", f"min_w{w:02d}", min(v)); put("q1142", f"max_w{w:02d}", max(v))
    for y in sorted(upto):
        put("q1142", f"max_to_last_{y}", upto[y])
    rf = {y: max(v for w, v in f[y].items() if 14 <= w <= last) for y in f}
    o = sorted(rf, key=lambda y: (rf[y], y))
    for y in o:
        put("q1142", f"refill_max_{y}", rf[y])
    put("q1142", "refill_rank_low_2026", o.index("2026") + 1); put("q1142", "refill_lowest_year", o[0]); put("q1142", "refill_second_lowest_year", o[1])
    put("q1142", "refill_median_1995_2025", statistics.median(v for y, v in rf.items() if y < "2026"))
    put("q1142", "low_week_2026", min(sorted(f["2026"]), key=lambda k: f["2026"][k])); put("q1142", "low_2026", min(f["2026"].values()))


def q1143():
    m = collections.defaultdict(lambda: [0, 0.0]); deaths = 0; n = 0; tot = 0.0; big = None
    for r in rows("noaa_ncei_billion_disasters"):
        if r["event_type"] not in ("winter_storm", "freeze"):
            continue
        c = float(r["x_cost_cpi_adjusted_usd"]); n += 1; tot += c; deaths += int(r["x_deaths"] or 0)
        m[r["event_date"][5:7]][0] += 1; m[r["event_date"][5:7]][1] += c
        if big is None or c > big[0]:
            big = (c, r["x_name"])
    put("q1143", "events", n); put("q1143", "cost_usd", tot); put("q1143", "deaths", deaths)
    for k, (a, b) in m.items():
        put("q1143", f"events_m{k}", a); put("q1143", f"cost_m{k}", b)
    put("q1143", "dec_feb_events", sum(m[k][0] for k in ("12", "01", "02"))); put("q1143", "dec_feb_cost", sum(m[k][1] for k in ("12", "01", "02")))
    put("q1143", "top_month_events", top({k: v[0] for k, v in m.items()})); put("q1143", "top_month_cost", top({k: v[1] for k, v in m.items()}))
    put("q1143", "biggest_cost", big[0]); put("q1143", "biggest_name", big[1])


def q1144():
    c = {}
    for r in rows("eia_gas_balance_annual"):
        if r["geo"] == "US" and r["variable"] == "total_consumption" and r["node"].startswith("U.S."):
            c[r["ts_utc"][:4]] = float(r["value"])
    put("q1144", "consumption_mmcf_2025", c["2025"]); put("q1144", "consumption_mmcf_2024", c["2024"])
    put("q1144", "change_pct", pct(c["2025"], c["2024"])); put("q1144", "rank_2025", sorted(c, key=lambda y: (-c[y], y)).index("2025") + 1)
    put("q1144", "first_year", min(c)); put("q1144", "years", len(c)); put("q1144", "consumption_mmcf_first", c[min(c)])


def q1145():
    v = {}
    for r in rows("irs_soi_energy_credits_annual"):
        if r["entity"] == "irs_soi:US":
            v[(r["variable"], r["ts_utc"][:4])] = float(r["value"])
    ce, hi = "residential_clean_energy_credit", "energy_efficient_home_improvement_credit"
    for k in (ce, hi):
        put("q1145", f"{k}_amount_2023", v[(k + "_amount", "2023")]); put("q1145", f"{k}_returns_2023", v[(k + "_returns", "2023")])
        put("q1145", f"{k}_per_return_2023", v[(k + "_amount", "2023")] / v[(k + "_returns", "2023")])
    t23 = v[(ce + "_amount", "2023")] + v[(hi + "_amount", "2023")]
    put("q1145", "total_amount_2023", t23)
    for y in [str(y) for y in range(2015, 2023)]:
        put("q1145", f"residential_energy_credit_amount_{y}", v[("residential_energy_credit_amount", y)])
        put("q1145", f"residential_energy_credit_returns_{y}", v[("residential_energy_credit_returns", y)])
    put("q1145", "change_2023_vs_2022_pct", pct(t23, v[("residential_energy_credit_amount", "2022")]))
    put("q1145", "clean_energy_share_2023_pct", 100 * v[(ce + "_amount", "2023")] / t23)


# ---------------- BH2. Fuels, contracts and charging
def q1146():
    d = collections.defaultdict(dict)
    for r in rows("eurostat_ev_recharging_power_annual"):
        d[(r["x_geo_code"], r["x_power"])][r["ts_utc"][:4]] = float(r["value"])
    for kind in ("TOTAL", "DC_KW_GE350"):
        add = {g: v["2025"] - v["2024"] for (g, p), v in d.items() if p == kind and "2025" in v and "2024" in v}
        o = sorted(add, key=lambda g: (-add[g], g))
        put("q1146", f"{kind}_countries_2024_2025", len(add))
        for i, g in enumerate(o[:5]):
            put("q1146", f"{kind}_add_2025_rank{i + 1}", g); put("q1146", f"{kind}_add_2025_{g}", add[g])
        put("q1146", f"{kind}_fell_2025", ";".join(sorted(g for g in add if add[g] < 0)))
    tot = {g: v for (g, p), v in d.items() if p == "TOTAL"}
    s19 = {g: v["2025"] - v["2019"] for g, v in tot.items() if "2025" in v and "2019" in v}
    o = sorted(s19, key=lambda g: (-s19[g], g))
    put("q1146", "since_2019_countries", len(s19)); put("q1146", "since_2019_rank1", o[0]); put("q1146", "since_2019_add_rank1", s19[o[0]])
    for g in o:
        put("q1146", f"since_2019_add_{g}", s19[g])
    put("q1146", "de_last_year", max(tot["DE"])); put("q1146", "de_total_2024", tot["DE"]["2024"])
    put("q1146", "fr_total_2025", tot["FR"]["2025"]); put("q1146", "nl_total_2025", tot["NL"]["2025"])


def q1147():
    v = collections.defaultdict(dict)
    for r in rows("eia_uranium_marketing_annual"):
        v[r["variable"]][r["ts_utc"][:4]] = float(r["value"])
    for k in ("purchased_total", "purchased_foreign_origin", "purchased_us_origin", "price_purchased_total", "uranium_loaded"):
        for y in ("2015", "2024", "2025"):
            put("q1147", f"{k}_{y}", v[k][y])
    put("q1147", "foreign_origin_share_2025_pct", 100 * v["purchased_foreign_origin"]["2025"] / v["purchased_total"]["2025"])
    put("q1147", "foreign_origin_share_2015_pct", 100 * v["purchased_foreign_origin"]["2015"] / v["purchased_total"]["2015"])
    L = v["uranium_loaded"]; P = v["purchased_total"]
    put("q1147", "loaded_rank_low_2025", sorted(L, key=lambda y: (L[y], y)).index("2025") + 1); put("q1147", "loaded_years", len(L)); put("q1147", "loaded_first_year", min(L))
    put("q1147", "purchased_rank_low_2025", sorted(P, key=lambda y: (P[y], y)).index("2025") + 1); put("q1147", "purchased_years", len(P))
    put("q1147", "price_rank_high_2025", sorted(v["price_purchased_total"], key=lambda y: (-v["price_purchased_total"][y], y)).index("2025") + 1)
    put("q1147", "countries_held", "no")


def q1148():
    vs = collections.Counter(); last = ""
    for r in rows("eia_drilling_monthly"):
        vs[r["variable"]] += 1; last = max(last, r["ts_utc"][:7])
    put("q1148", "variables_held", ";".join(sorted(vs))); put("q1148", "last_month", last); put("q1148", "wells_held", "no")


def q1149():
    gas = collections.defaultdict(float); allf = collections.defaultdict(float)
    for r in rows("epa_rfs_fuel_annual"):
        if r["variable"] != "batch_volume":
            continue
        y = r["ts_utc"][:4]; x = float(r["value"])
        allf[y] += x
        if "Natural Gas" in r["x_fuel_category"]:
            gas[y] += x
    for y in ("2015", "2020", "2024", "2025", "2026"):
        put("q1149", f"gas_gal_{y}", gas[y]); put("q1149", f"all_gal_{y}", allf[y])
    put("q1149", "times_2025_vs_2015", gas["2025"] / gas["2015"]); put("q1149", "share_2025_pct", 100 * gas["2025"] / allf["2025"])
    put("q1149", "share_2015_pct", 100 * gas["2015"] / allf["2015"]); put("q1149", "change_2025_vs_2024_pct", pct(gas["2025"], gas["2024"]))
    put("q1149", "max_year_gas", top({y: gas[y] for y in gas if y < "2026"}))


def q1150():
    p = collections.defaultdict(list)
    for r in rows("lbnl_ppa_prices"):
        if r["event_date"] >= "2023-01-01":
            p[(r["x_technology"], r["x_region"])].append(float(r["price"]))
    for (t, g), L in p.items():
        k = g.replace(" ", "_").replace("(", "").replace(")", "")
        put("q1150", f"{t}_{k}_n", len(L)); put("q1150", f"{t}_{k}_mean", sum(L) / len(L)); put("q1150", f"{t}_{k}_min", min(L))
    for t in ("wind", "solar"):
        put("q1150", f"{t}_contracts", sum(len(L) for (tt, g), L in p.items() if tt == t))
        mins = {g: min(L) for (tt, g), L in p.items() if tt == t}
        put("q1150", f"{t}_lowest_contract_region", top(mins, False)); put("q1150", f"{t}_lowest_contract", min(mins.values()))
        means = {g: sum(L) / len(L) for (tt, g), L in p.items() if tt == t and len(L) >= 3}
        put("q1150", f"{t}_lowest_mean_region_3plus", top(means, False)); put("q1150", f"{t}_lowest_mean_3plus", min(means.values()))
        put("q1150", f"{t}_newest", max(r["event_date"] for r in rows("lbnl_ppa_prices") if r["x_technology"] == t))


# ---------------- BH3. Storms, platforms, plants and grids
def q1151():
    fx = collections.defaultdict(list); name = {}
    for r in rows("nhc_hurdat2_track_points"):
        if r["x_basin"] != "atlantic" or not ("2000" <= r["x_storm_id"][-4:] <= "2025"):
            continue
        name[r["x_storm_id"]] = r["x_storm_name"]
        if r["event_type"] in ("tropical_storm", "hurricane", "subtropical_storm"):
            fx[r["x_storm_id"]].append(datetime.datetime.strptime(r["event_date"] + r["x_time_utc"].zfill(4), "%Y-%m-%d%H%M"))
    dur = {s: (max(L) - min(L)).total_seconds() / 86400 for s, L in fx.items()}
    o = sorted(dur, key=lambda s: (-dur[s], s))
    put("q1151", "storms", len(dur))
    for i, s in enumerate(o[:5]):
        put("q1151", f"rank{i + 1}", s); put("q1151", f"rank{i + 1}_name", name[s]); put("q1151", f"rank{i + 1}_days", dur[s])
    y25 = sorted((s for s in dur if s.endswith("2025")), key=lambda s: (-dur[s], s))
    put("q1151", "storms_2025", len(y25)); put("q1151", "longest_2025", y25[0]); put("q1151", "longest_2025_name", name[y25[0]]); put("q1151", "longest_2025_days", dur[y25[0]])
    put("q1151", "rank_of_2025_longest", o.index(y25[0]) + 1)
    put("q1151", "mean_days", sum(dur.values()) / len(dur))


def q1152():
    m = collections.Counter(); y = collections.Counter()
    for r in rows("bsee_offshore_incidents"):
        m[r["event_date"][5:7]] += 1; y[r["event_date"][:4]] += 1
    put("q1152", "incidents", sum(m.values())); put("q1152", "years", ";".join(sorted(y)))
    dd = {}
    for k in m:
        n = sum(calendar.monthrange(int(yy), int(k))[1] for yy in y)
        dd[k] = m[k] / n
        put("q1152", f"m{k}", m[k]); put("q1152", f"per_day_m{k}", dd[k])
    put("q1152", "fewest_month", top(m, False)); put("q1152", "most_month", top(m)); put("q1152", "fewest_per_day_month", top(dd, False)); put("q1152", "most_per_day_month", top(dd))
    for k in y:
        put("q1152", f"y{k}", y[k])


def q1153():
    c = collections.Counter(); g = collections.Counter(); st = collections.Counter()
    for r in rows("nrc_rop_findings"):
        if "2015" <= r["event_date"][:4] <= "2024":
            c[r["parties"]] += 1; st[r["status"]] += 1
            if r["status"] not in ("green", ""):
                g[r["parties"]] += 1
    o = sorted(c, key=lambda s: (-c[s], s))
    put("q1153", "findings", sum(c.values())); put("q1153", "sites", len(c))
    for i, s in enumerate(o[:5]):
        put("q1153", f"rank{i + 1}", s); put("q1153", f"rank{i + 1}_n", c[s]); put("q1153", f"rank{i + 1}_above_green", g[s])
    og = sorted(g, key=lambda s: (-g[s], s))
    put("q1153", "above_green", sum(g.values())); put("q1153", "above_green_top", og[0]); put("q1153", "above_green_top_n", g[og[0]])
    for k, v in st.items():
        put("q1153", f"status_{k.replace(' ', '_') or 'blank'}", v)


def q1154():
    days = collections.defaultdict(set)
    for r in rows("grid_all_alerts"):
        if r["event_date"][5:7] not in ("12", "01", "02"):
            continue
        t = r["x_input_table"]
        key = t if t != "doe_oe417_events" else "oe417:" + (r["x_grid"] or "none")
        days[key].add(r["event_date"][:10]); days["table:" + t].add(r["event_date"][:10])
    for k, v in days.items():
        put("q1154", f"days_{k}", len(v))
    put("q1154", "days_all", len(set().union(*(v for k, v in days.items() if k.startswith("table:")))))
    for t in ("caiso_grid_emergencies", "ercot_grid_notices"):
        put("q1154", f"last_{t}", max(days[t])); put("q1154", f"first_{t}", min(days[t]))
        put("q1154", f"winters_{t}", len({(int(d[:4]) + (1 if d[5:7] == "12" else 0)) for d in days[t]}))


def q1155():
    a = {}; gr = {}
    for r in rows("eia930_demand_growth"):
        if r["variable"] == "avg_demand_mw" and r["ts_utc"][:4] in ("2019", "2025"):
            a[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
        if r["variable"] == "avg_demand_growth_since_2019_pct" and r["ts_utc"][:4] == "2025":
            gr[r["entity"].split(":")[1]] = float(r["value"])
    g = {e: pct(a[(e, "2025")], a[(e, "2019")]) for e, y in a if y == "2025" and (e, "2019") in a}
    isos = [e for e in g if e != "US48"]
    put("q1155", "grids", len(isos)); put("q1155", "grids_grown", sum(1 for e in isos if g[e] > 0))
    put("q1155", "top", top({e: g[e] for e in isos})); put("q1155", "bottom", top({e: g[e] for e in isos}, False))
    for e in g:
        put("q1155", f"growth_{e}", g[e]); put("q1155", f"avg_mw_2019_{e}", a[(e, "2019")]); put("q1155", f"avg_mw_2025_{e}", a[(e, "2025")])
        put("q1155", f"table_growth_{e}", gr[e])
    ya = {}
    for r in rows("eia930_demand_growth"):
        if r["variable"] == "avg_demand_mw":
            ya[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    for (e, y) in sorted(ya):
        put("q1155", f"avg_mw_y{y}_{e}", ya[(e, y)])
        p = str(int(y) - 1)
        if (e, p) in ya:
            put("q1155", f"yoy_{y}_{e}", pct(ya[(e, y)], ya[(e, p)]))
    for e in sorted({e for e, _ in ya}):
        put("q1155", f"years_grown_{e}", sum(1 for (e2, y) in ya if e2 == e and (e, str(int(y) - 1)) in ya and ya[(e, y)] > ya[(e, str(int(y) - 1))]))


# ---------------- BH4. Islands and small countries
def q1156():
    s = collections.defaultdict(dict)
    for r in rows("hagstova_faroe_electricity_annual"):
        if r["variable"] == "sales":
            s[r["entity"].split(":")[-1]][r["ts_utc"][:4]] = float(r["value"])
    for k in s:
        for y in ("2015", "2025"):
            put("q1156", f"{k}_{y}", s[k][y])
    put("q1156", "fish_share_2025_pct", 100 * s["fisheries_aquaculture"]["2025"] / s["total_sales"]["2025"])
    put("q1156", "homes_share_2025_pct", 100 * s["households"]["2025"] / s["total_sales"]["2025"])
    put("q1156", "fish_times_2015", s["fisheries_aquaculture"]["2025"] / s["fisheries_aquaculture"]["2015"])
    over = sorted(y for y in s["households"] if s["fisheries_aquaculture"].get(y, 0) > s["households"][y])
    put("q1156", "first_year_fish_over_homes", over[0] if over else ""); put("q1156", "years_fish_over_homes", len(over))
    g = {k: s[k]["2025"] for k in s if k != "total_sales"}
    put("q1156", "top_group_2025", top(g)); put("q1156", "fish_first_year", min(s["fisheries_aquaculture"]))


def q1157():
    v = collections.defaultdict(dict)
    for r in rows("asub_aland_electricity_annual"):
        v[r["entity"].split(":")[-1]][r["ts_utc"][:4]] = float(r["value"])
    for y in ("2000", "2025"):
        imp = v["import_sweden"][y] + v["import_finland"][y]
        put("q1157", f"imports_{y}", imp); put("q1157", f"supply_{y}", v["total"][y]); put("q1157", f"import_share_{y}_pct", 100 * imp / v["total"][y])
        put("q1157", f"sweden_{y}", v["import_sweden"][y]); put("q1157", f"finland_{y}", v["import_finland"][y]); put("q1157", f"wind_{y}", v["wind"][y])
        put("q1157", f"wind_share_{y}_pct", 100 * v["wind"][y] / v["total"][y])
    sh = {y: 100 * (v["import_sweden"][y] + v["import_finland"][y]) / v["total"][y] for y in v["total"]}
    put("q1157", "lowest_import_share_year", top(sh, False)); put("q1157", "lowest_import_share_pct", min(sh.values()))


def q1158():
    v = collections.defaultdict(dict)
    for r in rows("statec_lu_electricity_trade_annual"):
        v[r["entity"].split(":")[-1]][r["ts_utc"][:4]] = float(r["value"])
    for k, n in (("l01", "imports"), ("sl01", "belgium"), ("sl02", "france"), ("sl03", "germany")):
        put("q1158", f"{n}_2024", v[k]["2024"]); put("q1158", f"{n}_1990", v[k]["1990"])
    de = {y: 100 * v["sl03"][y] / v["l01"][y] for y in v["sl03"] if y in v["l01"]}
    put("q1158", "germany_share_2024_pct", de["2024"]); put("q1158", "germany_share_1990_pct", de["1990"])
    put("q1158", "germany_share_lowest_year", top(de, False)); put("q1158", "germany_share_lowest_pct", min(de.values()))
    put("q1158", "france_share_2024_pct", 100 * v["sl02"]["2024"] / v["l01"]["2024"]); put("q1158", "france_share_2023_pct", 100 * v["sl02"]["2023"] / v["l01"]["2023"])
    put("q1158", "france_times_2023", v["sl02"]["2024"] / v["sl02"]["2023"])
    put("q1158", "exports_2024", v["l02"]["2024"])


def q1159():
    o = {}; h = {}
    for r in rows("stat_tj_tajikistan_electricity_annual"):
        if r["entity"] == "tajstat:tj:output":
            o[r["ts_utc"][:4]] = float(r["value"])
        if r["entity"] == "tajstat:tj:hydro":
            h[r["ts_utc"][:4]] = float(r["value"])
    put("q1159", "output_2025", o["2025"]); put("q1159", "output_1991", o["1991"]); put("q1159", "change_pct", pct(o["2025"], o["1991"]))
    put("q1159", "least_year", top(o, False)); put("q1159", "least", min(o.values())); put("q1159", "most_year", top(o)); put("q1159", "years", len(o))
    put("q1159", "hydro_share_2025_pct", 100 * h["2025"] / o["2025"]); put("q1159", "output_2024", o["2024"]); put("q1159", "change_2025_vs_2024_pct", pct(o["2025"], o["2024"]))


def q1160():
    v = collections.defaultdict(dict)
    for r in rows("eurostat_data_centre_electricity_annual"):
        v[r["x_geo_code"]][r["ts_utc"][:4]] = float(r["value"])
    p = {g: d["2024"] for g, d in v.items() if d.get("2024", 0) > 0}
    o = sorted(p, key=lambda g: (-p[g], g))
    put("q1160", "countries_2024_positive", len(p)); put("q1160", "zeros_2024", sum(1 for d in v.values() if d.get("2024") == 0))
    for i, g in enumerate(o[:6]):
        put("q1160", f"rank{i + 1}", g); put("q1160", f"rank{i + 1}_mwh", p[g])
    for g in v:
        if v[g].get("2020", 0) > 0 and v[g].get("2024", 0) > 0:
            put("q1160", f"growth_2020_2024_{g}_pct", pct(v[g]["2024"], v[g]["2020"]))
    put("q1160", "countries_with_2020", sum(1 for d in v.values() if d.get("2020", 0) > 0))
    put("q1160", "de_2022", v["DE"]["2022"]); put("q1160", "de_growth_2022_2024_pct", pct(v["DE"]["2024"], v["DE"]["2022"]))
    put("q1160", "ie_2020", v["IE"]["2020"])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1141, 1161)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBH.json")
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
    open(os.path.join(HERE, "count_check_bh.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
