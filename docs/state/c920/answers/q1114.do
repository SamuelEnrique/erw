* Reprint the figures of question q1114 of chain 920 from q1114.csv (Stata; not run here).
* Which dam that makes no power could make the most, in Oak Ridge National Laboratory's list?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1114.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
