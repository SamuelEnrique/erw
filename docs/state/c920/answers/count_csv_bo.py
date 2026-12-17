"""Chain 920, Part BO, route 2: the headline figures of q1281 to q1300 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBO.json).

Written from questions_bo.md and the tables' shapes (runs/c920/explore_bo1.out to explore_bo4.out, read after the questions were
committed) before route 1's code was written. Rounding is left to the sentences.
By rule:
- q1281: EIA's retail sales to homes by state, January to September, over the mean of the nine months' residential customers
  (kWh a home), 2019 and 2026; the 50 states and DC.
- q1282: EIA's average residential price by state (USD a MWh over 10 is cents a kWh), September 2019 and September 2026; the
  states at 20 cents or more.
- q1283: EIA's weekly residential No. 2 heating oil price (the US) against its weekly retail on-highway diesel price (the US),
  the Monday of ISO week 43 of each year from 2012 (19 October in 2026); heating oil less diesel.
- q1284: EIA's Monthly Energy Review consumption by sector as the ERW holds it: commercial and industrial only, no homes.
  Refused by name.
- q1285: EIA's natural gas delivered to residential consumers, the US, January to July of each year from 2001 (MMcf).
- q1286: EIA-861M, July 2026, each utility's residential sales over its residential customers, summed over its states (kWh a
  home); the utilities with 500,000 residential customers or more.
- q1287: NOAA's statewide average temperature (climate divisions), the mean of January to September of each year from 2000,
  the 48 contiguous states and the contiguous US; the states where 2026 is the warmest held.
- q1288: EIA-930's demand by balancing-authority subregion, the hour beginning 6 pm in each parent grid's own time (Eastern for
  ISNE, NYIS and PJM; Central for MISO, ERCO and SWPP; Mountain for SPP West, PNM and Black Hills; Pacific for CISO), the mean of
  1 to 14 December 2026 against 1 to 14 November 2026; the subregions with all 28 hours.
- q1289: AFDC's registrations, the US row, hybrid electric (not plug-in), battery-electric and plug-in hybrid, 2020, 2024, 2025.
- q1290: EIA-860M's planned generators as the ERW sums them (September 2026 file), MW planned to start in 2027, by balancing
  authority and energy source, every status.
- q1291: EIA's crude oil imports from Mexico (thousand barrels a day), the day-weighted mean of January to September of each
  year held, and its share of all crude imports.
- q1292: EIA's crude oil production by basin (thousand barrels a day), the day-weighted mean of January to September, 2025
  and 2026.
- q1293: EIA's natural gas pipeline imports from Canada and exports to Canada (MMcf), January to September, 2019, 2025, 2026.
- q1294: CARB's quarterly cap-and-trade auctions, the current auction's settlement price (USD a tonne of CO2), each November
  from 2019.
- q1295: Statistics Canada's crude oil supply (table 25-10-0063-01), Canada, exports (cubic metres), January to July: the
  table holds 2026 to July. Answered in part.
- q1296: EIA-930 as the ERW balances it (ba_supply_monthly), the seven grids it balances, own generation = demand on all days
  less net imports on all days, January to September, 2019 and 2026.
- q1297: SMARD's monthly file as the ERW holds it gives generation by source and grid load, not cross-border flows: refused
  by name; load and generation beside.
- q1298: REE's balance, the cross-border exchange balance (positive is net imports), January to September of each year from
  2020; net exports are its negative.
- q1299: Eurostat's monthly electricity (nrg_cb_pem), net production from nuclear fuels (N9000), January to August, 2025 and
  2026; the EU countries with nuclear and all sixteen months.
- q1300: IESO's generator output by fuel, hourly, 1 January to 22 October in Ontario's time, each year from 2020; wind over the
  sum of every fuel.
"""
import calendar, collections, csv, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bo_cache.json"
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


