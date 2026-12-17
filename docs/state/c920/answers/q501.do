* Reprint the figures of question q501 of chain 920 from q501.csv (Stata; not run here).
* How many American homes send power from their own solar panels back to the grid, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q501.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pv_homes_2015; expected 963385.0
quietly summarize value if role == "pv_2015"
scalar f1 = r(sum)
display "pv_homes_2015 = " %20.6f f1
* f2 = pv_homes_2020; expected 2685828.0
quietly summarize value if role == "pv_2020"
scalar f2 = r(sum)
display "pv_homes_2020 = " %20.6f f2
* f3 = pv_homes_2021; expected 3200617.0
quietly summarize value if role == "pv_2021"
scalar f3 = r(sum)
display "pv_homes_2021 = " %20.6f f3
* f4 = pv_homes_2025; expected 5705742.0
quietly summarize value if role == "pv_2025"
scalar f4 = r(sum)
display "pv_homes_2025 = " %20.6f f4
* f5 = change_25_20; expected 112.43884567440654
scalar f5 = (f4/f2-1)*100
display "change_25_20 = " %20.6f f5
