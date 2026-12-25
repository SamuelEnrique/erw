"""The bills again, state by state: do the places whose night floor stood still also sell no more power? Writes data/bills_by_state.csv.

Years to October, average GW, Form EIA-861M, as bills.py. The still group is New York, the six New England states, and the states that lie in PJM's other
eighteen zones and in no other big grid's growth: Pennsylvania, New Jersey, Maryland, Delaware, the District of Columbia and Illinois (whose north is
PJM's ComEd zone and whose south is in the Midwest's grid). ERW, chain 1004."""

import datetime as dt

import polars as pl

import common as c

T = "eia_retail_sales_monthly"
STILL = ["NY", "CT", "MA", "ME", "NH", "RI", "VT", "PA", "NJ", "MD", "DE", "DC", "IL"]
BESIDE = ["GA", "VA", "OH", "TX"]

if __name__ == "__main__":
    x = pl.scan_csv(c.path(T), skip_rows=c.head(T), infer_schema=False).filter(pl.col("variable") == "retail_sales").select("entity", "ts_utc", "value").collect()
    x = x.with_columns(pl.col("value").cast(pl.Float64, strict=False), day=pl.col("ts_utc").str.slice(0, 10).str.to_date(), p=pl.col("entity").str.split(":")).with_columns(area=pl.col("p").list.get(2), sector=pl.col("p").list.get(3)).drop("p")
    x = x.filter((pl.col("sector") == "ALL") & pl.col("area").is_in(STILL + BESIDE)).unique(subset=["area", "day"], keep="last")
    x = x.with_columns(year=pl.when(pl.col("day").dt.month() >= 11).then(pl.col("day").dt.year() + 1).otherwise(pl.col("day").dt.year())).filter(pl.col("year").is_in([2019, 2026]))
    g = {(r["area"], r["year"]): (r["mwh"], r["n"]) for r in x.group_by("area", "year").agg(mwh=pl.col("value").sum(), n=pl.len()).iter_rows(named=True)}
    assert all(v[1] == 12 for v in g.values()), "a year is not whole"
    gw = lambda s, y: g[(s, y)][0] / ((dt.date(y, 11, 1) - dt.date(y - 1, 11, 1)).days * 24) / 1000
    rows = [[s, "still" if s in STILL else "beside it", round(gw(s, 2019), 2), round(gw(s, 2026), 2), round(100 * (gw(s, 2026) / gw(s, 2019) - 1), 1)] for s in STILL + BESIDE]
    c.write("bills_by_state", ["Electricity sold to all customers, average GW, years to October 2019 and October 2026", "Source: EIA, retail sales by state (Form EIA-861M), ERW table %s (retrieved %s)" % (T, c.retrieved(T)),
                               "still: the states of the grids whose night floor barely rose; beside it: Georgia, Virginia, Ohio and Texas, for comparison"], ["state", "group", "sold_2019_gw", "sold_2026_gw", "change_pct"], rows)
    for r in rows:
        print(r)
    a, b = sum(gw(s, 2019) for s in STILL), sum(gw(s, 2026) for s in STILL)
    print("the still group: %.1f to %.1f GW, %+.1f percent" % (a, b, 100 * (b / a - 1)))
