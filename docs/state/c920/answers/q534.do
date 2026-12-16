* Reprint the figures of question q534 of chain 920 from q534.csv (Stata; not run here).
* How many power stations does Britain have, and what fuels the largest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q534.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = stations; expected 1364.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "stations = " %20.6f f1
* f2 = mw; expected 85099.538665
quietly summarize value if role == "all"
scalar f2 = r(sum)
display "mw = " %20.6f f2
* f3 = largest_mw; expected 2580.0
quietly summarize value if role == "all"
scalar f3 = r(max)
display "largest_mw = " %20.6f f3
* f4 = largest; expected Drax Power Station Biomass Units
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f4) clean
display "largest = `f4'"
* f5 = mw_bioenergy; expected 3838.316
quietly summarize value if role == "t_bioenergy"
scalar f5 = r(sum)
display "mw_bioenergy = " %20.6f f5
* f6 = mw_fossil_fuel; expected 34720.2
quietly summarize value if role == "t_fossil_fuel"
scalar f6 = r(sum)
display "mw_fossil_fuel = " %20.6f f6
* f7 = mw_hydro; expected 1466.547
quietly summarize value if role == "t_hydro"
scalar f7 = r(sum)
display "mw_hydro = " %20.6f f7
* f8 = mw_nuclear; expected 5883.0
quietly summarize value if role == "t_nuclear"
scalar f8 = r(sum)
display "mw_nuclear = " %20.6f f8
* f9 = mw_pumped_hydro; expected 2900.0
quietly summarize value if role == "t_pumped_hydro"
scalar f9 = r(sum)
display "mw_pumped_hydro = " %20.6f f9
* f10 = mw_solar; expected 6453.982265
quietly summarize value if role == "t_solar"
scalar f10 = r(sum)
display "mw_solar = " %20.6f f10
* f11 = mw_wind; expected 29837.4934
quietly summarize value if role == "t_wind"
scalar f11 = r(sum)
display "mw_wind = " %20.6f f11
* f12 = share_pct_bioenergy; expected 4.510384028178796
scalar f12 = f5/f2*100
display "share_pct_bioenergy = " %20.6f f12
* f13 = share_pct_fossil_fuel; expected 40.79951612508545
scalar f13 = f6/f2*100
display "share_pct_fossil_fuel = " %20.6f f13
* f14 = share_pct_hydro; expected 1.7233313164871078
scalar f14 = f7/f2*100
display "share_pct_hydro = " %20.6f f14
* f15 = share_pct_nuclear; expected 6.913080954714481
scalar f15 = f8/f2*100
display "share_pct_nuclear = " %20.6f f15
* f16 = share_pct_pumped_hydro; expected 3.4077740555281304
scalar f16 = f9/f2*100
display "share_pct_pumped_hydro = " %20.6f f16
* f17 = share_pct_solar; expected 7.584039075001958
scalar f17 = f10/f2*100
display "share_pct_solar = " %20.6f f17
* f18 = share_pct_wind; expected 35.06187444500408
scalar f18 = f11/f2*100
display "share_pct_wind = " %20.6f f18
