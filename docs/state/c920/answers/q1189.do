* Reprint the figures of question q1189 of chain 920 from q1189.csv (Stata; not run here).
* How many American homes bought their electricity from a company other than their utility in 2025, and did that number grow or fall since 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1189.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
