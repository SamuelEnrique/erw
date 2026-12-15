* Reprint the figures of question q201 of chain 920 from q201.csv (Stata; not run here).
* Do American homes use more electricity in December than in November, when the lights go up?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q201.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nov_2001; expected 80806694.09
quietly summarize value if role == "n2001"
assert r(N) == 1
scalar f1 = r(mean)
display "nov_2001 = " %20.6f f1
* f2 = dec_2001; expected 96184054.38
quietly summarize value if role == "d2001"
assert r(N) == 1
scalar f2 = r(mean)
display "dec_2001 = " %20.6f f2
* f3 = pct_2001; expected 19.02980992252097
scalar f3 = (f2/f1-1)*100
display "pct_2001 = " %20.6f f3
* f4 = novd_2001; expected 2693556.469666667
scalar f4 = f1*0.03333333333333333
display "novd_2001 = " %20.6f f4
* f5 = decd_2001; expected 3102711.431612903
scalar f5 = f2*0.03225806451612903
display "decd_2001 = " %20.6f f5
* f6 = pctd_2001; expected 15.190138634697714
scalar f6 = (f5/f4-1)*100
display "pctd_2001 = " %20.6f f6
* f7 = nov_2002; expected 88822303.18
quietly summarize value if role == "n2002"
assert r(N) == 1
scalar f7 = r(mean)
display "nov_2002 = " %20.6f f7
* f8 = dec_2002; expected 109266379.41
quietly summarize value if role == "d2002"
assert r(N) == 1
scalar f8 = r(mean)
display "dec_2002 = " %20.6f f8
* f9 = pct_2002; expected 23.016827416161114
scalar f9 = (f8/f7-1)*100
display "pct_2002 = " %20.6f f9
* f10 = novd_2002; expected 2960743.4393333336
scalar f10 = f7*0.03333333333333333
display "novd_2002 = " %20.6f f10
* f11 = decd_2002; expected 3524721.9164516125
scalar f11 = f8*0.03225806451612903
display "decd_2002 = " %20.6f f11
* f12 = pctd_2002; expected 19.048542660801072
scalar f12 = (f11/f10-1)*100
display "pctd_2002 = " %20.6f f12
* f13 = nov_2003; expected 86658681.48
quietly summarize value if role == "n2003"
assert r(N) == 1
scalar f13 = r(mean)
display "nov_2003 = " %20.6f f13
* f14 = dec_2003; expected 113083851.4
quietly summarize value if role == "d2003"
assert r(N) == 1
scalar f14 = r(mean)
display "dec_2003 = " %20.6f f14
* f15 = pct_2003; expected 30.493390239382624
scalar f15 = (f14/f13-1)*100
display "pct_2003 = " %20.6f f15
* f16 = novd_2003; expected 2888622.716
scalar f16 = f13*0.03333333333333333
display "novd_2003 = " %20.6f f16
* f17 = decd_2003; expected 3647866.1741935485
scalar f17 = f14*0.03225806451612903
display "decd_2003 = " %20.6f f17
* f18 = pctd_2003; expected 26.283926038112227
scalar f18 = (f17/f16-1)*100
display "pctd_2003 = " %20.6f f18
* f19 = nov_2004; expected 89649740.85
quietly summarize value if role == "n2004"
assert r(N) == 1
scalar f19 = r(mean)
display "nov_2004 = " %20.6f f19
* f20 = dec_2004; expected 113956431.53
quietly summarize value if role == "d2004"
assert r(N) == 1
scalar f20 = r(mean)
display "dec_2004 = " %20.6f f20
* f21 = pct_2004; expected 27.112951414627553
scalar f21 = (f20/f19-1)*100
display "pct_2004 = " %20.6f f21
* f22 = novd_2004; expected 2988324.695
scalar f22 = f19*0.03333333333333333
display "novd_2004 = " %20.6f f22
* f23 = decd_2004; expected 3676013.9203225807
scalar f23 = f20*0.03225806451612903
display "decd_2004 = " %20.6f f23
* f24 = pctd_2004; expected 23.01253362705893
scalar f24 = (f23/f22-1)*100
display "pctd_2004 = " %20.6f f24
* f25 = nov_2005; expected 91686571.28
quietly summarize value if role == "n2005"
assert r(N) == 1
scalar f25 = r(mean)
display "nov_2005 = " %20.6f f25
* f26 = dec_2005; expected 120177221.49
quietly summarize value if role == "d2005"
assert r(N) == 1
scalar f26 = r(mean)
display "dec_2005 = " %20.6f f26
* f27 = pct_2005; expected 31.073961881498334
scalar f27 = (f26/f25-1)*100
display "pct_2005 = " %20.6f f27
* f28 = novd_2005; expected 3056219.0426666667
scalar f28 = f25*0.03333333333333333
display "novd_2005 = " %20.6f f28
* f29 = decd_2005; expected 3876684.564193548
scalar f29 = f26*0.03225806451612903
display "decd_2005 = " %20.6f f29
* f30 = pctd_2005; expected 26.84576956274032
scalar f30 = (f29/f28-1)*100
display "pctd_2005 = " %20.6f f30
* f31 = nov_2006; expected 94842851.18
quietly summarize value if role == "n2006"
assert r(N) == 1
scalar f31 = r(mean)
display "nov_2006 = " %20.6f f31
* f32 = dec_2006; expected 114881598.82
quietly summarize value if role == "d2006"
assert r(N) == 1
scalar f32 = r(mean)
display "dec_2006 = " %20.6f f32
* f33 = pct_2006; expected 21.128369076514698
scalar f33 = (f32/f31-1)*100
display "pct_2006 = " %20.6f f33
* f34 = novd_2006; expected 3161428.3726666667
scalar f34 = f31*0.03333333333333333
display "novd_2006 = " %20.6f f34
* f35 = decd_2006; expected 3705858.0264516124
scalar f35 = f32*0.03225806451612903
display "decd_2006 = " %20.6f f35
* f36 = pctd_2006; expected 17.221002332111013
scalar f36 = (f35/f34-1)*100
display "pctd_2006 = " %20.6f f36
* f37 = nov_2007; expected 95904830.59
quietly summarize value if role == "n2007"
assert r(N) == 1
scalar f37 = r(mean)
display "nov_2007 = " %20.6f f37
* f38 = dec_2007; expected 117407954.58
quietly summarize value if role == "d2007"
assert r(N) == 1
scalar f38 = r(mean)
display "dec_2007 = " %20.6f f38
* f39 = pct_2007; expected 22.421314815650305
scalar f39 = (f38/f37-1)*100
display "pct_2007 = " %20.6f f39
* f40 = novd_2007; expected 3196827.6863333336
scalar f40 = f37*0.03333333333333333
display "novd_2007 = " %20.6f f40
* f41 = decd_2007; expected 3787353.373548387
scalar f41 = f38*0.03225806451612903
display "decd_2007 = " %20.6f f41
* f42 = pctd_2007; expected 18.472240144177697
scalar f42 = (f41/f40-1)*100
display "pctd_2007 = " %20.6f f42
* f43 = nov_2008; expected 95766492.48
quietly summarize value if role == "n2008"
assert r(N) == 1
scalar f43 = r(mean)
display "nov_2008 = " %20.6f f43
* f44 = dec_2008; expected 125195490.51
quietly summarize value if role == "d2008"
assert r(N) == 1
scalar f44 = r(mean)
display "dec_2008 = " %20.6f f44
* f45 = pct_2008; expected 30.729952896777533
scalar f45 = (f44/f43-1)*100
display "pct_2008 = " %20.6f f45
* f46 = novd_2008; expected 3192216.416
scalar f46 = f43*0.03333333333333333
display "novd_2008 = " %20.6f f46
* f47 = decd_2008; expected 4038564.21
scalar f47 = f44*0.03225806451612903
display "decd_2008 = " %20.6f f47
* f48 = pctd_2008; expected 26.512857642042764
scalar f48 = (f47/f46-1)*100
display "pctd_2008 = " %20.6f f48
* f49 = nov_2009; expected 93027978.12
quietly summarize value if role == "n2009"
assert r(N) == 1
scalar f49 = r(mean)
display "nov_2009 = " %20.6f f49
* f50 = dec_2009; expected 124013231.23
quietly summarize value if role == "d2009"
assert r(N) == 1
scalar f50 = r(mean)
display "dec_2009 = " %20.6f f50
* f51 = pct_2009; expected 33.307456247228174
scalar f51 = (f50/f49-1)*100
display "pct_2009 = " %20.6f f51
* f52 = novd_2009; expected 3100932.6040000003
scalar f52 = f49*0.03333333333333333
display "novd_2009 = " %20.6f f52
* f53 = decd_2009; expected 4000426.813870968
scalar f53 = f50*0.03225806451612903
display "decd_2009 = " %20.6f f53
* f54 = pctd_2009; expected 29.007215723124034
scalar f54 = (f53/f52-1)*100
display "pctd_2009 = " %20.6f f54
* f55 = nov_2010; expected 93166138.73
quietly summarize value if role == "n2010"
assert r(N) == 1
scalar f55 = r(mean)
display "nov_2010 = " %20.6f f55
* f56 = dec_2010; expected 130013884.15
quietly summarize value if role == "d2010"
assert r(N) == 1
scalar f56 = r(mean)
display "dec_2010 = " %20.6f f56
* f57 = pct_2010; expected 39.55057698246629
scalar f57 = (f56/f55-1)*100
display "pct_2010 = " %20.6f f57
* f58 = novd_2010; expected 3105537.9576666667
scalar f58 = f55*0.03333333333333333
display "novd_2010 = " %20.6f f58
* f59 = decd_2010; expected 4193996.262903226
scalar f59 = f56*0.03225806451612903
display "decd_2010 = " %20.6f f59
* f60 = pctd_2010; expected 35.04894546690287
scalar f60 = (f59/f58-1)*100
display "pctd_2010 = " %20.6f f60
* f61 = nov_2011; expected 93220496.02
quietly summarize value if role == "n2011"
assert r(N) == 1
scalar f61 = r(mean)
display "nov_2011 = " %20.6f f61
* f62 = dec_2011; expected 116341023.12
quietly summarize value if role == "d2011"
assert r(N) == 1
scalar f62 = r(mean)
display "dec_2011 = " %20.6f f62
* f63 = pct_2011; expected 24.801978199128662
scalar f63 = (f62/f61-1)*100
display "pct_2011 = " %20.6f f63
* f64 = novd_2011; expected 3107349.867333333
scalar f64 = f61*0.03333333333333333
display "novd_2011 = " %20.6f f64
* f65 = decd_2011; expected 3752936.229677419
scalar f65 = f62*0.03225806451612903
display "decd_2011 = " %20.6f f65
* f66 = pctd_2011; expected 20.776107934640642
scalar f66 = (f65/f64-1)*100
display "pctd_2011 = " %20.6f f66
* f67 = nov_2012; expected 97155231.95
quietly summarize value if role == "n2012"
assert r(N) == 1
scalar f67 = r(mean)
display "nov_2012 = " %20.6f f67
* f68 = dec_2012; expected 114187602.11
quietly summarize value if role == "d2012"
assert r(N) == 1
scalar f68 = r(mean)
display "dec_2012 = " %20.6f f68
* f69 = pct_2012; expected 17.531088978065057
scalar f69 = (f68/f67-1)*100
display "pct_2012 = " %20.6f f69
* f70 = novd_2012; expected 3238507.731666667
scalar f70 = f67*0.03333333333333333
display "novd_2012 = " %20.6f f70
* f71 = decd_2012; expected 3683471.0358064515
scalar f71 = f68*0.03225806451612903
display "decd_2012 = " %20.6f f71
* f72 = pctd_2012; expected 13.739763527159731
scalar f72 = (f71/f70-1)*100
display "pctd_2012 = " %20.6f f72
* f73 = nov_2013; expected 97904015.94
quietly summarize value if role == "n2013"
assert r(N) == 1
scalar f73 = r(mean)
display "nov_2013 = " %20.6f f73
* f74 = dec_2013; expected 128966060.76
quietly summarize value if role == "d2013"
assert r(N) == 1
scalar f74 = r(mean)
display "dec_2013 = " %20.6f f74
* f75 = pct_2013; expected 31.727038489448933
scalar f75 = (f74/f73-1)*100
display "pct_2013 = " %20.6f f75
* f76 = novd_2013; expected 3263467.198
scalar f76 = f73*0.03333333333333333
display "novd_2013 = " %20.6f f76
* f77 = decd_2013; expected 4160195.5083870967
scalar f77 = f74*0.03225806451612903
display "decd_2013 = " %20.6f f77
* f78 = pctd_2013; expected 27.47777918333767
scalar f78 = (f77/f76-1)*100
display "pctd_2013 = " %20.6f f78
* f79 = nov_2014; expected 99485771.05
quietly summarize value if role == "n2014"
assert r(N) == 1
scalar f79 = r(mean)
display "nov_2014 = " %20.6f f79
* f80 = dec_2014; expected 120800620.15
quietly summarize value if role == "d2014"
assert r(N) == 1
scalar f80 = r(mean)
display "dec_2014 = " %20.6f f80
* f81 = pct_2014; expected 21.425022769625524
scalar f81 = (f80/f79-1)*100
display "pct_2014 = " %20.6f f81
* f82 = novd_2014; expected 3316192.368333333
scalar f82 = f79*0.03333333333333333
display "novd_2014 = " %20.6f f82
* f83 = decd_2014; expected 3896794.1983870966
scalar f83 = f80*0.03225806451612903
display "decd_2014 = " %20.6f f83
* f84 = pctd_2014; expected 17.50808655125049
scalar f84 = (f83/f82-1)*100
display "pctd_2014 = " %20.6f f84
* f85 = nov_2015; expected 92677749.22
quietly summarize value if role == "n2015"
assert r(N) == 1
scalar f85 = r(mean)
display "nov_2015 = " %20.6f f85
* f86 = dec_2015; expected 111670436.89
quietly summarize value if role == "d2015"
assert r(N) == 1
scalar f86 = r(mean)
display "dec_2015 = " %20.6f f86
* f87 = pct_2015; expected 20.493255209419093
scalar f87 = (f86/f85-1)*100
display "pct_2015 = " %20.6f f87
* f88 = novd_2015; expected 3089258.3073333334
scalar f88 = f85*0.03333333333333333
display "novd_2015 = " %20.6f f88
* f89 = decd_2015; expected 3602272.1577419355
scalar f89 = f86*0.03225806451612903
display "decd_2015 = " %20.6f f89
* f90 = pctd_2015; expected 16.60637600911523
scalar f90 = (f89/f88-1)*100
display "pctd_2015 = " %20.6f f90
* f91 = nov_2016; expected 93244091.26
quietly summarize value if role == "n2016"
assert r(N) == 1
scalar f91 = r(mean)
display "nov_2016 = " %20.6f f91
* f92 = dec_2016; expected 121280855.51
quietly summarize value if role == "d2016"
assert r(N) == 1
scalar f92 = r(mean)
display "dec_2016 = " %20.6f f92
* f93 = pct_2016; expected 30.06814037344505
scalar f93 = (f92/f91-1)*100
display "pct_2016 = " %20.6f f93
* f94 = novd_2016; expected 3108136.3753333334
scalar f94 = f91*0.03333333333333333
display "novd_2016 = " %20.6f f94
* f95 = decd_2016; expected 3912285.6616129032
scalar f95 = f92*0.03225806451612903
display "decd_2016 = " %20.6f f95
* f96 = pctd_2016; expected 25.87239390978553
scalar f96 = (f95/f94-1)*100
display "pctd_2016 = " %20.6f f96
* f97 = nov_2017; expected 98320565.49
quietly summarize value if role == "n2017"
assert r(N) == 1
scalar f97 = r(mean)
display "nov_2017 = " %20.6f f97
* f98 = dec_2017; expected 122004616.58
quietly summarize value if role == "d2017"
assert r(N) == 1
scalar f98 = r(mean)
display "dec_2017 = " %20.6f f98
* f99 = pct_2017; expected 24.088603408621424
scalar f99 = (f98/f97-1)*100
display "pct_2017 = " %20.6f f99
* f100 = novd_2017; expected 3277352.1829999997
scalar f100 = f97*0.03333333333333333
display "novd_2017 = " %20.6f f100
* f101 = decd_2017; expected 3935632.792903226
scalar f101 = f98*0.03225806451612903
display "decd_2017 = " %20.6f f101
* f102 = pctd_2017; expected 20.085745234149787
scalar f102 = (f101/f100-1)*100
display "pctd_2017 = " %20.6f f102
* f103 = nov_2018; expected 103789956.5
quietly summarize value if role == "n2018"
assert r(N) == 1
scalar f103 = r(mean)
display "nov_2018 = " %20.6f f103
* f104 = dec_2018; expected 123180403.74
quietly summarize value if role == "d2018"
assert r(N) == 1
scalar f104 = r(mean)
display "dec_2018 = " %20.6f f104
* f105 = pct_2018; expected 18.682392684112937
scalar f105 = (f104/f103-1)*100
display "pct_2018 = " %20.6f f105
* f106 = novd_2018; expected 3459665.216666667
scalar f106 = f103*0.03333333333333333
display "novd_2018 = " %20.6f f106
* f107 = decd_2018; expected 3973561.4109677416
scalar f107 = f104*0.03225806451612903
display "decd_2018 = " %20.6f f107
* f108 = pctd_2018; expected 14.853928403980255
scalar f108 = (f107/f106-1)*100
display "pctd_2018 = " %20.6f f108
* f109 = nov_2019; expected 102452922.08
quietly summarize value if role == "n2019"
assert r(N) == 1
scalar f109 = r(mean)
display "nov_2019 = " %20.6f f109
* f110 = dec_2019; expected 121078076.64
quietly summarize value if role == "d2019"
assert r(N) == 1
scalar f110 = r(mean)
display "dec_2019 = " %20.6f f110
* f111 = pct_2019; expected 18.179232160363966
scalar f111 = (f110/f109-1)*100
display "pct_2019 = " %20.6f f111
* f112 = novd_2019; expected 3415097.4026666665
scalar f112 = f109*0.03333333333333333
display "novd_2019 = " %20.6f f112
* f113 = decd_2019; expected 3905744.4077419355
scalar f113 = f110*0.03225806451612903
display "decd_2019 = " %20.6f f113
* f114 = pctd_2019; expected 14.366998864868364
scalar f114 = (f113/f112-1)*100
display "pctd_2019 = " %20.6f f114
* f115 = nov_2020; expected 99660936.54
quietly summarize value if role == "n2020"
assert r(N) == 1
scalar f115 = r(mean)
display "nov_2020 = " %20.6f f115
* f116 = dec_2020; expected 129760758.34
quietly summarize value if role == "d2020"
assert r(N) == 1
scalar f116 = r(mean)
display "dec_2020 = " %20.6f f116
* f117 = pct_2020; expected 30.202226514216136
scalar f117 = (f116/f115-1)*100
display "pct_2020 = " %20.6f f117
* f118 = novd_2020; expected 3322031.2180000003
scalar f118 = f115*0.03333333333333333
display "novd_2020 = " %20.6f f118
* f119 = decd_2020; expected 4185830.9141935483
scalar f119 = f116*0.03225806451612903
display "decd_2020 = " %20.6f f119
* f120 = pctd_2020; expected 26.002154691176884
scalar f120 = (f119/f118-1)*100
display "pctd_2020 = " %20.6f f120
* f121 = nov_2021; expected 100590966.39
quietly summarize value if role == "n2021"
assert r(N) == 1
scalar f121 = r(mean)
display "nov_2021 = " %20.6f f121
* f122 = dec_2021; expected 117695505.09
quietly summarize value if role == "d2021"
assert r(N) == 1
scalar f122 = r(mean)
display "dec_2021 = " %20.6f f122
* f123 = pct_2021; expected 17.004050476743803
scalar f123 = (f122/f121-1)*100
display "pct_2021 = " %20.6f f123
* f124 = novd_2021; expected 3353032.213
scalar f124 = f121*0.03333333333333333
display "novd_2021 = " %20.6f f124
* f125 = decd_2021; expected 3796629.1964516127
scalar f125 = f122*0.03225806451612903
display "decd_2021 = " %20.6f f125
* f126 = pctd_2021; expected 13.229726267816577
scalar f126 = (f125/f124-1)*100
display "pctd_2021 = " %20.6f f126
* f127 = nov_2022; expected 103152077.73
quietly summarize value if role == "n2022"
assert r(N) == 1
scalar f127 = r(mean)
display "nov_2022 = " %20.6f f127
* f128 = dec_2022; expected 131401702.48
quietly summarize value if role == "d2022"
assert r(N) == 1
scalar f128 = r(mean)
display "dec_2022 = " %20.6f f128
* f129 = pct_2022; expected 27.38638461936098
scalar f129 = (f128/f127-1)*100
display "pct_2022 = " %20.6f f129
* f130 = novd_2022; expected 3438402.591
scalar f130 = f127*0.03333333333333333
display "novd_2022 = " %20.6f f130
* f131 = decd_2022; expected 4238764.596129032
scalar f131 = f128*0.03225806451612903
display "decd_2022 = " %20.6f f131
* f132 = pctd_2022; expected 23.277146405833182
scalar f132 = (f131/f130-1)*100
display "pctd_2022 = " %20.6f f132
* f133 = nov_2023; expected 101906587.39
quietly summarize value if role == "n2023"
assert r(N) == 1
scalar f133 = r(mean)
display "nov_2023 = " %20.6f f133
* f134 = dec_2023; expected 118916960.42
quietly summarize value if role == "d2023"
assert r(N) == 1
scalar f134 = r(mean)
display "dec_2023 = " %20.6f f134
* f135 = pct_2023; expected 16.692123115555546
scalar f135 = (f134/f133-1)*100
display "pct_2023 = " %20.6f f135
* f136 = novd_2023; expected 3396886.246333333
scalar f136 = f133*0.03333333333333333
display "novd_2023 = " %20.6f f136
* f137 = decd_2023; expected 3836030.9812903227
scalar f137 = f134*0.03225806451612903
display "decd_2023 = " %20.6f f137
* f138 = pctd_2023; expected 12.92786107956989
scalar f138 = (f137/f136-1)*100
display "pctd_2023 = " %20.6f f138
* f139 = nov_2024; expected 98781892.53
quietly summarize value if role == "n2024"
assert r(N) == 1
scalar f139 = r(mean)
display "nov_2024 = " %20.6f f139
* f140 = dec_2024; expected 125503723.72
quietly summarize value if role == "d2024"
assert r(N) == 1
scalar f140 = r(mean)
display "dec_2024 = " %20.6f f140
* f141 = pct_2024; expected 27.051345652124038
scalar f141 = (f140/f139-1)*100
display "pct_2024 = " %20.6f f141
* f142 = novd_2024; expected 3292729.751
scalar f142 = f139*0.03333333333333333
display "novd_2024 = " %20.6f f142
* f143 = decd_2024; expected 4048507.2167741936
scalar f143 = f140*0.03225806451612903
display "decd_2024 = " %20.6f f143
* f144 = pctd_2024; expected 22.9529151472168
scalar f144 = (f143/f142-1)*100
display "pctd_2024 = " %20.6f f144
* f145 = nov_2025; expected 101311097.36
quietly summarize value if role == "n2025"
assert r(N) == 1
scalar f145 = r(mean)
display "nov_2025 = " %20.6f f145
* f146 = dec_2025; expected 130788676.5
quietly summarize value if role == "d2025"
assert r(N) == 1
scalar f146 = r(mean)
display "dec_2025 = " %20.6f f146
* f147 = pct_2025; expected 29.096100928858792
scalar f147 = (f146/f145-1)*100
display "pct_2025 = " %20.6f f147
* f148 = novd_2025; expected 3377036.5786666665
scalar f148 = f145*0.03333333333333333
display "novd_2025 = " %20.6f f148
* f149 = decd_2025; expected 4218989.564516129
scalar f149 = f146*0.03225806451612903
display "decd_2025 = " %20.6f f149
* f150 = pctd_2025; expected 24.93171057631496
scalar f150 = (f149/f148-1)*100
display "pctd_2025 = " %20.6f f150
