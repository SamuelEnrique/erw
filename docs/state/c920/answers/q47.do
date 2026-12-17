* Reprint the figures of question q47 of chain 920 from q47.csv (Stata; not run here).
* Does the wind make more electricity in winter than in summer?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q47.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_winter_month_mwh; expected 43501854.086666666
quietly summarize value if role == "wind_w"
scalar f1 = r(mean)
display "wind_winter_month_mwh = " %20.6f f1
* f2 = wind_summer_month_mwh; expected 32602976.855
quietly summarize value if role == "wind_s"
scalar f2 = r(mean)
display "wind_summer_month_mwh = " %20.6f f2
* f3 = wind_w_vs_s_pct; expected 33.429086184794855
scalar f3 = (f1/f2-1)*100
display "wind_w_vs_s_pct = " %20.6f f3
* f4 = sun_winter_month_mwh; expected 18461869.94
quietly summarize value if role == "sun_w"
scalar f4 = r(mean)
display "sun_winter_month_mwh = " %20.6f f4
* f5 = sun_summer_month_mwh; expected 39931365.29
quietly summarize value if role == "sun_s"
scalar f5 = r(mean)
display "sun_summer_month_mwh = " %20.6f f5
* f6 = sun_w_vs_s_pct; expected -53.765993709653095
scalar f6 = (f4/f5-1)*100
display "sun_w_vs_s_pct = " %20.6f f6
* f7 = wind26_max_mwh; expected 52358615.46
quietly summarize value if role == "wind26"
scalar f7 = r(max)
display "wind26_max_mwh = " %20.6f f7
* f8 = wind26_max_month; expected 2026-03
quietly summarize value if role == "wind26"
levelsof label if role == "wind26" & value == r(max), local(f8) clean
display "wind26_max_month = `f8'"
