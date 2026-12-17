* Reprint the figures of question q725 of chain 920 from q725.csv (Stata; not run here).
* Does the price of wood pellets for home heating rise in winter: January against July?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q725.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jan_mean; expected 188.122
quietly summarize value if role == "jan"
scalar f1 = r(mean)
display "jan_mean = " %20.6f f1
* f2 = jul_mean; expected 183.73899999999998
quietly summarize value if role == "jul"
scalar f2 = r(mean)
display "jul_mean = " %20.6f f2
* f3 = mean_jan_minus_jul; expected 4.383000000000038
scalar f3 = f1-f2
display "mean_jan_minus_jul = " %20.6f f3
* f4 = years_jan_jul; expected 10.0
quietly summarize value if role == "jan"
scalar f4 = r(N)
display "years_jan_jul = " %20.6f f4
