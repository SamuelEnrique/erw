* Reprint the figures of question q713 of chain 920 from q713.csv (Stata; not run here).
* Does California's grid declare more emergencies in winter or in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q713.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
