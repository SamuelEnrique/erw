* Reprint the figures of question q1199 of chain 920 from q1199.csv (Stata; not run here).
* How much of Oman's electricity went to homes in 2025, against industry, and against 2023?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1199.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
