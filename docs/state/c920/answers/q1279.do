* Reprint the figures of question q1279 of chain 920 from q1279.csv (Stata; not run here).
* Which Brazilian state has the most solar capacity in ANEEL's register of October 2026, and how much of Brazil's solar is it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1279.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
