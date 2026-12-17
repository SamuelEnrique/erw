* Reprint the figures of question q323 of chain 920 from q323.csv (Stata; not run here).
* On how many days of 2026 did the sun make more electricity than coal across the lower 48, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q323.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sun_2025; expected 214192116.0
quietly summarize value if role == "sun2025"
scalar f1 = r(sum)
display "sun_2025 = " %20.6f f1
* f2 = coal_2025; expected 585082288.0
quietly summarize value if role == "coal2025"
scalar f2 = r(sum)
display "coal_2025 = " %20.6f f2
* f3 = sun_over_coal_2025; expected 0.3660888739807485
scalar f3 = f1/f2
display "sun_over_coal_2025 = " %20.6f f3
* f4 = sun_2026; expected 129153150.0
quietly summarize value if role == "sun2026"
scalar f4 = r(sum)
display "sun_2026 = " %20.6f f4
* f5 = coal_2026; expected 313178912.0
quietly summarize value if role == "coal2026"
scalar f5 = r(sum)
display "coal_2026 = " %20.6f f5
* f6 = sun_over_coal_2026; expected 0.4123941461294814
scalar f6 = f4/f5
display "sun_over_coal_2026 = " %20.6f f6
