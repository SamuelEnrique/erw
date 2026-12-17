* Reprint the figures of question q1482 of chain 920 from q1482.csv (Stata; not run here).
* How much power did New England take from Canada on average from 1 to 14 December 2026, against the same days of each year from 2018?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1482.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
