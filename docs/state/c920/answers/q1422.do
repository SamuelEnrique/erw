* Reprint the figures of question q1422 of chain 920 from q1422.csv (Stata; not run here).
* In how many of the 27 European Union countries were fossil fuels less than half of the energy available in 2024, against 2014 and 1994?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1422.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
