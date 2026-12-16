* Reprint the figures of question q379 of chain 920 from q379.csv (Stata; not run here).
* Did Britain burn any coal to make electricity in 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q379.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coal_2012; expected 399257900.0
quietly summarize value if role == "coal2012"
assert r(N) == 1
scalar f1 = r(mean)
display "coal_2012 = " %20.6f f1
* f2 = all_2012; expected 898183737.0
quietly summarize value if role == "tot2012"
assert r(N) == 1
scalar f2 = r(mean)
display "all_2012 = " %20.6f f2
* f3 = coal_share_2012; expected 44.45169552207112
scalar f3 = f1/f2*100
display "coal_share_2012 = " %20.6f f3
* f4 = coal_2024; expected 4889252.0
quietly summarize value if role == "coal2024"
assert r(N) == 1
scalar f4 = r(mean)
display "coal_2024 = " %20.6f f4
* f5 = all_2024; expected 539581991.0
quietly summarize value if role == "tot2024"
assert r(N) == 1
scalar f5 = r(mean)
display "all_2024 = " %20.6f f5
* f6 = coal_share_2024; expected 0.9061184549430227
scalar f6 = f4/f5*100
display "coal_share_2024 = " %20.6f f6
* f7 = coal_2025; expected 0.0
quietly summarize value if role == "coal2025"
assert r(N) == 1
scalar f7 = r(mean)
display "coal_2025 = " %20.6f f7
* f8 = all_2025; expected 545071351.0
quietly summarize value if role == "tot2025"
assert r(N) == 1
scalar f8 = r(mean)
display "all_2025 = " %20.6f f8
* f9 = coal_share_2025; expected 0.0
scalar f9 = f7/f8*100
display "coal_share_2025 = " %20.6f f9
* f10 = coal_max; expected 417982200.0
quietly summarize value if role == "coal_all"
scalar f10 = r(max)
display "coal_max = " %20.6f f10
* f11 = coal_max_year; expected 2006
quietly summarize value if role == "coal_all"
levelsof label if role == "coal_all" & value == r(max), local(f11) clean
display "coal_max_year = `f11'"
* f12 = gas_2025; expected 192195054.0
quietly summarize value if role == "gas2025"
assert r(N) == 1
scalar f12 = r(mean)
display "gas_2025 = " %20.6f f12
* f13 = gas_2012; expected 216550600.0
quietly summarize value if role == "gas2012"
assert r(N) == 1
scalar f13 = r(mean)
display "gas_2012 = " %20.6f f13
