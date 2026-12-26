"""What stood behind the Texas nights: load, wind and the price between midnight and 5 a.m., and which hour of the day is the cheapest, by year.
Writes data/texas_why.csv.

    price     as in texas_free_power.py: ERCOT's hub average, real time, by the hour
    load      ERCOT's own hourly load, all zones
    wind      wind power in Texas by the hour, Form EIA-930; the hourly file starts in the summer of 2018, so the years before 2019 are blank
    solar     the same, 9 a.m. to 4 p.m.
    year      1 January to 30 November; the averages are over the hours that hold every figure

Energy Research Warehouse (ERW), chain 1004."""

import polars as pl

import common as c
import texas_free_power as t

LOAD, FUEL = "ercot_zone_load_hourly", "eia930_region_fuel_hourly"


def load():
    d = c.scan(LOAD, ["entity", "ts_utc", "value"]).filter(pl.col("entity") == "ercot:system").select("ts_utc", load="value").collect(engine="streaming")
    return d.unique("ts_utc")


def fuel(name):
    d = c.scan(FUEL, ["ba", "variable", "ts_utc", "value"]).filter((pl.col("ba") == "tex") & (pl.col("variable") == "net_generation_%s_mw" % name)).select("ts_utc", pl.col("value").alias(name)).collect(engine="streaming")
    return d.drop_nulls().unique("ts_utc")


if __name__ == "__main__":
    h = t.prices().rename({"hour": "ts_utc"}).join(load(), on="ts_utc", how="left").join(fuel("wind"), on="ts_utc", how="left").join(fuel("solar"), on="ts_utc", how="left")
    rows = []
    for y in range(2015, 2027):
        q = h.filter(pl.col("y") == y)
        n = q.filter(pl.col("h").is_in(t.NIGHT))
        w = n.drop_nulls(["load", "wind"])
        d = q.filter(pl.col("h").is_in(t.DAY)).drop_nulls(["solar"])
        med = q.group_by("h").agg(p=pl.col("price").median()).sort("p")
        spring = n.filter(pl.col("m").is_in([2, 3, 4]) & (pl.col("price") < 5)).height
        held = y >= 2019
        rows.append([y, round(n["price"].median(), 1), round(q["price"].median(), 1), med["h"][0], round(med["p"][0], 1), med["h"][-1], round(med["p"][-1], 1), spring, round(n["load"].mean() / 1000, 1)] + (
            [round(w["wind"].mean() / 1000, 1), round((w["load"] - w["wind"]).mean() / 1000, 1), round(d["solar"].mean() / 1000, 1), w.height] if held else ["", "", "", ""]))
        print(rows[-1])
    c.write("texas_why", ["The Texas night by year: price, load and wind between midnight and 5 a.m., Central time, 1 January to 30 November",
                          "Source: ERCOT, historical real-time hub prices, ERW table %s (retrieved %s); ERCOT, Hourly Load Data Archives, ERW table %s (retrieved %s); Form EIA-930, generation by fuel, ERW table %s (retrieved %s)" % (
                              t.T, c.retrieved(t.T), LOAD, c.retrieved(LOAD), FUEL, c.retrieved(FUEL)),
                          "cheapest_hour is the hour of the day, named by its start, with the lowest median price of the year, and dearest_hour the one with the highest. EIA's hourly wind and solar start in 2018, so earlier years are blank"],
            ["year", "median_night_price_usd", "median_price_usd", "cheapest_hour", "its_median_price_usd", "dearest_hour", "dearest_median_price_usd", "night_hours_under_5_february_to_april", "night_load_gw", "night_wind_gw", "night_load_less_wind_gw", "day_solar_gw", "night_hours_matched"], rows)
    # the twelve months before the market redesign of 5 December 2025
    k = t.prices()
    b = k.filter(pl.col("h").is_in(t.NIGHT) & (pl.col("price") < 5) & (pl.col("loc") >= pl.datetime(2024, 12, 5)) & (pl.col("loc") < pl.datetime(2025, 12, 5)))
    print("night hours under 5 from 5 December 2024 to 30 November 2025 (Decembers are not in the count):", b.height)
