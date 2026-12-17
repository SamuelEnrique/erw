* Reprint the figures of question q396 of chain 920 from q396.csv (Stata; not run here).
* How old is the average American hydroelectric dam, and how many were built this century?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q396.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean_first_year; expected 1961.887245841035
quietly summarize value if role == "fy"
scalar f1 = r(mean)
display "mean_first_year = " %20.6f f1
* f2 = plants_dated; expected 2164.0
quietly summarize value if role == "fy"
scalar f2 = r(N)
display "plants_dated = " %20.6f f2
* f3 = plants_since_2000; expected 202.0
quietly summarize value if role == "since2000"
scalar f3 = r(N)
display "plants_since_2000 = " %20.6f f3
* f4 = mw_since_2000; expected 1115.84582
quietly summarize value if role == "mw2000"
scalar f4 = r(sum)
display "mw_since_2000 = " %20.6f f4
* f5 = mw_dated; expected 102728.39995
quietly summarize value if role == "mw_all"
scalar f5 = r(sum)
display "mw_dated = " %20.6f f5
* f6 = mw_share_since_2000; expected 1.0862096757499433
scalar f6 = f4/f5*100
display "mw_share_since_2000 = " %20.6f f6
* f7 = plants_share_since_2000; expected 9.33456561922366
scalar f7 = f3/f2*100
display "plants_share_since_2000 = " %20.6f f7
