* Reprint the figures of question q1351 of chain 920 from q1351.csv (Stata; not run here).
* In how many states did 100,000 homes or more have net-metered systems (nearly all rooftop solar) in 2024, against 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1351.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
