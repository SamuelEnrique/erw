* Reprint the figures of question q1116 of chain 920 from q1116.csv (Stata; not run here).
* Which utility's service territory covers the most ground, in EIA's map of October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1116.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
