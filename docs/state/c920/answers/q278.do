* Reprint the figures of question q278 of chain 920 from q278.csv (Stata; not run here).
* How many power plants 50 years old or more closed in 2026, and what did they burn?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q278.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = units_old; expected 12.0
quietly summarize value if role == "ret_old"
scalar f1 = r(N)
display "units_old = " %20.6f f1
* f2 = mw_old; expected 1351.6
quietly summarize value if role == "ret_old"
scalar f2 = r(sum)
display "mw_old = " %20.6f f2
* f3 = units_all; expected 56.0
quietly summarize value if role == "ret_all"
scalar f3 = r(N)
display "units_all = " %20.6f f3
* f4 = mw_all; expected 2233.8
quietly summarize value if role == "ret_all"
scalar f4 = r(sum)
display "mw_all = " %20.6f f4
* f5 = old_share_mw; expected 60.50675978153818
scalar f5 = f2/f4*100
display "old_share_mw = " %20.6f f5
* f6 = units_run_old; expected 4611.0
quietly summarize value if role == "run_old"
scalar f6 = r(N)
display "units_run_old = " %20.6f f6
* f7 = mw_run_old; expected 276887.5
quietly summarize value if role == "run_old"
scalar f7 = r(sum)
display "mw_run_old = " %20.6f f7
* f8 = units_biomass; expected 1.0
quietly summarize value if role == "ret_old_biomass"
scalar f8 = r(N)
display "units_biomass = " %20.6f f8
* f9 = mw_biomass; expected 5.0
quietly summarize value if role == "ret_old_biomass"
scalar f9 = r(sum)
display "mw_biomass = " %20.6f f9
* f10 = units_hydro; expected 2.0
quietly summarize value if role == "ret_old_hydro"
scalar f10 = r(N)
display "units_hydro = " %20.6f f10
* f11 = mw_hydro; expected 5.0
quietly summarize value if role == "ret_old_hydro"
scalar f11 = r(sum)
display "mw_hydro = " %20.6f f11
* f12 = units_natural_gas; expected 7.0
quietly summarize value if role == "ret_old_natural_gas"
scalar f12 = r(N)
display "units_natural_gas = " %20.6f f12
* f13 = mw_natural_gas; expected 1339.6
quietly summarize value if role == "ret_old_natural_gas"
scalar f13 = r(sum)
display "mw_natural_gas = " %20.6f f13
* f14 = units_other; expected 1.0
quietly summarize value if role == "ret_old_other"
scalar f14 = r(N)
display "units_other = " %20.6f f14
* f15 = mw_other; expected 1.0
quietly summarize value if role == "ret_old_other"
scalar f15 = r(sum)
display "mw_other = " %20.6f f15
* f16 = units_petroleum; expected 1.0
quietly summarize value if role == "ret_old_petroleum"
scalar f16 = r(N)
display "units_petroleum = " %20.6f f16
* f17 = mw_petroleum; expected 1.0
quietly summarize value if role == "ret_old_petroleum"
scalar f17 = r(sum)
display "mw_petroleum = " %20.6f f17
