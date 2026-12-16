* Reprint the figures of question q527 of chain 920 from q527.csv (Stata; not run here).
* Where does Europe buy its coal now, against before the war in Ukraine?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q527.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_t_2024; expected 67665583.0
quietly summarize value if role == "total_2024"
assert r(N) == 1
scalar f1 = r(mean)
display "total_t_2024 = " %20.6f f1
* f2 = top_t_2024; expected 19166317.0
quietly summarize value if role == "partner_2024"
scalar f2 = r(max)
display "top_t_2024 = " %20.6f f2
* f3 = top_partner_2024; expected AU
quietly summarize value if role == "partner_2024"
levelsof label if role == "partner_2024" & value == r(max), local(f3) clean
display "top_partner_2024 = `f3'"
* f4 = top_share_pct_2024; expected 28.32506002349821
scalar f4 = f2/f1*100
display "top_share_pct_2024 = " %20.6f f4
* f5 = RU_t_2024; expected 240870.0
quietly summarize value if role == "RU_2024"
assert r(N) == 1
scalar f5 = r(mean)
display "RU_t_2024 = " %20.6f f5
* f6 = share_pct_RU_2024; expected 0.35597121804152637
scalar f6 = f5/f1*100
display "share_pct_RU_2024 = " %20.6f f6
* f7 = US_t_2024; expected 17103416.0
quietly summarize value if role == "US_2024"
assert r(N) == 1
scalar f7 = r(mean)
display "US_t_2024 = " %20.6f f7
* f8 = share_pct_US_2024; expected 25.276389032220415
scalar f8 = f7/f1*100
display "share_pct_US_2024 = " %20.6f f8
* f9 = AU_t_2024; expected 19166317.0
quietly summarize value if role == "AU_2024"
assert r(N) == 1
scalar f9 = r(mean)
display "AU_t_2024 = " %20.6f f9
* f10 = share_pct_AU_2024; expected 28.32506002349821
scalar f10 = f9/f1*100
display "share_pct_AU_2024 = " %20.6f f10
* f11 = CO_t_2024; expected 8810216.0
quietly summarize value if role == "CO_2024"
assert r(N) == 1
scalar f11 = r(mean)
display "CO_t_2024 = " %20.6f f11
* f12 = share_pct_CO_2024; expected 13.020232161452006
scalar f12 = f11/f1*100
display "share_pct_CO_2024 = " %20.6f f12
* f13 = ZA_t_2024; expected 3961476.0
quietly summarize value if role == "ZA_2024"
assert r(N) == 1
scalar f13 = r(mean)
display "ZA_t_2024 = " %20.6f f13
* f14 = share_pct_ZA_2024; expected 5.85449178794484
scalar f14 = f13/f1*100
display "share_pct_ZA_2024 = " %20.6f f14
* f15 = KZ_t_2024; expected 5009178.0
quietly summarize value if role == "KZ_2024"
assert r(N) == 1
scalar f15 = r(mean)
display "KZ_t_2024 = " %20.6f f15
* f16 = share_pct_KZ_2024; expected 7.402844663290642
scalar f16 = f15/f1*100
display "share_pct_KZ_2024 = " %20.6f f16
* f17 = total_t_2021; expected 104130919.0
quietly summarize value if role == "total_2021"
assert r(N) == 1
scalar f17 = r(mean)
display "total_t_2021 = " %20.6f f17
* f18 = top_t_2021; expected 49329183.0
quietly summarize value if role == "partner_2021"
scalar f18 = r(max)
display "top_t_2021 = " %20.6f f18
* f19 = top_partner_2021; expected RU
quietly summarize value if role == "partner_2021"
levelsof label if role == "partner_2021" & value == r(max), local(f19) clean
display "top_partner_2021 = `f19'"
* f20 = top_share_pct_2021; expected 47.372272782880174
scalar f20 = f18/f17*100
display "top_share_pct_2021 = " %20.6f f20
* f21 = RU_t_2021; expected 49329183.0
quietly summarize value if role == "RU_2021"
assert r(N) == 1
scalar f21 = r(mean)
display "RU_t_2021 = " %20.6f f21
* f22 = share_pct_RU_2021; expected 47.372272782880174
scalar f22 = f21/f17*100
display "share_pct_RU_2021 = " %20.6f f22
* f23 = US_t_2021; expected 14491318.0
quietly summarize value if role == "US_2021"
assert r(N) == 1
scalar f23 = r(mean)
display "US_t_2021 = " %20.6f f23
* f24 = share_pct_US_2021; expected 13.9164410908541
scalar f24 = f23/f17*100
display "share_pct_US_2021 = " %20.6f f24
* f25 = AU_t_2021; expected 16157157.0
quietly summarize value if role == "AU_2021"
assert r(N) == 1
scalar f25 = r(mean)
display "AU_t_2021 = " %20.6f f25
* f26 = share_pct_AU_2021; expected 15.51619553074337
scalar f26 = f25/f17*100
display "share_pct_AU_2021 = " %20.6f f26
* f27 = CO_t_2021; expected 6179972.0
quietly summarize value if role == "CO_2021"
assert r(N) == 1
scalar f27 = r(mean)
display "CO_t_2021 = " %20.6f f27
* f28 = share_pct_CO_2021; expected 5.934809813788353
scalar f28 = f27/f17*100
display "share_pct_CO_2021 = " %20.6f f28
* f29 = ZA_t_2021; expected 2463355.0
quietly summarize value if role == "ZA_2021"
assert r(N) == 1
scalar f29 = r(mean)
display "ZA_t_2021 = " %20.6f f29
* f30 = share_pct_ZA_2021; expected 2.365632632129176
scalar f30 = f29/f17*100
display "share_pct_ZA_2021 = " %20.6f f30
* f31 = KZ_t_2021; expected 1210296.0
quietly summarize value if role == "KZ_2021"
assert r(N) == 1
scalar f31 = r(mean)
display "KZ_t_2021 = " %20.6f f31
* f32 = share_pct_KZ_2021; expected 1.1622830295005846
scalar f32 = f31/f17*100
display "share_pct_KZ_2021 = " %20.6f f32
* f33 = total_change_pct; expected -35.01874020721934
scalar f33 = (f1/f17-1)*100
display "total_change_pct = " %20.6f f33
