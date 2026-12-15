* Reprint the figures of question q82 of chain 920 from q82.csv (Stata; not run here).
* In Florida, is the busiest hour of a winter day in the morning?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q82.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = w_days; expected 90.0
quietly summarize value if role == "w_all"
scalar f1 = r(N)
display "w_days = " %20.6f f1
* f2 = w_am_days; expected 21.0
quietly summarize value if role == "w_am"
scalar f2 = r(N)
display "w_am_days = " %20.6f f2
* f3 = w_pm_days; expected 69.0
quietly summarize value if role == "w_pm"
scalar f3 = r(N)
display "w_pm_days = " %20.6f f3
* f4 = w_am_share_pct; expected 23.333333333333332
scalar f4 = f2/f1*100
display "w_am_share_pct = " %20.6f f4
* f5 = w_max_mw; expected 26647.0
quietly summarize value if role == "w_all"
scalar f5 = r(max)
display "w_max_mw = " %20.6f f5
* f6 = w_max_hour; expected 2026-02-02 07:00
quietly summarize value if role == "w_all"
levelsof label if role == "w_all" & value == r(max), local(f6) clean
display "w_max_hour = `f6'"
* f7 = s_days; expected 92.0
quietly summarize value if role == "s_all"
scalar f7 = r(N)
display "s_days = " %20.6f f7
* f8 = s_pm_days2; expected 92.0
quietly summarize value if role == "s_pm"
scalar f8 = r(N)
display "s_pm_days2 = " %20.6f f8
* f9 = s_pm_days; expected 92.0
quietly summarize value if role == "s_pm"
scalar f9 = r(N)
display "s_pm_days = " %20.6f f9
* f10 = s_max_mw; expected 29959.0
quietly summarize value if role == "s_all"
scalar f10 = r(max)
display "s_max_mw = " %20.6f f10
* f11 = s_max_hour; expected 2026-08-17 16:00
quietly summarize value if role == "s_all"
levelsof label if role == "s_all" & value == r(max), local(f11) clean
display "s_max_hour = `f11'"
