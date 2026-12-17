* Reprint the figures of question q1197 of chain 920 from q1197.csv (Stata; not run here).
* Which EU country added the most solar capacity in 2024, and how much did the EU add, against 2023?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1197.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
