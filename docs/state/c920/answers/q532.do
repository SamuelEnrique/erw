* Reprint the figures of question q532 of chain 920 from q532.csv (Stata; not run here).
* Who owns America's power plants: the utilities that sell to homes, or other companies?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q532.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = owner_rows; expected 5680.0
quietly summarize value if role == "owner_row"
scalar f1 = r(N)
display "owner_rows = " %20.6f f1
