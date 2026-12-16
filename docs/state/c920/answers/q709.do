* Reprint the figures of question q709 of chain 920 from q709.csv (Stata; not run here).
* How much battery power was offered a day ahead in Texas on the coldest day of last winter, against an ordinary winter day?
* The csv's first 15 lines are its provenance comment; its header is line 16.
import delimited using "q709.csv", clear varnames(16) rowrange(17) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coldest_day; expected 2026-01-25
quietly summarize value if role == "temp"
levelsof label if role == "temp" & value == r(min), local(f1) clean
display "coldest_day = `f1'"
* f2 = coldest_day_mean_f; expected 25.846860824513982
quietly summarize value if role == "temp"
scalar f2 = r(min)
display "coldest_day_mean_f = " %20.6f f2
* f3 = winter_days_with_temp; expected 90.0
quietly summarize value if role == "temp"
scalar f3 = r(N)
display "winter_days_with_temp = " %20.6f f3
* f4 = offer_days_held_winter; expected 85.0
quietly summarize value if role == "energy_offer_mwh"
scalar f4 = r(N)
display "offer_days_held_winter = " %20.6f f4
