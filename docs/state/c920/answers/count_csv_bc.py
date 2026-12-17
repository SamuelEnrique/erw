"""Chain 920, Part BC, route 2: the headline figures of q1041 to q1060 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersBC.json).

Written from questions_bc.md and the tables' shapes (runs/c920/shapes_bc1.txt, shapes_bc2.txt, probe_bc1.txt and probe_bc2.txt,
read after the questions were committed) before route 1's code was written. Each question's span is the one it names, or the newest
the table holds when that is earlier, named below. Rounding is left to the sentences.
Refused as asked, by name:
- q1047: eia_power_plant_fuel_costs holds natural gas and coal, not oil; their costs are given.
- q1048: eia_steo_forecasts holds electricity prices and the shares of generation, not crude oil production; the shares are given
  (the release of 10 November 2026, the simple mean of each year's months).
- q1058: eia_international_electricity_annual holds the US, Canada and Mexico, not India; their coal is given.
- q1059: dst_dk_electricity_supply_annual holds production, imports, wind, hydro and the sun, not coal; production other than wind,
  hydro and the sun is given.
Answered in part, by name:
- q1042: CAISO's battery table begins on 24 August 2025, so 2025's most is from that day.
  Extended for round Y53: each year's highest hour (hourly means) from caiso_fuel_supply_history and caiso_fuel_supply, June 2018 on.
- q1043: the lower 48 is not held as one; the thirteen EIA regions, each day's mean absolute miss over the demand.
- q1045: CAISO's and SPP's day-ahead constraints only; hours summed over constraints (constraint-hours), each operator's local month.
- q1046: the sub-regions EIA-930 lists (zones of the larger grids, not cities).
- q1049: BLM's fiscal years 2001 to 2025; federal leases only (Indian leases are not included).
- q1050, q1051, q1052, q1053, q1054, q1055, q1056: UTC hours or days from 1 January to the day named, as each table holds them;
  q1050 and q1051 over the hours or days held in both years; q1053 net imports; q1055 the sun's four measures and gross consumption.
- q1057: the EU27 total ends in August 2026, so January to August; partners outside the EU only.
- q1060: the absolute flow between each pair of regions summed over the hours held, Canada and Mexico left out of the ranking.

Usage: python count_csv_bc.py [--only q1041,q1042,...]   Writes count_check_bc.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_bc_cache.json).
"""
import calendar, collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_bc_cache.json"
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


def span_sum(t, filt, last_md, years, hours_w=lambda r: 1.0):
    """{year: sum of value times the interval's hours} over UTC times from 1 January to last_md (MM-DD, included), and {year: count}."""
    s = collections.Counter(); n = collections.Counter()
    for r in rows(t):
        if r["value"] and filt(r):
            y = r["ts_utc"][:4]
            if y in years and r["ts_utc"][5:10] <= last_md:
                s[y] += float(r["value"]) * hours_w(r); n[y] += 1
    return s, n


def qh(r):
    return 0.25 if r.get("freq") == "PT15M" else 1.0


# ---------------- BC1. Power in America
def q1041():
    w = collections.defaultdict(dict); ld = collections.defaultdict(dict)
    for r in rows("bpa_ba_hourly"):
        if r["value"] and r["ts_utc"][5:10] <= "10-22":
            if r["variable"] == "wind_generation":
                w[r["ts_utc"][:4]][r["ts_utc"][5:]] = float(r["value"])
            elif r["variable"] == "load":
                ld[r["ts_utc"][:4]][r["ts_utc"][5:]] = float(r["value"])
    s = {y: sum(v.values()) for y, v in w.items()}
    series_years("q1041", s, "wind_mwh")
    for y in sorted(s):
        put("q1041", f"hours_{y}", len(w[y]))
        both = set(w[y]) & set(ld[y])
        put("q1041", f"share_of_load_pct_{y}", 100 * sum(w[y][k] for k in both) / sum(ld[y][k] for k in both))
    put("q1041", "rank_2026", ranks(s, "2026")[0]); put("q1041", "max_year", ranks(s, "2026")[1]); put("q1041", "min_year", ranks(s, "2026", high=False)[1])
    put("q1041", "change_pct", pct(s["2026"], s["2025"]))
    put("q1041", "max_hour_mw_2026", max(w["2026"].values()))


