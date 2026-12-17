* Reprint the figures of question q1186 of chain 920 from q1186.csv (Stata; not run here).
* How many American homes still had a meter read by hand in 2025 (neither a smart meter nor an automated one), against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1186.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
