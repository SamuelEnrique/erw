* Reprint the figures of question q940 of chain 920 from q940.csv (Stata; not run here).
* Which single transmission project does ERCOT expect to finish in 2027 at the highest cost?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q940.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
