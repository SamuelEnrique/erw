* Reprint the figures of question q116 of chain 920 from q116.csv (Stata; not run here).
* Does the United States make more electricity than China?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q116.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us24; expected 4392552346.23
quietly summarize value if role == "us24"
assert r(N) == 1
scalar f1 = r(mean)
display "us24 = " %20.6f f1
* f2 = cn24; expected 10161504461.0
quietly summarize value if role == "cn24"
assert r(N) == 1
scalar f2 = r(mean)
display "cn24 = " %20.6f f2
* f3 = in24; expected 2051784852.148
quietly summarize value if role == "in24"
assert r(N) == 1
scalar f3 = r(mean)
display "in24 = " %20.6f f3
* f4 = cn_over_us; expected 2.313348518139192
scalar f4 = f2/f1
display "cn_over_us = " %20.6f f4
* f5 = us_over_in; expected 2.140844514780127
scalar f5 = f1/f3
display "us_over_in = " %20.6f f5
* f6 = us00; expected 3802209346.436
quietly summarize value if role == "us00"
assert r(N) == 1
scalar f6 = r(mean)
display "us00 = " %20.6f f6
* f7 = cn00; expected 1352562000.0
quietly summarize value if role == "cn00"
assert r(N) == 1
scalar f7 = r(mean)
display "cn00 = " %20.6f f7
* f8 = cn_over_us00; expected 0.35573054420788897
scalar f8 = f7/f6
display "cn_over_us00 = " %20.6f f8
* f9 = us10; expected 4127339831.7
quietly summarize value if role == "us10"
assert r(N) == 1
scalar f9 = r(mean)
display "us10 = " %20.6f f9
* f10 = cn10; expected 4186849000.0
quietly summarize value if role == "cn10"
assert r(N) == 1
scalar f10 = r(mean)
display "cn10 = " %20.6f f10
* f11 = world24; expected 30664339571.261
quietly summarize value if role == "world24"
assert r(N) == 1
scalar f11 = r(mean)
display "world24 = " %20.6f f11
* f12 = us_share; expected 14.324627262955156
scalar f12 = f1/f11*100
display "us_share = " %20.6f f12
* f13 = cn_share; expected 33.137855251653576
scalar f13 = f2/f11*100
display "cn_share = " %20.6f f13
