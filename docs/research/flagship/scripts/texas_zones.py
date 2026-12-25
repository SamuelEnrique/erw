"""Where inside Texas the night floor rose, by ERCOT's own weather zones, and ERCOT's own count of its large loads beside it.
Writes data/night_floor_by_texas_zone.csv and data/ercot_large_loads.csv.

The same rule as night_floor.py (2 to 5 a.m. Central, the quietest tenth of the nights of 1 January to 30 November), on ERCOT's hourly native load,
which is a second record of the same grid. Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c

T, L = "ercot_zone_load_hourly", "ercot_large_load_status"
ZONES = {"system": "All of ERCOT", "FWEST": "Far West (Permian Basin)", "NCENT": "North Central (Dallas and Fort Worth)", "COAST": "Coast (Houston)", "SCENT": "South Central (Austin and San Antonio)", "SOUTH": "South", "NORTH": "North", "WEST": "West", "EAST": "East"}

if __name__ == "__main__":
    d = c.scan(T, ["entity", "ts_utc", "value"]).filter(pl.col("ts_utc") >= pl.datetime(2018, 12, 31)).with_columns(zone=pl.col("entity").str.split(":").list.last()).select("zone", "ts_utc", "value").collect(engine="streaming")
    d = c.clock(c.usable(d, "zone"), lambda k: "America/Chicago", "zone").filter(pl.col("y").is_between(2019, 2026) & (pl.col("m") <= 11) & pl.col("h").is_in(c.NIGHT))
    n = d.group_by("zone", "y", "date").agg(mw=pl.col("value").mean(), k=pl.len()).filter(pl.col("k") == 3)
    n = n.with_columns(rank=pl.col("mw").rank("ordinal").over("zone", "y"), nights=pl.len().over("zone", "y")).filter(pl.col("rank") <= pl.col("nights") * 0.10)
    z = {(r["zone"], r["y"]): r["mw"] for r in n.group_by("zone", "y").agg(mw=pl.col("mw").mean()).iter_rows(named=True)}
    rows = [[k, name] + [round(z[(k, y)]) for y in range(2019, 2027)] + [round(z[(k, 2026)] - z[(k, 2019)])] for k, name in ZONES.items()]
    c.write("night_floor_by_texas_zone", ["The night floor of ERCOT's eight weather zones, MW", "Source: ERCOT, Hourly Load Data Archives, ERW table %s (retrieved %s)" % (T, c.retrieved(T)),
                                         "2 to 5 a.m. Central, the quietest tenth of each zone's own nights of 1 January to 30 November. Lubbock joined the North zone from the neighboring grid in 2021 and 2023, about 450 MW at night"],
            ["zone", "name"] + [str(y) for y in range(2019, 2027)] + ["change_2019_to_2026"], rows)
    for r in rows:
        print(r)
    print("sum of the eight zones' changes:", sum(r[-1] for r in rows[1:]))
    x = pl.scan_csv(c.path(L), skip_rows=c.head(L), infer_schema=False).select("variable", "ts_utc", "value", "x_document").collect().with_columns(day=pl.col("ts_utc").str.slice(0, 10), mw=pl.col("value").cast(pl.Float64))
    p = x.filter(pl.col("variable").str.ends_with("_mw")).pivot(on="variable", index=["day", "x_document"], values="mw").sort("day")
    a, o, s = "approved_to_energize_mw", "observed_nonsimultaneous_peak_mw", "observed_simultaneous_peak_mw"
    out = [[r["day"], round(r[a]), round(r[o]), round(r[s]), r["x_document"]] for r in p.iter_rows(named=True) if r[a] is not None]
    c.write("ercot_large_loads", ["ERCOT's large loads: approved to switch on, and the most it has seen them draw, MW", "Source: ERCOT, Large Load Interconnection Status Update, ERW table %s (retrieved %s); the last report with these figures is June 2026" % (L, c.retrieved(L)),
                                  "simultaneous is the highest hour of the month of all of them together; each_at_its_own_peak adds each load's own highest hour of the month"],
            ["report", "approved_to_switch_on_mw", "drawn_each_at_its_own_peak_mw", "drawn_simultaneous_peak_mw", "document"], out)
    for r in out:
        print(r[:4])
    print("approved %+d MW, drawn together %+d MW, from %s to %s; the most ever drawn together %d" % (out[-1][1] - out[0][1], out[-1][3] - out[0][3], out[0][0], out[-1][0], max(r[3] for r in out)))
