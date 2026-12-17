* Reprint the figures of question q1237 of chain 920 from q1237.csv (Stata; not run here).
* Which part of Britain made the most electricity from the sun in 2025, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1237.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
