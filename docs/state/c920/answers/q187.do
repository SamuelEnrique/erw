* Reprint the figures of question q187 of chain 920 from q187.csv (Stata; not run here).
* Did the country burn more natural gas in one month of 2026 than in any month before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q187.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = max; expected 4051.564
quietly summarize value if role == "m"
scalar f1 = r(max)
display "max = " %20.6f f1
* f2 = max_m; expected 2025-01
quietly summarize value if role == "m"
levelsof label if role == "m" & value == r(max), local(f2) clean
display "max_m = `f2'"
* f3 = months; expected 644.0
quietly summarize value if role == "m"
scalar f3 = r(N)
display "months = " %20.6f f3
* f4 = max26; expected 3919.467
quietly summarize value if role == "m2026"
scalar f4 = r(max)
display "max26 = " %20.6f f4
* f5 = max26_m; expected 2026-01
quietly summarize value if role == "m2026"
levelsof label if role == "m2026" & value == r(max), local(f5) clean
display "max26_m = `f5'"
* f6 = max25; expected 4051.564
quietly summarize value if role == "m2025"
scalar f6 = r(max)
display "max25 = " %20.6f f6
* f7 = max25_m; expected 2025-01
quietly summarize value if role == "m2025"
levelsof label if role == "m2025" & value == r(max), local(f7) clean
display "max25_m = `f7'"
* f8 = jan_before; expected 4051.564
quietly summarize value if role == "jan"
scalar f8 = r(max)
display "jan_before = " %20.6f f8
* f9 = jan_before_m; expected 2025-01
quietly summarize value if role == "jan"
levelsof label if role == "jan" & value == r(max), local(f9) clean
display "jan_before_m = `f9'"
* f10 = pct_on_prev_jan_record; expected -3.260395244898018
scalar f10 = (f4/f8-1)*100
display "pct_on_prev_jan_record = " %20.6f f10
