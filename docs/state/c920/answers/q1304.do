* Reprint the figures of question q1304 of chain 920 from q1304.csv (Stata; not run here).
* In how many states did businesses pay 15 cents or more for a kilowatt-hour in September 2026, against September 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1304.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
