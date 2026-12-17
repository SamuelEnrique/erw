* Reprint the figures of question q632 of chain 920 from q632.csv (Stata; not run here).
* How much of the UK's power plant capacity is connected to local networks rather than the national grid?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q632.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dist_mw_2011; expected 15040.9721
quietly summarize value if role == "dist2011"
assert r(N) == 1
scalar f1 = r(mean)
display "dist_mw_2011 = " %20.6f f1
* f2 = all_mw_2011; expected 95931.0218
quietly summarize value if role == "all2011"
assert r(N) == 1
scalar f2 = r(mean)
display "all_mw_2011 = " %20.6f f2
* f3 = trans_mw_2011; expected 80890.0497
quietly summarize value if role == "trans2011"
assert r(N) == 1
scalar f3 = r(mean)
display "trans_mw_2011 = " %20.6f f3
* f4 = dist_share_pct_2011; expected 15.678944952090564
scalar f4 = f1/f2*100
display "dist_share_pct_2011 = " %20.6f f4
* f5 = dist_mw_2025; expected 42436.5755
quietly summarize value if role == "dist2025"
assert r(N) == 1
scalar f5 = r(mean)
display "dist_mw_2025 = " %20.6f f5
* f6 = all_mw_2025; expected 111103.434
quietly summarize value if role == "all2025"
assert r(N) == 1
scalar f6 = r(mean)
display "all_mw_2025 = " %20.6f f6
* f7 = trans_mw_2025; expected 68666.8586
quietly summarize value if role == "trans2025"
assert r(N) == 1
scalar f7 = r(mean)
display "trans_mw_2025 = " %20.6f f7
* f8 = dist_share_pct_2025; expected 38.19555703381769
scalar f8 = f5/f6*100
display "dist_share_pct_2025 = " %20.6f f8
* f9 = dist_solar_mw_2025; expected 21331.4937
quietly summarize value if role == "dsol"
assert r(N) == 1
scalar f9 = r(mean)
display "dist_solar_mw_2025 = " %20.6f f9
* f10 = dist_solar_share_pct_2025; expected 50.266765045638515
scalar f10 = f9/f5*100
display "dist_solar_share_pct_2025 = " %20.6f f10
