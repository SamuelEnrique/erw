* Reprint the figures of question q914 of chain 920 from q914.csv (Stata; not run here).
* Where in the country did diesel at the pump get dearer or cheaper the most in the year to early December 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q914.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
