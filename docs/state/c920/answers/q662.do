* Reprint the figures of question q662 of chain 920 from q662.csv (Stata; not run here).
* How cold was the coldest hour of last winter in Texas, against the storm of February 2021?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q662.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours_held_feb2021; expected 514.0
quietly summarize value if role == "feb21"
scalar f1 = r(N)
display "hours_held_feb2021 = " %20.6f f1
* f2 = hours_held_winter2526; expected 1301.0
quietly summarize value if role == "w2526"
scalar f2 = r(N)
display "hours_held_winter2526 = " %20.6f f2
