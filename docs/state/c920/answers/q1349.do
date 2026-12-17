* Reprint the figures of question q1349 of chain 920 from q1349.csv (Stata; not run here).
* In how many states are 1 GW or more of generators that began operating before 1970 still in service, in EIA's list of October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1349.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
