* Reprint the figures of question q1350 of chain 920 from q1350.csv (Stata; not run here).
* In how many states was solar a tenth or more of power plant capacity in 2024, against 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1350.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
