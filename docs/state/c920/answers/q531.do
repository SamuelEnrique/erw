* Reprint the figures of question q531 of chain 920 from q531.csv (Stata; not run here).
* What does a large solar farm cost to build now, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q531.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lcoe_n_2024; expected 227.0
quietly summarize value if role == "lcoe_2024"
scalar f1 = r(N)
display "lcoe_n_2024 = " %20.6f f1
* f2 = lcoe_n_2014; expected 63.0
quietly summarize value if role == "lcoe_2014"
scalar f2 = r(N)
display "lcoe_n_2014 = " %20.6f f2
* f3 = ppa_n_2024; expected 30.0
quietly summarize value if role == "ppa_2024"
scalar f3 = r(N)
display "ppa_n_2024 = " %20.6f f3
* f4 = ppa_n_2014; expected 25.0
quietly summarize value if role == "ppa_2014"
scalar f4 = r(N)
display "ppa_n_2014 = " %20.6f f4
