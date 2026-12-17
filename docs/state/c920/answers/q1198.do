* Reprint the figures of question q1198 of chain 920 from q1198.csv (Stata; not run here).
* How much electricity did Mauritius use in 2025, against 2017, and in which year the least?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1198.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
