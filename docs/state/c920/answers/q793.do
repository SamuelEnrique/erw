* Reprint the figures of question q793 of chain 920 from q793.csv (Stata; not run here).
* Which grid operator's queue of projects waiting to connect grew the most over the latest year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q793.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
