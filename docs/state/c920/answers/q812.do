* Reprint the figures of question q812 of chain 920 from q812.csv (Stata; not run here).
* In which state do the most homes have their own solar panels, as a share of homes?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q812.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
