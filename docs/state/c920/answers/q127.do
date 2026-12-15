* Reprint the figures of question q127 of chain 920 from q127.csv (Stata; not run here).
* How much more electricity did the country use on the busiest day of last winter than on an ordinary winter day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q127.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = max_mwh; expected 14499670.0
quietly summarize value if role == "day"
scalar f1 = r(max)
display "max_mwh = " %20.6f f1
* f2 = max_day; expected 2026-01-27
quietly summarize value if role == "day"
levelsof label if role == "day" & value == r(max), local(f2) clean
display "max_day = `f2'"
* f3 = median_mwh; expected 11938180.0
quietly summarize value if role == "mid"
scalar f3 = r(mean)
display "median_mwh = " %20.6f f3
* f4 = max_vs_median_pct; expected 21.456285631478167
scalar f4 = (f1/f3-1)*100
display "max_vs_median_pct = " %20.6f f4
* f5 = min_mwh; expected 9992574.0
quietly summarize value if role == "day"
scalar f5 = r(min)
display "min_mwh = " %20.6f f5
* f6 = min_day; expected 2025-12-25
quietly summarize value if role == "day"
levelsof label if role == "day" & value == r(min), local(f6) clean
display "min_day = `f6'"
* f7 = days; expected 90.0
quietly summarize value if role == "day"
scalar f7 = r(N)
display "days = " %20.6f f7
