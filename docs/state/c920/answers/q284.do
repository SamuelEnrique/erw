* Reprint the figures of question q284 of chain 920 from q284.csv (Stata; not run here).
* Over a year, how much of the time do the country's nuclear plants run at full power, against gas, coal, wind and sun?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q284.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = cf_coal_all_2015; expected 0.543
quietly summarize value if role == "coal:all_2015"
assert r(N) == 1
scalar f1 = r(mean)
display "cf_coal_all_2015 = " %20.6f f1
* f2 = cf_coal_all_2025; expected 0.488
quietly summarize value if role == "coal:all_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "cf_coal_all_2025 = " %20.6f f2
* f3 = cf_geothermal_all_2015; expected 0.719
quietly summarize value if role == "geothermal:all_2015"
assert r(N) == 1
scalar f3 = r(mean)
display "cf_geothermal_all_2015 = " %20.6f f3
* f4 = cf_geothermal_all_2025; expected 0.659
quietly summarize value if role == "geothermal:all_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "cf_geothermal_all_2025 = " %20.6f f4
* f5 = cf_hydroelectric_all_2015; expected 0.357
quietly summarize value if role == "hydroelectric:all_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "cf_hydroelectric_all_2015 = " %20.6f f5
* f6 = cf_hydroelectric_all_2025; expected 0.344
quietly summarize value if role == "hydroelectric:all_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "cf_hydroelectric_all_2025 = " %20.6f f6
* f7 = cf_natural_gas_combined_cycle_2015; expected 0.558
quietly summarize value if role == "natural_gas:combined_cycle_2015"
assert r(N) == 1
scalar f7 = r(mean)
display "cf_natural_gas_combined_cycle_2015 = " %20.6f f7
* f8 = cf_natural_gas_combined_cycle_2025; expected 0.587
quietly summarize value if role == "natural_gas:combined_cycle_2025"
assert r(N) == 1
scalar f8 = r(mean)
display "cf_natural_gas_combined_cycle_2025 = " %20.6f f8
* f9 = cf_natural_gas_gas_turbine_2015; expected 0.098
quietly summarize value if role == "natural_gas:gas_turbine_2015"
assert r(N) == 1
scalar f9 = r(mean)
display "cf_natural_gas_gas_turbine_2015 = " %20.6f f9
* f10 = cf_natural_gas_gas_turbine_2025; expected 0.136
quietly summarize value if role == "natural_gas:gas_turbine_2025"
assert r(N) == 1
scalar f10 = r(mean)
display "cf_natural_gas_gas_turbine_2025 = " %20.6f f10
* f11 = cf_natural_gas_internal_combustion_2015; expected 0.119
quietly summarize value if role == "natural_gas:internal_combustion_2015"
assert r(N) == 1
scalar f11 = r(mean)
display "cf_natural_gas_internal_combustion_2015 = " %20.6f f11
* f12 = cf_natural_gas_internal_combustion_2025; expected 0.18
quietly summarize value if role == "natural_gas:internal_combustion_2025"
assert r(N) == 1
scalar f12 = r(mean)
display "cf_natural_gas_internal_combustion_2025 = " %20.6f f12
* f13 = cf_natural_gas_steam_turbine_2015; expected 0.113
quietly summarize value if role == "natural_gas:steam_turbine_2015"
assert r(N) == 1
scalar f13 = r(mean)
display "cf_natural_gas_steam_turbine_2015 = " %20.6f f13
* f14 = cf_natural_gas_steam_turbine_2025; expected 0.196
quietly summarize value if role == "natural_gas:steam_turbine_2025"
assert r(N) == 1
scalar f14 = r(mean)
display "cf_natural_gas_steam_turbine_2025 = " %20.6f f14
* f15 = cf_nuclear_all_2015; expected 0.923
quietly summarize value if role == "nuclear:all_2015"
assert r(N) == 1
scalar f15 = r(mean)
display "cf_nuclear_all_2015 = " %20.6f f15
* f16 = cf_nuclear_all_2025; expected 0.911
quietly summarize value if role == "nuclear:all_2025"
assert r(N) == 1
scalar f16 = r(mean)
display "cf_nuclear_all_2025 = " %20.6f f16
* f17 = cf_other_biomass_all_2015; expected 0.626
quietly summarize value if role == "other_biomass:all_2015"
assert r(N) == 1
scalar f17 = r(mean)
display "cf_other_biomass_all_2015 = " %20.6f f17
* f18 = cf_other_biomass_all_2025; expected 0.584
quietly summarize value if role == "other_biomass:all_2025"
assert r(N) == 1
scalar f18 = r(mean)
display "cf_other_biomass_all_2025 = " %20.6f f18
* f19 = cf_other_fossil_gas_all_2015; expected 0.608
quietly summarize value if role == "other_fossil_gas:all_2015"
assert r(N) == 1
scalar f19 = r(mean)
display "cf_other_fossil_gas_all_2015 = " %20.6f f19
* f20 = cf_other_fossil_gas_all_2025; expected 0.542
quietly summarize value if role == "other_fossil_gas:all_2025"
assert r(N) == 1
scalar f20 = r(mean)
display "cf_other_fossil_gas_all_2025 = " %20.6f f20
* f21 = cf_petroleum_gas_turbine_2015; expected 0.013
quietly summarize value if role == "petroleum:gas_turbine_2015"
assert r(N) == 1
scalar f21 = r(mean)
display "cf_petroleum_gas_turbine_2015 = " %20.6f f21
* f22 = cf_petroleum_gas_turbine_2025; expected 0.017
quietly summarize value if role == "petroleum:gas_turbine_2025"
assert r(N) == 1
scalar f22 = r(mean)
display "cf_petroleum_gas_turbine_2025 = " %20.6f f22
* f23 = cf_petroleum_internal_combustion_2015; expected 0.021
quietly summarize value if role == "petroleum:internal_combustion_2015"
assert r(N) == 1
scalar f23 = r(mean)
display "cf_petroleum_internal_combustion_2015 = " %20.6f f23
* f24 = cf_petroleum_internal_combustion_2025; expected 0.019
quietly summarize value if role == "petroleum:internal_combustion_2025"
assert r(N) == 1
scalar f24 = r(mean)
display "cf_petroleum_internal_combustion_2025 = " %20.6f f24
* f25 = cf_petroleum_steam_turbine_2015; expected 0.14
quietly summarize value if role == "petroleum:steam_turbine_2015"
assert r(N) == 1
scalar f25 = r(mean)
display "cf_petroleum_steam_turbine_2015 = " %20.6f f25
* f26 = cf_petroleum_steam_turbine_2025; expected 0.105
quietly summarize value if role == "petroleum:steam_turbine_2025"
assert r(N) == 1
scalar f26 = r(mean)
display "cf_petroleum_steam_turbine_2025 = " %20.6f f26
* f27 = cf_solar_photovoltaic_2015; expected 0.255
quietly summarize value if role == "solar:photovoltaic_2015"
assert r(N) == 1
scalar f27 = r(mean)
display "cf_solar_photovoltaic_2015 = " %20.6f f27
* f28 = cf_solar_photovoltaic_2025; expected 0.24
quietly summarize value if role == "solar:photovoltaic_2025"
assert r(N) == 1
scalar f28 = r(mean)
display "cf_solar_photovoltaic_2025 = " %20.6f f28
* f29 = cf_solar_thermal_2015; expected 0.217
quietly summarize value if role == "solar:thermal_2015"
assert r(N) == 1
scalar f29 = r(mean)
display "cf_solar_thermal_2015 = " %20.6f f29
* f30 = cf_solar_thermal_2025; expected 0.236
quietly summarize value if role == "solar:thermal_2025"
assert r(N) == 1
scalar f30 = r(mean)
display "cf_solar_thermal_2025 = " %20.6f f30
* f31 = cf_wind_all_2015; expected 0.322
quietly summarize value if role == "wind:all_2015"
assert r(N) == 1
scalar f31 = r(mean)
display "cf_wind_all_2015 = " %20.6f f31
* f32 = cf_wind_all_2025; expected 0.338
quietly summarize value if role == "wind:all_2025"
assert r(N) == 1
scalar f32 = r(mean)
display "cf_wind_all_2025 = " %20.6f f32
* f33 = cf_wood_all_2015; expected 0.593
quietly summarize value if role == "wood:all_2015"
assert r(N) == 1
scalar f33 = r(mean)
display "cf_wood_all_2015 = " %20.6f f33
* f34 = cf_wood_all_2025; expected 0.558
quietly summarize value if role == "wood:all_2025"
assert r(N) == 1
scalar f34 = r(mean)
display "cf_wood_all_2025 = " %20.6f f34
