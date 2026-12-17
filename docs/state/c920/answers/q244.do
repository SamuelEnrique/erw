* Reprint the figures of question q244 of chain 920 from q244.csv (Stata; not run here).
* Did the average home use less electricity in 2026, as the price rose?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q244.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_2008; expected 1063589171.76
quietly summarize value if role == "mwh2008"
scalar f1 = r(sum)
display "mwh_2008 = " %20.6f f1
* f2 = cus_2008; expected 124969144.8888889
quietly summarize value if role == "cus2008"
scalar f2 = r(mean)
display "cus_2008 = " %20.6f f2
* f3 = use_2008; expected 8.51081419102008
scalar f3 = f1/f2
display "use_2008 = " %20.6f f3
* f4 = mwh_2009; expected 1049164920.75
quietly summarize value if role == "mwh2009"
scalar f4 = r(sum)
display "mwh_2009 = " %20.6f f4
* f5 = cus_2009; expected 125123783.0
quietly summarize value if role == "cus2009"
scalar f5 = r(mean)
display "cus_2009 = " %20.6f f5
* f6 = use_2009; expected 8.385015986529115
scalar f6 = f4/f5
display "use_2009 = " %20.6f f6
* f7 = mwh_2010; expected 1125840346.58
quietly summarize value if role == "mwh2010"
scalar f7 = r(sum)
display "mwh_2010 = " %20.6f f7
* f8 = cus_2010; expected 125589758.33333333
quietly summarize value if role == "cus2010"
scalar f8 = r(mean)
display "cus_2010 = " %20.6f f8
* f9 = use_2010; expected 8.964428003690056
scalar f9 = f7/f8
display "use_2010 = " %20.6f f9
* f10 = mwh_2011; expected 1118654453.37
quietly summarize value if role == "mwh2011"
scalar f10 = r(sum)
display "mwh_2011 = " %20.6f f10
* f11 = cus_2011; expected 126082657.55555555
quietly summarize value if role == "cus2011"
scalar f11 = r(mean)
display "cus_2011 = " %20.6f f11
* f12 = use_2011; expected 8.872389550300282
scalar f12 = f10/f11
display "use_2011 = " %20.6f f12
* f13 = mwh_2012; expected 1066502440.53
quietly summarize value if role == "mwh2012"
scalar f13 = r(sum)
display "mwh_2012 = " %20.6f f13
* f14 = cus_2012; expected 126803084.1111111
quietly summarize value if role == "cus2012"
scalar f14 = r(mean)
display "cus_2012 = " %20.6f f14
* f15 = use_2012; expected 8.41069795743673
scalar f15 = f13/f14
display "use_2012 = " %20.6f f15
* f16 = mwh_2013; expected 1069049037.44
quietly summarize value if role == "mwh2013"
scalar f16 = r(sum)
display "mwh_2013 = " %20.6f f16
* f17 = cus_2013; expected 127613461.22222222
quietly summarize value if role == "cus2013"
scalar f17 = r(mean)
display "cus_2013 = " %20.6f f17
* f18 = use_2013; expected 8.377243491408718
scalar f18 = f16/f17
display "use_2013 = " %20.6f f18
* f19 = mwh_2014; expected 1088884237.91
quietly summarize value if role == "mwh2014"
scalar f19 = r(sum)
display "mwh_2014 = " %20.6f f19
* f20 = cus_2014; expected 128482819.8888889
quietly summarize value if role == "cus2014"
scalar f20 = r(mean)
display "cus_2014 = " %20.6f f20
* f21 = use_2014; expected 8.474940376088103
scalar f21 = f19/f20
display "use_2014 = " %20.6f f21
* f22 = mwh_2015; expected 1100399265.26
quietly summarize value if role == "mwh2015"
scalar f22 = r(sum)
display "mwh_2015 = " %20.6f f22
* f23 = cus_2015; expected 129654031.55555555
quietly summarize value if role == "cus2015"
scalar f23 = r(mean)
display "cus_2015 = " %20.6f f23
* f24 = use_2015; expected 8.487196673005029
scalar f24 = f22/f23
display "use_2015 = " %20.6f f24
* f25 = mwh_2016; expected 1095025240.41
quietly summarize value if role == "mwh2016"
scalar f25 = r(sum)
display "mwh_2016 = " %20.6f f25
* f26 = cus_2016; expected 130924539.22222222
quietly summarize value if role == "cus2016"
scalar f26 = r(mean)
display "cus_2016 = " %20.6f f26
* f27 = use_2016; expected 8.363789148429847
scalar f27 = f25/f26
display "use_2016 = " %20.6f f27
* f28 = mwh_2017; expected 1055511517.01
quietly summarize value if role == "mwh2017"
scalar f28 = r(sum)
display "mwh_2017 = " %20.6f f28
* f29 = cus_2017; expected 132379368.33333333
quietly summarize value if role == "cus2017"
scalar f29 = r(mean)
display "cus_2017 = " %20.6f f29
* f30 = use_2017; expected 7.9733838459797255
scalar f30 = f28/f29
display "use_2017 = " %20.6f f30
* f31 = mwh_2018; expected 1135073945.86
quietly summarize value if role == "mwh2018"
scalar f31 = r(sum)
display "mwh_2018 = " %20.6f f31
* f32 = cus_2018; expected 133740164.44444445
quietly summarize value if role == "cus2018"
scalar f32 = r(mean)
display "cus_2018 = " %20.6f f32
* f33 = use_2018; expected 8.48715829365911
scalar f33 = f31/f32
display "use_2018 = " %20.6f f33
* f34 = mwh_2019; expected 1108760702.08
quietly summarize value if role == "mwh2019"
scalar f34 = r(sum)
display "mwh_2019 = " %20.6f f34
* f35 = cus_2019; expected 135016026.44444445
quietly summarize value if role == "cus2019"
scalar f35 = r(mean)
display "cus_2019 = " %20.6f f35
* f36 = use_2019; expected 8.21206734695474
scalar f36 = f34/f35
display "use_2019 = " %20.6f f36
* f37 = mwh_2020; expected 1129669414.81
quietly summarize value if role == "mwh2020"
scalar f37 = r(sum)
display "mwh_2020 = " %20.6f f37
* f38 = cus_2020; expected 136459236.33333334
quietly summarize value if role == "cus2020"
scalar f38 = r(mean)
display "cus_2020 = " %20.6f f38
* f39 = use_2020; expected 8.278438639730625
scalar f39 = f37/f38
display "use_2020 = " %20.6f f39
* f40 = mwh_2021; expected 1148208196.18
quietly summarize value if role == "mwh2021"
scalar f40 = r(sum)
display "mwh_2021 = " %20.6f f40
* f41 = cus_2021; expected 138141290.55555555
quietly summarize value if role == "cus2021"
scalar f41 = r(mean)
display "cus_2021 = " %20.6f f41
* f42 = use_2021; expected 8.311839215938345
scalar f42 = f40/f41
display "use_2021 = " %20.6f f42
* f43 = mwh_2022; expected 1174887190.97
quietly summarize value if role == "mwh2022"
scalar f43 = r(sum)
display "mwh_2022 = " %20.6f f43
* f44 = cus_2022; expected 139658492.0
quietly summarize value if role == "cus2022"
scalar f44 = r(mean)
display "cus_2022 = " %20.6f f44
* f45 = use_2022; expected 8.41257251274058
scalar f45 = f43/f44
display "use_2022 = " %20.6f f45
* f46 = mwh_2023; expected 1125887861.92
quietly summarize value if role == "mwh2023"
scalar f46 = r(sum)
display "mwh_2023 = " %20.6f f46
* f47 = cus_2023; expected 141104056.33333334
quietly summarize value if role == "cus2023"
scalar f47 = r(mean)
display "cus_2023 = " %20.6f f47
* f48 = use_2023; expected 7.979131792358182
scalar f48 = f46/f47
display "use_2023 = " %20.6f f48
* f49 = mwh_2024; expected 1152504690.1200001
quietly summarize value if role == "mwh2024"
scalar f49 = r(sum)
display "mwh_2024 = " %20.6f f49
* f50 = cus_2024; expected 142896333.7777778
quietly summarize value if role == "cus2024"
scalar f50 = r(mean)
display "cus_2024 = " %20.6f f50
* f51 = use_2024; expected 8.065320219567658
scalar f51 = f49/f50
display "use_2024 = " %20.6f f51
* f52 = mwh_2025; expected 1179674807.15
quietly summarize value if role == "mwh2025"
scalar f52 = r(sum)
display "mwh_2025 = " %20.6f f52
* f53 = cus_2025; expected 144492120.66666666
quietly summarize value if role == "cus2025"
scalar f53 = r(mean)
display "cus_2025 = " %20.6f f53
* f54 = use_2025; expected 8.164284680072129
scalar f54 = f52/f53
display "use_2025 = " %20.6f f54
* f55 = mwh_2026; expected 1204880777.0
quietly summarize value if role == "mwh2026"
scalar f55 = r(sum)
display "mwh_2026 = " %20.6f f55
* f56 = cus_2026; expected 145254094.66666666
quietly summarize value if role == "cus2026"
scalar f56 = r(mean)
display "cus_2026 = " %20.6f f56
* f57 = use_2026; expected 8.294986656073247
scalar f57 = f55/f56
display "use_2026 = " %20.6f f57
* f58 = use_pct_26_25; expected 1.600899296421443
scalar f58 = (f57/f54-1)*100
display "use_pct_26_25 = " %20.6f f58
* f59 = use_pct_26_24; expected 2.8475798883767167
scalar f59 = (f57/f51-1)*100
display "use_pct_26_24 = " %20.6f f59
* f60 = hdd_2025; expected 2686.0
quietly summarize value if role == "hdd2025"
scalar f60 = r(sum)
display "hdd_2025 = " %20.6f f60
* f61 = hdd_days_2025; expected 273.0
quietly summarize value if role == "hdd2025"
scalar f61 = r(N)
display "hdd_days_2025 = " %20.6f f61
* f62 = cdd_2025; expected 1243.0
quietly summarize value if role == "cdd2025"
scalar f62 = r(sum)
display "cdd_2025 = " %20.6f f62
* f63 = cdd_days_2025; expected 273.0
quietly summarize value if role == "cdd2025"
scalar f63 = r(N)
display "cdd_days_2025 = " %20.6f f63
* f64 = hdd_2026; expected 2490.0
quietly summarize value if role == "hdd2026"
scalar f64 = r(sum)
display "hdd_2026 = " %20.6f f64
* f65 = hdd_days_2026; expected 273.0
quietly summarize value if role == "hdd2026"
scalar f65 = r(N)
display "hdd_days_2026 = " %20.6f f65
* f66 = cdd_2026; expected 1390.0
quietly summarize value if role == "cdd2026"
scalar f66 = r(sum)
display "cdd_2026 = " %20.6f f66
* f67 = cdd_days_2026; expected 273.0
quietly summarize value if role == "cdd2026"
scalar f67 = r(N)
display "cdd_days_2026 = " %20.6f f67
* f68 = hdd_pct; expected -7.297096053611318
scalar f68 = (f64/f60-1)*100
display "hdd_pct = " %20.6f f68
* f69 = cdd_pct; expected 11.826226870474654
scalar f69 = (f66/f62-1)*100
display "cdd_pct = " %20.6f f69
