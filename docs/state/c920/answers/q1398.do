* Reprint the figures of question q1398 of chain 920 from q1398.csv (Stata; not run here).
* In how many states did at least one coal generator retire in 2025, against 2015?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1398.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
