* Reprint the figures of question q1436 of chain 920 from q1436.csv (Stata; not run here).
* In how many of Canada's provinces did homes use less natural gas in 2024 than in 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1436.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
