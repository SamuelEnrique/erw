* Reprint the figures of question q1113 of chain 920 from q1113.csv (Stata; not run here).
* Which state has the most pumped storage hydropower in development, in Oak Ridge National Laboratory's list of 2026?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1113.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
