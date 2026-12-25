"""A third witness: electricity sold, from utilities' bills (Form EIA-861M), as the average gigawatts of a year, beside the night floor from the
meters. Writes data/bills.csv.

    year     twelve months to October, named by the year it ends in: the bills end in October 2026, so every year is whole
    average  the year's sales over the year's hours, the 48 states and the District of Columbia (Alaska and Hawaii taken off)

A bill counts what a customer bought, so it leaves out the wires' losses (about 5 percent) that a grid's meters include. Weather is not taken out of
the bills. Energy Research Warehouse (ERW), chain 1004."""

import datetime as dt

import polars as pl

import common as c

T = "eia_retail_sales_monthly"
SECTORS = {"RES": "homes", "COM": "commercial", "IND": "industrial", "TRA": "transport", "ALL": "all"}


def sales():
    x = pl.scan_csv(c.path(T), skip_rows=c.head(T), infer_schema=False).filter(pl.col("variable") == "retail_sales").select("entity", "ts_utc", "value").collect()
    x = x.with_columns(pl.col("value").cast(pl.Float64, strict=False), day=pl.col("ts_utc").str.slice(0, 10).str.to_date(), p=pl.col("entity").str.split(":")).with_columns(area=pl.col("p").list.get(2), sector=pl.col("p").list.get(3)).drop("p")
    x = x.filter(pl.col("area").is_in(["US", "AK", "HI"]) & pl.col("sector").is_in(list(SECTORS))).unique(subset=["area", "sector", "day"], keep="last")
    x = x.with_columns(sign=pl.when(pl.col("area") == "US").then(1).otherwise(-1))
    return x.with_columns(year=pl.when(pl.col("day").dt.month() >= 11).then(pl.col("day").dt.year() + 1).otherwise(pl.col("day").dt.year()))


if __name__ == "__main__":
    x = sales()
    print("newest month:", x["day"].max(), "areas:", x["area"].unique().to_list())
    g = x.group_by("year", "sector").agg(mwh=(pl.col("value") * pl.col("sign")).sum(), months=pl.col("day").n_unique()).filter((pl.col("months") == 12) & (pl.col("year") >= 2012))
    v = {}
    for r in g.iter_rows(named=True):
        hours = (dt.date(r["year"], 11, 1) - dt.date(r["year"] - 1, 11, 1)).days * 24
        v[(r["year"], r["sector"])] = r["mwh"] / hours / 1000
    rows = [[y] + [round(v[(y, s)], 1) for s in SECTORS] for y in range(2012, 2027)]
    for r in rows:
        print(r)
    c.write("bills", ["Electricity sold in the lower 48 as the average of each year's hours, GW, by class of customer",
                      "Source: EIA, Electric Power Monthly, retail sales by state and sector (Form EIA-861M), ERW table %s (retrieved %s)" % (T, c.retrieved(T)),
                      "Years run from 1 November to 31 October and are named by the year they end in; the United States less Alaska and Hawaii. Weather is not taken out; the wires' losses are not in it"],
            ["year_to_october"] + [s + "_gw" for s in SECTORS.values()], rows)
    for a in (2019, 2021, 2022, 2023):
        print("%d to 2026:" % a, " ".join("%s %+.1f" % (SECTORS[s], v[(2026, s)] - v[(a, s)]) for s in SECTORS))
