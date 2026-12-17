* Reprint the figures of question q703 of chain 920 from q703.csv (Stata; not run here).
* Which Christmas Day of those held was the coldest where Texas's grid measures its weather?
* The csv's first 30 lines are its provenance comment; its header is line 31.
import delimited using "q703.csv", clear varnames(31) rowrange(32) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coldest_day; expected 2022-12-25
quietly summarize value if role == "xm"
levelsof label if role == "xm" & value == r(min), local(f1) clean
display "coldest_day = `f1'"
* f2 = warmest_day; expected 2021-12-25
quietly summarize value if role == "xm"
levelsof label if role == "xm" & value == r(max), local(f2) clean
display "warmest_day = `f2'"
* f3 = coldest_mean_f; expected 36.49745765218919
quietly summarize value if role == "xm"
scalar f3 = r(min)
display "coldest_mean_f = " %20.6f f3
* f4 = warmest_mean_f; expected 70.3441913373919
quietly summarize value if role == "xm"
scalar f4 = r(max)
display "warmest_mean_f = " %20.6f f4
* f5 = years_held; expected 8.0
quietly summarize value if role == "xm"
scalar f5 = r(N)
display "years_held = " %20.6f f5