def q1042():
    b = {}; ts = {}; lo = {}; lts = {}
    for r in rows("caiso_battery_storage"):
        if r["variable"] == "batteries_mw" and r["value"] and r["ts_utc"][:10] <= "2026-12-13":
            y = r["ts_utc"][:4]; v = float(r["value"])
            if y not in b or v > b[y] or (v == b[y] and r["ts_utc"] < ts[y]):
                b[y] = v; ts[y] = r["ts_utc"]
            if y not in lo or v < lo[y] or (v == lo[y] and r["ts_utc"] < lts[y]):
                lo[y] = v; lts[y] = r["ts_utc"]
    for y in sorted(b):
        put("q1042", f"max_mw_{y}", b[y]); put("q1042", f"max_ts_{y}", ts[y]); put("q1042", f"charge_max_mw_{y}", -lo[y]); put("q1042", f"charge_max_ts_{y}", lts[y])
    put("q1042", "first_ts_2025", min(r["ts_utc"] for r in rows("caiso_battery_storage") if r["variable"] == "batteries_mw"))
    put("q1042", "change_pct", pct(b["2026"], b["2025"]))

    # extended for round Y53: each year's highest hour from CAISO's fuel supply (hourly means), June 2018 on
    hb = {}; ht = {}
    for t_ in ("caiso_fuel_supply_history", "caiso_fuel_supply"):
        for r in rows(t_):
            if r["variable"] == "batteries_mw" and r["value"] and r["ts_utc"][:10] <= "2026-12-13":
                y = r["ts_utc"][:4]; v = float(r["value"])
                if y not in hb or v > hb[y] or (v == hb[y] and r["ts_utc"] < ht[y]):
                    hb[y] = v; ht[y] = r["ts_utc"]
    for y in sorted(hb):
        put("q1042", f"hr_max_mw_{y}", hb[y]); put("q1042", f"hr_max_ts_{y}", ht[y])
    put("q1042", "hr_years", len(hb)); put("q1042", "hr_change_pct", pct(hb["2026"], hb["2025"])); put("q1042", "hr_x_2019", hb["2026"] / hb["2019"])

    # extended for Y46's day chart: every five-minute value of 18 August 2026, California time (07:00 UTC on 18 August to 06:55 UTC on 19 August)
    n5 = 0
    for r in rows("caiso_battery_storage"):
        if r["variable"] == "batteries_mw" and r["value"] and "2026-08-18T07:00:00Z" <= r["ts_utc"] <= "2026-08-19T06:55:00Z":
            put("q1042", f"day5_{r['ts_utc']}", float(r["value"])); n5 += 1
    put("q1042", "day5_count", n5)


def q1043():
    best = []; m = collections.defaultdict(list)
    for r in rows("eia930_forecast_error_daily"):
        if r["x_level"] == "region" and r["value"]:
            d = r["ts_utc"][:10]
            if "2025-01-01" <= d <= "2026-12-11" and d[5:] <= "12-11":
                m[(r["entity"].split(":")[1], d[:4])].append(float(r["value"]))
            if d[:4] == "2026" and d <= "2026-12-11":
                best.append((float(r["value"]), d, r["entity"].split(":")[1], r["x_peak_miss_pct"], r["x_bias_mw"]))
    best.sort(key=lambda x: (-x[0], x[1], x[2]))
    for i, x in enumerate(best[:5]):
        put("q1043", f"top{i + 1}_region", x[2]); put("q1043", f"top{i + 1}_day", x[1]); put("q1043", f"top{i + 1}_ape_pct", x[0])
        put("q1043", f"top{i + 1}_peak_miss_pct", float(x[3]) if x[3] else None); put("q1043", f"top{i + 1}_bias_mw", float(x[4]) if x[4] else None)
    regs = sorted({k[0] for k in m})
    mean = {}
    for g in regs:
        for y in ("2025", "2026"):
            if m[(g, y)]:
                mean[(g, y)] = sum(m[(g, y)]) / len(m[(g, y)]); put("q1043", f"{g}_mean_ape_{y}", mean[(g, y)]); put("q1043", f"{g}_days_{y}", len(m[(g, y)]))
    w = max(regs, key=lambda g: (mean.get((g, "2026"), -1), g)); put("q1043", "worst_mean_region_2026", w)
    b_ = min(regs, key=lambda g: (mean.get((g, "2026"), 1e9), g)); put("q1043", "best_mean_region_2026", b_)
    put("q1043", "regions", len(regs)); put("q1043", "region_days_2026", len(best))


