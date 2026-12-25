"""Chain 1003, pages /explore/demand-growth, /explore/interconnection and /learn/bill: own recount, no code of the site or the builders.
Run from the worktree's root: python docs/state/c1003/code/explore.py demand|charging|queue|bill
Demand: the workbooks' hourly extracts of 22 December 2026 (EIA-930, the page's own source) and EIA's six-month files (another route)."""
import sys, json, re, html
import numpy as np, pandas as pd, polars as pl
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
X = "C:/Users/Shared/Documents/erw/warehouse/raw/eia930_emissions/20261222T200115Z/"
TZ = dict(ERCO="America/Chicago", CISO="America/Los_Angeles", PJM="America/New_York", MISO="America/Chicago", SWPP="America/Chicago", NYIS="America/New_York", ISNE="America/New_York", US48="America/New_York")
read = lambda t: pl.read_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0)
PAGES = "runs/c1003/pages/"


def hours(a, route):
    if route == "workbook":
        d = pd.read_csv(X + a.lower() + "_hours.csv", comment="#", usecols=["ts_utc", "demand_mwh"])
        s = pd.Series(d.demand_mwh.values, index=pd.to_datetime(d.ts_utc, utc=True))
    else:
        d = pl.read_parquet("runs/c1003/tmp/demand/ba.parquet")
        d = (d.group_by("ts_utc").agg(pl.col("value").sum()) if a == "US48" else d.filter(pl.col("ba") == a.lower())).to_pandas()
        s = pd.Series(d.value.values, index=pd.to_datetime(d.ts_utc, utc=True))
    s = s.sort_index()
    if a == "CISO":     # read one hour earlier from 1 November 2023 to 2 December 2025, as the page says
        lo, hi = pd.Timestamp("2023-11-01T07:00Z"), pd.Timestamp("2025-12-02T08:00Z")
        m = (s.index >= lo) & (s.index <= hi)
        s = pd.concat([s[~m], pd.Series(s[m].values, index=s.index[m] - pd.Timedelta("1h"))])
        s = s[~s.index.duplicated(keep="last")].sort_index()
    return s.reindex(pd.date_range(s.index[0], s.index[-1], freq="h"))


def screen(s):
    """in use: held, above zero, within 25 percent of the median of the four hours around it, a third to three times the median hour"""
    p = s.where(s > 0)
    near = pd.concat([p.shift(k) for k in (-2, -1, 1, 2)], axis=1).median(axis=1)
    return s[(s > 0) & ~((s - near).abs() > 0.25 * near) & (s > s.median() / 3) & (s < 3 * s.median())]


def demand():
    f = {(r["entity"], r["variable"], r["ts_utc"][:4]): float(r["value"]) for r in read("eia930_demand_growth").to_dicts() if not r["variable"].count("_m") > 3}
    for route in ("workbook", "sixmonth"):
        n = bad = 0
        for a, tz in TZ.items():
            raw = hours(a, route); u = screen(raw); L = u.tz_convert(tz); full = pd.date_range("2019-01-01", "2026-12-01", freq="h", tz=tz, inclusive="left")
            since = raw.loc["2019":]; out = since[since.notna()].size - u.loc["2019":].size
            z = int((since == 0).sum()); base = {}
            mine = {}
            for y in range(2019, 2027):
                g = L[L.index.year == y]; yt = g[g.index.month <= 11]
                if y < 2026:
                    mine["avg_demand_mw", y] = g.mean(); mine["hours_used", y] = g.size; mine["hours_in_year", y] = (full.year == y).sum()
                    if a != "US48": mine["peak_demand_mw", y] = g.max()
                mine["ytd_avg_demand_mw", y] = yt.mean()
            for v, w in (("avg_demand_mw", "avg_demand_growth_since_2019_pct"), ("peak_demand_mw", "peak_demand_growth_since_2019_pct"), ("ytd_avg_demand_mw", "ytd_avg_demand_growth_since_2019_pct")):
                for y in range(2020, 2027):
                    if (v, y) in mine: mine[w, y] = (mine[v, y] / mine[v, 2019] - 1) * 100
            for y in range(2020, 2026): mine["avg_demand_growth_yoy_pct", y] = (mine["avg_demand_mw", y] / mine["avg_demand_mw", y - 1] - 1) * 100
            ent = "eia930:" + a
            for (v, y), x in mine.items():
                t = f.get((ent, v, str(y)))
                if t is None: print("   not in table", ent, v, y, round(x, 2)); continue
                n += 1; tol = 0.0101 if v.endswith("pct") else 1.0
                if abs(t - x) > tol: bad += 1; print("   differs", route, ent, v, y, "table", t, "mine", round(x, 3))
            print(route, a, "left out by the test since 2019:", out, "zeros", z, "| blank hours by year", {y: int(raw.tz_convert(tz)[lambda q: q.index.year == y].isna().sum()) for y in range(2019, 2026)}, "peak 2025", L[L.index.year == 2025].idxmax())
            if a == "ERCO": r = raw.tz_convert(tz); b = r[(r.index.year == 2025)]; print("   ERCOT hours not used in 2025:", sorted(set(str(i.date()) for i in b.index.difference(L.index))))
        print(route, "compared", n, "differ", bad)


