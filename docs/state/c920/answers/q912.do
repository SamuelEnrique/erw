* Reprint the figures of question q912 of chain 920 from q912.csv (Stata; not run here).
* Which two neighbouring grids traded the most power in 2026 so far?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q912.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
