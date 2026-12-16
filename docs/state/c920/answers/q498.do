* Reprint the figures of question q498 of chain 920 from q498.csv (Stata; not run here).
* How much electricity did utilities' efficiency programs save last year, against ten years before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q498.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = savings_mwh_2019; expected 57125055.0
quietly summarize value if role == "sav_2019"
scalar f1 = r(sum)
display "savings_mwh_2019 = " %20.6f f1
* f2 = cost_usd_2019; expected 11891004000.0
quietly summarize value if role == "cost_2019"
scalar f2 = r(sum)
display "cost_usd_2019 = " %20.6f f2
* f3 = states_2019; expected 52.0
quietly summarize value if role == "sav_2019"
scalar f3 = r(N)
display "states_2019 = " %20.6f f3
* f4 = savings_mwh_2013; expected 49306248.0
quietly summarize value if role == "sav_2013"
scalar f4 = r(sum)
display "savings_mwh_2013 = " %20.6f f4
* f5 = cost_usd_2013; expected 9632502000.0
quietly summarize value if role == "cost_2013"
scalar f5 = r(sum)
display "cost_usd_2013 = " %20.6f f5
* f6 = states_2013; expected 52.0
quietly summarize value if role == "sav_2013"
scalar f6 = r(N)
display "states_2013 = " %20.6f f6
* f7 = savings_change; expected 15.857639380712962
scalar f7 = (f1/f4-1)*100
display "savings_change = " %20.6f f7
