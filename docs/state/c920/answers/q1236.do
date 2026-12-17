* Reprint the figures of question q1236 of chain 920 from q1236.csv (Stata; not run here).
* How much electricity did Scotland send to the rest of the UK in 2025, against 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1236.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
