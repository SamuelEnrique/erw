"""Chain 1003, page /demand (as metered): own recount from EIA's six-month files (eia930_ba_demand_hourly, eia930_region_hourly),
another route than the page's (the per-area workbooks). Prints agreement; prints no figure of an operator's own held table.
    python docs/state/c1003/code/demand.py            (after the extract below has been cached in runs/c1003/tmp/demand)
"""
import json, os, sys, time
import numpy as np, pandas as pd, polars as pl
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
T = "runs/c1003/tmp/demand/"
TZ = dict(ERCO="America/Chicago", CISO="America/Los_Angeles", PJM="America/New_York", MISO="America/Chicago", SWPP="America/Chicago", NYIS="America/New_York", ISNE="America/New_York", US48="America/New_York")


def extract():
    f = T + "ba.parquet"
    if not os.path.exists(f):
        s = pl.scan_csv(O + "eia930_ba_demand_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(pl.col("variable") == "demand_mw")
        num = lambda c, n: pl.col(c).cast(pl.Float64, strict=False).alias(n)
        s.select("ba", "ts_utc", num("value", "value"), num("x_value_reported", "rep"), num("x_value_adjusted", "adj"), "x_basis").collect(engine="streaming").write_parquet(f)
    f2 = T + "region.parquet"
    if not os.path.exists(f2):
        s = pl.scan_csv(O + "eia930_region_hourly.csv", comment_prefix="#", infer_schema_length=0)
        print(s.collect_schema().names())
        s.filter(pl.col("variable") == "demand_mw").select("entity", "ts_utc", pl.col("value").cast(pl.Float64, strict=False)).collect(engine="streaming").write_parquet(f2)


def hours(area):
    if area == "US48":
        d = pl.read_parquet(T + "ba.parquet").group_by("ts_utc").agg(pl.col("value").sum()).to_pandas()   # my own sum of every authority
    else:
        d = pl.read_parquet(T + "ba.parquet").filter(pl.col("ba") == area.lower()).to_pandas()
    s = pd.Series(d["value"].values, index=pd.to_datetime(d["ts_utc"], utc=True)).sort_index()
    assert s.index.is_unique, area
    s = s.reindex(pd.date_range(s.index.min(), s.index.max(), freq="h"))
    if area == "CISO":   # EIA's late hours, set back one
        a, b = pd.Timestamp("2023-10-31T23:00Z"), pd.Timestamp("2025-12-02T23:00Z")
        # hours stamped after a up to b belong one hour earlier; the hour emptied at b stays blank
        late = s[(s.index > a) & (s.index <= b)]; s = s.copy(); s[late.index] = np.nan
        s[late.index[1:] - pd.Timedelta(hours=1)] = late.values[1:]
    return s


def screen(s):
    v = s.where(s > 0)
    around = pd.concat([v.shift(k) for k in (-2, -1, 1, 2)], axis=1).median(axis=1, skipna=True)
    ok = v.notna() & ((v / around - 1).abs() <= .25)
    return v.where(ok), int((s <= 0).sum()), int((v.notna() & ~ok).sum())


def main():
    extract()
    J = json.load(open("site/data/demand_growth.json", encoding="utf8"))
    print("file: built", J["built"], "through", J["ytd_through"])
    tot = same = 0
    for a, tz in TZ.items():
        s = hours(a); u, neg, jump = screen(s)
        loc = u.index.tz_convert(tz)
        x = pd.DataFrame(dict(v=u.values, y=loc.year, m=loc.month, h=loc.hour), index=u.index)
        x = x[(x.y >= 2019) & (x.y <= 2026)]
        mine, at = {}, {}
        for y, g in x.groupby("y"):
            r = {}; w = g[g.m <= 11]
            if y < 2026:
                r["avg_demand_mw"] = g.v.mean(); r["hours_used"] = g.v.count(); r["hours_in_year"] = len(g)
                if a != "US48": r["peak_demand_mw"] = g.v.max(); at[(y, "peak_demand_mw")] = g.v.idxmax()
                for (m, h), c in g.groupby(["m", "h"]).v: r[f"avg_demand_mw_m{m:02d}_h{h:02d}"] = c.mean()
                for h, c in g.groupby("h").v: r[f"avg_demand_mw_h{h:02d}"] = c.mean()
            for m, c in (g if y < 2026 else w).groupby("m").v: r[f"avg_demand_mw_m{m:02d}"] = c.mean()
            r["ytd_avg_demand_mw"] = w.v.mean(); r["ytd_hours_used"] = w.v.count()
            if a != "US48": r["ytd_peak_demand_mw"] = w.v.max(); at[(y, "ytd_peak_demand_mw")] = w.v.idxmax()
            mine[y] = r
        G = lambda y, k: 100 * (mine[y][k] / mine[2019][k] - 1)
        for y in range(2020, 2027):
            if y < 2026:
                mine[y]["avg_demand_growth_since_2019_pct"] = G(y, "avg_demand_mw"); mine[y]["avg_demand_growth_yoy_pct"] = 100 * (mine[y]["avg_demand_mw"] / mine[y - 1]["avg_demand_mw"] - 1)
                if a != "US48": mine[y]["peak_demand_growth_since_2019_pct"] = G(y, "peak_demand_mw")
            mine[y]["ytd_avg_demand_growth_since_2019_pct"] = G(y, "ytd_avg_demand_mw")
            if a != "US48": mine[y]["ytd_peak_demand_growth_since_2019_pct"] = G(y, "ytd_peak_demand_mw")
        for k in [k for k in mine[2025] if k.startswith("avg_demand_mw_")]:
            mine[2025]["growth_pct_" + k[14:]] = G(2025, k); mine[2025]["growth_mw_" + k[14:]] = mine[2025][k] - mine[2019][k]
        n = ok = 0; bad = []
        for y, r in J["areas"][a]["years"].items():
            for k, v in r.items():
                if k in mine[int(y)]:
                    n += 1; m = mine[int(y)][k]; tol = .02 if "pct" in k else max(.15, 0)
                    if abs(m - v) <= tol: ok += 1
                    else: bad.append((y, k, v, round(float(m), 2)))
        atb = [(k, str(t), J["areas"][a]["at"][str(k[0])].get(k[1])) for k, t in at.items() if J["areas"][a]["at"][str(k[0])].get(k[1]) and pd.Timestamp(J["areas"][a]["at"][str(k[0])][k[1]]) != t]
        tot += n; same += ok
        print(f"\n{a}: {ok} of {n} agree; screened {neg} not positive, {jump} jumps (all years); peak hours differing: {atb}")
        big = [b for b in bad if "_h" not in b[1] or "hours" in b[1]]
        for b in big[:24]: print("   ", b)
        c = [abs(b[3] / b[2] - 1) * 100 for b in bad if "_h" in b[1] and "pct" not in b[1] and "growth" not in b[1] and "hours" not in b[1]]
        if c: print("    cells/hours differing:", len(c), "largest percent", round(max(c), 2))
        for y in (2019, 2025, 2026): print("    ", y, {k: round(float(v), 2) for k, v in mine[y].items() if k[:3] in ("avg", "pea", "ytd") and "_mw_" not in k})
    print("\nTOTAL", same, "of", tot)


GRID = dict(ERCO="ERCOT", CISO="CAISO", PJM="PJM", MISO="MISO", SWPP="SPP", NYIS="NYISO", ISNE="ISO-NE")


def weather(area):
    f = T + "weather.parquet"
    if not os.path.exists(f):
        s = pl.scan_csv(O + "noaa_grid_weather_hourly.csv", comment_prefix="#", infer_schema_length=0)
        s.filter(pl.col("variable").is_in(["heating_degrees_f", "cooling_degrees_f", "dew_point_f"])).select("ba", "variable", "ts_utc", pl.col("value").cast(pl.Float64)).collect(engine="streaming").write_parquet(f)
    d = pl.read_parquet(f).filter(pl.col("ba") == area.lower()).to_pandas().pivot(index="ts_utc", columns="variable", values="value")
    d.index = pd.to_datetime(d.index, utc=True)
    return d.reindex(pd.date_range("2019-01-01T00:00Z", "2026-12-07T19:00Z", freq="h"))


def model(area, late_from=None):
    """My own fit from the method note's words: 48 least-squares lines (hour, weekend) on 2019 to 2021."""
    tz = TZ[area]; s = hours(area)
    if late_from:   # demand's own late hours, earlier than the page's rule starts
        a, b = pd.Timestamp(late_from), pd.Timestamp("2023-10-31T23:00Z")
        w = s[(s.index > a) & (s.index < b)]; s = s.copy(); s[w.index[-1]] = np.nan; s[w.index[:-1]] = w.values[1:]
    u = screen(s)[0]; w = weather(area); x = pd.DataFrame(index=w.index); l = x.index.tz_convert(tz)
    x["d"] = u.reindex(x.index); h, c = w["heating_degrees_f"], w["cooling_degrees_f"]
    hum = (w["dew_point_f"] - 60).clip(lower=0).where(c > 0, 0.0).where(w["dew_point_f"].notna() & c.notna())
    lag = lambda v: v.shift(1).rolling(24, min_periods=18).mean()
    F = np.column_stack([np.ones(len(x)), h, h ** 2, c, c ** 2, lag(h), lag(c), hum, lag(hum)])
    x["y"], x["m"], x["h"], x["we"], x["day"] = l.year, l.month, l.hour, l.dayofweek >= 5, l.strftime("%Y-%m-%d")
    ok = ~np.isnan(F).any(axis=1); shed = ((area == "ERCO") & x.day.between("2021-02-15", "2021-02-19")).values

    def run(years):
        p = np.full(len(x), np.nan)
        for hh in range(24):
            for we in (False, True):
                k = (x.h == hh).values & (x.we == we).values & ok; t = k & x.y.isin(years).values & x.d.notna().values & ~shed
                p[k] = F[k] @ np.linalg.lstsq(F[t], x.d.values[t], rcond=None)[0]
        return p
    return x, run


def figure(x, p, what, y, thru=None):
    both = x.d.notna() & ~np.isnan(p); md = x.day.str[5:]
    if what == "summer_peak": k = (x.y == y) & x.m.between(6, 9); want = 2928
    elif what == "winter_peak": k = ((x.y == y) & (x.m <= 2)) | ((x.y == y - 1) & (x.m == 12)); want = 24 * (90 + (y % 4 == 0))
    else: k = (x.y == y) & ((md <= thru) if thru else True); want = int(k.sum())
    if what == "overnight_min":
        q = pd.DataFrame(dict(day=x.day, d=x.d, p=p))[k & both & (x.h < 6)].groupby("day"); full = q.d.size() == 6
        if full.sum() < .95 * x.day[k].nunique(): return None
        return q.d.min()[full].mean(), q.p.min()[full].mean()
    j = k & both
    if j.sum() < .95 * want: return None
    return (x.d[j].mean(), p[j.values].mean()) if what == "energy" else (x.d[j].max(), p[j.values].max())


def split(x, p, what, y, base, thru=None):
    a = figure(x, p, what, y, thru); b = [r for r in (figure(x, p, what, z, thru) for z in base) if r]
    if not a or not b: return None
    g, e = 100 * (a[0] / np.mean([r[0] for r in b]) - 1), 100 * (a[1] / np.mean([r[1] for r in b]) - 1)
    return a[0], g, e, g - e


def weather_view(late=None):
    W = json.load(open("site/data/demand_weather.json", encoding="utf8")); n = ok = 0; out = {}
    for a in GRID:
        x, run = model(a, late if a == "CISO" else None); T3 = (2019, 2020, 2021); p = run(T3); held = {k: run([z for z in T3 if z != k]) for k in T3}
        for y, row in W["grids"][a]["years"].items():
            for what, g in row.items():
                thru = "12-06" if int(y) == 2026 and what in ("energy", "overnight_min") else None
                m = split(x, p, what, int(y), T3, thru)
                if (m is None) != (g is None): print("  held on one side only", a, y, what, m); continue
                if g is None: continue
                miss = [split(x, held[k], what, k, [z for z in T3 if z != k], thru) for k in T3]; unc = max(abs(r[3]) for r in miss if r)
                if "peak" in what:
                    j = np.concatenate([np.abs(held[k][(x.y == k).values] / x.d[x.y == k].values - 1) for k in T3]); s = np.concatenate([(x.d[x.y == k].index >= "2021-02-15T06:00Z") & (x.d[x.y == k].index < "2021-02-20T06:00Z") if a == "ERCO" else np.zeros((x.y == k).sum(), bool) for k in T3]); unc = max(unc, 100 * np.nanmean(j[~s]))
                for name, mine, page in (("MW", m[0], g["actual"]), ("growth", m[1], g["growth_pct"]), ("temperature", m[2], g["weather_pct"]), ("not explained", m[3], g["unexplained_pct"]), ("give or take", unc, g["uncertainty_pct"])):
                    n += 1; t = 1 if name == "MW" else .05; ok += abs(mine - page) <= t
                    if abs(mine - page) > t: print("  differs", a, y, what, name, "page", round(page, 2), "mine", round(float(mine), 2))
                out[a, y, what] = (m, unc)
    print("WEATHER VIEW:", ok, "of", n, "agree"); return out


def california():
    global hours
    """What of California's growth is the batteries' charging: CAISO's own supply by fuel, 5-minute means by hour, 2018 to today."""
    b = pd.concat([pl.scan_csv(O + f, comment_prefix="#", infer_schema_length=0).filter(pl.col("variable").str.ends_with("_mw")).select("variable", "ts_utc", pl.col("value").cast(pl.Float64)).collect(engine="streaming").to_pandas() for f in ("caiso_fuel_supply_history.csv", "caiso_fuel_supply.csv")])
    b = b.drop_duplicates(["variable", "ts_utc"]).pivot(index="ts_utc", columns="variable", values="value"); b.index = pd.to_datetime(b.index, utc=True)
    charge, supply = -b.batteries_mw.clip(upper=0), b.sum(axis=1)
    s = hours("CISO"); a, e = pd.Timestamp("2022-06-14T20:00Z"), pd.Timestamp("2023-10-31T23:00Z")   # demand's own late hours before the page's rule
    w = s[(s.index > a) & (s.index < e)]; s[w.index[-1]] = np.nan; s[w.index[:-1]] = w.values[1:]
    d = pd.DataFrame(dict(d=screen(s)[0], ch=charge, sup=supply)).dropna(); d = d[d.index >= "2019-01-01T08:00Z"]; l = d.index.tz_convert(TZ["CISO"])
    print("\nCALIFORNIA. Does EIA's demand hold the charging? By year: hours, demand, CAISO's supply net of charging, charging; and the gap (demand less supply) on hours of charging and not")
    g = d.assign(gap=d.d - d["sup"]).groupby(l.year)
    for y, q in g: k = q.ch > 500; print("  ", y, len(q), *q[["d", "sup", "ch"]].mean().round(0).tolist(), "| gap charging", round(q.gap[k].mean()) if k.any() else None, "mean charge then", round(q.ch[k].mean()) if k.any() else None, "| gap otherwise", round(q.gap[~k].mean()), "| slope of gap on charging", round(np.polyfit(q.ch, q.gap, 1)[0], 2))
    d = d.assign(net=d.d - d.ch)
    for lab, k in (("whole year", l.month <= 12), ("January to November", l.month <= 11)):
        m = d[k].groupby([l[k].year, l[k].month])[["d", "net", "ch"]].mean(); days = pd.Series([pd.Period(f"{y}-{mm:02d}").days_in_month for y, mm in m.index], index=m.index)
        y = m.mul(days, axis=0).groupby(level=0).sum().div(days.groupby(level=0).sum(), axis=0)
        print(lab, "(months weighted by days)"); print(pd.DataFrame({"demand": y.d, "charging": y.ch, "growth": 100 * (y.d / y.d[2019] - 1), "growth less charging": 100 * (y.net / y.net[2019] - 1)}).round(2).to_string())
    # the weather view with the charging taken off every hour
    keep = hours
    def less(a, h=keep):
        if a != "CISO": return h(a)
        return (s - charge.reindex(s.index))
    for lab, f in (("as the page", keep), ("charging taken off", less)):
        hours = f; x, run = model("CISO"); hours = keep; T3 = (2019, 2020, 2021); p = run(T3); held = {k: run([z for z in T3 if z != k]) for k in T3}
        for what in ("energy", "summer_peak", "overnight_min"):
            for y in range(2022, 2027):
                th = "12-06" if y == 2026 and "peak" not in what else None; r = split(x, p, what, y, T3, th)
                ms = [split(x, held[k], what, k, [z for z in T3 if z != k], th) for k in T3]
                print("  ", lab, what, y, [round(float(v), 1) for v in r] if r else None, "give or take", round(max(abs(q[3]) for q in ms if q), 1) if any(ms) else None)


if __name__ == "__main__":
    main(); weather_view(); california()
