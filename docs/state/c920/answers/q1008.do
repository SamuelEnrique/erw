* Reprint the figures of question q1008 of chain 920 from q1008.csv (Stata; not run here).
* How much oil of all kinds did the US use from January to July 2026, against the same months of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1008.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
