* Reprint the figures of question q459 of chain 920 from q459.csv (Stata; not run here).
* Was last Christmas Day warmer or colder than the Christmases before, where the grid's weather is measured?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q459.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = caiso_2025; expected 60.084
quietly summarize value if role == "caiso_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "caiso_2025 = " %20.6f f1
* f2 = caiso_mean_2019_2024; expected 55.755833333333335
quietly summarize value if role == "caiso_before"
scalar f2 = r(mean)
display "caiso_mean_2019_2024 = " %20.6f f2
* f3 = ercot_2025; expected 69.865
quietly summarize value if role == "ercot_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "ercot_2025 = " %20.6f f3
* f4 = ercot_mean_2019_2024; expected 53.43383333333333
quietly summarize value if role == "ercot_before"
scalar f4 = r(mean)
display "ercot_mean_2019_2024 = " %20.6f f4
* f5 = isone_2025; expected 30.548
quietly summarize value if role == "isone_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "isone_2025 = " %20.6f f5
* f6 = isone_mean_2019_2024; expected 35.10183333333333
quietly summarize value if role == "isone_before"
scalar f6 = r(mean)
display "isone_mean_2019_2024 = " %20.6f f6
* f7 = miso_2025; expected 40.93
quietly summarize value if role == "miso_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "miso_2025 = " %20.6f f7
* f8 = miso_mean_2019_2024; expected 32.702
quietly summarize value if role == "miso_before"
scalar f8 = r(mean)
display "miso_mean_2019_2024 = " %20.6f f8
* f9 = nyiso_2025; expected 36.698
quietly summarize value if role == "nyiso_2025"
assert r(N) == 1
scalar f9 = r(mean)
display "nyiso_2025 = " %20.6f f9
* f10 = nyiso_mean_2019_2024; expected 37.19566666666667
quietly summarize value if role == "nyiso_before"
scalar f10 = r(mean)
display "nyiso_mean_2019_2024 = " %20.6f f10
* f11 = pjm_2025; expected 42.366
quietly summarize value if role == "pjm_2025"
assert r(N) == 1
scalar f11 = r(mean)
display "pjm_2025 = " %20.6f f11
* f12 = pjm_mean_2019_2024; expected 37.324999999999996
quietly summarize value if role == "pjm_before"
scalar f12 = r(mean)
display "pjm_mean_2019_2024 = " %20.6f f12
* f13 = spp_2025; expected 57.71
quietly summarize value if role == "spp_2025"
assert r(N) == 1
scalar f13 = r(mean)
display "spp_2025 = " %20.6f f13
* f14 = spp_mean_2019_2024; expected 37.739666666666665
quietly summarize value if role == "spp_before"
scalar f14 = r(mean)
display "spp_mean_2019_2024 = " %20.6f f14
