* Reprint the figures of question q507 of chain 920 from q507.csv (Stata; not run here).
* How much of Kenya's electricity comes from the heat under the ground?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q507.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = geo_mw_2024; expected 943.7
quietly summarize value if role == "geo_2024"
assert r(N) == 1
scalar f1 = r(mean)
display "geo_mw_2024 = " %20.6f f1
* f2 = total_mw_2024; expected 3778.5
quietly summarize value if role == "total_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "total_mw_2024 = " %20.6f f2
* f3 = hydro_mw_2024; expected 872.4
quietly summarize value if role == "hydro_2024"
assert r(N) == 1
scalar f3 = r(mean)
display "hydro_mw_2024 = " %20.6f f3
* f4 = geo_share_pct_2024; expected 24.975519385999736
scalar f4 = f1/f2*100
display "geo_share_pct_2024 = " %20.6f f4
* f5 = geo_mw_2025; expected 943.7
quietly summarize value if role == "geo_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "geo_mw_2025 = " %20.6f f5
* f6 = total_mw_2025; expected 3840.8
quietly summarize value if role == "total_2025"
assert r(N) == 1
scalar f6 = r(mean)
display "total_mw_2025 = " %20.6f f6
* f7 = hydro_mw_2025; expected 872.5
quietly summarize value if role == "hydro_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "hydro_mw_2025 = " %20.6f f7
* f8 = geo_share_pct_2025; expected 24.570401999583417
scalar f8 = f5/f6*100
display "geo_share_pct_2025 = " %20.6f f8
* f9 = geo_mw_2026; expected 1013.68
quietly summarize value if role == "geo_2026"
assert r(N) == 1
scalar f9 = r(mean)
display "geo_mw_2026 = " %20.6f f9
* f10 = total_mw_2026; expected 3987.2
quietly summarize value if role == "total_2026"
assert r(N) == 1
scalar f10 = r(mean)
display "total_mw_2026 = " %20.6f f10
* f11 = hydro_mw_2026; expected 872.57
quietly summarize value if role == "hydro_2026"
assert r(N) == 1
scalar f11 = r(mean)
display "hydro_mw_2026 = " %20.6f f11
* f12 = geo_share_pct_2026; expected 25.423354735152486
scalar f12 = f9/f10*100
display "geo_share_pct_2026 = " %20.6f f12
