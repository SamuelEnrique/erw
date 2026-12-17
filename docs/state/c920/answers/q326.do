* Reprint the figures of question q326 of chain 920 from q326.csv (Stata; not run here).
* Of the hours a home spends without power in a year, how many come from big storms?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q326.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = customers; expected 130851746.1
quietly summarize value if role == "cust"
scalar f1 = r(sum)
display "customers = " %20.6f f1
* f2 = n_utilities; expected 736.0
quietly summarize value if role == "cust"
scalar f2 = r(N)
display "n_utilities = " %20.6f f2
