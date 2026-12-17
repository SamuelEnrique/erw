* Reprint the figures of question q1444 of chain 920 from q1444.csv (Stata; not run here).
* How much fresh nuclear fuel did European Union countries make in 2024, against 2014, and in which countries?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1444.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
