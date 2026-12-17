* Reprint the figures of question q1377 of chain 920 from q1377.csv (Stata; not run here).
* In how many states were batteries the largest part, by megawatts, of the generators that began operating from January to October 2026, in EIA's list of October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1377.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
