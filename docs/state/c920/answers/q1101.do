* Reprint the figures of question q1101 of chain 920 from q1101.csv (Stata; not run here).
* What was the strongest geomagnetic storm from 1 January to 21 October 2026, and in how many years since 1932 was the year's strongest storm in the same days stronger?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1101.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
