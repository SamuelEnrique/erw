* Reprint the figures of question q1376 of chain 920 from q1376.csv (Stata; not run here).
* In how many states (DC counted) did the number of fully electric cars registered at least triple from 2020 to 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1376.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
