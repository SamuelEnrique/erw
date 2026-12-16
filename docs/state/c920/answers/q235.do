* Reprint the figures of question q235 of chain 920 from q235.csv (Stata; not run here).
* Does each American use more electricity than in 2001?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q235.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pop_2001; expected 284969000.0
quietly summarize value if role == "pop2001"
assert r(N) == 1
scalar f1 = r(mean)
display "pop_2001 = " %20.6f f1
* f2 = all_2001; expected 3394458104.0
quietly summarize value if role == "all2001"
scalar f2 = r(sum)
display "all_2001 = " %20.6f f2
* f3 = res_2001; expected 1201606592.99
quietly summarize value if role == "res2001"
scalar f3 = r(sum)
display "res_2001 = " %20.6f f3
* f4 = all_pp_2001; expected 11.911674968154431
scalar f4 = f2/f1
display "all_pp_2001 = " %20.6f f4
* f5 = res_pp_2001; expected 4.216622134302328
scalar f5 = f3/f1
display "res_pp_2001 = " %20.6f f5
* f6 = pop_2002; expected 287625000.0
quietly summarize value if role == "pop2002"
assert r(N) == 1
scalar f6 = r(mean)
display "pop_2002 = " %20.6f f6
* f7 = all_2002; expected 3465466011.03
quietly summarize value if role == "all2002"
scalar f7 = r(sum)
display "all_2002 = " %20.6f f7
* f8 = res_2002; expected 1265179869.0
quietly summarize value if role == "res2002"
scalar f8 = r(sum)
display "res_2002 = " %20.6f f8
* f9 = all_pp_2002; expected 12.048556318226858
scalar f9 = f7/f6
display "all_pp_2002 = " %20.6f f9
* f10 = res_pp_2002; expected 4.398713147327249
scalar f10 = f8/f6
display "res_pp_2002 = " %20.6f f10
* f11 = pop_2003; expected 290108000.0
quietly summarize value if role == "pop2003"
assert r(N) == 1
scalar f11 = r(mean)
display "pop_2003 = " %20.6f f11
* f12 = all_2003; expected 3493734485.98
quietly summarize value if role == "all2003"
scalar f12 = r(sum)
display "all_2003 = " %20.6f f12
* f13 = res_2003; expected 1275823910.0
quietly summarize value if role == "res2003"
scalar f13 = r(sum)
display "res_2003 = " %20.6f f13
* f14 = all_pp_2003; expected 12.042875363588733
scalar f14 = f12/f11
display "all_pp_2003 = " %20.6f f14
* f15 = res_pp_2003; expected 4.397755008479601
scalar f15 = f13/f11
display "res_pp_2003 = " %20.6f f15
* f16 = pop_2004; expected 292805000.0
quietly summarize value if role == "pop2004"
assert r(N) == 1
scalar f16 = r(mean)
display "pop_2004 = " %20.6f f16
* f17 = all_2004; expected 3547479483.0
quietly summarize value if role == "all2004"
scalar f17 = r(sum)
display "all_2004 = " %20.6f f17
* f18 = res_2004; expected 1291981578.0
quietly summarize value if role == "res2004"
scalar f18 = r(sum)
display "res_2004 = " %20.6f f18
* f19 = all_pp_2004; expected 12.115501726404945
scalar f19 = f17/f16
display "all_pp_2004 = " %20.6f f19
* f20 = res_pp_2004; expected 4.41243004047062
scalar f20 = f18/f16
display "res_pp_2004 = " %20.6f f20
* f21 = pop_2005; expected 295517000.0
quietly summarize value if role == "pop2005"
assert r(N) == 1
scalar f21 = r(mean)
display "pop_2005 = " %20.6f f21
* f22 = all_2005; expected 3660968513.01
quietly summarize value if role == "all2005"
scalar f22 = r(sum)
display "all_2005 = " %20.6f f22
* f23 = res_2005; expected 1359227107.01
quietly summarize value if role == "res2005"
scalar f23 = r(sum)
display "res_2005 = " %20.6f f23
* f24 = all_pp_2005; expected 12.388351644778474
scalar f24 = f22/f21
display "all_pp_2005 = " %20.6f f24
* f25 = res_pp_2005; expected 4.599488716419022
scalar f25 = f23/f21
display "res_pp_2005 = " %20.6f f25
* f26 = pop_2006; expected 298380000.0
quietly summarize value if role == "pop2006"
assert r(N) == 1
scalar f26 = r(mean)
display "pop_2006 = " %20.6f f26
* f27 = all_2006; expected 3669918840.01
quietly summarize value if role == "all2006"
scalar f27 = r(sum)
display "all_2006 = " %20.6f f27
* f28 = res_2006; expected 1351520036.0
quietly summarize value if role == "res2006"
scalar f28 = r(sum)
display "res_2006 = " %20.6f f28
* f29 = all_pp_2006; expected 12.299479991990081
scalar f29 = f27/f26
display "all_pp_2006 = " %20.6f f29
* f30 = res_pp_2006; expected 4.529526228299484
scalar f30 = f28/f26
display "res_pp_2006 = " %20.6f f30
* f31 = pop_2007; expected 301231000.0
quietly summarize value if role == "pop2007"
assert r(N) == 1
scalar f31 = r(mean)
display "pop_2007 = " %20.6f f31
* f32 = all_2007; expected 3764560711.98
quietly summarize value if role == "all2007"
scalar f32 = r(sum)
display "all_2007 = " %20.6f f32
* f33 = res_2007; expected 1392240996.01
quietly summarize value if role == "res2007"
scalar f33 = r(sum)
display "res_2007 = " %20.6f f33
* f34 = all_pp_2007; expected 12.49725530234272
scalar f34 = f32/f31
display "all_pp_2007 = " %20.6f f34
* f35 = res_pp_2007; expected 4.621838376561509
scalar f35 = f33/f31
display "res_pp_2007 = " %20.6f f35
* f36 = pop_2008; expected 304094000.0
quietly summarize value if role == "pop2008"
assert r(N) == 1
scalar f36 = r(mean)
display "pop_2008 = " %20.6f f36
* f37 = all_2008; expected 3733964619.11
quietly summarize value if role == "all2008"
scalar f37 = r(sum)
display "all_2008 = " %20.6f f37
* f38 = res_2008; expected 1380661744.95
quietly summarize value if role == "res2008"
scalar f38 = r(sum)
display "res_2008 = " %20.6f f38
* f39 = all_pp_2008; expected 12.278981561984123
scalar f39 = f37/f36
display "all_pp_2008 = " %20.6f f39
* f40 = res_pp_2008; expected 4.540246584773129
scalar f40 = f38/f36
display "res_pp_2008 = " %20.6f f40
* f41 = pop_2009; expected 306772000.0
quietly summarize value if role == "pop2009"
assert r(N) == 1
scalar f41 = r(mean)
display "pop_2009 = " %20.6f f41
* f42 = all_2009; expected 3596795133.9
quietly summarize value if role == "all2009"
scalar f42 = r(sum)
display "all_2009 = " %20.6f f42
* f43 = res_2009; expected 1364758152.98
quietly summarize value if role == "res2009"
scalar f43 = r(sum)
display "res_2009 = " %20.6f f43
* f44 = all_pp_2009; expected 11.724652621164905
scalar f44 = f42/f41
display "all_pp_2009 = " %20.6f f44
* f45 = res_pp_2009; expected 4.448770269059758
scalar f45 = f43/f41
display "res_pp_2009 = " %20.6f f45
* f46 = pop_2010; expected 309327000.0
quietly summarize value if role == "pop2010"
assert r(N) == 1
scalar f46 = r(mean)
display "pop_2010 = " %20.6f f46
* f47 = all_2010; expected 3754841368.23
quietly summarize value if role == "all2010"
scalar f47 = r(sum)
display "all_2010 = " %20.6f f47
* f48 = res_2010; expected 1445708402.93
quietly summarize value if role == "res2010"
scalar f48 = r(sum)
display "res_2010 = " %20.6f f48
* f49 = all_pp_2010; expected 12.138744332793452
scalar f49 = f47/f46
display "all_pp_2010 = " %20.6f f49
* f50 = res_pp_2010; expected 4.673721993004167
scalar f50 = f48/f46
display "res_pp_2010 = " %20.6f f50
* f51 = pop_2011; expected 311583000.0
quietly summarize value if role == "pop2011"
assert r(N) == 1
scalar f51 = r(mean)
display "pop_2011 = " %20.6f f51
* f52 = all_2011; expected 3749846180.03
quietly summarize value if role == "all2011"
scalar f52 = r(sum)
display "all_2011 = " %20.6f f52
* f53 = res_2011; expected 1422801093.0
quietly summarize value if role == "res2011"
scalar f53 = r(sum)
display "res_2011 = " %20.6f f53
* f54 = all_pp_2011; expected 12.034822760002953
scalar f54 = f52/f51
display "all_pp_2011 = " %20.6f f54
* f55 = res_pp_2011; expected 4.566363033284871
scalar f55 = f53/f51
display "res_pp_2011 = " %20.6f f55
* f56 = pop_2012; expected 313878000.0
quietly summarize value if role == "pop2012"
assert r(N) == 1
scalar f56 = r(mean)
display "pop_2012 = " %20.6f f56
* f57 = all_2012; expected 3694649785.62
quietly summarize value if role == "all2012"
scalar f57 = r(sum)
display "all_2012 = " %20.6f f57
* f58 = res_2012; expected 1374514707.97
quietly summarize value if role == "res2012"
scalar f58 = r(sum)
display "res_2012 = " %20.6f f58
* f59 = all_pp_2012; expected 11.770974026914915
scalar f59 = f57/f56
display "all_pp_2012 = " %20.6f f59
* f60 = res_pp_2012; expected 4.379136823765922
scalar f60 = f58/f56
display "res_pp_2012 = " %20.6f f60
* f61 = pop_2013; expected 316060000.0
quietly summarize value if role == "pop2013"
assert r(N) == 1
scalar f61 = r(mean)
display "pop_2013 = " %20.6f f61
* f62 = all_2013; expected 3724867821.03
quietly summarize value if role == "all2013"
scalar f62 = r(sum)
display "all_2013 = " %20.6f f62
* f63 = res_2013; expected 1394812128.93
quietly summarize value if role == "res2013"
scalar f63 = r(sum)
display "res_2013 = " %20.6f f63
* f64 = all_pp_2013; expected 11.785318676928432
scalar f64 = f62/f61
display "all_pp_2013 = " %20.6f f64
* f65 = res_pp_2013; expected 4.413124498291464
scalar f65 = f63/f61
display "res_pp_2013 = " %20.6f f65
* f66 = pop_2014; expected 318386000.0
quietly summarize value if role == "pop2014"
assert r(N) == 1
scalar f66 = r(mean)
display "pop_2014 = " %20.6f f66
* f67 = all_2014; expected 3764700267.01
quietly summarize value if role == "all2014"
scalar f67 = r(sum)
display "all_2014 = " %20.6f f67
* f68 = res_2014; expected 1407208311.0
quietly summarize value if role == "res2014"
scalar f68 = r(sum)
display "res_2014 = " %20.6f f68
* f69 = all_pp_2014; expected 11.82432728515073
scalar f69 = f67/f66
display "all_pp_2014 = " %20.6f f69
* f70 = res_pp_2014; expected 4.419818431086794
scalar f70 = f68/f66
display "res_pp_2014 = " %20.6f f70
* f71 = pop_2015; expected 320739000.0
quietly summarize value if role == "pop2015"
assert r(N) == 1
scalar f71 = r(mean)
display "pop_2015 = " %20.6f f71
* f72 = all_2015; expected 3758992389.37
quietly summarize value if role == "all2015"
scalar f72 = r(sum)
display "all_2015 = " %20.6f f72
* f73 = res_2015; expected 1404096498.74
quietly summarize value if role == "res2015"
scalar f73 = r(sum)
display "res_2015 = " %20.6f f73
* f74 = all_pp_2015; expected 11.719785836365393
scalar f74 = f72/f71
display "all_pp_2015 = " %20.6f f74
* f75 = res_pp_2015; expected 4.3776918265006755
scalar f75 = f73/f71
display "res_pp_2015 = " %20.6f f75
* f76 = pop_2016; expected 323072000.0
quietly summarize value if role == "pop2016"
assert r(N) == 1
scalar f76 = r(mean)
display "pop_2016 = " %20.6f f76
* f77 = all_2016; expected 3762461629.8
quietly summarize value if role == "all2016"
scalar f77 = r(sum)
display "all_2016 = " %20.6f f77
* f78 = res_2016; expected 1411058153.0
quietly summarize value if role == "res2016"
scalar f78 = r(sum)
display "res_2016 = " %20.6f f78
* f79 = all_pp_2016; expected 11.645892029640452
scalar f79 = f77/f76
display "all_pp_2016 = " %20.6f f79
* f80 = res_pp_2016; expected 4.367627504085776
scalar f80 = f78/f76
display "res_pp_2016 = " %20.6f f80
* f81 = pop_2017; expected 325122000.0
quietly summarize value if role == "pop2017"
assert r(N) == 1
scalar f81 = r(mean)
display "pop_2017 = " %20.6f f81
* f82 = all_2017; expected 3723355973.9900002
quietly summarize value if role == "all2017"
scalar f82 = r(sum)
display "all_2017 = " %20.6f f82
* f83 = res_2017; expected 1378647742.1
quietly summarize value if role == "res2017"
scalar f83 = r(sum)
display "res_2017 = " %20.6f f83
* f84 = all_pp_2017; expected 11.452180947428966
scalar f84 = f82/f81
display "all_pp_2017 = " %20.6f f84
* f85 = res_pp_2017; expected 4.240401271215113
scalar f85 = f83/f81
display "res_pp_2017 = " %20.6f f85
* f86 = pop_2018; expected 326838000.0
quietly summarize value if role == "pop2018"
assert r(N) == 1
scalar f86 = r(mean)
display "pop_2018 = " %20.6f f86
* f87 = all_2018; expected 3859185260.84
quietly summarize value if role == "all2018"
scalar f87 = r(sum)
display "all_2018 = " %20.6f f87
* f88 = res_2018; expected 1469093058.95
quietly summarize value if role == "res2018"
scalar f88 = r(sum)
display "res_2018 = " %20.6f f88
* f89 = all_pp_2018; expected 11.807639444740207
scalar f89 = f87/f86
display "all_pp_2018 = " %20.6f f89
* f90 = res_pp_2018; expected 4.494866138423317
scalar f90 = f88/f86
display "res_pp_2018 = " %20.6f f90
* f91 = pop_2019; expected 328330000.0
quietly summarize value if role == "pop2019"
assert r(N) == 1
scalar f91 = r(mean)
display "pop_2019 = " %20.6f f91
* f92 = all_2019; expected 3811150463.04
quietly summarize value if role == "all2019"
scalar f92 = r(sum)
display "all_2019 = " %20.6f f92
* f93 = res_2019; expected 1440288909.0
quietly summarize value if role == "res2019"
scalar f93 = r(sum)
display "res_2019 = " %20.6f f93
* f94 = all_pp_2019; expected 11.607682706545244
scalar f94 = f92/f91
display "all_pp_2019 = " %20.6f f94
* f95 = res_pp_2019; expected 4.386711263058508
scalar f95 = f93/f91
display "res_pp_2019 = " %20.6f f95
* f96 = pop_2020; expected 331578000.0
quietly summarize value if role == "pop2020"
assert r(N) == 1
scalar f96 = r(mean)
display "pop_2020 = " %20.6f f96
* f97 = all_2020; expected 3717674480.87
quietly summarize value if role == "all2020"
scalar f97 = r(sum)
display "all_2020 = " %20.6f f97
* f98 = res_2020; expected 1464605045.79
quietly summarize value if role == "res2020"
scalar f98 = r(sum)
display "res_2020 = " %20.6f f98
* f99 = all_pp_2020; expected 11.212066183130364
scalar f99 = f97/f96
display "all_pp_2020 = " %20.6f f99
* f100 = res_pp_2020; expected 4.417075456725114
scalar f100 = f98/f96
display "res_pp_2020 = " %20.6f f100
* f101 = pop_2021; expected 332100000.0
quietly summarize value if role == "pop2021"
assert r(N) == 1
scalar f101 = r(mean)
display "pop_2021 = " %20.6f f101
* f102 = all_2021; expected 3805874253.17
quietly summarize value if role == "all2021"
scalar f102 = r(sum)
display "all_2021 = " %20.6f f102
* f103 = res_2021; expected 1470486882.06
quietly summarize value if role == "res2021"
scalar f103 = r(sum)
display "res_2021 = " %20.6f f103
* f104 = all_pp_2021; expected 11.460024851460403
scalar f104 = f102/f101
display "all_pp_2021 = " %20.6f f104
* f105 = res_pp_2021; expected 4.427843667750677
scalar f105 = f103/f101
display "res_pp_2021 = " %20.6f f105
* f106 = pop_2022; expected 333996000.0
quietly summarize value if role == "pop2022"
assert r(N) == 1
scalar f106 = r(mean)
display "pop_2022 = " %20.6f f106
* f107 = all_2022; expected 3927169069.34
quietly summarize value if role == "all2022"
scalar f107 = r(sum)
display "all_2022 = " %20.6f f107
* f108 = res_2022; expected 1509233162.35
quietly summarize value if role == "res2022"
scalar f108 = r(sum)
display "res_2022 = " %20.6f f108
* f109 = all_pp_2022; expected 11.758132041521456
scalar f109 = f107/f106
display "all_pp_2022 = " %20.6f f109
* f110 = res_pp_2022; expected 4.518716279087174
scalar f110 = f108/f106
display "res_pp_2022 = " %20.6f f110
* f111 = pop_2023; expected 336755000.0
quietly summarize value if role == "pop2023"
assert r(N) == 1
scalar f111 = r(mean)
display "pop_2023 = " %20.6f f111
* f112 = all_2023; expected 3874253362.2
quietly summarize value if role == "all2023"
scalar f112 = r(sum)
display "all_2023 = " %20.6f f112
* f113 = res_2023; expected 1450025183.91
quietly summarize value if role == "res2023"
scalar f113 = r(sum)
display "res_2023 = " %20.6f f113
* f114 = all_pp_2023; expected 11.5046647034194
scalar f114 = f112/f111
display "all_pp_2023 = " %20.6f f114
* f115 = res_pp_2023; expected 4.305875737286752
scalar f115 = f113/f111
display "res_pp_2023 = " %20.6f f115
* f116 = pop_2024; expected 340004000.0
quietly summarize value if role == "pop2024"
assert r(N) == 1
scalar f116 = r(mean)
display "pop_2024 = " %20.6f f116
* f117 = all_2024; expected 3975381831.63
quietly summarize value if role == "all2024"
scalar f117 = r(sum)
display "all_2024 = " %20.6f f117
* f118 = res_2024; expected 1482873585.88
quietly summarize value if role == "res2024"
scalar f118 = r(sum)
display "res_2024 = " %20.6f f118
* f119 = all_pp_2024; expected 11.692161949947648
scalar f119 = f117/f116
display "all_pp_2024 = " %20.6f f119
* f120 = res_pp_2024; expected 4.3613415897460035
scalar f120 = f118/f116
display "res_pp_2024 = " %20.6f f120
* f121 = all_pp_pct; expected -1.8428392211309097
scalar f121 = (f119/f4-1)*100
display "all_pp_pct = " %20.6f f121
* f122 = res_pp_pct; expected 3.432118194001288
scalar f122 = (f120/f5-1)*100
display "res_pp_pct = " %20.6f f122
* f123 = all_pct; expected 17.11388710160966
scalar f123 = (f117/f2-1)*100
display "all_pct = " %20.6f f123
* f124 = pop_pct; expected 19.312626987496895
scalar f124 = (f116/f1-1)*100
display "pop_pct = " %20.6f f124
