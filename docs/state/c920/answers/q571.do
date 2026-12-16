* Reprint the figures of question q571 of chain 920 from q571.csv (Stata; not run here).
* What is waiting to connect to the grid of the central plains (the Southwest Power Pool): batteries, solar, wind or gas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q571.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_mw; expected 133972.909
quietly summarize value if role == "all"
scalar f1 = r(sum)
display "all_mw = " %20.6f f1
* f2 = positions; expected 624.0
quietly summarize value if role == "all"
scalar f2 = r(N)
display "positions = " %20.6f f2
* f3 = battery_mw; expected 30412.87
quietly summarize value if role == "battery"
scalar f3 = r(sum)
display "battery_mw = " %20.6f f3
* f4 = battery_share_pct; expected 22.700761091930904
scalar f4 = f3/f1*100
display "battery_share_pct = " %20.6f f4
* f5 = battery_positions; expected 189.0
quietly summarize value if role == "battery"
scalar f5 = r(N)
display "battery_positions = " %20.6f f5
* f6 = hybrid_mw; expected 19261.8
quietly summarize value if role == "hybrid"
scalar f6 = r(sum)
display "hybrid_mw = " %20.6f f6
* f7 = hybrid_share_pct; expected 14.377384311331179
scalar f7 = f6/f1*100
display "hybrid_share_pct = " %20.6f f7
* f8 = hybrid_positions; expected 88.0
quietly summarize value if role == "hybrid"
scalar f8 = r(N)
display "hybrid_positions = " %20.6f f8
* f9 = solar_mw; expected 26516.305
quietly summarize value if role == "solar"
scalar f9 = r(sum)
display "solar_mw = " %20.6f f9
* f10 = solar_share_pct; expected 19.79228875294482
scalar f10 = f9/f1*100
display "solar_share_pct = " %20.6f f10
* f11 = solar_positions; expected 141.0
quietly summarize value if role == "solar"
scalar f11 = r(N)
display "solar_positions = " %20.6f f11
* f12 = wind_mw; expected 22841.46
quietly summarize value if role == "wind"
scalar f12 = r(sum)
display "wind_mw = " %20.6f f12
* f13 = wind_share_pct; expected 17.049312559153282
scalar f13 = f12/f1*100
display "wind_share_pct = " %20.6f f13
* f14 = wind_positions; expected 109.0
quietly summarize value if role == "wind"
scalar f14 = r(N)
display "wind_positions = " %20.6f f14
* f15 = thermal_mw; expected 34940.474
quietly summarize value if role == "thermal"
scalar f15 = r(sum)
display "thermal_mw = " %20.6f f15
* f16 = thermal_share_pct; expected 26.080253284639802
scalar f16 = f15/f1*100
display "thermal_share_pct = " %20.6f f16
* f17 = thermal_positions; expected 97.0
quietly summarize value if role == "thermal"
scalar f17 = r(N)
display "thermal_positions = " %20.6f f17
