* Reprint the figures of question q1033 of chain 920 from q1033.csv (Stata; not run here).
* How much natural gas did America's salt caverns hold at the end of July 2026, against the end of July of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1033.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
