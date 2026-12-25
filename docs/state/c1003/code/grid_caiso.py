#!/usr/bin/env python3
"""Chain 1003, first read of /grid?grid=caiso: my own recount of California's figures. Reads the warehouse's tables, writes nothing but
what it prints. Every input here is public (EIA, CAISO). Parts:
  carbon   the CO2 rate by month and year from EIA's CO2 and CAISO's own supply, with the rebuild of 12 Dec 2023 to 15 Dec 2025 worked again
  clean    the carbon-free share of 2024 and 2025 on EIA's series (what the page draws) and on CAISO's own
  tight    the twelve highest peaks and the last days: peak, evening ramp, batteries; on EIA's hours, on the hour set right, without charging
  tiles    the figures at the top, the batteries, the last seven days, the forecast's error, the queue, the notices
  hours    the cleanest hours of each month of 2024 and 2025, and a flat load moved into them
usage: grid_caiso.py carbon|clean|tight|tiles|hours   (from the root of the worktree)"""
import sys, datetime as D
import polars as pl
pl.Config.set_tbl_rows(120); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(190)
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
OWN = ["batteries_mw", "biogas_mw", "biomass_mw", "coal_mw", "geothermal_mw", "large_hydro_mw", "natural_gas_mw", "nuclear_mw", "other_mw", "small_hydro_mw", "solar_mw", "wind_mw"]
FACTOR = 0.4051                                             # EIA's t CO2 per MWh of gas in California
FIRST, JOIN = D.datetime(2023, 12, 12, 8), D.datetime(2025, 12, 16, 8)
LATE0, LATE1 = D.datetime(2023, 10, 31, 23), D.datetime(2025, 12, 2, 22)   # EIA's hours (starts) that belong one hour earlier
def table(name, *cond, cols=("entity", "variable", "ts_utc", "value")):
    q = pl.scan_csv(O + name + ".csv", comment_prefix="#", infer_schema_length=0, truncate_ragged_lines=True)
    for c in cond: q = q.filter(c)
    return q.select(cols).collect(engine="streaming").with_columns(pl.col("value").cast(pl.Float64, strict=False), t=pl.col("ts_utc").str.slice(0, 19).str.to_datetime("%Y-%m-%dT%H:%M:%S"))
def wide(d): return d.pivot(on="variable", index="t", values="value", aggregate_function="first").sort("t")
def local(c="t"): return pl.col(c).dt.replace_time_zone("UTC").dt.convert_time_zone("America/Los_Angeles")
def set_right(d, first=LATE0):                              # move EIA's late hours one hour back; an hour that is already there stays
    late = pl.col("t").is_between(first, LATE1)
    a, b = d.filter(~late), d.filter(late).with_columns(t=pl.col("t") - D.timedelta(hours=1))
    return pl.concat([a, b.join(a, on="t", how="anti")]).sort("t")
def supply():
    a = table("caiso_fuel_supply_history"); b = table("caiso_fuel_supply")
    w = wide(pl.concat([a.filter(pl.col("t") < b["t"].min()), b]))
    return w.with_columns(own=pl.sum_horizontal(pl.col(c) for c in OWN), whole=pl.all_horizontal(pl.col(c).is_not_null() for c in OWN)).filter(pl.col("whole"))
def rate_hours():
    e = set_right(wide(table("eia930_all_emissions", pl.col("ba") == "ciso")))
    s = supply()
    g = set_right(wide(table("eia930_ba_supply_hourly", pl.col("ba") == "ciso", pl.col("variable") == "net_generation_mw")))
    x = e.join(s, on="t", how="left").join(g, on="t", how="left")
    inside = pl.col("t").is_between(FIRST, JOIN, closed="left")
    co2 = pl.when(inside).then(pl.col("co2_emissions_generated") - pl.col("co2_emissions_natural_gas") + pl.col("natural_gas_mw") * FACTOR).otherwise(pl.col("co2_emissions_generated"))
    mwh = pl.when(pl.col("t") >= FIRST).then(pl.col("own")).otherwise(pl.col("net_generation_mw"))
    return x.with_columns(co2=co2, mwh=mwh, old=pl.col("co2_emissions_generated") * 1000 / pl.col("net_generation_mw")).with_columns(ci=pl.col("co2") * 1000 / pl.col("mwh"))
