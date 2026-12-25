"""Chain 1003, first reader, slug events_cold: my own recount of the winter and COVID-19 event pages.
Step 1 (extract): the hours of each window, its baselines and the winters, out of the big EIA-930 tables, to runs/c1003/tmp/events_cold/.
Step 2 (daily): daily figures by local day against the page table event_window_daily.
Step 3: estimates, lower48, regions, northwest, forecasts, intensity (each a word to run).
Usage: events_cold.py extract | daily | estimates | lower48 | regions | northwest | forecasts | intensity
No held grid's price is written here."""
import os, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("POLARS_MAX_THREADS", "2")
import polars as pl

OUT = "C:/Users/Shared/Documents/erw/warehouse/output/"
TMP = "C:/Users/Shared/Documents/erw-c1003/runs/c1003/tmp/events_cold/"
os.makedirs(TMP, exist_ok=True)
# UTC spans that hold every event day, baseline day and one day each side
SPANS = [("2018-07-01", "2018-07-02"), ("2019-02-05", "2019-02-26"), ("2020-02-05", "2020-02-26"), ("2021-02-05", "2021-02-26"),
         ("2019-02-28", "2019-06-03"), ("2020-02-28", "2020-06-02"),
         ("2020-12-19", "2021-01-02"), ("2021-12-18", "2022-01-01"), ("2022-12-17", "2022-12-31"),
         ("2023-01-18", "2023-02-05"), ("2024-01-18", "2024-02-06"), ("2025-01-15", "2025-02-06"), ("2026-01-21", "2026-02-04")]


def spans():
    e = pl.lit(False)
    for a, b in SPANS:
        e = e | ((pl.col("ts_utc") >= a) & (pl.col("ts_utc") < b + "T99"))
    return e


def extract():
    jobs = {
        "ba_demand": ("eia930_ba_demand_hourly", pl.col("variable") == "demand_mw", ["entity", "ts_utc", "value", "x_basis", "x_value_reported", "x_value_adjusted"]),
        "region": ("eia930_region_hourly", pl.col("variable") != "demand_forecast_mw", ["entity", "variable", "ts_utc", "value"]),
        "supply": ("eia930_ba_supply_hourly", pl.lit(True), ["entity", "variable", "ts_utc", "value"]),
        "fuel": ("eia930_region_fuel_hourly", pl.lit(True), ["entity", "variable", "ts_utc", "value"]),
        "pair": ("eia930_region_pair_hourly", pl.lit(True), ["entity", "ts_utc", "value", "x_first_report", "x_second_report"]),
    }
    for name, (table, keep, cols) in jobs.items():
        lf = pl.scan_csv(OUT + table + ".csv", comment_prefix="#", infer_schema_length=0)
        have = lf.collect_schema().names()
        df = lf.filter(keep & spans()).select([c for c in cols if c in have]).collect(engine="streaming")
        df.write_parquet(TMP + name + ".parquet")
        print(name, df.shape, df.columns, flush=True)


ZONE = {"CISO": "America/Los_Angeles", "ERCO": "America/Chicago", "SWPP": "America/Chicago", "MISO": "Etc/GMT+5"}


