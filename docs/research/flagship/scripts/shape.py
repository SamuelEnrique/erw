"""The shape of the day: what the lower 48 drew hour by hour on its quietest weekdays of 2019, and what has been added by 2026.
Writes data/shape_of_growth.csv.

    a day       a weekday with all 24 hours usable, on the region's own clock
    quietest    the lowest tenth of the region's weekdays of 1 January to 30 November, by the day's mean
    a profile   the mean of those days hour by hour, regions added by their own clock hour

No weather model: the same rule picks the days in both years. The checks printed below use other days: the quietest 5, 20 and 50 percent, every
weekday, and the dark evenings of winter, when no rooftop panel can hide demand. Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c

T = "eia930_region_hourly"
YEARS = [2019, 2021, 2026]


def days():
    d = c.demand().filter(pl.col("y").is_in(YEARS) & (pl.col("date").dt.weekday() <= 5))
    d = d.unique(subset=["ba", "date", "h"], keep="first")
    k = d.group_by("ba", "y", "date").agg(mean=pl.col("value").mean(), n=pl.len()).filter(pl.col("n") == 24)
    k = k.with_columns(rank=pl.col("mean").rank("ordinal").over("ba", "y"), held=pl.len().over("ba", "y"))
    return d.join(k.select("ba", "date", "rank", "held"), on=["ba", "date"])


def profile(d, share, months=None):
    x = d.filter(pl.col("rank") <= pl.col("held") * share)
    if months:
        x = x.filter(pl.col("m").is_in(months))
    p = x.group_by("ba", "y", "h").agg(mw=pl.col("value").mean()).group_by("y", "h").agg(gw=pl.col("mw").sum() / 1000, regions=pl.len())
    assert p["regions"].min() >= len(c.CLOCK) - (1 if months and max(months) < 6 else 0), "a region is missing"
    return p.pivot(on="y", index="h", values="gw").sort("h")


def ratio(p, col, evening=(18, 19, 20)):
    ev = p.filter(pl.col("h").is_in(list(evening)))[col].mean()
    return ev / p.filter(pl.col("h").is_in(c.NIGHT))[col].mean()


if __name__ == "__main__":
    d = days()
    for y in YEARS:
        held = d.filter(pl.col("y") == y).select("ba", "held").unique().sort("held")
        print(y, "weekdays held, least:", held.row(0), "most:", held.row(-1))
    p = profile(d, 0.10).with_columns(added=pl.col("2026") - pl.col("2019"))
    quiet = d.filter(pl.col("rank") <= pl.col("held") * 0.10).select("ba", "y", "date", "m").unique()
    season = {y: round(100 * quiet.filter((pl.col("y") == y) & pl.col("m").is_in([3, 4, 5, 9, 10, 11])).height / quiet.filter(pl.col("y") == y).height) for y in YEARS}
    rows = [[r["h"], round(r["2019"], 1), round(r["2026"], 1), round(r["added"], 1)] for r in p.iter_rows(named=True)]
    c.write("shape_of_growth", ["Demand of the lower 48 by hour of the day on the quietest weekdays, 2019 and 2026, GW",
                                "Source: Form EIA-930 hourly demand by region, ERW table %s (retrieved %s)" % (T, c.retrieved(T)),
                                "The quietest tenth of each region's weekdays of 1 January to 30 November by the day's mean, thirteen regions added by their own clock hour; an hour is named by its start",
                                "Of those weekdays, %d percent in 2019 and %d percent in 2026 fell in March to May or September to November" % (season[2019], season[2026]), c.CALIFORNIA],
            ["hour", "demand_2019_gw", "demand_2026_gw", "added_gw"], rows)
    for r in rows:
        print("%02d  %6.1f %6.1f %+6.1f" % tuple(r))
    print("evening (6 to 9 p.m.) over night (2 to 5 a.m.): 2019 %.2f, added %.2f" % (ratio(p, "2019"), ratio(p, "added")))
    for name, share, months in (("quietest 5 percent", 0.05, None), ("quietest 20 percent", 0.20, None), ("quietest half", 0.50, None), ("every weekday", 1.0, None),
                                ("winter weekdays, January and February", 1.0, [1, 2]), ("November weekdays", 1.0, [11]), ("spring and autumn weekdays, April, May, October", 1.0, [4, 5, 10])):
        q = profile(d, share, months).with_columns(a=pl.col("2026") - pl.col("2019"), b=pl.col("2026") - pl.col("2021"))
        n, e = (q.filter(pl.col("h").is_in(list(w)))["a"].mean() for w in (c.NIGHT, (18, 19, 20)))
        print("%-48s night %+5.1f evening %+5.1f GW; ratio 2019 %.2f, added since 2019 %.2f, since 2021 %.2f; least added hour %02d %+5.1f" % (
            name, n, e, ratio(q, "2019"), ratio(q, "a"), ratio(q, "b"), q.sort("a")["h"][0], q["a"].min()))
