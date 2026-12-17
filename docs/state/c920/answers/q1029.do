* Reprint the figures of question q1029 of chain 920 from q1029.csv (Stata; not run here).
* In EIA's list of emission controls of October 2026, how many coal-burning units have equipment to capture mercury?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1029.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
