* Reprint the figures of question q1426 of chain 920 from q1426.csv (Stata; not run here).
* In how many European Union countries was electricity a quarter or more of all the energy end users consumed in 2023, against 2013?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1426.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
