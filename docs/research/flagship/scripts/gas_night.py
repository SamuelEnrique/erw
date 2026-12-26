"""Who runs at night: gas-fired output of the lower 48 from 2 to 5 a.m. against 11 a.m. to 2 p.m., day by day, and the growth in every fuel's
output by hour of the day. Writes data/gas_night_days.csv, data/gas_by_hour.csv and data/night_growth_by_fuel.csv.

    year      1 December to 30 November, named by the year it ends in
    regions   EIA-930's regions outside California, and California ISO's own supply by fuel in California's place, because EIA's file for it
              breaks on 16 December 2025 and sits an hour late from November 2023 to December 2025 (ERW table known_data_faults)
    a day     counts when at least 11 of the 13 hold all their hours in both windows; the same regions stand on both sides

In the count of days a region's gas hour is used when it is above zero and within 25 percent of the median of the four hours around it. The growth by
fuel and hour takes every fuel as reported. An hour in which a region's gas reading stands still, one value for six hours or more, is left out for every fuel. Energy Research Warehouse (ERW), chain 1004."""

import sys

import polars as pl

import common as c

T = "eia930_region_fuel_hourly"
CA = ["caiso_fuel_supply_history", "caiso_fuel_supply"]
FUELS = {"net_generation_natural_gas_mw": "gas", "net_generation_coal_mw": "coal", "net_generation_nuclear_mw": "nuclear", "net_generation_wind_mw": "wind", "net_generation_solar_mw": "solar",
         "net_generation_hydro_mw": "hydro", "net_generation_oil_mw": "oil", "net_generation_other_mw": "other"}
CAISO = {"natural_gas_mw": "gas", "coal_mw": "coal", "nuclear_mw": "nuclear", "wind_mw": "wind", "solar_mw": "solar", "large_hydro_mw": "hydro", "small_hydro_mw": "hydro",
         "geothermal_mw": "other", "biomass_mw": "other", "biogas_mw": "other", "other_mw": "other"}


def load(fuels=None):
    """ba, ts_utc, fuel, value with the local clock, California from its own operator."""
    want = [k for k, v in FUELS.items() if not fuels or v in fuels]
    d = c.scan(T, ["ba", "variable", "ts_utc", "value"]).filter(pl.col("variable").is_in(want) & (pl.col("ba") != "cal") & (pl.col("ts_utc") >= pl.datetime(2018, 11, 30))).collect(engine="streaming")
    d = d.filter(pl.col("ba").is_in(list(c.CLOCK))).with_columns(fuel=pl.col("variable").replace_strict(FUELS, default=None)).select("ba", "ts_utc", "fuel", "value")
    want = [k for k, v in CAISO.items() if not fuels or v in fuels]
    k = pl.concat([c.scan(t, ["variable", "ts_utc", "value"]).filter(pl.col("variable").is_in(want) & (pl.col("ts_utc") >= pl.datetime(2018, 11, 30))).collect() for t in CA])
    k = k.unique(subset=["variable", "ts_utc"], keep="last").with_columns(fuel=pl.col("variable").replace_strict(CAISO, default=None)).group_by("ts_utc", "fuel").agg(value=pl.col("value").sum()).with_columns(ba=pl.lit("cal"))
    d = pl.concat([d, k.select("ba", "ts_utc", "fuel", "value")]).filter(pl.col("value").is_not_null()).unique(subset=["ba", "ts_utc", "fuel"], keep="first")
    d = c.clock(d, c.CLOCK.get, "ba").with_columns(year=pl.when(pl.col("m") == 12).then(pl.col("y") + 1).otherwise(pl.col("y")))
    return d.filter(pl.col("year").is_between(2019, 2026) & (pl.col("loc") < pl.datetime(2026, 12, 1)))


NOON = [11, 12, 13]      # three hours, as many as the night has


