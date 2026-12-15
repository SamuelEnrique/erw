* Reprint the figures of question q45 of chain 920 from q45.csv (Stata; not run here).
* What does natural gas cost at the wholesale hub now, against a year ago?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q45.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec26_usd; expected 2.875
quietly summarize value if role == "dec26"
scalar f1 = r(mean)
display "dec26_usd = " %20.6f f1
* f2 = dec25_usd; expected 5.006666666666667
quietly summarize value if role == "dec25"
scalar f2 = r(mean)
display "dec25_usd = " %20.6f f2
* f3 = dec_pct; expected -42.57656458055925
scalar f3 = (f1/f2-1)*100
display "dec_pct = " %20.6f f3
* f4 = y26_usd; expected 3.386059322033898
quietly summarize value if role == "y26"
scalar f4 = r(mean)
display "y26_usd = " %20.6f f4
* f5 = y25_usd; expected 3.4896551724137934
quietly summarize value if role == "y25"
scalar f5 = r(mean)
display "y25_usd = " %20.6f f5
* f6 = y26_max_usd; expected 30.72
quietly summarize value if role == "y26"
scalar f6 = r(max)
display "y26_max_usd = " %20.6f f6
* f7 = y26_max_day; expected 2026-01-23
quietly summarize value if role == "y26"
levelsof label if role == "y26" & value == r(max), local(f7) clean
display "y26_max_day = `f7'"