def q1044():
    o = {}; c = {}; sh = {}
    for r in rows("eia_nuclear_outages_daily"):
        if r["value"] and r["ts_utc"][:10] <= "2026-12-15":
            d = r["ts_utc"][:10]
            if r["variable"] == "outage":
                o[d] = float(r["value"])
            elif r["variable"] == "capacity":
                c[d] = float(r["value"])
            elif r["variable"] == "outage_share":
                sh[d] = float(r["value"])
    for y in ("2024", "2025", "2026"):
        z = {d: v for d, v in o.items() if d[:4] == y and d[5:] <= "12-15"}
        k = max(z, key=lambda d: (z[d], d)); put("q1044", f"max_mw_{y}", z[k]); put("q1044", f"max_day_{y}", k); put("q1044", f"max_share_pct_{y}", 100 * sh[k])
        put("q1044", f"capacity_mw_on_max_{y}", c[k]); put("q1044", f"mean_mw_{y}", sum(z.values()) / len(z)); put("q1044", f"days_{y}", len(z))
        k2 = min(z, key=lambda d: (z[d], d)); put("q1044", f"min_mw_{y}", z[k2]); put("q1044", f"min_day_{y}", k2)
    yr = {}
    for d, v in o.items():
        if d[5:] <= "12-15":
            yr.setdefault(d[:4], []).append(v)
    mx = {y: max(v) for y, v in yr.items()}
    put("q1044", "years", len(mx)); put("q1044", "max_rank_2026", ranks(mx, "2026")[0]); put("q1044", "max_year", ranks(mx, "2026")[1])
    put("q1044", "change_max_pct", pct(R2["q1044"]["max_mw_2026"], R2["q1044"]["max_mw_2025"]))


def q1045():
    h = collections.Counter(); k = collections.defaultdict(set)
    for r in rows("constraints_binding_monthly"):
        if r["variable"] == "hours_bound" and r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "11":
            g = r["market"]; y = r["ts_utc"][:4]; h[(g, y)] += float(r["value"]); k[(g, y)].add(r["entity"])
    for g in sorted({x[0] for x in h}):
        for y in YRS:
            put("q1045", f"{g}_constraint_hours_{y}", h[(g, y)]); put("q1045", f"{g}_constraints_{y}", len(k[(g, y)]))
        put("q1045", f"{g}_change_pct", pct(h[(g, "2026")], h[(g, "2025")]))
    t = max({x[0] for x in h}, key=lambda g: (h[(g, "2026")], g)); put("q1045", "most_2026", t)


def q1046():
    p25 = {}; p26 = {}; t26 = {}; nm = {}
    for r in rows("eia930_subba_demand_hourly_2025"):
        if r["variable"] == "demand_mw" and r["value"] and r["ts_utc"][:4] == "2025":
            v = float(r["value"]); e = r["entity"]
            if e not in p25 or v > p25[e]:
                p25[e] = v
    for r in rows("eia930_subba_demand_hourly_2026"):
        if r["variable"] == "demand_mw" and r["value"] and r["ts_utc"][:10] <= "2026-11-26":
            v = float(r["value"]); e = r["entity"]; nm[e] = r["node"]
            if e not in p26 or v > p26[e] or (v == p26[e] and r["ts_utc"] < t26[e]):
                p26[e] = v; t26[e] = r["ts_utc"]
    both = sorted(e for e in p26 if e in p25 and p25[e] > 0)
    up = {e: 100 * (p26[e] / p25[e] - 1) for e in both}
    new = [e for e in both if p26[e] > p25[e]]
    put("q1046", "areas_compared", len(both)); put("q1046", "new_peaks", len(new))
    put("q1046", "spikes_over_50pct", sum(1 for e in both if up[e] > 50))
    o = sorted(new, key=lambda e: (-up[e], e))
    for i, e in enumerate(o[:6]):
        put("q1046", f"top{i + 1}", e); put("q1046", f"top{i + 1}_name", nm[e]); put("q1046", f"top{i + 1}_mw_2026", p26[e]); put("q1046", f"top{i + 1}_mw_2025", p25[e])
        put("q1046", f"top{i + 1}_pct", up[e]); put("q1046", f"top{i + 1}_ts", t26[e])
    mw = sorted(new, key=lambda e: (-(p26[e] - p25[e]), e))
    for i, e in enumerate(mw[:3]):
        put("q1046", f"mw{i + 1}", e); put("q1046", f"mw{i + 1}_add", p26[e] - p25[e]); put("q1046", f"mw{i + 1}_name", nm[e])


