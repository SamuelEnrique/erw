* Reprint the figures of question q469 of chain 920 from q469.csv (Stata; not run here).
* How much battery capacity is waiting to connect to the grid, against solar?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q469.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = battery_parts_mw; expected 544128.1977656098
quietly summarize value if role == "battery_parts"
scalar f1 = r(sum)
display "battery_parts_mw = " %20.6f f1
* f2 = solar_parts_mw; expected 772574.1020234873
quietly summarize value if role == "solar_parts"
scalar f2 = r(sum)
display "solar_parts_mw = " %20.6f f2
* f3 = battery_on_solar_parts; expected 70.43055110706618
scalar f3 = f1/f2*100
display "battery_on_solar_parts = " %20.6f f3
* f4 = mw_all; expected 1864769.8021490783
quietly summarize value if role == "all"
scalar f4 = r(sum)
display "mw_all = " %20.6f f4
* f5 = n_all; expected 8513.0
quietly summarize value if role == "all"
scalar f5 = r(N)
display "n_all = " %20.6f f5
* f6 = mw_Battery; expected 385329.80619320984
quietly summarize value if role == "Battery"
scalar f6 = r(sum)
display "mw_Battery = " %20.6f f6
* f7 = n_Battery; expected 2078.0
quietly summarize value if role == "Battery"
scalar f7 = r(N)
display "n_Battery = " %20.6f f7
* f8 = mw_Solar; expected 396614.7226106874
quietly summarize value if role == "Solar"
scalar f8 = r(sum)
display "mw_Solar = " %20.6f f8
* f9 = n_Solar; expected 2742.0
quietly summarize value if role == "Solar"
scalar f9 = r(N)
display "n_Solar = " %20.6f f9
* f10 = mw_Solar+Battery; expected 503794.2432052
quietly summarize value if role == "Solar+Battery"
scalar f10 = r(sum)
display "mw_Solar+Battery = " %20.6f f10
* f11 = n_Solar+Battery; expected 1716.0
quietly summarize value if role == "Solar+Battery"
scalar f11 = r(N)
display "n_Solar+Battery = " %20.6f f11
* f12 = mw_Wind; expected 177763.7903991417
quietly summarize value if role == "Wind"
scalar f12 = r(sum)
display "mw_Wind = " %20.6f f12
* f13 = n_Wind; expected 751.0
quietly summarize value if role == "Wind"
scalar f13 = r(N)
display "n_Wind = " %20.6f f13
* f14 = mw_Gas; expected 240023.853
quietly summarize value if role == "Gas"
scalar f14 = r(sum)
display "mw_Gas = " %20.6f f14
* f15 = n_Gas; expected 622.0
quietly summarize value if role == "Gas"
scalar f15 = r(N)
display "n_Gas = " %20.6f f15
