* Reprint the figures of question q1430 of chain 920 from q1430.csv (Stata; not run here).
* In how many coal-producing states was coal's average sales price higher in 2024 than in 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1430.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
