* Reprint the figures of question q1490 of chain 920 from q1490.csv (Stata; not run here).
* Which utility sold the most electricity to homes in 2025, and what did its homes pay on average per kWh, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1490.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
