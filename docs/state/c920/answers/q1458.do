* Reprint the figures of question q1458 of chain 920 from q1458.csv (Stata; not run here).
* On how many days from 1 January to 14 December 2026 did Texas's grid (ERCOT) send out more electricity than it took in, against the same days of each year from 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1458.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