# ---------------- BC2. Fuel and federal land
def q1047():
    put("q1047", "refused", "eia_power_plant_fuel_costs holds natural gas and coal, not oil")
    f_ = collections.Counter(r["entity"].split(":")[3] for r in rows("eia_power_plant_fuel_costs")); put("q1047", "fuels_held", ",".join(sorted(f_)))
    for fu in ("NG", "COW"):
        m = {}
        for r in rows("eia_power_plant_fuel_costs"):
            if r["entity"] == f"eia:plant_fuel_cost:US:{fu}" and r["variable"] == "cost_per_mmbtu" and r["value"]:
                m[r["ts_utc"][:7]] = float(r["value"])
        z = {y: v / 9 for y, v in ytd(m, 9).items()}
        put("q1047", f"{fu}_usd_mmbtu_2026", z["2026"]); put("q1047", f"{fu}_usd_mmbtu_2025", z["2025"]); put("q1047", f"{fu}_change_pct", pct(z["2026"], z["2025"]))


def q1048():
    put("q1048", "refused", "eia_steo_forecasts holds electricity prices and the shares of generation, not crude oil production")
    m = collections.defaultdict(dict)
    for r in rows("eia_steo_forecasts"):
        if r["vintage"][:10] == "2026-11-10" and r["entity"].endswith("EPSHR_US") and r["value"]:
            m[r["entity"].split(":")[1]][r["ts_utc"][:7]] = float(r["value"])
    for k in sorted(m):
        for y in ("2025", "2026", "2027"):
            z = [v for mo, v in m[k].items() if mo[:4] == y]
            if len(z) == 12:
                put("q1048", f"{k}_{y}", sum(z) / 12)
    put("q1048", "release", "2026-11-10")


def q1049():
    a = collections.Counter(); l = collections.Counter(); st = collections.defaultdict(dict)
    for r in rows("blm_oil_gas_statistics_annual"):
        if r["value"]:
            fy = r["x_fiscal_year"]
            if r["variable"] == "acres_under_lease":
                a[fy] += float(r["value"]); st[fy][r["node"]] = float(r["value"])
            elif r["variable"] == "leases_in_effect":
                l[fy] += float(r["value"])
    series_years("q1049", dict(a), "acres")
    for y in sorted(l):
        put("q1049", f"leases_{y}", l[y])
    n = max(a); put("q1049", "newest_fy", n); put("q1049", "first_fy", min(a))
    put("q1049", "rank_newest", ranks(dict(a), n)[0]); put("q1049", "max_fy", ranks(dict(a), n)[1]); put("q1049", "min_fy", ranks(dict(a), n, high=False)[1])
    put("q1049", "change_vs_first_pct", pct(a[n], a[min(a)])); put("q1049", "change_vs_prev_pct", pct(a[n], a[str(int(n) - 1)]))
    o = sorted(st[n], key=lambda k: (-st[n][k], k))
    for i, k in enumerate(o[:3]):
        put("q1049", f"top{i + 1}_state", k); put("q1049", f"top{i + 1}_acres", st[n][k])


