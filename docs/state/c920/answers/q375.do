* Reprint the figures of question q375 of chain 920 from q375.csv (Stata; not run here).
* How many American homes let the utility switch something off on a hot day, and what do they save the grid?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q375.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = enrolled_2015; expected 8122922.0
quietly summarize value if role == "customers2015"
scalar f1 = r(sum)
display "enrolled_2015 = " %20.6f f1
* f2 = potential_mw_2015; expected 8668.9
quietly summarize value if role == "potential2015"
scalar f2 = r(sum)
display "potential_mw_2015 = " %20.6f f2
* f3 = actual_mw_2015; expected 3430.3
quietly summarize value if role == "actual2015"
scalar f3 = r(sum)
display "actual_mw_2015 = " %20.6f f3
* f4 = incentives_2015; expected 319049000.0
quietly summarize value if role == "customer2015"
scalar f4 = r(sum)
display "incentives_2015 = " %20.6f f4
* f5 = homes_2015; expected 129811667.41666667
quietly summarize value if role == "h2015"
scalar f5 = r(mean)
display "homes_2015 = " %20.6f f5
* f6 = share_2015; expected 6.25746680683734
scalar f6 = f1/f5*100
display "share_2015 = " %20.6f f6
* f7 = usd_per_enrolled_2015; expected 39.27761463177906
scalar f7 = f4/f1
display "usd_per_enrolled_2015 = " %20.6f f7
* f8 = enrolled_2025; expected 11487568.0
quietly summarize value if role == "customers2025"
scalar f8 = r(sum)
display "enrolled_2025 = " %20.6f f8
* f9 = potential_mw_2025; expected 10586.226
quietly summarize value if role == "potential2025"
scalar f9 = r(sum)
display "potential_mw_2025 = " %20.6f f9
* f10 = actual_mw_2025; expected 4977.216
quietly summarize value if role == "actual2025"
scalar f10 = r(sum)
display "actual_mw_2025 = " %20.6f f10
* f11 = incentives_2025; expected 306240555.0
quietly summarize value if role == "customer2025"
scalar f11 = r(sum)
display "incentives_2025 = " %20.6f f11
* f12 = homes_2025; expected 144800862.0
quietly summarize value if role == "h2025"
scalar f12 = r(mean)
display "homes_2025 = " %20.6f f12
* f13 = share_2025; expected 7.933356087341524
scalar f13 = f8/f12*100
display "share_2025 = " %20.6f f13
* f14 = usd_per_enrolled_2025; expected 26.65843240275052
scalar f14 = f11/f8
display "usd_per_enrolled_2025 = " %20.6f f14
