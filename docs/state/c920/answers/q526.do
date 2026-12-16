* Reprint the figures of question q526 of chain 920 from q526.csv (Stata; not run here).
* How much of Ireland's electricity comes from wind in winter, against summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q526.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_winter; expected 3869418.0
quietly summarize value if role == "wind_winter"
scalar f1 = r(sum)
display "wind_winter = " %20.6f f1
* f2 = total_winter; expected 8430072.0
quietly summarize value if role == "total_winter"
scalar f2 = r(sum)
display "total_winter = " %20.6f f2
* f3 = wind_share_pct_winter; expected 45.90017736503318
scalar f3 = f1/f2*100
display "wind_share_pct_winter = " %20.6f f3
* f4 = wind_summer; expected 2264279.0
quietly summarize value if role == "wind_summer"
scalar f4 = r(sum)
display "wind_summer = " %20.6f f4
* f5 = total_summer; expected 6695931.0
quietly summarize value if role == "total_summer"
scalar f5 = r(sum)
display "total_summer = " %20.6f f5
* f6 = wind_share_pct_summer; expected 33.81574571183604
scalar f6 = f4/f5*100
display "wind_share_pct_summer = " %20.6f f6
* f7 = wind_year; expected 11765571.0
quietly summarize value if role == "wind_year"
scalar f7 = r(sum)
display "wind_year = " %20.6f f7
* f8 = total_year; expected 29724366.0
quietly summarize value if role == "total_year"
scalar f8 = r(sum)
display "total_year = " %20.6f f8
* f9 = wind_share_pct_year; expected 39.58224373902542
scalar f9 = f7/f8*100
display "wind_share_pct_year = " %20.6f f9
