* Reprint the figures of question q400 of chain 920 from q400.csv (Stata; not run here).
* Does Scotland get more of its electricity from wind and other renewables than England does?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q400.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = renewable_scotland_2025; expected 39026910.0
quietly summarize value if role == "ren_scotland"
scalar f1 = r(sum)
display "renewable_scotland_2025 = " %20.6f f1
* f2 = generated_scotland_2025; expected 54014912.844
quietly summarize value if role == "gen_scotland"
assert r(N) == 1
scalar f2 = r(mean)
display "generated_scotland_2025 = " %20.6f f2
* f3 = renewable_share_scotland_2025; expected 72.25210214207561
scalar f3 = f1/f2*100
display "renewable_share_scotland_2025 = " %20.6f f3
* f4 = wind_scotland_2025; expected 30850020.0
quietly summarize value if role == "wind_scotland"
scalar f4 = r(sum)
display "wind_scotland_2025 = " %20.6f f4
* f5 = consumption_scotland_2025; expected 27997217.332
quietly summarize value if role == "con_scotland"
assert r(N) == 1
scalar f5 = r(mean)
display "consumption_scotland_2025 = " %20.6f f5
* f6 = renewable_england_2025; expected 101650800.2
quietly summarize value if role == "ren_england"
scalar f6 = r(sum)
display "renewable_england_2025 = " %20.6f f6
* f7 = generated_england_2025; expected 208851006.865
quietly summarize value if role == "gen_england"
assert r(N) == 1
scalar f7 = r(mean)
display "generated_england_2025 = " %20.6f f7
* f8 = renewable_share_england_2025; expected 48.6714436889004
scalar f8 = f6/f7*100
display "renewable_share_england_2025 = " %20.6f f8
* f9 = wind_england_2025; expected 47710870.2
quietly summarize value if role == "wind_england"
scalar f9 = r(sum)
display "wind_england_2025 = " %20.6f f9
* f10 = consumption_england_2025; expected 231592092.809
quietly summarize value if role == "con_england"
assert r(N) == 1
scalar f10 = r(mean)
display "consumption_england_2025 = " %20.6f f10
* f11 = scotland_wind_over_consumption_2025; expected 110.18959360914533
scalar f11 = f4/f5*100
display "scotland_wind_over_consumption_2025 = " %20.6f f11
* f12 = scotland_transfer_to_england_2025; expected 18518766.0
quietly summarize value if role == "tr_sc_en"
assert r(N) == 1
scalar f12 = r(mean)
display "scotland_transfer_to_england_2025 = " %20.6f f12
* f13 = transfer_share_of_generation; expected 34.28454296220729
scalar f13 = f12/f2*100
display "transfer_share_of_generation = " %20.6f f13
