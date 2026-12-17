* Reprint the figures of question q1410 of chain 920 from q1410.csv (Stata; not run here).
* Of the countries that produced 100,000 barrels a day of crude oil or more from January to July 2025, in how many was production higher from January to July 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1410.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
