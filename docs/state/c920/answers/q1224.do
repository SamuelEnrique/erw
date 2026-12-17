* Reprint the figures of question q1224 of chain 920 from q1224.csv (Stata; not run here).
* Which American utility's sales to businesses grew the most from January to July 2019 to the same months of 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1224.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
