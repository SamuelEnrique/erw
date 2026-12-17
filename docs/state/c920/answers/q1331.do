* Reprint the figures of question q1331 of chain 920 from q1331.csv (Stata; not run here).
* In how many states were 1 GW or more of batteries in service in EIA's list of October 2026, against the end of 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1331.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
