* Reprint the figures of question q682 of chain 920 from q682.csv (Stata; not run here).
* How cold was the coldest hour of last winter where each grid's weather is measured, against the winter before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q682.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = min_f_miso_w2526; expected -6.87
quietly summarize value if role == "min_miso_w2526"
assert r(N) == 1
scalar f1 = r(mean)
display "min_f_miso_w2526 = " %20.6f f1
* f2 = min_f_spp_w2425; expected -4.7
quietly summarize value if role == "min_spp_w2425"
assert r(N) == 1
scalar f2 = r(mean)
display "min_f_spp_w2425 = " %20.6f f2
* f3 = min_f_miso_w2425; expected -3.02
quietly summarize value if role == "min_miso_w2425"
assert r(N) == 1
scalar f3 = r(mean)
display "min_f_miso_w2425 = " %20.6f f3
* f4 = min_f_spp_w2526; expected 0.41
quietly summarize value if role == "min_spp_w2526"
assert r(N) == 1
scalar f4 = r(mean)
display "min_f_spp_w2526 = " %20.6f f4
* f5 = min_f_isone_w2526; expected 1.86
quietly summarize value if role == "min_isone_w2526"
assert r(N) == 1
scalar f5 = r(mean)
display "min_f_isone_w2526 = " %20.6f f5
* f6 = min_f_pjm_w2526; expected 2.3
quietly summarize value if role == "min_pjm_w2526"
assert r(N) == 1
scalar f6 = r(mean)
display "min_f_pjm_w2526 = " %20.6f f6
* f7 = min_f_nyiso_w2526; expected 3.5
quietly summarize value if role == "min_nyiso_w2526"
assert r(N) == 1
scalar f7 = r(mean)
display "min_f_nyiso_w2526 = " %20.6f f7
* f8 = min_f_pjm_w2425; expected 4.39
quietly summarize value if role == "min_pjm_w2425"
assert r(N) == 1
scalar f8 = r(mean)
display "min_f_pjm_w2425 = " %20.6f f8
* f9 = min_f_isone_w2425; expected 7.24
quietly summarize value if role == "min_isone_w2425"
assert r(N) == 1
scalar f9 = r(mean)
display "min_f_isone_w2425 = " %20.6f f9
* f10 = min_f_nyiso_w2425; expected 9.54
quietly summarize value if role == "min_nyiso_w2425"
assert r(N) == 1
scalar f10 = r(mean)
display "min_f_nyiso_w2425 = " %20.6f f10
* f11 = min_f_ercot_w2425; expected 20.26
quietly summarize value if role == "min_ercot_w2425"
assert r(N) == 1
scalar f11 = r(mean)
display "min_f_ercot_w2425 = " %20.6f f11
* f12 = min_f_ercot_w2526; expected 20.68
quietly summarize value if role == "min_ercot_w2526"
assert r(N) == 1
scalar f12 = r(mean)
display "min_f_ercot_w2526 = " %20.6f f12
* f13 = min_f_caiso_w2526; expected 43.1
quietly summarize value if role == "min_caiso_w2526"
assert r(N) == 1
scalar f13 = r(mean)
display "min_f_caiso_w2526 = " %20.6f f13
* f14 = min_f_caiso_w2425; expected 43.87
quietly summarize value if role == "min_caiso_w2425"
assert r(N) == 1
scalar f14 = r(mean)
display "min_f_caiso_w2425 = " %20.6f f14
