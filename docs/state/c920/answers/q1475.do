* Reprint the figures of question q1475 of chain 920 from q1475.csv (Stata; not run here).
* In how many states did employment in nonresidential building construction grow 25% or more from 2012 to 2023, and where the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1475.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
