* Reprint the figures of question q767 of chain 920 from q767.csv (Stata; not run here).
* In the latest day held, what share of the lower 48's power came from gas, from coal and from the wind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q767.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
