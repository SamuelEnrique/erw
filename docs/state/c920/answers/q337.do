* Reprint the figures of question q337 of chain 920 from q337.csv (Stata; not run here).
* Is 2026's rise in what homes pay for a kilowatt-hour the largest of any year held?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q337.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_years; expected 12.0
quietly summarize value if role == "s2001"
scalar f1 = r(N)
display "n_years = " %20.6f f1
