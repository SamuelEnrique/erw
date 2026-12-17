* Reprint the figures of question q1115 of chain 920 from q1115.csv (Stata; not run here).
* How large was the typical large solar project built in 2025, against those built in 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1115.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