# ---------------- BO1. The home in winter
def q1281():
    s = collections.defaultdict(float); c = collections.defaultdict(list); ns = collections.Counter()
    for r in rows("eia_retail_sales_monthly"):
        p = r["entity"].split(":")
        if p[3] == "RES" and p[2] in STATES51 + ("US",) and r["ts_utc"][:4] in ("2019", "2026") and r["ts_utc"][5:7] <= "09" and flt(r["value"]) is not None:
            if r["variable"] == "retail_sales":
                s[(p[2], r["ts_utc"][:4])] += float(r["value"]); ns[(p[2], r["ts_utc"][:4])] += 1
            else:
                c[(p[2], r["ts_utc"][:4])].append(float(r["value"]))
    per = {k: 1000 * s[k] / statistics.mean(c[k]) for k in s if len(c[k]) == 9 and ns[k] == 9}
    st = [x for x in STATES51 if (x, "2019") in per and (x, "2026") in per]
    ch = {x: per[(x, "2026")] - per[(x, "2019")] for x in st}; g = {x: pct(per[(x, "2026")], per[(x, "2019")]) for x in st}
    put("q1281", "states_short", " ".join(x for x in STATES51 if x not in st)); put("q1281", "states", len(st)); put("q1281", "states_more", sum(1 for x in st if ch[x] > 0))
    for i, x in enumerate(order(ch)[:3]):
        put("q1281", f"rise{i + 1}", x); put("q1281", f"rise{i + 1}_kwh", ch[x]); put("q1281", f"rise{i + 1}_pct", g[x]); put("q1281", f"rise{i + 1}_2026", per[(x, "2026")]); put("q1281", f"rise{i + 1}_2019", per[(x, "2019")])
    x = order(ch)[-1]; put("q1281", "fall1", x); put("q1281", "fall1_kwh", ch[x]); put("q1281", "fall1_pct", g[x])
    put("q1281", "most_pct", top(g)); put("q1281", "most_pct_value", g[top(g)])
    put("q1281", "us_2019", per[("US", "2019")]); put("q1281", "us_2026", per[("US", "2026")]); put("q1281", "us_change_pct", pct(per[("US", "2026")], per[("US", "2019")]))
    put("q1281", "oh_2019", per[("OH", "2019")]); put("q1281", "oh_2026", per[("OH", "2026")])


def q1282():
    p = {}
    for r in rows("eia_retail_electricity_prices"):
        q = r["entity"].split(":")
        if q[3] == "RES" and r["ts_utc"][5:7] == "09" and "2019" <= r["ts_utc"][:4] <= "2026" and flt(r["value"]) is not None:
            p[(q[2], r["ts_utc"][:4])] = float(r["value"]) / 10
    for y in [str(x) for x in range(2019, 2027)]:
        hi = sorted(x for x in STATES51 if p.get((x, y), 0) >= 20)
        put("q1282", f"states_20c_{y}", len(hi)); put("q1282", f"states_20c_list_{y}", " ".join(hi)); put("q1282", f"us_{y}", p[("US", y)])
        put("q1282", f"states_held_{y}", sum(1 for x in STATES51 if (x, y) in p))
    d = {x: p[(x, "2026")] for x in STATES51 if (x, "2026") in p}
    put("q1282", "dearest_2026", top(d)); put("q1282", "dearest_2026_c", d[top(d)]); put("q1282", "cheapest_2026", top(d, False)); put("q1282", "cheapest_2026_c", d[top(d, False)])
    put("q1282", "oh_2026", p[("OH", "2026")]); put("q1282", "oh_2019", p[("OH", "2019")])
    put("q1282", "us_change_pct", pct(p[("US", "2026")], p[("US", "2019")]))


