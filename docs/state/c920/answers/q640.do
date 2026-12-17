* Reprint the figures of question q640 of chain 920 from q640.csv (Stata; not run here).
* How much of Suriname's electricity comes from its dam?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q640.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = a2019; expected 663000.0
quietly summarize value if role == "afo2019"
assert r(N) == 1
scalar f1 = r(mean)
display "a2019 = " %20.6f f1
* f2 = e2019; expected 1366000.0
quietly summarize value if role == "ebs2019"
assert r(N) == 1
scalar f2 = r(mean)
display "e2019 = " %20.6f f2
* f3 = sh2019; expected 48.535871156661784
scalar f3 = f1/f2*100
display "sh2019 = " %20.6f f3
* f4 = a2020; expected 676000.0
quietly summarize value if role == "afo2020"
assert r(N) == 1
scalar f4 = r(mean)
display "a2020 = " %20.6f f4
* f5 = e2020; expected 1379000.0
quietly summarize value if role == "ebs2020"
assert r(N) == 1
scalar f5 = r(mean)
display "e2020 = " %20.6f f5
* f6 = sh2020; expected 49.02102973168963
scalar f6 = f4/f5*100
display "sh2020 = " %20.6f f6
* f7 = a2021; expected 850000.0
quietly summarize value if role == "afo2021"
assert r(N) == 1
scalar f7 = r(mean)
display "a2021 = " %20.6f f7
* f8 = e2021; expected 1348000.0
quietly summarize value if role == "ebs2021"
assert r(N) == 1
scalar f8 = r(mean)
display "e2021 = " %20.6f f8
* f9 = sh2021; expected 63.05637982195845
scalar f9 = f7/f8*100
display "sh2021 = " %20.6f f9
* f10 = a2022; expected 960000.0
quietly summarize value if role == "afo2022"
assert r(N) == 1
scalar f10 = r(mean)
display "a2022 = " %20.6f f10
* f11 = e2022; expected 1377000.0
quietly summarize value if role == "ebs2022"
assert r(N) == 1
scalar f11 = r(mean)
display "e2022 = " %20.6f f11
* f12 = sh2022; expected 69.71677559912854
scalar f12 = f10/f11*100
display "sh2022 = " %20.6f f12
* f13 = a2023; expected 937000.0
quietly summarize value if role == "afo2023"
assert r(N) == 1
scalar f13 = r(mean)
display "a2023 = " %20.6f f13
* f14 = e2023; expected 1470000.0
quietly summarize value if role == "ebs2023"
assert r(N) == 1
scalar f14 = r(mean)
display "e2023 = " %20.6f f14
* f15 = sh2023; expected 63.74149659863946
scalar f15 = f13/f14*100
display "sh2023 = " %20.6f f15
* f16 = afobaka_mwh_2023; expected 937000.0
scalar f16 = f13*1
display "afobaka_mwh_2023 = " %20.6f f16
* f17 = ebs_net_mwh_2023; expected 1470000.0
scalar f17 = f14*1
display "ebs_net_mwh_2023 = " %20.6f f17
* f18 = afobaka_share_pct_2023; expected 63.74149659863946
scalar f18 = f15*1
display "afobaka_share_pct_2023 = " %20.6f f18
* f19 = afobaka_share_pct_2019; expected 48.535871156661784
scalar f19 = f3*1
display "afobaka_share_pct_2019 = " %20.6f f19
* f20 = thermal_mwh_2023; expected 327000.0
quietly summarize value if role == "th2023"
assert r(N) == 1
scalar f20 = r(mean)
display "thermal_mwh_2023 = " %20.6f f20
