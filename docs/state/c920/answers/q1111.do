* Reprint the figures of question q1111 of chain 920 from q1111.csv (Stata; not run here).
* Which is the oldest hydropower unit still in operation in America, in Oak Ridge National Laboratory's list of 2026, and how many units are 100 years old or more?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1111.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
