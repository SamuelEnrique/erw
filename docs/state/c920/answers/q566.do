* Reprint the figures of question q566 of chain 920 from q566.csv (Stata; not run here).
* How much of Northern Ireland's electricity comes from wind in winter, against summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q566.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_mwh_winter_2025; expected 935000.0
quietly summarize value if role == "w_winter"
scalar f1 = r(sum)
display "wind_mwh_winter_2025 = " %20.6f f1
* f2 = _t_winter; expected 2357000.0
quietly summarize value if role == "t_winter"
scalar f2 = r(sum)
display "_t_winter = " %20.6f f2
* f3 = wind_share_pct_winter_2025; expected 39.66907085277895
scalar f3 = f1/f2*100
display "wind_share_pct_winter_2025 = " %20.6f f3
* f4 = wind_mwh_summer_2025; expected 571000.0
quietly summarize value if role == "w_summer"
scalar f4 = r(sum)
display "wind_mwh_summer_2025 = " %20.6f f4
* f5 = _t_summer; expected 1811000.0
quietly summarize value if role == "t_summer"
scalar f5 = r(sum)
display "_t_summer = " %20.6f f5
* f6 = wind_share_pct_summer_2025; expected 31.52954168967421
scalar f6 = f4/f5*100
display "wind_share_pct_summer_2025 = " %20.6f f6
* f7 = wind_mwh_year_2025; expected 2936000.0
quietly summarize value if role == "w_2025_year"
scalar f7 = r(sum)
display "wind_mwh_year_2025 = " %20.6f f7
* f8 = _t_year; expected 8178000.0
quietly summarize value if role == "t_2025_year"
scalar f8 = r(sum)
display "_t_year = " %20.6f f8
* f9 = wind_share_pct_year_2025; expected 35.90119833700171
scalar f9 = f7/f8*100
display "wind_share_pct_year_2025 = " %20.6f f9
* f10 = _w18; expected 2967000.0
quietly summarize value if role == "w_2018_year"
scalar f10 = r(sum)
display "_w18 = " %20.6f f10
* f11 = _t18; expected 9340000.0
quietly summarize value if role == "t_2018_year"
scalar f11 = r(sum)
display "_t18 = " %20.6f f11
* f12 = wind_share_pct_year_2018; expected 31.76659528907923
scalar f12 = f10/f11*100
display "wind_share_pct_year_2018 = " %20.6f f12
* f13 = winter_over_summer_mwh; expected 1.637478108581436
scalar f13 = f1/f4
display "winter_over_summer_mwh = " %20.6f f13
