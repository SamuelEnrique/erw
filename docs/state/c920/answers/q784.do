* Reprint the figures of question q784 of chain 920 from q784.csv (Stata; not run here).
* In which month does the sun give the lower 48 states their smallest share of power, and how small is it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q784.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
