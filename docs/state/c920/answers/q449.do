* Reprint the figures of question q449 of chain 920 from q449.csv (Stata; not run here).
* How far off was Texas's next-day forecast of its solar and wind power this year, against two years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q449.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = solar_hours; expected 1834.0
quietly summarize value if role == "solar_act"
scalar f1 = r(N)
display "solar_hours = " %20.6f f1
* f2 = solar_actual_sum; expected 13788483.08
quietly summarize value if role == "solar_act"
scalar f2 = r(sum)
display "solar_actual_sum = " %20.6f f2
* f3 = solar_fc_sum; expected 14507944.8
quietly summarize value if role == "solar_fc"
scalar f3 = r(sum)
display "solar_fc_sum = " %20.6f f3
* f4 = wind_hours; expected 1834.0
quietly summarize value if role == "wind_act"
scalar f4 = r(N)
display "wind_hours = " %20.6f f4
* f5 = wind_actual_sum; expected 21722409.52
quietly summarize value if role == "wind_act"
scalar f5 = r(sum)
display "wind_actual_sum = " %20.6f f5
* f6 = wind_fc_sum; expected 23350716.3
quietly summarize value if role == "wind_fc"
scalar f6 = r(sum)
display "wind_fc_sum = " %20.6f f6
