* Reprint the figures of question q795 of chain 920 from q795.csv (Stata; not run here).
* Which state is split among the most grids (balancing authorities)?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q795.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
