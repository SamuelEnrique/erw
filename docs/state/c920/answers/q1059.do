* Reprint the figures of question q1059 of chain 920 from q1059.csv (Stata; not run here).
* How much of Denmark's electricity came from coal in 2025, against 1990?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1059.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
