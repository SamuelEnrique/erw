* Reprint the figures of question q1407 of chain 920 from q1407.csv (Stata; not run here).
* In how many of ERCOT's eight weather zones was the busiest hour from January to November 2026 the highest of any year from 2015, and was ERCOT's own?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1407.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
