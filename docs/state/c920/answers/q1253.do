* Reprint the figures of question q1253 of chain 920 from q1253.csv (Stata; not run here).
* Which region of America's grid expects its winter reserve margin to shrink the most from the winter of 2025 to the newest winter forecast?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1253.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
