* Reprint the figures of question q1323 of chain 920 from q1323.csv (Stata; not run here).
* In how many states did the number of homes with natural gas service fall from 2014 to 2024?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1323.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
