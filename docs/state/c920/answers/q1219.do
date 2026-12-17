* Reprint the figures of question q1219 of chain 920 from q1219.csv (Stata; not run here).
* How much electricity was sold on Åland in 2025, against 1980, and in which year the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1219.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
