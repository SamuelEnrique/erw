* Reprint the figures of question q651 of chain 920 from q651.csv (Stata; not run here).
* How much of Canada's electricity do factories, mines and other industries make for themselves, against the utilities?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q651.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = i2005; expected 47853169.0
quietly summarize value if role == "ca_industries2005"
assert r(N) == 1
scalar f1 = r(mean)
display "i2005 = " %20.6f f1
* f2 = t2005; expected 604369965.0
quietly summarize value if role == "ca_all2005"
assert r(N) == 1
scalar f2 = r(mean)
display "t2005 = " %20.6f f2
* f3 = industries_share_pct_2005; expected 7.917860213321487
scalar f3 = f1/f2*100
display "industries_share_pct_2005 = " %20.6f f3
* f4 = i2015; expected 63945021.0
quietly summarize value if role == "ca_industries2015"
assert r(N) == 1
scalar f4 = r(mean)
display "i2015 = " %20.6f f4
* f5 = t2015; expected 640327058.0
quietly summarize value if role == "ca_all2015"
assert r(N) == 1
scalar f5 = r(mean)
display "t2015 = " %20.6f f5
* f6 = industries_share_pct_2015; expected 9.986306247892465
scalar f6 = f4/f5*100
display "industries_share_pct_2015 = " %20.6f f6
* f7 = i2024; expected 60924362.0
quietly summarize value if role == "ca_industries2024"
assert r(N) == 1
scalar f7 = r(mean)
display "i2024 = " %20.6f f7
* f8 = t2024; expected 621610450.0
quietly summarize value if role == "ca_all2024"
assert r(N) == 1
scalar f8 = r(mean)
display "t2024 = " %20.6f f8
* f9 = industries_share_pct_2024; expected 9.801051768032536
scalar f9 = f7/f8*100
display "industries_share_pct_2024 = " %20.6f f9
* f10 = i2025; expected 66575028.0
quietly summarize value if role == "ca_industries2025"
assert r(N) == 1
scalar f10 = r(mean)
display "i2025 = " %20.6f f10
* f11 = t2025; expected 639456390.0
quietly summarize value if role == "ca_all2025"
assert r(N) == 1
scalar f11 = r(mean)
display "t2025 = " %20.6f f11
* f12 = industries_share_pct_2025; expected 10.411191293279593
scalar f12 = f10/f11*100
display "industries_share_pct_2025 = " %20.6f f12
* f13 = industries_mwh_2025; expected 66575028.0
scalar f13 = f10*1
display "industries_mwh_2025 = " %20.6f f13
* f14 = all_mwh_2025; expected 639456390.0
scalar f14 = f11*1
display "all_mwh_2025 = " %20.6f f14
* f15 = ab_industries_mwh_2025; expected 26361818.0
quietly summarize value if role == "ab_industries2025"
assert r(N) == 1
scalar f15 = r(mean)
display "ab_industries_mwh_2025 = " %20.6f f15
* f16 = ab_industries_mwh_2005; expected 6429818.0
quietly summarize value if role == "ab_industries2005"
assert r(N) == 1
scalar f16 = r(mean)
display "ab_industries_mwh_2005 = " %20.6f f16
* f17 = ab_all_mwh_2025; expected 91706124.0
quietly summarize value if role == "ab_all2025"
assert r(N) == 1
scalar f17 = r(mean)
display "ab_all_mwh_2025 = " %20.6f f17
* f18 = ab_share_of_industries_pct_2025; expected 39.59715645932586
scalar f18 = f15/f13*100
display "ab_share_of_industries_pct_2025 = " %20.6f f18
* f19 = ab_industries_share_of_ab_pct_2025; expected 28.745973387775063
scalar f19 = f15/f17*100
display "ab_industries_share_of_ab_pct_2025 = " %20.6f f19
