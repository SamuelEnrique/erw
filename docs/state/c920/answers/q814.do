* Reprint the figures of question q814 of chain 920 from q814.csv (Stata; not run here).
* How much more electricity will American factories use by 2030 in EIA's 2026 outlook?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q814.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
