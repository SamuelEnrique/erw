* Reprint the figures of question q37 of chain 920 from q37.csv (Stata; not run here).
* What was the hottest month of the year, and did it bring the year's busiest hour on the grid?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q37.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hottest_2026_f; expected 76.91
quietly summarize value if role == "y2026"
scalar f1 = r(max)
display "hottest_2026_f = " %20.6f f1
* f2 = hottest_2026_month; expected 2026-07
quietly summarize value if role == "y2026"
levelsof label if role == "y2026" & value == r(max), local(f2) clean
display "hottest_2026_month = `f2'"
* f3 = jul2026_normal_f; expected 73.59
quietly summarize value if role == "normal_2026-07"
assert r(N) == 1
scalar f3 = r(mean)
display "jul2026_normal_f = " %20.6f f3
* f4 = above_normal_f; expected 3.319999999999993
scalar f4 = f1-f3
display "above_normal_f = " %20.6f f4
* f5 = hottest_july_f; expected 76.91
quietly summarize value if role == "jul_2026"
scalar f5 = r(max)
display "hottest_july_f = " %20.6f f5
* f6 = hottest_2025_f; expected 75.42
quietly summarize value if role == "y2025"
scalar f6 = r(max)
display "hottest_2025_f = " %20.6f f6
