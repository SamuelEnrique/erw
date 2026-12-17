* Reprint the figures of question q871 of chain 920 from q871.csv (Stata; not run here).
* How many hours did transmission limits bind in November 2026, against every November held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q871.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
