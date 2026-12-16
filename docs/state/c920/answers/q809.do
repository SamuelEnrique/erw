* Reprint the figures of question q809 of chain 920 from q809.csv (Stata; not run here).
* How far off is the central plains grid's own forecast of demand in its coldest hours, against its mildest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q809.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
