* Reprint the figures of question q171 of chain 920 from q171.csv (Stata; not run here).
* How many of the country's nuclear reactors are older than 50 years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q171.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n; expected 96.0
quietly summarize value if role == "yr"
scalar f1 = r(N)
display "n = " %20.6f f1
* f2 = n_old; expected 35.0
quietly summarize value if role == "old"
scalar f2 = r(N)
display "n_old = " %20.6f f2
* f3 = old_share; expected 36.45833333333333
scalar f3 = f2/f1*100
display "old_share = " %20.6f f3
* f4 = mean_year; expected 1981.5208333333333
quietly summarize value if role == "yr"
scalar f4 = r(mean)
display "mean_year = " %20.6f f4
* f5 = oldest; expected 1969.0
quietly summarize value if role == "yr"
scalar f5 = r(min)
display "oldest = " %20.6f f5
* f6 = oldest_at; expected Nine Mile Point Nuclear Station; NY
quietly summarize value if role == "yr"
levelsof label if role == "yr" & value == r(min), local(f6) clean
display "oldest_at = `f6'"
* f7 = newest; expected 2024.0
quietly summarize value if role == "yr"
scalar f7 = r(max)
display "newest = " %20.6f f7
* f8 = newest_at; expected Vogtle; GA
quietly summarize value if role == "yr"
levelsof label if role == "yr" & value == r(max), local(f8) clean
display "newest_at = `f8'"
* f9 = mw; expected 103698.4
quietly summarize value if role == "mw"
scalar f9 = r(sum)
display "mw = " %20.6f f9
* f10 = mw_old; expected 32061.6
quietly summarize value if role == "mw_old"
scalar f10 = r(sum)
display "mw_old = " %20.6f f10
* f11 = mw_old_share; expected 30.918124098346745
scalar f11 = f10/f9*100
display "mw_old_share = " %20.6f f11
