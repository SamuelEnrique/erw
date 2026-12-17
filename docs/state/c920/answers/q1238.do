* Reprint the figures of question q1238 of chain 920 from q1238.csv (Stata; not run here).
* Which Brazilian region used the most more electricity in 2025 than in 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1238.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
