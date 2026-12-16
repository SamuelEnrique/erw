* Reprint the figures of question q968 of chain 920 from q968.csv (Stata; not run here).
* How much crude oil moved by rail from January to July 2026, against the same months of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q968.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
