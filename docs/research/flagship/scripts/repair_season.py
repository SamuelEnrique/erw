"""Are the quietest hours the repair season? US reactors switched off, or running below full power, on the days of the country's hundred quietest hours,
against July and August. Writes data/repair_season.csv.

EIA's daily count of nuclear capacity that is out, whatever the reason; a refuelling is the usual one. The hours are those of
data/hundred_quietest_hours.csv, each read on its UTC day. Reactors stand here for the rest of the fleet: no public count covers every plant.
Energy Research Warehouse (ERW), chain 1004."""

import datetime as dt

import polars as pl

import common as c

T = "eia_nuclear_outages_daily"

if __name__ == "__main__":
    n = pl.scan_csv(c.path(T), skip_rows=c.head(T), infer_schema=False).select("variable", "ts_utc", "value").collect().with_columns(day=pl.col("ts_utc").str.slice(0, 10).str.to_date(), gw=pl.col("value").cast(pl.Float64, strict=False) / 1000).drop_nulls()
    out, cap = (n.filter(pl.col("variable") == v).select("day", "gw") for v in ("outage", "capacity"))
    hours = {}
    for r in c.read("hundred_quietest_hours"):
        hours.setdefault(int(r["year"]), []).append(dt.datetime.strptime(r["hour_starting_utc"], "%Y-%m-%dT%H:%MZ").date())
    rows = []
    for y, d in hours.items():
        at = pl.DataFrame({"day": d}).join(out, on="day", how="left")["gw"]
        assert at.null_count() == 0 and len(d) == 100, y
        summer = out.filter((pl.col("day").dt.year() == y) & pl.col("day").dt.month().is_in([7, 8]))["gw"]
        fleet = cap.filter(pl.col("day").is_between(dt.date(y, 1, 1), dt.date(y, 11, 30)))["gw"].mean()
        mild = sum(q.month in (3, 4, 5, 9, 10, 11) for q in d)
        rows.append([y, round(at.mean(), 1), round(summer.mean(), 1), round(fleet, 1), mild])
        print(rows[-1])
    c.write("repair_season", ["US nuclear capacity out of service, GW: at the country's hundred quietest hours, and in July and August", "Source: EIA, daily nuclear outages, ERW table %s (retrieved %s)" % (T, c.retrieved(T)),
                              "The hundred quietest hours are those of hundred_quietest_hours.csv. The last column counts how many of them fell in March to May or September to November"],
            ["year", "out_at_the_hundred_quietest_hours_gw", "out_in_july_and_august_gw", "fleet_gw", "of_the_hundred_in_spring_or_autumn"], rows)