def q1283():
    h = {}; dz = {}
    for r in rows("eia_heating_fuel_prices_weekly"):
        if r["entity"] == "eia_heating_price:W_EPD2F_PRS_NUS_DPG" and flt(r["value"]) is not None:
            h[r["ts_utc"][:10]] = float(r["value"])
    for r in rows("eia_retail_fuel_prices"):
        if r["entity"] == "eia:EMD_EPD2D_PTE_NUS_DPG" and flt(r["value"]) is not None:
            dz[r["ts_utc"][:10]] = float(r["value"])
    gap = {}
    for d, v in h.items():
        dd = datetime.date.fromisoformat(d)
        if dd.isocalendar()[1] == 43 and d in dz:
            y = str(dd.year); gap[y] = v - dz[d]
            put("q1283", f"heating_oil_{y}", v); put("q1283", f"diesel_{y}", dz[d]); put("q1283", f"gap_{y}", v - dz[d]); put("q1283", f"date_{y}", d)
    put("q1283", "years", len(gap)); put("q1283", "first_year", min(gap)); put("q1283", "years_heating_dearer", sum(1 for y in gap if gap[y] > 0))
    put("q1283", "widest_year", top(gap)); put("q1283", "widest_gap", gap[top(gap)]); put("q1283", "narrowest_year", top(gap, False)); put("q1283", "narrowest_gap", gap[top(gap, False)])
    put("q1283", "rank_2026_high", order(gap).index("2026") + 1)
    ho = {y: R2["q1283"][f"heating_oil_{y}"] for y in gap}
    put("q1283", "heating_oil_rank_2026_high", order(ho).index("2026") + 1); put("q1283", "heating_oil_change_vs_2025_pct", pct(ho["2026"], ho["2025"]))
    new = max(dz); wk = datetime.date.fromisoformat(new).isocalendar()[1]; put("q1283", "diesel_newest_date", new)
    dn = {}
    for d, v in dz.items():
        dd = datetime.date.fromisoformat(d)
        if dd.isocalendar()[1] == wk and dd.year >= 2012:
            dn[str(dd.year)] = v; put("q1283", f"diesel_newest_week_{dd.year}", v); put("q1283", f"diesel_newest_week_date_{dd.year}", d)
    put("q1283", "diesel_newest_rank_2026_high", order(dn).index("2026") + 1); put("q1283", "diesel_newest_vs_2025_pct", pct(dn["2026"], dn["2025"]))
    put("q1283", "diesel_newest_vs_oct19_pct", pct(dz[new], dz["2026-10-19"]))
    put("q1283", "heating_oil_change_vs_2019_pct", pct(ho["2026"], ho["2019"])); put("q1283", "diesel_change_vs_2025_pct", pct(R2["q1283"]["diesel_2026"], R2["q1283"]["diesel_2025"]))


def q1284():
    put("q1284", "entities", len({r["entity"] for r in rows("eia_sector_energy_consumption_monthly")}))
    put("q1284", "residential_held", any(r["entity"].startswith(("eia:TER", "eia:TNR", "eia:ESR")) for r in rows("eia_sector_energy_consumption_monthly")))


def q1285():
    m = {}
    for r in rows("eia_gas_consumption_state_monthly"):
        if r["entity"] == "eia_gas_consumption:VRS:NUS" and flt(r["value"]) is not None:
            m[r["ts_utc"][:7]] = float(r["value"])
    t = ytd(m, 7)
    put("q1285", "bcf_2026", t["2026"] / 1000); put("q1285", "bcf_2019", t["2019"] / 1000); put("q1285", "bcf_2025", t["2025"] / 1000)
    put("q1285", "years", len(t)); put("q1285", "first_year", min(t))
    rk, mx = ranks(t, "2026"); put("q1285", "rank_2026_high", rk); put("q1285", "most_year", mx); put("q1285", "most_bcf", t[mx] / 1000)
    mn = top(t, False); put("q1285", "least_year", mn); put("q1285", "least_bcf", t[mn] / 1000)
    put("q1285", "change_vs_2019_pct", pct(t["2026"], t["2019"])); put("q1285", "change_vs_2025_pct", pct(t["2026"], t["2025"]))
    put("q1285", "mean_2016_2025_bcf", statistics.mean(t[str(y)] for y in range(2016, 2026)) / 1000)


