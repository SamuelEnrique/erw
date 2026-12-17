* Reprint the figures of question q760 of chain 920 from q760.csv (Stata; not run here).
* Which energy stories drew the most attention in the weeks of December held?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q760.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