def carbon():
    x = rate_hours()
    m = x.group_by(m=pl.col("t").dt.strftime("%Y-%m")).agg(rate=pl.col("co2").sum() * 1000 / pl.col("mwh").sum(), hours=pl.col("ci").is_not_null().sum(),
        due=(pl.col("t").first().dt.month_end().dt.day().cast(pl.Int64) * 24)).sort("m")
    print("UTC months, kg CO2 per MWh generated; whole = every hour held"); print(m.filter(pl.col("m") >= "2023-06").with_columns(whole=pl.col("hours") == pl.col("due")))
    y = x.with_columns(l=local()).filter(pl.col("ci").is_not_null() & pl.col("old").is_not_null()).with_columns(y=pl.col("l").dt.year(), mm=pl.col("l").dt.strftime("%Y-%m"))
    print("local years, mean of the hours (a flat load): the page's file against EIA's rate as printed and the rebuilt rate; December 2025 left out")
    print(y.filter(pl.col("mm") != "2025-12").group_by("y").agg(as_eia_prints=pl.col("old").mean(), rebuilt=pl.col("ci").mean(), hours=pl.len()).sort("y"))
    for yr in (2024, 2025):
        q = y.filter((pl.col("y") == yr) & (pl.col("t") < JOIN)); print(yr, "lowest and highest hour, rebuilt", q.sort("ci").select("t", "ci", "old").head(2).rows(), q.sort("ci").select("t", "ci", "old").tail(2).rows())
def clean():
    s = supply().with_columns(l=local())
    hyd = pl.col("large_hydro_mw").clip(0) + pl.col("small_hydro_mw").clip(0)
    cf = pl.col("nuclear_mw").clip(0) + pl.col("wind_mw").clip(0) + pl.col("solar_mw").clip(0) + hyd
    oth = pl.col("biogas_mw").clip(0) + pl.col("biomass_mw").clip(0) + pl.col("geothermal_mw").clip(0) + pl.col("other_mw").clip(0)
    s = s.with_columns(cf=cf, gen=cf + pl.col("natural_gas_mw").clip(0) + pl.col("coal_mw").clip(0) + oth, geo=pl.col("geothermal_mw").clip(0)).with_columns(y=pl.col("l").dt.year(), sh=pl.col("cf") / pl.col("gen"))
    print("CAISO's own supply, the page's own definition (nuclear, wind, solar, hydro over all but batteries and imports), local years")
    f = lambda q: q.group_by("y").agg(share=100 * pl.col("cf").sum() / pl.col("gen").sum(), flat=100 * pl.col("sh").mean(), ge50=100 * (pl.col("sh") >= .5).mean(), ge75=100 * (pl.col("sh") >= .75).mean(), gas_twh=pl.col("natural_gas_mw").sum() / 1e6, hours=pl.len()).sort("y")
    print(f(s)); print("January to September"); print(f(s.filter(pl.col("l").dt.month() <= 9)))
    print("January to November"); print(f(s.filter(pl.col("l").dt.month() <= 11)))
def days(d, col="d"):
    d = d.with_columns(l=local()).with_columns(day=pl.col("l").dt.strftime("%Y-%m-%d"), h=pl.col("l").dt.hour())
    a = d.filter(pl.col("h").is_between(12, 14)).group_by("day").agg(noon=pl.col(col).mean()); e = d.filter(pl.col("h").is_between(17, 20)).group_by("day").agg(eve=pl.col(col).max(), eh=pl.col("h").sort_by(col).last())
    p = d.group_by("day").agg(peak=pl.col(col).max(), ph=pl.col("h").sort_by(col).last(), n=pl.col(col).count())
    return p.join(a, on="day").join(e, on="day").with_columns(ramp=pl.col("eve") - pl.col("noon")).drop("noon")
def tight():
    d = wide(table("eia930_ba_demand_hourly", pl.col("ba") == "ciso", pl.col("variable") == "demand_mw")).rename({"demand_mw": "d"})
    b = supply().select("t", bat="batteries_mw")
    eia = days(d); right = days(set_right(d, D.datetime(2022, 6, 15, 8)))
    net = set_right(d, D.datetime(2022, 6, 15, 8)).join(b, on="t").with_columns(d=pl.col("d") + pl.col("bat").clip(upper_bound=0)); net = days(net)
    j = eia.join(right.select("day", hour_right=pl.col("ph"), ramp_right=pl.col("ramp")), on="day", how="left").join(net.select("day", peak_no_charging=pl.col("peak"), hour_nc=pl.col("ph"), ramp_no_charging=pl.col("ramp")), on="day", how="left").filter(pl.col("n") >= 23)
    print("the twelve highest peaks held"); print(j.sort("peak", descending=True).head(14))
    print("the latest days"); print(j.sort("day", descending=True).head(20))
    bb = b.with_columns(l=local()).with_columns(day=pl.col("l").dt.strftime("%Y-%m-%d"), h=pl.col("l").dt.hour())
    k = eia.join(bb, left_on=["day", "eh"], right_on=["day", "h"]).with_columns(pct=100 * pl.col("bat") / pl.col("eve")).select("day", "eh", "eve", "bat", "pct")
    print("batteries in the evening's highest hour"); print(k.filter(pl.col("day").is_in(["2026-09-09", "2026-09-10", "2026-08-26", "2026-10-05"]) | (pl.col("day") >= "2026-12-07")).sort("day"))
    print("steepest evening rise since 2018, EIA's hours", eia.filter(pl.col("n") >= 23).sort("ramp", descending=True).head(2).rows())
    m = j.with_columns(m=pl.col("day").str.slice(0, 4)).group_by("m").agg(days=pl.len(), peak_before_4pm=(pl.col("ph") < 16).sum(), negative_ramp=(pl.col("ramp") < 0).sum(), negative_ramp_no_charging=(pl.col("ramp_no_charging") < 0).sum()).sort("m"); print(m)
