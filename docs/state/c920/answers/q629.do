* Reprint the figures of question q629 of chain 920 from q629.csv (Stata; not run here).
* Which grid signed the most agreements to connect new power plants this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q629.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_grid; expected ercot
quietly summarize value if role == "g25"
levelsof label if role == "g25" & value == r(max), local(f1) clean
display "top_grid = `f1'"
* f2 = top_mw_2025; expected 54644.89
quietly summarize value if role == "g25"
scalar f2 = r(max)
display "top_mw_2025 = " %20.6f f2
* f3 = us_mw_2025; expected 112118.13
quietly summarize value if role == "us25"
assert r(N) == 1
scalar f3 = r(mean)
display "us_mw_2025 = " %20.6f f3
* f4 = top_share_us_pct; expected 48.73867411095779
scalar f4 = f2/f3*100
display "top_share_us_pct = " %20.6f f4
* f5 = top_projects_2025; expected 214.0
quietly summarize value if role == "ep"
assert r(N) == 1
scalar f5 = r(mean)
display "top_projects_2025 = " %20.6f f5
* f6 = top_mw_2024; expected 29014.6
quietly summarize value if role == "e24"
assert r(N) == 1
scalar f6 = r(mean)
display "top_mw_2024 = " %20.6f f6
* f7 = caiso_mw_2025; expected 30959.97
quietly summarize value if role == "c25"
assert r(N) == 1
scalar f7 = r(mean)
display "caiso_mw_2025 = " %20.6f f7
* f8 = miso_mw_2025; expected 24271.06
quietly summarize value if role == "m25"
assert r(N) == 1
scalar f8 = r(mean)
display "miso_mw_2025 = " %20.6f f8
* f9 = ercot_dated; expected 129248.48999999999
quietly summarize value if role == "d_ercot"
scalar f9 = r(sum)
display "ercot_dated = " %20.6f f9
* f10 = ercot_all; expected 132566.07
quietly summarize value if role == "a_ercot"
assert r(N) == 1
scalar f10 = r(mean)
display "ercot_all = " %20.6f f10
* f11 = ercot_dated_share_pct; expected 97.49741393103075
scalar f11 = f9/f10*100
display "ercot_dated_share_pct = " %20.6f f11
* f12 = pjm_dated; expected 2293.3
quietly summarize value if role == "d_pjm"
scalar f12 = r(sum)
display "pjm_dated = " %20.6f f12
* f13 = pjm_all; expected 44065.82
quietly summarize value if role == "a_pjm"
assert r(N) == 1
scalar f13 = r(mean)
display "pjm_all = " %20.6f f13
* f14 = pjm_dated_share_pct; expected 5.204260354170194
scalar f14 = f12/f13*100
display "pjm_dated_share_pct = " %20.6f f14
* f15 = nyiso_dated; expected 6931.4
quietly summarize value if role == "d_nyiso"
scalar f15 = r(sum)
display "nyiso_dated = " %20.6f f15
* f16 = nyiso_all; expected 6931.4
quietly summarize value if role == "a_nyiso"
assert r(N) == 1
scalar f16 = r(mean)
display "nyiso_all = " %20.6f f16
* f17 = nyiso_dated_share_pct; expected 100.0
scalar f17 = f15/f16*100
display "nyiso_dated_share_pct = " %20.6f f17
