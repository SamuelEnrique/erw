"""Chain 920, Part AV, route 2: the headline figures of q901 to q920 counted from the source tables with the csv module alone
(no pandas, no numpy), then set beside route 1 (answersAV.json).

Written from questions_av.md and the tables' shapes (runs/c920/shapes_av1.txt, shapes_av2.txt and the headers, read after the
questions were committed) before route 1's code was written, as rounds Y19 to Y45 asked:
- Each figure is defined on its own; every series is matched to the header's own name for it; no total row is summed with its parts.
- "This December" is set against the same calendar days of December 2025, over the hours or days held in both years, and the last
  day held is named. Days: Pacific (UTC-8) for CAISO, Central (UTC-6) for ERCOT and SPP, UTC for EIA-930's hourly tables.
- A price is named wholesale or retail; an extreme is given beside the typical.
Refused as asked, each by name:
- q917: eia_petroleum_supply_weekly holds no jet fuel supplied (its 30 series are crude oil, refinery inputs and use, stocks, trade).
- q919: eia_steo_forecasts holds prices, ratios and an index, no quantity of electricity sold.
Answered in part, each by name:
- q901: CAISO's three zones summed (NP15, SP15, ZP26), the hours with all six series in both years.
- q902: CAISO's Today's Outlook; a share of the sum of its supply columns other than batteries (batteries given apart).
- q904: day-ahead cleared load against the system load of caiso_area_load_hourly (a second table) over the hours both hold.
- q911: eia930_all_interchange begins 13 September 2026; the US balancing authorities' own reports with Canadian and Mexican neighbours.
- q912: 2026 to 15 December; each pair once, from the report of the authority first in alphabetical order; balancing authorities only.
- q920: the table holds Brent, WTI and Henry Hub, no propane: WTI and Brent.

Usage: python count_csv_av.py [--only q901,q905,...]   Writes count_check_av.txt beside it; exit 1 if any figure differs or is
missing from route 1. --only counts those questions and keeps the rest from the last run's cache (runs/c920/count_av_cache.json).
"""
import collections, csv, datetime, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "C:/Users/Shared/Documents/erw/warehouse/output"
CACHE = "C:/Users/Shared/Documents/erw-w3/runs/c920/count_av_cache.json"
csv.field_size_limit(10 ** 9)
R2 = {}
YRS = ("2025", "2026")
REGIONS = {"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX", "US48", "CAN", "MEX"}
CANADA = {"AESO", "BCHA", "HQT", "IESO", "MHEB", "NBSO", "SPC"}
MEXICO = {"CEN", "CFE"}


