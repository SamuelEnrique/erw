"""Chain 1003: a third route to solar and wind output per MW, 2025. EIA-923 generation of plants whose every unit of the fuel (EIA-860M, operating) began before 2025,
over those units' nameplate; whole states' EIA-923 output against EIA-930 beside it. Shares no code with the page or the two helpers."""
import polars as pl
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
rd = lambda t: pl.scan_csv(O + t + ".csv", comment_prefix="#", infer_schema_length=0)
g = (rd("eia923_plant_fuel_monthly").filter((pl.col("variable") == "net_generation") & pl.col("ts_utc").str.starts_with("2025") & pl.col("x_mer_fuel_type").is_in(["SUN", "WND"]))
     .select("entity", "x_mer_fuel_type", "x_ba_code", "ts_utc", pl.col("value").cast(pl.Float64), "unit").collect())
print(g["unit"].unique().to_list(), g["ts_utc"].n_unique(), "months")
g = g.with_columns(pl.col("entity").str.split(":").list.get(1).alias("plant_id"))
gen = g.group_by("plant_id", "x_mer_fuel_type").agg(pl.col("value").sum().alias("mwh"), pl.col("ts_utc").n_unique().alias("months"))
c = (rd("eia860m_operating_generators").filter(pl.col("energy_source").is_in(["SUN", "WND"]))
     .select("plant_id", "energy_source", "balancing_authority", "status_date", pl.col("nameplate_mw").cast(pl.Float64)).collect())
p = c.group_by("plant_id", "energy_source", "balancing_authority").agg(pl.col("nameplate_mw").sum().alias("mw"), pl.col("status_date").max().alias("last"))
for ba, f in (("ERCO", "SUN"), ("CISO", "SUN"), ("SWPP", "SUN"), ("ERCO", "WND"), ("CISO", "WND"), ("SWPP", "WND")):
    q = p.filter((pl.col("balancing_authority") == ba) & (pl.col("energy_source") == f)); w = q.filter(pl.col("last") < "2025-01-01")
    j = w.join(gen.filter(pl.col("x_mer_fuel_type") == f), on="plant_id")
    print(ba, f, "plants", j.height, "of", w.height, "MW", round(j["mw"].sum()), "MWh per MW 2025:", round(j["mwh"].sum() / j["mw"].sum()), "| all plants of the area in the survey, GWh:", round(g.filter((pl.col("x_ba_code") == ba) & (pl.col("x_mer_fuel_type") == f))["value"].sum() / 1000))
