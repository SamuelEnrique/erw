* Reprint the figures of question q1471 of chain 920 from q1471.csv (Stata; not run here).
* How many months did projects that began operating in 2025 take from interconnection request to operation, against those of 2015, grid by grid?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1471.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