def rows(table):
    with open(f"{OUT}/{table}.csv", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(l for l in f if not l.startswith("#"))


def put(q, k, v):
    R2.setdefault(q, {})[k] = v


def pct(a, b):
    return 100 * (a / b - 1)


def shift(ts, hours):
    t = datetime.datetime.strptime(ts[:13], "%Y-%m-%dT%H") + datetime.timedelta(hours=hours)
    return t.strftime("%Y-%m-%dT%H")


def dec(d, last):
    return d[:4] in YRS and "12-01" <= d[5:10] <= last


# ---------------- AV1. California this December
def q901():
    v = collections.defaultdict(dict)
    for r in rows("caiso_wind_solar_forecast"):
        if r["variable"].startswith("solar_") and r["value"] != "":
            lt = shift(r["ts_utc"], -8)
            if dec(lt, "12-15"):
                v[lt][(r["entity"], r["variable"])] = float(r["value"])
    Z = ("caiso:NP15", "caiso:SP15", "caiso:ZP26")
    full = {t for t in v if all((z, k) in v[t] for z in Z for k in ("solar_actual_mw", "solar_forecast_dam_mw"))}
    both = sorted(t[4:] for t in full if t[:4] == "2026" and "2025" + t[4:] in full)
    for y in YRS:
        a = [sum(v[y + t][(z, "solar_actual_mw")] for z in Z) for t in both]
        fc = [sum(v[y + t][(z, "solar_forecast_dam_mw")] for z in Z) for t in both]
        put("q901", f"actual_mwh_{y}", sum(a)); put("q901", f"forecast_mwh_{y}", sum(fc))
        put("q901", f"abs_miss_pct_{y}", 100 * sum(abs(x - y_) for x, y_ in zip(fc, a)) / sum(a))
        put("q901", f"bias_pct_{y}", 100 * (sum(fc) - sum(a)) / sum(a))
        i = max(range(len(both)), key=lambda k: (abs(fc[k] - a[k]), both[k]))
        put("q901", f"largest_miss_mw_{y}", fc[i] - a[i]); put("q901", f"largest_miss_hour_{y}", y + both[i])
    put("q901", "hours", len(both)); put("q901", "actual_change_pct", pct(R2["q901"]["actual_mwh_2026"], R2["q901"]["actual_mwh_2025"]))


def q902():
    v = collections.defaultdict(dict)
    for r in rows("caiso_fuel_supply"):
        if r["value"] != "":
            lt = shift(r["ts_utc"], -8)
            if dec(lt, "12-15"):
                v[lt][r["variable"][:-3]] = float(r["value"])
    ks = sorted({k for t in v for k in v[t]})
    full = {t for t in v if len(v[t]) == len(ks)}
    both = sorted(t[4:] for t in full if t[:4] == "2026" and "2025" + t[4:] in full)
    for y in YRS:
        tot = sum(sum(x for k, x in v[y + t].items() if k != "batteries") for t in both)
        put("q902", f"supply_mwh_{y}", tot)
        for k in ks:
            s = sum(v[y + t][k] for t in both)
            put("q902", f"{k}_mwh_{y}", s)
            if k != "batteries":
                put("q902", f"{k}_share_pct_{y}", 100 * s / tot)
    put("q902", "hours", len(both)); put("q902", "fuels", len(ks))
    put("q902", "gas_share_change_pts", R2["q902"]["natural_gas_share_pct_2026"] - R2["q902"]["natural_gas_share_pct_2025"])
    put("q902", "imports_share_change_pts", R2["q902"]["imports_share_pct_2026"] - R2["q902"]["imports_share_pct_2025"])
    put("q902", "top_share_2026", max((k for k in ks if k != "batteries"), key=lambda k: (R2["q902"][f"{k}_share_pct_2026"], k)))
    for y in YRS:                 # round Y46: each day's wind and imports, the hours held in both years
        for t in both:
            for k in ("wind", "imports"):
                kk = f"{k}_day_mwh_{y}{t[:6]}"
                R2["q902"][kk] = R2["q902"].get(kk, 0.0) + v[y + t][k]
    put("q902", "wind_ratio", R2["q902"]["wind_mwh_2026"] / R2["q902"]["wind_mwh_2025"]); put("q902", "imports_ratio", R2["q902"]["imports_mwh_2026"] / R2["q902"]["imports_mwh_2025"])
    put("q902", "imports_hours_below_zero_2025", sum(v["2025" + t]["imports"] < 0 for t in both)); put("q902", "imports_hours_below_zero_2026", sum(v["2026" + t]["imports"] < 0 for t in both))


def q903():
    v = {}
    for r in rows("caiso_area_load_hourly"):
        if r["value"] != "":
            lt = shift(r["ts_utc"], -8)
            if dec(lt, "12-11"):
                v[(r["entity"].split(":")[1], lt)] = float(r["value"])
    ars = sorted({a for a, _ in v})
    for a in ars:
        both = [t[4:] for (aa, t) in v if aa == a and t[:4] == "2026" and (a, "2025" + t[4:]) in v]
        for y in YRS:
            pk = max(both, key=lambda t: (v[(a, y + t)], t))
            put("q903", f"{a}_peak_mw_{y}", v[(a, y + pk)]); put("q903", f"{a}_peak_hour_{y}", y + pk)
            put("q903", f"{a}_mean_mw_{y}", statistics.mean(v[(a, y + t)] for t in both))
        put("q903", f"{a}_hours", len(both)); put("q903", f"{a}_peak_change_pct", pct(R2["q903"][f"{a}_peak_mw_2026"], R2["q903"][f"{a}_peak_mw_2025"]))
    areas = [a for a in ars if a != "system"]
    put("q903", "top_rise_area", max(areas, key=lambda a: (R2["q903"][f"{a}_peak_change_pct"], a)))
    put("q903", "areas", len(areas))


def q904():
    da = {}; ld = {}
    for r in rows("caiso_dam_cleared_energy"):
        if r["value"] != "":
            lt = shift(r["ts_utc"], -8)
            if dec(lt, "12-12"):
                da[lt] = float(r["value"])
    for r in rows("caiso_area_load_hourly"):
        if r["entity"] == "caiso:system" and r["value"] != "":
            lt = shift(r["ts_utc"], -8)
            if dec(lt, "12-12"):
                ld[lt] = float(r["value"])
    for y in YRS:
        hs = sorted(t for t in da if t[:4] == y)
        put("q904", f"dam_hours_{y}", len(hs)); put("q904", f"dam_mean_mw_{y}", statistics.mean(da[t] for t in hs))
        hb = [t for t in hs if t in ld]
        put("q904", f"both_hours_{y}", len(hb)); put("q904", f"dam_share_of_load_pct_{y}", 100 * sum(da[t] for t in hb) / sum(ld[t] for t in hb))
    put("q904", "dam_change_pct", pct(R2["q904"]["dam_mean_mw_2026"], R2["q904"]["dam_mean_mw_2025"]))


def q905():
    v = {}
    for r in rows("caiso_reliability_daily"):
        if r["variable"] == "battery_share_pct" and r["value"] != "":
            v[r["ts_utc"][:10]] = float(r["value"])
    ds = sorted(v)
    put("q905", "first_day", ds[0]); put("q905", "last_day", ds[-1]); put("q905", "days", len(ds))
    put("q905", "days_over_20_2026", sum(v[d] > 20 for d in ds if d[:4] == "2026")); put("q905", "days_2026", sum(d[:4] == "2026" for d in ds))
    put("q905", "days_over_20_2025", sum(v[d] > 20 for d in ds if d[:4] == "2025")); put("q905", "days_2025", sum(d[:4] == "2025" for d in ds))
    over = [d for d in ds if v[d] > 20]
    put("q905", "first_over_20", over[0] if over else ""); put("q905", "last_over_20", over[-1] if over else "")
    top = max(ds, key=lambda d: (v[d], d)); put("q905", "max_share_pct", v[top]); put("q905", "max_share_day", top)
    put("q905", "median_share_2026", statistics.median(v[d] for d in ds if d[:4] == "2026"))
    for m in sorted({d[:7] for d in ds}):
        put("q905", f"over_20_{m}", sum(v[d] > 20 for d in ds if d[:7] == m)); put("q905", f"days_{m}", sum(d[:7] == m for d in ds))


# ---------------- AV2. The wider grid this December
def q906():
    v = collections.defaultdict(dict)
    for r in rows("ercot_wind_solar_hsl_daily"):
        if r["value"] != "":
            v[r["ts_utc"][:10]][r["variable"]] = float(r["value"])
    for nm, (a, b) in (("dec", ("2026-12-01", "2026-12-15")), ("nov", ("2026-11-01", "2026-11-30")), ("oct", ("2026-10-01", "2026-10-31"))):
        ds = [d for d in v if a <= d <= b and len(v[d]) == 6]
        put("q906", f"{nm}_days", len(ds))
        for f_ in ("wind", "solar"):
            bl = sum(v[d][f"{f_}_below_hsl_mwh"] for d in ds); h = sum(v[d][f"{f_}_hsl_mwh"] for d in ds); g = sum(v[d][f"{f_}_generation_mwh"] for d in ds)
            put("q906", f"{nm}_{f_}_below_mwh", bl); put("q906", f"{nm}_{f_}_below_pct", 100 * bl / h); put("q906", f"{nm}_{f_}_gen_mwh", g)
    put("q906", "last_day", max(v))


def q907():
    cnt = collections.Counter(); mon = {}
    for r in rows("constraints_binding_hourly"):
        mk = r["market"]
        lt = shift(r["ts_utc"], -8 if mk == "caiso_dam" else -6)
        if dec(lt, "12-15"):
            cnt[(mk, r["entity"], lt[:4])] += 1; mon[r["entity"]] = r["x_monitored"]
    for mk in ("caiso_dam", "spp_dam"):
        for y in YRS:
            put("q907", f"{mk}_limit_hours_{y}", sum(n for (m, e, yy), n in cnt.items() if m == mk and yy == y))
            put("q907", f"{mk}_limits_{y}", sum(1 for (m, e, yy) in cnt if m == mk and yy == y))
        es = {e for (m, e, yy) in cnt if m == mk and yy == "2026"}
        top = max(es, key=lambda e: (cnt[(mk, e, "2026")], e))
        put("q907", f"{mk}_top", top); put("q907", f"{mk}_top_monitored", mon[top]); put("q907", f"{mk}_top_hours_2026", cnt[(mk, top, "2026")])
        put("q907", f"{mk}_top_hours_2025", cnt.get((mk, top, "2025"), 0))
        put("q907", f"{mk}_limit_hours_change_pct", pct(R2["q907"][f"{mk}_limit_hours_2026"], R2["q907"][f"{mk}_limit_hours_2025"]))


def q908():
    v = {}
    for r in rows("price_congestion_hourly"):
        if r["variable"] == "lmp_dam" and r["value"] != "":
            lt = shift(r["ts_utc"], -8 if r["market"] == "caiso_dam" else -6)
            if dec(lt, "12-15"):
                v[(r["entity"].split(":")[1], lt)] = float(r["value"])
    es = sorted({e for e, _ in v})
    for e in es:
        both = [t[4:] for (ee, t) in v if ee == e and t[:4] == "2026" and (e, "2025" + t[4:]) in v]
        for y in YRS:
            put("q908", f"{e}_neg_hours_{y}", sum(v[(e, y + t)] < 0 for t in both)); put("q908", f"{e}_min_{y}", min(v[(e, y + t)] for t in both))
            put("q908", f"{e}_mean_{y}", statistics.mean(v[(e, y + t)] for t in both))
        put("q908", f"{e}_hours", len(both))
    put("q908", "top_neg_2026", max(es, key=lambda e: (R2["q908"][f"{e}_neg_hours_2026"], e)))


def q909():
    v = {}
    for r in rows("eia930_region_hourly"):
        if r["variable"] == "demand_mw" and r["value"] != "" and dec(r["ts_utc"], "12-14"):
            v[(r["entity"].split(":")[1], r["ts_utc"][:13])] = float(r["value"])
    allr = sorted({e for e, _ in v})
    rs = [e for e in allr if any(t[:4] == "2026" and (e, "2025" + t[4:]) in v for (ee, t) in v if ee == e)]
    put("q909", "regions_without_both", ",".join(e for e in allr if e not in rs))
    put("q909", "regions_absent", ",".join(sorted({"CAL", "CAR", "CENT", "FLA", "MIDA", "MIDW", "NE", "NW", "NY", "SE", "SW", "TEN", "TEX"} - set(allr))))
    for e in allr:
        put("q909", f"{e}_hours_held_2025", sum(1 for (ee, t) in v if ee == e and t[:4] == "2025")); put("q909", f"{e}_hours_held_2026", sum(1 for (ee, t) in v if ee == e and t[:4] == "2026"))
    for e in rs:
        both = [t[4:] for (ee, t) in v if ee == e and t[:4] == "2026" and (e, "2025" + t[4:]) in v]
        for y in YRS:
            put("q909", f"{e}_mwh_{y}", sum(v[(e, y + t)] for t in both))
        put("q909", f"{e}_hours", len(both)); put("q909", f"{e}_change_pct", pct(R2["q909"][f"{e}_mwh_2026"], R2["q909"][f"{e}_mwh_2025"]))
    put("q909", "top_rise", max(rs, key=lambda e: (R2["q909"][f"{e}_change_pct"], e))); put("q909", "top_fall", min(rs, key=lambda e: (R2["q909"][f"{e}_change_pct"], e)))
    put("q909", "regions", len(rs))
    a = sum(R2["q909"][f"{e}_mwh_2026"] for e in rs); b = sum(R2["q909"][f"{e}_mwh_2025"] for e in rs)
    put("q909", "all_change_pct", pct(a, b))


def q910():
    v = {}
    for r in rows("eia930_daily_total_interchange"):
        e = r["entity"].split(":")[1]
        if e not in REGIONS and r["value"] != "" and dec(r["ts_utc"], "12-14"):
            v[(e, r["ts_utc"][:10])] = float(r["value"])
    es = sorted({e for e, _ in v})
    tot = {}
    for e in es:
        both = [d[4:] for (ee, d) in v if ee == e and d[:4] == "2026" and (e, "2025" + d[4:]) in v]
        if len(both) < 14:
            continue
        for y in YRS:
            tot[(e, y)] = sum(v[(e, y + d)] for d in both)
    bas = sorted({e for e, _ in tot})
    put("q910", "bas", len(bas))
    ex = max(bas, key=lambda e: (tot[(e, "2026")], e)); im = min(bas, key=lambda e: (tot[(e, "2026")], e))
    put("q910", "top_exporter", ex); put("q910", "top_exporter_mwh_2026", tot[(ex, "2026")]); put("q910", "top_exporter_mwh_2025", tot[(ex, "2025")])
    put("q910", "top_importer", im); put("q910", "top_importer_mwh_2026", tot[(im, "2026")]); put("q910", "top_importer_mwh_2025", tot[(im, "2025")])
    ex5 = max(bas, key=lambda e: (tot[(e, "2025")], e)); im5 = min(bas, key=lambda e: (tot[(e, "2025")], e))
    put("q910", "top_exporter_2025", ex5); put("q910", "top_importer_2025", im5)
    for e in ("ERCO", "CISO", "PJM", "MISO", "SWPP", "NYIS", "ISNE"):
        if (e, "2026") in tot:
            put("q910", f"{e}_mwh_2026", tot[(e, "2026")]); put("q910", f"{e}_mwh_2025", tot[(e, "2025")])


def q911():
    s = collections.Counter(); hrs = set()
    for r in rows("eia930_all_interchange"):
        a, b = r["entity"].split(":")[1].split("-")
        if a in REGIONS or r["value"] == "":
            continue
        c = "canada" if b in CANADA else "mexico" if b in MEXICO else None
        if c and "2026-09-13" <= r["ts_utc"][:10] <= "2026-12-14":
            x = float(r["value"]); hrs.add(r["ts_utc"][:13])
            s[(c, "export" if x > 0 else "import")] += abs(x); s[(c, f"pair {a}-{b}")] += x
    for c in ("canada", "mexico"):
        put("q911", f"{c}_import_mwh", s[(c, "import")]); put("q911", f"{c}_export_mwh", s[(c, "export")])
        put("q911", f"{c}_net_import_mwh", s[(c, "import")] - s[(c, "export")])
        prs = [k[5:] for (cc, k) in s if cc == c and k.startswith("pair ")]
        put("q911", f"{c}_pairs", len(prs))
        top = min(prs, key=lambda p: (s[(c, "pair " + p)], p)); put("q911", f"{c}_top_import_pair", top); put("q911", f"{c}_top_import_pair_net_mwh", -s[(c, "pair " + top)])
    put("q911", "hours", len(hrs)); put("q911", "first_hour", min(hrs)); put("q911", "last_hour", max(hrs))


def q912():
    s = collections.Counter(); n = collections.Counter(); net = collections.Counter()
    for r in rows("eia930_ba_interchange_hourly_2026"):
        a, b = r["entity"].split(":")[1].split("-")
        if a in REGIONS or b in REGIONS or r["value"] == "" or a > b or r["ts_utc"][:10] > "2026-12-14":
            continue
        x = float(r["value"]); s[(a, b)] += abs(x); net[(a, b)] += x; n[(a, b)] += 1
    top = max(s, key=lambda k: (s[k], k)); put("q912", "top_pair", f"{top[0]}-{top[1]}"); put("q912", "top_gross_mwh", s[top])
    put("q912", "top_net_mwh", net[top]); put("q912", "top_hours", n[top])
    rk = sorted(s, key=lambda k: (-s[k], k))
    for i, k in enumerate(rk[:5]):
        put("q912", f"rank{i + 1}_pair", f"{k[0]}-{k[1]}"); put("q912", f"rank{i + 1}_gross_mwh", s[k]); put("q912", f"rank{i + 1}_net_mwh", net[k])
    put("q912", "pairs", len(s))


def q913():
    v = {}
    for r in rows("spp_dam_cleared_energy"):
        if r["entity"] == "spp:SPP" and r["value"] != "":
            lt = shift(r["ts_utc"], -6)
            if dec(lt, "12-12"):
                v[lt] = float(r["value"])
    both = [t[4:] for t in v if t[:4] == "2026" and "2025" + t[4:] in v]
    for y in YRS:
        put("q913", f"mean_mw_{y}", statistics.mean(v[y + t] for t in both)); put("q913", f"peak_mw_{y}", max(v[y + t] for t in both))
    put("q913", "hours", len(both)); put("q913", "change_pct", pct(R2["q913"]["mean_mw_2026"], R2["q913"]["mean_mw_2025"]))


# ---------------- AV3. Oil and fuel before the holidays
def q914():
    v = {}; nm = {}
    for r in rows("eia_regional_retail_fuel_prices"):
        if r["entity"].startswith("eia:EMD_EPD2D_") and r["value"] != "":
            v[(r["entity"], r["ts_utc"][:10])] = float(r["value"]); nm[r["entity"]] = r["node"]
    last = max(d for _, d in v); put("q914", "last_week", last)
    prev = (datetime.date.fromisoformat(last) - datetime.timedelta(days=364)).isoformat(); put("q914", "year_before_week", prev)
    es = sorted(e for e in nm if (e, last) in v and (e, prev) in v)
    for e in es:
        put("q914", f"{nm[e]}_now", v[(e, last)]); put("q914", f"{nm[e]}_before", v[(e, prev)]); put("q914", f"{nm[e]}_change_usd", v[(e, last)] - v[(e, prev)])
    put("q914", "places", len(es))
    put("q914", "top_rise", nm[max(es, key=lambda e: (v[(e, last)] - v[(e, prev)], e))]); put("q914", "top_fall", nm[min(es, key=lambda e: (v[(e, last)] - v[(e, prev)], e))])
    put("q914", "dearest_now", nm[max(es, key=lambda e: (v[(e, last)], e))]); put("q914", "cheapest_now", nm[min(es, key=lambda e: (v[(e, last)], e))])
    for e in es:                  # round Y46: every week from January 2025, the US and California
        if nm[e] in ("U.S.", "CALIFORNIA"):
            for (ee, d) in v:
                if ee == e and d >= "2025-01-01":
                    put("q914", f"{nm[e]}_week_{d}", v[(e, d)])


def q915():
    v = {}
    for r in rows("cftc_cot_positions"):
        if r["entity"] == "cftc:067651" and r["value"] != "":
            v[(r["variable"], r["ts_utc"][:10])] = float(r["value"])
    ws = sorted({d for _, d in v}); last = ws[-1]; put("q915", "last_week", last)
    yb = max(d for d in ws if d <= (datetime.date.fromisoformat(last) - datetime.timedelta(days=364)).isoformat()); put("q915", "year_before_week", yb)
    for k in ("managed_money_net", "managed_money_long", "managed_money_short", "open_interest"):
        put("q915", f"{k}_now", v[(k, last)]); put("q915", f"{k}_year_before", v[(k, yb)])
    put("q915", "net_share_oi_now_pct", 100 * v[("managed_money_net", last)] / v[("open_interest", last)])
    firsts = {}
    for d in ws:
        if d[5:7] == "12" and d[:4] not in firsts:
            firsts[d[:4]] = d
    for y, d in firsts.items():
        put("q915", f"dec_first_net_{y}", v[("managed_money_net", d)])
    put("q915", "dec_years", len(firsts)); put("q915", "dec_rank_2026_lowest", sorted(firsts, key=lambda y: v[("managed_money_net", firsts[y])]).index("2026") + 1)


def q916():
    v = {}
    for r in rows("eia_petroleum_stocks_weekly"):
        if r["entity"] == "eia:WCSSTUS1" and r["value"] != "":
            v[r["ts_utc"][:10]] = float(r["value"])
    last = max(v); yb = max(d for d in v if d <= (datetime.date.fromisoformat(last) - datetime.timedelta(days=364)).isoformat())
    put("q916", "last_week", last); put("q916", "now_kbbl", v[last]); put("q916", "year_before_week", yb); put("q916", "year_before_kbbl", v[yb])
    put("q916", "change_kbbl", v[last] - v[yb])
    top = max(v, key=lambda d: (v[d], d)); put("q916", "max_kbbl", v[top]); put("q916", "max_week", top); put("q916", "now_share_of_max_pct", 100 * v[last] / v[top])
    low = min((d for d in v if d >= "2015-01-01"), key=lambda d: (v[d], d)); put("q916", "min_since_2015_kbbl", v[low]); put("q916", "min_since_2015_week", low)
    lower = [d for d in v if d < last and v[d] < v[last]]
    put("q916", "first_week", min(v)); put("q916", "last_week_lower_before", max(lower) if lower else "")
    put("q916", "last_week_lower_before_kbbl", v[max(lower)] if lower else -1.0)
    for y in range(1982, 2026):   # round Y46: the reserve at the last week held of each year
        d = max(x for x in v if x[:4] == str(y)); put("q916", f"year_end_kbbl_{y}", v[d]); put("q916", f"year_end_week_{y}", d)
    for m in range(1, 13):        # and at the last week held of each month of 2026
        ds = [x for x in v if x[:7] == f"2026-{m:02d}"]
        if ds:
            put("q916", f"month_end_kbbl_2026-{m:02d}", v[max(ds)]); put("q916", f"month_end_week_2026-{m:02d}", max(ds))
    put("q916", "fall_2026_03_to_09_kbbl", R2["q916"]["month_end_kbbl_2026-03"] - R2["q916"]["month_end_kbbl_2026-09"])
    put("q916", "weeks_falling_in_year", sum(v[b] < v[a] for a, b in zip([d for d in sorted(v) if d >= yb][:-1], [d for d in sorted(v) if d >= yb][1:])))


def q917():
    put("q917", "refused", "eia_petroleum_supply_weekly holds no jet fuel supplied")


def q918():
    v = {}
    for r in rows("eia_gas_storage_weekly"):
        if r["entity"] == "eia:NW2_EPG0_SWO_R48_BCF" and r["value"] != "":
            v[r["ts_utc"][:10]] = float(r["value"])
    ws = sorted(v)
    for y in range(2010, 2027):
        nov = [d for d in ws if d[:7] == f"{y}-11"]
        if len(nov) < 2:
            continue
        l2 = nov[-1]; f2 = ws[ws.index(nov[-2]) - 1]   # the change over the last two weeks ending in November
        put("q918", f"draw_bcf_{y}", v[f2] - v[l2]); put("q918", f"end_nov_bcf_{y}", v[l2]); put("q918", f"week_{y}", l2)
    ys = [y for y in map(str, range(2010, 2027)) if f"draw_bcf_{y}" in R2["q918"]]
    put("q918", "years", len(ys)); put("q918", "rank_2026_largest_draw", sorted(ys, key=lambda y: -R2["q918"][f"draw_bcf_{y}"]).index("2026") + 1)
    put("q918", "median_draw_2010_2025", statistics.median(R2["q918"][f"draw_bcf_{y}"] for y in ys if y != "2026"))


# ---------------- AV4. The year and the next
def q919():
    put("q919", "refused", "eia_steo_forecasts holds prices, ratios and an index, no quantity of electricity sold")


def q920():
    v = {}
    for r in rows("eia_fuel_spot_prices"):
        if r["entity"] in ("eia:wti_cushing", "eia:brent") and r["value"] != "":
            v[(r["entity"][4:], r["ts_utc"][:10])] = float(r["value"])
    last = max(d for k, d in v if k == "wti_cushing"); put("q920", "last_day", last)
    for k in ("wti_cushing", "brent"):
        for y in YRS:
            ds = [d for (kk, d) in v if kk == k and d[:4] == y and "12-01" <= d[5:] <= last[5:]]
            put("q920", f"{k}_mean_{y}", statistics.mean(v[(k, d)] for d in ds)); put("q920", f"{k}_days_{y}", len(ds))
        put("q920", f"{k}_change_pct", pct(R2["q920"][f"{k}_mean_2026"], R2["q920"][f"{k}_mean_2025"]))


ALL = {f"q{k}": globals()[f"q{k}"] for k in range(901, 921)}


def main():
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else list(ALL)
    if only != list(ALL) and os.path.exists(CACHE):
        R2.update(json.load(open(CACHE, encoding="utf-8")))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    for q in only:
        R2.pop(q, None)
        ALL[q]()
        json.dump(R2, open(CACHE, "w", encoding="utf-8"))

    p = os.path.join(HERE, "answersAV.json")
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
    open(os.path.join(HERE, "count_check_av.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(l for l in out if "DIFFERS" in l)[:3000] if r1 else ""); print(out[-1])
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
