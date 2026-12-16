* Reprint the figures of question q523 of chain 920 from q523.csv (Stata; not run here).
* How much of the gas stored for winter sits in salt caverns, which can be drawn fastest on the coldest days?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q523.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = salt_wg_2026-07; expected 295973.0
quietly summarize value if role == "salt_wg_2026-07"
assert r(N) == 1
scalar f1 = r(mean)
display "salt_wg_2026-07 = " %20.6f f1
* f2 = all_wg_2026-07; expected 3137146.0
quietly summarize value if role == "all_wg_2026-07"
assert r(N) == 1
scalar f2 = r(mean)
display "all_wg_2026-07 = " %20.6f f2
* f3 = salt_wg_2016-07; expected 318719.0
quietly summarize value if role == "salt_wg_2016-07"
assert r(N) == 1
scalar f3 = r(mean)
display "salt_wg_2016-07 = " %20.6f f3
* f4 = all_wg_2016-07; expected 3318139.0
quietly summarize value if role == "all_wg_2016-07"
assert r(N) == 1
scalar f4 = r(mean)
display "all_wg_2016-07 = " %20.6f f4
* f5 = salt_wd_2026-01; expected 195315.0
quietly summarize value if role == "salt_wd_2026-01"
assert r(N) == 1
scalar f5 = r(mean)
display "salt_wd_2026-01 = " %20.6f f5
* f6 = all_wd_2026-01; expected 1013819.0
quietly summarize value if role == "all_wd_2026-01"
assert r(N) == 1
scalar f6 = r(mean)
display "all_wd_2026-01 = " %20.6f f6
* f7 = salt_base_2026-07; expected 213067.0
quietly summarize value if role == "salt_base_2026-07"
assert r(N) == 1
scalar f7 = r(mean)
display "salt_base_2026-07 = " %20.6f f7
* f8 = salt_total_2026-07; expected 509039.0
quietly summarize value if role == "salt_total_2026-07"
assert r(N) == 1
scalar f8 = r(mean)
display "salt_total_2026-07 = " %20.6f f8
* f9 = salt_wd_2025; expected 972014.0
quietly summarize value if role == "salt_wd_2025"
scalar f9 = r(sum)
display "salt_wd_2025 = " %20.6f f9
* f10 = all_wd_2025; expected 4127262.0
quietly summarize value if role == "all_wd_2025"
scalar f10 = r(sum)
display "all_wd_2025 = " %20.6f f10
* f11 = salt_wg_share_pct_2026-07; expected 9.434466868931187
scalar f11 = f1/f2*100
display "salt_wg_share_pct_2026-07 = " %20.6f f11
* f12 = salt_wg_share_pct_2016-07; expected 9.605354085528063
scalar f12 = f3/f4*100
display "salt_wg_share_pct_2016-07 = " %20.6f f12
* f13 = salt_wd_share_pct_2026-01; expected 19.26527318979029
scalar f13 = f5/f6*100
display "salt_wd_share_pct_2026-01 = " %20.6f f13
* f14 = salt_wd_share_pct_2025; expected 23.551061212009316
scalar f14 = f9/f10*100
display "salt_wd_share_pct_2025 = " %20.6f f14
