* Reprint the figures of question q1465 of chain 920 from q1465.csv (Stata; not run here).
* How much generation was out of service on average in SPP and in CAISO from 1 to 15 December 2026, against the same days of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1465.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