# ---------------- BO2. The season, the car and the weather
def q1286():
    s = collections.defaultdict(float); c = collections.defaultdict(float); nm = {}
    for r in rows("eia861m_utility_sales_monthly"):
        if r["ts_utc"][:7] == "2026-07" and r["variable"] in ("residential_sales", "residential_customers") and flt(r["value"]) is not None:
            u = r["x_utility_number"]; nm[u] = r["node"]
            (s if r["variable"] == "residential_sales" else c)[u] += float(r["value"])
    big = [u for u in c if c[u] >= 500000 and s[u] > 0]
    k = {u: 1000 * s[u] / c[u] for u in big}; o = order(k)
    put("q1286", "utilities", len(big))
    for i, u in enumerate(o[:3]):
        put("q1286", f"most{i + 1}", u); put("q1286", f"most{i + 1}_name", nm[u]); put("q1286", f"most{i + 1}_kwh", k[u]); put("q1286", f"most{i + 1}_homes", c[u])
    for i, u in enumerate(o[::-1][:3]):
        put("q1286", f"least{i + 1}", u); put("q1286", f"least{i + 1}_name", nm[u]); put("q1286", f"least{i + 1}_kwh", k[u]); put("q1286", f"least{i + 1}_homes", c[u])
    put("q1286", "ratio_most_least", k[o[0]] / k[o[-1]])


def q1287():
    t = collections.defaultdict(dict); nm = {}
    for r in rows("noaa_climdiv_state_monthly"):
        if r["variable"] == "temp_avg" and r["ts_utc"][5:7] <= "09" and flt(r["value"]) is not None:
            t[(r["entity"], r["ts_utc"][:4])][r["ts_utc"][5:7]] = float(r["value"]); nm[r["entity"]] = r["node"]
    ents = sorted(nm)
    mean = {k: statistics.mean(v.values()) for k, v in t.items() if len(v) == 9}
    warmest = []; rk = {}
    for e in ents:
        yy = {y: mean[(e, y)] for (e2, y) in mean if e2 == e}
        if "2026" not in yy:
            continue
        o = order(yy); rk[e] = o.index("2026") + 1
        if e != "noaa_climdiv:110" and rk[e] == 1:
            warmest.append(nm[e])
    put("q1287", "states", sum(1 for e in rk if e != "noaa_climdiv:110")); put("q1287", "states_warmest", len(warmest)); put("q1287", "states_warmest_list", "; ".join(sorted(warmest)))
    put("q1287", "states_top3", sum(1 for e in rk if e != "noaa_climdiv:110" and rk[e] <= 3))
    put("q1287", "us_rank_2026", rk["noaa_climdiv:110"])
    us = {y: mean[("noaa_climdiv:110", y)] for (e2, y) in mean if e2 == "noaa_climdiv:110"}
    put("q1287", "us_2026_f", us["2026"]); put("q1287", "us_warmest_year", top(us)); put("q1287", "us_warmest_f", us[top(us)]); put("q1287", "years", len(us)); put("q1287", "first_year", min(us))
    put("q1287", "oh_rank_2026", rk[[e for e in ents if nm[e] == "Ohio"][0]])


TZ = {"ISNE": "America/New_York", "NYIS": "America/New_York", "PJM": "America/New_York", "MISO": "America/Chicago", "ERCO": "America/Chicago", "SWPP": "America/Chicago",
      "SWPW": "America/Denver", "PNM": "America/Denver", "BHBA": "America/Denver", "CISO": "America/Los_Angeles"}


