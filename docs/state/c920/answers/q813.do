* Reprint the figures of question q813 of chain 920 from q813.csv (Stata; not run here).
* Which region of Great Britain cut its electricity use the most since the earliest year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q813.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
