"""Chain 920, Part BI, route 2: the headline figures of q1161 to q1180 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBI.json).

Written from questions_bi.md and the tables' shapes (runs/c920/explore_bi1.out to explore_bi6.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1161: the ERW's demand and weather table: each grid's highest hour of winter (December of the year before to February) against its
  highest hour of summer (June to September), the years that hold both; peaks, not days.
- q1162: EIA's monthly capacity factors, wind (all) and solar photovoltaic, 2023 to 2025.
- q1163: CAISO's solar curtailment, MWh a month; each calendar month's mean over the full years 2019 to 2025; January to October of
  each year against 2026's.
- q1164: the Alaska Energy Data Gateway's generation by service area and fuel; oil is distillate, jet fuel, waste oil and residual
  oil; the sum of every row, negatives as published (not all of Alaska).
- q1165: the CER's pipeline exports to the US (cer_gas_trade:CA), Mcf a month and a day; winter is January, February and December
  2025, summer June to August 2025.
- q1166: EIA-861's customers enrolled in dynamic pricing (time-of-use, real-time, variable peak, critical peak and critical peak
  rebates, counted together), homes, summed by state; EIA's time-of-use flag apart.
- q1167: EIA-861's demand response, potential peak savings (MW), all sectors, summed by state; actual savings and customers beside.
- q1168: EIA-861's net metering, photovoltaic capacity (MW); businesses are the commercial and industrial sectors.
- q1169: Tracking the Sun's residential segment: DC capacity over systems in the 27 states it holds; a state with 100 or more systems.
- q1170: DESNZ's weather corrected gas, domestic consumption over domestic meters, 2005 against 2024 (gas years as DESNZ labels them).
- q1171: EIA's US LNG storage additions and withdrawals (MMcf), peak-shaving tanks, 1969 and 1980 to 2024.
- q1172: EIA's mine production, preparation plants left out (they wash coal mined elsewhere); a mine is an MSHA id producing more than 0.
- q1173: EIA's delivered price of coal to the electric power sector (code 98), by state; the US series from its first year (2001).
- q1174: ORNL's issued relicenses, from the application to FERC's issuance, in years of 365.25 days.
- q1175: the NTD's electric propulsion and battery electricity (MWh), every agency that reports it.
- q1176: DUKES 5.14, all fuels, kgCO2 a MWh supplied, 1996 to 2025 (2025 provisional).
- q1177: Eurostat's import dependency, all products (TOTAL), the 27 EU countries; Greece's code is GR in the table.
- q1178: EPRA's consumption by category; the fiscal years end in June 2024, 2025 and 2026; the year to June 2023 is not held.
- q1179: FBoS's units produced by Energy Fiji; the table holds no fuels, so diesel and oil are refused by name.
- q1180: Liechtenstein's Tabelle 5; production is one figure, so its solar is refused by name.
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bi_cache.json"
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


# ---------------- BI1. Winter on the grid
def q1161():
    pk = collections.defaultdict(dict); at = {}
    for r in rows("eia930_demand_weather"):
        if r["variable"] in ("winter_peak_mw", "summer_peak_mw"):
            ba = r["entity"].split(":")[1]; y = r["ts_utc"][:4]; s = r["variable"].split("_")[0]
            pk[(ba, y)][s] = float(r["value"]); at[(ba, y, s)] = r["x_at"]
    both = {k: v for k, v in pk.items() if "winter" in v and "summer" in v}
    for (ba, y), v in sorted(both.items()):
        put("q1161", f"winter_mw_{ba}_{y}", v["winter"]); put("q1161", f"summer_mw_{ba}_{y}", v["summer"])
        put("q1161", f"winter_over_summer_pct_{ba}_{y}", 100 * v["winter"] / v["summer"])
    b25 = {ba: v for (ba, y), v in both.items() if y == "2025"}
    put("q1161", "grids_2025", len(b25)); put("q1161", "winter_above_summer_2025", sum(1 for v in b25.values() if v["winter"] > v["summer"]))
    put("q1161", "closest_2025", top({ba: v["winter"] / v["summer"] for ba, v in b25.items()}))
    for ba in b25:
        put("q1161", f"winter_at_{ba}_2025", at[(ba, "2025", "winter")]); put("q1161", f"summer_at_{ba}_2025", at[(ba, "2025", "summer")])
    ys = sorted({y for _, y in both})
    put("q1161", "years", ";".join(ys))
    wins = sorted(f"{ba} {y}" for (ba, y), v in both.items() if v["winter"] > v["summer"])
    put("q1161", "winter_above_summer_any", ";".join(wins)); put("q1161", "winter_above_summer_count", len(wins)); put("q1161", "pairs", len(both))
    put("q1161", "isne_summer_2025_held", ("ISNE", "2025") in both)


def q1162():
    cf = collections.defaultdict(dict)
    for r in rows("eia_capacity_factors_monthly"):
        if r["variable"] == "capacity_factor" and r["entity"] in ("eia_epa_cf:wind:all", "eia_epa_cf:solar:photovoltaic"):
            cf[r["entity"].split(":")[1]][r["ts_utc"][:7]] = float(r["value"])
    for k in ("wind", "solar"):
        for ym in sorted(cf[k]):
            put("q1162", f"{k}_{ym}", cf[k][ym])
        for y in ("2023", "2024", "2025"):
            d = {ym: v for ym, v in cf[k].items() if ym[:4] == y}
            put("q1162", f"{k}_months_{y}", len(d))
            put("q1162", f"{k}_top_month_{y}", top(d)); put("q1162", f"{k}_low_month_{y}", top(d, False))
            put("q1162", f"{k}_top_{y}", d[top(d)]); put("q1162", f"{k}_low_{y}", d[top(d, False)])
    put("q1162", "wind_dec_2025", cf["wind"]["2025-12"]); put("q1162", "solar_dec_2025", cf["solar"]["2025-12"])


def q1163():
    m = {}
    for r in rows("caiso_curtailment_profile"):
        if r["variable"] == "curtailed_solar_mwh":
            m[r["ts_utc"][:7]] = float(r["value"])
    for ym in sorted(m):
        put("q1163", f"solar_mwh_{ym}", m[ym])
    put("q1163", "months", len(m)); put("q1163", "first_month", min(m)); put("q1163", "last_month", max(m))
    full = [str(y) for y in range(2019, 2026)]
    assert all(f"{y}-{mm:02d}" in m for y in full for mm in range(1, 13))
    mean = {f"{mm:02d}": statistics.mean(m[f"{y}-{mm:02d}"] for y in full) for mm in range(1, 13)}
    for mm, v in mean.items():
        put("q1163", f"mean_2019_2025_m{mm}", v)
    put("q1163", "top_calendar_month", top(mean)); put("q1163", "low_calendar_month", top(mean, False))
    tops = collections.Counter()
    for y in full + ["2026"]:
        d = {ym: v for ym, v in m.items() if ym[:4] == y}
        put("q1163", f"top_month_{y}", top(d)); tops[top(d)[5:]] += 1 if y != "2026" else 0
        put("q1163", f"jan_oct_{y}", sum(m[f"{y}-{mm:02d}"] for mm in range(1, 11)))
        put("q1163", f"year_{y}", sum(d.values()))
    put("q1163", "top_month_years_mode", top(tops)); put("q1163", "top_month_years_mode_n", tops[top(tops)])
    put("q1163", "jan_oct_2026_times_2019", sum(m[f"2026-{mm:02d}"] for mm in range(1, 11)) / sum(m[f"2019-{mm:02d}"] for mm in range(1, 11)))
    put("q1163", "jan_oct_rank_2026", ranks({y: sum(m[f"{y}-{mm:02d}"] for mm in range(1, 11)) for y in full + ["2026"]}, "2026")[0])


def q1164():
    OIL = ("distillate_oil", "jet_fuel", "waste_oil", "residual_oil")
    tot = collections.Counter(); oil = collections.Counter(); oilm = collections.Counter(); fuel21 = collections.Counter()
    for r in rows("aedg_alaska_generation_monthly"):
        y = r["ts_utc"][:4]; f = r["entity"].split(":")[-1]; v = float(r["value"])
        tot[y] += v
        if f in OIL:
            oil[y] += v
            if y == "2021":
                oilm[r["ts_utc"][5:7]] += v
        if y == "2021":
            fuel21[f] += v
    for y in sorted(tot):
        put("q1164", f"total_mwh_{y}", tot[y]); put("q1164", f"oil_mwh_{y}", oil[y]); put("q1164", f"oil_share_{y}", 100 * oil[y] / tot[y])
    put("q1164", "oil_top_month_2021", top(oilm)); put("q1164", "oil_low_month_2021", top(oilm, False))
    for mm in sorted(oilm):
        put("q1164", f"oil_mwh_2021_m{mm}", oilm[mm])
    put("q1164", "top_fuel_2021", top(fuel21)); put("q1164", "top_fuel_share_2021", 100 * fuel21[top(fuel21)] / tot["2021"])
    put("q1164", "hydro_share_2021", 100 * fuel21["hydro"] / tot["2021"]); put("q1164", "gas_share_2021", 100 * fuel21["natural_gas"] / tot["2021"])
    sh = {y: oil[y] / tot[y] for y in tot}
    put("q1164", "oil_share_rank_low_2021", ranks(sh, "2021", False)[0]); put("q1164", "oil_share_lowest_year", ranks(sh, "2021", False)[1])


def q1165():
    m = {}
    for r in rows("cer_gas_trade"):
        if r["entity"] == "cer_gas_trade:CA" and r["variable"] == "exports":
            m[r["ts_utc"][:7]] = float(r["value"])
    d = {ym: v for ym, v in m.items() if ym[:4] == "2025"}
    pdd = {ym: v / days(ym) for ym, v in d.items()}
    for ym in sorted(d):
        put("q1165", f"exports_mcf_{ym}", d[ym]); put("q1165", f"per_day_mcf_{ym}", pdd[ym])
    put("q1165", "months_2025", len(d)); put("q1165", "total_2025", sum(d.values()))
    put("q1165", "top_month", top(pdd)); put("q1165", "low_month", top(pdd, False)); put("q1165", "top_per_day", pdd[top(pdd)]); put("q1165", "low_per_day", pdd[top(pdd, False)])
    put("q1165", "top_over_low_pct", pct(pdd[top(pdd)], pdd[top(pdd, False)]))
    w = ("2025-01", "2025-02", "2025-12"); s = ("2025-06", "2025-07", "2025-08")
    wpd = sum(d[k] for k in w) / sum(days(k) for k in w); spd = sum(d[k] for k in s) / sum(days(k) for k in s)
    put("q1165", "winter_per_day", wpd); put("q1165", "summer_per_day", spd); put("q1165", "winter_over_summer_pct", pct(wpd, spd))
    put("q1165", "top_month_by_volume", top(d))


# ---------------- BI2. Homes, meters and bills
def q1166():
    st = collections.defaultdict(collections.Counter); tou = collections.Counter(); nut = collections.Counter()
    for r in rows("eia861_dynamic_pricing"):
        if r["variable"] == "customers_enrolled_residential":
            y = r["ts_utc"][:4]; v = float(r["value"])
            st[y][r["x_state"]] += v
            if r["x_tou_residential"] == "Y":
                tou[y] += v
            if v > 0:
                nut[y] += 1
    for y in sorted(st):
        put("q1166", f"res_total_{y}", sum(st[y].values())); put("q1166", f"res_tou_flag_{y}", tou[y]); put("q1166", f"utilities_enrolling_{y}", nut[y])
    s = st["2025"]
    for k in s:
        put("q1166", f"res_{k}_2025", s[k])
    o = sorted(s, key=lambda k: (-s[k], k))
    put("q1166", "top_state", o[0]); put("q1166", "second_state", o[1]); put("q1166", "third_state", o[2])
    put("q1166", "top_share_pct", 100 * s[o[0]] / sum(s.values())); put("q1166", "top3_share_pct", 100 * sum(s[k] for k in o[:3]) / sum(s.values()))
    put("q1166", "change_2025_vs_2020_pct", pct(sum(st["2025"].values()), sum(st["2020"].values())))
    put("q1166", "states_2025", sum(1 for k in s if s[k] > 0))


def q1167():
    pot = collections.defaultdict(collections.Counter); act = collections.Counter(); cus = collections.Counter()
    for r in rows("eia861_demand_response"):
        y = r["ts_utc"][:4]
        if r["variable"] == "potential_peak_savings_total":
            pot[y][r["x_state"]] += float(r["value"])
        elif r["variable"] == "actual_peak_savings_total":
            act[y] += float(r["value"])
        elif r["variable"] == "customers_enrolled_total":
            cus[y] += float(r["value"])
    for y in sorted(pot):
        put("q1167", f"potential_mw_{y}", sum(pot[y].values())); put("q1167", f"actual_mw_{y}", act[y]); put("q1167", f"customers_{y}", cus[y])
    s = pot["2025"]
    o = sorted(s, key=lambda k: (-s[k], k))
    for k in o[:10]:
        put("q1167", f"potential_mw_{k}_2025", s[k])
    put("q1167", "top_state", o[0]); put("q1167", "second_state", o[1]); put("q1167", "third_state", o[2])
    put("q1167", "top_share_pct", 100 * s[o[0]] / sum(s.values()))
    put("q1167", "potential_change_pct", pct(sum(pot["2025"].values()), sum(pot["2015"].values())))
    put("q1167", "actual_change_pct", pct(act["2025"], act["2015"]))
    put("q1167", "customers_change_pct", pct(cus["2025"], cus["2015"]))
    pt = {y: sum(pot[y].values()) for y in pot}
    put("q1167", "potential_max_year", top(pt))
    shr = [100 * act[y] / pt[y] for y in pt]
    put("q1167", "actual_of_potential_min_pct", min(shr)); put("q1167", "actual_of_potential_max_pct", max(shr))


def q1168():
    c = collections.Counter()
    for r in rows("eia861_net_metering"):
        y = r["ts_utc"][:4]
        if y in ("2015", "2025") and r["variable"] in ("photovoltaic_capacity_mw_residential", "photovoltaic_capacity_mw_commercial", "photovoltaic_capacity_mw_industrial",
                                                         "photovoltaic_customers_residential", "photovoltaic_customers_commercial", "photovoltaic_customers_industrial"):
            c[(r["variable"], y)] += float(r["value"])
    for (v, y), x in sorted(c.items()):
        put("q1168", f"{v}_{y}", x)
    for y in ("2015", "2025"):
        res = c[("photovoltaic_capacity_mw_residential", y)]; bus = c[("photovoltaic_capacity_mw_commercial", y)] + c[("photovoltaic_capacity_mw_industrial", y)]
        put("q1168", f"res_mw_{y}", res); put("q1168", f"bus_mw_{y}", bus); put("q1168", f"bus_share_{y}", 100 * bus / (res + bus))
    put("q1168", "res_times", c[("photovoltaic_capacity_mw_residential", "2025")] / c[("photovoltaic_capacity_mw_residential", "2015")])
    put("q1168", "bus_times", (c[("photovoltaic_capacity_mw_commercial", "2025")] + c[("photovoltaic_capacity_mw_industrial", "2025")])
        / (c[("photovoltaic_capacity_mw_commercial", "2015")] + c[("photovoltaic_capacity_mw_industrial", "2015")]))


def q1169():
    cap = collections.defaultdict(dict); sysn = collections.defaultdict(dict)
    for r in rows("lbnl_tracking_the_sun"):
        if r["x_segment"] != "RES":
            continue
        st = r["geo"][3:]; y = r["ts_utc"][:4]
        if r["variable"] == "capacity_dc":
            cap[y][st] = float(r["value"])
        elif r["variable"] == "systems":
            sysn[y][st] = float(r["value"])
    for y in ("2010", "2024"):
        ss = [s for s in sysn[y] if s in cap[y]]
        kw = 1000 * sum(cap[y][s] for s in ss) / sum(sysn[y][s] for s in ss)
        put("q1169", f"res_kw_{y}", kw); put("q1169", f"res_systems_{y}", sum(sysn[y][s] for s in ss)); put("q1169", f"states_{y}", len(ss))
    put("q1169", "change_pct", pct(R2["q1169"]["res_kw_2024"], R2["q1169"]["res_kw_2010"]))
    big = {s: 1000 * cap["2024"][s] / sysn["2024"][s] for s in sysn["2024"] if s in cap["2024"] and sysn["2024"][s] >= 100}
    for s in sorted(big):
        put("q1169", f"kw_{s}_2024", big[s])
    put("q1169", "states_100_2024", len(big)); put("q1169", "top_state", top(big)); put("q1169", "top_kw", big[top(big)])
    put("q1169", "low_state", top(big, False)); put("q1169", "low_kw", big[top(big, False)])
    put("q1169", "top_state_systems", sysn["2024"][top(big)])


def q1170():
    AREAS = ("north_east", "north_west", "yorkshire_humber", "east_midlands", "west_midlands", "east_of_england", "london", "south_east", "south_west", "wales", "scotland")
    c = {}; mt = {}
    for r in rows("desnz_gb_regional_gas_consumption_annual"):
        a, item = r["entity"].split(":")[1:]
        y = r["ts_utc"][:4]
        if y not in ("2005", "2024"):
            continue
        if item == "consumption_domestic":
            c[(a, y)] = float(r["value"])
        elif item == "meters_domestic":
            mt[(a, y)] = float(r["value"])
    kwh = {}
    for a in AREAS + ("great_britain",):
        for y in ("2005", "2024"):
            k = (a, y) if (a, y) in c else (a + "_inc_unallocated", y)   # from 2015 DESNZ gives Scotland and Great Britain with the unallocated
            kwh[(a, y)] = 1000 * c[k] / mt[k]
            put("q1170", f"kwh_home_{a}_{y}", kwh[(a, y)]); put("q1170", f"area_used_{a}_{y}", k[0])
    ch = {a: pct(kwh[(a, "2024")], kwh[(a, "2005")]) for a in AREAS}
    for a in AREAS:
        put("q1170", f"change_pct_{a}", ch[a])
    put("q1170", "most_fall", top(ch, False)); put("q1170", "least_fall", top(ch)); put("q1170", "areas", len(ch))
    put("q1170", "gb_change_pct", pct(kwh[("great_britain", "2024")], kwh[("great_britain", "2005")]))
    put("q1170", "top_2024", top({a: kwh[(a, "2024")] for a in AREAS})); put("q1170", "low_2024", top({a: kwh[(a, "2024")] for a in AREAS}, False))


# ---------------- BI3. Fuel, mines, dams and buses
def q1171():
    d = collections.defaultdict(dict)
    for r in rows("eia_lng_storage_annual"):
        if r["geo"] == "US":
            d[r["variable"]][r["ts_utc"][:4]] = float(r["value"])
    for v in ("additions", "withdrawals"):
        s = d[v]
        put("q1171", f"{v}_2024", s["2024"]); put("q1171", f"{v}_max_year", top(s)); put("q1171", f"{v}_max", s[top(s)])
        put("q1171", f"{v}_rank_2024", ranks(s, "2024")[0]); put("q1171", f"{v}_years", len(s)); put("q1171", f"{v}_first_year", min(s))
        put("q1171", f"{v}_2024_of_max_pct", 100 * s["2024"] / s[top(s)])
        for y in sorted(s):
            put("q1171", f"{v}_{y}", s[y])


def q1172():
    prod = collections.defaultdict(collections.Counter); name = {}
    for r in rows("eia_coal_mine_production_annual"):
        if r["variable"] != "production" or r["entity"].split(":")[2] == "PRP" or r["x_rank"] == "Preparation Plant":
            continue
        y = r["ts_utc"][:4]
        prod[y][r["x_msha_id"]] += float(r["value"])
        if y == "2024":
            name[r["x_msha_id"]] = r["node"]
    for y in ("2001", "2024"):
        p = prod[y]
        put("q1172", f"mines_{y}", sum(1 for v in p.values() if v > 0)); put("q1172", f"tons_{y}", sum(p.values()))
    p = prod["2024"]; o = sorted(p, key=lambda k: (-p[k], k))
    put("q1172", "top10_share_2024", 100 * sum(p[k] for k in o[:10]) / sum(p.values()))
    put("q1172", "top_mine_2024", name[o[0]]); put("q1172", "top_mine_share_2024", 100 * p[o[0]] / sum(p.values()))
    put("q1172", "mines_change_pct", pct(R2["q1172"]["mines_2024"], R2["q1172"]["mines_2001"]))
    put("q1172", "tons_change_pct", pct(R2["q1172"]["tons_2024"], R2["q1172"]["tons_2001"]))
    p1 = prod["2001"]; o1 = sorted(p1, key=lambda k: (-p1[k], k))
    put("q1172", "top10_share_2001", 100 * sum(p1[k] for k in o1[:10]) / sum(p1.values()))


def q1173():
    st = {}; us = {}
    for r in rows("eia_coal_delivered_price_annual"):
        loc, sec = r["entity"].split(":")[1:]
        if sec != "98":
            continue
        if r["geo"].startswith("US-") and r["ts_utc"][:4] == "2025":
            st[loc] = float(r["value"])
        if loc == "US":
            us[r["ts_utc"][:4]] = float(r["value"])
    put("q1173", "states_2025", len(st)); put("q1173", "top_state", top(st)); put("q1173", "top", st[top(st)]); put("q1173", "low_state", top(st, False)); put("q1173", "low", st[top(st, False)])
    for k in st:
        put("q1173", f"price_{k}_2025", st[k])
    put("q1173", "us_2025", us["2025"]); put("q1173", "us_first_year", min(us)); put("q1173", "us_first", us[min(us)])
    put("q1173", "us_change_pct", pct(us["2025"], us[min(us)])); put("q1173", "us_max_year", top(us)); put("q1173", "us_max", us[top(us)])
    put("q1173", "top_over_low", st[top(st)] / st[top(st, False)])


def q1174():
    d = []
    for r in rows("ornl_hydropower_relicensing"):
        if r["status"] == "Issued Relicense" and r["x_application_date"] and r["x_ferc_issued"]:
            a = datetime.date.fromisoformat(r["x_application_date"][:10]); i = datetime.date.fromisoformat(r["x_ferc_issued"][:10])
            d.append(((i - a).days / 365.25, r["x_project_name"], r["x_ferc_issued"][:4], flt(r["x_capacity_new_mw"])))
    yrs = sorted(x[0] for x in d)
    put("q1174", "relicenses", len(d)); put("q1174", "median_years", statistics.median(yrs)); put("q1174", "mean_years", statistics.mean(yrs))
    put("q1174", "max_years", yrs[-1]); put("q1174", "min_years", yrs[0])
    lo = max(d); put("q1174", "longest_project", lo[1]); put("q1174", "longest_issued_year", lo[2])
    put("q1174", "over_5_years", sum(1 for x in yrs if x > 5)); put("q1174", "over_10_years", sum(1 for x in yrs if x > 10))
    put("q1174", "first_issued_year", min(x[2] for x in d)); put("q1174", "last_issued_year", max(x[2] for x in d))
    rec = [x[0] for x in d if x[2] >= "2021"]
    put("q1174", "median_years_2021_on", statistics.median(rec)); put("q1174", "relicenses_2021_on", len(rec))
    old = [x[0] for x in d if x[2] <= "2015"]
    put("q1174", "median_years_to_2015", statistics.median(old)); put("q1174", "relicenses_to_2015", len(old))


def q1175():
    e = collections.defaultdict(collections.Counter); name = {}; bat = collections.Counter(); prop = collections.Counter()
    for r in rows("ntd_transit_energy_annual"):
        if r["variable"] in ("electric_propulsion", "electric_battery"):
            y = r["ts_utc"][:4]; v = float(r["value"])
            e[y][r["x_ntd_id"]] += v; name[r["x_ntd_id"]] = r["x_agency"]
            (bat if r["variable"] == "electric_battery" else prop)[y] += v
    for y in sorted(e):
        put("q1175", f"elec_mwh_{y}", sum(e[y].values())); put("q1175", f"battery_mwh_{y}", bat[y]); put("q1175", f"propulsion_mwh_{y}", prop[y])
        put("q1175", f"agencies_{y}", sum(1 for v in e[y].values() if v > 0))
    p = e["2025"]; o = sorted(p, key=lambda k: (-p[k], k))
    put("q1175", "top_agency", name[o[0]]); put("q1175", "top_mwh", p[o[0]]); put("q1175", "top_share_pct", 100 * p[o[0]] / sum(p.values()))
    put("q1175", "second_agency", name[o[1]]); put("q1175", "second_mwh", p[o[1]])
    put("q1175", "change_2025_vs_2022_pct", pct(sum(e["2025"].values()), sum(e["2022"].values())))
    put("q1175", "battery_times_2025_vs_2022", bat["2025"] / bat["2022"] if bat["2022"] else -1.0)


# ---------------- BI4. Abroad
def q1176():
    d = {}
    for r in rows("desnz_uk_co2_intensity_annual"):
        if r["entity"] == "desnz_ci:all_fuels":
            d[r["ts_utc"][:4]] = float(r["value"])
    for y in sorted(d):
        put("q1176", f"ci_{y}", d[y])
    put("q1176", "min_year", top(d, False)); put("q1176", "min", d[top(d, False)]); put("q1176", "max_year", top(d))
    put("q1176", "fall_vs_2012_pct", pct(d["2025"], d["2012"])); put("q1176", "fall_vs_1996_pct", pct(d["2025"], d["1996"]))
    put("q1176", "years", len(d))


def q1177():
    d = collections.defaultdict(dict)
    for r in rows("eurostat_import_dependency_annual"):
        if r["x_siec"] == "TOTAL":
            d[r["geo"] or "EU27"][r["ts_utc"][:4]] = float(r["value"])
    eu = [g for g in d if g in EU27 or (g == "GR")]
    v24 = {g: d[g]["2024"] for g in eu if "2024" in d[g]}
    put("q1177", "countries_2024", len(v24))
    for g in sorted(v24):
        put("q1177", f"dep_{g}_2024", v24[g])
        if "1990" in d[g]:
            put("q1177", f"dep_{g}_1990", d[g]["1990"])
    lo, hi = top(v24, False), top(v24)
    put("q1177", "least", lo); put("q1177", "most", hi); put("q1177", "least_2024", v24[lo]); put("q1177", "most_2024", v24[hi])
    o = sorted(v24, key=lambda k: (v24[k], k)); put("q1177", "second_least", o[1]); put("q1177", "second_most", o[-2])
    put("q1177", "eu_2024", d["EU27"]["2024"]); put("q1177", "eu_1990", d["EU27"]["1990"])
    put("q1177", "above_90_2024", sum(1 for v in v24.values() if v > 90)); put("q1177", "below_50_2024", sum(1 for v in v24.values() if v < 50))


def q1178():
    d = collections.defaultdict(dict)
    for r in rows("epra_kenya_electricity_annual"):
        if r["variable"].startswith("consumption_"):
            d[r["variable"][12:]][r["ts_utc"][:4]] = float(r["value"])
    FY = {"2023": "2024", "2024": "2025", "2025": "2026"}
    for k in d:
        for y, v in d[k].items():
            put("q1178", f"{k}_fy{FY[y]}", v)
    for fy, y in (("2025", "2024"), ("2026", "2025")):
        for k in ("industrial", "domestic", "small_commercial", "street_lighting", "e_mobility"):
            put("q1178", f"{k}_share_fy{fy}", 100 * d[k][y] / d["total"][y])
    put("q1178", "total_change_fy2025_pct", pct(d["total"]["2024"], d["total"]["2023"])); put("q1178", "total_change_fy2026_pct", pct(d["total"]["2025"], d["total"]["2024"]))
    put("q1178", "domestic_change_fy2026_vs_fy2024_pct", pct(d["domestic"]["2025"], d["domestic"]["2023"]))
    put("q1178", "total_change_fy2026_vs_fy2024_pct", pct(d["total"]["2025"], d["total"]["2023"]))
    put("q1178", "fy2023_held", False)


def q1179():
    g = {}; s = collections.defaultdict(dict)
    for r in rows("fbos_fiji_electricity_annual"):
        if r["variable"] == "generation":
            g[r["ts_utc"][:4]] = float(r["value"])
        else:
            s[r["entity"].split(":")[-1]][r["ts_utc"][:4]] = float(r["value"])
    for y in sorted(g):
        put("q1179", f"gen_{y}", g[y])
    put("q1179", "change_pct", pct(g["2024"], g["2011"])); put("q1179", "max_year", top(g)); put("q1179", "years", len(g))
    tot = sum(s[k]["2024"] for k in s if k != "efl" and "2024" in s[k])
    put("q1179", "sales_efl_2024", s["efl"]["2024"]); put("q1179", "sales_parts_equal_total", abs(tot - s["efl"]["2024"]) < 500)
    for k in s:
        if k != "efl" and "2024" in s[k]:
            put("q1179", f"sales_{k}_2024", s[k]["2024"]); put("q1179", f"sales_share_{k}_2024", 100 * s[k]["2024"] / tot)
    put("q1179", "sales_2024", tot); put("q1179", "change_2024_vs_2023_pct", pct(g["2024"], g["2023"]))


def q1180():
    d = collections.defaultdict(dict)
    for r in rows("asli_liechtenstein_electricity_annual"):
        d[r["entity"].split(":")[-1]][r["ts_utc"][:4]] = float(r["value"])
    c = d["consumption"]
    put("q1180", "cons_1985", c["1985"]); put("q1180", "cons_2025", c["2025"]); put("q1180", "cons_change_pct", pct(c["2025"], c["1985"]))
    put("q1180", "cons_max_year", top(c)); put("q1180", "cons_max", c[top(c)])
    for k in ("production", "imports", "exports"):
        put("q1180", f"{k}_2025", d[k]["2025"]); put("q1180", f"{k}_1985", d[k]["1985"])
    put("q1180", "imported_share_2025", 100 * d["imports"]["2025"] / c["2025"]); put("q1180", "own_share_2025", 100 * d["production"]["2025"] / c["2025"])
    put("q1180", "own_share_1985", 100 * d["production"]["1985"] / c["1985"])
    put("q1180", "production_change_pct", pct(d["production"]["2025"], d["production"]["1985"]))
    put("q1180", "production_max_year", top(d["production"]))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1161, 1181)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBI.json")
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
    open(os.path.join(HERE, "count_check_bi.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
