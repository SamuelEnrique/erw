* Reprint the figures of question q616 of chain 920 from q616.csv (Stata; not run here).
* How much of the electricity Tajikistan makes does it sell abroad?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q616.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = exports_mwh_2015; expected 1400000.0
quietly summarize value if role == "ex_2015"
assert r(N) == 1
scalar f1 = r(mean)
display "exports_mwh_2015 = " %20.6f f1
* f2 = output_mwh_2015; expected 17200000.0
quietly summarize value if role == "out_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "output_mwh_2015 = " %20.6f f2
* f3 = imports_mwh_2015; expected 60000.0
quietly summarize value if role == "imp_2015"
assert r(N) == 1
scalar f3 = r(mean)
display "imports_mwh_2015 = " %20.6f f3
* f4 = exports_share_pct_2015; expected 8.13953488372093
scalar f4 = f1/f2*100
display "exports_share_pct_2015 = " %20.6f f4
* f5 = exports_mwh_2025; expected 5400000.0
quietly summarize value if role == "ex_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "exports_mwh_2025 = " %20.6f f5
* f6 = output_mwh_2025; expected 24000000.0
quietly summarize value if role == "out_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "output_mwh_2025 = " %20.6f f6
* f7 = imports_mwh_2025; expected 2700000.0
quietly summarize value if role == "imp_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "imports_mwh_2025 = " %20.6f f7
* f8 = exports_share_pct_2025; expected 22.5
scalar f8 = f5/f6*100
display "exports_share_pct_2025 = " %20.6f f8
* f9 = max_exports_year; expected 1993
quietly summarize value if role == "ex_y"
levelsof label if role == "ex_y" & value == r(max), local(f9) clean
display "max_exports_year = `f9'"
* f10 = max_exports_mwh; expected 6300000.0
quietly summarize value if role == "ex_y"
scalar f10 = r(max)
display "max_exports_mwh = " %20.6f f10
