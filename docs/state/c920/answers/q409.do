* Reprint the figures of question q409 of chain 920 from q409.csv (Stata; not run here).
* How much biodiesel and renewable diesel went into America's fuel in 2025, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q409.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gal_biodiesel_2015; expected 1589937580.0
quietly summarize value if role == "biodiesel2015"
scalar f1 = r(sum)
display "gal_biodiesel_2015 = " %20.6f f1
* f2 = gal_renewable_diesel_2015; expected 513144574.0
quietly summarize value if role == "renewable_diesel2015"
scalar f2 = r(sum)
display "gal_renewable_diesel_2015 = " %20.6f f2
* f3 = gal_biodiesel_2020; expected 2034367312.0
quietly summarize value if role == "biodiesel2020"
scalar f3 = r(sum)
display "gal_biodiesel_2020 = " %20.6f f3
* f4 = gal_renewable_diesel_2020; expected 968988239.0
quietly summarize value if role == "renewable_diesel2020"
scalar f4 = r(sum)
display "gal_renewable_diesel_2020 = " %20.6f f4
* f5 = gal_biodiesel_2025; expected 1140768546.0
quietly summarize value if role == "biodiesel2025"
scalar f5 = r(sum)
display "gal_biodiesel_2025 = " %20.6f f5
* f6 = gal_renewable_diesel_2025; expected 2974885502.0
quietly summarize value if role == "renewable_diesel2025"
scalar f6 = r(sum)
display "gal_renewable_diesel_2025 = " %20.6f f6
* f7 = rd_times_2015_2025; expected 5.797363263164895
scalar f7 = f6/f2
display "rd_times_2015_2025 = " %20.6f f7
* f8 = bd_change_2015_2025; expected -28.250733843274524
scalar f8 = (f5/f1-1)*100
display "bd_change_2015_2025 = " %20.6f f8
