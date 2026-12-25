"""When power is nearly free in Texas: hours with a real-time price under USD 5 a MWh, by the hour of the day and the year.
Writes data/texas_free_power.csv, data/texas_free_power_by_hour.csv and data/texas_free_power_other_rules.csv.

    price     ERCOT's hub average (HB_HUBAVG), real time, the mean of the hour's quarter-hours (all four, or three of four)
    year      1 January to 30 November of 2015 to 2026, the longest stretch the prices hold for all twelve
    night     the hours that start at midnight to 4 a.m., Central time (five hours)
    day       the hours that start at 9 a.m. to 3 p.m., Central time (seven hours)

Beside the price stand ERCOT's own wind and load in the same night hours. Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c

T = "ercot_all_hub_prices_history"
NIGHT, DAY = [0, 1, 2, 3, 4], [9, 10, 11, 12, 13, 14, 15]


def prices(node="HB_HUBAVG"):
    """hour (UTC), price, and the Central clock: y, m, h. Real time only."""
    x = pl.scan_csv(c.path(T), skip_rows=c.head(T), infer_schema=False).filter((pl.col("node") == node) & pl.col("variable").str.starts_with("spp_") & (pl.col("variable") != "spp_dam"))
    x = x.select("variable", "ts_utc", "value").with_columns(pl.col("ts_utc").str.slice(0, 19).str.to_datetime("%Y-%m-%dT%H:%M:%S"), pl.col("value").cast(pl.Float64, strict=False)).collect(engine="streaming")
    assert x["variable"].n_unique() == 1, x["variable"].unique().to_list()
    x = x.drop_nulls().unique(subset=["ts_utc"], keep="last").with_columns(hour=pl.col("ts_utc").dt.truncate("1h"))
    h = x.group_by("hour").agg(price=pl.col("value").mean(), k=pl.len()).filter(pl.col("k") >= 3)
    loc = pl.col("hour").dt.replace_time_zone("UTC").dt.convert_time_zone("America/Chicago").dt.replace_time_zone(None)
    h = h.with_columns(loc=loc).with_columns(y=pl.col("loc").dt.year(), m=pl.col("loc").dt.month(), h=pl.col("loc").dt.hour(), date=pl.col("loc").dt.date())
    return h.filter(pl.col("y").is_between(2015, 2026) & (pl.col("m") <= 11))


def under(h, clock, line=5):
    t = h.filter(pl.col("h").is_in(clock)).group_by("y").agg(held=pl.len(), low=(pl.col("price") < line).sum())
    return {r["y"]: (r["low"], r["held"]) for r in t.iter_rows(named=True)}


if __name__ == "__main__":
    h = prices()
    src = "Source: ERCOT, historical real-time load zone and hub prices (NP6-785-ER), ERW table %s (retrieved %s)" % (T, c.retrieved(T))
    a, b, w = under(h, NIGHT), under(h, DAY), under(h, list(range(24)))
    rows = [[y, a[y][0], a[y][1], b[y][0], b[y][1], w[y][0], w[y][1]] for y in sorted(a)]
    print("hours under USD 5, 1 January to 30 November: year, midnight to 5 a.m., 9 a.m. to 4 p.m., whole day")
    for r in rows:
        print("  %d  %4d of %d   %4d of %d   %4d of %d" % tuple(r))
    c.write("texas_free_power", ["Hours with an ERCOT hub average price under USD 5 a MWh, real time, 1 January to 30 November of each year", src, "Night: the hours that start at midnight to 4 a.m., Central time. Day: the hours that start at 9 a.m. to 3 p.m."],
            ["year", "night_hours_under_5", "night_hours_held", "day_hours_under_5", "day_hours_held", "all_hours_under_5", "all_hours_held"], rows)
    g = {(r["y"], r["h"]): r["n"] for r in h.filter(pl.col("price") < 5).group_by("y", "h").agg(n=pl.len()).iter_rows(named=True)}
    six = range(2015, 2021)
    rows = [[k, round(sum(g.get((y, k), 0) for y in six) / 6, 1), g.get((2024, k), 0), g.get((2025, k), 0), g.get((2026, k), 0)] for k in range(24)]
    c.write("texas_free_power_by_hour", ["Hours a year with an ERCOT hub average price under USD 5 a MWh, by the hour of the day they start in, Central time, 1 January to 30 November", src], ["hour", "mean_of_2015_to_2020", "2024", "2025", "2026"], rows)
    for r in rows:
        print("  %02d  %5.1f  %3d %3d %3d" % tuple(r))
    out = []
    for name, line, node in (("under 0", 0, None), ("under 5", 5, None), ("under 10", 10, None), ("under 15", 15, None), ("under 20", 20, None), ("North hub, under 5", 5, "HB_NORTH"), ("Houston hub, under 5", 5, "HB_HOUSTON"), ("South hub, under 5", 5, "HB_SOUTH"), ("West hub, under 5", 5, "HB_WEST")):
        z = prices(node) if node else h
        p, q = under(z, NIGHT, line), under(z, DAY, line)
        out.append([name] + [p[y][0] for y in range(2015, 2027)] + [q[y][0] for y in range(2015, 2027)])
        print("  %-22s night" % name, out[-1][1:13], "day", out[-1][13:])
    c.write("texas_free_power_other_rules", ["The same count under other prices and at ERCOT's four hubs: night and day hours of 1 January to 30 November", src], ["rule"] + ["night_%d" % y for y in range(2015, 2027)] + ["day_%d" % y for y in range(2015, 2027)], out)
    # the longest run back: when was the last night hour under USD 5, and how many in the last twelve months held
    n = h.filter(pl.col("h").is_in(NIGHT) & (pl.col("price") < 5)).sort("loc")
    print("night hours under 5 in 2025 by month:", n.filter(pl.col("y") == 2025).group_by("m").len().sort("m").rows(), "in 2026:", [str(t) for t in n.filter(pl.col("y") == 2026)["loc"].to_list()])
    med = h.filter(pl.col("h").is_in(NIGHT)).group_by("y").agg(pl.col("price").median().round(1)).sort("y")
    print("median night price:", med.rows())
