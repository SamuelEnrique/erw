* Reprint the figures of question q1086 of chain 920 from q1086.csv (Stata; not run here).
* How much gasoline did America hold in its tanks at the end of July 2026, against the end of July of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1086.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
