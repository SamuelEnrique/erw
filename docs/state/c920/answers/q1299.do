* Reprint the figures of question q1299 of chain 920 from q1299.csv (Stata; not run here).
* Which European Union country made the most more electricity from nuclear from January to August 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1299.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
