* Reprint the figures of question q1338 of chain 920 from q1338.csv (Stata; not run here).
* In how many countries did fewer than half of the people have electricity in 2024, against 2000?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1338.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
