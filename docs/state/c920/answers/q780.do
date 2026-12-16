* Reprint the figures of question q780 of chain 920 from q780.csv (Stata; not run here).
* Which source has the most known data faults the ERW records?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q780.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
