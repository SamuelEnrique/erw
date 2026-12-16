* Reprint the figures of question q414 of chain 920 from q414.csv (Stata; not run here).
* Do power plants release less toxic chemical than they used to?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q414.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lb_2015; expected 432611423.641
quietly summarize value if role == "lb2015"
scalar f1 = r(sum)
display "lb_2015 = " %20.6f f1
* f2 = lb_2023; expected 194606601.299
quietly summarize value if role == "lb2023"
scalar f2 = r(sum)
display "lb_2023 = " %20.6f f2
* f3 = change_lb; expected -55.01584316448999
scalar f3 = (f2/f1-1)*100
display "change_lb = " %20.6f f3