def daily():
    ew = pl.read_csv(OUT + "event_window_daily.csv", comment_prefix="#", infer_schema_length=0)
    print(ew.group_by("event", "entity").len().sort("event", "entity"))
    d = pl.read_parquet(TMP + "ba_demand.parquet")
    d = d.with_columns(pl.col("value").cast(pl.Float64), pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").alias("t"),
                       pl.col("entity").str.replace("eia930:", "").alias("b"))
    ev = ew.filter(pl.col("variable").is_in(["demand_mwh", "demand_max_mw", "demand_min_mw"])).with_columns(pl.col("value").cast(pl.Float64))
    n = bad = 0
    for b in ["CISO", "ERCO", "ISNE", "MISO", "NYIS", "PJM", "SWPP"]:
        x = d.filter(pl.col("b") == b).with_columns(pl.col("t").dt.convert_time_zone(ZONE.get(b, "America/New_York")).dt.strftime("%Y-%m-%d").alias("day"))
        g = x.group_by("day").agg(pl.len().alias("n"), pl.col("value").sum().alias("demand_mwh"), pl.col("value").max().alias("demand_max_mw"),
                                  pl.col("value").min().alias("demand_min_mw"), pl.col("value").n_unique().alias("u"))
        m = ev.filter(pl.col("entity") == "eia930:" + b).with_columns(pl.col("ts_utc").str.slice(0, 10).alias("day")).join(
            g.unpivot(index=["day", "n"], on=["demand_mwh", "demand_max_mw", "demand_min_mw"], value_name="mine"), on=["day", "variable"], how="inner")
        m = m.with_columns((pl.col("mine") - pl.col("value")).alias("diff"))
        diff = m.filter(pl.col("diff").abs() > 0.6)
        n += m.height; bad += diff.height
        print(b, "compared", m.height, "differ", diff.height)
        with pl.Config(tbl_rows=30):
            if diff.height:
                print(diff.select("event", "day", "variable", "value", "mine", "n", "diff").sort("event", "day"))
    print("total", n, "differ", bad)


WINDOW = {"uri_2021": ("2021-02-07", "2021-02-24"), "covid_2020": ("2020-03-01", "2020-05-31"), "elliott_2022": ("2022-12-19", "2022-12-29"),
          "cold_2025": ("2025-01-17", "2025-01-26"), "cold_2026": ("2026-01-23", "2026-02-02")}
REPO = "C:/Users/Shared/Documents/erw-c1003/"
# days of SPP on which EIA's file repeats one value for five hours or more, in the windows and baselines (found by tmp/events_cold/e.py)
SPP_REPEATS = ["2019-03-29", "2019-03-30", "2019-03-31", "2019-04-01", "2019-04-05", "2019-04-06", "2019-04-07", "2019-05-29", "2020-04-22",
               "2020-04-23", "2024-01-31", "2024-02-01", "2024-02-02"]


def table(event, entity, variable):
    """{local day: value} of the page's table, event days and baseline days alike"""
    d = pl.scan_csv(OUT + "event_window_daily.csv", comment_prefix="#", infer_schema_length=0).filter(
        (pl.col("event") == event) & (pl.col("entity") == entity) & (pl.col("variable") == variable)).select("ts_utc", "value").collect()
    return {t[:10]: float(v) for t, v in d.rows() if v}


def pooled(y, a, z):
    """OLS of the day on an event dummy, six weekday dummies and baseline-year effects that sum to zero, HC1.
    Back: the pooled effect, its interval, percent of the expected level, days, and the plain mean of the days less the expected level"""
    import numpy as np
    from datetime import date
    days = sorted(y)
    away = lambda d: 0 if a <= d <= z else (date.fromisoformat(a) - date.fromisoformat(d)).days // 200
    years = sorted({away(d) for d in days} - {0})
    wd = {d: date.fromisoformat(d).weekday() for d in days}
    base = lambda d: [1.0] + [float(wd[d] == k) for k in range(1, 7)]
    yr = lambda d: [float(away(d) == q) - float(away(d) == years[-1]) if away(d) else 0.0 for q in years[:-1]]
    ev = np.array([a <= d <= z for d in days])
    X = np.array([base(d) + [float(a <= d <= z)] + yr(d) for d in days])
    Y = np.array([y[d] for d in days])
    inv = np.linalg.inv(X.T @ X)
    b = inv @ X.T @ Y
    e = Y - X @ b
    n, k = X.shape
    se = (inv @ (X.T * e**2 @ X) @ inv * n / (n - k))[7, 7] ** 0.5
    keep = X[~ev][:, [i for i in range(k) if i != 7]]
    c = np.linalg.lstsq(keep, Y[~ev], rcond=None)[0]
    expected = float(np.mean([np.array(base(d) + [0.0] * (len(years) - 1)) @ c for d in days if a <= d <= z]))
    q = 1.959964
    return [round(float(v), 2) for v in (b[7], b[7] - q * se, b[7] + q * se, b[7] / expected * 100, n, Y[ev].mean() - expected)]


