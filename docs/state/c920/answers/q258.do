* Reprint the figures of question q258 of chain 920 from q258.csv (Stata; not run here).
* How many power plants does the country have, and what share of them are solar farms?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q258.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_unknown; expected 1.0
quietly summarize value if role == "pl_unknown"
scalar f1 = r(N)
display "n_unknown = " %20.6f f1
* f2 = mw_unknown; expected 60.5
quietly summarize value if role == "pl_unknown"
scalar f2 = r(sum)
display "mw_unknown = " %20.6f f2
* f3 = n_biomass; expected 534.0
quietly summarize value if role == "pl_biomass"
scalar f3 = r(N)
display "n_biomass = " %20.6f f3
* f4 = mw_biomass; expected 11964.0
quietly summarize value if role == "pl_biomass"
scalar f4 = r(sum)
display "mw_biomass = " %20.6f f4
* f5 = n_coal; expected 187.0
quietly summarize value if role == "pl_coal"
scalar f5 = r(N)
display "n_coal = " %20.6f f5
* f6 = mw_coal; expected 177119.2
quietly summarize value if role == "pl_coal"
scalar f6 = r(sum)
display "mw_coal = " %20.6f f6
* f7 = n_geothermal; expected 64.0
quietly summarize value if role == "pl_geothermal"
scalar f7 = r(N)
display "n_geothermal = " %20.6f f7
* f8 = mw_geothermal; expected 3948.6
quietly summarize value if role == "pl_geothermal"
scalar f8 = r(sum)
display "mw_geothermal = " %20.6f f8
* f9 = n_hydro; expected 1317.0
quietly summarize value if role == "pl_hydro"
scalar f9 = r(N)
display "n_hydro = " %20.6f f9
* f10 = mw_hydro; expected 76056.5
quietly summarize value if role == "pl_hydro"
scalar f10 = r(sum)
display "mw_hydro = " %20.6f f10
* f11 = n_natural_gas; expected 1907.0
quietly summarize value if role == "pl_natural_gas"
scalar f11 = r(N)
display "n_natural_gas = " %20.6f f11
* f12 = mw_natural_gas; expected 574428.5
quietly summarize value if role == "pl_natural_gas"
scalar f12 = r(sum)
display "mw_natural_gas = " %20.6f f12
* f13 = n_nuclear; expected 54.0
quietly summarize value if role == "pl_nuclear"
scalar f13 = r(N)
display "n_nuclear = " %20.6f f13
* f14 = mw_nuclear; expected 103219.8
quietly summarize value if role == "pl_nuclear"
scalar f14 = r(sum)
display "mw_nuclear = " %20.6f f14
* f15 = n_other; expected 61.0
quietly summarize value if role == "pl_other"
scalar f15 = r(N)
display "n_other = " %20.6f f15
* f16 = mw_other; expected 2519.3
quietly summarize value if role == "pl_other"
scalar f16 = r(sum)
display "mw_other = " %20.6f f16
* f17 = n_petroleum; expected 594.0
quietly summarize value if role == "pl_petroleum"
scalar f17 = r(N)
display "n_petroleum = " %20.6f f17
* f18 = mw_petroleum; expected 27276.0
quietly summarize value if role == "pl_petroleum"
scalar f18 = r(sum)
display "mw_petroleum = " %20.6f f18
* f19 = n_solar; expected 7598.0
quietly summarize value if role == "pl_solar"
scalar f19 = r(N)
display "n_solar = " %20.6f f19
* f20 = mw_solar; expected 190149.9
quietly summarize value if role == "pl_solar"
scalar f20 = r(sum)
display "mw_solar = " %20.6f f20
* f21 = n_storage; expected 652.0
quietly summarize value if role == "pl_storage"
scalar f21 = r(N)
display "n_storage = " %20.6f f21
* f22 = mw_storage; expected 60263.8
quietly summarize value if role == "pl_storage"
scalar f22 = r(sum)
display "mw_storage = " %20.6f f22
* f23 = n_wind; expected 1371.0
quietly summarize value if role == "pl_wind"
scalar f23 = r(N)
display "n_wind = " %20.6f f23
* f24 = mw_wind; expected 168172.0
quietly summarize value if role == "pl_wind"
scalar f24 = r(sum)
display "mw_wind = " %20.6f f24