def q1288():
    v = collections.defaultdict(dict); nm = {}
    for r in rows("eia930_subba_demand_hourly"):
        x = flt(r["value"])
        if x is None:
            continue
        par = r["entity"].split(":")[1]
        t = datetime.datetime.fromisoformat(r["ts_utc"].replace("Z", "+00:00")).astimezone(ZoneInfo(TZ[par]))
        if t.hour == 18 and t.year == 2026 and ((t.month == 11 and t.day <= 14) or (t.month == 12 and t.day <= 14)):
            v[(r["entity"], t.month)][t.day] = x; nm[r["entity"]] = r["node"]
    ok = [e for e in nm if len(v[(e, 11)]) == 14 and len(v[(e, 12)]) == 14]
    nov = {e: statistics.mean(v[(e, 11)].values()) for e in ok}; dec = {e: statistics.mean(v[(e, 12)].values()) for e in ok}
    mw = {e: dec[e] - nov[e] for e in ok}; pc_ = {e: pct(dec[e], nov[e]) for e in ok if nov[e] >= 100}
    put("q1288", "areas", len(ok)); put("q1288", "areas_more", sum(1 for e in ok if mw[e] > 0))
    for i, e in enumerate(order(mw)[:3]):
        put("q1288", f"mw{i + 1}", e); put("q1288", f"mw{i + 1}_name", nm[e]); put("q1288", f"mw{i + 1}_added", mw[e]); put("q1288", f"mw{i + 1}_nov", nov[e]); put("q1288", f"mw{i + 1}_dec", dec[e])
    for i, e in enumerate(order(pc_)[:3]):
        put("q1288", f"pct{i + 1}", e); put("q1288", f"pct{i + 1}_name", nm[e]); put("q1288", f"pct{i + 1}_pct", pc_[e])
    put("q1288", "sum_nov", sum(nov.values())); put("q1288", "sum_dec", sum(dec.values()))


def q1289():
    v = {}
    for r in rows("afdc_vehicle_registrations_annual"):
        if r["entity"] == "afdc_reg:US" and r["variable"] in ("registrations_hev", "registrations_ev", "registrations_phev"):
            v[(r["variable"][14:], r["ts_utc"][:4])] = float(r["value"])
    for k in ("hev", "ev", "phev"):
        for y in ("2020", "2024", "2025"):
            put("q1289", f"{k}_{y}", v[(k, y)])
    put("q1289", "hev_change_pct", pct(v[("hev", "2025")], v[("hev", "2020")])); put("q1289", "hev_over_ev_2025", v[("hev", "2025")] / v[("ev", "2025")])
    put("q1289", "hev_over_ev_2020", v[("hev", "2020")] / v[("ev", "2020")])
    put("q1289", "hev_added", v[("hev", "2025")] - v[("hev", "2020")]); put("q1289", "ev_added", v[("ev", "2025")] - v[("ev", "2020")])
    put("q1289", "hev_added_2025", v[("hev", "2025")] - v[("hev", "2024")]); put("q1289", "ev_added_2025", v[("ev", "2025")] - v[("ev", "2024")])


def q1290():
    mw = collections.defaultdict(float); n = collections.defaultdict(float); src = collections.defaultdict(float)
    for r in rows("generator_pipeline_by_grid"):
        if r["ts_utc"][:7] == "2026-09" and r["x_planned_year"] == "2027" and len(r["entity"].split(":")) == 6 and flt(r["value"]) is not None:
            if r["variable"] == "planned_mw":
                mw[r["x_ba"]] += float(r["value"]); src[(r["x_ba"], r["x_energy_source"])] += float(r["value"])
            if r["variable"] == "planned_count":
                n[r["x_ba"]] += float(r["value"])
    o = order(mw)
    for i, b in enumerate(o[:3]):
        put("q1290", f"rank{i + 1}", b); put("q1290", f"rank{i + 1}_mw", mw[b]); put("q1290", f"rank{i + 1}_count", n[b])
        ss = {k[1]: x for k, x in src.items() if k[0] == b}
        for j, k in enumerate(order(ss)[:3]):
            put("q1290", f"rank{i + 1}_src{j + 1}", k); put("q1290", f"rank{i + 1}_src{j + 1}_mw", ss[k])
    put("q1290", "us_mw", sum(mw.values())); put("q1290", "us_count", sum(n.values())); put("q1290", "grids", len(mw))
    put("q1290", "rank1_share", 100 * mw[o[0]] / sum(mw.values()))


