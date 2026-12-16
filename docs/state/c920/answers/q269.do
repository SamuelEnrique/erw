* Reprint the figures of question q269 of chain 920 from q269.csv (Stata; not run here).
* Since 2020, has the price of electricity risen faster for homes or for businesses?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q269.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
