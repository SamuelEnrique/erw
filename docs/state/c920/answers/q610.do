* Reprint the figures of question q610 of chain 920 from q610.csv (Stata; not run here).
* Which part of Britain makes the most electricity from renewables?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q610.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_region; expected scotland
quietly summarize value if role == "reg"
levelsof label if role == "reg" & value == r(max), local(f1) clean
display "top_region = `f1'"
* f2 = top_mwh_2025; expected 39023152.259
quietly summarize value if role == "top"
assert r(N) == 1
scalar f2 = r(mean)
display "top_mwh_2025 = " %20.6f f2
* f3 = second_mwh_2025; expected 34840108.308
quietly summarize value if role == "second"
assert r(N) == 1
scalar f3 = r(mean)
display "second_mwh_2025 = " %20.6f f3
* f4 = second_region; expected yorkshire_humber
quietly summarize value if role == "second"
levelsof label if role == "second" & value == r(max), local(f4) clean
display "second_region = `f4'"
* f5 = uk_mwh_2025; expected 152909011.524
quietly summarize value if role == "uk"
assert r(N) == 1
scalar f5 = r(mean)
display "uk_mwh_2025 = " %20.6f f5
* f6 = top_share_pct; expected 25.520505214223483
scalar f6 = f2/f5*100
display "top_share_pct = " %20.6f f6
* f7 = regions; expected 12.0
quietly summarize value if role == "reg"
scalar f7 = r(N)
display "regions = " %20.6f f7
* f8 = scotland_mwh_2015; expected 21717019.101
quietly summarize value if role == "sco15"
assert r(N) == 1
scalar f8 = r(mean)
display "scotland_mwh_2015 = " %20.6f f8
* f9 = scotland_onshore_wind_mwh_2025; expected 21979770.966
quietly summarize value if role == "scow"
assert r(N) == 1
scalar f9 = r(mean)
display "scotland_onshore_wind_mwh_2025 = " %20.6f f9
