* Reprint the figures of question q122 of chain 920 from q122.csv (Stata; not run here).
* What did natural gas cost at the main US trading hub in 2026, against 2025, and what was its dearest day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q122.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hh26; expected 3.386059322033898
quietly summarize value if role == "hh26"
scalar f1 = r(mean)
display "hh26 = " %20.6f f1
* f2 = hh25; expected 3.4896551724137934
quietly summarize value if role == "hh25"
scalar f2 = r(mean)
display "hh25 = " %20.6f f2
* f3 = hh_pct; expected -2.9686557915187373
scalar f3 = (f1/f2-1)*100
display "hh_pct = " %20.6f f3
* f4 = hh_max26; expected 30.72
quietly summarize value if role == "hh26"
scalar f4 = r(max)
display "hh_max26 = " %20.6f f4
* f5 = hh_max26_day; expected 2026-01-23
quietly summarize value if role == "hh26"
levelsof label if role == "hh26" & value == r(max), local(f5) clean
display "hh_max26_day = `f5'"
* f6 = hh_min26; expected 2.42
quietly summarize value if role == "hh26"
scalar f6 = r(min)
display "hh_min26 = " %20.6f f6
* f7 = hh_min26_day; expected 2026-10-30
quietly summarize value if role == "hh26"
levelsof label if role == "hh26" & value == r(min), local(f7) clean
display "hh_min26_day = `f7'"
* f8 = hh_max25; expected 9.86
quietly summarize value if role == "hh25"
scalar f8 = r(max)
display "hh_max25 = " %20.6f f8
* f9 = hh_max25_day; expected 2025-01-17
quietly summarize value if role == "hh25"
levelsof label if role == "hh25" & value == r(max), local(f9) clean
display "hh_max25_day = `f9'"
* f10 = hh_days26; expected 236.0
quietly summarize value if role == "hh26"
scalar f10 = r(N)
display "hh_days26 = " %20.6f f10
