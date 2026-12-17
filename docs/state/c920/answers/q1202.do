* Reprint the figures of question q1202 of chain 920 from q1202.csv (Stata; not run here).
* How much of America's commercial floor space was heated mainly with natural gas in 2018, against electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1202.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
