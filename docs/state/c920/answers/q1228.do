* Reprint the figures of question q1228 of chain 920 from q1228.csv (Stata; not run here).
* Which kind of event cut power to the most American customers in 2025, against 2016?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1228.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
