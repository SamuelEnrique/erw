"""The quietest whole day of each year against the quietest hour, and this folder's national sum against the one EIA publishes.
Writes data/quietest_day.csv.

    EIA's line    the demand of the lower 48 as EIA itself adds it up, one figure a day, by the Eastern day (respondent US48)
    our line      common.country over the same Eastern day, California's early 2019 put right as in one_moment.py
    a day         its average demand from midnight to midnight, Eastern time

The two lines share a source, Form EIA-930, and nothing else: EIA added its line up, this folder added up its own. Where they part by more than a few
gigawatts an authority is missing on EIA's side (all of 8 March 2026 at Dominion; weeks of April to June 2026 in the Rockies). Energy Research Warehouse (ERW), chain 1004."""

import datetime as dt

import polars as pl

import common as c
import one_moment as om

T = "eia930_daily_demand"


def easter(y):
    """Easter Sunday in the western calendar, by the usual sum."""
    a, b, k = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, j = k // 4, k % 4
    m = (32 + 2 * e + 2 * i - h - j) % 7
    n = (a + 11 * h + 22 * m) // 451
    p = h + m - 7 * n + 114
    return dt.date(y, p // 31, p % 31 + 1)


def eia():
    d = c.scan(T, ["entity", "ts_utc", "value"])
    d = d.collect() if isinstance(d, pl.LazyFrame) else d
    d = d.filter(pl.col("entity") == "eia930:US48").select(date=pl.col("ts_utc").cast(pl.String).str.slice(0, 10).str.to_date(), eia=pl.col("value").cast(pl.Float64) / 24000)
    return d.unique("date").sort("date")


def ours(g):
    x = c.country(g).with_columns(date=pl.col("ts_utc").dt.replace_time_zone("UTC").dt.convert_time_zone("America/New_York").dt.date())
    return x.group_by("date").agg(ours=pl.col("mw").mean() / 1000, n=pl.len()).filter(pl.col("n") >= 23).drop("n")


if __name__ == "__main__":
    raw = c.members()
    a = eia().join(ours(om.put_right(raw)), on="date").join(ours(raw).rename({"ours": "published"}), on="date")
    a = a.with_columns(y=pl.col("date").dt.year(), m=pl.col("date").dt.month()).filter(pl.col("m") <= 11)
    hour = {int(r["year"]): float(r["quietest_hour_gw"]) for r in c.read("quietest_hour_of_the_year")}
    rows = []
    for y in om.YEARS:
        q = a.filter(pl.col("y") == y)
        e, o = q.sort("eia"), q.sort("ours")
        rows.append([y, round(e["eia"][0], 1), e["date"][0].isoformat(), round(o["ours"][0], 1), o["date"][0].isoformat(), easter(y).isoformat(), hour[y], round(e["eia"].head(10).mean(), 1), round(o["ours"].head(10).mean(), 1),
                     round(q["eia"].mean(), 1), round(q["ours"].mean(), 1), round((q["eia"] - q["published"]).median(), 2) + 0.0, q.height])
        d = (q["eia"] - q["published"])
        print(y, "EIA's quietest day %.1f GW on %s; ours %.1f on %s; Easter %s; EIA less ours: median %+.2f GW, days more than 2 GW apart %d of %d; days under 2026's quietest hour: %d by EIA, %d by us" % (
            e["eia"][0], e["date"][0], o["ours"][0], o["date"][0], easter(y), d.median(), (d.abs() > 2).sum(), q.height, (q["eia"] < hour[2026]).sum(), (q["ours"] < hour[2026]).sum()))
    c.write("quietest_day", ["The quietest whole day of each year, 1 January to 30 November, as EIA adds up the lower 48 and as this folder does, average GW from midnight to midnight, Eastern time",
                             "Source: Form EIA-930, daily demand, EIA's own sum of the lower 48 (US48), ERW table %s (retrieved %s); hourly demand of every balancing authority, ERW table %s (retrieved %s)" % (T, c.retrieved(T), c.A, c.retrieved(c.A)),
                             "Our 2019 has California put right from January to May, so it stands above EIA's. EIA's 2026 is low on 8 March, a day on which Dominion's demand is blank",
                             "eia_less_ours_as_published_median_gw leaves California as EIA has it on both sides. In 2026 EIA's line lacks the hours that SPP's western area and Black Hills, both new, did not file, and ours fills them",
                             "quietest_hour_gw is copied from quietest_hour_of_the_year.csv"],
            ["year", "eia_quietest_day_gw", "eia_day", "our_quietest_day_gw", "our_day", "easter_sunday", "quietest_hour_gw", "eia_ten_quietest_days_gw", "our_ten_quietest_days_gw", "eia_average_gw", "our_average_gw", "eia_less_ours_as_published_median_gw", "days"], rows)
