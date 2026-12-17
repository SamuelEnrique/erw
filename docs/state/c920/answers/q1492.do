* Reprint the figures of question q1492 of chain 920 from q1492.csv (Stata; not run here).
* In how many states did power plants burn more natural gas than all other users together in 2024, against 2004?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1492.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
