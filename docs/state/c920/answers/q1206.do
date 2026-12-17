* Reprint the figures of question q1206 of chain 920 from q1206.csv (Stata; not run here).
* In how many states did transport put out more CO2 than electricity did in 2022, against 2005?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1206.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
