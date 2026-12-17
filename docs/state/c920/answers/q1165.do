* Reprint the figures of question q1165 of chain 920 from q1165.csv (Stata; not run here).
* In which months of 2025 did Canada send the US the most and the least natural gas, and how much more in winter than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1165.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
