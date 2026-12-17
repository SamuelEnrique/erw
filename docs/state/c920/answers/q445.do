* Reprint the figures of question q445 of chain 920 from q445.csv (Stata; not run here).
* What does the government pay to borrow for ten years now, against a year ago and five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q445.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tcm_2y_now; expected 4.78
quietly summarize value if role == "tcm_2y_now"
assert r(N) == 1
scalar f1 = r(mean)
display "tcm_2y_now = " %20.6f f1
* f2 = tcm_2y_1y; expected 3.54
quietly summarize value if role == "tcm_2y_1y"
assert r(N) == 1
scalar f2 = r(mean)
display "tcm_2y_1y = " %20.6f f2
* f3 = tcm_2y_5y; expected 0.67
quietly summarize value if role == "tcm_2y_5y"
assert r(N) == 1
scalar f3 = r(mean)
display "tcm_2y_5y = " %20.6f f3
* f4 = tcm_10y_now; expected 4.93
quietly summarize value if role == "tcm_10y_now"
assert r(N) == 1
scalar f4 = r(mean)
display "tcm_10y_now = " %20.6f f4
* f5 = tcm_10y_1y; expected 4.13
quietly summarize value if role == "tcm_10y_1y"
assert r(N) == 1
scalar f5 = r(mean)
display "tcm_10y_1y = " %20.6f f5
* f6 = tcm_10y_5y; expected 1.48
quietly summarize value if role == "tcm_10y_5y"
assert r(N) == 1
scalar f6 = r(mean)
display "tcm_10y_5y = " %20.6f f6
* f7 = tcm_30y_now; expected 5.3
quietly summarize value if role == "tcm_30y_now"
assert r(N) == 1
scalar f7 = r(mean)
display "tcm_30y_now = " %20.6f f7
* f8 = tcm_30y_1y; expected 4.78
quietly summarize value if role == "tcm_30y_1y"
assert r(N) == 1
scalar f8 = r(mean)
display "tcm_30y_1y = " %20.6f f8
* f9 = tcm_30y_5y; expected 1.88
quietly summarize value if role == "tcm_30y_5y"
assert r(N) == 1
scalar f9 = r(mean)
display "tcm_30y_5y = " %20.6f f9
* f10 = tcm_10y_max; expected 5.31
quietly summarize value if role == "t10"
scalar f10 = r(max)
display "tcm_10y_max = " %20.6f f10
* f11 = tcm_10y_max_day; expected 2026-10-05
quietly summarize value if role == "t10"
levelsof label if role == "t10" & value == r(max), local(f11) clean
display "tcm_10y_max_day = `f11'"
* f12 = tcm_10y_min; expected 0.52
quietly summarize value if role == "t10"
scalar f12 = r(min)
display "tcm_10y_min = " %20.6f f12
* f13 = tcm_10y_min_day; expected 2020-08-04
quietly summarize value if role == "t10"
levelsof label if role == "t10" & value == r(min), local(f13) clean
display "tcm_10y_min_day = `f13'"
