* Reprint the figures of question q998 of chain 920 from q998.csv (Stata; not run here).
* In which European Union country did electricity from the sun grow the most from January to August 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q998.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
