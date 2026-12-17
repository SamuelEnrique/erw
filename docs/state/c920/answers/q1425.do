* Reprint the figures of question q1425 of chain 920 from q1425.csv (Stata; not run here).
* In how many European Union countries was solar capacity larger than the capacity of fuel-burning power plants in 2024, against 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1425.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
