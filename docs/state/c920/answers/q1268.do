* Reprint the figures of question q1268 of chain 920 from q1268.csv (Stata; not run here).
* How many electric cars were registered in America in 2025, against 2020, and in which state did their number grow fastest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1268.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
