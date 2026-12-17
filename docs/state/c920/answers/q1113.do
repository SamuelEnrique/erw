* Reprint the figures of question q1113 of chain 920 from q1113.csv (Stata; not run here).
* Which state has the most pumped storage hydropower in development, in Oak Ridge National Laboratory's list of 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1113.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
