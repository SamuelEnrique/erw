"""Where the night floor rose: Texas, Dominion's zone, AEP's zone, the rest of PJM's zones, everywhere else. Writes data/night_floor_by_place.csv
and data/night_floor_by_pjm_zone.csv.

The same rule as night_floor.py (2 to 5 a.m., the quietest tenth of the nights of 1 January to 30 November, three usable hours). Texas is EIA's
region of that name, the grid ERCOT runs. The zones are PJM's, from EIA-930's demand by subregion. Everywhere else is the thirteen regions' total
less Texas, Dominion and AEP. Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c
import night_floor as nf

T = ["eia930_subba_demand_hourly_%d" % y for y in range(2019, 2027)] + ["eia930_subba_demand_hourly"]
ZONES = {"DOM": "Dominion", "AEP": "AEP", "ATSI": "FirstEnergy Ohio (ATSI)", "CE": "ComEd", "PL": "PPL", "AP": "Allegheny Power", "JC": "Jersey Central", "PS": "PSE&G", "ME": "Met-Ed", "DAY": "Dayton",
         "EKPC": "East Kentucky", "BC": "BGE", "PN": "Penelec", "DPL": "Delmarva", "RECO": "Rockland", "PEP": "Pepco", "DUQ": "Duquesne", "PE": "PECO", "DEOK": "Duke Ohio and Kentucky", "AE": "Atlantic City"}


def zone_hours():
    x = []
    for t in T:
        d = pl.scan_csv(c.path(t), skip_rows=c.head(t), infer_schema=False).select("entity", "ts_utc", "value").filter(pl.col("entity").str.starts_with("eia930_subba:PJM:"))
        x.append(d.with_columns(pl.col("ts_utc").str.slice(0, 19).str.to_datetime("%Y-%m-%dT%H:%M:%S"), pl.col("value").cast(pl.Float64, strict=False), zone=pl.col("entity").str.split(":").list.last()).select("zone", "ts_utc", "value").collect(engine="streaming"))
    d = pl.concat(x).filter(pl.col("value").is_not_null()).unique(subset=["zone", "ts_utc"], keep="first")
    return c.clock(c.usable(d, "zone"), lambda k: "America/New_York", "zone")


def floors(d, tenth=0.10):
    d = d.filter(pl.col("y").is_between(2019, 2026) & (pl.col("m") <= 11) & pl.col("h").is_in(c.NIGHT))
    n = d.group_by("zone", "y", "date").agg(mw=pl.col("value").mean(), k=pl.len()).filter(pl.col("k") == 3)
    n = n.with_columns(rank=pl.col("mw").rank("ordinal").over("zone", "y"), nights=pl.len().over("zone", "y")).filter(pl.col("rank") <= pl.col("nights") * tenth)
    return {(r["zone"], r["y"]): r["mw"] for r in n.group_by("zone", "y").agg(mw=pl.col("mw").mean()).iter_rows(named=True)}


if __name__ == "__main__":
    d = zone_hours()
    z = floors(d)
    f = {(r["ba"], r["y"]): r["floor_mw"] for r in nf.floors().iter_rows(named=True)}
    # do the twenty zones add up to PJM? hour by hour at night, against EIA's Mid-Atlantic region
    s = d.filter(pl.col("h").is_in(c.NIGHT)).group_by("ts_utc", "y").agg(zones=pl.col("value").sum(), k=pl.len()).filter(pl.col("k") == 20)
    r = c.scan("eia930_region_hourly", ["ba", "variable", "ts_utc", "value"]).filter((pl.col("variable") == "demand_mw") & (pl.col("ba") == "mida")).select("ts_utc", "value").collect(engine="streaming")
    j = s.join(r, on="ts_utc").group_by("y").agg(zones=pl.col("zones").mean(), region=pl.col("value").mean(), hours=pl.len()).sort("y")
    print("PJM's twenty zones against EIA's Mid-Atlantic region, 2 to 5 a.m., every night, MW")
    for q in j.iter_rows(named=True):
        print("  %d zones %.0f region %.0f: %.3f (%d hours)" % (q["y"], q["zones"], q["region"], q["region"] / q["zones"], q["hours"]))
    src = ["Source: Form EIA-930 hourly demand, ERW tables eia930_region_hourly (retrieved %s) and eia930_subba_demand_hourly with its yearly parts (retrieved %s)" % (c.retrieved("eia930_region_hourly"), c.retrieved("eia930_subba_demand_hourly")),
           "2 to 5 a.m., the quietest tenth of each place's own nights of 1 January to 30 November, three usable hours a night", c.CALIFORNIA]
    rows = []
    for y in range(2019, 2027):
        if ("nw", y) not in f or y == 2020:
            rows.append([y] + [round(v) for v in (f[("tex", y)], z[("DOM", y)], z[("AEP", y)])] + ["", "", sum(round(z[(k, y)]) for k in ZONES if k not in ("DOM", "AEP"))])
            continue
        us = sum(f[(b, y)] for b in c.CLOCK)
        three = f[("tex", y)] + z[("DOM", y)] + z[("AEP", y)]
        rows.append([y, round(f[("tex", y)]), round(z[("DOM", y)]), round(z[("AEP", y)]), round(us - three), round(us), sum(round(z[(k, y)]) for k in ZONES if k not in ("DOM", "AEP"))])
    c.write("night_floor_by_place", ["The night floor by place, MW"] + src + ["2020 has no total: the Northwest's file is broken that year. The last column is part of everywhere else and is not to be added to it"],
            ["year", "texas_mw", "dominion_mw", "aep_mw", "everywhere_else_mw", "lower_48_mw", "other_18_pjm_zones_mw"], rows)
    for r in rows:
        print(r)
    a, b = rows[0], rows[-1]
    print("rise:", [round((q - p) / 1000, 1) for p, q in zip(a[1:], b[1:])], "| three places: %.1f of %.1f GW (%.0f%%), %.1f%% of 2019's floor" % (
        sum(b[i] - a[i] for i in (1, 2, 3)) / 1000, (b[5] - a[5]) / 1000, 100 * sum(b[i] - a[i] for i in (1, 2, 3)) / (b[5] - a[5]), 100 * sum(a[1:4]) / a[5]))
    c.write("night_floor_by_pjm_zone", ["The night floor of PJM's twenty zones, MW"] + src, ["zone", "name"] + [str(y) for y in range(2019, 2027)] + ["change_2019_to_2026"],
            sorted([[k, n] + [round(z[(k, y)]) for y in range(2019, 2027)] + [round(z[(k, 2026)] - z[(k, 2019)])] for k, n in ZONES.items()], key=lambda q: -q[-1]))
