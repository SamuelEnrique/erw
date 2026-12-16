* Reprint the figures of question q766 of chain 920 from q766.csv (Stata; not run here).
* Which December had the highest single hour of demand in the lower 48 states, and how near did it come to that year's summer peak?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q766.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
