* Reprint the figures of question q260 of chain 920 from q260.csv (Stata; not run here).
* How much of the country's power plant capacity was switched on in the last five years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q260.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = since2021; expected 270861.8
quietly summarize value if role == "since2021"
scalar f1 = r(sum)
display "since2021 = " %20.6f f1
* f2 = over50; expected 273520.1
quietly summarize value if role == "over50"
scalar f2 = r(sum)
display "over50 = " %20.6f f2
* f3 = mid; expected 850796.2
quietly summarize value if role == "mid"
scalar f3 = r(sum)
display "mid = " %20.6f f3
