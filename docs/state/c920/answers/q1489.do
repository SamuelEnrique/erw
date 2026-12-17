* Reprint the figures of question q1489 of chain 920 from q1489.csv (Stata; not run here).
* In how many states did coal make more electricity than natural gas from January to September 2026, against the same months of 2008 and of 2016?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1489.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
