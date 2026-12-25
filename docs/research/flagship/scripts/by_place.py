"""Where the quietest hours rose. The hundred quietest hours of the lower 48 in each year (data/hundred_quietest_hours.csv, by one_moment.py), and what each
place drew in those same hours. Writes data/quietest_hours_by_place.csv, data/quietest_hours_by_region.csv, data/quietest_hours_by_pjm_zone.csv and
data/quietest_hours_by_texas_zone.csv.

Every place is read at the same moments, so the places add up to the country. Texas is ERCOT, the operator of its grid; Dominion and AEP are zones of PJM,
from EIA-930's demand by subregion; everywhere else is the country less the three. A zone is the mean of the hours it was read in, and the least number of
them is printed. PJM's zones add up to 96.5 percent of what EIA gives for PJM in every year, so 3.5 percent of PJM sits in everywhere else.
The Texas zones are ERCOT's own record of the same grid. Energy Research Warehouse (ERW), chain 1004."""

import datetime as dt

import polars as pl

import common as c
import one_moment as om
import places as p

YEARS = [2019, 2021, 2022, 2023, 2024, 2025, 2026]
TX = "ercot_zone_load_hourly"

if __name__ == "__main__":
    q = c.read("hundred_quietest_hours")
    h = pl.DataFrame({"y": [int(r["year"]) for r in q], "ts_utc": [dt.datetime.strptime(r["hour_starting_utc"], "%Y-%m-%dT%H:%MZ") for r in q]})
    assert h.group_by("y").len()["len"].to_list() == [100] * 7
    g = om.put_right(c.members()).join(h.select("ts_utc"), on="ts_utc")
    us = {r["y"]: r["mw"] for r in g.group_by("y", "ts_utc").agg(pl.col("mw").sum()).group_by("y").agg(pl.col("mw").mean()).iter_rows(named=True)}
    one = {(r["ba"], r["y"]): r["mw"] for r in g.group_by("ba", "y").agg(pl.col("mw").mean()).iter_rows(named=True)}
    z = p.zone_hours().select("zone", "ts_utc", "value")
    z = pl.concat([c.moving(z.filter(pl.col("zone") != "RECO"), "zone").select("zone", "ts_utc", "value"), z.filter(pl.col("zone") == "RECO")])      # Rockland, 0.1 GW, is a placeholder in most hours to 2022 and is taken as it stands
    z = z.join(h, on="ts_utc").group_by("zone", "y").agg(mw=pl.col("value").mean(), n=pl.len())
    zone = {(r["zone"], r["y"]): r["mw"] for r in z.iter_rows(named=True)}
    print("fewest hours of the hundred a PJM zone was read in:", z.sort("n").head(3).rows())
    others = {y: sum(zone[(k, y)] for k in p.ZONES if k not in ("DOM", "AEP")) for y in YEARS}
    rows = []
    for y in YEARS:
        three = [one[("erco", y)], zone[("DOM", y)], zone[("AEP", y)]]
        rows.append([y] + [round(v) for v in three + [us[y] - sum(three), us[y], others[y], one[("nyis", y)], one[("isne", y)]]])
        print(rows[-1])
    src = ["Source: Form EIA-930 hourly demand, ERW tables %s (retrieved %s) and eia930_subba_demand_hourly with its yearly parts (retrieved %s)" % (c.A, c.retrieved(c.A), c.retrieved("eia930_subba_demand_hourly")),
           "Mean of the hundred hours of 1 January to 30 November in which the lower 48 as a whole drew least; every place is read in the same hours"]
    c.write("quietest_hours_by_place", ["What each place drew in the country's hundred quietest hours, MW"] + src + ["everywhere_else is the lower 48 less the first three. The last three columns are part of everywhere else and are not to be added to it"],
            ["year", "texas_mw", "dominion_mw", "aep_mw", "everywhere_else_mw", "lower_48_mw", "other_18_pjm_zones_mw", "new_york_mw", "new_england_mw"], rows)
    a, b = rows[0], rows[-1]
    d = [(v - u) / 1000 for u, v in zip(a[1:], b[1:])]
    print("rise in GW:", [round(v, 1) for v in d], "| three places %.1f of %.1f = %.0f percent, on %.1f percent of 2019's" % (sum(d[:3]), d[4], 100 * sum(d[:3]) / d[4], 100 * sum(a[1:4]) / a[5]))
    s0, s1 = sum(a[6:9]), sum(b[6:9])
    print("New York, New England and PJM's other eighteen: %.1f to %.1f GW, %+.1f (%.1f percent); %.1f percent of the base, %.1f percent of the rise" % (s0 / 1000, s1 / 1000, (s1 - s0) / 1000, 100 * (s1 / s0 - 1), 100 * s0 / a[5], 100 * (s1 - s0) / 1000 / d[4]))
    # every region, with PJM in three parts: Dominion, AEP and what is left of EIA's Mid-Atlantic region
    reg = {(r["region"], r["y"]): r["mw"] for r in g.group_by("region", "y", "ts_utc").agg(pl.col("mw").sum()).group_by("region", "y").agg(pl.col("mw").mean()).iter_rows(named=True)}
    # the Southeast and Florida stand together: in the middle of July 2022 about a gigawatt moves from Southern's meter (soco) to Florida Power and Light's (fpl)
    names = [(c.NAME[k], {y: reg[(k, y)] for y in YEARS}) for k in c.CLOCK if k not in ("mida", "se", "fla")]
    names += [("Southeast and Florida", {y: reg[("se", y)] + reg[("fla", y)] for y in YEARS})]
    names += [("Dominion's zone of PJM", {y: zone[("DOM", y)] for y in YEARS}), ("AEP's zone of PJM", {y: zone[("AEP", y)] for y in YEARS}), ("The rest of PJM", {y: reg[("mida", y)] - zone[("DOM", y)] - zone[("AEP", y)] for y in YEARS})]
    out = sorted([[n] + [round(v[y]) for y in YEARS] + [round(v[2026] - v[2019]), round(100 * (v[2026] / v[2019] - 1), 1)] for n, v in names], key=lambda r: -r[-2])
    out.append(["The lower 48"] + [round(us[y]) for y in YEARS] + [round(us[2026] - us[2019]), round(100 * (us[2026] / us[2019] - 1), 1)])
    c.write("quietest_hours_by_region", ["What every region of the lower 48 drew in the country's hundred quietest hours, MW"] + src + ["EIA's regions, its Mid-Atlantic region (PJM) in three parts. The Southeast and Florida are given together: about a gigawatt of customers moved from the one's meter to the other's in July 2022"], ["region"] + [str(y) for y in YEARS] + ["change_2019_to_2026", "change_pct"], out)
    for r in out:
        print("  %-26s %7d %7d  %+6d  %+5.1f%%  %4.1f%% of the rise" % (r[0], r[1], r[7], r[8], r[9], 100 * r[8] / out[-1][8]))
    c.write("quietest_hours_by_pjm_zone", ["What each of PJM's twenty zones drew in the country's hundred quietest hours, MW"] + src, ["zone", "name"] + [str(y) for y in YEARS] + ["change_2019_to_2026"],
            sorted([[k, n] + [round(zone[(k, y)]) for y in YEARS] + [round(zone[(k, 2026)] - zone[(k, 2019)])] for k, n in p.ZONES.items()], key=lambda r: -r[-1]))
    x = c.scan(TX, ["entity", "ts_utc", "value"]).filter(pl.col("ts_utc") >= pl.datetime(2018, 12, 31)).with_columns(zone=pl.col("entity").str.split(":").list.last()).select("zone", "ts_utc", "value").collect(engine="streaming")
    x = c.moving(c.usable(x, "zone"), "zone").join(h, on="ts_utc").group_by("zone", "y").agg(mw=pl.col("value").mean(), n=pl.len())
    t = {(r["zone"], r["y"]): r["mw"] for r in x.iter_rows(named=True)}
    print("fewest hours of the hundred a Texas zone was read in:", x.sort("n").head(3).rows())
    import texas_zones as tz
    rows = [[k, n] + [round(t[(k, y)]) for y in YEARS] + [round(t[(k, 2026)] - t[(k, 2019)])] for k, n in tz.ZONES.items()]
    c.write("quietest_hours_by_texas_zone", ["What each of ERCOT's eight weather zones drew in the country's hundred quietest hours, MW", "Source: ERCOT, Hourly Load Data Archives, ERW table %s (retrieved %s)" % (TX, c.retrieved(TX)), src[1],
                                             "Lubbock joined the North zone from the neighboring grid in 2021 and 2023"], ["zone", "name"] + [str(y) for y in YEARS] + ["change_2019_to_2026"], rows)
    for r in rows:
        print(r)
