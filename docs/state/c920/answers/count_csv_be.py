"""Chain 920, Part BE, route 2: the headline figures of q1081 to q1100 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBE.json).

Written from questions_be.md and the tables' shapes (runs/c920/shapes_be1.txt, shapes_be2.txt, probe_be1.txt to probe_be3.txt,
read after the questions were committed) before route 1's code was written. Rounding is left to the sentences.
Refused as asked, by name:
- q1090: eia_refinery_capacity_annual holds the US, its districts and its states, not single refineries; the states given.
- q1091: owid_ember_electricity_annual holds each country's demand and emissions, not its sources; demand's growth given
  (countries of 100 TWh or more in 2024).
Answered in part, by name:
- q1094: ILR's imports are held by year (to 2025); the months hold withdrawals by class of customer, January to June given.
- q1098: EIA's international CO2 ends in 2024; 2023 to 2024 given, countries only (EIA's x_area country).
- q1100: USEER's states are held for 2025 only; the US for 2024 and 2025 (the national sectors fuels, epg, td, storage,
  ee, mvcp summed; a state's fuels, epg, tds, ee, mvcp).
- q1093: Eurostat's 2025 holds the EU27 total alone (provisional); the countries for 2024.
And by rule:
- q1081: Central time (the US daylight rule), 1 October to 15 December 2026, quarter-hours above USD 1,000 a MWh; ERCOT's
  hubs and its hub averages.
- q1082: the mean of each grid's daily mean temperature, 1 September to 5 November, years holding 60 days or more.
- q1083: CPC's ONI, the JJA season (June to August).
- q1084: the states, DC and Puerto Rico that report every month January to May of 2020 to 2026, gallons taxed; Georgia left
  out by name (its fuel tax holidays of 2022 and 2026: April 2026 holds 3,968,272 gallons taxed).
- q1085: weeks ending 1 September to 16 October, the mean of EIA's weekly crude input; over operable capacity the same weeks.
- q1087: EIA-860M's entity, which is the company that reports the plant, often a project company; names not merged.
  IPX Power USA, LLC, first held in September, carries ERCOT and CAISO batteries held in August by Intersect USA, LLC and
  IP Easley, LLC: the MW carried over and the MW new are given.
- q1088: water years October to September, net generation.
- q1089: federal onshore by state, offshore by region apart; Mixed Exploratory and Native American land left out.

Usage: python count_csv_be.py [--only q1081,q1082,...]   Writes count_check_be.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_be_cache.json).
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_be_cache.json"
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


EU27C = ("AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL",
         "PL", "PT", "RO", "SE", "SI", "SK")


def flt(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def central(ts):
    """a UTC timestamp 'YYYY-MM-DDTHH:MM:SSZ' as the US Central local date-time string, by the US daylight rule of 2007 on."""
    import datetime
    t = datetime.datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")
    y = t.year
    mar = datetime.datetime(y, 3, 8 + (6 - datetime.date(y, 3, 8).weekday()) % 7, 8)    # second Sunday of March, 2 am CST = 08:00 UTC
    nov = datetime.datetime(y, 11, 1 + (6 - datetime.date(y, 11, 1).weekday()) % 7, 7)  # first Sunday of November, 2 am CDT = 07:00 UTC
    off = 5 if mar <= t < nov else 6
    return (t - datetime.timedelta(hours=off)).strftime("%Y-%m-%d %H:%M")


# ---------------- BE1. America this autumn
def q1081():
    hubs = ("HB_HOUSTON", "HB_NORTH", "HB_PAN", "HB_SOUTH", "HB_WEST", "HB_HUBAVG", "HB_BUSAVG")
    n = collections.Counter(); hi = collections.Counter(); neg = collections.Counter(); mx = {}
    for r in rows("ercot_rtm_node_prices"):
        h = r["entity"].split(":")[1]
        if h not in hubs or not r["value"]:
            continue
        c = central(r["ts_utc"])
        if not ("2026-10-01" <= c[:10] <= "2026-12-15"):
            continue
        v = float(r["value"]); m = c[:7]
        n[h] += 1
        if v > 1000:
            hi[h] += 1; hi[(h, m)] += 1
        if h not in mx or v > mx[h][0] or (v == mx[h][0] and c < mx[h][1]):
            mx[h] = (v, c)
    for h in hubs:
        put("q1081", f"{h}_quarter_hours", n[h]); put("q1081", f"{h}_above_1000", hi[h])
        for m in ("2026-10", "2026-11", "2026-12"):
            put("q1081", f"{h}_above_1000_{m}", hi[(h, m)])
        put("q1081", f"{h}_max", mx[h][0]); put("q1081", f"{h}_max_central", mx[h][1])
    t = max(hubs, key=lambda h: (hi[h], h)); put("q1081", "most_spikes_hub", t)
    put("q1081", "any_above_1000", sum(hi[h] for h in hubs))


def q1082():
    t = collections.defaultdict(list)
    for r in rows("noaa_grid_weather_daily"):
        if r["variable"] == "temperature_f" and r["value"] and "09-01" <= r["ts_utc"][5:10] <= "11-05":
            t[(r["entity"].split(":")[1], r["ts_utc"][:4])].append(float(r["value"]))
    gs = sorted({g for g, _ in t}); ys = sorted({y for _, y in t})
    res = {}
    for g in gs:
        m = {y: sum(t[(g, y)]) / len(t[(g, y)]) for y in ys if len(t[(g, y)]) >= 60}
        for y in sorted(m):
            put("q1082", f"{g}_mean_f_{y}", m[y]); put("q1082", f"{g}_days_{y}", len(t[(g, y)]))
        put("q1082", f"{g}_rank_2026", ranks(m, "2026")[0]); put("q1082", f"{g}_warmest_year", ranks(m, "2026")[1]); put("q1082", f"{g}_years", len(m))
        res[g] = m["2026"] - sum(v for y, v in m.items() if y != "2026") / (len(m) - 1)
        put("q1082", f"{g}_vs_mean_f", res[g])
    put("q1082", "first_year", ys[0])
    w = [g for g in gs if R2["q1082"][f"{g}_rank_2026"] == 1]
    put("q1082", "warmest_in_2026", ",".join(w))
    b = max(gs, key=lambda g: (res[g], g)); put("q1082", "most_above_mean", b); put("q1082", "most_above_mean_f", res[b])


def q1083():
    v = {}; s = {}
    for r in rows("noaa_cpc_oni_monthly"):
        if r["variable"] == "oni_anomaly" and r["value"]:
            v[r["ts_utc"][:7]] = float(r["value"]); s[r["ts_utc"][:7]] = r["x_season"]
    jja = {k[:4]: x for k, x in v.items() if s[k] == "JJA"}
    put("q1083", "jja_2026", jja["2026"]); put("q1083", "jja_2025", jja["2025"]); put("q1083", "jja_years", len(jja)); put("q1083", "jja_first", min(jja))
    put("q1083", "jja_rank_warm_2026", ranks(jja, "2026")[0]); put("q1083", "jja_warmest_year", ranks(jja, "2026")[1]); put("q1083", "jja_warmest", jja[ranks(jja, "2026")[1]])
    put("q1083", "jja_rank_cool_2026", ranks(jja, "2026", high=False)[0])
    last = max(v); put("q1083", "last_season", s[last]); put("q1083", "last_month", last); put("q1083", "last_value", v[last])
    for k in sorted(v):
        if k >= "2025-01":
            put("q1083", f"oni_{k}", v[k])
    put("q1083", "jja_years_warmer", sum(1 for y in jja if jja[y] > jja["2026"]))


def q1084():
    g = collections.defaultdict(dict)
    for r in rows("fhwa_motor_fuel_monthly"):
        if r["variable"] == "gasoline_volume" and r["value"] and r["ts_utc"][5:7] <= "05":
            g[r["entity"].split(":")[1]][r["ts_utc"][:7]] = float(r["value"])
    ys = [str(y) for y in range(2020, 2027)]
    keep = sorted(s for s, d in g.items() if s != "GA" and all(f"{y}-{m:02d}" in d for y in ys for m in range(1, 6)))
    put("q1084", "places", len(keep)); put("q1084", "places_left_out", ",".join(sorted(set(g) - set(keep))))
    for k in ("2025-03", "2025-04", "2025-05", "2026-03", "2026-04", "2026-05"):
        put("q1084", f"ga_gal_{k}", g["GA"][k])
    t = {y: sum(g[s][f"{y}-{m:02d}"] for s in keep for m in range(1, 6)) for y in ys}
    series_years("q1084", t, "gal")
    put("q1084", "change_pct", pct(t["2026"], t["2025"])); put("q1084", "rank_2026", ranks(t, "2026")[0]); put("q1084", "max_year", ranks(t, "2026")[1]); put("q1084", "min_year", ranks(t, "2026", high=False)[1])


def q1085():
    w = collections.defaultdict(dict)
    for r in rows("eia_refinery_weekly"):
        e = r["entity"].split(":")[1]
        if e in ("WCRRIUS2", "WOCLEUS2") and r["value"] and "09-01" <= r["ts_utc"][5:10] <= "10-16":
            w[e][r["ts_utc"][:10]] = float(r["value"])
    ys = sorted({k[:4] for k in w["WCRRIUS2"]})
    m = {}; u = {}
    for y in ys:
        ks = [k for k in w["WCRRIUS2"] if k[:4] == y]
        m[y] = sum(w["WCRRIUS2"][k] for k in ks) / len(ks)
        put("q1085", f"crude_kbd_{y}", m[y]); put("q1085", f"weeks_{y}", len(ks))
        kc = [k for k in ks if k in w["WOCLEUS2"]]
        if kc:
            u[y] = 100 * sum(w["WCRRIUS2"][k] for k in kc) / sum(w["WOCLEUS2"][k] for k in kc)
            put("q1085", f"crude_over_capacity_pct_{y}", u[y])
    put("q1085", "first_year", ys[0]); put("q1085", "years", len(ys))
    put("q1085", "change_pct", pct(m["2026"], m["2025"])); put("q1085", "rank_2026", ranks(m, "2026")[0]); put("q1085", "max_year", ranks(m, "2026")[1])


def q1086():
    m = {}
    for r in rows("eia_petroleum_stocks_monthly"):
        if r["entity"] == "eia_petroleum_stocks:MGTSTUS1" and r["value"] and r["ts_utc"][5:7] == "07":
            m[r["ts_utc"][:4]] = float(r["value"])
    series_years("q1086", m, "kbbl_july")
    put("q1086", "change_pct", pct(m["2026"], m["2025"])); put("q1086", "rank_low_2026", ranks(m, "2026", high=False)[0]); put("q1086", "min_year", ranks(m, "2026", high=False)[1])
    put("q1086", "max_year", ranks(m, "2026")[1])


# ---------------- BE2. What America has built
def q1087():
    mw = collections.defaultdict(dict); nm = {}; gm = collections.defaultdict(dict)
    for r in rows("storage_owners_monthly"):
        if r["variable"] == "us_operating_mw" and r["entity"].startswith("eia860:utility:") and r["value"]:
            mw[r["entity"]][r["ts_utc"][:7]] = float(r["value"]); nm[r["entity"]] = r["x_owner"]
        elif r["variable"] in ("caiso_operating_mw", "ercot_operating_mw") and r["entity"].startswith("eia860:utility:") and r["value"] and r["ts_utc"][:7] in ("2026-08", "2026-10"):
            gm[r["x_owner"]][(r["variable"][:5], r["ts_utc"][:7])] = float(r["value"])
        if r["variable"].endswith("_operating_mw") and not r["variable"].startswith("us_") and r["entity"].startswith("eia860:utility:") and r["value"] and r["ts_utc"][:7] in ("2026-08", "2026-10"):
            gm[r["entity"]][(r["variable"][:-len("_operating_mw")], r["ts_utc"][:7])] = float(r["value"])
    add = {e: d.get("2026-10", 0.0) - d.get("2026-08", 0.0) for e, d in mw.items()}
    o = sorted(add, key=lambda e: (-add[e], e))
    for i, e in enumerate(o[:3]):
        put("q1087", f"top{i + 1}", nm[e]); put("q1087", f"top{i + 1}_added_mw", add[e])
        for (gr, m), v in sorted(gm[e].items()):
            put("q1087", f"top{i + 1}_{gr}_mw_{m}", v)
        put("q1087", f"top{i + 1}_mw_2026_08", mw[e].get("2026-08", 0.0)); put("q1087", f"top{i + 1}_mw_2026_10", mw[e].get("2026-10", 0.0))
    left = sorted(nm[e] for e in mw if mw[e].get("2026-08", 0.0) > 0 and mw[e].get("2026-10", 0.0) == 0)
    put("q1087", "left_owners", "; ".join(left)); put("q1087", "left_mw", sum(mw[e]["2026-08"] for e in mw if mw[e].get("2026-08", 0.0) > 0 and mw[e].get("2026-10", 0.0) == 0))
    for o, k in (("IPX Power USA, LLC", "ipx"), ("Intersect USA, LLC", "intersect"), ("IP Easley, LLC", "easley")):
        for gr in ("caiso", "ercot"):
            for m in ("2026-08", "2026-10"):
                put("q1087", f"{k}_{gr}_mw_{m}", gm[o].get((gr, m), 0.0))
    c = R2["q1087"]
    put("q1087", "ipx_carried_mw", min(c["ipx_ercot_mw_2026-10"], c["intersect_ercot_mw_2026-08"] + c["easley_ercot_mw_2026-08"])
        + min(c["ipx_caiso_mw_2026-10"], c["intersect_caiso_mw_2026-08"] + c["easley_caiso_mw_2026-08"]))
    put("q1087", "ipx_new_mw", c["top1_added_mw"] - c["ipx_carried_mw"] if c["top1"] == "IPX Power USA, LLC" else 0.0)
    put("q1087", "owners", len(mw)); put("q1087", "owners_added", sum(1 for e in add if add[e] > 0))
    put("q1087", "added_total_mw", sum(add.values()))
    put("q1087", "total_mw_2026_10", sum(d.get("2026-10", 0.0) for d in mw.values())); put("q1087", "total_mw_2026_08", sum(d.get("2026-08", 0.0) for d in mw.values()))


def q1088():
    g = {}; cap = {}
    for r in rows("usbr_hydropower_monthly"):
        if r["entity"] == "usbr_plant:glen_canyon" and r["value"]:
            if r["variable"] == "net_generation":
                g[r["ts_utc"][:7]] = float(r["value"])
            elif r["variable"] == "installed_capacity":
                cap[r["ts_utc"][:7]] = float(r["value"])
    wy = {}
    for y in range(2014, 2026):
        ks = [f"{y - 1}-{m:02d}" for m in range(10, 13)] + [f"{y}-{m:02d}" for m in range(1, 10)]
        if all(k in g for k in ks):
            wy[str(y)] = sum(g[k] for k in ks)
    series_years("q1088", wy, "net_mwh_wy")
    put("q1088", "change_pct", pct(wy["2025"], wy["2024"])); put("q1088", "rank_low_2025", ranks(wy, "2025", high=False)[0]); put("q1088", "max_year", ranks(wy, "2025")[1])
    put("q1088", "vs_max_pct", pct(wy["2025"], wy[ranks(wy, "2025")[1]])); put("q1088", "capacity_mw_2025_09", cap["2025-09"])


def q1089():
    s = collections.Counter()
    for r in rows("onrr_production_annual"):
        if r["x_land_class"] == "Federal" and r["x_product"] == "Gas (mcf)" and r["value"] and r["ts_utc"][:4] in ("2024", "2025"):
            k = r["x_state"] if r["x_land_category"] == "Onshore" else "offshore:" + r["x_offshore_region"]
            s[(k, r["ts_utc"][:4])] += float(r["value"])
    ks = sorted({k for k, _ in s})
    for k in ks:
        for y in ("2024", "2025"):
            put("q1089", f"{k}_mcf_{y}", s[(k, y)])
    for y in ("2024", "2025"):
        put("q1089", f"total_mcf_{y}", sum(s[(k, y)] for k in ks))
    on = [k for k in ks if not k.startswith("offshore:")]
    o = sorted(on, key=lambda k: (-s[(k, "2025")], k))
    for i, k in enumerate(o[:3]):
        put("q1089", f"top{i + 1}", k); put("q1089", f"top{i + 1}_change_pct", pct(s[(k, "2025")], s[(k, "2024")]))
        put("q1089", f"top{i + 1}_share_pct", 100 * s[(k, "2025")] / R2["q1089"]["total_mcf_2025"])
    put("q1089", "total_change_pct", pct(R2["q1089"]["total_mcf_2025"], R2["q1089"]["total_mcf_2024"]))


def q1090():
    put("q1090", "refused", "eia_refinery_capacity_annual holds the US, its districts and its states, not single refineries")
    c = {}; n = {}
    for r in rows("eia_refinery_capacity_annual"):
        if r["ts_utc"][:4] == "2026" and r["variable"] == "capacity_per_calendar_day" and "Operable Atmospheric Crude Oil Distillation Capacity" in r["node"] and r["value"] \
                and (r["geo"] == "US" and r["node"].startswith("U.S.") or r["geo"].startswith("US-")):
            c[r["geo"]] = float(r["value"])
    put("q1090", "us_kbd", c["US"])
    st = [k for k in c if k != "US"]
    o = sorted(st, key=lambda k: (-c[k], k))
    for i, k in enumerate(o[:3]):
        put("q1090", f"top{i + 1}", k); put("q1090", f"top{i + 1}_kbd", c[k]); put("q1090", f"top{i + 1}_share_pct", 100 * c[k] / c["US"])
    put("q1090", "states_with_capacity", sum(1 for k in st if c[k] > 0))


# ---------------- BE3. The world's power
def q1091():
    put("q1091", "refused", "owid_ember_electricity_annual holds each country's electricity demand and emissions, not its sources")
    d = collections.defaultdict(dict); nm = {}
    for r in rows("owid_ember_electricity_annual"):
        if r["variable"] == "electricity_demand" and r["value"] and len(r["entity"].split(":")[1]) == 3 and r["entity"].split(":")[1].isupper():
            d[r["entity"].split(":")[1]][r["ts_utc"][:4]] = float(r["value"]); nm[r["entity"].split(":")[1]] = r["node"]
    big = [k for k in d if d[k].get("2024", 0) >= 100e6 and "2025" in d[k]]
    g = {k: pct(d[k]["2025"], d[k]["2024"]) for k in big}
    o = sorted(big, key=lambda k: (-g[k], k))
    for i, k in enumerate(o[:3]):
        put("q1091", f"grew{i + 1}", nm[k]); put("q1091", f"grew{i + 1}_pct", g[k]); put("q1091", f"grew{i + 1}_twh_2025", d[k]["2025"] / 1e6)
    put("q1091", "countries_over_100twh", len(big))
    w = {}
    for r in rows("owid_ember_electricity_annual"):
        if r["entity"] == "owid_energy:world" and r["variable"] == "electricity_demand" and r["value"]:
            w[r["ts_utc"][:4]] = float(r["value"])
    put("q1091", "world_twh_2025", w["2025"] / 1e6); put("q1091", "world_change_pct", pct(w["2025"], w["2024"]))


def q1092():
    p = collections.defaultdict(dict)
    for r in rows("eurostat_ev_recharging_annual"):
        if r["variable"] == "recharging_points" and r["value"]:
            p[r["entity"].split(":")[1]][r["ts_utc"][:4]] = float(r["value"])
    eu = [k for k in p if (k if k != "GR" else "EL") in EU27C and "2024" in p[k] and "2025" in p[k]]
    add = {k: p[k]["2025"] - p[k]["2024"] for k in eu}
    o = sorted(eu, key=lambda k: (-add[k], k))
    for i, k in enumerate(o[:3]):
        put("q1092", f"top{i + 1}", k); put("q1092", f"top{i + 1}_added", add[k]); put("q1092", f"top{i + 1}_points_2025", p[k]["2025"]); put("q1092", f"top{i + 1}_change_pct", pct(p[k]["2025"], p[k]["2024"]))
    put("q1092", "eu_countries_both_years", len(eu)); put("q1092", "eu_added", sum(add.values())); put("q1092", "eu_points_2025", sum(p[k]["2025"] for k in eu))
    put("q1092", "eu_change_pct", pct(sum(p[k]["2025"] for k in eu), sum(p[k]["2024"] for k in eu)))


def q1093():
    h = collections.defaultdict(dict)
    for r in rows("eurostat_renewable_shares_annual"):
        if r["variable"] == "renewable_share_heating_cooling" and r["value"]:
            h[r["x_geo_code"]][r["ts_utc"][:4]] = float(r["value"])
    eu = [k for k in h if k in EU27C and "2024" in h[k]]
    o = sorted(eu, key=lambda k: (-h[k]["2024"], k))
    for i, k in enumerate(o[:3]):
        put("q1093", f"top{i + 1}", k); put("q1093", f"top{i + 1}_pct_2024", h[k]["2024"])
    lo = sorted(eu, key=lambda k: (h[k]["2024"], k))
    for i, k in enumerate(lo[:3]):
        put("q1093", f"low{i + 1}", k); put("q1093", f"low{i + 1}_pct_2024", h[k]["2024"])
    put("q1093", "eu_members", len(eu))
    e = h.get("EU27_2020", {})
    for y in ("2014", "2024", "2025"):
        if y in e:
            put("q1093", f"eu27_pct_{y}", e[y])


def q1094():
    put("q1094", "refused_in_part", "ilr_luxembourg_electricity holds imports by year only; the months hold withdrawals by class of customer")
    imp = collections.Counter(); exp = collections.Counter(); wd = collections.defaultdict(dict)
    for r in rows("ilr_luxembourg_electricity"):
        if r["freq"] == "P1Y" and r["variable"] == "import" and r["value"]:
            imp[r["ts_utc"][:4]] += float(r["value"])
        if r["freq"] == "P1Y" and r["variable"] == "export" and r["value"]:
            exp[r["ts_utc"][:4]] += float(r["value"])
        if r["freq"] == "P1M" and r["variable"] == "withdrawal" and r["value"]:
            wd[r["entity"]][r["ts_utc"][:7]] = float(r["value"])
    ys = sorted(imp)
    for y in ys:
        put("q1094", f"imports_mwh_{y}", imp[y]); put("q1094", f"exports_mwh_{y}", exp[y])
        ks = [f"{y}-{m:02d}" for m in range(1, 13)]
        if all(k in d for d in wd.values() for k in ks):
            w = sum(d[k] for d in wd.values() for k in ks)
            put("q1094", f"withdrawals_mwh_{y}", w); put("q1094", f"imports_share_pct_{y}", 100 * imp[y] / w)
    put("q1094", "last_year", ys[-1]); put("q1094", "first_year", ys[0])
    h1 = {}
    for y in sorted({k[:4] for d in wd.values() for k in d}):
        ks = [f"{y}-{m:02d}" for m in range(1, 7)]
        if all(k in d for d in wd.values() for k in ks):
            h1[y] = sum(d[k] for d in wd.values() for k in ks)
    for y in sorted(h1):
        put("q1094", f"withdrawals_h1_mwh_{y}", h1[y])
    put("q1094", "withdrawals_h1_change_pct", pct(h1["2026"], h1["2025"]))


def q1095():
    m = {}
    for r in rows("statat_austria_electricity_monthly"):
        if r["entity"] == "statat_mele:at:solar" and r["variable"] == "net_production" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    c = {}
    for r in rows("statat_austria_electricity_monthly"):
        if r["entity"] == "statat_mele:at" and r["variable"] == "consumption" and r["value"]:
            c[r["ts_utc"][:7]] = float(r["value"])
    last = max(m); mm = int(last[5:7]); put("q1095", "last_month", last)
    s = ytd(m, mm); cc = ytd(c, mm)
    series_years("q1095", s, "solar_mwh")
    for y in sorted(s):
        put("q1095", f"share_of_consumption_pct_{y}", 100 * s[y] / cc[y])
    put("q1095", "change_pct", pct(s["2026"], s["2025"])); put("q1095", "vs_first_pct", pct(s["2026"], s[min(s)]))


def q1096():
    g = {}; cap = collections.Counter()
    for r in rows("desnz_uk_renewables_quarterly"):
        if r["entity"] == "desnz_et61:offshore_wind" and r["variable"] == "generated" and r["value"] and r["ts_utc"][5:7] == "04":
            g[r["ts_utc"][:4]] = float(r["value"])
        if r["entity"] in ("desnz_et61:offshore_wind_seabed", "desnz_et61:offshore_wind_floating") and r["variable"] == "capacity" and r["value"] and r["ts_utc"][5:7] == "04":
            cap[r["ts_utc"][:4]] += float(r["value"])
    series_years("q1096", g, "q2_mwh")
    put("q1096", "change_pct", pct(g["2026"], g["2025"])); put("q1096", "rank_2026", ranks(g, "2026")[0]); put("q1096", "max_year", ranks(g, "2026")[1])
    put("q1096", "capacity_mw_q2_2026", cap["2026"]); put("q1096", "capacity_mw_q2_2025", cap["2025"])


def q1097():
    g = {}; imp = {}; dem = {}
    for r in rows("desnz_uk_gas_quarterly"):
        if r["value"] and r["ts_utc"][5:7] == "04":
            if r["variable"] == "indigenous_production":
                g[r["ts_utc"][:4]] = float(r["value"])
            elif r["variable"] == "imports":
                imp[r["ts_utc"][:4]] = float(r["value"])
            elif r["variable"] == "total_demand":
                dem[r["ts_utc"][:4]] = float(r["value"])
    series_years("q1097", g, "q2_mwh")
    put("q1097", "change_pct", pct(g["2026"], g["2025"])); put("q1097", "rank_low_2026", ranks(g, "2026", high=False)[0]); put("q1097", "max_year", ranks(g, "2026")[1])
    put("q1097", "vs_max_pct", pct(g["2026"], g[ranks(g, "2026")[1]]))
    for y in ("2025", "2026"):
        put("q1097", f"imports_q2_mwh_{y}", imp[y]); put("q1097", f"demand_q2_mwh_{y}", dem[y]); put("q1097", f"production_over_demand_pct_{y}", 100 * g[y] / dem[y])


# ---------------- BE4. Carbon, capacity and jobs
def q1098():
    put("q1098", "refused_in_part", "eia_world_energy_co2_annual ends in 2024; 2023 to 2024 is given")
    e = collections.defaultdict(dict); nm = {}
    for r in rows("eia_world_energy_co2_annual"):
        if r["entity"].endswith(":4008") and r["variable"] == "emissions" and r["value"] and r["ts_utc"][:4] in ("2023", "2024") and r["x_area"] in ("country", "region", "former", "part"):
            k = r["entity"].split(":")[1]; e[k][r["ts_utc"][:4]] = float(r["value"]); nm[k] = (r["x_area"], r["node"].split(",")[0])
    put("q1098", "last_year", "2024")
    cs = [k for k in e if nm[k][0] == "country" and "2023" in e[k] and "2024" in e[k]]
    up = {k: e[k]["2024"] - e[k]["2023"] for k in cs}
    o = sorted(cs, key=lambda k: (-up[k], k))
    for i, k in enumerate(o[:3]):
        put("q1098", f"rose{i + 1}", nm[k][1]); put("q1098", f"rose{i + 1}_mt", up[k] / 1e6); put("q1098", f"rose{i + 1}_pct", pct(e[k]["2024"], e[k]["2023"]))
    d = sorted(cs, key=lambda k: (up[k], k))
    put("q1098", "fell1", nm[d[0]][1]); put("q1098", "fell1_mt", up[d[0]] / 1e6)
    put("q1098", "world_mt_2024", e["WORL"]["2024"] / 1e6); put("q1098", "world_mt_2023", e["WORL"]["2023"] / 1e6); put("q1098", "world_change_pct", pct(e["WORL"]["2024"], e["WORL"]["2023"]))
    put("q1098", "countries", len(cs))


def q1099():
    c = collections.defaultdict(dict)
    for r in rows("statcan_generating_capacity_annual"):
        if r["ts_utc"][:4] == "2025" and r["entity"].endswith(":all") and r["value"] and r["variable"] in ("capacity_total", "capacity_hydraulic_turbine"):
            c[r["entity"].split(":")[1]][r["variable"]] = float(r["value"])
    pr = [k for k in c if k != "ca"]
    o = sorted(pr, key=lambda k: (-c[k]["capacity_total"], k))
    for i, k in enumerate(o[:3]):
        put("q1099", f"top{i + 1}", k); put("q1099", f"top{i + 1}_mw", c[k]["capacity_total"]); put("q1099", f"top{i + 1}_share_pct", 100 * c[k]["capacity_total"] / c["ca"]["capacity_total"])
        put("q1099", f"top{i + 1}_hydro_mw", c[k].get("capacity_hydraulic_turbine", 0.0)); put("q1099", f"top{i + 1}_hydro_pct", 100 * c[k].get("capacity_hydraulic_turbine", 0.0) / c[k]["capacity_total"])
    put("q1099", "ca_mw", c["ca"]["capacity_total"]); put("q1099", "ca_hydro_mw", c["ca"]["capacity_hydraulic_turbine"]); put("q1099", "ca_hydro_pct", 100 * c["ca"]["capacity_hydraulic_turbine"] / c["ca"]["capacity_total"])


def q1100():
    put("q1100", "refused_in_part", "doe_useer_employment holds the states for 2025 only; the US for 2024 and 2025")
    st = collections.Counter(); us = collections.Counter()
    for r in rows("doe_useer_employment"):
        p = r["entity"].split(":")
        if len(p) == 5 and p[3] == "total" and p[4] == "total" and r["value"]:
            if r["geo"].startswith("US-") and r["ts_utc"][:4] == "2025" and p[2] in ("fuels", "epg", "tds", "ee", "mvcp"):
                st[r["geo"][3:]] += float(r["value"])
            if r["geo"] == "US" and p[2] in ("fuels", "epg", "td", "storage", "ee", "mvcp"):
                us[r["ts_utc"][:4]] += float(r["value"])
    o = sorted(st, key=lambda k: (-st[k], k))
    for i, k in enumerate(o[:3]):
        put("q1100", f"top{i + 1}", k); put("q1100", f"top{i + 1}_jobs_2025", st[k])
    put("q1100", "states", len(st)); put("q1100", "states_sum_2025", sum(st.values()))
    for y in ("2024", "2025"):
        put("q1100", f"us_jobs_{y}", us[y])
    put("q1100", "us_change_pct", pct(us["2025"], us["2024"])); put("q1100", "us_added", us["2025"] - us["2024"])
    sc = collections.Counter()
    for r in rows("doe_useer_employment"):
        p = r["entity"].split(":")
        if len(p) == 5 and p[3] == "total" and p[4] == "total" and r["value"] and r["geo"] == "US":
            sc[(p[2], r["ts_utc"][:4])] += float(r["value"])
    for s in ("fuels", "epg", "td", "storage", "ee", "mvcp"):
        put("q1100", f"us_{s}_2024", sc[(s, "2024")]); put("q1100", f"us_{s}_2025", sc[(s, "2025")]); put("q1100", f"us_{s}_change", sc[(s, "2025")] - sc[(s, "2024")])


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1081, 1101)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBE.json")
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
    open(os.path.join(HERE, "count_check_be.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