def estimates():
    """the pooled effects of EIA's demand as the page has them, then with EIA's faulty days out"""
    for e, (a, z) in WINDOW.items():
        for g in ["ERCO"] if e == "uri_2021" else ["PJM", "MISO", "SWPP", "NYIS", "ISNE", "ERCO"] + (["CISO", "US48"] if e == "covid_2020" else []):
            print(e, g, pooled(table(e, "eia930:" + g, "demand_mwh"), a, z))
        print(e, "ERCOT hub", pooled(table(e, "ercot:HB_HUBAVG", "rt_mean"), a, z))
    for e in ("covid_2020", "cold_2026"):
        y = table(e, "eia930:SWPP", "demand_mwh")
        print(e, "SWPP without the repeated days", pooled({d: v for d, v in y.items() if d not in SPP_REPEATS}, *WINDOW[e]))
    y = table("covid_2020", "eia930:PJM", "demand_mwh")
    y["2020-04-09"] -= 215682 - (73999 + 68741) / 2
    print("covid_2020 PJM, the hour of 215,682 MW set to the mean of its neighbors", pooled(y, *WINDOW["covid_2020"]))


def lower48():
    """the COVID-19 weeks of the Lower 48 with Puget Sound Energy put back in 2020 from EIA's own daily series"""
    from datetime import date, timedelta
    y = table("covid_2020", "eia930:US48", "demand_mwh")
    p = pl.read_parquet(TMP + "dd.parquet").filter(pl.col("entity") == "eia930:PSEI")
    p = {d: v for d, v in p.select("day", "value").rows()}
    h = pl.read_parquet(TMP + "ba_demand.parquet").filter(pl.col("entity") == "eia930:PSEI").with_columns(
        pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").dt.convert_time_zone("America/New_York").dt.strftime("%Y-%m-%d").alias("d"))
    held = dict(h.group_by("d").len().rows())
    days = [str(date(2020, 3, 1) + timedelta(i)) for i in range(92)]
    back = lambda d: y[str(date.fromisoformat(d) - timedelta(364))]
    put = {d: y[d] + (p[d] if held.get(d, 0) < 23 else 0) for d in days}
    pct = lambda s, ds: round((sum(s[d] for d in ds) / sum(back(d) for d in ds) - 1) * 100, 2)
    print("Lower 48, window: page", pct(y, days), "with Puget", pct(put, days), "MWh a day", round(sum(put[d] - back(d) for d in days) / 92))
    for i in range(0, 91, 7):
        print("  week of", days[i], "page", pct(y, days[i:i + 7]), "with Puget", pct(put, days[i:i + 7]))


def regions():
    """each region against its baseline, how many hours each baseline year holds, and the pairs with an hour no tie can carry"""
    import json
    r = pl.read_parquet(TMP + "region.parquet").filter(pl.col("variable") == "demand_mw")
    print("hours of the Northwest's demand by year", r.filter(pl.col("entity") == "eia930:NW").group_by(pl.col("ts_utc").str.slice(0, 7)).len().sort("ts_utc").rows())
    for e in WINDOW:
        f = json.load(open(REPO + "site/data/regions/events/" + e + ".json"))
        n = f["hours"]["n"]
        out = {}
        for c, x in f["regions"].items():
            h = [(p, q) for p, q in zip(x["demand_mw"], x["baseline"]["demand_mw"]) if p is not None and q is not None]
            if h:
                out[c] = (round((sum(p for p, _ in h) / sum(q for _, q in h) - 1) * 100, 2), len(h))
        print(e, "of", n, "reached", [c for c, v in out.items() if abs(v[0]) >= 5 and v[1] >= 0.9 * n], out)
        for k, x in f["pairs"].items():
            v = [q for q in x["flow_mw"] if q is not None]
            ok = [q for q in v if abs(q) <= 30000]
            if len(ok) < len(v):
                print("  ", k, "hours over 30,000 MW", len(v) - len(ok), "mean on the page", round(sum(v) / len(v)), "without them", round(sum(ok) / len(ok)), "GWh", round(sum(ok) / 1000, 1))


def northwest():
    """the Northwest over Uri and Elliott with Puget Sound Energy left out of every year, so that both baseline years count"""
    nw = ["AVA", "AVRN", "BPAT", "CHPD", "DOPD", "GCPD", "GRID", "GWA", "IPCO", "NEVP", "NWMT", "PACE", "PACW", "PGE", "PSCO", "SCL", "TPWR", "WACM", "WAUW", "WWA"]
    d = pl.read_parquet(TMP + "ba_demand.parquet").filter(pl.col("entity").is_in(["eia930:" + b for b in nw])).with_columns(pl.col("value").cast(pl.Float64))
    gwh = lambda a, z: d.filter((pl.col("ts_utc") >= a) & (pl.col("ts_utc") < z)).select(pl.col("value").sum()).item() / 1000
    for name, spans3 in (("Uri", [("2021-02-07T05", "2021-02-25T08"), ("2020-02-07T05", "2020-02-25T08"), ("2019-02-07T05", "2019-02-25T08")]),
                         ("Elliott", [("2022-12-19T05", "2022-12-30T08"), ("2021-12-20T05", "2021-12-31T08"), ("2020-12-21T05", "2021-01-01T08")])):
        v = [gwh(*x) for x in spans3]
        print(name, "event and the two baseline years, GWh", [round(x, 1) for x in v], "against both", round((v[0] / ((v[1] + v[2]) / 2) - 1) * 100, 2),
              "against each", [round((v[0] / x - 1) * 100, 2) for x in v[1:]])


def forecasts():
    """days on which five hours or more of the demand column equal the day-ahead forecast to the megawatt"""
    d = pl.scan_csv(OUT + "eia930_ba_demand_hourly.csv", comment_prefix="#", infer_schema_length=0).filter(
        pl.col("entity").is_in(["eia930:" + s for s in ["PJM", "MISO", "SWPP", "NYIS", "ISNE", "ERCO", "CISO"]])).select("entity", "variable", "ts_utc", "value").collect(engine="streaming")
    j = d.filter(pl.col("variable") == "demand_mw").join(d.filter(pl.col("variable") == "demand_forecast_mw"), on=["entity", "ts_utc"])
    j = j.filter(pl.col("value") == pl.col("value_right")).group_by("entity", pl.col("ts_utc").str.slice(0, 10).alias("day")).len().filter(pl.col("len") >= 5)
    print(j.sort("entity", "day").rows())


def intensity():
    """each day's kg of CO2 per MWh of net generation, all grids of the five windows, against the page's table"""
    e = pl.scan_csv(OUT + "eia930_all_emissions.csv", comment_prefix="#", infer_schema_length=0).filter(
        (pl.col("variable") == "co2_emissions_generated") & spans()).select("entity", "ts_utc", pl.col("value").cast(pl.Float64)).collect(engine="streaming")
    g = pl.read_parquet(TMP + "supply.parquet").filter(pl.col("variable") == "net_generation_mw").select("entity", "ts_utc", pl.col("value").cast(pl.Float64).alias("ng"))
    j = e.join(g, on=["entity", "ts_utc"])
    n = bad = 0
    for ev, (a, z) in WINDOW.items():
        for b in ["ERCO"] if ev == "uri_2021" else ["PJM", "MISO", "SWPP", "NYIS", "ISNE", "ERCO"]:
            t = table(ev, "eia930:" + b, "intensity_generation")
            x = j.filter(pl.col("entity") == "eia930:" + b).with_columns(pl.col("ts_utc").str.to_datetime("%Y-%m-%dT%H:%M:%SZ", time_zone="UTC").dt.convert_time_zone(
                ZONE.get(b, "America/New_York")).dt.strftime("%Y-%m-%d").alias("d")).group_by("d").agg(pl.len(), (pl.col("value").sum() * 1000 / pl.col("ng").sum()).alias("ci"))
            for d, h, c in x.rows():
                if a <= d <= z and h == 24:
                    n += 1
                    if abs(t.get(d, -1) - c) > 0.01:
                        bad += 1
                        print("  ", ev, b, d, round(c, 2), t.get(d))
    print("intensity days", n, "differ", bad)


if __name__ == "__main__":
    {f.__name__: f for f in (extract, daily, estimates, lower48, regions, northwest, forecasts, intensity)}[sys.argv[1]]()
