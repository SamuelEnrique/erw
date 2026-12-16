* Reprint the figures of question q817 of chain 920 from q817.csv (Stata; not run here).
* On New Year's Day 2026, how much of the nuclear fleet's capacity was out, against the year's median day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q817.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
