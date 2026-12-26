"""The quietest hour of each of the three grids of the lower 48, and of the two PJM zones the piece names: 2019 to 2026, 1 January to 30 November.
Writes data/quietest_hour_by_grid.csv and data/quietest_hour_since_2016.csv.

The East, the West and Texas run on their own and trade little with each other, so a sum over all three is a sum and not a system. Each is counted here by
itself, at its own one moment, by the rules of one_moment.py: a gap is put in at the value that hurts the claim.

    hours of 2019 under it   how many hours of 2019 the place drew less than its quietest hour of 2026. "at least" puts 2026 at its lowest and 2019's gaps at
                             their highest
    the zones                Dominion and AEP, from EIA-930's demand by subregion; hours with no reading are not counted, and their number is given

The second file goes back to 2016 on the authorities that hold every year, to see whether 2019 was a low year to start from. Energy Research Warehouse
(ERW), chain 1004."""

import datetime as dt

import polars as pl

import common as c
import one_moment as om
import places as p

WEST = ["cal", "nw", "sw"]
OLD = "eia930_all_history"


def grids():
    g = om.put_right(c.members()).filter(pl.col("m") <= 11)
    g = g.with_columns(place=pl.when(pl.col("region").is_in(WEST)).then(pl.lit("The Western grid")).when(pl.col("region") == "tex").then(pl.lit("Texas (ERCOT)")).otherwise(pl.lit("The Eastern grid")))
    g = pl.concat([g, g.with_columns(place=pl.lit("The lower 48, all three"))])
    return g.group_by("place", "ts_utc", "y").agg(pl.col("mw").sum(), pl.col("low").sum(), pl.col("high").sum())


def zones():
    z = p.zone_hours().filter(pl.col("zone").is_in(["DOM", "AEP"]) & (pl.col("m") <= 11) & pl.col("y").is_between(2019, 2026)).select("zone", "ts_utc", "y", "value")
    z = c.moving(z, "zone")
    return z.select(place=pl.col("zone").replace_strict({"DOM": "Dominion's zone", "AEP": "AEP's zone"}), ts_utc="ts_utc", y="y", mw="value", low="value", high="value")


def since_2016():
    """The quietest hour of the authorities that hold at least 95 percent of the hours of January to November in every year from 2016."""
    a = c.authorities().select("ba", "ts_utc", "value")
    h = pl.scan_csv(c.path(OLD), skip_rows=c.head(OLD), infer_schema=False).filter(pl.col("variable") == "demand_mw").select("entity", "ts_utc", "value").collect(engine="streaming")
    h = h.select(ba=pl.col("entity").str.split(":").list.last().str.to_lowercase(), ts_utc=pl.col("ts_utc").str.slice(0, 19).str.to_datetime("%Y-%m-%dT%H:%M:%S", strict=False), value=pl.col("value").cast(pl.Float64, strict=False)).drop_nulls()
    b = pl.scan_csv(c.path(c.A), skip_rows=c.head(c.A), infer_schema=False).filter(pl.col("variable") == "demand_mw").select("ba", "ts_utc", "value").with_columns(pl.col("ts_utc").str.slice(0, 19).str.to_datetime("%Y-%m-%dT%H:%M:%S", strict=False), pl.col("value").cast(pl.Float64, strict=False)).drop_nulls().filter(pl.col("ts_utc") < pl.datetime(2018, 12, 1)).collect(engine="streaming")
    o = c.moving(c.usable(pl.concat([h, b]).unique(subset=["ba", "ts_utc"], keep="last"), "ba"), "ba").select("ba", "ts_utc", "value")
    d = pl.concat([o.filter(pl.col("ts_utc") < pl.datetime(2018, 12, 1)), a.filter(pl.col("ts_utc") >= pl.datetime(2018, 12, 1))]).with_columns(y=pl.col("ts_utc").dt.year(), m=pl.col("ts_utc").dt.month(), u=pl.col("ts_utc").dt.hour()).filter(pl.col("y").is_between(2016, 2026) & (pl.col("m") <= 11))
    n = d.group_by("ba", "y").len().with_columns(share=pl.col("len") / pl.when(pl.col("y") % 4 == 0).then(8040).otherwise(8016)).filter(pl.col("share") >= 0.95).group_by("ba").len().filter(pl.col("len") == 11)["ba"].to_list()
    d = d.filter(pl.col("ba").is_in(n))
    f = pl.col("m").replace_strict(om.CISO_2019, default=1.0)
    d = d.with_columns(value=pl.when((pl.col("ba") == "ciso") & (pl.col("y") == 2019)).then(pl.col("value") / f).otherwise(pl.col("value")))
    hours = pl.DataFrame({"ts_utc": pl.datetime_range(dt.datetime(2016, 1, 1), dt.datetime(2026, 11, 30, 23), "1h", eager=True)}).filter(pl.col("ts_utc").dt.month() <= 11)
    g = hours.join(pl.DataFrame({"ba": n}), how="cross").with_columns(y=pl.col("ts_utc").dt.year(), m=pl.col("ts_utc").dt.month(), u=pl.col("ts_utc").dt.hour()).join(d.select("ba", "ts_utc", "value"), on=["ba", "ts_utc"], how="left")
    g = g.join(d.group_by("ba", "y", "m", "u").agg(near=pl.col("value").mean()), on=["ba", "y", "m", "u"], how="left").join(d.group_by("ba", "y", "u").agg(far=pl.col("value").mean()), on=["ba", "y", "u"], how="left")
    x = g.group_by("ts_utc", "y").agg(mw=pl.coalesce("value", "near", "far").sum(), read=pl.col("value").is_not_null().sum())
    return n, x


