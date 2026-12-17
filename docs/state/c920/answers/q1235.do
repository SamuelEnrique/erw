* Reprint the figures of question q1235 of chain 920 from q1235.csv (Stata; not run here).
* How much of Canada's electricity came from the wind in 2025, against 2005?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1235.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
