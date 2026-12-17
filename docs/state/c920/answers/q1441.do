* Reprint the figures of question q1441 of chain 920 from q1441.csv (Stata; not run here).
* In how many of the 27 European Union countries were natural gas imports concentrated on few origins (an import origin concentration index of 0.5 or more) in 2024, against 2021?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1441.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
