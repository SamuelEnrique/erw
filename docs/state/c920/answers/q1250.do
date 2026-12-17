* Reprint the figures of question q1250 of chain 920 from q1250.csv (Stata; not run here).
* In which month from January to July 2026 did America's refineries run hardest, and how hard against the same month of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1250.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
