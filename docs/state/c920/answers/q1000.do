* Reprint the figures of question q1000 of chain 920 from q1000.csv (Stata; not run here).
* How hard did America's refineries run, as a share of their capacity, from January to July 2026, against the same months of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1000.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
