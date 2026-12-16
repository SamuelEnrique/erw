* Reprint the figures of question q800 of chain 920 from q800.csv (Stata; not run here).
* Which state's balancing authorities cover the most counties, and which county lies in the most?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q800.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
