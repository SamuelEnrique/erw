* Reprint the figures of question q1481 of chain 920 from q1481.csv (Stata; not run here).
* In how many of the balancing authorities EIA-930 holds was the busiest hour of 1 to 15 December 2026 higher than the busiest hour of the same days of every year from 2018?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1481.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
