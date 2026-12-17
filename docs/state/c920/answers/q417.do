* Reprint the figures of question q417 of chain 920 from q417.csv (Stata; not run here).
* How much of the energy in the fuel does a power plant turn into electricity, and is it better than twenty years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q417.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hr_coal_2015; expected 10.495
quietly summarize value if role == "coal2015"
assert r(N) == 1
scalar f1 = r(mean)
display "hr_coal_2015 = " %20.6f f1
* f2 = hr_coal_2025; expected 10.647
quietly summarize value if role == "coal2025"
assert r(N) == 1
scalar f2 = r(mean)
display "hr_coal_2025 = " %20.6f f2
* f3 = hr_natural_gas_2015; expected 7.869
quietly summarize value if role == "natural_gas2015"
assert r(N) == 1
scalar f3 = r(mean)
display "hr_natural_gas_2015 = " %20.6f f3
* f4 = hr_natural_gas_2025; expected 7.781
quietly summarize value if role == "natural_gas2025"
assert r(N) == 1
scalar f4 = r(mean)
display "hr_natural_gas_2025 = " %20.6f f4
* f5 = hr_nuclear_2015; expected 10.458
quietly summarize value if role == "nuclear2015"
assert r(N) == 1
scalar f5 = r(mean)
display "hr_nuclear_2015 = " %20.6f f5
* f6 = hr_nuclear_2025; expected 10.443
quietly summarize value if role == "nuclear2025"
assert r(N) == 1
scalar f6 = r(mean)
display "hr_nuclear_2025 = " %20.6f f6
* f7 = hr_petroleum_2015; expected 10.687
quietly summarize value if role == "petroleum2015"
assert r(N) == 1
scalar f7 = r(mean)
display "hr_petroleum_2015 = " %20.6f f7
* f8 = hr_petroleum_2025; expected 10.969
quietly summarize value if role == "petroleum2025"
assert r(N) == 1
scalar f8 = r(mean)
display "hr_petroleum_2025 = " %20.6f f8
