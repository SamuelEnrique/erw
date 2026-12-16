* Reprint the figures of question q316 of chain 920 from q316.csv (Stata; not run here).
* Does China make more electricity from the sun than the US, and by how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q316.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sun_CHN_2015; expected 38343100.0
quietly summarize value if role == "sun_CHN_2015"
assert r(N) == 1
scalar f1 = r(mean)
display "sun_CHN_2015 = " %20.6f f1
* f2 = all_CHN_2015; expected 5820769800.0
quietly summarize value if role == "all_CHN_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "all_CHN_2015 = " %20.6f f2
* f3 = sun_share_CHN_2015; expected 0.6587290224052496
scalar f3 = f1/f2*100
display "sun_share_CHN_2015 = " %20.6f f3
* f4 = sun_USA_2015; expected 39032170.93
quietly summarize value if role == "sun_USA_2015"
assert r(N) == 1
scalar f4 = r(mean)
display "sun_USA_2015 = " %20.6f f4
* f5 = all_USA_2015; expected 4092853040.19
quietly summarize value if role == "all_USA_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "all_USA_2015 = " %20.6f f5
* f6 = sun_share_USA_2015; expected 0.9536665633171142
scalar f6 = f4/f5*100
display "sun_share_USA_2015 = " %20.6f f6
* f7 = chn_over_usa_2015; expected 0.9823460772593005
scalar f7 = f1/f4
display "chn_over_usa_2015 = " %20.6f f7
* f8 = sun_CHN_2024; expected 839040000.0
quietly summarize value if role == "sun_CHN_2024"
assert r(N) == 1
scalar f8 = r(mean)
display "sun_CHN_2024 = " %20.6f f8
* f9 = all_CHN_2024; expected 10161504461.0
quietly summarize value if role == "all_CHN_2024"
assert r(N) == 1
scalar f9 = r(mean)
display "all_CHN_2024 = " %20.6f f9
* f10 = sun_share_CHN_2024; expected 8.257045039149936
scalar f10 = f8/f9*100
display "sun_share_CHN_2024 = " %20.6f f10
* f11 = sun_USA_2024; expected 303751961.68
quietly summarize value if role == "sun_USA_2024"
assert r(N) == 1
scalar f11 = r(mean)
display "sun_USA_2024 = " %20.6f f11
* f12 = all_USA_2024; expected 4392552346.23
quietly summarize value if role == "all_USA_2024"
assert r(N) == 1
scalar f12 = r(mean)
display "all_USA_2024 = " %20.6f f12
* f13 = sun_share_USA_2024; expected 6.915158607972003
scalar f13 = f11/f12*100
display "sun_share_USA_2024 = " %20.6f f13
* f14 = chn_over_usa_2024; expected 2.7622537657350876
scalar f14 = f8/f11
display "chn_over_usa_2024 = " %20.6f f14
