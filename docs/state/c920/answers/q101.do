* Reprint the figures of question q101 of chain 920 from q101.csv (Stata; not run here).
* On Christmas Day 2025, how much of the country's electricity came from the wind, against an ordinary December day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q101.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_xmas_mwh; expected 1636923.0
quietly summarize value if role == "wind_x"
scalar f1 = r(sum)
display "wind_xmas_mwh = " %20.6f f1
* f2 = all_xmas_mwh; expected 9976778.0
quietly summarize value if role == "all_x"
scalar f2 = r(sum)
display "all_xmas_mwh = " %20.6f f2
* f3 = wind_xmas_pct; expected 16.40733110429038
scalar f3 = f1/f2*100
display "wind_xmas_pct = " %20.6f f3
* f4 = wind_thu_mwh; expected 3300968.0
quietly summarize value if role == "wind_t"
scalar f4 = r(sum)
display "wind_thu_mwh = " %20.6f f4
* f5 = all_thu_mwh; expected 24279369.0
quietly summarize value if role == "all_t"
scalar f5 = r(sum)
display "all_thu_mwh = " %20.6f f5
* f6 = wind_thu_pct; expected 13.595773432167862
scalar f6 = f4/f5*100
display "wind_thu_pct = " %20.6f f6
* f7 = wind_pts; expected 2.81155767212252
scalar f7 = f3-f6
display "wind_pts = " %20.6f f7
* f8 = wind_thu_day_mwh; expected 1650484.0
scalar f8 = f4*0.5
display "wind_thu_day_mwh = " %20.6f f8
* f9 = wind_mwh_pct; expected -0.8216377741317116
scalar f9 = (f1/f8-1)*100
display "wind_mwh_pct = " %20.6f f9
