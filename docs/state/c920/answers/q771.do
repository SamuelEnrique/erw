* Reprint the figures of question q771 of chain 920 from q771.csv (Stata; not run here).
* Was the week from Christmas to New Year's Day warmer in 2024 than in 2019, region by region?
* The csv's first 18 lines are its provenance comment; its header is line 19.
import delimited using "q771.csv", clear varnames(19) rowrange(20) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
