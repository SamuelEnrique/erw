* Reprint the figures of question q62 of chain 920 from q62.csv (Stata; not run here).
* What happens to the grid at midnight on New Year's Eve: does use rise, fall or stay flat over the hours around it?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q62.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nye_20_mw; expected 20282.0
quietly summarize value if role == "nye_20"
assert r(N) == 1
scalar f1 = r(mean)
display "nye_20_mw = " %20.6f f1
* f2 = nye_21_mw; expected 19477.0
quietly summarize value if role == "nye_21"
assert r(N) == 1
scalar f2 = r(mean)
display "nye_21_mw = " %20.6f f2
* f3 = nye_22_mw; expected 18779.0
quietly summarize value if role == "nye_22"
assert r(N) == 1
scalar f3 = r(mean)
display "nye_22_mw = " %20.6f f3
* f4 = nye_23_mw; expected 18173.0
quietly summarize value if role == "nye_23"
assert r(N) == 1
scalar f4 = r(mean)
display "nye_23_mw = " %20.6f f4
* f5 = nye_00_mw; expected 17570.0
quietly summarize value if role == "nye_00"
assert r(N) == 1
scalar f5 = r(mean)
display "nye_00_mw = " %20.6f f5
* f6 = nye_01_mw; expected 17118.0
quietly summarize value if role == "nye_01"
assert r(N) == 1
scalar f6 = r(mean)
display "nye_01_mw = " %20.6f f6
* f7 = nye_02_mw; expected 16746.0
quietly summarize value if role == "nye_02"
assert r(N) == 1
scalar f7 = r(mean)
display "nye_02_mw = " %20.6f f7
* f8 = nye_midnight_change_pct; expected -3.3181092830022574
scalar f8 = (f5/f4-1)*100
display "nye_midnight_change_pct = " %20.6f f8
* f9 = dec_23_mean_mw; expected 17799.36842105263
quietly summarize value if role == "dec_23"
scalar f9 = r(mean)
display "dec_23_mean_mw = " %20.6f f9
* f10 = dec_00_mean_mw; expected 17085.736842105263
quietly summarize value if role == "dec_00"
scalar f10 = r(mean)
display "dec_00_mean_mw = " %20.6f f10
* f11 = dec_midnight_change_pct; expected -4.009308431996395
scalar f11 = (f10/f9-1)*100
display "dec_midnight_change_pct = " %20.6f f11
* f12 = dec_nights; expected 19.0
quietly summarize value if role == "dec_00"
scalar f12 = r(N)
display "dec_nights = " %20.6f f12
