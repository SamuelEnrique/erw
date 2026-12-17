* Reprint the figures of question q1358 of chain 920 from q1358.csv (Stata; not run here).
* Of the countries that made 10 TWh of electricity or more in 2014, in how many did they make half as much again or more in 2024?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1358.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
