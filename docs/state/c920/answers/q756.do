* Reprint the figures of question q756 of chain 920 from q756.csv (Stata; not run here).
* Which metro area grew fastest in people in the latest year held, and by how many?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q756.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
