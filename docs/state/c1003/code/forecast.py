"""Chain 1003, page /forecast: own recount, read only. Run from the worktree's root, one part or all:
  OPENBLAS_NUM_THREADS=1 POLARS_MAX_THREADS=4 PYTHONUTF8=1 python docs/state/c1003/code/forecast.py extract|month30|card|refit|outside|fill|price|all
extract writes the few columns needed under runs/c1003/tmp/forecast/ (run it once, first). The page's side is its page
files (site/data/predict, what /forecast draws); ours is the warehouse tables. No import of the site's or the builder's
code: the methods are written again from docs/methods/predict.md. EIA's figures are public for every authority; the
prices read are ERCOT's, SPP's and CAISO's only. outside reads files saved by pub.py (EIA's API, CAISO, SPP)."""
import csv, datetime as dt, json, sys
from collections import Counter, defaultdict
import numpy as np
import polars as pl
sys.stdout.reconfigure(encoding="utf-8")
O = "C:/Users/Shared/Documents/erw/warehouse/output/"; B = "site/data/predict/"; T = "runs/c1003/tmp/forecast/"
FOUR = ["erw", "operator", "yesterday", "week_ago"]; ONE = dt.timedelta(days=1)
load = lambda f: json.load(open(B + f, encoding="utf-8"))
PLACES = load("index.json")["places"]
scan = lambda t: pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0)
def mape(rows, m, a="actual"): return 100 * sum(abs(r[m] - r[a]) / r[a] for r in rows) / len(rows) if rows else float("nan")
def local(q, tz): return q.with_columns(pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").dt.convert_time_zone(tz).alias("l")).with_columns(pl.col("l").dt.date().alias("day"), pl.col("l").dt.hour().alias("h"))

def extract():
    scan("eia930_forecast_error_hourly").select("entity", "ts_utc", pl.col("x_forecast_mw").cast(pl.Float64), pl.col("x_demand_mw").cast(pl.Float64), "x_level", "x_screened").sink_parquet(T + "own_fe.parquet")
    d = scan("eia930_ba_demand_hourly").filter(pl.col("variable") == "demand_mw").select("entity", "ts_utc", pl.col("value").cast(pl.Float64), "x_region").collect()
    span = d.group_by("x_region", "entity").agg(pl.col("ts_utc").min().alias("a"), pl.col("ts_utc").max().alias("b"))
    hours = d.select("ts_utc").unique(); out = [d.select("entity", "ts_utc", "value")]
    for (reg,), g in span.group_by("x_region"):         # a region's hour is held only when every authority filing then holds it
        need = pl.sum_horizontal([((pl.col("ts_utc") >= r["a"]) & (pl.col("ts_utc") <= r["b"])).cast(pl.Int64) for r in g.to_dicts()])
        s = d.filter(pl.col("x_region") == reg).group_by("ts_utc").agg(pl.col("value").sum(), pl.len().cast(pl.Int64).alias("n"))
        out.append(s.join(hours.with_columns(need.alias("need")), on="ts_utc").filter(pl.col("n") >= pl.col("need")).select(pl.lit("eia930:" + reg).alias("entity"), "ts_utc", "value"))
    pl.concat(out).write_parquet(T + "own_dem.parquet")
    scan("predict_demand_backtest").select("x_place", "x_method", "ts_utc", pl.col("value").cast(pl.Float64)).sink_parquet(T + "own_bt.parquet")

def month30():
    """The sentence at the top, every place: from the page's own hours, and which of the 30 days had a forecast made ahead."""
    bt = pl.read_parquet(T + "own_bt.parquet"); ahead = []; worse = n = 0; LIVE = []; REPLAY = []
    for p in PLACES:
        s = load(p["file"])["series"]["demand"]; L = s["summary"]["last_30_days"]; months = {m[0]: m for m in s["operator_filing"]["months"]}
        H = [dict(zip(s["history_columns"], r)) for r in s["history"]]
        H = [h for h in H if L["first_day"] <= h["local_day"] <= L["last_day"] and all(h[k] is not None for k in FOUR + ["actual"])]
        live = [h for h in H if h["kind"] == "live"]; days = {h["local_day"] for h in live}
        re = {(m, t): v for m, t, v in bt.filter((pl.col("x_place") == p["place"]) & (pl.col("ts_utc") > "2026-11-20")).select("x_method", "ts_utc", "value").iter_rows()}
        re_live = [dict(h, erw=re[(s["method"], h["ts_utc"])]) for h in live if (s["method"], h["ts_utc"]) in re]
        n += 1; worse += mape(live, "erw") > mape(re_live, "erw"); LIVE.append(mape(live, "erw")); REPLAY.append(mape(re_live, "erw"))
        if L["mape"]["erw"] < L["mape"]["operator"]: ahead.append((p["place"], L["mape"]["erw"], L["mape"]["operator"], months["2026-12"][2], months["2026-12"][3]))
        print(f"{p['place']:12} page {L['mape']['erw']:.2f} operator {L['mape']['operator']:.2f} ({mape(H, 'operator'):.2f} here) hours {L['hours']} of 720 | as drawn {mape(H, 'erw'):.2f} | made ahead on {len(days)} of 30 days: {mape(live, 'erw'):.2f}, replayed for the same hours {mape(re_live, 'erw'):.2f}")
    print("'The ERW's was closer':", len(ahead), "places; the filing of December flagged by the page's own check in", sum(a[4] for a in ahead)); print(ahead)
    print("real forecasts worse than their replay in", worse, "of", n, "places; median", round(float(np.nanmedian(LIVE)), 2), "against", round(float(np.nanmedian(REPLAY)), 2))

def card():
    """The report card: two years, by month (2025 on), by hour, every place; the whole span for the operator and the simple rules."""
    S = load("scores.json"); C = S["rows_columns"]; page = {}
    for r in S["rows"]:
        r = dict(zip(C, r))
        if r["series"] == "demand": page[(r["place"], r["cut"], r["key"], r["method"])] = r
    fe = pl.scan_parquet(T + "own_fe.parquet"); dem = pl.scan_parquet(T + "own_dem.parquet"); bt = pl.scan_parquet(T + "own_bt.parquet"); n = Counter(); far = []
    for p in PLACES:
        e = "eia930:" + p["eia930"]; s = load(p["file"])["series"]["demand"]
        op = fe.filter((pl.col("entity") == e) & (pl.col("x_screened") != "1")).select("ts_utc", pl.col("x_forecast_mw").alias("operator")).unique("ts_utc")
        x = local(dem.filter((pl.col("entity") == e) & (pl.col("value") > 0)).select("ts_utc", pl.col("value").alias("actual")).unique("ts_utc").join(op, on="ts_utc", how="left").collect(), p["time"])
        m = x.group_by("day", "h").agg(pl.col("actual").mean().alias("v"))
        for name, k in (("yesterday", 2), ("week_ago", 7)):
            x = x.join(m.with_columns(pl.col("day") + pl.duration(days=k)).rename({"v": name}), on=["day", "h"], how="left")
        x = x.join(bt.filter(pl.col("x_place") == p["place"]).collect().pivot(on="x_method", index="ts_utc", values="value"), on="ts_utc", how="left")
        erw = pl.lit(None, dtype=pl.Float64)
        for a, b, method, _ in s["method_runs"]: erw = pl.when(pl.col("day").is_between(dt.date.fromisoformat(a), dt.date.fromisoformat(b))).then(pl.col(method)).otherwise(erw)
        x = x.with_columns(erw.alias("erw")).filter(pl.col("day").is_between(dt.date(2019, 7, 1), dt.date.fromisoformat(s["summary"]["backtest"]["last_day"])))
        c = x.drop_nulls(FOUR + ["regression", "regression_recent"]); two = c.filter(pl.col("day") > c["day"].max() - 730 * ONE)
        def test(g, cut, key, methods, tol):
            for k in methods:
                r = page.get((p["place"], cut, key, k))
                if r and r["mape"] is not None and len(g):
                    v = 100 * ((g[k] - g["actual"]).abs() / g["actual"]).mean(); n[cut] += 1
                    if abs(v - r["mape"]) > tol: n[cut + " differs"] += 1; far.append((round(abs(v - r["mape"]), 2), p["place"], cut, key, k, r["mape"], round(v, 2), r["hours"], len(g)))
        A = FOUR + ["regression", "regression_recent"]
        test(x.drop_nulls(["operator", "yesterday", "week_ago"]), "all", "", FOUR[1:], .15); test(two, "last_2_years", "", A, .06)
        for h in range(24): test(two.filter(pl.col("h") == h), "hour", str(h), A, .06)
        for y in (2025, 2026):
            for mo in range(1, 13): test(c.filter((pl.col("day").dt.year() == y) & (pl.col("day").dt.month() == mo)), "month", f"{y}-{mo:02d}", A, .006)
    print(dict(n)); print("by place", Counter(f[1] for f in far).most_common(12)); [print(f) for f in sorted(far, reverse=True)[:12]]

def refit():
    """Hindsight: the regression written again from the note's words, given demand to day T-2 and nothing later."""
    import pandas as pd
    from pandas.tseries.holiday import USFederalHolidayCalendar
    hol = {d.date() for d in USFederalHolidayCalendar().holidays("2018-01-01", "2027-12-31")}
    thanks = lambda y: dt.date(y, 11, 1) + dt.timedelta(days=(3 - dt.date(y, 11, 1).weekday()) % 7 + 21)
    bridge = lambda d: d == thanks(d.year) + ONE or (d.month == 12 and (d.day == 24 or 26 <= d.day <= 31))
    for ba, tz in (("ERCO", "America/Chicago"), ("CISO", "America/Los_Angeles"), ("SWPP", "America/Chicago"), ("SOCO", "America/Chicago")):
        day = dt.date(2026, 12, 25); x = local(pl.scan_parquet(T + "own_dem.parquet").filter((pl.col("entity") == "eia930:" + ba) & (pl.col("value") > 0)).collect(), tz); M = defaultdict(dict)
        for d, k, v in x.group_by("day", "h").agg(pl.col("value").mean()).iter_rows():
            if d <= day - 2 * ONE: M[d][k] = v
        for v in M.values():
            for k in range(1, 23):
                if k not in v and k - 1 in v and k + 1 in v: v[k] = (v[k - 1] + v[k + 1]) / 2
        mean = {d: np.mean(list(v.values())) for d, v in M.items() if len(v) == 24}
        def row(t, k):
            a, w = t - 2 * ONE, t - 7 * ONE; week = [mean[a - i * ONE] for i in range(7) if a - i * ONE in mean]
            if len(week) < 5 or a not in mean or any(k not in M.get(d, {}) for d in (a, w, a - ONE, t - 14 * ONE)) or 23 not in M[a]: return None
            y = 2 * np.pi * t.timetuple().tm_yday / 365.25
            return [1, np.log(M[a][k]), np.log(mean[a]), np.log(M[w][k]), np.log(np.mean(week))] + [float(t.weekday() == j) for j in range(6)] + [float(a.weekday() == j) for j in range(6)] + [float(q in hol) for q in (t, a, w)] + [float(bridge(q)) for q in (t, a, w)] + [np.sin(y), np.cos(y), np.sin(2 * y), np.cos(2 * y), np.log(M[a][23]), np.log(M[a - ONE][k]), np.log(M[t - 14 * ONE][k])]
        gap = []; pg = {r[1]: r[2] for r in load(f"ba-{ba.lower()}.json")["series"]["demand"]["tomorrow"]}
        for k in range(24):
            fit = [(r, np.log(M[d][k])) for d in (day - (2 + i) * ONE for i in range(730)) if k in M.get(d, {}) and (r := row(d, k))]
            b = np.linalg.lstsq(np.array([f[0] for f in fit]), np.array([f[1] for f in fit]), rcond=None)[0]; gap.append(100 * abs(np.exp(np.dot(row(day, k), b)) / pg[k] - 1))
        print(ba, day, "own refit against the page's 24 hours: largest gap", round(max(gap), 3), "percent")

def eia(ba):
    t = open(T + f"eia_{ba}.json", encoding="utf-8").read(); o = defaultdict(dict)
    for r in json.loads(t[t.index("{"):])["response"]["data"]: o[r["period"]][r["type"]] = float(r["value"])
    return o
def outside():
    """23 December 2026: the page's day against EIA's API; California and SPP against the operators' own files."""
    for ba in ("ERCO", "SOCO", "CISO", "SWPP"):
        s = load(f"ba-{ba.lower()}.json")["series"]["demand"]; E = eia(ba); H = [dict(zip(s["history_columns"], r)) for r in s["history"] if r[1] == "2026-12-23"]
        for h in H: h["end"] = dt.datetime.strptime(h["ts_utc"], "%Y-%m-%dT%H:%M:%SZ") + dt.timedelta(hours=1); h["eia"] = E[h["end"].strftime("%Y-%m-%dT%H")]
        print(ba, "hours", len(H), "figures that differ from EIA's API", sum((h["eia"]["D"] != h["actual"]) + (h["eia"]["DF"] != h["operator"]) for h in H), "| ERW", round(mape(H, "erw"), 2), "operator", round(mape(H, "operator"), 2))
        if ba == "CISO":
            col = lambda f, c, first=0: {h: np.mean([float(r[c]) for r in csv.DictReader(open(T + f, encoding="utf-8")) if int(r["Time"][:2]) == h and int(r["Time"][3:]) >= first and r[c]]) for h in range(24)}
            own, ahead = col("caiso_demand_1223.csv", "Current demand"), col("caiso_demand_1223.csv", "Day ahead forecast", 5)
            for h in H: h["own"], h["ahead"] = own[h["local_hour"]], ahead[h["local_hour"]]
            print("   filed forecast less CAISO's own, largest", max(abs(h["operator"] - h["ahead"]) for h in H), "MW | on CAISO's demand: CAISO", round(mape(H, "ahead", "own"), 2), "ERW", round(mape(H, "erw", "own"), 2), "| hour 13: EIA", H[13]["actual"], "CAISO", round(H[13]["own"]), "| highest hour: EIA", max(H, key=lambda h: h["actual"])["local_hour"], "CAISO", max(H, key=lambda h: h["own"])["local_hour"])
        if ba == "SWPP":
            rd = lambda f: {(r["BAA"].strip(), r["GMTIntervalEnd"].strip()): r for r in ({(k or "").strip(): (v or "") for k, v in r.items()} for r in csv.DictReader(open(T + f, encoding="utf-8")))}
            a, f = rd("spp_a.csv"), rd("spp_f.csv")
            for h in H: k = ("SPP", h["end"].strftime("%m/%d/%Y %H:%M:%S")); h["own"], h["ahead"] = float(a[k]["Averaged Actual"]), float(f[k]["MTLF"])
            print("   EIA's demand over SPP's own", round(sum(h["actual"] for h in H) / sum(h["own"] for h in H), 3), "| filed forecast over SPP's own of 22 Dec 09:00", round(sum(h["operator"] for h in H) / sum(h["ahead"] for h in H), 3), "| on SPP's demand: SPP", round(mape(H, "ahead", "own"), 2), "ERW", round(mape(H, "erw", "own"), 2))

def fill():
    """Hours whose 'demand' is the filed forecast itself, the last two years; and the hour of the day's highest demand."""
    f = pl.read_parquet(T + "own_fe.parquet").filter((pl.col("x_screened") != "1") & (pl.col("ts_utc") >= "2024-12-24"))
    q = f.filter(pl.col("x_forecast_mw") > 300).group_by("entity").agg(pl.len(), (pl.col("x_forecast_mw") == pl.col("x_demand_mw")).sum().alias("same")).sort("same", descending=True); print(q.head(12).rows())
    for ba, tz in (("CISO", "America/Los_Angeles"), ("PJM", "America/New_York")):
        x = local(f.filter(pl.col("entity") == "eia930:" + ba), tz); g = x.group_by("day").agg(pl.len(), pl.col("h").sort_by("x_demand_mw").last().alias("d"), pl.col("h").sort_by("x_forecast_mw").last().alias("f")).filter(pl.col("len") == 24)
        for name, z in (("to 2 Dec 2025", g.filter(pl.col("day") < dt.date(2025, 12, 3))), ("since", g.filter(pl.col("day") >= dt.date(2025, 12, 3)))):
            print(ba, name, "days", len(z), "forecast's peak hour the same", round(100 * (z["d"] == z["f"]).mean(), 1), "one hour earlier", round(100 * (z["f"] - z["d"] == -1).mean(), 1), "| demand highest from 9:00 to 15:00 on", round(100 * z["d"].is_between(9, 15).mean(), 1), "percent of days")

def price():
    """The price sentence of the three public grids: the simple rules from the prices, and the forecasts as made."""
    for p, e, tz in (("region-tex", "ercot:HB_NORTH", "America/Chicago"), ("ba-swpp", "spp:SPPNORTH_HUB", "America/Chicago"), ("ba-ciso", "caiso:TH_SP15_GEN-APND", "America/Los_Angeles")):
        x = local(scan("iso_dam_hub_prices").filter(pl.col("entity") == e).select("ts_utc", pl.col("value").cast(pl.Float64).alias("actual")).collect(), tz); m = x.group_by("day", "h").agg(pl.col("actual").mean().alias("v")); s = load(p + ".json")["series"]["price"]; L = s["summary"]["last_30_days"]
        for name, k in (("yesterday", 1), ("week_ago", 7)): x = x.join(m.with_columns(pl.col("day") + pl.duration(days=k)).rename({"v": name}), on=["day", "h"], how="left")
        x = x.filter(pl.col("day").is_between(dt.date.fromisoformat(L["first_day"]), dt.date.fromisoformat(L["last_day"]))); H = [h for h in (dict(zip(s["history_columns"], r)) for r in s["history"]) if L["first_day"] <= h["local_day"] <= L["last_day"]]
        mae = lambda rows, k: round(sum(abs(r[k] - r["actual"]) for r in rows) / len(rows), 2); live = [h for h in H if h["kind"] == "live"]
        print(p, "method now", s["method"], "| page", L["mae"], "| own", {k: round((x[k] - x["actual"]).abs().mean(), 2) for k in ("yesterday", "week_ago")}, "| as drawn", mae(H, "erw"), "| made ahead,", len(live) // 24, "days:", mae(live, "erw"), "the simple guess", mae(live, "yesterday"))

if __name__ == "__main__":
    ALL = {"extract": extract, "month30": month30, "card": card, "refit": refit, "outside": outside, "fill": fill, "price": price}
    for part in (ALL if sys.argv[1:] in ([], ["all"]) else sys.argv[1:]): print("==", part); ALL[part]()
