* Reprint the figures of question q735 of chain 920 from q735.csv (Stata; not run here).
* How long do batteries wait from asking to connect to switching on, against gas plants, and is the wait longer than five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q735.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_Battery_2016_2020; expected 15.0
quietly summarize value if role == "Battery_2016_2020"
scalar f1 = r(N)
display "n_Battery_2016_2020 = " %20.6f f1
* f2 = n_Battery_2021_2025; expected 88.0
quietly summarize value if role == "Battery_2021_2025"
scalar f2 = r(N)
display "n_Battery_2021_2025 = " %20.6f f2
* f3 = n_Gas_2016_2020; expected 216.0
quietly summarize value if role == "Gas_2016_2020"
scalar f3 = r(N)
display "n_Gas_2016_2020 = " %20.6f f3
* f4 = n_Gas_2021_2025; expected 100.0
quietly summarize value if role == "Gas_2021_2025"
scalar f4 = r(N)
display "n_Gas_2021_2025 = " %20.6f f4