# ---------------- BC3. Abroad
def q1050():
    h = collections.defaultdict(dict)
    for r in rows("aeso_alberta_load_hourly"):
        if r["variable"] == "ail_demand" and r["value"] and r["ts_utc"][5:10] <= "10-22":
            h[r["ts_utc"][:4]][r["ts_utc"][5:]] = float(r["value"])
    both = set(h["2025"]) & set(h["2026"])
    s = {y: sum(h[y][k] for k in both) for y in YRS}
    put("q1050", "hours", len(both)); put("q1050", "mwh_2025", s["2025"]); put("q1050", "mwh_2026", s["2026"]); put("q1050", "change_pct", pct(s["2026"], s["2025"]))
    put("q1050", "mean_mw_2026", s["2026"] / len(both)); put("q1050", "mean_mw_2025", s["2025"] / len(both))
    for y in YRS:
        k = max(h[y], key=lambda k: (h[y][k], k)); put("q1050", f"peak_mw_{y}", h[y][k]); put("q1050", f"peak_ts_{y}", f"{y}-{k}")


def q1051():
    d = {}
    for r in rows("elexon_gb_demand_daily"):
        if r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:10] <= "10-22":
            d[r["ts_utc"][:10]] = float(r["value"])
    both = sorted({k[5:] for k in d if k[:4] == "2025"} & {k[5:] for k in d if k[:4] == "2026"})
    put("q1051", "days_both", len(both))
    for y in YRS:
        z = {k: v for k, v in d.items() if k[:4] == y}
        k = min(z, key=lambda k: (z[k], k)); put("q1051", f"min_mwh_{y}", z[k]); put("q1051", f"min_day_{y}", k); put("q1051", f"days_{y}", len(z))
        k2 = max(z, key=lambda k: (z[k], k)); put("q1051", f"max_mwh_{y}", z[k2]); put("q1051", f"max_day_{y}", k2)
        put("q1051", f"sum_both_mwh_{y}", sum(d[f"{y}-{m}"] for m in both))
    put("q1051", "min_change_pct", pct(R2["q1051"]["min_mwh_2026"], R2["q1051"]["min_mwh_2025"]))
    put("q1051", "sum_change_pct", pct(R2["q1051"]["sum_both_mwh_2026"], R2["q1051"]["sum_both_mwh_2025"]))


def share_ec(q, t, last_md, years, num, den, key):
    s = collections.Counter(); l = collections.Counter()
    for r in rows(t):
        if r["value"] and r["ts_utc"][:4] in years and r["ts_utc"][5:10] <= last_md:
            k = r.get("x_type") and r["entity"].split(":")[-1] or r["variable"]
            w = float(r["value"]) * qh(r); y = r["ts_utc"][:4]
            if num(r):
                s[y] += w
            if den(r):
                l[y] += w
    for y in sorted(s):
        put(q, f"{key}_mwh_{y}", s[y]); put(q, f"load_mwh_{y}", l[y]); put(q, f"share_pct_{y}", 100 * s[y] / l[y])
    sh = {y: 100 * s[y] / l[y] for y in s}
    put(q, "first_year", min(s)); put(q, "years", len(s)); put(q, "rank_2026", ranks(sh, "2026")[0]); put(q, "max_year", ranks(sh, "2026")[1])
    put(q, "change_pct", pct(s["2026"], s["2025"]))
    return s, l


def q1052():
    Y = tuple(str(y) for y in range(2020, 2027))
    share_ec("q1052", "energy_charts_portugal_power", "10-21", Y, lambda r: r["variable"] == "solar", lambda r: r["variable"] == "load", "solar")


def q1053():
    Y = tuple(str(y) for y in range(2020, 2027))
    s, l = share_ec("q1053", "energy_charts_italy_power", "10-21", Y, lambda r: r["variable"] == "cross_border_electricity_trading", lambda r: r["variable"] == "load", "net_imports")


def q1054():
    Y = tuple(str(y) for y in range(2020, 2027))
    share_ec("q1054", "energy_charts_belgium_hourly", "10-22", Y, lambda r: r["entity"] in ("energy_charts:be:wind_onshore", "energy_charts:be:wind_offshore"),
             lambda r: r["entity"] == "energy_charts:be:load", "wind")
    s, _ = span_sum("energy_charts_belgium_hourly", lambda r: r["entity"] == "energy_charts:be:wind_offshore", "10-22", ("2025", "2026"))
    put("q1054", "offshore_mwh_2025", s["2025"]); put("q1054", "offshore_mwh_2026", s["2026"])


