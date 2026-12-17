* Reprint the figures of question q1294 of chain 920 from q1294.csv (Stata; not run here).
* What did a California carbon allowance sell for at the November 2026 auction, against the November auction of each year from 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1294.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
