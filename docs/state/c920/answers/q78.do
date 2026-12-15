* Reprint the figures of question q78 of chain 920 from q78.csv (Stata; not run here).
* What was Texas's single dearest hour of power in 2026, and what was going on?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q78.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rt_2026_max; expected 1281.45
quietly summarize value if role == "rt_2026"
scalar f1 = r(max)
display "rt_2026_max = " %20.6f f1
* f2 = rt_2026_day; expected 2026-01-28
quietly summarize value if role == "rt_2026"
levelsof label if role == "rt_2026" & value == r(max), local(f2) clean
display "rt_2026_day = `f2'"
* f3 = rt_2025_max; expected 3553.1
quietly summarize value if role == "rt_2025"
scalar f3 = r(max)
display "rt_2025_max = " %20.6f f3
* f4 = rt_2025_day; expected 2025-04-07
quietly summarize value if role == "rt_2025"
levelsof label if role == "rt_2025" & value == r(max), local(f4) clean
display "rt_2025_day = `f4'"
* f5 = da_2026_max; expected 1817.08
quietly summarize value if role == "da_2026"
scalar f5 = r(max)
display "da_2026_max = " %20.6f f5
* f6 = da_2026_day; expected 2026-01-26
quietly summarize value if role == "da_2026"
levelsof label if role == "da_2026" & value == r(max), local(f6) clean
display "da_2026_day = `f6'"
* f7 = da_2025_max; expected 813.12
quietly summarize value if role == "da_2025"
scalar f7 = r(max)
display "da_2025_max = " %20.6f f7
* f8 = da_2025_day; expected 2025-02-20
quietly summarize value if role == "da_2025"
levelsof label if role == "da_2025" & value == r(max), local(f8) clean
display "da_2025_day = `f8'"
