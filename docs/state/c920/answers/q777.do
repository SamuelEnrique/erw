* Reprint the figures of question q777 of chain 920 from q777.csv (Stata; not run here).
* Which nuclear reactor ran below full power on the most days held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q777.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
