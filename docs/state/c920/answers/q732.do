* Reprint the figures of question q732 of chain 920 from q732.csv (Stata; not run here).
* Is the ERW's own price forecast further off in winter than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q732.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
