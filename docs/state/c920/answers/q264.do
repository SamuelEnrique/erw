* Reprint the figures of question q264 of chain 920 from q264.csv (Stata; not run here).
* On the windiest day of 2026, how much of the lower 48's electricity came from the wind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q264.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = max_wind_mwh; expected 2055367.0
quietly summarize value if role == "max_wind"
scalar f1 = r(sum)
display "max_wind_mwh = " %20.6f f1
* f2 = max_all_mwh; expected 11132170.0
quietly summarize value if role == "max_all"
scalar f2 = r(sum)
display "max_all_mwh = " %20.6f f2
* f3 = max_share_pct; expected 18.463309489524505
scalar f3 = f1/f2*100
display "max_share_pct = " %20.6f f3
* f4 = year_wind_mwh; expected 187003463.0
quietly summarize value if role == "dwind"
scalar f4 = r(sum)
display "year_wind_mwh = " %20.6f f4
* f5 = year_all_mwh; expected 1842428198.0
quietly summarize value if role == "dall"
scalar f5 = r(sum)
display "year_all_mwh = " %20.6f f5
* f6 = year_share_pct; expected 10.149837220413623
scalar f6 = f4/f5*100
display "year_share_pct = " %20.6f f6
* f7 = days; expected 151.0
quietly summarize value if role == "dall"
scalar f7 = r(N)
display "days = " %20.6f f7
