* Reprint the figures of question q666 of chain 920 from q666.csv (Stata; not run here).
* How often do California's batteries fill and empty in a winter day, against a summer day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q666.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = winter_days; expected 90.0
quietly summarize value if role == "win"
scalar f1 = r(N)
display "winter_days = " %20.6f f1
* f2 = summer_days; expected 92.0
quietly summarize value if role == "sum"
scalar f2 = r(N)
display "summer_days = " %20.6f f2
* f3 = winter_mean_mwh; expected 37512.47776666666
quietly summarize value if role == "win"
scalar f3 = r(mean)
display "winter_mean_mwh = " %20.6f f3
* f4 = summer_mean_mwh; expected 46866.48732608696
quietly summarize value if role == "sum"
scalar f4 = r(mean)
display "summer_mean_mwh = " %20.6f f4
* f5 = dec_days_2025; expected 13.0
quietly summarize value if role == "d25"
scalar f5 = r(N)
display "dec_days_2025 = " %20.6f f5
* f6 = dec_days_2026; expected 13.0
quietly summarize value if role == "d26"
scalar f6 = r(N)
display "dec_days_2026 = " %20.6f f6
* f7 = dec25_mean; expected 36476.217923076925
quietly summarize value if role == "d25"
scalar f7 = r(mean)
display "dec25_mean = " %20.6f f7
* f8 = dec26_mean; expected 44884.63469230769
quietly summarize value if role == "d26"
scalar f8 = r(mean)
display "dec26_mean = " %20.6f f8
* f9 = dec_pct_2026_on_2025; expected 23.051777974796895
scalar f9 = (f8/f7-1)*100
display "dec_pct_2026_on_2025 = " %20.6f f9
