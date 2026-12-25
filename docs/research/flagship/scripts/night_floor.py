"""The night floor: what the lower 48 draws from 2 to 5 a.m. on its quietest nights, 2019 to 2026, by EIA region, and beside it Berkeley Lab's
count of what datacenters use. Writes data/night_floor_by_region.csv, data/two_counts.csv and
data/night_floor_other_rules.csv.

    night     the hours that start at 2, 3 and 4 a.m. on the region's own clock, all three usable
    quietest  the lowest tenth of the region's nights from 1 January to 30 November (California: from 1 June; common.demand says why)
    floor     the mean over those nights, regions added

One table is read: eia930_region_hourly (Form EIA-930, demand). Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c

T = "eia930_region_hourly"
# Berkeley Lab, "United States Data Center Energy Usage Report: 2025 Update", June 2026 (CC BY 4.0). TWh a year. 2024 is in its text (192), and so are
# the steps from 2023 (+14 percent), to 2025 (+22) and to 2026 (+29); 2019 to 2022 are read off its Figure 1, good to about 1 TWh.
LAB = {2019: (86.0, "Figure 1"), 2020: (102.9, "Figure 1"), 2021: (123.3, "Figure 1"), 2022: (146.2, "Figure 1"), 2023: (192 / 1.14, "text: 192 / 1.14"), 2024: (192.0, "text"),
       2025: (192 * 1.22, "text: 192 x 1.22, partly a projection"), 2026: (192 * 1.22 * 1.29, "text: 192 x 1.22 x 1.29, a projection")}


def floors(tenth=0.10, mended=True, months=None):
    d = c.demand(mended).filter(pl.col("y").is_between(2019, 2026) & pl.col("h").is_in(c.NIGHT))
    if months:
        d = d.filter(pl.col("m").is_in(months))
    n = d.group_by("ba", "y", "date").agg(mw=pl.col("value").mean(), k=pl.len()).filter(pl.col("k") == 3)
    n = n.with_columns(rank=pl.col("mw").rank("ordinal").over("ba", "y"), nights=pl.len().over("ba", "y"))
    q = n.filter(pl.col("rank") <= pl.col("nights") * tenth)
    return q.group_by("ba", "y").agg(floor_mw=pl.col("mw").mean(), nights=pl.col("nights").first(), kept=pl.len()).sort("ba", "y")


if __name__ == "__main__":
    f = floors()
    got = {(r["ba"], r["y"]): r for r in f.iter_rows(named=True)}
    rows, total = [], {}
    for y in range(2019, 2027):
        have = [b for b in c.CLOCK if (b, y) in got and got[(b, y)]["nights"] >= (120 if b == "cal" else 200)]
        for b in have:
            r = got[(b, y)]
            rows.append([y, b, c.NAME[b], round(r["floor_mw"]), r["nights"], r["kept"]])
        total[y] = (sum(got[(b, y)]["floor_mw"] for b in have) / 1000, sorted(set(c.CLOCK) - set(have)))
        print(y, "regions", len(have), "missing", total[y][1], "sum %.1f GW" % total[y][0])
    src = ["Source: Form EIA-930 hourly demand by region, ERW table %s (retrieved %s)" % (T, c.retrieved(T)),
           "2 to 5 a.m. on each region's own clock, the quietest tenth of its nights of 1 January to 30 November; a night counts when all three hours are usable (above zero and within 25 percent of the median of the four hours around)", c.CALIFORNIA]
    c.write("night_floor_by_region", ["Night floor by EIA region, MW"] + src, ["year", "region", "name", "night_floor_mw", "nights_held", "nights_kept"], rows)
    base = total[2019][0]
    cal = lambda y: got[("cal", y)]["floor_mw"] / 1000
    out = []
    for y in range(2019, 2027):
        twh, how = LAB[y]
        gw = twh * 1000 / (8784 if y % 4 == 0 else 8760)
        whole = not total[y][1]
        out.append([y, round(total[y][0], 1) if whole else "", round(total[y][0] - base, 1) if whole else "", round(total[y][0] - cal(y), 1) if whole else "", round(twh, 1), round(gw, 1), round(gw - LAB[2019][0] / 8.76, 1), how])
        print(out[-1])
    c.write("two_counts", ["The night floor of the lower 48 and Berkeley Lab's count of datacenters, 2019 to 2026"] + src + [
        "2020 is blank: the Northwest's file is broken that year, so the thirteen regions do not add up to the country",
        "Berkeley Lab: United States Data Center Energy Usage Report: 2025 Update, June 2026, CC BY 4.0, https://www.energy.gov/documents/united-states-data-center-energy-usage-report-2025-update ; cryptocurrency mining is not in it"],
        ["year", "night_floor_gw", "added_since_2019_gw", "night_floor_without_california_gw", "datacenters_twh", "datacenters_average_gw", "datacenters_added_since_2019_gw", "datacenters_read_from"], out)
    a, b = total[2026][0], total[2019][0]
    print("rise %.1f GW, %.1f percent; without California %.1f" % (a - b, 100 * (a / b - 1), (a - cal(2026)) - (b - cal(2019))))
    print("other rules, 2019 to 2026, GW")
    out = [["the rule used: the quietest tenth of nights", round(b, 1), round(a, 1), round(a - b, 1), 13]]
    for name, kw in (("the quietest 5 percent of nights", {"tenth": 0.05}), ("the quietest 20 percent of nights", {"tenth": 0.20}), ("every night", {"tenth": 1.0}), ("California as EIA publishes it", {"mended": False}),
                     ("the quietest tenth of the nights of March, April, May, October and November", {"months": [3, 4, 5, 10, 11]}), ("the quietest tenth of the nights of June to September", {"months": [6, 7, 8, 9]})):
        x = floors(**kw).pivot(on="y", index="ba", values="floor_mw").drop_nulls(["2019", "2026"])
        out.append([name, round(x["2019"].sum() / 1000, 1), round(x["2026"].sum() / 1000, 1), round((x["2026"].sum() - x["2019"].sum()) / 1000, 1), x.height])
    out.append(["without California", round(b - cal(2019), 1), round(a - cal(2026), 1), round((a - cal(2026)) - (b - cal(2019)), 1), 12])
    for r in out:
        print("  %-80s %.1f to %.1f, %+.1f, %d regions" % tuple(r))
    c.write("night_floor_other_rules", ["The night floor's rise from 2019 to 2026 under other rules, GW"] + src, ["rule", "floor_2019_gw", "floor_2026_gw", "rise_gw", "regions"], out)
