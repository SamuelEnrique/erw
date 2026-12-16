"""Chain 920, Part BD, route 2: the headline figures of q1061 to q1080 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBD.json).

Written from questions_bd.md and the tables' shapes (runs/c920/shapes_bd1.txt, shapes_bd2.txt and probe_bd1.txt, read after the
questions were committed) before route 1's code was written. Each question's span is the one it names, or the newest the table
holds when that is earlier, named below. Rounding is left to the sentences.
Refused as asked, by name:
- q1062: usbr_crsp_reservoirs_daily holds Flaming Gorge, Blue Mesa, Morrow Point and Crystal, not Lake Powell; Flaming Gorge's
  lowest day of each year is given (years from 1965 holding at least 360 days, and 2026 to 21 October).
- q1066: storage_buildout_monthly holds the grids (ISOs), the rest of the US and the total, not states; the grids are given.
- q1070: boem_renewable_leases holds no acres and no state; the leases by status are given.
- q1074: eia_lng_exports_monthly holds the exports by terminal, not by country; the terminals are given.
- q1079: statee_estonia_electricity_monthly holds no oil shale; production other than hydro, wind and the sun is given.
Answered in part, by name:
- q1061: years from 1999 (1998 is held from 30 May); a day counts when any notice covers it.
- q1063: the gauges holding at least 290 of the span's 294 days in 2026 and in at least eight of 2015 to 2025; usual is the mean
  of those years' span means.
- q1064: severe drought or worse is the Monitor's D2 (cumulative), percent of the state's area, on the newest map and the map a year before.
  Extended after the fault check: Arkansas's every map from 2025, and its highest of each year and of all maps held (a tie to the later map).
- q1065: the mean of each grid's hourly CO2 for each MWh generated (the table holds hours only), grids holding nine in ten hours in both years.
- q1069 (mended after round Y54): HIFLD prints owners as each source wrote them, a company's subsidiaries and spellings apart; American Electric Power's names (AEP..., American Electric Power..., and its operating companies by name) and Oncor's two spellings are also summed.
- q1072 (mended after the fault check): MSHA's active coal list holds preparation plants (Facility) beside mines; the mines alone (Underground and Surface) are counted apart.
- q1067, q1068, q1069, q1071, q1072: the lists as they stand; q1069 leaves out owners HIFLD gives as NOT AVAILABLE from the ranking.
- q1073: World Bank's monthly prices; the US is Henry Hub, Europe the TTF, Japan LNG.
- q1075: Eurostat's EU total of imports by crude stream ends in August 2026 (January to August); US streams by their code.
- q1071: a terminal is the project name before its comma (Sabine Pass's six trains together), operating trains only, EIA's baseload bcfd.
- q1076: earthquakes whose place names Texas or Oklahoma, magnitude 2.5 and up, 1 January to 21 October of each year.
- q1077, q1078, q1080: the months held, January to July (Canada) or August (Ireland); q1078 distillate fuel oil (diesel and
  heating oil together), products supplied; q1080 net electricity output, not use.

Usage: python count_csv_bd.py [--only q1061,q1062,...]   Writes count_check_bd.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_bd_cache.json).
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bd_cache.json"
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


# ---------------- BD1. Water, weather and the grid at home
def q1061():
    days = collections.defaultdict(set); kinds = collections.defaultdict(collections.Counter)
    for r in rows("caiso_grid_emergencies"):
        d = r["event_date"][:10]
        if d[5:] <= "10-07":
            days[d[:4]].add(d); kinds[d[:4]][r["event_type"]] += 1
    ys = [str(y) for y in range(1999, 2027)]
    n = {y: len(days[y]) for y in ys}
    for y in ys:
        put("q1061", f"days_{y}", n[y])
    put("q1061", "first_year", ys[0]); put("q1061", "years", len(ys))
    put("q1061", "kinds_2026", ",".join(f"{k}:{v}" for k, v in sorted(kinds["2026"].items())))
    put("q1061", "days_list_2026", ",".join(sorted(days["2026"])))
    put("q1061", "rank_low_2026", ranks(n, "2026", high=False)[0]); put("q1061", "fewest_year", ranks(n, "2026", high=False)[1])
    put("q1061", "most_year", ranks(n, "2026")[1]); put("q1061", "years_fewer_than_2026", ",".join(y for y in ys if n[y] < n["2026"]))


def q1062():
    put("q1062", "refused", "usbr_crsp_reservoirs_daily holds Flaming Gorge, Blue Mesa, Morrow Point and Crystal, not Lake Powell")
    e = collections.defaultdict(dict)
    for r in rows("usbr_crsp_reservoirs_daily"):
        if r["entity"] == "usbr_hydrodata:917" and r["variable"] == "pool_elevation" and r["value"]:
            e[r["ts_utc"][:4]][r["ts_utc"][:10]] = float(r["value"])
    lo = {}
    for y, d in e.items():
        if y >= "1965" and len(d) >= 360 or y == "2026":
            z = {k: v for k, v in d.items() if k[5:] <= "10-21"} if y == "2026" else d
            k = min(z, key=lambda k: (z[k], k)); lo[y] = (z[k], k)
    for y in sorted(lo):
        put("q1062", f"fg_min_ft_{y}", lo[y][0]); put("q1062", f"fg_min_day_{y}", lo[y][1])
    v = {y: lo[y][0] for y in lo}
    put("q1062", "fg_years", len(v)); put("q1062", "fg_first_year", min(v)); put("q1062", "fg_rank_low_2026", ranks(v, "2026", high=False)[0]); put("q1062", "fg_lowest_year", ranks(v, "2026", high=False)[1])


def q1063():
    q = collections.defaultdict(lambda: collections.defaultdict(list)); nm = {}
    for r in rows("usgs_streamflow_daily"):
        if r["value"] and r["ts_utc"][5:10] <= "10-21":
            q[r["entity"]][r["ts_utc"][:4]].append(float(r["value"])); nm[r["entity"]] = r["node"]
    res = {}
    for g, by in q.items():
        if len(by.get("2026", [])) < 290:
            continue
        past = [sum(v) / len(v) for y, v in by.items() if "2015" <= y <= "2025" and len(v) >= 290]
        if len(past) < 8:
            continue
        m26 = sum(by["2026"]) / len(by["2026"]); usual = sum(past) / len(past)
        res[g] = 100 * (m26 / usual - 1)
        put("q1063", f"{g}_mean_cfs_2026", m26); put("q1063", f"{g}_usual_cfs", usual); put("q1063", f"{g}_vs_usual_pct", res[g]); put("q1063", f"{g}_past_years", len(past))
        put("q1063", f"{g}_days_2026", len(by["2026"]))
        yr = {y: sum(v) / len(v) for y, v in by.items() if len(v) >= 290}
        put("q1063", f"{g}_rank_low_2026", ranks(yr, "2026", high=False)[0])
    put("q1063", "gauges_compared", len(res))
    lo = min(res, key=lambda g: (res[g], g)); put("q1063", "lowest", lo); put("q1063", "lowest_name", nm[lo]); put("q1063", "lowest_pct", res[lo])
    hi = max(res, key=lambda g: (res[g], g)); put("q1063", "highest", hi); put("q1063", "highest_name", nm[hi]); put("q1063", "highest_pct", res[hi])


def q1064():
    d2 = collections.defaultdict(dict)
    for r in rows("usdm_drought_state_weekly"):
        if r["variable"] == "d2" and r["value"]:
            d2[r["ts_utc"][:10]][r["entity"].split(":")[1]] = float(r["value"])
    last = max(d2); prev = max(k for k in d2 if k <= f"{int(last[:4]) - 1}{last[4:]}")
    put("q1064", "map_date", last); put("q1064", "map_date_year_before", prev)
    z = d2[last]; o = sorted(z, key=lambda s: (-z[s], s))
    for i, s in enumerate(o[:5]):
        put("q1064", f"top{i + 1}", s); put("q1064", f"top{i + 1}_pct", z[s]); put("q1064", f"top{i + 1}_pct_year_before", d2[prev].get(s))
    put("q1064", "states", len(z)); put("q1064", "states_over_half", sum(1 for s in z if z[s] > 50)); put("q1064", "states_over_half_year_before", sum(1 for s in d2[prev] if d2[prev][s] > 50))
    put("q1064", "states_none", sum(1 for s in z if z[s] == 0))
    ar = {k: v["AR"] for k, v in d2.items() if "AR" in v}
    for k in sorted(ar):
        if k >= "2025-01-01":
            put("q1064", f"ar_d2_{k}", ar[k])
    m = max(ar, key=lambda k: (ar[k], k)); put("q1064", "ar_max_pct", ar[m]); put("q1064", "ar_max_date", m); put("q1064", "ar_first_map", min(ar))
    for y in sorted({k[:4] for k in ar}):
        put("q1064", f"ar_max_pct_{y}", max(v for k, v in ar.items() if k[:4] == y))


def q1065():
    s = collections.Counter(); n = collections.Counter()
    for r in rows("carbon_intensity_hourly"):
        if r["variable"] == "intensity_generation" and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:10] <= "12-11":
            k = (r["entity"].split(":")[1], r["ts_utc"][:4]); s[k] += float(r["value"]); n[k] += 1
    bas = sorted({b for b, _ in n if n[(b, "2025")] >= 0.9 * 8280 and n[(b, "2026")] >= 0.9 * 8280})
    m = {(b, y): s[(b, y)] / n[(b, y)] for b in bas for y in YRS}
    for b in bas:
        for y in YRS:
            put("q1065", f"{b}_kg_mwh_{y}", m[(b, y)]); put("q1065", f"{b}_hours_{y}", n[(b, y)])
    put("q1065", "grids", len(bas))
    lo = min(bas, key=lambda b: (m[(b, "2026")], b)); hi = max(bas, key=lambda b: (m[(b, "2026")], b))
    put("q1065", "least", lo); put("q1065", "most", hi)
    put("q1065", "least_change_pct", pct(m[(lo, "2026")], m[(lo, "2025")])); put("q1065", "most_change_pct", pct(m[(hi, "2026")], m[(hi, "2025")]))
    ch = {b: pct(m[(b, "2026")], m[(b, "2025")]) for b in bas}
    f_ = min(bas, key=lambda b: (ch[b], b)); put("q1065", "fell_most", f_); put("q1065", "fell_most_pct", ch[f_])
    put("q1065", "fell_count", sum(1 for b in bas if ch[b] < 0))


def q1066():
    m = collections.defaultdict(dict)
    for r in rows("storage_buildout_monthly"):
        if r["variable"] == "battery_operating_mw" and r["value"]:
            m[r["entity"]][r["ts_utc"][:7]] = float(r["value"])
    put("q1066", "last_month", max(m["us:total"]))
    for e in sorted(m):
        k = e.split(":")[1]
        put("q1066", f"{k}_mw_2025_12", m[e]["2025-12"]); put("q1066", f"{k}_mw_2026_10", m[e]["2026-10"]); put("q1066", f"{k}_added_mw", m[e]["2026-10"] - m[e]["2025-12"])
        put("q1066", f"{k}_added_mw_2025", m[e]["2025-10"] - m[e]["2024-12"])
    g = [e.split(":")[1] for e in m if e != "us:total"]
    t = max(g, key=lambda k: (R2["q1066"][f"{k}_added_mw"], k)); put("q1066", "most_added", t)
    put("q1066", "most_added_share_pct", 100 * R2["q1066"][f"{t}_added_mw"] / R2["q1066"]["total_added_mw"])
    put("q1066", "refused", "storage_buildout_monthly holds the grids (ISOs), the rest of the US and the total, not states")


# ---------------- BD2. Plants, lines and land
def q1067():
    st = collections.Counter(); n100 = 0; big = []; tot = 0.0; nall = 0
    for r in rows("uspvdb_solar_facilities"):
        c = flt(r["capacity_ac_mw"])
        if c is None:
            continue
        st[r["state"]] += c; tot += c; nall += 1
        if c >= 100:
            n100 += 1
        big.append((c, r["project_name"], r["state"]))
    o = sorted(st, key=lambda s: (-st[s], s))
    for i, s in enumerate(o[:3]):
        put("q1067", f"top{i + 1}", s); put("q1067", f"top{i + 1}_mw", st[s]); put("q1067", f"top{i + 1}_share_pct", 100 * st[s] / tot)
    put("q1067", "facilities", nall); put("q1067", "total_mw", tot); put("q1067", "facilities_ge100", n100)
    big.sort(key=lambda x: (-x[0], x[1]))
    put("q1067", "largest", big[0][1]); put("q1067", "largest_state", big[0][2]); put("q1067", "largest_mw", big[0][0])


def q1068():
    hy = collections.Counter(); ps = collections.Counter(); n = 0
    for r in rows("ornl_eha_hydropower_plants"):
        hy[r["state"]] += flt(r["hy_mw"]) or 0.0; ps[r["state"]] += flt(r["psh_mw"]) or 0.0; n += 1
    th = sum(hy.values()); tp = sum(ps.values())
    o = sorted(hy, key=lambda s: (-hy[s], s))
    for i, s in enumerate(o[:3]):
        put("q1068", f"top{i + 1}", s); put("q1068", f"top{i + 1}_hy_mw", hy[s]); put("q1068", f"top{i + 1}_share_pct", 100 * hy[s] / th)
    put("q1068", "plants", n); put("q1068", "hy_mw", th); put("q1068", "psh_mw", tp)
    p = max(ps, key=lambda s: (ps[s], s)); put("q1068", "psh_top", p); put("q1068", "psh_top_mw", ps[p])


def q1069():
    km = collections.Counter(); n = 0
    for r in rows("hifld_transmission_lines"):
        v = flt(r["x_voltage_kv"]); L = flt(r["x_length_km"])
        if v is not None and v >= 345 and L is not None:
            km[r["operator"] or "(none)"] += L; n += 1
    tot = sum(km.values())
    put("q1069", "lines_ge345", n); put("q1069", "miles_ge345", tot / 1.609344)
    put("q1069", "not_available_miles", km.get("NOT AVAILABLE", 0.0) / 1.609344)
    o = sorted((k for k in km if k not in ("NOT AVAILABLE", "(none)")), key=lambda k: (-km[k], k))
    for i, k in enumerate(o[:5]):
        put("q1069", f"top{i + 1}", k); put("q1069", f"top{i + 1}_miles", km[k] / 1.609344); put("q1069", f"top{i + 1}_share_pct", 100 * km[k] / tot)
    aep = [k for k in km if k.upper().startswith("AEP") or k.upper().startswith("AMERICAN ELECTRIC POWER") or k in ("APPALACHIAN POWER CO", "INDIANA MICHIGAN POWER CO", "OHIO POWER CO", "PUBLIC SERVICE CO OF OKLAHOMA", "SOUTHWESTERN ELECTRIC POWER CO", "SOUTHWESTERN ELECTRIC POWER CO.", "KENTUCKY POWER CO")]
    put("q1069", "aep_names", len(aep)); put("q1069", "aep_group_miles", sum(km[k] for k in aep) / 1.609344)
    onc = [k for k in km if k.upper().startswith("ONCOR")]
    put("q1069", "oncor_names", len(onc)); put("q1069", "oncor_all_miles", sum(km[k] for k in onc) / 1.609344)


def q1070():
    put("q1070", "refused", "boem_renewable_leases holds each lease's number, lessee, kind, year and status, not its acres or the state it lies off")
    c = collections.Counter(); w = collections.Counter(); y = collections.Counter()
    for r in rows("boem_renewable_leases"):
        c[r["boem_status"]] += 1
        if r["resource_type"] == "Wind":
            w[r["boem_status"]] += 1
        y[r["effective_year"]] += 1
    put("q1070", "leases", sum(c.values()))
    for k in sorted(c):
        put("q1070", f"status_{k}", c[k])
    for k in sorted(w):
        put("q1070", f"wind_status_{k}", w[k])
    put("q1070", "newest_year", max(k for k in y if k)); put("q1070", "leases_newest_year", y[max(k for k in y if k)])


def q1071():
    op = []; byst = collections.Counter()
    for r in rows("eia_lng_liquefaction_projects"):
        b = flt(r["x_baseload_bcfd"])
        if b is None:
            continue
        byst[r["status"] or "commissioning"] += b
        if r["status"] == "operating":
            op.append((b, r["name"], r["entity_id"]))
    proj = collections.Counter()
    for b, nm_, e in op:
        proj[nm_.split(",")[0]] += b
    put("q1071", "terminals_operating", len(proj))
    tot = sum(proj.values())
    o = sorted(proj, key=lambda k: (-proj[k], k))
    for i, k in enumerate(o[:3]):
        put("q1071", f"top{i + 1}", k); put("q1071", f"top{i + 1}_bcfd", proj[k]); put("q1071", f"top{i + 1}_share_pct", 100 * proj[k] / tot)
    put("q1071", "operating_bcfd", tot); put("q1071", "operating_rows", len(op))
    for k in sorted(byst):
        put("q1071", f"bcfd_{k}", byst[k])


def q1072():
    st = collections.Counter(); emp = collections.Counter(); k_ = collections.Counter()
    for r in rows("msha_coal_mines"):
        if "Coal" in r["x_primary_sic"]:
            k_[r["x_mine_status"]] += 1
            if r["x_mine_status"] in ("Active", "New Mine"):
                s = r["geo"].split("-")[-1]; st[s] += 1; emp[s] += flt(r["x_employees"]) or 0.0
    put("q1072", "active", sum(st.values())); put("q1072", "employees_active", sum(emp.values()))
    for k in sorted(k_):
        put("q1072", f"status_{k}", k_[k])
    o = sorted(st, key=lambda s: (-st[s], s))
    for i, s in enumerate(o[:4]):
        put("q1072", f"top{i + 1}", s); put("q1072", f"top{i + 1}_mines", st[s]); put("q1072", f"top{i + 1}_employees", emp[s])
    e = max(emp, key=lambda s: (emp[s], s)); put("q1072", "most_employees", e); put("q1072", "most_employees_n", emp[e])
    mt = collections.Counter(); ms = collections.Counter()
    for r in rows("msha_coal_mines"):
        if "Coal" in r["x_primary_sic"] and r["x_mine_status"] in ("Active", "New Mine"):
            mt[r["x_mine_type"]] += 1
            if r["x_mine_type"] in ("Underground", "Surface"):
                ms[r["geo"].split("-")[-1]] += 1
    for k in sorted(mt):
        put("q1072", f"active_type_{k}", mt[k])
    put("q1072", "mines_active", sum(ms.values()))
    o = sorted(ms, key=lambda s: (-ms[s], s))
    for i, s in enumerate(o[:3]):
        put("q1072", f"mines_top{i + 1}", s); put("q1072", f"mines_top{i + 1}_n", ms[s])


# ---------------- BD3. Fuel prices and the world's markets
def q1073():
    p = collections.defaultdict(dict)
    for r in rows("wb_commodity_prices_monthly"):
        if r["entity"] in ("wb_pink:natural_gas_us", "wb_pink:natural_gas_europe", "wb_pink:liquefied_natural_gas_japan") and r["value"]:
            p[r["entity"].split(":")[1]][r["ts_utc"][:7]] = float(r["value"])
    put("q1073", "last_month", max(p["natural_gas_us"]))
    for k in sorted(p):
        for m in ("2025-09", "2026-09"):
            put("q1073", f"{k}_{m}", p[k][m])
    for m in ("2025-09", "2026-09"):
        put("q1073", f"europe_x_us_{m}", p["natural_gas_europe"][m] / p["natural_gas_us"][m]); put("q1073", f"japan_x_us_{m}", p["liquefied_natural_gas_japan"][m] / p["natural_gas_us"][m])
    r_ = {k: p["natural_gas_europe"][k] / p["natural_gas_us"][k] for k in p["natural_gas_us"] if k in p["natural_gas_europe"] and k >= "2000"}
    put("q1073", "europe_x_us_max_month", max(r_, key=lambda k: (r_[k], k))); put("q1073", "europe_x_us_max", max(r_.values()))


def q1074():
    put("q1074", "refused", "eia_lng_exports_monthly holds the export by terminal (port of exit), not by country of destination")
    v = collections.defaultdict(dict)
    for r in rows("eia_lng_exports_monthly"):
        if r["variable"] == "export_volume" and r["value"] and "_ENG_" in r["entity"]:
            v[r["entity"].split("_ENG_")[1].split("-")[0]][r["ts_utc"][:7]] = float(r["value"])
    t = collections.Counter()
    for k, d in v.items():
        for y in YRS:
            s = sum(x for m, x in d.items() if m[:4] == y and m[5:7] <= "09")
            put("q1074", f"{k}_mmcf_{y}", s); t[y] += s
    for y in YRS:
        put("q1074", f"total_mmcf_{y}", t[y])
    put("q1074", "total_change_pct", pct(t["2026"], t["2025"]))
    o = sorted(v, key=lambda k: (-R2["q1074"][f"{k}_mmcf_2026"], k))
    for i, k in enumerate(o[:3]):
        put("q1074", f"top{i + 1}", k); put("q1074", f"top{i + 1}_share_pct_2026", 100 * R2["q1074"][f"{k}_mmcf_2026"] / t["2026"])
    put("q1074", "terminals", len(v)); put("q1074", "last_month", max(m for d in v.values() for m in d))


def q1075():
    vol = collections.defaultdict(dict); nm = {}
    for r in rows("eurostat_crude_imports_by_field_monthly"):
        c = r["x_crudeoil"]
        if r["variable"] == "volume" and r["value"] and (c.startswith("US_") and c != "US_NA_OTH" or c == "TOTAL"):
            vol[c][r["ts_utc"][:7]] = float(r["value"]); nm[c] = r["node"]
    last = max(vol["TOTAL"]); mm = int(last[5:7]); put("q1075", "last_month", last)
    s = collections.Counter(); t = {}
    for c, d in vol.items():
        for y in YRS:
            x = sum(v for m, v in d.items() if m[:4] == y and int(m[5:7]) <= mm)
            if c == "TOTAL":
                t[y] = x
            else:
                s[y] += x; s[(c, y)] += x
    for y in YRS:
        put("q1075", f"us_kbbl_{y}", s[y]); put("q1075", f"total_kbbl_{y}", t[y]); put("q1075", f"us_share_pct_{y}", 100 * s[y] / t[y])
    put("q1075", "us_change_pct", pct(s["2026"], s["2025"]))
    us = [c for c in vol if c != "TOTAL"]
    o = sorted(us, key=lambda c: (-s[(c, "2026")], c))
    for i, c in enumerate(o[:3]):
        put("q1075", f"top{i + 1}", c); put("q1075", f"top{i + 1}_name", nm[c]); put("q1075", f"top{i + 1}_kbbl_2026", s[(c, "2026")]); put("q1075", f"top{i + 1}_kbbl_2025", s[(c, "2025")])


def q1076():
    mx = {}; n3 = collections.Counter(); n = collections.Counter()
    for r in rows("usgs_comcat_earthquakes_south_central"):
        if r["x_place_state"] in ("Texas", "Oklahoma") and r["event_date"][5:10] <= "10-21":
            y = r["event_date"][:4]; m = float(r["x_magnitude"]); n[y] += 1
            if m >= 3:
                n3[y] += 1
            if y not in mx or m > mx[y][0] or (m == mx[y][0] and r["event_date"] < mx[y][1]):
                mx[y] = (m, r["event_date"], r["x_place"], r["x_place_state"])
    for y in sorted(mx):
        put("q1076", f"max_mag_{y}", mx[y][0]); put("q1076", f"max_date_{y}", mx[y][1]); put("q1076", f"count_{y}", n[y]); put("q1076", f"count_m3_{y}", n3[y])
    put("q1076", "max_place_2026", mx["2026"][2]); put("q1076", "max_state_2026", mx["2026"][3])
    v = {y: mx[y][0] for y in mx}
    put("q1076", "years", len(v)); put("q1076", "strongest_year", ranks(v, "2026")[1]); put("q1076", "rank_2026", ranks(v, "2026")[0])
    put("q1076", "count_m3_max_year", ranks(dict(n3), "2026")[1]); put("q1076", "count_m3_rank_2026", ranks(dict(n3), "2026")[0])


# ---------------- BD4. Abroad
def q1077():
    m = {}
    for r in rows("statcan_electricity_trade_monthly"):
        if r["entity"] == "statcan_trade:ca" and r["variable"] == "deliveries_us" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    last = max(m); mm = int(last[5:7]); put("q1077", "last_month", last)
    s = ytd(m, mm); series_years("q1077", s, "mwh")
    put("q1077", "rank_2026", ranks(s, "2026")[0]); put("q1077", "max_year", ranks(s, "2026")[1]); put("q1077", "min_year", ranks(s, "2026", high=False)[1])
    put("q1077", "change_pct", pct(s["2026"], s["2025"])); put("q1077", "vs_max_pct", pct(s["2026"], s[ranks(s, "2026")[1]]))


def q1078():
    m = collections.defaultdict(dict)
    for r in rows("statcan_petroleum_products_monthly"):
        if r["entity"].startswith("statcan_pp:ca:") and r["variable"] == "products_supplied" and r["value"] and r["x_product"] in ("Distillate fuel oil", "Finished motor gasoline"):
            m[r["x_product"]][r["ts_utc"][:7]] = float(r["value"])
    last = max(m["Distillate fuel oil"]); mm = int(last[5:7]); put("q1078", "last_month", last)
    for k, key in (("Distillate fuel oil", "distillate"), ("Finished motor gasoline", "gasoline")):
        s = ytd(m[k], mm)
        for y in sorted(s):
            put("q1078", f"{key}_m3_{y}", s[y])
        put("q1078", f"{key}_vs_2019_pct", pct(s["2026"], s["2019"])); put("q1078", f"{key}_change_pct", pct(s["2026"], s["2025"]))
        put("q1078", f"{key}_rank_2026", ranks(s, "2026")[0]); put("q1078", f"{key}_max_year", ranks(s, "2026")[1])


def q1079():
    put("q1079", "refused", "statee_estonia_electricity_monthly holds total production, hydro, wind, the sun, imports and exports, not oil shale")
    m = collections.defaultdict(dict)
    for r in rows("statee_estonia_electricity_monthly"):
        if r["value"]:
            m[r["variable"]][r["ts_utc"][:7]] = float(r["value"])
    last = max(m["total_electricity_production"]); mm = int(last[5:7]); put("q1079", "last_month", last)
    s = {k: ytd(v, mm) for k, v in m.items()}
    P_ = s["total_electricity_production"]
    for y in sorted(P_):
        ren = sum(s[k].get(y, 0.0) for k in ("electricity_production_from_hydro_energy", "electricity_production_from_wind_energy", "electricity_production_from_solar_energy"))
        put("q1079", f"production_mwh_{y}", P_[y]); put("q1079", f"other_mwh_{y}", P_[y] - ren); put("q1079", f"other_share_pct_{y}", 100 * (P_[y] - ren) / P_[y])
        put("q1079", f"imports_mwh_{y}", s["imports_of_electricity"][y]); put("q1079", f"exports_mwh_{y}", s["exports_of_electricity"][y])
        put("q1079", f"use_mwh_{y}", P_[y] + s["imports_of_electricity"][y] - s["exports_of_electricity"][y])
    put("q1079", "first_year", min(P_)); put("q1079", "years", len(P_))
    o = {y: R2["q1079"][f"other_mwh_{y}"] for y in P_}
    put("q1079", "other_rank_low_2026", ranks(o, "2026", high=False)[0]); put("q1079", "other_min_year", ranks(o, "2026", high=False)[1]); put("q1079", "other_max_year", ranks(o, "2026")[1])


def q1080():
    m = {}
    for r in rows("cso_ireland_electricity_monthly"):
        if r["variable"] == "net_electricity_output" and r["value"]:
            m[r["ts_utc"][:7]] = float(r["value"])
    last = max(m); mm = int(last[5:7]); put("q1080", "last_month", last)
    s = ytd(m, mm); series_years("q1080", s, "net_output_mwh")
    put("q1080", "rank_2026", ranks(s, "2026")[0]); put("q1080", "max_year", ranks(s, "2026")[1]); put("q1080", "change_pct", pct(s["2026"], s["2025"]))
    put("q1080", "vs_max_pct", pct(s["2026"], s[ranks(s, "2026")[1]]))


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1061, 1081)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBD.json")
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
    open(os.path.join(HERE, "count_check_bd.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
