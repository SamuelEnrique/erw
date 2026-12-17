* Reprint the figures of question q1416 of chain 920 from q1416.csv (Stata; not run here).
* In how many European Union countries did any crude oil arrive from Russia from January to September 2026, against the same months of 2021?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1416.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
