* Reprint the figures of question q297 of chain 920 from q297.csv (Stata; not run here).
* In how many states does a business pay more for a kilowatt-hour than a home?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q297.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
