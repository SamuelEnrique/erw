* Reprint the figures of question q1035 of chain 920 from q1035.csv (Stata; not run here).
* In which state did crude oil fetch the least at its first sale from January to September 2026, and how far below the country's price?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1035.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
