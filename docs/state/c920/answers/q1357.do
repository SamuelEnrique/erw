* Reprint the figures of question q1357 of chain 920 from q1357.csv (Stata; not run here).
* Of the countries that made 10 TWh of electricity or more, in how many did wind and solar together make a quarter or more of it in 2024, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1357.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
