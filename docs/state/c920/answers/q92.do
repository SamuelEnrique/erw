* Reprint the figures of question q92 of chain 920 from q92.csv (Stata; not run here).
* Which power plants are planned to close in 2027, and how much coal is among them?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q92.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_mw; expected 10776.7
quietly summarize value if role == "r_all"
scalar f1 = r(sum)
display "all_mw = " %20.6f f1
* f2 = all_units; expected 70.0
quietly summarize value if role == "r_all"
scalar f2 = r(N)
display "all_units = " %20.6f f2
* f3 = largest_mw; expected 806.0
quietly summarize value if role == "r_all"
scalar f3 = r(max)
display "largest_mw = " %20.6f f3
* f4 = largest; expected CA Ormond Beach
quietly summarize value if role == "r_all"
levelsof label if role == "r_all" & value == r(max), local(f4) clean
display "largest = `f4'"
* f5 = biomass_mw; expected 18.5
quietly summarize value if role == "r_biomass"
scalar f5 = r(sum)
display "biomass_mw = " %20.6f f5
* f6 = biomass_units; expected 19.0
quietly summarize value if role == "r_biomass"
scalar f6 = r(N)
display "biomass_units = " %20.6f f6
* f7 = biomass_share_pct; expected 0.17166665120120259
scalar f7 = f5/f1*100
display "biomass_share_pct = " %20.6f f7
* f8 = coal_mw; expected 7077.5
quietly summarize value if role == "r_coal"
scalar f8 = r(sum)
display "coal_mw = " %20.6f f8
* f9 = coal_units; expected 19.0
quietly summarize value if role == "r_coal"
scalar f9 = r(N)
display "coal_units = " %20.6f f9
* f10 = coal_share_pct; expected 65.67409318251413
scalar f10 = f8/f1*100
display "coal_share_pct = " %20.6f f10
* f11 = hydro_mw; expected 2.9
quietly summarize value if role == "r_hydro"
scalar f11 = r(sum)
display "hydro_mw = " %20.6f f11
* f12 = hydro_units; expected 2.0
quietly summarize value if role == "r_hydro"
scalar f12 = r(N)
display "hydro_units = " %20.6f f12
* f13 = hydro_share_pct; expected 0.026909907485593916
scalar f13 = f11/f1*100
display "hydro_share_pct = " %20.6f f13
* f14 = natural_gas_mw; expected 3581.0
quietly summarize value if role == "r_natural_gas"
scalar f14 = r(sum)
display "natural_gas_mw = " %20.6f f14
* f15 = natural_gas_units; expected 18.0
quietly summarize value if role == "r_natural_gas"
scalar f15 = r(N)
display "natural_gas_units = " %20.6f f15
* f16 = natural_gas_share_pct; expected 33.22909610548683
scalar f16 = f14/f1*100
display "natural_gas_share_pct = " %20.6f f16
* f17 = petroleum_mw; expected 12.0
quietly summarize value if role == "r_petroleum"
scalar f17 = r(sum)
display "petroleum_mw = " %20.6f f17
* f18 = petroleum_units; expected 6.0
quietly summarize value if role == "r_petroleum"
scalar f18 = r(N)
display "petroleum_units = " %20.6f f18
* f19 = petroleum_share_pct; expected 0.11135134131969897
scalar f19 = f17/f1*100
display "petroleum_share_pct = " %20.6f f19
* f20 = solar_mw; expected 3.8000000000000003
quietly summarize value if role == "r_solar"
scalar f20 = r(sum)
display "solar_mw = " %20.6f f20
* f21 = solar_units; expected 4.0
quietly summarize value if role == "r_solar"
scalar f21 = r(N)
display "solar_units = " %20.6f f21
* f22 = solar_share_pct; expected 0.03526125808457135
scalar f22 = f20/f1*100
display "solar_share_pct = " %20.6f f22
* f23 = storage_mw; expected 1.0
quietly summarize value if role == "r_storage"
scalar f23 = r(sum)
display "storage_mw = " %20.6f f23
* f24 = storage_units; expected 1.0
quietly summarize value if role == "r_storage"
scalar f24 = r(N)
display "storage_units = " %20.6f f24
* f25 = storage_share_pct; expected 0.009279278443308246
scalar f25 = f23/f1*100
display "storage_share_pct = " %20.6f f25
* f26 = wind_mw; expected 80.0
quietly summarize value if role == "r_wind"
scalar f26 = r(sum)
display "wind_mw = " %20.6f f26
* f27 = wind_units; expected 1.0
quietly summarize value if role == "r_wind"
scalar f27 = r(N)
display "wind_units = " %20.6f f27
* f28 = wind_share_pct; expected 0.7423422754646598
scalar f28 = f26/f1*100
display "wind_share_pct = " %20.6f f28
* f29 = ret26_mw; expected 2233.8
quietly summarize value if role == "ret26"
scalar f29 = r(sum)
display "ret26_mw = " %20.6f f29
