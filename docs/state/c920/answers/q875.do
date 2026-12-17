* Reprint the figures of question q875 of chain 920 from q875.csv (Stata; not run here).
* What does EIA expect natural gas and power to cost in 2027, against 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q875.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
