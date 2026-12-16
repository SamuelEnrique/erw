* Reprint the figures of question q704 of chain 920 from q704.csv (Stata; not run here).
* On last winter's coldest day, how much power did the lower 48's wind give, against the week before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q704.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
