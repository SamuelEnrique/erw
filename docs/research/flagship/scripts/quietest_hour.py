"""Places whose quietest hour of 2026 is above their average hour of 2019. Writes data/quietest_hour.csv.

PJM's twenty zones and EIA's thirteen regions, every usable hour of 1 January to 30 November of both years, on the place's own clock.
Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c
import places as p

if __name__ == "__main__":
    z = p.zone_hours().filter(pl.col("y").is_in([2019, 2026]) & (pl.col("m") <= 11)).select(place=pl.col("zone").replace_strict(p.ZONES, default=None), y="y", value="value", loc="loc")
    r = c.scan("eia930_region_hourly", ["ba", "variable", "ts_utc", "value"]).filter((pl.col("variable") == "demand_mw") & (pl.col("ts_utc") >= pl.datetime(2018, 12, 31))).select("ba", "ts_utc", "value").collect(engine="streaming")
    r = r.filter(pl.col("ba").is_in(list(c.CLOCK)))
    r = c.clock(c.usable(r, "ba"), c.CLOCK.get, "ba").filter(pl.col("y").is_in([2019, 2026]) & (pl.col("m") <= 11)).select(place=pl.lit("Region: ") + pl.col("ba").replace_strict(c.NAME, default=None), y="y", value="value", loc="loc")
    d = pl.concat([z, r])
    a = d.filter(pl.col("y") == 2019).group_by("place").agg(average_2019=pl.col("value").mean(), hours_2019=pl.len(), lowest_2019=pl.col("value").min())
    b = d.filter(pl.col("y") == 2026).sort("value").group_by("place", maintain_order=True).agg(lowest_2026=pl.col("value").first(), when=pl.col("loc").first(), second=pl.col("value").get(1), tenth=pl.col("value").get(9), hours_2026=pl.len(), average_2026=pl.col("value").mean())
    t = a.join(b, on="place").with_columns(ratio=pl.col("lowest_2026") / pl.col("average_2019")).sort("ratio", descending=True)
    rows = [[q["place"], round(q["average_2019"]), round(q["lowest_2019"]), round(q["lowest_2026"]), q["when"].strftime("%Y-%m-%d %H:00"), round(q["tenth"]), round(q["average_2026"]), q["hours_2019"], q["hours_2026"], round(q["ratio"], 3)] for q in t.iter_rows(named=True)]
    c.write("quietest_hour", ["The quietest hour of 2026 beside the average hour of 2019, MW, 1 January to 30 November of both years",
                              "Source: Form EIA-930 hourly demand, ERW tables eia930_region_hourly (retrieved %s) and eia930_subba_demand_hourly with its yearly parts (retrieved %s)" % (c.retrieved("eia930_region_hourly"), c.retrieved("eia930_subba_demand_hourly")),
                              "An hour is used when above zero and within 25 percent of the median of the four hours around it. lowest_hour_at is the place's own clock"],
            ["place", "average_2019_mw", "lowest_2019_mw", "lowest_2026_mw", "lowest_hour_at", "tenth_lowest_2026_mw", "average_2026_mw", "hours_2019", "hours_2026", "lowest_2026_over_average_2019"], rows)
    for q in rows[:9]:
        print(q)