def q1055():
    SOL = ("solar_power_lt10kw", "solar_power_ge10lt40kw", "solar_power_ge40kw", "solar_power_self_con")
    s = collections.Counter(); g = collections.Counter(); w = collections.Counter()
    for r in rows("energinet_dk_production_hourly"):
        if r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:10] <= "10-12":
            y = r["ts_utc"][:4]; v = float(r["value"])
            if r["variable"] in SOL:
                s[y] += v
            elif r["variable"] == "gross_consumption":
                g[y] += v
            elif r["variable"].startswith(("offshore_wind", "onshore_wind")):
                w[y] += v
    for y in YRS:
        put("q1055", f"solar_mwh_{y}", s[y]); put("q1055", f"consumption_mwh_{y}", g[y]); put("q1055", f"share_pct_{y}", 100 * s[y] / g[y]); put("q1055", f"wind_mwh_{y}", w[y])
    put("q1055", "change_pct", pct(s["2026"], s["2025"]))


def q1056():
    Y = ("2023", "2024", "2025", "2026")
    s = collections.Counter(); l = collections.Counter()
    for r in rows("energy_charts_central_europe"):
        if r["value"] and r["ts_utc"][:4] in Y and r["ts_utc"][5:10] <= "10-22":
            c = r["entity"].split(":")[1]; y = r["ts_utc"][:4]
            if r["entity"].endswith(":wind_onshore") and r["variable"] == "public_net_power":
                s[(c, y)] += float(r["value"])
            elif r["variable"] == "load":
                l[(c, y)] += float(r["value"])
    cs = sorted({c for c, _ in s})
    for c in cs:
        for y in Y:
            put("q1056", f"{c}_wind_mwh_{y}", s[(c, y)])
            if l[(c, y)]:
                put("q1056", f"{c}_share_pct_{y}", 100 * s[(c, y)] / l[(c, y)])
        put("q1056", f"{c}_change_pct", pct(s[(c, "2026")], s[(c, "2025")])); put("q1056", f"{c}_change_mwh", s[(c, "2026")] - s[(c, "2025")])
    t = max(cs, key=lambda c: (R2["q1056"][f"{c}_change_pct"], c)); put("q1056", "top_pct", t)
    t2 = max(cs, key=lambda c: (R2["q1056"][f"{c}_change_mwh"], c)); put("q1056", "top_mwh", t2)
    put("q1056", "countries", ",".join(cs))


def q1057():
    AGG = ("TOTAL", "EUR_OTH", "NSP", "AME_OTH", "ASI_NME_OTH")
    m = collections.defaultdict(dict)
    for r in rows("eurostat_gas_imports_monthly"):
        if r["x_geo_code"] == "EU27_2020" and r["x_siec"] == "G3000" and r["value"]:
            m[r["x_partner"]][r["ts_utc"][:7]] = float(r["value"])
    last = max(m["TOTAL"]); mm = int(last[5:7]); put("q1057", "last_month", last)
    z = {}
    for p, v in m.items():
        t = ytd(v, mm) if p in AGG else {y: sum(x for k, x in v.items() if k[:4] == y and int(k[5:7]) <= mm) for y in YRS}
        z[p] = t
    tot = z["TOTAL"]; put("q1057", "total_twh_2025", tot["2025"] / 1e6); put("q1057", "total_twh_2026", tot["2026"] / 1e6); put("q1057", "total_change_pct", pct(tot["2026"], tot["2025"]))
    ext = [p for p in z if p not in AGG and p not in EU27C]
    ch = {p: z[p].get("2026", 0) - z[p].get("2025", 0) for p in ext}
    o = sorted(ext, key=lambda p: (-ch[p], p))
    for i, p in enumerate(o[:3]):
        put("q1057", f"add{i + 1}", p); put("q1057", f"add{i + 1}_twh", ch[p] / 1e6); put("q1057", f"add{i + 1}_twh_2026", z[p].get("2026", 0) / 1e6); put("q1057", f"add{i + 1}_twh_2025", z[p].get("2025", 0) / 1e6)
    f_ = sorted(ext, key=lambda p: (ch[p], p))
    for i, p in enumerate(f_[:3]):
        put("q1057", f"fall{i + 1}", p); put("q1057", f"fall{i + 1}_twh", ch[p] / 1e6); put("q1057", f"fall{i + 1}_twh_2026", z[p].get("2026", 0) / 1e6)
    big = sorted(ext, key=lambda p: (-z[p].get("2026", 0), p))
    for i, p in enumerate(big[:3]):
        put("q1057", f"big{i + 1}", p); put("q1057", f"big{i + 1}_twh_2026", z[p].get("2026", 0) / 1e6); put("q1057", f"big{i + 1}_share_pct_2026", 100 * z[p].get("2026", 0) / tot["2026"])


