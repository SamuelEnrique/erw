* Reprint the figures of question q481 of chain 920 from q481.csv (Stata; not run here).
* How far off is the grid's forecast of demand on Christmas Day, against an ordinary day?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q481.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours_xmas; expected 2256.0
quietly summarize value if role == "miss_xmas"
scalar f1 = r(N)
display "hours_xmas = " %20.6f f1
* f2 = hours_ord; expected 53112.0
quietly summarize value if role == "miss_ord"
scalar f2 = r(N)
display "hours_ord = " %20.6f f2
