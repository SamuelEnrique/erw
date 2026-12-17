* Reprint the figures of question q856 of chain 920 from q856.csv (Stata; not run here).
* How cold is the coldest hour forecast for the coming days at the airports beside each grid?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q856.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
