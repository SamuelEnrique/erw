* Reprint the figures of question q1417 of chain 920 from q1417.csv (Stata; not run here).
* In how many of Canada's provinces did deliveries of electricity to the United States fall from January to July 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1417.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
