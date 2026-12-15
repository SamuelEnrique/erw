* Reprint the figures of question q159 of chain 920 from q159.csv (Stata; not run here).
* Was last winter colder than the one before, counted in heating degree days?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q159.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = w25; expected 2415.0
quietly summarize value if role == "w25"
scalar f1 = r(sum)
display "w25 = " %20.6f f1
* f2 = w26; expected 2362.0
quietly summarize value if role == "w26"
scalar f2 = r(sum)
display "w26 = " %20.6f f2
* f3 = pct; expected -2.194616977225672
scalar f3 = (f2/f1-1)*100
display "pct = " %20.6f f3
* f4 = d25; expected 90.0
quietly summarize value if role == "w25"
scalar f4 = r(N)
display "d25 = " %20.6f f4
* f5 = d26; expected 90.0
quietly summarize value if role == "w26"
scalar f5 = r(N)
display "d26 = " %20.6f f5
* f6 = cold26; expected 41.0
quietly summarize value if role == "w26"
scalar f6 = r(max)
display "cold26 = " %20.6f f6
* f7 = cold26_day; expected 2026-01-24
quietly summarize value if role == "w26"
levelsof label if role == "w26" & value == r(max), local(f7) clean
display "cold26_day = `f7'"
* f8 = cold25; expected 44.0
quietly summarize value if role == "w25"
scalar f8 = r(max)
display "cold25 = " %20.6f f8
* f9 = cold25_day; expected 2025-01-21
quietly summarize value if role == "w25"
levelsof label if role == "w25" & value == r(max), local(f9) clean
display "cold25_day = `f9'"
