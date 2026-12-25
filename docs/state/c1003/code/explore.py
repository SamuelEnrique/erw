"""Chain 1003, pages /explore/demand-growth, /explore/interconnection and /learn/bill: own recount, no code of the site or the builders.
Run from the worktree's root: python docs/state/c1003/code/explore.py demand|charging|queue|bill|wholesale
Demand: the workbooks' hourly extracts of 22 December 2026 (EIA-930 as first reported, so it differs a little from the page) and EIA's six-month files (adjusted, the page's basis: the comparison that counts)."""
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


def bill():
    """the five default bills from the tariff rates, typed here from the passages quoted on the page; the wholesale share; what 'everything else' holds"""
    k, d = 600, 30
    pge = {"generation": k * (.2 * .13710 + .8 * .11042) + k * -.01011, "distribution": k * (.2 * .14977 + .8 * .14645) + 225 * -.02786 + 375 * .05354, "transmission": k * (.04638 + .00453 + .00013),
           "programs and other": k * (.00614 - .00002 + .00027 + .00002 + .00591 + .00391), "fixed": d * .79343}
    sce = {"generation": k * (.2 * .17956 + .3333 * .08452 + .4667 * .10245), "delivery": k * (.2 * .33156 + .3333 * .25153 + .4667 * .27270 + .00619), "baseline credit": -.10099 * 12 * d, "fixed": d * .794}
    sd = lambda on, off, sup: k * (.2 * on + .4548 * off + .3452 * sup)
    sdge = {"generation": sd(.28279, .19868, .10527), "delivery": sd(.61471 - .28279, .53060 - .19868, .43719 - .10527), "fixed": d * .79343}
    onc = {"generation": k * .0907, "delivery": 4.06 + k * (.036043 + .019046 + .001487 + .000086 + .001027 + .003633)}
    cnp = {"generation": k * .0853, "delivery": 4.90 + k * (.02324 + .030812 + .006137 + .001576 + .000013 + .000742 + .000048 + .000636 - .000023 + .002848 - .000418 - .000278)}
    print("PG&E by Sheet 2's total rates", round(k * (.2 * .39757 + .8 * .36757) - 225 * .0814 + d * .79343, 2))
    ts = {(r["entity"], r["variable"], r["ts_utc"][:7]): float(r["value"]) for r in read("cost_of_power_monthly").to_dicts()}
    for n, b, e, m in (("PG&E", pge, "caiso:TH_NP15_GEN-APND", "2026-09"), ("SCE", sce, "caiso:TH_SP15_GEN-APND", "2026-09"), ("SDG&E", sdge, "caiso:TH_SP15_GEN-APND", "2026-09"), ("Oncor", onc, "ercot:HB_HUBAVG", "2026-11"), ("CenterPoint", cnp, "ercot:HB_HUBAVG", "2026-11")):
        t = sum(b.values()); p = ts[e, "rt_load_weighted", m]; w = k * p / 1000; g = b["generation"]
        print(f"{n}: total {t:.2f}; {({q: round(x, 2) for q, x in b.items()})}; wholesale {w:.2f} at {p}, {100 * w / t:.2f} percent; everything else {t - w:.2f}, of it generation above wholesale {g - w:.2f} ({100 * (g - w) / (t - w):.0f} percent)")
    su = k * (.2 * .69135 + .4548 * .46421 + .3452 * .37433) + d * .79343
    print("SDG&E in its summer (1 June to 31 October)", round(su, 2), "| a 240 kWh allowance credits", round(240 * 1.3 * .10702, 2))
    r = read_sel("eia_retail_electricity_prices", r"retail_price:(TX|CA):RES$", "2026-06"); print(r.sort("entity", "ts_utc").select("entity", "ts_utc", "value").rows())


def read_sel(t, pat, since):
    return pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0).filter(pl.col("entity").str.contains(pat) & (pl.col("ts_utc") >= since)).collect()


