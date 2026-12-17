* Reprint the figures of question q869 of chain 920 from q869.csv (Stata; not run here).
* How large was Texas's evening price premium in November 2026, against every November held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q869.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
