* Reprint the figures of question q1337 of chain 920 from q1337.csv (Stata; not run here).
* In how many countries did the sun make more electricity than coal in 2024, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1337.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
