* Reprint the figures of question q1462 of chain 920 from q1462.csv (Stata; not run here).
* How much of California's grid supply came from imports from 1 to 15 December 2026, against the same days of 2025?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1462.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
