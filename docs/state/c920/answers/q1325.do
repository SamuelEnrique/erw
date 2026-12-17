* Reprint the figures of question q1325 of chain 920 from q1325.csv (Stata; not run here).
* In how many states did homes use less energy in 2024 than in 2004?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1325.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
