* Reprint the figures of question q1403 of chain 920 from q1403.csv (Stata; not run here).
* In how many states (DC counted) did the federal government declare a major disaster from 1 January to 17 October 2026, against the same days of each year from 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1403.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