def days(gas, drop=(), night=None, midday=None, least=11, margin=1.0):
    """One row a day: gas at night and at midday, GW, over the regions that hold both."""
    night, midday = night or c.NIGHT, midday or NOON
    a = gas.filter(~pl.col("ba").is_in(list(drop))).group_by("ba", "year", "date").agg(
        n=pl.col("value").filter(pl.col("h").is_in(night)).mean(), kn=pl.col("h").is_in(night).sum(), d=pl.col("value").filter(pl.col("h").is_in(midday)).mean(), kd=pl.col("h").is_in(midday).sum())
    a = a.filter((pl.col("kn") == len(night)) & (pl.col("kd") == len(midday)))
    s = a.group_by("year", "date").agg(night_gw=pl.col("n").sum() / 1000, midday_gw=pl.col("d").sum() / 1000, regions=pl.len()).filter(pl.col("regions") >= least - len(drop))
    return s.with_columns(over=pl.col("night_gw") > margin * pl.col("midday_gw")).sort("date")


def count(s):
    t = s.group_by("year").agg(days=pl.len(), over=pl.col("over").sum(), night=pl.col("night_gw").mean(), midday=pl.col("midday_gw").mean()).sort("year")
    return {r["year"]: r for r in t.iter_rows(named=True)}


