* Reprint the figures of question q553 of chain 920 from q553.csv (Stata; not run here).
* What is waiting to connect to Texas's grid: batteries, solar, wind or gas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q553.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = battery_mw; expected 152388.89
quietly summarize value if role == "battery"
scalar f1 = r(sum)
display "battery_mw = " %20.6f f1
* f2 = solar_mw; expected 140923.05
quietly summarize value if role == "solar"
scalar f2 = r(sum)
display "solar_mw = " %20.6f f2
* f3 = wind_mw; expected 44442.39
quietly summarize value if role == "wind"
scalar f3 = r(sum)
display "wind_mw = " %20.6f f3
* f4 = gas_mw; expected 88178.17
quietly summarize value if role == "gas"
scalar f4 = r(sum)
display "gas_mw = " %20.6f f4
* f5 = other_mw; expected 4300.15
quietly summarize value if role == "other"
scalar f5 = r(sum)
display "other_mw = " %20.6f f5
* f6 = all_mw; expected 430232.65
quietly summarize value if role == "all"
scalar f6 = r(sum)
display "all_mw = " %20.6f f6
* f7 = battery_share_pct; expected 35.42011281570564
scalar f7 = f1/f6*100
display "battery_share_pct = " %20.6f f7
* f8 = solar_share_pct; expected 32.75508030364501
scalar f8 = f2/f6*100
display "solar_share_pct = " %20.6f f8
* f9 = wind_share_pct; expected 10.329850605248113
scalar f9 = f3/f6*100
display "wind_share_pct = " %20.6f f9
* f10 = gas_share_pct; expected 20.4954621644824
scalar f10 = f4/f6*100
display "gas_share_pct = " %20.6f f10
* f11 = battery_positions; expected 815.0
quietly summarize value if role == "battery"
scalar f11 = r(N)
display "battery_positions = " %20.6f f11
* f12 = solar_positions; expected 555.0
quietly summarize value if role == "solar"
scalar f12 = r(N)
display "solar_positions = " %20.6f f12
* f13 = wind_positions; expected 121.0
quietly summarize value if role == "wind"
scalar f13 = r(N)
display "wind_positions = " %20.6f f13
* f14 = gas_positions; expected 139.0
quietly summarize value if role == "gas"
scalar f14 = r(N)
display "gas_positions = " %20.6f f14
