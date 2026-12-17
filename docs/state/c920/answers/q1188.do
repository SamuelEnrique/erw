* Reprint the figures of question q1188 of chain 920 from q1188.csv (Stata; not run here).
* How many new homes were permitted in America in 2025, against 2015, and what share were in buildings of five homes or more?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1188.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
