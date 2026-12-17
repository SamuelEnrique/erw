* Reprint the figures of question q1278 of chain 920 from q1278.csv (Stata; not run here).
* What did a ton of Australian coal cost in November 2026, against November 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1278.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
