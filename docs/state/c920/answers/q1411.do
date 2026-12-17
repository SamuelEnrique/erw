* Reprint the figures of question q1411 of chain 920 from q1411.csv (Stata; not run here).
* Of the countries that used 500,000 barrels a day of oil or more from January to July 2025, in how many was use lower from January to July 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1411.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
