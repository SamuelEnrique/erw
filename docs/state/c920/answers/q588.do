* Reprint the figures of question q588 of chain 920 from q588.csv (Stata; not run here).
* How much of the Faroe Islands' electricity comes from wind and water, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q588.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_mwh_2025; expected 506249.0
quietly summarize value if role == "total_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "total_mwh_2025 = " %20.6f f1
* f2 = wind_mwh_2025; expected 147523.0
quietly summarize value if role == "wind_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "wind_mwh_2025 = " %20.6f f2
* f3 = hydro_mwh_2025; expected 102421.0
quietly summarize value if role == "hydro_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "hydro_mwh_2025 = " %20.6f f3
* f4 = thermal_mwh_2025; expected 250245.0
quietly summarize value if role == "thermal_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "thermal_mwh_2025 = " %20.6f f4
* f5 = wind_share_pct_2025; expected 29.1404032403027
scalar f5 = f2/f1*100
display "wind_share_pct_2025 = " %20.6f f5
* f6 = hydro_share_pct_2025; expected 20.23134860513305
scalar f6 = f3/f1*100
display "hydro_share_pct_2025 = " %20.6f f6
* f7 = thermal_share_pct_2025; expected 49.431208753004945
scalar f7 = f4/f1*100
display "thermal_share_pct_2025 = " %20.6f f7
* f8 = total_mwh_2015; expected 314409.0
quietly summarize value if role == "total_2015"
assert r(N) == 1
scalar f8 = r(mean)
display "total_mwh_2015 = " %20.6f f8
* f9 = wind_mwh_2015; expected 55789.0
quietly summarize value if role == "wind_2015"
assert r(N) == 1
scalar f9 = r(mean)
display "wind_mwh_2015 = " %20.6f f9
* f10 = hydro_mwh_2015; expected 133081.0
quietly summarize value if role == "hydro_2015"
assert r(N) == 1
scalar f10 = r(mean)
display "hydro_mwh_2015 = " %20.6f f10
* f11 = thermal_mwh_2015; expected 125539.0
quietly summarize value if role == "thermal_2015"
assert r(N) == 1
scalar f11 = r(mean)
display "thermal_mwh_2015 = " %20.6f f11
* f12 = wind_share_pct_2015; expected 17.744084933955452
scalar f12 = f9/f8*100
display "wind_share_pct_2015 = " %20.6f f12
* f13 = hydro_share_pct_2015; expected 42.32735068016501
scalar f13 = f10/f8*100
display "hydro_share_pct_2015 = " %20.6f f13
* f14 = thermal_share_pct_2015; expected 39.92856438587954
scalar f14 = f11/f8*100
display "thermal_share_pct_2015 = " %20.6f f14
