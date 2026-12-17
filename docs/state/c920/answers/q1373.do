* Reprint the figures of question q1373 of chain 920 from q1373.csv (Stata; not run here).
* In how many states did at least one new wind turbine enter service in 2025, against 2015, in the US wind turbine database of October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1373.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
