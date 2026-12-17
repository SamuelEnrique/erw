* Reprint the figures of question q878 of chain 920 from q878.csv (Stata; not run here).
* How much new natural gas pipeline capacity is due to enter service in 2027, against 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q878.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
