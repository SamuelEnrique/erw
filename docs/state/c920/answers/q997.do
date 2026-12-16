* Reprint the figures of question q997 of chain 920 from q997.csv (Stata; not run here).
* How many wind turbines were completed in the US in 2025, against each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q997.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
