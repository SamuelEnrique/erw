* Reprint the figures of question q1483 of chain 920 from q1483.csv (Stata; not run here).
* How much did ERCOT's reserve price adders add on average to its real-time price from 1 to 12 December 2026, against the same days of each year from 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1483.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
