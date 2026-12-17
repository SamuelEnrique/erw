* Reprint the figures of question q1448 of chain 920 from q1448.csv (Stata; not run here).
* In how many of eGRID's subregions did wind and solar together make a larger share of electricity than coal in 2023?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1448.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
