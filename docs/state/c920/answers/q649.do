* Reprint the figures of question q649 of chain 920 from q649.csv (Stata; not run here).
* How many solar and wind projects hold rights to federal land in California, and how many megawatts?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q649.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = solar; expected 16.0
quietly summarize value if role == "solar"
scalar f1 = r(N)
display "solar = " %20.6f f1
* f2 = wind; expected 41.0
quietly summarize value if role == "wind"
scalar f2 = r(N)
display "wind = " %20.6f f2
* f3 = solar_blm_acres; expected 53794.0
quietly summarize value if role == "solar"
scalar f3 = r(sum)
display "solar_blm_acres = " %20.6f f3
* f4 = wind_blm_acres; expected 323079.0
quietly summarize value if role == "wind"
scalar f4 = r(sum)
display "wind_blm_acres = " %20.6f f4