def tiles():
    d = wide(table("eia930_all_demand", pl.col("entity") == "eia930:CISO")); u = d.filter(pl.col("t") >= D.datetime(2026, 12, 24))
    f = u.select("t", "demand_mw", "demand_forecast_mw").with_columns(err=pl.col("demand_mw") - pl.col("demand_forecast_mw")); print(f.sort("demand_mw", descending=True).head(1)); print("mean absolute error, percent of demand", (f["err"].abs() / f["demand_mw"]).mean() * 100, f["err"].abs().sum() / f["demand_mw"].sum() * 100)
    s = table("storage_daily_cycle", pl.col("entity") == "caiso:ISO", pl.col("variable") == "mwh_discharged").sort("t").tail(30); print("discharged, 30 days", s.select("ts_utc", "value").rows())
    b = supply().with_columns(l=local()).with_columns(day=pl.col("l").dt.strftime("%Y-%m-%d")).group_by("day").agg(out=pl.col("batteries_mw").clip(0).sum(), taken=-pl.col("batteries_mw").clip(upper_bound=0).sum()).sort("day").tail(30); print(b.rows())
    q = pl.read_csv(O + "energy_projects.csv", comment_prefix="#", infer_schema_length=0, truncate_ragged_lines=True); print(q.columns)
    n = pl.read_csv(O + "caiso_grid_emergencies.csv", comment_prefix="#", infer_schema_length=0); print(n.height, n["event_date"].max()); c = n.group_by(y=pl.col("event_date").str.slice(0, 4), k="event_type").agg(n=pl.col("event_date").n_unique()); print(dict(((r[0], r[1]), r[2]) for r in c.rows()))
def hours():
    """The four cleanest hours of each month of 2024 and 2025 on CAISO's own supply, beside the page's file; and a flat load moved into them at the rebuilt rate."""
    import json
    f = json.load(open("site/data/clean/caiso.json", encoding="utf8"))["months"]
    good = pl.sum_horizontal(pl.col(c).clip(0) for c in ("nuclear_mw", "wind_mw", "solar_mw", "large_hydro_mw", "small_hydro_mw"))
    rest = pl.sum_horizontal(pl.col(c).clip(0) for c in ("natural_gas_mw", "coal_mw", "biogas_mw", "biomass_mw", "geothermal_mw", "other_mw"))
    cut = lambda d: d.with_columns(l=local()).with_columns(m=pl.col("l").dt.strftime("%Y-%m"), d=pl.col("l").dt.date(), h=pl.col("l").dt.hour())
    s, x = cut(supply().with_columns(cf=good, gen=good + rest)), cut(rate_hours())
    for y in ("2024", "2025"):
        flat, best = [], []
        for m in sorted(k for k in f if k[:4] == y):
            a = s.filter(pl.col("m") == m).group_by("h").agg(v=100 * pl.col("cf").sum() / pl.col("gen").sum()).sort("v", descending=True); top = sorted(a["h"].head(4).to_list())
            print(m, "page", sorted(int(f[m][f"cleanest_hour_{i}"]) for i in range(1, 5)), "CAISO's own", top, round(a["v"][0], 1))
            q = x.filter((pl.col("m") == m) & pl.col("ci").is_not_null()).group_by("d").agg(n=pl.len(), a=pl.col("ci").mean(), b=pl.col("ci").filter(pl.col("h").is_in(top)).mean()).filter(pl.col("n") >= 23); flat += q["a"].to_list(); best += q["b"].to_list()
        a, b = sum(flat) / len(flat), sum(best) / len(best); print(y, len(flat), "days; flat", round(a, 1), "10 percent moved", round(10 * (b - a) / a, 1), "20 percent", round(20 * (b - a) / a, 1))
if __name__ == "__main__": {"hours": hours, "carbon": carbon, "clean": clean, "tight": tight, "tiles": tiles}[sys.argv[1]]()
