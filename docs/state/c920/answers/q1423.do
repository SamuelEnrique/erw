* Reprint the figures of question q1423 of chain 920 from q1423.csv (Stata; not run here).
* In how many European Union countries did hard coal from the United States make up a tenth or more of hard coal imports in 2024, against 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1423.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
