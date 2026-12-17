* Reprint the figures of question q1439 of chain 920 from q1439.csv (Stata; not run here).
* In how many of EIA's 13 regions did the day-ahead demand forecast miss by 5% or more on at least one day from 1 to 14 December 2026, against the same days of 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q1439.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
