* Reprint the figures of question q1346 of chain 920 from q1346.csv (Stata; not run here).
* In how many states did the number of homes buying electricity grow by a tenth or more from September 2019 to September 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1346.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
