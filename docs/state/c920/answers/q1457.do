* Reprint the figures of question q1457 of chain 920 from q1457.csv (Stata; not run here).
* How much electricity did California's grid (CAISO) take in from its neighbours from 1 to 14 December 2026, against the same days of each year from 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1457.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
