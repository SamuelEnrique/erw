* Reprint the figures of question q775 of chain 920 from q775.csv (Stata; not run here).
* Which wires company serves the most of ERCOT's price nodes?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q775.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
