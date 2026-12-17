* Reprint the figures of question q1336 of chain 920 from q1336.csv (Stata; not run here).
* In how many states were there 1,000 or more public charging stations for electric cars in 2025, against 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1336.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
