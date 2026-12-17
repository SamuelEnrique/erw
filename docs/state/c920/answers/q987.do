* Reprint the figures of question q987 of chain 920 from q987.csv (Stata; not run here).
* Which Texas county produced the most oil from January to July 2026, and which added the most against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q987.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
