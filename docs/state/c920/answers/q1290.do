* Reprint the figures of question q1290 of chain 920 from q1290.csv (Stata; not run here).
* Which American grid has the most power plants planned to start running in 2027, in EIA's list of September 2026, and of which kind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1290.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
