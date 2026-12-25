"""The bottom, the middle and the top of demand, 2019 to 2026, and the months the quietest nights fall in.
Writes data/floor_average_peak.csv and data/quiet_nights_by_month.csv.

    floor    as night_floor.py: 2 to 5 a.m., the quietest tenth of each region's nights, regions added
    average  each region's mean hour of 1 January to 30 November (California from 1 June), regions added
    peak     each region's own highest hour of the same months, regions added; and the mean of its ten highest days
The three are read from the same usable hours. A single highest hour has its year's heat or cold in it. ERW, chain 1004."""

import polars as pl

import common as c
import night_floor as nf

if __name__ == "__main__":
    d = c.demand().filter(pl.col("y").is_between(2019, 2026))
    day = d.group_by("ba", "y", "date").agg(top=pl.col("value").max(), n=pl.len()).filter(pl.col("n") >= 20)
    top = day.group_by("ba", "y").agg(peak=pl.col("top").max(), ten=pl.col("top").sort(descending=True).head(10).mean())
    avg = d.group_by("ba", "y").agg(mean=pl.col("value").mean())
    t = nf.floors().join(top, on=["ba", "y"]).join(avg, on=["ba", "y"])
    s = t.group_by("y").agg(k=pl.len(), floor=pl.col("floor_mw").sum() / 1000, mean=pl.col("mean").sum() / 1000, ten=pl.col("ten").sum() / 1000, peak=pl.col("peak").sum() / 1000).sort("y")
    rows = [[r["y"]] + [round(r[k], 1) for k in ("floor", "mean", "ten", "peak")] for r in s.iter_rows(named=True) if r["y"] != 2020]
    src = ["Source: Form EIA-930 hourly demand by region, ERW table eia930_region_hourly (retrieved %s)" % c.retrieved("eia930_region_hourly"), c.CALIFORNIA]
    c.write("floor_average_peak", ["The night floor, the average hour and the highest hour of the lower 48, 1 January to 30 November, GW; each region's own, added"] + src + ["2020 is left out: the Northwest's file is broken that year"],
            ["year", "night_floor_gw", "average_hour_gw", "ten_highest_days_gw", "highest_hour_gw"], rows)
    for r in rows:
        print(r)
    a, b = rows[0], rows[-1]
    print("2019 to 2026:", " ".join("%s %+.1f GW (%+.1f%%)" % (k, q - p, 100 * (q / p - 1)) for k, p, q in zip(("floor", "average", "ten highest days", "highest hour"), a[1:], b[1:])))
    n = d.filter(pl.col("h").is_in(c.NIGHT) & (pl.col("ba") != "cal")).group_by("ba", "y", "m", "date").agg(mw=pl.col("value").mean(), k=pl.len()).filter(pl.col("k") == 3)
    n = n.with_columns(rank=pl.col("mw").rank("ordinal").over("ba", "y"), nights=pl.len().over("ba", "y")).filter(pl.col("rank") <= pl.col("nights") * 0.10)
    g = {(r["y"], r["m"]): r["len"] for r in n.group_by("y", "m").len().iter_rows(named=True)}
    rows = [[y] + [g.get((y, m), 0) for m in range(1, 12)] for y in range(2019, 2027)]
    c.write("quiet_nights_by_month", ["In which months the quietest tenth of nights fall: region-nights, twelve regions (California is read from June and left out here)"] + src, ["year"] + [str(m) for m in range(1, 12)], rows)
    for r in rows:
        mild = sum(r[i] for i in (3, 4, 5, 9, 10, 11))
        print(r, "March to May and September to November: %d of %d = %.0f%%" % (mild, sum(r[1:]), 100 * mild / sum(r[1:])))
