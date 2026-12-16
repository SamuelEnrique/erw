* Reprint the figures of question q522 of chain 920 from q522.csv (Stata; not run here).
* In which month do American homes use the most energy, and how much more than in May?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q522.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = elec_year; expected 1519150969.1
quietly summarize value if role == "elec"
scalar f1 = r(sum)
display "elec_year = " %20.6f f1
* f2 = elec_max; expected 168524834.54
quietly summarize value if role == "elec"
scalar f2 = r(max)
display "elec_max = " %20.6f f2
* f3 = elec_max_month_label; expected 7
quietly summarize value if role == "elec"
levelsof label if role == "elec" & value == r(max), local(f3) clean
display "elec_max_month_label = `f3'"
* f4 = elec_min_month_label; expected 4
quietly summarize value if role == "elec"
levelsof label if role == "elec" & value == r(min), local(f4) clean
display "elec_min_month_label = `f4'"
* f5 = elec_may; expected 105340693.31
quietly summarize value if role == "elec_may"
assert r(N) == 1
scalar f5 = r(mean)
display "elec_may = " %20.6f f5
* f6 = elec_max_over_may; expected 1.5998075315876235
scalar f6 = f2/f5
display "elec_max_over_may = " %20.6f f6
* f7 = gas_year; expected 4842571.0
quietly summarize value if role == "gas"
scalar f7 = r(sum)
display "gas_year = " %20.6f f7
* f8 = gas_max; expected 1036216.0
quietly summarize value if role == "gas"
scalar f8 = r(max)
display "gas_max = " %20.6f f8
* f9 = gas_max_month_label; expected 1
quietly summarize value if role == "gas"
levelsof label if role == "gas" & value == r(max), local(f9) clean
display "gas_max_month_label = `f9'"
* f10 = gas_min_month_label; expected 8
quietly summarize value if role == "gas"
levelsof label if role == "gas" & value == r(min), local(f10) clean
display "gas_min_month_label = `f10'"
* f11 = gas_may; expected 189284.0
quietly summarize value if role == "gas_may"
assert r(N) == 1
scalar f11 = r(mean)
display "gas_may = " %20.6f f11
* f12 = gas_max_over_may; expected 5.4743982587012106
scalar f12 = f8/f11
display "gas_max_over_may = " %20.6f f12
