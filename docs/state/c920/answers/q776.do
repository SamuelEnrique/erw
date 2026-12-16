* Reprint the figures of question q776 of chain 920 from q776.csv (Stata; not run here).
* How many of ERCOT's price nodes sit on the highest-voltage lines, against lower voltages?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q776.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
