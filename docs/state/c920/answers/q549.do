* Reprint the figures of question q549 of chain 920 from q549.csv (Stata; not run here).
* How much of Austria's electricity comes from its dams in winter, against summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q549.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = _h_winter; expected 7631224.0
quietly summarize value if role == "h_winter"
scalar f1 = r(sum)
display "_h_winter = " %20.6f f1
* f2 = _t_winter; expected 17503120.0
quietly summarize value if role == "t_winter"
scalar f2 = r(sum)
display "_t_winter = " %20.6f f2
* f3 = _h_summer; expected 11627776.0
quietly summarize value if role == "h_summer"
scalar f3 = r(sum)
display "_h_summer = " %20.6f f3
* f4 = _t_summer; expected 19258413.0
quietly summarize value if role == "t_summer"
scalar f4 = r(sum)
display "_t_summer = " %20.6f f4
* f5 = _h_all; expected 36752775.0
quietly summarize value if role == "h_all"
scalar f5 = r(sum)
display "_h_all = " %20.6f f5
* f6 = _t_all; expected 71445049.0
quietly summarize value if role == "t_all"
scalar f6 = r(sum)
display "_t_all = " %20.6f f6
* f7 = hydro_share_pct_winter; expected 43.59922116742615
scalar f7 = f1/f2*100
display "hydro_share_pct_winter = " %20.6f f7
* f8 = hydro_share_pct_summer; expected 60.377643786120906
scalar f8 = f3/f4*100
display "hydro_share_pct_summer = " %20.6f f8
* f9 = hydro_share_pct_year; expected 51.442018046624895
scalar f9 = f5/f6*100
display "hydro_share_pct_year = " %20.6f f9
* f10 = hydro_gwh_summer_over_winter; expected 1.523710482093043
scalar f10 = f3/f1
display "hydro_gwh_summer_over_winter = " %20.6f f10