# ---------------- BO3. Plants, fuel and money
def q1291():
    mx = {}; al = {}
    for r in rows("eia_crude_imports_by_country"):
        if r["entity"] in ("eia:MCRIMUSMX2", "eia:MCRIMUS2") and flt(r["value"]) is not None:
            (mx if r["entity"] == "eia:MCRIMUSMX2" else al)[r["ts_utc"][:7]] = float(r["value"])
    t = ytd_rate(mx, 9); a = ytd_rate(al, 9)
    put("q1291", "kbd_2026", t["2026"]); put("q1291", "kbd_2019", t["2019"]); put("q1291", "kbd_2025", t["2025"]); put("q1291", "years", len(t)); put("q1291", "first_year", min(t))
    rk, top_y = ranks(t, "2026", high=False); put("q1291", "rank_2026_low", rk); put("q1291", "least_year", top_y)
    m = top(t); put("q1291", "most_year", m); put("q1291", "most_kbd", t[m])
    put("q1291", "share_2026", 100 * t["2026"] / a["2026"]); put("q1291", "share_2019", 100 * t["2019"] / a["2019"])
    put("q1291", "change_vs_2019_pct", pct(t["2026"], t["2019"]))


def q1292():
    m = collections.defaultdict(dict); nm = {}
    for r in rows("eia_basin_production_monthly"):
        if r["variable"] == "crude_production" and flt(r["value"]) is not None:
            m[r["entity"]][r["ts_utc"][:7]] = float(r["value"]); nm[r["entity"]] = r["node"].replace("Crude Oil Production: ", "")
    t = {e: ytd_rate(v, 9) for e, v in m.items()}
    ch = {e: t[e]["2026"] - t[e]["2025"] for e in t}
    for i, e in enumerate(order(ch, False)):
        put("q1292", f"rank{i + 1}", nm[e]); put("q1292", f"rank{i + 1}_kbd_change", ch[e]); put("q1292", f"rank{i + 1}_pct", pct(t[e]["2026"], t[e]["2025"]))
        put("q1292", f"rank{i + 1}_kbd_2026", t[e]["2026"]); put("q1292", f"rank{i + 1}_kbd_2025", t[e]["2025"])
    put("q1292", "total_2026", sum(t[e]["2026"] for e in t)); put("q1292", "total_2025", sum(t[e]["2025"] for e in t)); put("q1292", "basins", len(t))


def q1293():
    m = collections.defaultdict(dict)
    for r in rows("eia_gas_trade_monthly"):
        if r["entity"] in ("eia:N9102CN2", "eia:N9132CN2") and flt(r["value"]) is not None:
            m[r["entity"]][r["ts_utc"][:7]] = float(r["value"])
    imp = ytd(m["eia:N9102CN2"], 9); exp = ytd(m["eia:N9132CN2"], 9)
    for y in ("2019", "2025", "2026"):
        put("q1293", f"imports_bcf_{y}", imp[y] / 1000); put("q1293", f"exports_bcf_{y}", exp[y] / 1000); put("q1293", f"net_bcf_{y}", (imp[y] - exp[y]) / 1000)
    put("q1293", "imports_change_pct", pct(imp["2026"], imp["2019"])); put("q1293", "exports_change_pct", pct(exp["2026"], exp["2019"]))
    put("q1293", "net_change_pct", pct(imp["2026"] - exp["2026"], imp["2019"] - exp["2019"]))
    put("q1293", "years", len(imp)); put("q1293", "net_most_year", top({y: imp[y] - exp[y] for y in imp}))


