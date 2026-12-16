* Reprint the figures of question q757 of chain 920 from q757.csv (Stata; not run here).
* Which state has the most electricity distribution systems listed, and how many utilities run them?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q757.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
