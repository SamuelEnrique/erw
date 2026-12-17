* Reprint the figures of question q1461 of chain 920 from q1461.csv (Stata; not run here).
* What did day-ahead power cost on average at ERCOT's hub average from 1 to 15 December 2026, against the same days of each year from 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1461.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
