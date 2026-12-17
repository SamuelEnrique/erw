* Reprint the figures of question q1499 of chain 920 from q1499.csv (Stata; not run here).
* How many of the coal-burning boilers in EIA-860's list for 2025 went into service before 1970, and which state has the most of them?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1499.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
