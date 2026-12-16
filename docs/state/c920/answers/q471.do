* Reprint the figures of question q471 of chain 920 from q471.csv (Stata; not run here).
* How much do the utilities themselves forecast their summer peak to grow by 2030?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q471.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = areas_2026; expected 86.0
quietly summarize value if role == "first_2026"
scalar f1 = r(N)
display "areas_2026 = " %20.6f f1
* f2 = first_2026; expected 871818.4569661365
quietly summarize value if role == "first_2026"
scalar f2 = r(sum)
display "first_2026 = " %20.6f f2
* f3 = fifth_2026; expected 1024664.6137747392
quietly summarize value if role == "fifth_2026"
scalar f3 = r(sum)
display "fifth_2026 = " %20.6f f3
* f4 = growth_2026; expected 17.53187898091719
scalar f4 = (f3/f2-1)*100
display "growth_2026 = " %20.6f f4
* f5 = areas_2021; expected 95.0
quietly summarize value if role == "first_2021"
scalar f5 = r(N)
display "areas_2021 = " %20.6f f5
* f6 = first_2021; expected 827673.0
quietly summarize value if role == "first_2021"
scalar f6 = r(sum)
display "first_2021 = " %20.6f f6
* f7 = fifth_2021; expected 849425.0
quietly summarize value if role == "fifth_2021"
scalar f7 = r(sum)
display "fifth_2021 = " %20.6f f7
* f8 = growth_2021; expected 2.6280910456182527
scalar f8 = (f7/f6-1)*100
display "growth_2021 = " %20.6f f8
