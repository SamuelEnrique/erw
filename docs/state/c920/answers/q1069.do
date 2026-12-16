* Reprint the figures of question q1069 of chain 920 from q1069.csv (Stata; not run here).
* In the federal map of transmission lines of November 2026, which owner holds the most miles of line of 345 kV or more?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1069.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
