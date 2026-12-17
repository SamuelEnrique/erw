* Reprint the figures of question q1433 of chain 920 from q1433.csv (Stata; not run here).
* Of the small utilities filing EIA's short form, how many offered a time-based rate in 2025, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1433.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
