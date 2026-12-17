"""Chain 920, Part AU, route 2: the headline figures of q881 to q900 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAU.json).

Written from questions_au.md and the tables' shapes (runs/c920/shapes_au1.txt to shapes_au3.txt and the headers, read after the
questions were committed) before route 1's code was written, as rounds Y19 to Y44 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- A table that keeps several issues or releases is read at one (rows of the same key: the latest vintage).
- "This December" is set against the same calendar days of December 2025, and the last day held is named; a sum or a mean is taken
  over the hours or days held in both years.
- A price is named wholesale or retail; an extreme is given beside the typical.
Days: Central (UTC-6) for ERCOT and SPP, Pacific (UTC-8) for CAISO, UTC for EIA-930 and the weekly and daily EIA series.
Answered in part, each by name, where the table does not hold what the question asks:
- q881: forecasts are kept from 26 November 2026 only; seven airports, one per ISO. The change from the 5-days-ahead forecast to the
  1-day-ahead one for the same hour, target hours of 1 to 16 December 2026 (UTC).
- q882: ERCOT's forecast a day ahead (24h): the hours held after 16 December (Central) against the actual output of 1 to 15 December.
- q883: SPP's mid-term forecast for 16 to 22 December 2026 (the latest issue for each hour) against the actual peaks of 1 to 15
  December 2026 and of 16 to 22 December 2025.
- q884: CAISO's table holds the Western Energy Imbalance Market's transfers (not metered flows) from 10 November 2026 only: no
  December 2025. Transfers into CAISO (CISO) by pair, 1 to 14 December 2026 against 10 to 23 November 2026, Pacific days.
- q885: ERCOT's table holds day-ahead energy bought from 23 September 2026 only: no December 2025. 1 to 12 December against 1 to 12
  November 2026, Central days.
- q889: early December 2026 against early September 2026 and early December 2025 (EIA-930 holds batteries from November 2024).
- q890: the table holds CAISO and SPP only.
- q893: the table holds each grid's records of shares and carbon, not MW, and no batteries.
- q894: eia930_all_demand begins 26 August 2026: no 2025, and only the part of 2026 from 26 August.
- q895: CAISO and SPP only.
- q896: nine places: CAISO's seven price points and SPP's two hubs.
- q898: the table holds each planning area's revisions of its forecast between filings, not growth; areas by FERC id only.
- q900: the ERW's monthly summary of ERCOT's day-ahead reserve prices (mean clearing price for each product).

Usage: python count_csv_au.py [--only q881,q885,...]   Writes count_check_au.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_au_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_au_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def shift(ts, hours):
    """A UTC ts_utc moved by hours, as 'YYYY-MM-DDTHH' (local time for a negative shift)."""
    t = datetime.datetime.strptime(ts[:13], "%Y-%m-%dT%H") + datetime.timedelta(hours=hours)
    return t.strftime("%Y-%m-%dT%H")


def shift5(ts, hours):
    t = datetime.datetime.strptime(ts[:16], "%Y-%m-%dT%H:%M") + datetime.timedelta(hours=hours)
    return t.strftime("%Y-%m-%dT%H:%M")


# ---------------- AU1
def q881():
    v = {}
    for r in rows("weather_forecast_issued_hourly"):
        if r["variable"] in ("temperature_f_lead5d", "temperature_f_lead1d") and r["value"] != "" and "2026-12-01" <= r["ts_utc"][:10] <= "2026-12-16":
            k = (r["entity"].split(":")[1], r["ts_utc"][:13], r["variable"][-2:-1])
            if k not in v or r["vintage"] > v[k][1]:
                v[k] = (float(r["value"]), r["vintage"])
    cs = sorted({c for c, _, _ in v}); allc = []; big = (0.0, "", "")
    for c in cs:
        ch = []
        for (cc, t, l), (x, _) in v.items():
            if cc == c and l == "1" and (c, t, "5") in v:
                d = x - v[(c, t, "5")][0]; ch.append(d)
                if (abs(d), c, t) > (abs(big[0]), big[1], big[2]):
                    big = (d, c, t)
        allc += ch
        put("q881", f"{c}_hours", len(ch)); put("q881", f"{c}_mean_abs_change_f", statistics.mean(abs(d) for d in ch))
        put("q881", f"{c}_mean_change_f", statistics.mean(ch)); put("q881", f"{c}_over_5f", sum(abs(d) > 5 for d in ch))
    put("q881", "cities", len(cs)); put("q881", "mean_abs_change_f", statistics.mean(abs(d) for d in allc)); put("q881", "hours", len(allc))
    put("q881", "share_over_5f_pct", 100 * sum(abs(d) > 5 for d in allc) / len(allc))
    put("q881", "largest_change_f", big[0]); put("q881", "largest_city", big[1]); put("q881", "largest_hour", big[2])
    put("q881", "most_changed_city", max(cs, key=lambda c: (R2["q881"][f"{c}_mean_abs_change_f"], c)))


def q882():
    v = collections.defaultdict(dict)
    for r in rows("ercot_wind_solar_forecast"):
        if r["value"] != "":
            v[r["ts_utc"][:13]][r["variable"]] = float(r["value"])
    fut = sorted(t for t in v if shift(t, -6)[:10] >= "2026-12-17" and "wind_forecast_24h_mw" in v[t] and "solar_forecast_24h_mw" in v[t])
    act = sorted(t for t in v if "2026-12-01" <= shift(t, -6)[:10] <= "2026-12-15" and "wind_actual_mw" in v[t] and "solar_actual_mw" in v[t])
    f_ = [v[t]["wind_forecast_24h_mw"] + v[t]["solar_forecast_24h_mw"] for t in fut]; a_ = [v[t]["wind_actual_mw"] + v[t]["solar_actual_mw"] for t in act]
    put("q882", "forecast_hours", len(fut)); put("q882", "forecast_first_hour", fut[0]); put("q882", "forecast_last_hour", fut[-1])
    put("q882", "forecast_mean_mw", statistics.mean(f_)); put("q882", "forecast_min_mw", min(f_)); put("q882", "forecast_max_mw", max(f_))
    put("q882", "forecast_wind_mean_mw", statistics.mean(v[t]["wind_forecast_24h_mw"] for t in fut))
    put("q882", "forecast_solar_mean_mw", statistics.mean(v[t]["solar_forecast_24h_mw"] for t in fut))
    put("q882", "forecast_min_hour", min(fut, key=lambda t: (v[t]["wind_forecast_24h_mw"] + v[t]["solar_forecast_24h_mw"], t)))
    put("q882", "actual_hours", len(act)); put("q882", "actual_mean_mw", statistics.mean(a_)); put("q882", "actual_min_mw", min(a_)); put("q882", "actual_max_mw", max(a_))
    put("q882", "actual_wind_mean_mw", statistics.mean(v[t]["wind_actual_mw"] for t in act))
    put("q882", "change_pct", pct(R2["q882"]["forecast_mean_mw"], R2["q882"]["actual_mean_mw"]))
    both = [t for t in act if "wind_forecast_24h_mw" in v[t]]
    put("q882", "dec_wind_hours_both", len(both))
    put("q882", "dec_wind_mae_mw", statistics.mean(abs(v[t]["wind_forecast_24h_mw"] - v[t]["wind_actual_mw"]) for t in both))


def q883():
    fc = {}; ac = {}
    for r in rows("spp_mtlf_hourly"):
        if r["entity"] != "spp:SPP" or r["value"] == "":
            continue
        t = r["ts_utc"][:13]; d = shift(t, -6)[:10]
        if r["variable"] == "load_forecast_mtlf_mw" and "2026-12-16" <= d <= "2026-12-22":
            if t not in fc or r["vintage"] > fc[t][1]:
                fc[t] = (float(r["value"]), r["vintage"])
        elif r["variable"] == "load_actual_mw" and (("2026-12-01" <= d <= "2026-12-15") or ("2025-12-16" <= d <= "2025-12-22") or ("2025-12-01" <= d <= "2025-12-15")):
            if t not in ac or r["vintage"] > ac[t][1]:
                ac[t] = (float(r["value"]), r["vintage"])
    top = max(fc, key=lambda t: (fc[t][0], t))
    put("q883", "forecast_hours", len(fc)); put("q883", "forecast_peak_mw", fc[top][0]); put("q883", "forecast_peak_hour", top)
    put("q883", "forecast_issue_of_peak", fc[top][1]); put("q883", "forecast_last_hour", max(fc))
    for nm, (a, b) in (("dec26", ("2026-12-01", "2026-12-15")), ("xmas25", ("2025-12-16", "2025-12-22")), ("dec25", ("2025-12-01", "2025-12-15"))):
        hs = [t for t in ac if a <= shift(t, -6)[:10] <= b]
        tp = max(hs, key=lambda t: (ac[t][0], t))
        put("q883", f"{nm}_hours", len(hs)); put("q883", f"{nm}_peak_mw", ac[tp][0]); put("q883", f"{nm}_peak_hour", tp)
    put("q883", "forecast_vs_dec26_pct", pct(fc[top][0], R2["q883"]["dec26_peak_mw"]))
    put("q883", "forecast_vs_xmas25_pct", pct(fc[top][0], R2["q883"]["xmas25_peak_mw"]))


# ---------------- AU2
def q884():
    imp = collections.defaultdict(float); n = collections.Counter()
    for r in rows("caiso_tie_flows_5min"):
        p = r["entity"].split(":")[1]; a, b = p.split("-")
        if "CISO" not in (a, b) or r["value"] == "":
            continue
        d = shift5(r["ts_utc"], -8)[:10]
        s = "dec" if "2026-12-01" <= d <= "2026-12-14" else "nov" if "2026-11-10" <= d <= "2026-11-23" else None
        if s:
            x = float(r["value"]) * (1 if b == "CISO" else -1) / 12.0   # into CISO, MWh in the five minutes
            other = a if b == "CISO" else b
            imp[(s, other)] += x; n[(s, other)] += 1
    ps = sorted({o for _, o in imp})
    for s in ("dec", "nov"):
        put("q884", f"{s}_net_import_mwh", sum(imp[(s, o)] for o in ps))
        put("q884", f"{s}_top_in", max(ps, key=lambda o: (imp[(s, o)], o))); put("q884", f"{s}_top_out", min(ps, key=lambda o: (imp[(s, o)], o)))
        for o in ps:
            put("q884", f"{s}_{o}_mwh", imp[(s, o)]); put("q884", f"{s}_{o}_intervals", n[(s, o)])
    put("q884", "partners", len(ps))


def q885():
    v = {}
    for r in rows("ercot_dam_cleared_energy"):
        if r["value"] != "":
            v[r["ts_utc"][:13]] = float(r["value"])
    for s, (a, b) in (("dec", ("2026-12-01", "2026-12-12")), ("nov", ("2026-11-01", "2026-11-30"))):
        hs = [t for t in v if a <= shift(t, -6)[:10] <= b]
        put("q885", f"{s}_first_day", min(shift(t, -6)[:10] for t in hs)); put("q885", f"{s}_last_day", max(shift(t, -6)[:10] for t in hs))
        put("q885", f"{s}_hours", len(hs)); put("q885", f"{s}_mwh", sum(v[t] for t in hs)); put("q885", f"{s}_mean_mw", statistics.mean(v[t] for t in hs))
        tp = max(hs, key=lambda t: (v[t], t)); put("q885", f"{s}_peak_mwh", v[tp]); put("q885", f"{s}_peak_hour", tp)
    put("q885", "change_pct", pct(R2["q885"]["dec_mean_mw"], R2["q885"]["nov_mean_mw"]))
    put("q885", "first_hour", min(v)); put("q885", "last_hour", max(v))


def q886():
    day = collections.defaultdict(list)
    for r in rows("caiso_battery_storage"):
        if r["variable"] == "batteries_mw" and r["value"] != "":
            lt = shift5(r["ts_utc"], -8)
            if lt[:4] in YRS and "12-01" <= lt[5:10] <= "12-15":
                day[lt[:10]].append((float(r["value"]), lt))
    for y in YRS:
        ds = sorted(d for d in day if d[:4] == y)
        mx = [max(day[d]) for d in ds]
        put("q886", f"days_{y}", len(ds)); put("q886", f"mean_daily_max_mw_{y}", statistics.mean(m for m, _ in mx))
        top = max(mx); put("q886", f"max_mw_{y}", top[0]); put("q886", f"max_time_{y}", top[1])
        hrs = collections.Counter(t[11:13] for _, t in mx)
        put("q886", f"commonest_hour_{y}", max(hrs, key=lambda h: (hrs[h], h))); put("q886", f"commonest_hour_days_{y}", hrs[max(hrs, key=lambda h: (hrs[h], h))])
        put("q886", f"intervals_{y}", sum(len(day[d]) for d in ds))
    put("q886", "mean_daily_max_change_pct", pct(R2["q886"]["mean_daily_max_mw_2026"], R2["q886"]["mean_daily_max_mw_2025"]))


def q887():
    R2.pop("q887", None)
    for REG in ("caiso:AS_CAISO_EXP", "caiso:AS_CAISO"):
        q887_one(REG)


def q887_one(REG):
    v = {}
    pre = "" if REG.endswith("EXP") else "sys_"
    for r in rows("caiso_as_prices"):
        if r["entity"] == REG and r["value"] != "":
            lt = shift(r["ts_utc"], -8)
            if lt[:4] in YRS and "12-01" <= lt[5:10] <= "12-15":
                v[(r["variable"][-2:], lt)] = float(r["value"])
    for p in ("nr", "rd", "ru", "sr"):
        both = [t[4:] for (pp, t) in v if pp == p and t[:4] == "2026" and (p, "2025" + t[4:]) in v]
        for y in YRS:
            xs = [v[(p, y + t)] for t in both]
            put("q887", f"{pre}{p}_mean_{y}", statistics.mean(xs)); put("q887", f"{pre}{p}_max_{y}", max(xs))
        put("q887", f"{pre}{p}_hours", len(both))
        put("q887", f"{pre}{p}_zero_hours_2025", sum(v[(p, "2025" + t)] == 0 for t in both)); put("q887", f"{pre}{p}_zero_hours_2026", sum(v[(p, "2026" + t)] == 0 for t in both))
        if R2["q887"][f"{pre}{p}_mean_2025"] > 0:
            put("q887", f"{pre}{p}_change_pct", pct(R2["q887"][f"{pre}{p}_mean_2026"], R2["q887"][f"{pre}{p}_mean_2025"]))
        else:
            put("q887", f"{pre}{p}_change_pct", "no change: the 2025 mean is 0")


def q888():
    v = {}
    for r in rows("caiso_curtailment_daily"):
        if r["value"] != "" and r["ts_utc"][:4] in YRS and "12-01" <= r["ts_utc"][5:10] <= "12-14":
            v[(r["variable"], r["ts_utc"][:10])] = float(r["value"])
    for y in YRS:
        for k in ("curtailed_solar_mwh", "curtailed_wind_mwh", "solar_generation_mwh", "wind_generation_mwh"):
            ds = [d for (kk, d) in v if kk == k and d[:4] == y]
            put("q888", f"{k}_{y}", sum(v[(k, d)] for d in ds)); put("q888", f"{k}_days_{y}", len(ds))
        c = R2["q888"][f"curtailed_solar_mwh_{y}"] + R2["q888"][f"curtailed_wind_mwh_{y}"]
        put("q888", f"curtailed_mwh_{y}", c)
        put("q888", f"source_{y}", sorted({r["source"] for r in rows("caiso_curtailment_daily") if r["variable"] == "curtailed_wind_mwh" and r["ts_utc"][:10] == f"{y}-12-01"})[0])
    put("q888", "change_pct", pct(R2["q888"]["curtailed_mwh_2026"], R2["q888"]["curtailed_mwh_2025"]))


def q889():
    v = collections.defaultdict(dict)
    for r in rows("eia930_all_storage"):
        if r["entity"] == "eia930:US48" and r["value"] != "":
            v[r["ts_utc"][:10]][r["ts_utc"][11:13]] = float(r["value"])
    for s, (a, b) in (("dec26", ("2026-12-01", "2026-12-14")), ("sep26", ("2026-09-01", "2026-09-14")), ("dec25", ("2025-12-01", "2025-12-14"))):
        ds = sorted(d for d in v if a <= d <= b and len(v[d]) == 24)
        mx = [max(v[d].values()) for d in ds]
        put("q889", f"{s}_days", len(ds)); put("q889", f"{s}_mean_daily_max_mw", statistics.mean(mx)); put("q889", f"{s}_max_mw", max(mx))
        top = max(ds, key=lambda d: (max(v[d].values()), d)); put("q889", f"{s}_max_day", top)
        hrs = collections.Counter(max(v[d], key=lambda h: (v[d][h], h)) for d in ds)
        put("q889", f"{s}_commonest_hour_utc", max(hrs, key=lambda h: (hrs[h], h)))
    put("q889", "dec_vs_sep_pct", pct(R2["q889"]["dec26_mean_daily_max_mw"], R2["q889"]["sep26_mean_daily_max_mw"]))
    put("q889", "dec_vs_dec25_pct", pct(R2["q889"]["dec26_mean_daily_max_mw"], R2["q889"]["dec25_mean_daily_max_mw"]))


def q890():
    v = {}
    for r in rows("generation_outages_hourly"):
        if r["entity"] in ("caiso:ISO", "spp:SPP") and r["value"] != "" and r["ts_utc"][:4] in YRS and "12-01" <= r["ts_utc"][5:10] <= "12-15":
            v[(r["entity"].split(":")[0], r["variable"][10:], r["ts_utc"][:13])] = float(r["value"])
    for mk in ("caiso", "spp"):
        ks = sorted({k for m, k, _ in v if m == mk})
        for k in ks:
            both = [t[4:] for (m, kk, t) in v if m == mk and kk == k and t[:4] == "2026" and (mk, k, "2025" + t[4:]) in v]
            if not both:
                continue
            for y in YRS:
                put("q890", f"{mk}_{k}_mean_mw_{y}", statistics.mean(v[(mk, k, y + t)] for t in both))
            put("q890", f"{mk}_{k}_hours", len(both))
        fuels = [k for k in ks if k not in ("total", "forced", "planned") and f"{mk}_{k}_mean_mw_2026" in R2.get("q890", {})]
        if fuels:
            put("q890", f"{mk}_top_fuel_2026", max(fuels, key=lambda k: (R2["q890"][f"{mk}_{k}_mean_mw_2026"], k)))
        if f"{mk}_total_mean_mw_2026" in R2["q890"]:
            put("q890", f"{mk}_total_change_pct", pct(R2["q890"][f"{mk}_total_mean_mw_2026"], R2["q890"][f"{mk}_total_mean_mw_2025"]))


def q891():
    S = {"jet_gulf": "eia:EER_EPJK_PF4_RGC_DPG", "heating_oil_ny": "eia:EER_EPD2F_PF4_Y35NY_DPG"}
    v = {}
    for r in rows("eia_product_spot_prices"):
        for k, e in S.items():
            if r["entity"] == e and r["value"] != "":
                v[(k, r["ts_utc"][:10])] = float(r["value"])
    last = max(d for _, d in v); put("q891", "last_day", last)
    for k in S:
        for y in YRS:
            ds = [d for (kk, d) in v if kk == k and d[:4] == y and "12-01" <= d[5:] <= last[5:]]
            put("q891", f"{k}_mean_{y}", statistics.mean(v[(k, d)] for d in ds)); put("q891", f"{k}_days_{y}", len(ds))
        put("q891", f"{k}_change_pct", pct(R2["q891"][f"{k}_mean_2026"], R2["q891"][f"{k}_mean_2025"]))


def q892():
    v = {}
    for r in rows("eia_petroleum_trade_weekly"):
        if r["value"] != "":
            v[(r["entity"].split(":")[1], r["ts_utc"][:10])] = float(r["value"])
    for k in ("WCREXUS2", "WCRIMUS2", "WCRNTUS2"):
        for y in YRS:
            ws = [d for (kk, d) in v if kk == k and d[:7] == f"{y}-11"]
            put("q892", f"{k}_nov_mean_{y}", statistics.mean(v[(k, d)] for d in ws)); put("q892", f"{k}_nov_weeks_{y}", len(ws))
        put("q892", f"{k}_change_pct", pct(R2["q892"][f"{k}_nov_mean_2026"], R2["q892"][f"{k}_nov_mean_2025"]))
    ex = sorted(d for (k, d) in v if k == "WCREXUS2")
    put("q892", "last_week", ex[-1]); put("q892", "last_week_exports", v[("WCREXUS2", ex[-1])])
    top = max((d for d in ex if d[:4] == "2026"), key=lambda d: (v[("WCREXUS2", d)], d))
    put("q892", "max_week_2026", top); put("q892", "max_week_2026_exports", v[("WCREXUS2", top)])
    put("q892", "max_ever_exports", max(v[("WCREXUS2", d)] for d in ex)); put("q892", "max_ever_week", max(ex, key=lambda d: (v[("WCREXUS2", d)], d)))


# ---------------- AU3
def q893():
    v = {}; side = {}
    for r in rows("generation_mix_records"):
        if r["variable"].startswith("year_") and r["value"] != "" and r["x_period"].isdigit():
            v[(r["entity"].split(":")[1], r["variable"][5:], r["x_period"])] = (float(r["value"]), r["ts_utc"][:13])
            side[(r["entity"].split(":")[1], r["variable"][5:], r["x_period"])] = r["x_side"]
    isos = sorted({i for i, _, _ in v}); n = 0
    for i in isos:
        for k in ("wind_solar_share_max_pct", "solar_share_max_pct", "wind_share_max_pct", "cleanest_hour_kgco2_per_mwh"):
            if (i, k, "2026") not in v:
                continue
            x, t = v[(i, k, "2026")]
            prev = [v[(i, k, y)][0] for y in map(str, range(2019, 2026)) if (i, k, y) in v]
            put("q893", f"{i}_{k}_years_before", len(prev)); put("q893", f"{i}_{k}_2026_side", side[(i, k, "2026")])
            put("q893", f"{i}_{k}_sides_before", ",".join(sorted({side[(i, k, y)] for y in map(str, range(2019, 2026)) if (i, k, y) in v})))
            if not prev:
                put("q893", f"{i}_{k}_2026", x); put("q893", f"{i}_{k}_2026_hour", t)
                continue
            best = min(prev) if k.startswith("cleanest") else max(prev)
            rec = (x < best) if k.startswith("cleanest") else (x > best)
            put("q893", f"{i}_{k}_2026", x); put("q893", f"{i}_{k}_2026_hour", t); put("q893", f"{i}_{k}_best_before", best); put("q893", f"{i}_{k}_record", rec)
            n += rec
    put("q893", "records_2026", n); put("q893", "isos", len(isos))


def q894():
    v = collections.defaultdict(dict)
    for r in rows("eia930_all_demand"):
        if r["entity"] == "eia930:US48" and r["variable"] == "demand_mw" and r["value"] != "":
            v[r["ts_utc"][:10]][r["ts_utc"][11:13]] = float(r["value"])
    ds = sorted(d for d in v if len(v[d]) == 24)
    tot = {d: sum(v[d].values()) for d in ds}
    top = max(ds, key=lambda d: (tot[d], d)); put("q894", "days", len(ds)); put("q894", "first_day", ds[0]); put("q894", "last_day", ds[-1])
    put("q894", "top_day", top); put("q894", "top_day_mwh", tot[top]); put("q894", "median_day_mwh", statistics.median(tot.values()))
    hr = max(((d, h) for d in v for h in v[d]), key=lambda z: (v[z[0]][z[1]], z))
    put("q894", "peak_hour", f"{hr[0]}T{hr[1]}"); put("q894", "peak_hour_mw", v[hr[0]][hr[1]])
    dec = [d for d in ds if d >= "2026-12-01"]; dtop = max(dec, key=lambda d: (tot[d], d))
    put("q894", "dec_top_day", dtop); put("q894", "dec_top_day_mwh", tot[dtop])


def q895():
    v = {}
    for r in rows("iso_curtailment_monthly"):
        if r["variable"] in ("curtailed_solar_mwh", "curtailed_wind_mwh") and r["value"] != "" and r["ts_utc"][:4] in YRS:
            v[(r["entity"].split(":")[0], r["variable"].split("_")[1], r["ts_utc"][:7])] = float(r["value"])
    for mk in ("caiso", "spp"):
        ms = sorted({m[5:] for (k, _, m) in v if k == mk and m[:4] == "2026"} & {m[5:] for (k, _, m) in v if k == mk and m[:4] == "2025"})
        for y in YRS:
            s = sum(v.get((mk, f, f"{y}-{m}"), 0.0) for f in ("solar", "wind") for m in ms)
            put("q895", f"{mk}_mwh_{y}", s)
            for f in ("solar", "wind"):
                put("q895", f"{mk}_{f}_mwh_{y}", sum(v.get((mk, f, f"{y}-{m}"), 0.0) for m in ms))
        put("q895", f"{mk}_months", len(ms)); put("q895", f"{mk}_change_pct", pct(R2["q895"][f"{mk}_mwh_2026"], R2["q895"][f"{mk}_mwh_2025"]))
    put("q895", "top_2026", max(("caiso", "spp"), key=lambda mk: R2["q895"][f"{mk}_mwh_2026"]))
    # Round Y45 kept Y40 (CAISO): its share of output, its reasons, each month, and each year's January to November since 2015
    w = {}
    for r in rows("iso_curtailment_monthly"):
        if r["entity"] == "caiso:ISO" and r["value"] != "":
            w[(r["variable"], r["ts_utc"][:7])] = float(r["value"])
    both = [m for m in (f"{k:02d}" for k in range(1, 12)) if all(("share_curtailed_mwh", f"{y}-{m}") in w and ("share_output_mwh", f"{y}-{m}") in w for y in YRS)]
    put("q895", "caiso_share_months", len(both)); put("q895", "caiso_share_months_missing", ",".join(m for m in (f"{k:02d}" for k in range(1, 12)) if m not in both))
    for y in YRS:
        c = sum(w[("share_curtailed_mwh", f"{y}-{m}")] for m in both); o = sum(w[("share_output_mwh", f"{y}-{m}")] for m in both)
        put("q895", f"caiso_share_curtailed_mwh_{y}", c); put("q895", f"caiso_share_output_mwh_{y}", o); put("q895", f"caiso_share_pct_{y}", 100 * c / (c + o))
        loc = sum(w.get((f"curtailed_{f}_local_mwh", f"{y}-{m:02d}"), 0.0) for f in ("solar", "wind") for m in range(1, 12))
        sy = sum(w.get((f"curtailed_{f}_system_mwh", f"{y}-{m:02d}"), 0.0) for f in ("solar", "wind") for m in range(1, 12))
        put("q895", f"caiso_local_mwh_{y}", loc); put("q895", f"caiso_system_mwh_{y}", sy); put("q895", f"caiso_local_share_pct_{y}", 100 * loc / (loc + sy))
        for m in range(1, 12):
            put("q895", f"caiso_month_mwh_{y}-{m:02d}", sum(w.get((f"curtailed_{f}_mwh", f"{y}-{m:02d}"), 0.0) for f in ("solar", "wind")))
    put("q895", "caiso_output_change_pct", pct(R2["q895"]["caiso_share_output_mwh_2026"], R2["q895"]["caiso_share_output_mwh_2025"]))
    yrs = []
    for y in range(2015, 2027):
        ms = [f"{y}-{m:02d}" for m in range(1, 12)]
        if all(("curtailed_solar_mwh", m) in w and ("curtailed_wind_mwh", m) in w for m in ms):
            put("q895", f"caiso_jan_nov_mwh_{y}", sum(w[(f"curtailed_{f}_mwh", m)] for f in ("solar", "wind") for m in ms)); yrs.append(str(y))
    put("q895", "caiso_jan_nov_years", ",".join(yrs))
    put("q895", "caiso_jan_nov_top_year", max(yrs, key=lambda y: (R2["q895"][f"caiso_jan_nov_mwh_{y}"], y)))
    put("q895", "caiso_jan_nov_rank_2026", sorted(yrs, key=lambda y: -R2["q895"][f"caiso_jan_nov_mwh_{y}"]).index("2026") + 1)


def q896():
    v = collections.defaultdict(dict)
    for r in rows("price_congestion_monthly"):
        if r["value"] != "" and r["ts_utc"][:4] in YRS and r["ts_utc"][5:7] <= "11":
            v[(r["entity"], r["ts_utc"][:7])][r["variable"]] = float(r["value"])
    es = sorted({e for e, _ in v}); m = {}
    for e in es:
        ms = sorted({k[1][5:] for k in v if k[0] == e and k[1][:4] == "2026"} & {k[1][5:] for k in v if k[0] == e and k[1][:4] == "2025"})
        for y in YRS:
            h = sum(v[(e, f"{y}-{mm}")]["hours_held"] for mm in ms)
            m[(e, y)] = sum(v[(e, f"{y}-{mm}")]["congestion_mean"] * v[(e, f"{y}-{mm}")]["hours_held"] for mm in ms) / h
            put("q896", f"{e.split(':')[1]}_congestion_{y}", m[(e, y)])
            put("q896", f"{e.split(':')[1]}_lmp_{y}", sum(v[(e, f"{y}-{mm}")]["lmp_mean"] * v[(e, f"{y}-{mm}")]["hours_held"] for mm in ms) / h)
        put("q896", f"{e.split(':')[1]}_months", len(ms))
    put("q896", "places", len(es))
    put("q896", "top_2026", max(es, key=lambda e: (m[(e, "2026")], e)).split(":")[1]); put("q896", "top_2025", max(es, key=lambda e: (m[(e, "2025")], e)).split(":")[1])
    put("q896", "lowest_2026", min(es, key=lambda e: (m[(e, "2026")], e)).split(":")[1])


# ---------------- AU4
def q897():
    v = {}
    for r in rows("ercot_cdr_reserve_margins"):
        if r["variable"] in ("reserve_margin", "total_capacity", "firm_peak_load", "total_seasonal_load") and r["value"] != "":
            v[(r["entity"].split(":", 1)[1], r["node"], r["variable"])] = float(r["value"])
    put("q897", "report", sorted({r["x_report"] for r in rows("ercot_cdr_reserve_margins")})[-1])
    for e, nd, k in sorted(v):
        if e in ("summer:peak_load", "summer:peak_net_load", "winter:peak_load", "winter:peak_net_load"):
            put("q897", f"{e.replace(':', '_')}_{nd.split(',')[0].replace(' ', '_').replace('/', '_')}_{k}", v[(e, nd, k)])


def q898():
    v = {}
    for r in rows("ferc714_forecast_growth"):
        if r["value"] != "" and r["variable"] in ("summer_peak_revision_1y_mw", "summer_peak_revision_1y_pct") and r["ts_utc"][:4] == "2027":
            k = (r["entity"], r["variable"], r["x_report_year"])
            v[k] = float(r["value"])
    ry = max(y for _, _, y in v); put("q898", "report_year", ry)
    es = sorted(e for e, k, y in v if y == ry and k == "summer_peak_revision_1y_mw")
    mw = {e: v[(e, "summer_peak_revision_1y_mw", ry)] for e in es}
    put("q898", "areas", len(es)); put("q898", "sum_revision_mw", sum(mw.values())); put("q898", "areas_raised", sum(x > 0 for x in mw.values()))
    put("q898", "areas_lowered", sum(x < 0 for x in mw.values()))
    top = max(es, key=lambda e: (mw[e], e)); put("q898", "top_area", top); put("q898", "top_area_mw", mw[top])
    if (top, "summer_peak_revision_1y_pct", ry) in v:
        put("q898", "top_area_pct", v[(top, "summer_peak_revision_1y_pct", ry)])
    pv = [v[(e, "summer_peak_revision_1y_pct", ry)] for e in es if (e, "summer_peak_revision_1y_pct", ry) in v]
    put("q898", "median_revision_pct", statistics.median(pv))
    prev = str(int(ry) - 1); ep = [e for e, k, y in v if y == prev and k == "summer_peak_revision_1y_mw"]
    put("q898", "sum_revision_mw_prev_report", sum(v[(e, "summer_peak_revision_1y_mw", prev)] for e in ep)); put("q898", "areas_prev_report", len(ep))


def q899():
    v = {}
    for r in rows("carb_lcfs_credit_prices"):
        if r["variable"] == "credit_price_weekly_avg" and r["value"] != "":
            v[r["ts_utc"][:10]] = float(r["value"])
    for y in YRS:
        ws = [d for d in v if d[:7] == f"{y}-11"]
        put("q899", f"nov_mean_{y}", statistics.mean(v[d] for d in ws)); put("q899", f"nov_weeks_{y}", len(ws))
    put("q899", "change_pct", pct(R2["q899"]["nov_mean_2026"], R2["q899"]["nov_mean_2025"]))
    last = max(v); put("q899", "last_week", last); put("q899", "last_price", v[last])
    y26 = [d for d in v if d[:4] == "2026"]
    put("q899", "max_2026", max(v[d] for d in y26)); put("q899", "min_2026", min(v[d] for d in y26))
    put("q899", "max_ever", max(v.values())); put("q899", "max_ever_week", max(v, key=lambda d: (v[d], d)))


def q900():
    v = {}
    for r in rows("ercot_as_prices_monthly"):
        if r["variable"] == "mcpc_dam_mean" and r["value"] != "" and r["ts_utc"][5:7] == "10":
            v[(r["entity"].split(":")[1], r["ts_utc"][:4])] = float(r["value"])
    for p in sorted({p for p, _ in v}):
        ys = sorted(y for pp, y in v if pp == p)
        for y in ys:
            put("q900", f"{p}_{y}", v[(p, y)])
        put("q900", f"{p}_years", len(ys)); put("q900", f"{p}_top_year", max(ys, key=lambda y: (v[(p, y)], y)))
        if "2026" in ys:
            put("q900", f"{p}_rank_2026", sorted(ys, key=lambda y: -v[(p, y)]).index("2026") + 1)


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(881, 901)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))   # after each question, so a failure keeps the ones before it

    p = os.path.join(HERE, "answersAU.json")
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
    open(os.path.join(HERE, "count_check_au.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
