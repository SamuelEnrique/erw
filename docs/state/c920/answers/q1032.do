* Reprint the figures of question q1032 of chain 920 from q1032.csv (Stata; not run here).
* How many oil and gas platforms were removed from the Gulf in 2025, against each year held, in BOEM's list of October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1032.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
