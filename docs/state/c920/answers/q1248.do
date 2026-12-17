* Reprint the figures of question q1248 of chain 920 from q1248.csv (Stata; not run here).
* Which state added the most room to store natural gas from July 2016 to July 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1248.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
