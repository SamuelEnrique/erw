* Reprint the figures of question q418 of chain 920 from q418.csv (Stata; not run here).
* How much of Spain's electricity came from the sun this year, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q418.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pv_mwh_2020; expected 15302144.732
quietly summarize value if role == "solar_photovoltaic2020"
scalar f1 = r(sum)
display "pv_mwh_2020 = " %20.6f f1
* f2 = ren_2020; expected 110605198.34300001
quietly summarize value if role == "renewable_generation2020"
scalar f2 = r(sum)
display "ren_2020 = " %20.6f f2
* f3 = nonren_2020; expected 138042111.25
quietly summarize value if role == "non_renewable_generation2020"
scalar f3 = r(sum)
display "nonren_2020 = " %20.6f f3
* f4 = gen_2020; expected 248647309.59300002
quietly summarize value if role == "gen2020"
scalar f4 = r(sum)
display "gen_2020 = " %20.6f f4
* f5 = st_mwh_2020; expected 4538310.13
quietly summarize value if role == "thermal_solar2020"
scalar f5 = r(sum)
display "st_mwh_2020 = " %20.6f f5
* f6 = pv_mwh_2025; expected 50272834.212
quietly summarize value if role == "solar_photovoltaic2025"
scalar f6 = r(sum)
display "pv_mwh_2025 = " %20.6f f6
* f7 = ren_2025; expected 151053004.99450007
quietly summarize value if role == "renewable_generation2025"
scalar f7 = r(sum)
display "ren_2025 = " %20.6f f7
* f8 = nonren_2025; expected 121268305.7615
quietly summarize value if role == "non_renewable_generation2025"
scalar f8 = r(sum)
display "nonren_2025 = " %20.6f f8
* f9 = gen_2025; expected 272321310.7560001
quietly summarize value if role == "gen2025"
scalar f9 = r(sum)
display "gen_2025 = " %20.6f f9
* f10 = st_mwh_2025; expected 3681999.522
quietly summarize value if role == "thermal_solar2025"
scalar f10 = r(sum)
display "st_mwh_2025 = " %20.6f f10
* f11 = pv_share_2020; expected 6.154156567005457
scalar f11 = f1/f4*100
display "pv_share_2020 = " %20.6f f11
* f12 = pv_share_2025; expected 18.460852025291718
scalar f12 = f6/f9*100
display "pv_share_2025 = " %20.6f f12
* f13 = pv_times; expected 3.2853456226217057
scalar f13 = f6/f1
display "pv_times = " %20.6f f13
