* Reprint the figures of question q106 of chain 920 from q106.csv (Stata; not run here).
* How much more did a West Coast driver pay for a gallon of gasoline this year than a driver on the Gulf Coast?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q106.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = west; expected 4.986979591836735
quietly summarize value if role == "west"
scalar f1 = r(mean)
display "west = " %20.6f f1
* f2 = west_weeks; expected 49.0
quietly summarize value if role == "west"
scalar f2 = r(N)
display "west_weeks = " %20.6f f2
* f3 = west25; expected 4.116395833333333
quietly summarize value if role == "west25"
scalar f3 = r(mean)
display "west25 = " %20.6f f3
* f4 = gulf; expected 3.399714285714286
quietly summarize value if role == "gulf"
scalar f4 = r(mean)
display "gulf = " %20.6f f4
* f5 = gulf_weeks; expected 49.0
quietly summarize value if role == "gulf"
scalar f5 = r(N)
display "gulf_weeks = " %20.6f f5
* f6 = gulf25; expected 2.695604166666667
quietly summarize value if role == "gulf25"
scalar f6 = r(mean)
display "gulf25 = " %20.6f f6
* f7 = us; expected 3.854428571428571
quietly summarize value if role == "us"
scalar f7 = r(mean)
display "us = " %20.6f f7
* f8 = us_weeks; expected 49.0
quietly summarize value if role == "us"
scalar f8 = r(N)
display "us_weeks = " %20.6f f8
* f9 = us25; expected 3.1162916666666667
quietly summarize value if role == "us25"
scalar f9 = r(mean)
display "us25 = " %20.6f f9
* f10 = ca; expected 5.365285714285714
quietly summarize value if role == "ca"
scalar f10 = r(mean)
display "ca = " %20.6f f10
* f11 = ca_weeks; expected 49.0
quietly summarize value if role == "ca"
scalar f11 = r(N)
display "ca_weeks = " %20.6f f11
* f12 = ca25; expected 4.432270833333333
quietly summarize value if role == "ca25"
scalar f12 = r(mean)
display "ca25 = " %20.6f f12
* f13 = tx; expected 3.358469387755102
quietly summarize value if role == "tx"
scalar f13 = r(mean)
display "tx = " %20.6f f13
* f14 = tx_weeks; expected 49.0
quietly summarize value if role == "tx"
scalar f14 = r(N)
display "tx_weeks = " %20.6f f14
* f15 = tx25; expected 2.6794166666666666
quietly summarize value if role == "tx25"
scalar f15 = r(mean)
display "tx25 = " %20.6f f15
* f16 = west_x_ca; expected 4.538755102040817
quietly summarize value if role == "west_x_ca"
scalar f16 = r(mean)
display "west_x_ca = " %20.6f f16
* f17 = west_x_ca_weeks; expected 49.0
quietly summarize value if role == "west_x_ca"
scalar f17 = r(N)
display "west_x_ca_weeks = " %20.6f f17
* f18 = west_x_ca25; expected 3.7712083333333335
quietly summarize value if role == "west_x_ca25"
scalar f18 = r(mean)
display "west_x_ca25 = " %20.6f f18
* f19 = west_minus_gulf; expected 1.587265306122449
scalar f19 = f1-f4
display "west_minus_gulf = " %20.6f f19
* f20 = ca_minus_tx; expected 2.006816326530612
scalar f20 = f10-f13
display "ca_minus_tx = " %20.6f f20
* f21 = west_minus_us; expected 1.132551020408164
scalar f21 = f1-f7
display "west_minus_us = " %20.6f f21
* f22 = west_over_gulf_pct; expected 46.68819708739029
scalar f22 = (f1/f4-1)*100
display "west_over_gulf_pct = " %20.6f f22
* f23 = west_minus_gulf25; expected 1.4207916666666658
scalar f23 = f3-f6
display "west_minus_gulf25 = " %20.6f f23
* f24 = ca_max; expected 6.227
quietly summarize value if role == "ca"
scalar f24 = r(max)
display "ca_max = " %20.6f f24
* f25 = ca_max_week; expected 2026-10-05
quietly summarize value if role == "ca"
levelsof label if role == "ca" & value == r(max), local(f25) clean
display "ca_max_week = `f25'"
