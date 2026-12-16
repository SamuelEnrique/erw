* Reprint the figures of question q523 of chain 920 from q523.csv (Stata; not run here).
* How much of the gas stored for winter sits in salt caverns, which can be drawn fastest on the coldest days?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q523.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = salt_wg_2026-07; expected 295973.0
quietly summarize value if role == "salt_wg_2026-07"
assert r(N) == 1
scalar f1 = r(mean)
display "salt_wg_2026-07 = " %20.6f f1
* f2 = all_wg_2026-07; expected 3137146.0
quietly summarize value if role == "all_wg_2026-07"
assert r(N) == 1
scalar f2 = r(mean)
display "all_wg_2026-07 = " %20.6f f2
* f3 = salt_wg_2016-07; expected 318719.0
quietly summarize value if role == "salt_wg_2016-07"
assert r(N) == 1
scalar f3 = r(mean)
display "salt_wg_2016-07 = " %20.6f f3
* f4 = all_wg_2016-07; expected 3318139.0
quietly summarize value if role == "all_wg_2016-07"
assert r(N) == 1
scalar f4 = r(mean)
display "all_wg_2016-07 = " %20.6f f4
* f5 = salt_wd_2026-01; expected 195315.0
quietly summarize value if role == "salt_wd_2026-01"
assert r(N) == 1
scalar f5 = r(mean)
display "salt_wd_2026-01 = " %20.6f f5
* f6 = all_wd_2026-01; expected 1013819.0
quietly summarize value if role == "all_wd_2026-01"
assert r(N) == 1
scalar f6 = r(mean)
display "all_wd_2026-01 = " %20.6f f6
* f7 = salt_base_2026-07; expected 213067.0
quietly summarize value if role == "salt_base_2026-07"
assert r(N) == 1
scalar f7 = r(mean)
display "salt_base_2026-07 = " %20.6f f7
* f8 = salt_total_2026-07; expected 509039.0
quietly summarize value if role == "salt_total_2026-07"
assert r(N) == 1
scalar f8 = r(mean)
display "salt_total_2026-07 = " %20.6f f8
* f9 = salt_wd_2025; expected 972014.0
quietly summarize value if role == "salt_wd_2025"
scalar f9 = r(sum)
display "salt_wd_2025 = " %20.6f f9
* f10 = all_wd_2025; expected 4127262.0
quietly summarize value if role == "all_wd_2025"
scalar f10 = r(sum)
display "all_wd_2025 = " %20.6f f10
* f11 = salt_wg_share_pct_2026-07; expected 9.434466868931187
scalar f11 = f1/f2*100
display "salt_wg_share_pct_2026-07 = " %20.6f f11
* f12 = salt_wg_share_pct_2016-07; expected 9.605354085528063
scalar f12 = f3/f4*100
display "salt_wg_share_pct_2016-07 = " %20.6f f12
* f13 = salt_wd_share_pct_2026-01; expected 19.26527318979029
scalar f13 = f5/f6*100
display "salt_wd_share_pct_2026-01 = " %20.6f f13
* f14 = salt_wd_share_pct_2025; expected 23.551061212009316
scalar f14 = f9/f10*100
display "salt_wd_share_pct_2025 = " %20.6f f14
* f15 = salt_wd_1994; expected 122868.0
quietly summarize value if role == "salt_wd_1994"
scalar f15 = r(sum)
display "salt_wd_1994 = " %20.6f f15
* f16 = all_wd_1994; expected 2508151.0
quietly summarize value if role == "all_wd_1994"
scalar f16 = r(sum)
display "all_wd_1994 = " %20.6f f16
* f17 = salt_wd_share_pct_1994; expected 4.898748121624257
scalar f17 = f15/f16*100
display "salt_wd_share_pct_1994 = " %20.6f f17
* f18 = salt_wd_1995; expected 199605.0
quietly summarize value if role == "salt_wd_1995"
scalar f18 = r(sum)
display "salt_wd_1995 = " %20.6f f18
* f19 = all_wd_1995; expected 2974102.0
quietly summarize value if role == "all_wd_1995"
scalar f19 = r(sum)
display "all_wd_1995 = " %20.6f f19
* f20 = salt_wd_share_pct_1995; expected 6.711437603686759
scalar f20 = f18/f19*100
display "salt_wd_share_pct_1995 = " %20.6f f20
* f21 = salt_wd_1996; expected 245846.0
quietly summarize value if role == "salt_wd_1996"
scalar f21 = r(sum)
display "salt_wd_1996 = " %20.6f f21
* f22 = all_wd_1996; expected 2911328.0
quietly summarize value if role == "all_wd_1996"
scalar f22 = r(sum)
display "all_wd_1996 = " %20.6f f22
* f23 = salt_wd_share_pct_1996; expected 8.444462458369514
scalar f23 = f21/f22*100
display "salt_wd_share_pct_1996 = " %20.6f f23
* f24 = salt_wd_1997; expected 273675.0
quietly summarize value if role == "salt_wd_1997"
scalar f24 = r(sum)
display "salt_wd_1997 = " %20.6f f24
* f25 = all_wd_1997; expected 2824244.0
quietly summarize value if role == "all_wd_1997"
scalar f25 = r(sum)
display "all_wd_1997 = " %20.6f f25
* f26 = salt_wd_share_pct_1997; expected 9.690203820916322
scalar f26 = f24/f25*100
display "salt_wd_share_pct_1997 = " %20.6f f26
* f27 = salt_wd_1998; expected 275329.0
quietly summarize value if role == "salt_wd_1998"
scalar f27 = r(sum)
display "salt_wd_1998 = " %20.6f f27
* f28 = all_wd_1998; expected 2378657.0
quietly summarize value if role == "all_wd_1998"
scalar f28 = r(sum)
display "all_wd_1998 = " %20.6f f28
* f29 = salt_wd_share_pct_1998; expected 11.574976972299915
scalar f29 = f27/f28*100
display "salt_wd_share_pct_1998 = " %20.6f f29
* f30 = salt_wd_1999; expected 259085.0
quietly summarize value if role == "salt_wd_1999"
scalar f30 = r(sum)
display "salt_wd_1999 = " %20.6f f30
* f31 = all_wd_1999; expected 2771535.0
quietly summarize value if role == "all_wd_1999"
scalar f31 = r(sum)
display "all_wd_1999 = " %20.6f f31
* f32 = salt_wd_share_pct_1999; expected 9.34806884993334
scalar f32 = f30/f31*100
display "salt_wd_share_pct_1999 = " %20.6f f32
* f33 = salt_wd_2000; expected 320115.0
quietly summarize value if role == "salt_wd_2000"
scalar f33 = r(sum)
display "salt_wd_2000 = " %20.6f f33
* f34 = all_wd_2000; expected 3498204.0
quietly summarize value if role == "all_wd_2000"
scalar f34 = r(sum)
display "all_wd_2000 = " %20.6f f34
* f35 = salt_wd_share_pct_2000; expected 9.150838544578875
scalar f35 = f33/f34*100
display "salt_wd_share_pct_2000 = " %20.6f f35
* f36 = salt_wd_2001; expected 293595.0
quietly summarize value if role == "salt_wd_2001"
scalar f36 = r(sum)
display "salt_wd_2001 = " %20.6f f36
* f37 = all_wd_2001; expected 2308687.0
quietly summarize value if role == "all_wd_2001"
scalar f37 = r(sum)
display "all_wd_2001 = " %20.6f f37
* f38 = salt_wd_share_pct_2001; expected 12.716968562650546
scalar f38 = f36/f37*100
display "salt_wd_share_pct_2001 = " %20.6f f38
* f39 = salt_wd_2002; expected 363260.0
quietly summarize value if role == "salt_wd_2002"
scalar f39 = r(sum)
display "salt_wd_2002 = " %20.6f f39
* f40 = all_wd_2002; expected 3137666.0
quietly summarize value if role == "all_wd_2002"
scalar f40 = r(sum)
display "all_wd_2002 = " %20.6f f40
* f41 = salt_wd_share_pct_2002; expected 11.577395427046728
scalar f41 = f39/f40*100
display "salt_wd_share_pct_2002 = " %20.6f f41
* f42 = salt_wd_2003; expected 330989.0
quietly summarize value if role == "salt_wd_2003"
scalar f42 = r(sum)
display "salt_wd_2003 = " %20.6f f42
* f43 = all_wd_2003; expected 3098733.0
quietly summarize value if role == "all_wd_2003"
scalar f43 = r(sum)
display "all_wd_2003 = " %20.6f f43
* f44 = salt_wd_share_pct_2003; expected 10.68143011998775
scalar f44 = f42/f43*100
display "salt_wd_share_pct_2003 = " %20.6f f44
* f45 = salt_wd_2004; expected 363508.0
quietly summarize value if role == "salt_wd_2004"
scalar f45 = r(sum)
display "salt_wd_2004 = " %20.6f f45
* f46 = all_wd_2004; expected 3036565.0
quietly summarize value if role == "all_wd_2004"
scalar f46 = r(sum)
display "all_wd_2004 = " %20.6f f46
* f47 = salt_wd_share_pct_2004; expected 11.971026472346221
scalar f47 = f45/f46*100
display "salt_wd_share_pct_2004 = " %20.6f f47
* f48 = salt_wd_2005; expected 344730.0
quietly summarize value if role == "salt_wd_2005"
scalar f48 = r(sum)
display "salt_wd_2005 = " %20.6f f48
* f49 = all_wd_2005; expected 3056599.0
quietly summarize value if role == "all_wd_2005"
scalar f49 = r(sum)
display "all_wd_2005 = " %20.6f f49
* f50 = salt_wd_share_pct_2005; expected 11.278221317222181
scalar f50 = f48/f49*100
display "salt_wd_share_pct_2005 = " %20.6f f50
* f51 = salt_wd_2006; expected 351822.0
quietly summarize value if role == "salt_wd_2006"
scalar f51 = r(sum)
display "salt_wd_2006 = " %20.6f f51
* f52 = all_wd_2006; expected 2492862.0
quietly summarize value if role == "all_wd_2006"
scalar f52 = r(sum)
display "all_wd_2006 = " %20.6f f52
* f53 = salt_wd_share_pct_2006; expected 14.113175939943728
scalar f53 = f51/f52*100
display "salt_wd_share_pct_2006 = " %20.6f f53
* f54 = salt_wd_2007; expected 420247.0
quietly summarize value if role == "salt_wd_2007"
scalar f54 = r(sum)
display "salt_wd_2007 = " %20.6f f54
* f55 = all_wd_2007; expected 3325013.0
quietly summarize value if role == "all_wd_2007"
scalar f55 = r(sum)
display "all_wd_2007 = " %20.6f f55
* f56 = salt_wd_share_pct_2007; expected 12.638958103321702
scalar f56 = f54/f55*100
display "salt_wd_share_pct_2007 = " %20.6f f56
* f57 = salt_wd_2008; expected 398218.0
quietly summarize value if role == "salt_wd_2008"
scalar f57 = r(sum)
display "salt_wd_2008 = " %20.6f f57
* f58 = all_wd_2008; expected 3374338.0
quietly summarize value if role == "all_wd_2008"
scalar f58 = r(sum)
display "all_wd_2008 = " %20.6f f58
* f59 = salt_wd_share_pct_2008; expected 11.801366668069411
scalar f59 = f57/f58*100
display "salt_wd_share_pct_2008 = " %20.6f f59
* f60 = salt_wd_2009; expected 403320.0
quietly summarize value if role == "salt_wd_2009"
scalar f60 = r(sum)
display "salt_wd_2009 = " %20.6f f60
* f61 = all_wd_2009; expected 2966181.0
quietly summarize value if role == "all_wd_2009"
scalar f61 = r(sum)
display "all_wd_2009 = " %20.6f f61
* f62 = salt_wd_share_pct_2009; expected 13.597282161810083
scalar f62 = f60/f61*100
display "salt_wd_share_pct_2009 = " %20.6f f62
* f63 = salt_wd_2010; expected 452397.0
quietly summarize value if role == "salt_wd_2010"
scalar f63 = r(sum)
display "salt_wd_2010 = " %20.6f f63
* f64 = all_wd_2010; expected 3274385.0
quietly summarize value if role == "all_wd_2010"
scalar f64 = r(sum)
display "all_wd_2010 = " %20.6f f64
* f65 = salt_wd_share_pct_2010; expected 13.816243355622507
scalar f65 = f63/f64*100
display "salt_wd_share_pct_2010 = " %20.6f f65
* f66 = salt_wd_2011; expected 440480.0
quietly summarize value if role == "salt_wd_2011"
scalar f66 = r(sum)
display "salt_wd_2011 = " %20.6f f66
* f67 = all_wd_2011; expected 3074253.0
quietly summarize value if role == "all_wd_2011"
scalar f67 = r(sum)
display "all_wd_2011 = " %20.6f f67
* f68 = salt_wd_share_pct_2011; expected 14.328033509278516
scalar f68 = f66/f67*100
display "salt_wd_share_pct_2011 = " %20.6f f68
* f69 = salt_wd_2012; expected 445477.0
quietly summarize value if role == "salt_wd_2012"
scalar f69 = r(sum)
display "salt_wd_2012 = " %20.6f f69
* f70 = all_wd_2012; expected 2818148.0
quietly summarize value if role == "all_wd_2012"
scalar f70 = r(sum)
display "all_wd_2012 = " %20.6f f70
* f71 = salt_wd_share_pct_2012; expected 15.80743807635369
scalar f71 = f69/f70*100
display "salt_wd_share_pct_2012 = " %20.6f f71
* f72 = salt_wd_2013; expected 520854.0
quietly summarize value if role == "salt_wd_2013"
scalar f72 = r(sum)
display "salt_wd_2013 = " %20.6f f72
* f73 = all_wd_2013; expected 3701510.0
quietly summarize value if role == "all_wd_2013"
scalar f73 = r(sum)
display "all_wd_2013 = " %20.6f f73
* f74 = salt_wd_share_pct_2013; expected 14.071392485769321
scalar f74 = f72/f73*100
display "salt_wd_share_pct_2013 = " %20.6f f74
* f75 = salt_wd_2014; expected 552155.0
quietly summarize value if role == "salt_wd_2014"
scalar f75 = r(sum)
display "salt_wd_2014 = " %20.6f f75
* f76 = all_wd_2014; expected 3585868.0
quietly summarize value if role == "all_wd_2014"
scalar f76 = r(sum)
display "all_wd_2014 = " %20.6f f76
* f77 = salt_wd_share_pct_2014; expected 15.398084926717884
scalar f77 = f75/f76*100
display "salt_wd_share_pct_2014 = " %20.6f f77
* f78 = salt_wd_2015; expected 550191.0
quietly summarize value if role == "salt_wd_2015"
scalar f78 = r(sum)
display "salt_wd_2015 = " %20.6f f78
* f79 = all_wd_2015; expected 3099690.0
quietly summarize value if role == "all_wd_2015"
scalar f79 = r(sum)
display "all_wd_2015 = " %20.6f f79
* f80 = salt_wd_share_pct_2015; expected 17.749871761369683
scalar f80 = f78/f79*100
display "salt_wd_share_pct_2015 = " %20.6f f80
* f81 = salt_wd_2016; expected 624467.0
quietly summarize value if role == "salt_wd_2016"
scalar f81 = r(sum)
display "salt_wd_2016 = " %20.6f f81
* f82 = all_wd_2016; expected 3324920.0
quietly summarize value if role == "all_wd_2016"
scalar f82 = r(sum)
display "all_wd_2016 = " %20.6f f82
* f83 = salt_wd_share_pct_2016; expected 18.78141428966712
scalar f83 = f81/f82*100
display "salt_wd_share_pct_2016 = " %20.6f f83
* f84 = salt_wd_2017; expected 751684.0
quietly summarize value if role == "salt_wd_2017"
scalar f84 = r(sum)
display "salt_wd_2017 = " %20.6f f84
* f85 = all_wd_2017; expected 3590478.0
quietly summarize value if role == "all_wd_2017"
scalar f85 = r(sum)
display "all_wd_2017 = " %20.6f f85
* f86 = salt_wd_share_pct_2017; expected 20.93548547017974
scalar f86 = f84/f85*100
display "salt_wd_share_pct_2017 = " %20.6f f86
* f87 = salt_wd_2018; expected 807694.0
quietly summarize value if role == "salt_wd_2018"
scalar f87 = r(sum)
display "salt_wd_2018 = " %20.6f f87
* f88 = all_wd_2018; expected 3999424.0
quietly summarize value if role == "all_wd_2018"
scalar f88 = r(sum)
display "all_wd_2018 = " %20.6f f88
* f89 = salt_wd_share_pct_2018; expected 20.195258117168873
scalar f89 = f87/f88*100
display "salt_wd_share_pct_2018 = " %20.6f f89
* f90 = salt_wd_2019; expected 815252.0
quietly summarize value if role == "salt_wd_2019"
scalar f90 = r(sum)
display "salt_wd_2019 = " %20.6f f90
* f91 = all_wd_2019; expected 3652802.0
quietly summarize value if role == "all_wd_2019"
scalar f91 = r(sum)
display "all_wd_2019 = " %20.6f f91
* f92 = salt_wd_share_pct_2019; expected 22.318537933345414
scalar f92 = f90/f91*100
display "salt_wd_share_pct_2019 = " %20.6f f92
* f93 = salt_wd_2020; expected 700674.0
quietly summarize value if role == "salt_wd_2020"
scalar f93 = r(sum)
display "salt_wd_2020 = " %20.6f f93
* f94 = all_wd_2020; expected 3411906.0
quietly summarize value if role == "all_wd_2020"
scalar f94 = r(sum)
display "all_wd_2020 = " %20.6f f94
* f95 = salt_wd_share_pct_2020; expected 20.53614607201957
scalar f95 = f93/f94*100
display "salt_wd_share_pct_2020 = " %20.6f f95
* f96 = salt_wd_2021; expected 792163.0
quietly summarize value if role == "salt_wd_2021"
scalar f96 = r(sum)
display "salt_wd_2021 = " %20.6f f96
* f97 = all_wd_2021; expected 3761118.0
quietly summarize value if role == "all_wd_2021"
scalar f97 = r(sum)
display "all_wd_2021 = " %20.6f f97
* f98 = salt_wd_share_pct_2021; expected 21.061902338613148
scalar f98 = f96/f97*100
display "salt_wd_share_pct_2021 = " %20.6f f98
* f99 = salt_wd_2022; expected 882627.0
quietly summarize value if role == "salt_wd_2022"
scalar f99 = r(sum)
display "salt_wd_2022 = " %20.6f f99
* f100 = all_wd_2022; expected 4174634.0
quietly summarize value if role == "all_wd_2022"
scalar f100 = r(sum)
display "all_wd_2022 = " %20.6f f100
* f101 = salt_wd_share_pct_2022; expected 21.14261992787871
scalar f101 = f99/f100*100
display "salt_wd_share_pct_2022 = " %20.6f f101
* f102 = salt_wd_2023; expected 744002.0
quietly summarize value if role == "salt_wd_2023"
scalar f102 = r(sum)
display "salt_wd_2023 = " %20.6f f102
* f103 = all_wd_2023; expected 3295031.0
quietly summarize value if role == "all_wd_2023"
scalar f103 = r(sum)
display "all_wd_2023 = " %20.6f f103
* f104 = salt_wd_share_pct_2023; expected 22.57951442641966
scalar f104 = f102/f103*100
display "salt_wd_share_pct_2023 = " %20.6f f104
* f105 = salt_wd_2024; expected 851750.0
quietly summarize value if role == "salt_wd_2024"
scalar f105 = r(sum)
display "salt_wd_2024 = " %20.6f f105
* f106 = all_wd_2024; expected 3668387.0
quietly summarize value if role == "all_wd_2024"
scalar f106 = r(sum)
display "all_wd_2024 = " %20.6f f106
* f107 = salt_wd_share_pct_2024; expected 23.218651685332002
scalar f107 = f105/f106*100
display "salt_wd_share_pct_2024 = " %20.6f f107
* f108 = salt_wg_2025-01; expected 222710.0
quietly summarize value if role == "salt_wg_2025-01"
assert r(N) == 1
scalar f108 = r(mean)
display "salt_wg_2025-01 = " %20.6f f108
* f109 = all_wg_2025-01; expected 2424539.0
quietly summarize value if role == "all_wg_2025-01"
assert r(N) == 1
scalar f109 = r(mean)
display "all_wg_2025-01 = " %20.6f f109
* f110 = salt_wg_share_pct_2025-01; expected 9.185663748861124
scalar f110 = f108/f109*100
display "salt_wg_share_pct_2025-01 = " %20.6f f110
* f111 = salt_wg_2025-02; expected 155269.0
quietly summarize value if role == "salt_wg_2025-02"
assert r(N) == 1
scalar f111 = r(mean)
display "salt_wg_2025-02 = " %20.6f f111
* f112 = all_wg_2025-02; expected 1789559.0
quietly summarize value if role == "all_wg_2025-02"
assert r(N) == 1
scalar f112 = r(mean)
display "all_wg_2025-02 = " %20.6f f112
* f113 = salt_wg_share_pct_2025-02; expected 8.676383399485571
scalar f113 = f111/f112*100
display "salt_wg_share_pct_2025-02 = " %20.6f f113
* f114 = salt_wg_2025-03; expected 230654.0
quietly summarize value if role == "salt_wg_2025-03"
assert r(N) == 1
scalar f114 = r(mean)
display "salt_wg_2025-03 = " %20.6f f114
* f115 = all_wg_2025-03; expected 1835794.0
quietly summarize value if role == "all_wg_2025-03"
assert r(N) == 1
scalar f115 = r(mean)
display "all_wg_2025-03 = " %20.6f f115
* f116 = salt_wg_share_pct_2025-03; expected 12.564263746368058
scalar f116 = f114/f115*100
display "salt_wg_share_pct_2025-03 = " %20.6f f116
* f117 = salt_wg_2025-04; expected 294814.0
quietly summarize value if role == "salt_wg_2025-04"
assert r(N) == 1
scalar f117 = r(mean)
display "salt_wg_2025-04 = " %20.6f f117
* f118 = all_wg_2025-04; expected 2140883.0
quietly summarize value if role == "all_wg_2025-04"
assert r(N) == 1
scalar f118 = r(mean)
display "all_wg_2025-04 = " %20.6f f118
* f119 = salt_wg_share_pct_2025-04; expected 13.770673128797792
scalar f119 = f117/f118*100
display "salt_wg_share_pct_2025-04 = " %20.6f f119
* f120 = salt_wg_2025-05; expected 345688.0
quietly summarize value if role == "salt_wg_2025-05"
assert r(N) == 1
scalar f120 = r(mean)
display "salt_wg_2025-05 = " %20.6f f120
* f121 = all_wg_2025-05; expected 2636518.0
quietly summarize value if role == "all_wg_2025-05"
assert r(N) == 1
scalar f121 = r(mean)
display "all_wg_2025-05 = " %20.6f f121
* f122 = salt_wg_share_pct_2025-05; expected 13.111535745251881
scalar f122 = f120/f121*100
display "salt_wg_share_pct_2025-05 = " %20.6f f122
* f123 = salt_wg_2025-06; expected 340743.0
quietly summarize value if role == "salt_wg_2025-06"
assert r(N) == 1
scalar f123 = r(mean)
display "salt_wg_2025-06 = " %20.6f f123
* f124 = all_wg_2025-06; expected 2990055.0
quietly summarize value if role == "all_wg_2025-06"
assert r(N) == 1
scalar f124 = r(mean)
display "all_wg_2025-06 = " %20.6f f124
* f125 = salt_wg_share_pct_2025-06; expected 11.395877333360088
scalar f125 = f123/f124*100
display "salt_wg_share_pct_2025-06 = " %20.6f f125
* f126 = salt_wg_2025-07; expected 299611.0
quietly summarize value if role == "salt_wg_2025-07"
assert r(N) == 1
scalar f126 = r(mean)
display "salt_wg_2025-07 = " %20.6f f126
* f127 = all_wg_2025-07; expected 3143773.0
quietly summarize value if role == "all_wg_2025-07"
assert r(N) == 1
scalar f127 = r(mean)
display "all_wg_2025-07 = " %20.6f f127
* f128 = salt_wg_share_pct_2025-07; expected 9.530300056651674
scalar f128 = f126/f127*100
display "salt_wg_share_pct_2025-07 = " %20.6f f128
* f129 = salt_wg_2025-08; expected 278201.0
quietly summarize value if role == "salt_wg_2025-08"
assert r(N) == 1
scalar f129 = r(mean)
display "salt_wg_2025-08 = " %20.6f f129
* f130 = all_wg_2025-08; expected 3318193.0
quietly summarize value if role == "all_wg_2025-08"
assert r(N) == 1
scalar f130 = r(mean)
display "all_wg_2025-08 = " %20.6f f130
* f131 = salt_wg_share_pct_2025-08; expected 8.384111472720242
scalar f131 = f129/f130*100
display "salt_wg_share_pct_2025-08 = " %20.6f f131
* f132 = salt_wg_2025-09; expected 293576.0
quietly summarize value if role == "salt_wg_2025-09"
assert r(N) == 1
scalar f132 = r(mean)
display "salt_wg_2025-09 = " %20.6f f132
* f133 = all_wg_2025-09; expected 3626197.0
quietly summarize value if role == "all_wg_2025-09"
assert r(N) == 1
scalar f133 = r(mean)
display "all_wg_2025-09 = " %20.6f f133
* f134 = salt_wg_share_pct_2025-09; expected 8.095974929106168
scalar f134 = f132/f133*100
display "salt_wg_share_pct_2025-09 = " %20.6f f134
* f135 = salt_wg_2025-10; expected 346568.0
quietly summarize value if role == "salt_wg_2025-10"
assert r(N) == 1
scalar f135 = r(mean)
display "salt_wg_2025-10 = " %20.6f f135
* f136 = all_wg_2025-10; expected 3930840.0
quietly summarize value if role == "all_wg_2025-10"
assert r(N) == 1
scalar f136 = r(mean)
display "all_wg_2025-10 = " %20.6f f136
* f137 = salt_wg_share_pct_2025-10; expected 8.816639700420266
scalar f137 = f135/f136*100
display "salt_wg_share_pct_2025-10 = " %20.6f f137
* f138 = salt_wg_2025-11; expected 382098.0
quietly summarize value if role == "salt_wg_2025-11"
assert r(N) == 1
scalar f138 = r(mean)
display "salt_wg_2025-11 = " %20.6f f138
* f139 = all_wg_2025-11; expected 3901202.0
quietly summarize value if role == "all_wg_2025-11"
assert r(N) == 1
scalar f139 = r(mean)
display "all_wg_2025-11 = " %20.6f f139
* f140 = salt_wg_share_pct_2025-11; expected 9.794365941573904
scalar f140 = f138/f139*100
display "salt_wg_share_pct_2025-11 = " %20.6f f140
* f141 = salt_wg_2025-12; expected 350462.0
quietly summarize value if role == "salt_wg_2025-12"
assert r(N) == 1
scalar f141 = r(mean)
display "salt_wg_2025-12 = " %20.6f f141
* f142 = all_wg_2025-12; expected 3305688.0
quietly summarize value if role == "all_wg_2025-12"
assert r(N) == 1
scalar f142 = r(mean)
display "all_wg_2025-12 = " %20.6f f142
* f143 = salt_wg_share_pct_2025-12; expected 10.601786980501487
scalar f143 = f141/f142*100
display "salt_wg_share_pct_2025-12 = " %20.6f f143
