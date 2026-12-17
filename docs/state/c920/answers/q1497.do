* Reprint the figures of question q1497 of chain 920 from q1497.csv (Stata; not run here).
* Of the requests that entered America's interconnection queues in 2015, what share had begun operating by the end of 2025, against those of 2010 and of 2018?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1497.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
