* Reprint the figures of question q1037 of chain 920 from q1037.csv (Stata; not run here).
* How much jet fuel did the European Union use from January to September 2026, against the same months of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1037.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
