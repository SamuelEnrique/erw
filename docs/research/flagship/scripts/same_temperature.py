"""The rise at night with the weather held still: nights of 2026 against nights of 2019 at the same temperature. Writes data/same_temperature.csv.

    a night          2 to 5 a.m. on the region's own clock, as night_floor.py
    its temperature  the mean of the same three hours at NOAA's stations for the region, weighted by the population of the station's county. Only the
                     stations that hold nine tenths of the hours of both years are used, so the same stations stand on both sides (the ERW's own regional
                     mean, region_weather_hourly, lacks the Carolinas from September 2025, when one of their stations stopped)
    the match        within a region, nights are put in steps of 2 degrees F. A step counts when both years hold at least three nights in it.
                     The rise in a step is the mean of its 2026 nights less the mean of its 2019 nights; steps are averaged by the smaller of the two counts
    the total        the regions' rises, added

Mild nights are those from 45 to 65 degrees F, when little is heated and little is cooled. Both years run from 1 January to 7 November, where the
temperatures end (California from 1 June). Energy Research Warehouse (ERW), chain 1004."""

import datetime as dt

import polars as pl

import common as c

W, S = "noaa_region_station_hourly_%d", "noaa_region_stations"


def temperatures():
    """ba, ts_utc, temp: population-weighted temperature of each region from the stations that report in both years."""
    w = pl.scan_csv(c.path(S), skip_rows=c.head(S), infer_schema=False).filter(pl.col("variable") == "station_weight").select(station="node", weight=pl.col("value").cast(pl.Float64), ba=pl.col("x_region").str.to_lowercase()).collect()
    x = []
    for y in (2019, 2026):
        d = pl.scan_csv(c.path(W % y), skip_rows=c.head(W % y), infer_schema=False).filter(pl.col("variable") == "temperature_f").select(station=pl.col("entity").str.replace("noaa:", "", literal=True), ts_utc=pl.col("ts_utc").str.slice(0, 19).str.to_datetime("%Y-%m-%dT%H:%M:%S"), temp=pl.col("value").cast(pl.Float64, strict=False), y=pl.lit(y))
        x.append(d.filter(pl.col("ts_utc") < pl.datetime(y, 11, 8, 12)).drop_nulls().collect(engine="streaming"))
    d = pl.concat(x).unique(subset=["station", "ts_utc"], keep="first")
    hours = {y: d.filter(pl.col("y") == y)["ts_utc"].n_unique() for y in (2019, 2026)}
    ok = d.group_by("station", "y").len().filter(pl.col("len") >= 0.9 * pl.col("y").replace_strict(hours, return_dtype=pl.Int64)).group_by("station").len().filter(pl.col("len") == 2)["station"].to_list()
    held = w.with_columns(ok=pl.col("station").is_in(ok)).group_by("ba").agg(stations=pl.len(), used=pl.col("ok").sum(), share=(pl.col("weight") * pl.col("ok")).sum() / pl.col("weight").sum()).sort("share")
    print("stations used: %d of %d; least share of a region's weight:" % (held["used"].sum(), held["stations"].sum()), held.head(4).rows())
    d = d.filter(pl.col("station").is_in(ok)).join(w, on="station")
    return d.group_by("ba", "ts_utc").agg(temp=(pl.col("temp") * pl.col("weight")).sum() / pl.col("weight").sum())


def nights():
    d = c.demand().filter(pl.col("y").is_in([2019, 2026]) & pl.col("h").is_in(c.NIGHT))
    t = temperatures()
    print("temperatures: regions", t["ba"].n_unique(), "to", t["ts_utc"].max())
    n = d.join(t, on=["ba", "ts_utc"], how="inner").group_by("ba", "y", "date").agg(mw=pl.col("value").mean(), temp=pl.col("temp").mean(), k=pl.len()).filter(pl.col("k") == 3)
    return n.filter((pl.col("date").dt.month() * 100 + pl.col("date").dt.day()) <= 1107)


def matched(n, low, high, step=2, least=3):
    x = n.filter((pl.col("temp") >= low) & (pl.col("temp") < high)).with_columns(bin=(pl.col("temp") / step).floor())
    g = x.group_by("ba", "bin", "y").agg(mw=pl.col("mw").mean(), k=pl.len())
    a, b = g.filter(pl.col("y") == 2019), g.filter(pl.col("y") == 2026)
    j = a.join(b, on=["ba", "bin"], suffix="_26").filter((pl.col("k") >= least) & (pl.col("k_26") >= least)).with_columns(w=pl.min_horizontal("k", "k_26"))
    return j.group_by("ba").agg(rise=((pl.col("mw_26") - pl.col("mw")) * pl.col("w")).sum() / pl.col("w").sum(), base=(pl.col("mw") * pl.col("w")).sum() / pl.col("w").sum(), nights=pl.col("w").sum())


if __name__ == "__main__":
    n = nights()
    out = []
    for name, low, high, step in (("mild nights, 45 to 65 F, in steps of 2", 45, 65, 2), ("mild nights, 50 to 60 F, in steps of 2", 50, 60, 2), ("mild nights, 45 to 65 F, in steps of 5", 45, 65, 5), ("every night, at the same temperature, in steps of 2", -40, 120, 2)):
        m = matched(n, low, high, step)
        out.append([name, m.height, round(m["base"].sum() / 1000, 1), round(m["rise"].sum() / 1000, 1), round(100 * m["rise"].sum() / m["base"].sum(), 1), int(m["nights"].min())])
        print("%-55s regions %d, base %.1f GW, rise %+.1f GW (%.1f percent), fewest matched nights %d (%s)" % (*out[-1], m.sort("nights")["ba"][0]))
        if low == 45 and step == 2:
            print({r["ba"]: (round(r["rise"]), r["nights"]) for r in m.sort("rise", descending=True).iter_rows(named=True)})
    c.write("same_temperature", ["Night demand of the lower 48, 2026 less 2019, nights matched by temperature within each region, GW", "Source: Form EIA-930, ERW table %s (retrieved %s); NOAA station readings, ERW tables noaa_region_station_hourly_2019 and _2026 (retrieved %s), stations and weights in %s" % (c.A, c.retrieved(c.A), c.retrieved(W % 2026), S),
                                 "1 January to 7 November of both years, where the temperatures end. A night is 2 to 5 a.m. on the region's own clock", c.CALIFORNIA],
            ["nights", "regions", "at_2019_gw", "rise_gw", "rise_pct", "fewest_matched_nights_in_a_region"], out)
