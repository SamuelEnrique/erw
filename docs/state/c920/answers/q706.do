* Reprint the figures of question q706 of chain 920 from q706.csv (Stata; not run here).
* Which weather station held was the coldest on New Year's Day 2026, and how cold?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q706.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
