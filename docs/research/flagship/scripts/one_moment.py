"""The lower 48 at one moment: its quietest hour, its hundred quietest hours, and the hours it drew less than 359 GW, 1 January to 30 November of each year.
Writes data/quietest_hour_of_the_year.csv and data/hundred_quietest_hours.csv.

    the country   every balancing authority's demand in the same hour, added (common.country)
    a gap         an authority with no reading in an hour is put in at its own mean for that hour of the day and month. For the bounds it is put in at
                  the value that hurts the claim: at its lowest reading of the year where the question is how low the country went, at its highest where
                  the question is how many hours it was under the line. A gap cannot help the finding
    California    EIA's file understates it from January to May 2019. Those months are raised, month by month, to the level of its operator's own load
                  (ERW table known_data_faults, eia930_ciso_demand_low_early_2019). It costs the finding about half a gigawatt and is left in
    2020          is left out: Puget Sound Energy is blank nearly all year

Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c

LINE = 359
YEARS = (2019, 2021, 2022, 2023, 2024, 2025, 2026)
# EIA's California demand over its operator's own, January to May 2019 (docs/methods/demand_growth.md); 0.9928 to 1.0003 in the months after
CISO_2019 = {1: 0.9722, 2: 0.9348, 3: 0.8746, 4: 0.9655, 5: 0.9833}


def put_right(g):
    f = pl.col("m").replace_strict(CISO_2019, default=1.0)
    fault = (pl.col("ba") == "ciso") & (pl.col("y") == 2019) & (pl.col("m") <= 5)
    return g.with_columns([pl.when(fault).then(pl.col(k) / f).otherwise(pl.col(k)).alias(k) for k in ("mw", "low", "high")])


def year(x, y):
    q = x.filter((pl.col("y") == y) & (pl.col("m") <= 11))
    assert q.height == (8040 if y % 4 == 0 else 8016), (y, q.height)
    return q


if __name__ == "__main__":
    raw = c.members()
    g = put_right(raw)
    x, published = c.country(g), c.country(raw)
    print("authorities", g["ba"].n_unique(), "last hour", x["ts_utc"].max())
    d = x.filter((pl.col("y") == 2026) & (pl.col("m") == 12) & (pl.col("share") >= 0.9))
    december = "December 2026, %d hours to %sZ in which nine tenths of the load is read: the lowest, with every gap at its least, is %.1f GW" % (d.height, d["ts_utc"].max().strftime("%Y-%m-%d %H:%M"), d["low"].min() / 1000)
    print(december)
    n = lambda q, k, line=LINE: q.filter(pl.col(k) < line * 1000).height
    rows, hundred = [], {}
    for y in YEARS:
        q = year(x, y)
        s = q.sort("mw")
        hundred[y] = s.head(100)
        rows.append([y, round(s["mw"][0] / 1000, 1), s["ts_utc"][0].strftime("%Y-%m-%d %H:%M"), round(q["low"].min() / 1000, 1), round(hundred[y]["mw"].mean() / 1000, 1), n(q, "mw"), n(q, "high"), n(q, "low"),
                     round(q["mw"].mean() / 1000, 1), round(q["mw"].max() / 1000, 1), q.filter(pl.col("share") > 0.9999).height, round(100 * q["share"].mean(), 1)])
        print(rows[-1])
    c.write("quietest_hour_of_the_year", ["The lower 48 at one moment, 1 January to 30 November of each year: the quietest hour, the hundred quietest, and the hours under %d GW" % LINE,
                                          "Source: Form EIA-930, hourly demand of every balancing authority, ERW table %s (retrieved %s)" % (c.A, c.retrieved(c.A)),
                                          "All authorities added in the same hour; when_utc is the hour's start. An authority with no reading is put in at its own mean for the hour of the day and month",
                                          "quietest_at_least puts it in at its lowest reading of the year; at_least at its highest, at_most at its lowest. California, January to May 2019, raised to its operator's own level",
                                          "2020 is left out: Puget Sound Energy is blank nearly all year", december],
            ["year", "quietest_hour_gw", "when_utc", "quietest_at_least_gw", "hundred_quietest_gw", "hours_under_359", "hours_under_359_at_least", "hours_under_359_at_most", "average_hour_gw", "highest_hour_gw", "hours_with_every_authority_read",
             "average_share_of_load_read_pct"], rows)
    a, b = rows[0], rows[-1]
    for name, i in (("quietest hour", 1), ("hundred quietest", 4), ("average hour", 8), ("highest hour", 9)):
        print("%-18s %.1f to %.1f: %+.1f GW, %.1f percent" % (name, a[i], b[i], b[i] - a[i], 100 * (b[i] / a[i] - 1)))
    p = year(published, 2019)
    print("2019 as EIA publishes it: quietest %.1f GW, hundred quietest %.1f, hours under %d: %d (%d to %d)" % (p["mw"].min() / 1000, p.sort("mw").head(100)["mw"].mean() / 1000, LINE, n(p, "mw"), n(p, "high"), n(p, "low")))
    for line in (355, 357, 358, 360, 361, 365):
        print("under %d GW: 2019 %d hours (at least %d), 2026 %d (at most %d)" % (line, n(year(x, 2019), "mw", line), n(year(x, 2019), "high", line), n(year(x, 2026), "mw", line), n(year(x, 2026), "low", line)))
    central = pl.col("ts_utc").dt.replace_time_zone("UTC").dt.convert_time_zone("America/Chicago").dt.hour()
    for y in (2019, 2026):
        q = hundred[y]
        print(y, "the hundred quietest by Central hour:", q.group_by(central.alias("h")).len().sort("h").rows(), "by month:", q.group_by("m").len().sort("m").rows(), "Saturdays and Sundays (UTC days):", q.filter(pl.col("ts_utc").dt.weekday() >= 6).height,
              "highest of them %.1f GW" % (q["mw"].max() / 1000), "least share read %.3f" % q["share"].min())
    h = pl.concat([hundred[y].select("y", pl.col("ts_utc").dt.strftime("%Y-%m-%dT%H:%MZ"), (pl.col("mw") / 1000).round(1).alias("gw")) for y in YEARS])
    c.write("hundred_quietest_hours", ["The hundred quietest hours of the lower 48, 1 January to 30 November of each year", "Source and rules: as quietest_hour_of_the_year.csv"], ["year", "hour_starting_utc", "gw"], h.rows())
