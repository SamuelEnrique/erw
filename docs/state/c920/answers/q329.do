* Reprint the figures of question q329 of chain 920 from q329.csv (Stata; not run here).
* How many different companies sell electricity to American homes, and how many of them serve fewer than 1,000 homes?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q329.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = homes; expected 142974953.0
quietly summarize value if role == "cust"
scalar f1 = r(sum)
display "homes = " %20.6f f1
* f2 = n_rows; expected 2149.0
quietly summarize value if role == "cust"
scalar f2 = r(N)
display "n_rows = " %20.6f f2
