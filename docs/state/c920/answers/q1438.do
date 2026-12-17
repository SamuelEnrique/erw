* Reprint the figures of question q1438 of chain 920 from q1438.csv (Stata; not run here).
* In how many of EIA's 13 regions was electricity demand from 1 to 14 December 2026 higher than in the same days of 2025, and of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1438.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
