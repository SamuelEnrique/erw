* Reprint the figures of question q653 of chain 920 from q653.csv (Stata; not run here).
* Does Austria bring in more electricity than it sends out, and how has that changed in twenty years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q653.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ex2004; expected 13548269.552
quietly summarize value if role == "ex2004"
assert r(N) == 1
scalar f1 = r(mean)
display "ex2004 = " %20.6f f1
* f2 = im2004; expected 16628570.049
quietly summarize value if role == "im2004"
assert r(N) == 1
scalar f2 = r(mean)
display "im2004 = " %20.6f f2
* f3 = net_exports_mwh_2004; expected -3080300.4970000014
scalar f3 = f1-f2
display "net_exports_mwh_2004 = " %20.6f f3
* f4 = ex2023; expected 21621980.325
quietly summarize value if role == "ex2023"
assert r(N) == 1
scalar f4 = r(mean)
display "ex2023 = " %20.6f f4
* f5 = im2023; expected 21550340.514
quietly summarize value if role == "im2023"
assert r(N) == 1
scalar f5 = r(mean)
display "im2023 = " %20.6f f5
* f6 = net_exports_mwh_2023; expected 71639.81100000069
scalar f6 = f4-f5
display "net_exports_mwh_2023 = " %20.6f f6
* f7 = ex2024; expected 25702784.297
quietly summarize value if role == "ex2024"
assert r(N) == 1
scalar f7 = r(mean)
display "ex2024 = " %20.6f f7
* f8 = im2024; expected 18922952.203
quietly summarize value if role == "im2024"
assert r(N) == 1
scalar f8 = r(mean)
display "im2024 = " %20.6f f8
* f9 = net_exports_mwh_2024; expected 6779832.093999997
scalar f9 = f7-f8
display "net_exports_mwh_2024 = " %20.6f f9
* f10 = imports_mwh_2024; expected 18922952.203
scalar f10 = f8*1
display "imports_mwh_2024 = " %20.6f f10
* f11 = exports_mwh_2024; expected 25702784.297
scalar f11 = f7*1
display "exports_mwh_2024 = " %20.6f f11
