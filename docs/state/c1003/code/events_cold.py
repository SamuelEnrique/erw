"""Chain 1003, first reader, slug events_cold: my own recount of the winter and COVID-19 event pages.
Step 1 (extract): the hours of each window, its baselines and the winters, out of the big EIA-930 tables, to runs/c1003/tmp/events_cold/.
Step 2 (daily): daily figures by local day against the page table event_window_daily.
Usage: events_cold.py extract | daily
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


if __name__ == "__main__":
    {"extract": extract, "daily": daily}[sys.argv[1]]()
