* Reprint the figures of question q1495 of chain 920 from q1495.csv (Stata; not run here).
* Of the petroleum products EIA lists, which grew the most in barrels a day from January to July 2026 against the same months of 2019, and which fell the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1495.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
