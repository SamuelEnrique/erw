* Reprint the figures of question q1431 of chain 920 from q1431.csv (Stata; not run here).
* Into how many states could more natural gas flow by pipeline from other states in 2025 than in 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1431.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