def q1058():
    put("q1058", "refused", "eia_international_electricity_annual holds the US, Canada and Mexico, not India")
    g = collections.defaultdict(dict)
    for r in rows("eia_international_electricity_annual"):
        if r["variable"] == "generation" and r["value"] and r["entity"].split(":")[2] in ("30", "2"):
            g[r["entity"]][r["ts_utc"][:4]] = float(r["value"])
    for c in ("USA", "CAN", "MEX"):
        co = g[f"eia_intl:{c}:30"]; al = g[f"eia_intl:{c}:2"]
        for y in ("2014", "2024"):
            put("q1058", f"{c}_coal_mwh_{y}", co[y]); put("q1058", f"{c}_coal_share_pct_{y}", 100 * co[y] / al[y])
        put("q1058", f"{c}_coal_change_pct", pct(co["2024"], co["2014"]))


def q1059():
    put("q1059", "refused", "dst_dk_electricity_supply_annual holds production, imports, wind, hydro and the sun, not coal")
    v = collections.defaultdict(dict)
    for r in rows("dst_dk_electricity_supply_annual"):
        if r["value"]:
            v[r["variable"]][r["ts_utc"][:4]] = float(r["value"])
    for y in ("1990", "2025"):
        p = v["electricity_production"][y]; rest = p - sum(v[k].get(y, 0) for k in ("wind_power_supply", "hydro_power_supply", "solar_power_supply"))
        put("q1059", f"production_mwh_{y}", p); put("q1059", f"other_than_wind_hydro_sun_mwh_{y}", rest); put("q1059", f"other_share_pct_{y}", 100 * rest / p)
        put("q1059", f"wind_mwh_{y}", v["wind_power_supply"].get(y, 0)); put("q1059", f"solar_mwh_{y}", v["solar_power_supply"].get(y, 0))
        put("q1059", f"wind_sun_share_pct_{y}", 100 * (v["wind_power_supply"].get(y, 0) + v["solar_power_supply"].get(y, 0)) / p)


# ---------------- BC4. Trade between US regions
def q1060():
    s = collections.Counter(); n = collections.Counter(); net = collections.Counter()
    for r in rows("eia930_region_pair_hourly"):
        if r["value"] and r["ts_utc"][:4] in YRS and r["ts_utc"][5:10] <= "12-14":
            k = (r["entity"].split(":")[1], r["ts_utc"][:4]); v = float(r["value"])
            s[k] += abs(v); net[k] += v; n[k] += 1
    prs = sorted({p for p, _ in s})
    us = [p for p in prs if "CAN" not in p and "MEX" not in p]
    for p in prs:
        for y in YRS:
            put("q1060", f"{p}_abs_mwh_{y}", s[(p, y)]); put("q1060", f"{p}_net_mwh_{y}", net[(p, y)]); put("q1060", f"{p}_hours_{y}", n[(p, y)])
    o = sorted(us, key=lambda p: (-s[(p, "2026")], p))
    for i, p in enumerate(o[:3]):
        put("q1060", f"top{i + 1}", p); put("q1060", f"top{i + 1}_twh_2026", s[(p, "2026")] / 1e6); put("q1060", f"top{i + 1}_change_pct", pct(s[(p, "2026")], s[(p, "2025")]))
    g = sorted(us, key=lambda p: (-(s[(p, "2026")] - s[(p, "2025")]), p))
    put("q1060", "grew_most", g[0]); put("q1060", "grew_most_twh", (s[(g[0], "2026")] - s[(g[0], "2025")]) / 1e6)
    put("q1060", "us_pairs", len(us)); put("q1060", "rank_2025_of_top1", sorted(us, key=lambda p: (-s[(p, "2025")], p)).index(o[0]) + 1)


ALL = {f"q{n}": globals()[f"q{n}"] for n in range(1041, 1061)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersBC.json")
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
    open(os.path.join(HERE, "count_check_bc.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
