"""Power made by small solar panels, most of it on roofs, which the grid's meters see only as demand that is missing. Writes data/rooftop_solar.csv.

EIA's estimate of small-scale solar generation (under 1 MW), the United States less Alaska and Hawaii, years to October. ERW, chain 1004."""

import datetime as dt

import polars as pl

import common as c

T = "eia_state_generation_monthly"
SIGN = {"eia:generation:US:DPV": 1, "eia:generation:HI:DPV": -1, "eia:generation:AK:DPV": -1}

if __name__ == "__main__":
    x = pl.scan_csv(c.path(T), skip_rows=c.head(T), infer_schema=False).filter(pl.col("entity").is_in(list(SIGN))).select("entity", "ts_utc", "value").collect()
    x = x.with_columns(pl.col("value").cast(pl.Float64), day=pl.col("ts_utc").str.slice(0, 10).str.to_date(), sign=pl.col("entity").replace_strict(SIGN)).unique(subset=["entity", "day"], keep="last")
    x = x.with_columns(year=pl.when(pl.col("day").dt.month() >= 11).then(pl.col("day").dt.year() + 1).otherwise(pl.col("day").dt.year()))
    g = x.group_by("year").agg(mwh=(pl.col("value") * pl.col("sign")).sum(), months=pl.col("day").n_unique()).filter((pl.col("months") == 12) & pl.col("year").is_between(2019, 2026)).sort("year")
    rows = [[r["year"], round(r["mwh"] / 1e6, 1), round(r["mwh"] / 1000 / ((dt.date(r["year"], 11, 1) - dt.date(r["year"] - 1, 11, 1)).days * 24), 1)] for r in g.iter_rows(named=True)]
    c.write("rooftop_solar", ["Small-scale solar generation of the lower 48, years to October", "Source: EIA's estimate by state and month, ERW table %s (retrieved %s)" % (T, c.retrieved(T)),
                              "The United States less Alaska and Hawaii. The grid's hourly demand does not include it"], ["year_to_october", "twh", "average_gw"], rows)
    for r in rows:
        print(r)
    print("2026 over 2019: %.1f times" % (rows[-1][1] / rows[0][1]))
