* Reprint the figures of question q1203 of chain 920 from q1203.csv (Stata; not run here).
* In which month of 2025 did America's power plants burn the most natural gas, and how much more than in the month with the least?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1203.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
