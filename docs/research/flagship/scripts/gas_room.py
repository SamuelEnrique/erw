"""How much of the gas fleet runs at three in the morning, and how much of it ran in its busiest hour of the year: the lower 48, Texas and PJM.
Writes data/gas_room.csv.

    fleet          net summer capacity in November, Form EIA-860M, counted as in gas_fleet.py. Texas is the units that name ERCOT as their balancing authority
                   and PJM those that name PJM
    3 a.m.         the average over the year to November of the hour that starts at 3 a.m. on each region's own clock. The lower 48's is gas_by_hour.csv's
    busiest hour   the hour of the year to November in which gas made most. In the lower 48 at least 12 of 13 regions must have been read, and a blank one is
                   given its median for the month and hour of the day. A region's highest hour is a reading, so one bad reading can make it: the usual rule for
                   gas hours holds here too (gas_night.py)

What a fleet has made at once is a floor under what it can make, not a measure of it: plants are out for repair, and pipelines are shared with heating.
Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c
import gas_fleet as f
import gas_night as g

PLACES = {"lower 48": (None, None), "Texas": ("tex", "ERCO"), "PJM": ("mida", "PJM")}


def fleet(year, authority=None):
    t = year * 100 + 11
    x, z = NOW.filter(pl.col("start") <= t), GONE.filter((pl.col("start") <= t) & (pl.col("end") > t))
    if authority:
        x, z = x.filter(pl.col("balancing_authority") == authority), z.filter(pl.col("balancing_authority") == authority)
    return (x["mw"].sum() + z["mw"].sum()) / 1000


def busiest(gas):
    """The busiest gas hour of each year for the whole country, a blank region at its median for that month and hour of the day."""
    d = gas.select("ts_utc", "year").unique().join(gas.select("ba").unique(), how="cross").join(gas.select("ba", "ts_utc", "value"), on=["ba", "ts_utc"], how="left")
    d = d.with_columns(usual=pl.col("value").median().over("ba", "year", pl.col("ts_utc").dt.month(), pl.col("ts_utc").dt.hour()))
    n = d.group_by("ts_utc", "year").agg(read=pl.col("value").is_not_null().sum(), gw=pl.coalesce("value", "usual").sum() / 1000).filter(pl.col("read") >= 12)
    return {r["year"]: r for r in n.sort("gw").group_by("year", maintain_order=True).last().iter_rows(named=True)}


if __name__ == "__main__":
    NOW = f.units(f.NOW, ["balancing_authority"])
    GONE = pl.concat([f.units(t, ["balancing_authority", "retirement_date"]) for t in f.GONE]).unique(subset=["key"], keep="last").filter(~pl.col("key").is_in(NOW["key"].implode()))
    GONE = GONE.with_columns(end=pl.col("retirement_date").str.slice(0, 7).str.replace("-", "").cast(pl.Int64))
    gas = c.moving(c.usable(g.load(["gas"]), "ba"), "ba")
    three = {y: float(c.read("gas_by_hour")[3]["gas_%d_gw" % y]) for y in (2021, 2026)}
    listed = {int(r["november"]): float(r["fleet_gw"]) for r in c.read("gas_fleet")}
    top, rows = busiest(gas), []
    for name, (region, authority) in PLACES.items():
        for y in range(2019, 2027):
            cap = fleet(y, authority)
            if region:
                q = gas.filter((pl.col("ba") == region) & (pl.col("year") == y))
                months = q.filter(pl.col("h") == 3).group_by("m").agg(mw=pl.col("value").mean(), k=pl.len())
                night = (months["mw"] * months["k"]).sum() / months["k"].sum() / 1000 if months.height == 12 else None
                hi = q.sort("value")[-1]
                high, when = hi["value"][0] / 1000, hi["ts_utc"][0]
            else:
                assert abs(cap - listed[y]) < 0.06, (y, cap, listed[y])
                night, high, when = three.get(y), top[y]["gw"], top[y]["ts_utc"]
            pct = lambda v: "" if v is None else round(100 * v / cap, 1)
            rows.append([name, y, round(cap, 1), "" if night is None else round(night, 1), pct(night), round(high, 1), pct(high), when.strftime("%Y-%m-%dT%HZ")])
    c.write("gas_room", ["How much of the gas-fired fleet ran at 3 a.m. on average, and in its busiest hour, years to November", "Source: Form EIA-930 hourly net generation by region and fuel, ERW table %s (retrieved %s); fleet from Form EIA-860M, ERW table %s (retrieved %s)" % (g.T, c.retrieved(g.T), f.NOW, c.retrieved(f.NOW)),
                         "California from its own operator, as in gas_by_hour.csv. The lower 48 at 3 a.m. is given for the two years gas_by_hour.csv holds"],
            ["place", "year_to_november", "fleet_gw", "at_3am_gw", "at_3am_pct_of_fleet", "busiest_hour_gw", "busiest_hour_pct_of_fleet", "busiest_hour_utc"], rows)
    for r in rows:
        print(r)
    k = {(r[0], r[1]): r for r in rows}
    for name in PLACES:
        a, b = k[(name, 2021)], k[(name, 2026)]
        print("%s since 2021: fleet %+.1f GW (%+.0f percent); 3 a.m. %+.1f (%+.0f percent); busiest hour %+.1f (%+.0f percent); between them %.0f GW in 2021 and %.0f in 2026" % (
            name, b[2] - a[2], 100 * (b[2] / a[2] - 1), b[3] - a[3], 100 * (b[3] / a[3] - 1), b[5] - a[5], 100 * (b[5] / a[5] - 1), a[5] - a[3], b[5] - b[3]))