def wholesale():
    """the load-weighted prices again: hourly mean of the real-time price, weighted by EIA's demand; and for California by demand less the batteries' charging"""
    f = read_sel("iso_rtm_hub_prices", r"^(caiso:TH_NP15_GEN-APND|caiso:TH_SP15_GEN-APND|ercot:HB_HUBAVG)$", "2026-08-31").with_columns(pl.col("value").cast(float))
    print(f.group_by("entity", "variable", "freq").agg(pl.len(), pl.col("ts_utc").min(), pl.col("ts_utc").max().alias("to")).rows())
    b = read_sel("caiso_fuel_supply", "", "2026-08-31"); b = b.filter(pl.col("variable").str.contains("batter")).with_columns(pl.col("value").cast(float), h=pl.col("ts_utc").str.slice(0, 13)).group_by("h").agg(pl.col("value").mean()).to_pandas().set_index("h")["value"]
    for e, a, m in (("caiso:TH_NP15_GEN-APND", "CISO", "2026-09"), ("caiso:TH_SP15_GEN-APND", "CISO", "2026-09"), ("ercot:HB_HUBAVG", "ERCO", "2026-11")):
        x = f.filter(pl.col("entity") == e).with_columns(h=pl.col("ts_utc").str.slice(0, 13)).group_by("h").agg(pl.col("value").mean()).to_pandas().set_index("h")["value"]
        q = pl.read_parquet("runs/c1003/tmp/demand/ba.parquet").filter((pl.col("ba") == a.lower()) & (pl.col("ts_utc") >= "2026-08-31")).to_pandas(); q.index = q.ts_utc.str[:13]
        z = pd.DataFrame({"p": x, "d": q["value"], "b": b}); i = pd.to_datetime(z.index + ":00Z", utc=True).tz_convert(TZ[a]); z = z[i.strftime("%Y-%m") == m]
        print(e, m, "hours", len(z.dropna(subset=["p", "d"])), "simple", round(z.p.mean(), 4), "load-weighted", round((z.p * z.d).sum() / z.d.sum(), 4), "" if a != "CISO" else ("less charging", round((z.p * (z.d + z.b.clip(upper=0))).sum() / (z.d + z.b.clip(upper=0)).sum(), 4)))


def queue():
    """iso_queue_statistics again from the three public queue tables; the page as served against it; ERCOT's list beside Berkeley Lab's"""
    st = {(r["entity"], r["variable"]): float(r["value"]) for r in read("iso_queue_statistics").to_dicts()}
    D = lambda c: pl.col(c).str.slice(0, 10).str.to_date(strict=False)
    n = bad = 0; Q = {}
    for g in ("caiso", "ercot", "spp"):
        q = Q[g] = read(g + "_interconnection_queue").with_columns(y=pl.col("queue_date").str.slice(0, 4), w=(D("actual_in_service_date") - D("queue_date")).dt.total_days() / 365.25, mw=pl.col("capacity_mw").cast(float))
        for y in q["y"].drop_nulls().unique().to_list():
            s = q.filter(pl.col("y") == y); m = {"positions_entered": s.height, "mw_entered": s["mw"].sum()}
            for k, v in dict(operating=["completed"], withdrawn=["withdrawn"], waiting=["active", "suspended"]).items():
                x = s.filter(pl.col("status").is_in(v)); m["positions_" + k] = x.height; m["mw_" + k] = x["mw"].sum()
            w = s.filter((pl.col("status") == "completed") & (pl.col("w") >= 0))["w"]
            m |= {"withdrawal_rate": m["positions_withdrawn"] / s.height, "wait_positions": w.len(), "wait_years_median": w.median()}
            for k, v in m.items():
                t = st.get((f"{g}:queue_{y}", k))
                if t is not None: n += 1; bad += abs(t - (v or 0)) > 1e-3
    print("table against the queue rows:", n, "compared,", bad, "differ")
    h = open(PAGES + "explore_interconnection.html", encoding="utf8").read()
    for k, v in sorted(set(re.findall(r'data-check="(series[|][^"]*)"[^>]*?data-raw="([^"]*)"', h))):
        p = html.unescape(k).split("|"); t = st.get((p[2], p[3]))
        if t is None or abs(t - float(v)) > 1e-6: print("   page as served", p[2], p[3], v, "table", t)
    L = read("lbnl_interconnection_queue").filter(pl.col("region") == "ERCOT"); E = Q["ercot"]; ids = set(E["queue_id"])
    for s in ("operational", "active"): x = L.filter(pl.col("q_status") == s)["q_id"].to_list(); print("Berkeley Lab, ERCOT,", s, len(x), "of them still in ERCOT's report", sum(i in ids for i in x))
    a = E.filter(pl.col("status") == "completed"); print("approved in ERCOT's report", a.height, "projected commercial day still to come", a.filter(pl.col("proposed_in_service_date") > "2026-12-21").height)
    o = L.filter(pl.col("q_status") == "operational").select(q=D("q_date"), o=D("on_date"))
    j = pl.concat([o.with_columns(k=pl.lit("left")), a.select(q=D("queue_date"), o=D("actual_in_service_date"), k=pl.lit("in"))]).with_columns(y=pl.col("q").dt.year(), w=(pl.col("o") - pl.col("q")).dt.total_days() / 365.25)
    print("ERCOT by entry year: approved in the report, operating and gone, median of the first, of both, counts the median holds")
    for y in range(2015, 2025): s = j.filter(pl.col("y") == y); i = s.filter(pl.col("k") == "in"); print("  ", y, i.height, s.height - i.height, i["w"].median() and round(i["w"].median(), 2), round(s["w"].median(), 2), s["w"].count())


if __name__ == "__main__":
    globals()[sys.argv[1]]()
