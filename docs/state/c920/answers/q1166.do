* Reprint the figures of question q1166 of chain 920 from q1166.csv (Stata; not run here).
* In which states did the most homes pay time-of-use prices for electricity in 2025, and how many homes in all, against 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1166.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
