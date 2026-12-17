* Reprint the figures of question q717 of chain 920 from q717.csv (Stata; not run here).
* In which states do the most customers buy their electricity from a company other than the one that delivers it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q717.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = residential_customers_newest; expected 7359905.0
quietly summarize value if role == "residential_customers"
scalar f1 = r(sum)
display "residential_customers_newest = " %20.6f f1
* f2 = total_customers_newest; expected 8466441.0
quietly summarize value if role == "total_customers"
scalar f2 = r(sum)
display "total_customers_newest = " %20.6f f2
* f3 = companies_newest; expected 7.0
quietly summarize value if role == "total_customers"
scalar f3 = r(N)
display "companies_newest = " %20.6f f3
