* Reprint the figures of question q985 of chain 920 from q985.csv (Stata; not run here).
* How much gasoline did America's refineries make from January to July 2026, against the same months of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q985.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