def q1294():
    p = {}; sold = {}; off = {}
    for r in rows("carb_auction_allowance_prices"):
        if r["entity"] == "carb:current_auction" and r["ts_utc"][5:7] == "11" and r["ts_utc"][:4] >= "2019":
            d = {"settlement_price": p, "allowances_sold": sold, "allowances_offered": off}[r["variable"]]
            d[r["ts_utc"][:4]] = float(r["value"])
    for y in sorted(p):
        put("q1294", f"price_{y}", p[y]); put("q1294", f"sold_share_{y}", 100 * sold[y] / off[y])
    put("q1294", "change_vs_2019_pct", pct(p["2026"], p["2019"])); put("q1294", "change_vs_2025_pct", pct(p["2026"], p["2025"]))
    put("q1294", "highest_year", top(p)); put("q1294", "highest", p[top(p)]); put("q1294", "auctions", len(p))


def q1295():
    m = collections.defaultdict(dict)
    for r in rows("statcan_oil_gas_supply_monthly"):
        if r["entity"] == "statcan_oil:ca" and r["variable"] in ("exports", "export_to_the_united_states", "crude_oil_production") and flt(r["value"]) is not None:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    e = ytd(m["exports"], 7); u = ytd(m["export_to_the_united_states"], 7); pr = ytd(m["crude_oil_production"], 7)
    for y in ("2019", "2025", "2026"):
        put("q1295", f"exports_m3_{y}", e[y]); put("q1295", f"to_us_share_{y}", 100 * u[y] / e[y]); put("q1295", f"export_share_of_production_{y}", 100 * e[y] / pr[y])
        put("q1295", f"exports_m3_per_day_{y}", e[y] / sum(days(f"{y}-{mm:02d}") for mm in range(1, 8)))
    put("q1295", "change_vs_2019_pct", pct(e["2026"], e["2019"])); put("q1295", "change_vs_2025_pct", pct(e["2026"], e["2025"]))
    put("q1295", "years", len(e)); put("q1295", "rank_2026_high", ranks(e, "2026")[0])


# ---------------- BO4. Grids at home and abroad
def q1296():
    d = collections.defaultdict(dict); b = collections.defaultdict(dict)
    for r in rows("ba_supply_monthly"):
        if r["x_to_ba"] == "" and r["variable"] in ("demand_all_days_mwh", "balance_all_days_mwh") and flt(r["value"]) is not None:
            (d if r["variable"] == "demand_all_days_mwh" else b)[r["entity"]][r["ts_utc"][:7]] = float(r["value"])
    g = {}
    for e in d:
        gen = {k: d[e][k] - b[e][k] for k in d[e] if k in b[e]}
        t = ytd(gen, 9)
        if "2019" in t and "2026" in t:
            g[e] = t
    ch = {e: g[e]["2026"] - g[e]["2019"] for e in g}; p = {e: pct(g[e]["2026"], g[e]["2019"]) for e in g}
    for i, e in enumerate(order(ch)):
        put("q1296", f"rank{i + 1}", e); put("q1296", f"rank{i + 1}_twh_change", ch[e] / 1e6); put("q1296", f"rank{i + 1}_pct", p[e])
        put("q1296", f"rank{i + 1}_twh_2026", g[e]["2026"] / 1e6); put("q1296", f"rank{i + 1}_twh_2019", g[e]["2019"] / 1e6)
    put("q1296", "grids", len(g)); put("q1296", "fastest_pct", top(p)); put("q1296", "fastest_pct_value", p[top(p)])


def q1297():
    m = collections.defaultdict(dict)
    for r in rows("smard_germany_monthly"):
        if flt(r["value"]) is not None:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    put("q1297", "trade_held", any("import" in k or "export" in k for k in m))
    load = ytd(m["grid_load"], 9)
    gen = {}
    for k, v in m.items():
        if k.startswith("generation_"):
            for ym, x in v.items():
                gen[ym] = gen.get(ym, 0) + x
    g = ytd(gen, 9)
    for y in ("2019", "2026"):
        put("q1297", f"load_twh_{y}", load[y] / 1e6); put("q1297", f"generation_twh_{y}", g[y] / 1e6)


