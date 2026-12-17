* Reprint the figures of question q1013 of chain 920 from q1013.csv (Stata; not run here).
* How much coal did America's power plants hold at the end of July 2026, against the end of July of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1013.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
