* Reprint the figures of question q1340 of chain 920 from q1340.csv (Stata; not run here).
* In how many European Union countries were there 10,000 or more public charging points for electric cars in 2025, against 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1340.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
