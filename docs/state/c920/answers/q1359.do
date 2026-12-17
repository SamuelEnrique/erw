* Reprint the figures of question q1359 of chain 920 from q1359.csv (Stata; not run here).
* Of the countries that used 10 TWh of electricity or more, in how many did power's CO2 fall from 2015 to 2025 while the electricity used rose?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1359.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