if __name__ == "__main__":
    everything = load()
    gas = c.usable(everything.filter(pl.col("fuel") == "gas"), "ba")
    moving = c.moving(gas, "ba")
    still = gas.join(moving.select("ba", "ts_utc"), on=["ba", "ts_utc"], how="anti").select("ba", "ts_utc", "year")
    print("region-hours in which gas stands still for six hours or more, left out for every fuel: %d of %d" % (still.height, gas.height), still.group_by("ba", "year").len().sort("len", descending=True).head(6).rows())
    gas, everything = moving, everything.join(still.select("ba", "ts_utc"), on=["ba", "ts_utc"], how="anti")
    s = days(gas)
    n, five = count(s), count(days(gas, margin=1.05))
    print("days when gas made more from 2 to 5 a.m. than from 11 a.m. to 2 p.m.")
    for y, r in n.items():
        print("  %d: %d of %d days; average night %.1f GW, midday %.1f GW" % (y, r["over"], r["days"], r["night"], r["midday"]))
    ca = "California: California ISO, supply by fuel source, ERW tables caiso_fuel_supply_history and caiso_fuel_supply (retrieved %s)" % c.retrieved("caiso_fuel_supply")
    src = ["Source: Form EIA-930 hourly net generation by region and fuel, ERW table %s (retrieved %s)" % (T, c.retrieved(T)), ca, "Years run from 1 December to 30 November; hours are each region's own clock hours, named by their start"]
    c.write("gas_night_days", ["Days a year when gas-fired power plants of the lower 48 made more power from 2 to 5 a.m. than from 11 a.m. to 2 p.m."] + src + ["A day counts when at least 11 of 13 regions hold every hour of both windows; the same regions stand on both sides"],
            ["year_to_november", "days_night_above_midday", "days_night_5_percent_above", "days_held", "night_average_gw", "midday_average_gw"],
            [[y, r["over"], five[y]["over"], r["days"], round(r["night"], 1), round(r["midday"], 1)] for y, r in n.items()])
    by_month = s.with_columns(m=pl.col("date").dt.month()).group_by("year", "m").agg(over=pl.col("over").sum(), k=pl.len())
    for y in (2021, 2026):
        x = {r["m"]: (r["over"], r["k"]) for r in by_month.filter(pl.col("year") == y).iter_rows(named=True)}
        print("  by month, year to November %d:" % y, " ".join("%d:%d/%d" % (m, *x.get(m, (0, 0))) for m in (12, *range(1, 12))))
    print("the same count under other rules, 2019 to 2026")
    for name, kw in (("without California", {"drop": ("cal",)}), ("without Texas", {"drop": ("tex",)}), ("without California and Texas", {"drop": ("cal", "tex")}), ("without Florida, New York", {"drop": ("fla", "ny")}),
                     ("night at least 5 percent above", {"margin": 1.05}), ("against 10 a.m. to 2 p.m., an hour more", {"midday": c.MIDDAY}), ("3 a.m. against noon", {"night": [3], "midday": [12]}), ("1 to 5 a.m. against 9 a.m. to 3 p.m.", {"night": [1, 2, 3, 4], "midday": [9, 10, 11, 12, 13, 14]}),
                     ("all 13 regions", {"least": 13})):
        q = count(days(gas, **kw))
        print("  %-40s" % name, " ".join("%d/%d" % (q[y]["over"], q[y]["days"]) if y in q else "-" for y in range(2019, 2027)))
    # gas plus what is booked as other: Florida and New York moved plants from one to the other
    both = everything.filter(pl.col("fuel").is_in(["gas", "other"])).group_by("ba", "ts_utc", "date", "y", "m", "h", "year").agg(value=pl.col("value").sum())
    q = count(days(both))
    print("  %-40s" % "gas and 'other' together", " ".join("%d/%d" % (q[y]["over"], q[y]["days"]) for y in range(2019, 2027)))
    # growth by fuel and hour, December to November 2021 against 2026: month by month, each region on the months both years hold
    def table(a, b, regions=None):
        x = everything.filter(pl.col("year").is_in([a, b]))
        if regions:
            x = x.filter(pl.col("ba").is_in(regions))
        g = x.group_by("ba", "year", "m", "h", "fuel").agg(mw=pl.col("value").mean(), k=pl.len()).filter(pl.col("k") >= 14)
        ok = g.filter(pl.col("fuel") == "gas").group_by("ba", "m", "h").agg(y=pl.col("year").n_unique()).filter(pl.col("y") == 2).group_by("ba", "m").agg(hh=pl.len()).filter(pl.col("hh") == 24).select("ba", "m")
        g = g.join(ok, on=["ba", "m"]).with_columns(w=pl.date(2025, pl.col("m"), 1).dt.month_end().dt.day())
        full = ok.with_columns(w=pl.date(2025, pl.col("m"), 1).dt.month_end().dt.day()).group_by("ba").agg(ww=pl.col("w").sum(), months=pl.len())
        r = g.group_by("ba", "year", "h", "fuel").agg(s=(pl.col("mw") * pl.col("w")).sum()).join(full, on="ba").with_columns(gw=pl.col("s") / pl.col("ww") / 1000)
        return r.group_by("year", "h", "fuel").agg(gw=pl.col("gw").sum()), full
    t, full = table(2021, 2026)
    print("months held by region:", {r["ba"]: r["months"] for r in full.sort("ba").iter_rows(named=True)})
    order = ["gas", "coal", "nuclear", "wind", "solar", "hydro", "oil", "other"]
    p = {(r["year"], r["h"], r["fuel"]): r["gw"] for r in t.iter_rows(named=True)}
    rows = [[h] + [round(p.get((2026, h, f), 0) - p.get((2021, h, f), 0), 2) for f in order] for h in range(24)]
    c.write("night_growth_by_fuel", ["Change in the lower 48's power generation by hour of the day and fuel, year to November 2021 against year to November 2026, GW"] + src + [
        "Each region counts on the months both years hold; Florida and New York moved plants from other to gas about January 2024, so gas and other are best read together"], ["hour"] + [f + "_gw" for f in order], rows)
    rows = [[h, round(p[(2021, h, "gas")], 1), round(p[(2026, h, "gas")], 1), round(p[(2021, h, "gas")] + p[(2021, h, "other")], 1), round(p[(2026, h, "gas")] + p[(2026, h, "other")], 1)] for h in range(24)]
    c.write("gas_by_hour", ["Gas-fired generation of the lower 48 by hour of the day, year to November 2021 and year to November 2026, GW"] + src, ["hour", "gas_2021_gw", "gas_2026_gw", "gas_and_other_2021_gw", "gas_and_other_2026_gw"], rows)
    for name, hrs in (("2 to 5 a.m.", c.NIGHT), ("11 a.m. to 2 p.m.", NOON), ("10 a.m. to 2 p.m.", c.MIDDAY), ("all hours", list(range(24)))):
        dd = {f: sum(p.get((2026, h, f), 0) - p.get((2021, h, f), 0) for h in hrs) / len(hrs) for f in order}
        tot = sum(dd.values())
        print("%-18s total %+.1f GW:" % (name, tot), " ".join("%s %+.1f" % (f, v) for f, v in dd.items()), "| gas and coal %.0f%%, with other and oil %.0f%%" % (100 * (dd["gas"] + dd["coal"]) / tot, 100 * (dd["gas"] + dd["coal"] + dd["other"] + dd["oil"]) / tot))
    sys.stdout.flush()