def q1298():
    m = {}
    for r in rows("ree_spain_balance_monthly"):
        if r["variable"] == "cross_border_exchange_balance" and flt(r["value"]) is not None:
            m[r["ts_utc"][:7]] = float(r["value"])
    t = ytd(m, 9)
    for y in sorted(t):
        put("q1298", f"net_exports_twh_{y}", -t[y] / 1e6)
    ne = {y: -t[y] for y in t}
    put("q1298", "most_year", top(ne)); put("q1298", "years", len(t)); put("q1298", "years_exporting", sum(1 for y in ne if ne[y] > 0))
    put("q1298", "rank_2026_high", order(ne).index("2026") + 1)


def q1299():
    v = {}; fl = {}
    for r in rows("eurostat_electricity_monthly"):
        if r["variable"] == "net_production:N9000" and r["x_geo_code"] in EU27 and r["ts_utc"][:4] in ("2025", "2026") and r["ts_utc"][5:7] <= "08" and flt(r["value"]) is not None:
            v[(r["x_geo_code"], r["ts_utc"][:7])] = float(r["value"]); fl[(r["x_geo_code"], r["ts_utc"][:7])] = r["x_flag"]
    t = {}
    for g in EU27:
        a = [v.get((g, f"{y}-{mm:02d}")) for y in ("2025", "2026") for mm in range(1, 9)]
        if all(x is not None for x in a):
            t[g] = (sum(a[:8]), sum(a[8:]))
    nuc = {g: x for g, x in t.items() if x[0] > 0 or x[1] > 0}
    ch = {g: nuc[g][1] - nuc[g][0] for g in nuc}
    for i, g in enumerate(order(ch)[:3]):
        put("q1299", f"rank{i + 1}", g); put("q1299", f"rank{i + 1}_twh_change", ch[g] / 1e6); put("q1299", f"rank{i + 1}_twh_2026", nuc[g][1] / 1e6); put("q1299", f"rank{i + 1}_twh_2025", nuc[g][0] / 1e6)
        put("q1299", f"rank{i + 1}_pct", pct(nuc[g][1], nuc[g][0]))
    g = order(ch)[-1]; put("q1299", "fall1", g); put("q1299", "fall1_twh_change", ch[g] / 1e6)
    put("q1299", "countries", len(nuc)); put("q1299", "eu_twh_2026", sum(x[1] for x in nuc.values()) / 1e6); put("q1299", "eu_twh_2025", sum(x[0] for x in nuc.values()) / 1e6)
    put("q1299", "flagged_2026", sum(1 for (gg, ym), f_ in fl.items() if gg in nuc and ym[:4] == "2026" and f_))


def q1300():
    s = collections.defaultdict(float)
    tz = ZoneInfo("America/Toronto")
    for r in rows("ieso_generation_fuel_hourly"):
        if not r["variable"].startswith("generation_"):
            continue
        x = flt(r["value"])
        if x is None:
            continue
        t = datetime.datetime.fromisoformat(r["ts_utc"].replace("Z", "+00:00")).astimezone(tz)
        if (t.month, t.day) <= (10, 22):
            s[(str(t.year), r["variable"])] += x
    yrs = sorted({y for y, _ in s if y >= "2020"})
    for y in yrs:
        tot = sum(x for (yy, k), x in s.items() if yy == y)
        put("q1300", f"wind_share_{y}", 100 * s[(y, "generation_wind")] / tot); put("q1300", f"wind_twh_{y}", s[(y, "generation_wind")] / 1e6); put("q1300", f"total_twh_{y}", tot / 1e6)
        put("q1300", f"gas_share_{y}", 100 * s[(y, "generation_gas")] / tot); put("q1300", f"nuclear_share_{y}", 100 * s[(y, "generation_nuclear")] / tot)
    w = {y: R2["q1300"][f"wind_share_{y}"] for y in yrs}
    put("q1300", "years", len(yrs)); put("q1300", "most_year", top(w)); put("q1300", "least_year", top(w, False)); put("q1300", "rank_2026_high", order(w).index("2026") + 1)


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1281, 1301)}
def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBO.json")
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
    open(os.path.join(HERE, "count_check_bo.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
