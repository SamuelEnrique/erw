* Reprint the figures of question q434 of chain 920 from q434.csv (Stata; not run here).
* How much oil is held in the tanks at Cushing, Oklahoma, going into this winter, against the years before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q434.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = kbbl_jul_2026; expected 21337.0
quietly summarize value if role == "j2026"
assert r(N) == 1
scalar f1 = r(mean)
display "kbbl_jul_2026 = " %20.6f f1
* f2 = kbbl_jul_2025; expected 22287.0
quietly summarize value if role == "j2025"
assert r(N) == 1
scalar f2 = r(mean)
display "kbbl_jul_2025 = " %20.6f f2
* f3 = julys; expected 23.0
quietly summarize value if role == "jul"
scalar f3 = r(N)
display "julys = " %20.6f f3
* f4 = kbbl_jul_max; expected 64625.0
quietly summarize value if role == "jul"
scalar f4 = r(max)
display "kbbl_jul_max = " %20.6f f4
* f5 = kbbl_jul_min; expected 14853.0
quietly summarize value if role == "jul"
scalar f5 = r(min)
display "kbbl_jul_min = " %20.6f f5
* f6 = jul_max_month; expected 2016-07
quietly summarize value if role == "jul"
levelsof label if role == "jul" & value == r(max), local(f6) clean
display "jul_max_month = `f6'"
* f7 = jul_min_month; expected 2004-07
quietly summarize value if role == "jul"
levelsof label if role == "jul" & value == r(min), local(f7) clean
display "jul_min_month = `f7'"