if __name__ == "__main__":
    x = pl.concat([grids().select("place", "ts_utc", "y", "mw", "low", "high"), zones()])
    rows = []
    for k in ("The lower 48, all three", "The Eastern grid", "The Western grid", "Texas (ERCOT)", "Dominion's zone", "AEP's zone"):
        q = x.filter(pl.col("place") == k)
        v = {y: q.filter(pl.col("y") == y).sort("mw") for y in om.YEARS}
        a, b = v[2019]["mw"][0] / 1000, v[2026]["mw"][0] / 1000
        floor = v[2026]["low"].min()
        held = v[2019].height
        rows.append([k, round(a, 1), v[2019]["ts_utc"][0].strftime("%Y-%m-%d %H:%M"), round(b, 1), v[2026]["ts_utc"][0].strftime("%Y-%m-%d %H:%M"), round(b - a, 1), round(100 * (b / a - 1), 1), v[2019].filter(pl.col("mw") < v[2026]["mw"][0]).height,
                     v[2019].filter(pl.col("high") < floor).height, held, v[2026].height, round(v[2019]["mw"].mean() / 1000, 1)] + [round(v[y]["mw"][0] / 1000, 1) for y in om.YEARS])
        print(rows[-1])
    c.write("quietest_hour_by_grid", ["The quietest hour of the year, one grid at a time, 1 January to 30 November, GW, and the hours of 2019 that were under 2026's quietest",
                                      "Source: Form EIA-930 hourly demand, ERW tables %s (retrieved %s) and eia930_subba_demand_hourly with its yearly parts (retrieved %s)" % (c.A, c.retrieved(c.A), c.retrieved("eia930_subba_demand_hourly")),
                                      "Each place at its own one moment, by the rules of quietest_hour_of_the_year.csv; for the two zones, hours with no reading are not counted (all of 8 March 2026 is blank)"],
            ["place", "quietest_2019_gw", "when_2019_utc", "quietest_2026_gw", "when_2026_utc", "rise_gw", "rise_pct", "hours_of_2019_under_2026s_quietest", "at_least", "hours_of_2019_counted", "hours_of_2026_counted", "average_hour_2019_gw"] + ["quietest_%d" % y for y in om.YEARS], rows)
    n, y = since_2016()
    s = y.group_by("y").agg(mw=pl.col("mw").min(), hundred=pl.col("mw").sort().head(100).mean(), read=pl.col("read").mean()).sort("y")
    share = c.country(om.put_right(c.members())).filter((pl.col("y") == 2026) & (pl.col("m") <= 11))["mw"].mean()
    part = "Their part of the lower 48's demand in 2026: %.0f percent" % (100 * y.filter(pl.col("y") == 2026)["mw"].mean() / share)
    print("authorities whole since 2016: %d (%s)" % (len(n), " ".join(sorted(n))), part)
    rows = [[r["y"], round(r["mw"] / 1000, 1), round(r["hundred"] / 1000, 1)] for r in s.iter_rows(named=True)]
    for r in rows:
        print(r)
    c.write("quietest_hour_since_2016", ["The quietest hour, and the mean of the hundred quietest, of the %d balancing authorities that hold every year since 2016, 1 January to 30 November, GW" % len(n),
                                         "Source: Form EIA-930 hourly demand, ERW tables %s (retrieved %s) and %s (retrieved %s)" % (c.A, c.retrieved(c.A), OLD, c.retrieved(OLD)), "Authorities: " + " ".join(sorted(n)), part], ["year", "quietest_hour_gw", "hundred_quietest_gw"], rows)
