* Reprint the figures of question q1402 of chain 920 from q1402.csv (Stata; not run here).
* In how many states did a wildfire that burned 10,000 acres or more start from 1 January to 21 October 2026, against the same days of each year from 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1402.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
