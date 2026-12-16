* Reprint the figures of question q382 of chain 920 from q382.csv (Stata; not run here).
* How many Americans died in winter storms and extreme cold last winter, against those who died in the summer's heat?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q382.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = cold_2015_2025; expected 896.0
quietly summarize value if role == "cold_all"
scalar f1 = r(sum)
display "cold_2015_2025 = " %20.6f f1
* f2 = heat_2015_2025; expected 4051.0
quietly summarize value if role == "heat_all"
scalar f2 = r(sum)
display "heat_2015_2025 = " %20.6f f2
* f3 = cold_direct_2015_2025; expected 515.0
quietly summarize value if role == "cold_dir"
scalar f3 = r(sum)
display "cold_direct_2015_2025 = " %20.6f f3
* f4 = heat_direct_2015_2025; expected 2740.0
quietly summarize value if role == "heat_dir"
scalar f4 = r(sum)
display "heat_direct_2015_2025 = " %20.6f f4
* f5 = cold_winter_2025_26; expected 105.0
quietly summarize value if role == "cold_w"
scalar f5 = r(sum)
display "cold_winter_2025_26 = " %20.6f f5
* f6 = heat_summer_2025; expected 229.0
quietly summarize value if role == "heat_s"
scalar f6 = r(sum)
display "heat_summer_2025 = " %20.6f f6
* f7 = heat_over_cold_2015_2025; expected 4.521205357142857
scalar f7 = f2/f1
display "heat_over_cold_2015_2025 = " %20.6f f7
