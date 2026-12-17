* Reprint the figures of question q1082 of chain 920 from q1082.csv (Stata; not run here).
* Where the grid's weather is measured, which region had its warmest autumn of the years held, 1 September to 5 November 2026, against the same days since 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1082.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
