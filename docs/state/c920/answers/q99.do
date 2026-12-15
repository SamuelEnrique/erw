* Reprint the figures of question q99 of chain 920 from q99.csv (Stata; not run here).
* How often this year did Texas's real-time price pass $1,000, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q99.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rt25_days; expected 5.0
quietly summarize value if role == "rt25_k"
scalar f1 = r(N)
display "rt25_days = " %20.6f f1
* f2 = rt25_max; expected 3553.1
quietly summarize value if role == "rt25"
scalar f2 = r(max)
display "rt25_max = " %20.6f f2
* f3 = rt25_max_day; expected 2025-04-07
quietly summarize value if role == "rt25"
levelsof label if role == "rt25" & value == r(max), local(f3) clean
display "rt25_max_day = `f3'"
* f4 = rt25_n; expected 347.0
quietly summarize value if role == "rt25"
scalar f4 = r(N)
display "rt25_n = " %20.6f f4
* f5 = rt26_days; expected 2.0
quietly summarize value if role == "rt26_k"
scalar f5 = r(N)
display "rt26_days = " %20.6f f5
* f6 = rt26_max; expected 1281.45
quietly summarize value if role == "rt26"
scalar f6 = r(max)
display "rt26_max = " %20.6f f6
* f7 = rt26_max_day; expected 2026-01-28
quietly summarize value if role == "rt26"
levelsof label if role == "rt26" & value == r(max), local(f7) clean
display "rt26_max_day = `f7'"
* f8 = rt26_n; expected 347.0
quietly summarize value if role == "rt26"
scalar f8 = r(N)
display "rt26_n = " %20.6f f8
* f9 = da25_max; expected 813.12
quietly summarize value if role == "da25"
scalar f9 = r(max)
display "da25_max = " %20.6f f9
* f10 = da25_max_day; expected 2025-02-20
quietly summarize value if role == "da25"
levelsof label if role == "da25" & value == r(max), local(f10) clean
display "da25_max_day = `f10'"
* f11 = da25_n; expected 347.0
quietly summarize value if role == "da25"
scalar f11 = r(N)
display "da25_n = " %20.6f f11
* f12 = da26_days; expected 2.0
quietly summarize value if role == "da26_k"
scalar f12 = r(N)
display "da26_days = " %20.6f f12
* f13 = da26_max; expected 1817.08
quietly summarize value if role == "da26"
scalar f13 = r(max)
display "da26_max = " %20.6f f13
* f14 = da26_max_day; expected 2026-01-26
quietly summarize value if role == "da26"
levelsof label if role == "da26" & value == r(max), local(f14) clean
display "da26_max_day = `f14'"
* f15 = da26_n; expected 345.0
quietly summarize value if role == "da26"
scalar f15 = r(N)
display "da26_n = " %20.6f f15
