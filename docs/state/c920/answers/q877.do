* Reprint the figures of question q877 of chain 920 from q877.csv (Stata; not run here).
* How many miles of new transmission does ERCOT expect to finish in 2027, against 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q877.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
