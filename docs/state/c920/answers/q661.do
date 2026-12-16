* Reprint the figures of question q661 of chain 920 from q661.csv (Stata; not run here).
* How much less electricity did New York City use on Christmas Day 2025 than on an ordinary December weekday?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q661.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas_mwh; expected 122794.0
quietly summarize value if role == "x"
scalar f1 = r(sum)
display "xmas_mwh = " %20.6f f1
* f2 = xmas_hours; expected 24.0
quietly summarize value if role == "x"
scalar f2 = r(N)
display "xmas_hours = " %20.6f f2
* f3 = weekday_sum_mwh; expected 2148026.0
quietly summarize value if role == "wk"
scalar f3 = r(sum)
display "weekday_sum_mwh = " %20.6f f3
