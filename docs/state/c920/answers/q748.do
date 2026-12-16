* Reprint the figures of question q748 of chain 920 from q748.csv (Stata; not run here).
* What is the highest hour of demand so far this December in any piece of a big grid, against its highest hour of last summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q748.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
