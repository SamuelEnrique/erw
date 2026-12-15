* Reprint the figures of question q209 of chain 920 from q209.csv (Stata; not run here).
* How much cheaper was American crude oil than the world's benchmark (Brent) this year, and is that gap unusual?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q209.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wti_1988; expected 15.95220472440945
quietly summarize value if role == "w1988"
scalar f1 = r(mean)
display "wti_1988 = " %20.6f f1
* f2 = brent_1988; expected 14.908779527559055
quietly summarize value if role == "b1988"
scalar f2 = r(mean)
display "brent_1988 = " %20.6f f2
* f3 = gap_1988; expected -1.0434251968503947
scalar f3 = f2-f1
display "gap_1988 = " %20.6f f3
* f4 = days_1988; expected 254.0
quietly summarize value if role == "w1988"
scalar f4 = r(N)
display "days_1988 = " %20.6f f4
* f5 = wti_1989; expected 19.618897637795275
quietly summarize value if role == "w1989"
scalar f5 = r(mean)
display "wti_1989 = " %20.6f f5
* f6 = brent_1989; expected 18.228228346456692
quietly summarize value if role == "b1989"
scalar f6 = r(mean)
display "brent_1989 = " %20.6f f6
* f7 = gap_1989; expected -1.3906692913385825
scalar f7 = f6-f5
display "gap_1989 = " %20.6f f7
* f8 = days_1989; expected 254.0
quietly summarize value if role == "w1989"
scalar f8 = r(N)
display "days_1989 = " %20.6f f8
* f9 = wti_1990; expected 24.552578125
quietly summarize value if role == "w1990"
scalar f9 = r(mean)
display "wti_1990 = " %20.6f f9
* f10 = brent_1990; expected 23.7614453125
quietly summarize value if role == "b1990"
scalar f10 = r(mean)
display "brent_1990 = " %20.6f f10
* f11 = gap_1990; expected -0.791132812499999
scalar f11 = f10-f9
display "gap_1990 = " %20.6f f11
* f12 = days_1990; expected 256.0
quietly summarize value if role == "w1990"
scalar f12 = r(N)
display "days_1990 = " %20.6f f12
* f13 = wti_1991; expected 21.5413671875
quietly summarize value if role == "w1991"
scalar f13 = r(mean)
display "wti_1991 = " %20.6f f13
* f14 = brent_1991; expected 20.03875
quietly summarize value if role == "b1991"
scalar f14 = r(mean)
display "brent_1991 = " %20.6f f14
* f15 = gap_1991; expected -1.5026171875000003
scalar f15 = f14-f13
display "gap_1991 = " %20.6f f15
* f16 = days_1991; expected 256.0
quietly summarize value if role == "w1991"
scalar f16 = r(N)
display "days_1991 = " %20.6f f16
* f17 = wti_1992; expected 20.5787109375
quietly summarize value if role == "w1992"
scalar f17 = r(mean)
display "wti_1992 = " %20.6f f17
* f18 = brent_1992; expected 19.32125
quietly summarize value if role == "b1992"
scalar f18 = r(mean)
display "brent_1992 = " %20.6f f18
* f19 = gap_1992; expected -1.2574609374999994
scalar f19 = f18-f17
display "gap_1992 = " %20.6f f19
* f20 = days_1992; expected 256.0
quietly summarize value if role == "w1992"
scalar f20 = r(N)
display "days_1992 = " %20.6f f20
* f21 = wti_1993; expected 18.44983673469388
quietly summarize value if role == "w1993"
scalar f21 = r(mean)
display "wti_1993 = " %20.6f f21
* f22 = brent_1993; expected 17.048571428571428
quietly summarize value if role == "b1993"
scalar f22 = r(mean)
display "brent_1993 = " %20.6f f22
* f23 = gap_1993; expected -1.4012653061224505
scalar f23 = f22-f21
display "gap_1993 = " %20.6f f23
* f24 = days_1993; expected 245.0
quietly summarize value if role == "w1993"
scalar f24 = r(N)
display "days_1993 = " %20.6f f24
* f25 = wti_1994; expected 17.21004048582996
quietly summarize value if role == "w1994"
scalar f25 = r(mean)
display "wti_1994 = " %20.6f f25
* f26 = brent_1994; expected 15.853076923076923
quietly summarize value if role == "b1994"
scalar f26 = r(mean)
display "brent_1994 = " %20.6f f26
* f27 = gap_1994; expected -1.3569635627530374
scalar f27 = f26-f25
display "gap_1994 = " %20.6f f27
* f28 = days_1994; expected 247.0
quietly summarize value if role == "w1994"
scalar f28 = r(N)
display "days_1994 = " %20.6f f28
* f29 = wti_1995; expected 18.42233870967742
quietly summarize value if role == "w1995"
scalar f29 = r(mean)
display "wti_1995 = " %20.6f f29
* f30 = brent_1995; expected 17.021048387096776
quietly summarize value if role == "b1995"
scalar f30 = r(mean)
display "brent_1995 = " %20.6f f30
* f31 = gap_1995; expected -1.4012903225806426
scalar f31 = f30-f29
display "gap_1995 = " %20.6f f31
* f32 = days_1995; expected 248.0
quietly summarize value if role == "w1995"
scalar f32 = r(N)
display "days_1995 = " %20.6f f32
* f33 = wti_1996; expected 22.1102
quietly summarize value if role == "w1996"
scalar f33 = r(mean)
display "wti_1996 = " %20.6f f33
* f34 = brent_1996; expected 20.637240000000002
quietly summarize value if role == "b1996"
scalar f34 = r(mean)
display "brent_1996 = " %20.6f f34
* f35 = gap_1996; expected -1.472959999999997
scalar f35 = f34-f33
display "gap_1996 = " %20.6f f35
* f36 = days_1996; expected 250.0
quietly summarize value if role == "w1996"
scalar f36 = r(N)
display "days_1996 = " %20.6f f36
* f37 = wti_1997; expected 20.59967213114754
quietly summarize value if role == "w1997"
scalar f37 = r(mean)
display "wti_1997 = " %20.6f f37
* f38 = brent_1997; expected 19.107786885245904
quietly summarize value if role == "b1997"
scalar f38 = r(mean)
display "brent_1997 = " %20.6f f38
* f39 = gap_1997; expected -1.491885245901635
scalar f39 = f38-f37
display "gap_1997 = " %20.6f f39
* f40 = days_1997; expected 244.0
quietly summarize value if role == "w1997"
scalar f40 = r(N)
display "days_1997 = " %20.6f f40
* f41 = wti_1998; expected 14.428056680161943
quietly summarize value if role == "w1998"
scalar f41 = r(mean)
display "wti_1998 = " %20.6f f41
* f42 = brent_1998; expected 12.766963562753036
quietly summarize value if role == "b1998"
scalar f42 = r(mean)
display "brent_1998 = " %20.6f f42
* f43 = gap_1998; expected -1.6610931174089067
scalar f43 = f42-f41
display "gap_1998 = " %20.6f f43
* f44 = days_1998; expected 247.0
quietly summarize value if role == "w1998"
scalar f44 = r(N)
display "days_1998 = " %20.6f f44
* f45 = wti_1999; expected 19.28747967479675
quietly summarize value if role == "w1999"
scalar f45 = r(mean)
display "wti_1999 = " %20.6f f45
* f46 = brent_1999; expected 17.884552845528457
quietly summarize value if role == "b1999"
scalar f46 = r(mean)
display "brent_1999 = " %20.6f f46
* f47 = gap_1999; expected -1.4029268292682922
scalar f47 = f46-f45
display "gap_1999 = " %20.6f f47
* f48 = days_1999; expected 246.0
quietly summarize value if role == "w1999"
scalar f48 = r(N)
display "days_1999 = " %20.6f f48
* f49 = wti_2000; expected 30.422591093117408
quietly summarize value if role == "w2000"
scalar f49 = r(mean)
display "wti_2000 = " %20.6f f49
* f50 = brent_2000; expected 28.60744939271255
quietly summarize value if role == "b2000"
scalar f50 = r(mean)
display "brent_2000 = " %20.6f f50
* f51 = gap_2000; expected -1.8151417004048582
scalar f51 = f50-f49
display "gap_2000 = " %20.6f f51
* f52 = days_2000; expected 247.0
quietly summarize value if role == "w2000"
scalar f52 = r(N)
display "days_2000 = " %20.6f f52
* f53 = wti_2001; expected 26.001847389558232
quietly summarize value if role == "w2001"
scalar f53 = r(mean)
display "wti_2001 = " %20.6f f53
* f54 = brent_2001; expected 24.478112449799198
quietly summarize value if role == "b2001"
scalar f54 = r(mean)
display "brent_2001 = " %20.6f f54
* f55 = gap_2001; expected -1.5237349397590343
scalar f55 = f54-f53
display "gap_2001 = " %20.6f f55
* f56 = days_2001; expected 249.0
quietly summarize value if role == "w2001"
scalar f56 = r(N)
display "days_2001 = " %20.6f f56
* f57 = wti_2002; expected 26.167073170731708
quietly summarize value if role == "w2002"
scalar f57 = r(mean)
display "wti_2002 = " %20.6f f57
* f58 = brent_2002; expected 25.02369918699187
quietly summarize value if role == "b2002"
scalar f58 = r(mean)
display "brent_2002 = " %20.6f f58
* f59 = gap_2002; expected -1.1433739837398385
scalar f59 = f58-f57
display "gap_2002 = " %20.6f f59
* f60 = days_2002; expected 246.0
quietly summarize value if role == "w2002"
scalar f60 = r(N)
display "days_2002 = " %20.6f f60
* f61 = wti_2003; expected 31.07524
quietly summarize value if role == "w2003"
scalar f61 = r(mean)
display "wti_2003 = " %20.6f f61
* f62 = brent_2003; expected 28.840880000000002
quietly summarize value if role == "b2003"
scalar f62 = r(mean)
display "brent_2003 = " %20.6f f62
* f63 = gap_2003; expected -2.234359999999999
scalar f63 = f62-f61
display "gap_2003 = " %20.6f f63
* f64 = days_2003; expected 250.0
quietly summarize value if role == "w2003"
scalar f64 = r(N)
display "days_2003 = " %20.6f f64
* f65 = wti_2004; expected 41.506024096385545
quietly summarize value if role == "w2004"
scalar f65 = r(mean)
display "wti_2004 = " %20.6f f65
* f66 = brent_2004; expected 38.33381526104418
quietly summarize value if role == "b2004"
scalar f66 = r(mean)
display "brent_2004 = " %20.6f f66
* f67 = gap_2004; expected -3.1722088353413653
scalar f67 = f66-f65
display "gap_2004 = " %20.6f f67
* f68 = days_2004; expected 249.0
quietly summarize value if role == "w2004"
scalar f68 = r(N)
display "days_2004 = " %20.6f f68
* f69 = wti_2005; expected 56.68927710843373
quietly summarize value if role == "w2005"
scalar f69 = r(mean)
display "wti_2005 = " %20.6f f69
* f70 = brent_2005; expected 54.6214859437751
quietly summarize value if role == "b2005"
scalar f70 = r(mean)
display "brent_2005 = " %20.6f f70
* f71 = gap_2005; expected -2.0677911646586296
scalar f71 = f70-f69
display "gap_2005 = " %20.6f f71
* f72 = days_2005; expected 249.0
quietly summarize value if role == "w2005"
scalar f72 = r(N)
display "days_2005 = " %20.6f f72
* f73 = wti_2006; expected 66.05765182186235
quietly summarize value if role == "w2006"
scalar f73 = r(mean)
display "wti_2006 = " %20.6f f73
* f74 = brent_2006; expected 65.13582995951417
quietly summarize value if role == "b2006"
scalar f74 = r(mean)
display "brent_2006 = " %20.6f f74
* f75 = gap_2006; expected -0.9218218623481818
scalar f75 = f74-f73
display "gap_2006 = " %20.6f f75
* f76 = days_2006; expected 247.0
quietly summarize value if role == "w2006"
scalar f76 = r(N)
display "days_2006 = " %20.6f f76
* f77 = wti_2007; expected 72.28972
quietly summarize value if role == "w2007"
scalar f77 = r(mean)
display "wti_2007 = " %20.6f f77
* f78 = brent_2007; expected 72.44116
quietly summarize value if role == "b2007"
scalar f78 = r(mean)
display "brent_2007 = " %20.6f f78
* f79 = gap_2007; expected 0.1514399999999938
scalar f79 = f78-f77
display "gap_2007 = " %20.6f f79
* f80 = days_2007; expected 250.0
quietly summarize value if role == "w2007"
scalar f80 = r(N)
display "days_2007 = " %20.6f f80
* f81 = wti_2008; expected 99.67150197628459
quietly summarize value if role == "w2008"
scalar f81 = r(mean)
display "wti_2008 = " %20.6f f81
* f82 = brent_2008; expected 96.94434782608695
quietly summarize value if role == "b2008"
scalar f82 = r(mean)
display "brent_2008 = " %20.6f f82
* f83 = gap_2008; expected -2.7271541501976344
scalar f83 = f82-f81
display "gap_2008 = " %20.6f f83
* f84 = days_2008; expected 253.0
quietly summarize value if role == "w2008"
scalar f84 = r(N)
display "days_2008 = " %20.6f f84
* f85 = wti_2009; expected 61.95043650793651
quietly summarize value if role == "w2009"
scalar f85 = r(mean)
display "wti_2009 = " %20.6f f85
* f86 = brent_2009; expected 61.73876984126984
quietly summarize value if role == "b2009"
scalar f86 = r(mean)
display "brent_2009 = " %20.6f f86
* f87 = gap_2009; expected -0.211666666666666
scalar f87 = f86-f85
display "gap_2009 = " %20.6f f87
* f88 = days_2009; expected 252.0
quietly summarize value if role == "w2009"
scalar f88 = r(N)
display "days_2009 = " %20.6f f88
* f89 = wti_2010; expected 79.47571428571429
quietly summarize value if role == "w2010"
scalar f89 = r(mean)
display "wti_2010 = " %20.6f f89
* f90 = brent_2010; expected 79.60944444444445
quietly summarize value if role == "b2010"
scalar f90 = r(mean)
display "brent_2010 = " %20.6f f90
* f91 = gap_2010; expected 0.1337301587301596
scalar f91 = f90-f89
display "gap_2010 = " %20.6f f91
* f92 = days_2010; expected 252.0
quietly summarize value if role == "w2010"
scalar f92 = r(N)
display "days_2010 = " %20.6f f92
* f93 = wti_2011; expected 94.74334677419354
quietly summarize value if role == "w2011"
scalar f93 = r(mean)
display "wti_2011 = " %20.6f f93
* f94 = brent_2011; expected 111.26427419354839
quietly summarize value if role == "b2011"
scalar f94 = r(mean)
display "brent_2011 = " %20.6f f94
* f95 = gap_2011; expected 16.520927419354848
scalar f95 = f94-f93
display "gap_2011 = " %20.6f f95
* f96 = days_2011; expected 248.0
quietly summarize value if role == "w2011"
scalar f96 = r(N)
display "days_2011 = " %20.6f f96
* f97 = wti_2012; expected 94.00452
quietly summarize value if role == "w2012"
scalar f97 = r(mean)
display "wti_2012 = " %20.6f f97
* f98 = brent_2012; expected 111.62704
quietly summarize value if role == "b2012"
scalar f98 = r(mean)
display "brent_2012 = " %20.6f f98
* f99 = gap_2012; expected 17.622519999999994
scalar f99 = f98-f97
display "gap_2012 = " %20.6f f99
* f100 = days_2012; expected 250.0
quietly summarize value if role == "w2012"
scalar f100 = r(N)
display "days_2012 = " %20.6f f100
* f101 = wti_2013; expected 97.98253968253968
quietly summarize value if role == "w2013"
scalar f101 = r(mean)
display "wti_2013 = " %20.6f f101
* f102 = brent_2013; expected 108.555
quietly summarize value if role == "b2013"
scalar f102 = r(mean)
display "brent_2013 = " %20.6f f102
* f103 = gap_2013; expected 10.572460317460326
scalar f103 = f102-f101
display "gap_2013 = " %20.6f f103
* f104 = days_2013; expected 252.0
quietly summarize value if role == "w2013"
scalar f104 = r(N)
display "days_2013 = " %20.6f f104
* f105 = wti_2014; expected 93.19867469879519
quietly summarize value if role == "w2014"
scalar f105 = r(mean)
display "wti_2014 = " %20.6f f105
* f106 = brent_2014; expected 98.95473895582329
quietly summarize value if role == "b2014"
scalar f106 = r(mean)
display "brent_2014 = " %20.6f f106
* f107 = gap_2014; expected 5.7560642570281
scalar f107 = f106-f105
display "gap_2014 = " %20.6f f107
* f108 = days_2014; expected 249.0
quietly summarize value if role == "w2014"
scalar f108 = r(N)
display "days_2014 = " %20.6f f108
* f109 = wti_2015; expected 48.583897637795275
quietly summarize value if role == "w2015"
scalar f109 = r(mean)
display "wti_2015 = " %20.6f f109
* f110 = brent_2015; expected 52.199685039370074
quietly summarize value if role == "b2015"
scalar f110 = r(mean)
display "brent_2015 = " %20.6f f110
* f111 = gap_2015; expected 3.6157874015747993
scalar f111 = f110-f109
display "gap_2015 = " %20.6f f111
* f112 = days_2015; expected 254.0
quietly summarize value if role == "w2015"
scalar f112 = r(N)
display "days_2015 = " %20.6f f112
* f113 = wti_2016; expected 43.2603162055336
quietly summarize value if role == "w2016"
scalar f113 = r(mean)
display "wti_2016 = " %20.6f f113
* f114 = brent_2016; expected 43.6699604743083
quietly summarize value if role == "b2016"
scalar f114 = r(mean)
display "brent_2016 = " %20.6f f114
* f115 = gap_2016; expected 0.4096442687746986
scalar f115 = f114-f113
display "gap_2016 = " %20.6f f115
* f116 = days_2016; expected 253.0
quietly summarize value if role == "w2016"
scalar f116 = r(N)
display "days_2016 = " %20.6f f116
* f117 = wti_2017; expected 50.76518072289157
quietly summarize value if role == "w2017"
scalar f117 = r(mean)
display "wti_2017 = " %20.6f f117
* f118 = brent_2017; expected 54.136546184738954
quietly summarize value if role == "b2017"
scalar f118 = r(mean)
display "brent_2017 = " %20.6f f118
* f119 = gap_2017; expected 3.3713654618473825
scalar f119 = f118-f117
display "gap_2017 = " %20.6f f119
* f120 = days_2017; expected 249.0
quietly summarize value if role == "w2017"
scalar f120 = r(N)
display "days_2017 = " %20.6f f120
* f121 = wti_2018; expected 65.30483870967743
quietly summarize value if role == "w2018"
scalar f121 = r(mean)
display "wti_2018 = " %20.6f f121
* f122 = brent_2018; expected 71.42120967741936
quietly summarize value if role == "b2018"
scalar f122 = r(mean)
display "brent_2018 = " %20.6f f122
* f123 = gap_2018; expected 6.116370967741929
scalar f123 = f122-f121
display "gap_2018 = " %20.6f f123
* f124 = days_2018; expected 248.0
quietly summarize value if role == "w2018"
scalar f124 = r(N)
display "days_2018 = " %20.6f f124
* f125 = wti_2019; expected 56.975546875
quietly summarize value if role == "w2019"
scalar f125 = r(mean)
display "wti_2019 = " %20.6f f125
* f126 = brent_2019; expected 64.3358203125
quietly summarize value if role == "b2019"
scalar f126 = r(mean)
display "brent_2019 = " %20.6f f126
* f127 = gap_2019; expected 7.360273437500005
scalar f127 = f126-f125
display "gap_2019 = " %20.6f f127
* f128 = days_2019; expected 256.0
quietly summarize value if role == "w2019"
scalar f128 = r(N)
display "days_2019 = " %20.6f f128
* f129 = wti_2020; expected 39.27200803212851
quietly summarize value if role == "w2020"
scalar f129 = r(mean)
display "wti_2020 = " %20.6f f129
* f130 = brent_2020; expected 41.76646586345382
quietly summarize value if role == "b2020"
scalar f130 = r(mean)
display "brent_2020 = " %20.6f f130
* f131 = gap_2020; expected 2.494457831325306
scalar f131 = f130-f129
display "gap_2020 = " %20.6f f131
* f132 = days_2020; expected 249.0
quietly summarize value if role == "w2020"
scalar f132 = r(N)
display "days_2020 = " %20.6f f132
* f133 = wti_2021; expected 68.12170731707316
quietly summarize value if role == "w2021"
scalar f133 = r(mean)
display "wti_2021 = " %20.6f f133
* f134 = brent_2021; expected 70.84626016260162
quietly summarize value if role == "b2021"
scalar f134 = r(mean)
display "brent_2021 = " %20.6f f134
* f135 = gap_2021; expected 2.724552845528464
scalar f135 = f134-f133
display "gap_2021 = " %20.6f f135
* f136 = days_2021; expected 246.0
quietly summarize value if role == "w2021"
scalar f136 = r(N)
display "days_2021 = " %20.6f f136
* f137 = wti_2022; expected 94.91748971193415
quietly summarize value if role == "w2022"
scalar f137 = r(mean)
display "wti_2022 = " %20.6f f137
* f138 = brent_2022; expected 100.95946502057613
quietly summarize value if role == "b2022"
scalar f138 = r(mean)
display "brent_2022 = " %20.6f f138
* f139 = gap_2022; expected 6.04197530864198
scalar f139 = f138-f137
display "gap_2022 = " %20.6f f139
* f140 = days_2022; expected 243.0
quietly summarize value if role == "w2022"
scalar f140 = r(N)
display "days_2022 = " %20.6f f140
* f141 = wti_2023; expected 77.58871900826446
quietly summarize value if role == "w2023"
scalar f141 = r(mean)
display "wti_2023 = " %20.6f f141
* f142 = brent_2023; expected 82.4746694214876
quietly summarize value if role == "b2023"
scalar f142 = r(mean)
display "brent_2023 = " %20.6f f142
* f143 = gap_2023; expected 4.885950413223142
scalar f143 = f142-f141
display "gap_2023 = " %20.6f f143
* f144 = days_2023; expected 242.0
quietly summarize value if role == "w2023"
scalar f144 = r(N)
display "days_2023 = " %20.6f f144
* f145 = wti_2024; expected 76.55065040650406
quietly summarize value if role == "w2024"
scalar f145 = r(mean)
display "wti_2024 = " %20.6f f145
* f146 = brent_2024; expected 80.44634146341463
quietly summarize value if role == "b2024"
scalar f146 = r(mean)
display "brent_2024 = " %20.6f f146
* f147 = gap_2024; expected 3.8956910569105645
scalar f147 = f146-f145
display "gap_2024 = " %20.6f f147
* f148 = days_2024; expected 246.0
quietly summarize value if role == "w2024"
scalar f148 = r(N)
display "days_2024 = " %20.6f f148
* f149 = wti_2025; expected 65.46102459016393
quietly summarize value if role == "w2025"
scalar f149 = r(mean)
display "wti_2025 = " %20.6f f149
* f150 = brent_2025; expected 69.04295081967213
quietly summarize value if role == "b2025"
scalar f150 = r(mean)
display "brent_2025 = " %20.6f f150
* f151 = gap_2025; expected 3.5819262295081984
scalar f151 = f150-f149
display "gap_2025 = " %20.6f f151
* f152 = days_2025; expected 244.0
quietly summarize value if role == "w2025"
scalar f152 = r(N)
display "days_2025 = " %20.6f f152
* f153 = wti_2026; expected 86.91884615384615
quietly summarize value if role == "w2026"
scalar f153 = r(mean)
display "wti_2026 = " %20.6f f153
* f154 = brent_2026; expected 96.65401709401709
quietly summarize value if role == "b2026"
scalar f154 = r(mean)
display "brent_2026 = " %20.6f f154
* f155 = gap_2026; expected 9.735170940170946
scalar f155 = f154-f153
display "gap_2026 = " %20.6f f155
* f156 = days_2026; expected 234.0
quietly summarize value if role == "w2026"
scalar f156 = r(N)
display "days_2026 = " %20.6f f156
