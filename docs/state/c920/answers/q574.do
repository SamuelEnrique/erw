* Reprint the figures of question q574 of chain 920 from q574.csv (Stata; not run here).
* How much wind and solar capacity has Canada built, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q574.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_mw_2025; expected 18382.438
quietly summarize value if role == "wind2025"
scalar f1 = r(sum)
display "wind_mw_2025 = " %20.6f f1
* f2 = solar_mw_2025; expected 5728.514
quietly summarize value if role == "solar2025"
scalar f2 = r(sum)
display "solar_mw_2025 = " %20.6f f2
* f3 = total_mw_2025; expected 155906.393
quietly summarize value if role == "total2025"
scalar f3 = r(sum)
display "total_mw_2025 = " %20.6f f3
* f4 = wind_mw_2015; expected 11128.205
quietly summarize value if role == "wind2015"
scalar f4 = r(sum)
display "wind_mw_2015 = " %20.6f f4
* f5 = solar_mw_2015; expected 1874.745
quietly summarize value if role == "solar2015"
scalar f5 = r(sum)
display "solar_mw_2015 = " %20.6f f5
* f6 = total_mw_2015; expected 141396.648
quietly summarize value if role == "total2015"
scalar f6 = r(sum)
display "total_mw_2015 = " %20.6f f6
