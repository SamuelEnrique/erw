* Reprint the figures of question q1440 of chain 920 from q1440.csv (Stata; not run here).
* In how many of EIA's 13 regions did wind make more electricity than coal from 1 to 15 December 2026, against the same days of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1440.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
