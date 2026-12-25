"""Near-free night hours in Texas: how often the ERCOT hub average price was under USD 5 a MWh between midnight and 5 a.m., by year.
Writes data/texas_nights.csv.

    price     ERCOT's hub average (HB_HUBAVG), real time, the mean of the hour's quarter-hours (all four, or three of four)
    night     the hours that start at 0, 1, 2, 3 and 4, Central time
    midday    the hours that start at 10, 11, 12 and 13, Central time
    year      1 December to 30 November, named by the year it ends in; the prices begin in January 2015, so the first whole year is 2016

Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c

T = "ercot_all_hub_prices_history"
NIGHTS = [0, 1, 2, 3, 4]


def hours(node="HB_HUBAVG"):
    x = pl.scan_csv(c.path(T), skip_rows=c.head(T), infer_schema=False).filter((pl.col("node") == node) & pl.col("variable").str.starts_with("spp_"))
    x = x.select("variable", "ts_utc", "value", "retrieved_at").with_columns(pl.col("ts_utc").str.slice(0, 19).str.to_datetime("%Y-%m-%dT%H:%M:%S"), pl.col("value").cast(pl.Float64, strict=False)).collect(engine="streaming")
    x = x.unique(subset=["variable", "ts_utc"], keep="last").with_columns(hour=pl.col("ts_utc").dt.truncate("1h"))
    h = x.group_by("variable", "hour").agg(price=pl.col("value").mean(), k=pl.len(), retrieved=pl.col("retrieved_at").max())
    h = h.filter((pl.col("variable") == "spp_dam") | (pl.col("k") >= 3))
    h = h.with_columns(loc=pl.col("hour").dt.replace_time_zone("UTC").dt.convert_time_zone("America/Chicago").dt.replace_time_zone(None))
    h = h.with_columns(h=pl.col("loc").dt.hour(), date=pl.col("loc").dt.date(), m=pl.col("loc").dt.month())
    return h.with_columns(year=pl.when(pl.col("m") == 12).then(pl.col("loc").dt.year() + 1).otherwise(pl.col("loc").dt.year())).filter(pl.col("year").is_between(2016, 2026) & (pl.col("loc") < pl.datetime(2026, 12, 1)))


def share(h, var, clock, under):
    t = h.filter((pl.col("variable") == var) & pl.col("h").is_in(clock)).group_by("year").agg(hours=pl.len(), low=(pl.col("price") < under).sum(), nights=pl.col("date").filter(pl.col("price") < under).n_unique()).sort("year")
    return {r["year"]: r for r in t.iter_rows(named=True)}


if __name__ == "__main__":
    h = hours()
    print("variables:", h.group_by("variable").agg(pl.len(), pl.col("loc").min().alias("a"), pl.col("loc").max().alias("b")).to_dicts())
    rt = [v for v in h["variable"].unique().to_list() if v != "spp_dam"][0]
    a, b = share(h, rt, NIGHTS, 5), share(h, rt, c.MIDDAY, 5)
    rows = [[y, a[y]["hours"], a[y]["low"], round(100 * a[y]["low"] / a[y]["hours"], 2), a[y]["nights"], b[y]["hours"], b[y]["low"], round(100 * b[y]["low"] / b[y]["hours"], 2)] for y in sorted(a)]
    for r in rows:
        print("%d  night %4d of %4d hours (%5.2f%%) on %3d nights; midday %4d of %4d (%5.2f%%)" % (r[0], r[2], r[1], r[3], r[4], r[6], r[5], r[7]))
    c.write("texas_nights", ["Hours with an ERCOT hub average price under USD 5 a MWh, real time, by year",
                             "Source: ERCOT, historical real-time load zone and hub prices (NP6-785-ER), ERW table %s (the newest row used was retrieved %s; the table's own header gives the date of its oldest part)" % (T, h.filter(pl.col("variable") == rt)["retrieved"].max()),
                             "Years run from 1 December to 30 November. Night: the hours that start at midnight to 4 a.m., Central time. Midday: the hours that start at 10 a.m. to 1 p.m."],
            ["year_to_november", "night_hours", "night_hours_under_5", "night_share_pct", "nights_with_one", "midday_hours", "midday_hours_under_5", "midday_share_pct"], rows)
    ten = [y for y in sorted(a) if y <= 2024]
    print("mean of %d to %d: %.2f%%, %.0f hours a year" % (ten[0], ten[-1], sum(100 * a[y]["low"] / a[y]["hours"] for y in ten) / len(ten), sum(a[y]["low"] for y in ten) / len(ten)))
    for name, var, under in (("real time under 0", rt, 0), ("real time under 10", rt, 10), ("day ahead under 5", "spp_dam", 5), ("day ahead under 10", "spp_dam", 10)):
        q = share(h, var, NIGHTS, under)
        print("%-20s" % name, " ".join("%d:%.1f" % (y, 100 * q[y]["low"] / q[y]["hours"]) for y in sorted(q)))
    m = h.filter(pl.col("variable") == rt).group_by("year", "h").agg(med=pl.col("price").median(), mean=pl.col("price").mean())
    for name, w in (("night", NIGHTS), ("midday", c.MIDDAY)):
        q = m.filter(pl.col("h").is_in(w)).group_by("year").agg(pl.col("med").mean().round(1), pl.col("mean").mean().round(1)).sort("year")
        print(name, "median of the hour, then mean, USD a MWh:", " ".join("%d:%.0f/%.0f" % (r["year"], r["med"], r["mean"]) for r in q.iter_rows(named=True)))
