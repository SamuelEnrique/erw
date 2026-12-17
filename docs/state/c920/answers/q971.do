* Reprint the figures of question q971 of chain 920 from q971.csv (Stata; not run here).
* How much of America's nuclear capacity was out of service, on average, from 1 to 16 December 2026, against the same days of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q971.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
