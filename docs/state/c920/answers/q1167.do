* Reprint the figures of question q1167 of chain 920 from q1167.csv (Stata; not run here).
* Which states' utilities could cut the most peak demand with demand response in 2025, and how much in all, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1167.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
