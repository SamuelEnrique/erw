* Reprint the figures of question q789 of chain 920 from q789.csv (Stata; not run here).
* Where in Texas did power sell furthest below the hub price over the latest year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q789.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
