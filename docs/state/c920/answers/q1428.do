* Reprint the figures of question q1428 of chain 920 from q1428.csv (Stata; not run here).
* In how many states did more electricity come in from other states than go out to them in 2024, against 2014 and 2004?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1428.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
