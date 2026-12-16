* Reprint the figures of question q416 of chain 920 from q416.csv (Stata; not run here).
* Do the country's power and gas utilities make more in winter or in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q416.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = i_utilities_2025; expected 107.8237
quietly summarize value if role == "utilities2025"
assert r(N) == 1
scalar f1 = r(mean)
display "i_utilities_2025 = " %20.6f f1
* f2 = i_utilities_2026; expected 117.2504
quietly summarize value if role == "utilities2026"
assert r(N) == 1
scalar f2 = r(mean)
display "i_utilities_2026 = " %20.6f f2
* f3 = change_utilities; expected 8.742697570200232
scalar f3 = (f2/f1-1)*100
display "change_utilities = " %20.6f f3
* f4 = i_all_industry_2025; expected 101.668
quietly summarize value if role == "all_industry2025"
assert r(N) == 1
scalar f4 = r(mean)
display "i_all_industry_2025 = " %20.6f f4
* f5 = i_all_industry_2026; expected 103.9506
quietly summarize value if role == "all_industry2026"
assert r(N) == 1
scalar f5 = r(mean)
display "i_all_industry_2026 = " %20.6f f5
* f6 = change_all_industry; expected 2.2451508832670886
scalar f6 = (f5/f4-1)*100
display "change_all_industry = " %20.6f f6
* f7 = i_electric_2025; expected 107.1935
quietly summarize value if role == "electric2025"
assert r(N) == 1
scalar f7 = r(mean)
display "i_electric_2025 = " %20.6f f7
* f8 = i_electric_2026; expected 117.451
quietly summarize value if role == "electric2026"
assert r(N) == 1
scalar f8 = r(mean)
display "i_electric_2026 = " %20.6f f8
* f9 = change_electric; expected 9.569143651434086
scalar f9 = (f8/f7-1)*100
display "change_electric = " %20.6f f9
* f10 = i_gas_2025; expected 111.382
quietly summarize value if role == "gas2025"
assert r(N) == 1
scalar f10 = r(mean)
display "i_gas_2025 = " %20.6f f10
* f11 = i_gas_2026; expected 114.8076
quietly summarize value if role == "gas2026"
assert r(N) == 1
scalar f11 = r(mean)
display "i_gas_2026 = " %20.6f f11
* f12 = change_gas; expected 3.0755418290208336
scalar f12 = (f11/f10-1)*100
display "change_gas = " %20.6f f12
