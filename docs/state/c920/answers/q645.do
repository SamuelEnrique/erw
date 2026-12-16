* Reprint the figures of question q645 of chain 920 from q645.csv (Stata; not run here).
* How much solar power can Texas's grid count on, on the shortest day of the year against the longest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q645.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = days; expected 77.0
quietly summarize value if role == "d"
scalar f1 = r(N)
display "days = " %20.6f f1
* f2 = first7_mean_mwh; expected 257741.50857142857
quietly summarize value if role == "f7"
scalar f2 = r(mean)
display "first7_mean_mwh = " %20.6f f2
* f3 = last7_mean_mwh; expected 165586.17857142858
quietly summarize value if role == "l7"
scalar f3 = r(mean)
display "last7_mean_mwh = " %20.6f f3
* f4 = max_day; expected 2026-10-10
quietly summarize value if role == "d"
levelsof label if role == "d" & value == r(max), local(f4) clean
display "max_day = `f4'"
* f5 = max_mwh; expected 297207.21
quietly summarize value if role == "d"
scalar f5 = r(max)
display "max_mwh = " %20.6f f5
* f6 = min_day; expected 2026-11-15
quietly summarize value if role == "d"
levelsof label if role == "d" & value == r(min), local(f6) clean
display "min_day = `f6'"
* f7 = min_mwh; expected 74256.49
quietly summarize value if role == "d"
scalar f7 = r(min)
display "min_mwh = " %20.6f f7
* f8 = last7_on_first7_pct; expected -35.754943202895376
scalar f8 = (f3/f2-1)*100
display "last7_on_first7_pct = " %20.6f f8