def charging():
    """California's growth with and without the batteries' charging, by months, and the retail sales the fold types"""
    f = read("shoulder_hours_monthly").filter((pl.col("entity") == "iso:caiso_own") & pl.col("variable").str.starts_with("avg_battery_mw_h")).with_columns(pl.col("value").cast(float), m=pl.col("ts_utc").str.slice(0, 7))
    ch = {m: -sum(min(0, v) for v in g["value"]) / 24 for (m,), g in f.group_by("m")}
    L = screen(hours("CISO", "workbook")).tz_convert(TZ["CISO"]); mon = L.groupby(L.index.strftime("%Y-%m")).mean()
    def win(y, ms):
        d = [pd.Period(f"{y}-{m:02d}").days_in_month for m in ms]; w = lambda q, yy: np.average([q[f"{yy}-{m:02d}"] for m in ms], weights=[pd.Period(f"{yy}-{m:02d}").days_in_month for m in ms])
        b, e, c = w(mon, 2019), w(mon, y), w(ch, y); print(y, ms[0], ms[-1], "2019", round(b), "then", round(e), "charging", round(c), "growth", round((e / b - 1) * 100, 2), "less", round(((e - c) / b - 1) * 100, 2), "share of growth", round(c / (e - b) * 100, 1))
    print("months held", min(ch), max(ch)); win(2025, range(6, 13)); win(2026, range(1, 9))
    last = max(int(m[5:]) for m in ch if m.startswith("2026")); win(2026, range(1, last + 1))
    s = pl.scan_csv(O + "eia_retail_sales_monthly.csv", comment_prefix="#", infer_schema_length=0)
    s = s.filter(pl.col("entity").str.contains(r":(US|TX|NY|CA|CT|ME|MA|NH|RI|VT):ALL$") & (pl.col("ts_utc") >= "2019")).select("entity", "variable", "ts_utc", pl.col("value").cast(float), "unit").collect()
    print(s["variable"].unique().to_list(), s["unit"].unique().to_list(), "newest", s["ts_utc"].max())
    s = s.filter(pl.col("unit").str.contains("(?i)wh")).with_columns(st=pl.col("entity").str.split(":").list.get(-2), y=pl.col("ts_utc").str.slice(0, 4).cast(int), m=pl.col("ts_utc").str.slice(5, 2).cast(int))
    g = lambda sts, y, ms: s.filter(pl.col("st").is_in(sts) & (pl.col("y") == y) & pl.col("m").is_in(list(ms)))["value"].sum()
    for n, sts in dict(US=["US"], TX=["TX"], NY=["NY"], NE=["CT", "ME", "MA", "NH", "RI", "VT"], CA=["CA"]).items(): print(n, "2019 to 2025", round((g(sts, 2025, range(1, 13)) / g(sts, 2019, range(1, 13)) - 1) * 100, 2))
    print("CA Jun-Dec 2025", round((g(["CA"], 2025, range(6, 13)) / g(["CA"], 2019, range(6, 13)) - 1) * 100, 2), "Jan-Aug 2026", round((g(["CA"], 2026, range(1, 9)) / g(["CA"], 2019, range(1, 9)) - 1) * 100, 2))


if __name__ == "__main__":
    globals()[sys.argv[1]]()
