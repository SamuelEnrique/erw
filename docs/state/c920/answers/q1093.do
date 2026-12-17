* Reprint the figures of question q1093 of chain 920 from q1093.csv (Stata; not run here).
* Which European Union country took the largest share of its heating and cooling from renewables in 2025, and the smallest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1093.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
