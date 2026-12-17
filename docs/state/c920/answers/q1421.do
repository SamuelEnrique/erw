* Reprint the figures of question q1421 of chain 920 from q1421.csv (Stata; not run here).
* In how many of the 27 European Union countries did imports of electricity exceed exports in 2024, against 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1421.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
