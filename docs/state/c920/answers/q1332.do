* Reprint the figures of question q1332 of chain 920 from q1332.csv (Stata; not run here).
* In how many states do 1,000 wind turbines or more stand, in the US wind turbine database of October 2026, against those standing at the end of 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1332.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
