* Reprint the figures of question q415 of chain 920 from q415.csv (Stata; not run here).
* What do companies pay for wind and solar power on long contracts, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q415.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pm_wind_1996; expected 6714.673482
quietly summarize value if role == "pm_wind_1996"
scalar f1 = r(sum)
display "pm_wind_1996 = " %20.6f f1
* f2 = mw_wind_1996; expected 132.32999999999998
quietly summarize value if role == "m_wind_1996"
scalar f2 = r(sum)
display "mw_wind_1996 = " %20.6f f2
* f3 = usd_wind_1996; expected 50.7418837905237
scalar f3 = f1/f2
display "usd_wind_1996 = " %20.6f f3
* f4 = n_wind_1996; expected 2.0
quietly summarize value if role == "p_wind_1996"
scalar f4 = r(N)
display "n_wind_1996 = " %20.6f f4
* f5 = pm_wind_1997; expected 13018.385325
quietly summarize value if role == "pm_wind_1997"
scalar f5 = r(sum)
display "pm_wind_1997 = " %20.6f f5
* f6 = mw_wind_1997; expected 188.25
quietly summarize value if role == "m_wind_1997"
scalar f6 = r(sum)
display "mw_wind_1997 = " %20.6f f6
* f7 = usd_wind_1997; expected 69.15476932270916
scalar f7 = f5/f6
display "usd_wind_1997 = " %20.6f f7
* f8 = n_wind_1997; expected 3.0
quietly summarize value if role == "p_wind_1997"
scalar f8 = r(N)
display "n_wind_1997 = " %20.6f f8
* f9 = pm_wind_1998; expected 7433.8119209999995
quietly summarize value if role == "pm_wind_1998"
scalar f9 = r(sum)
display "pm_wind_1998 = " %20.6f f9
* f10 = mw_wind_1998; expected 146.73
quietly summarize value if role == "m_wind_1998"
scalar f10 = r(sum)
display "mw_wind_1998 = " %20.6f f10
* f11 = usd_wind_1998; expected 50.663203986914745
scalar f11 = f9/f10
display "usd_wind_1998 = " %20.6f f11
* f12 = n_wind_1998; expected 3.0
quietly summarize value if role == "p_wind_1998"
scalar f12 = r(N)
display "n_wind_1998 = " %20.6f f12
* f13 = pm_wind_1999; expected 5641.10991
quietly summarize value if role == "pm_wind_1999"
scalar f13 = r(sum)
display "pm_wind_1999 = " %20.6f f13
* f14 = mw_wind_1999; expected 85.30000000000001
quietly summarize value if role == "m_wind_1999"
scalar f14 = r(sum)
display "mw_wind_1999 = " %20.6f f14
* f15 = usd_wind_1999; expected 66.13258980070339
scalar f15 = f13/f14
display "usd_wind_1999 = " %20.6f f15
* f16 = n_wind_1999; expected 2.0
quietly summarize value if role == "p_wind_1999"
scalar f16 = r(N)
display "n_wind_1999 = " %20.6f f16
* f17 = pm_wind_2000; expected 21076.697898
quietly summarize value if role == "pm_wind_2000"
scalar f17 = r(sum)
display "pm_wind_2000 = " %20.6f f17
* f18 = mw_wind_2000; expected 496.14
quietly summarize value if role == "m_wind_2000"
scalar f18 = r(sum)
display "mw_wind_2000 = " %20.6f f18
* f19 = usd_wind_2000; expected 42.48135183214415
scalar f19 = f17/f18
display "usd_wind_2000 = " %20.6f f19
* f20 = n_wind_2000; expected 4.0
quietly summarize value if role == "p_wind_2000"
scalar f20 = r(N)
display "n_wind_2000 = " %20.6f f20
* f21 = pm_wind_2001; expected 39440.513505
quietly summarize value if role == "pm_wind_2001"
scalar f21 = r(sum)
display "pm_wind_2001 = " %20.6f f21
* f22 = mw_wind_2001; expected 753.1
quietly summarize value if role == "m_wind_2001"
scalar f22 = r(sum)
display "mw_wind_2001 = " %20.6f f22
* f23 = usd_wind_2001; expected 52.37088501527022
scalar f23 = f21/f22
display "usd_wind_2001 = " %20.6f f23
* f24 = n_wind_2001; expected 13.0
quietly summarize value if role == "p_wind_2001"
scalar f24 = r(N)
display "n_wind_2001 = " %20.6f f24
* f25 = pm_wind_2002; expected 36960.332652
quietly summarize value if role == "pm_wind_2002"
scalar f25 = r(sum)
display "pm_wind_2002 = " %20.6f f25
* f26 = mw_wind_2002; expected 811.86
quietly summarize value if role == "m_wind_2002"
scalar f26 = r(sum)
display "mw_wind_2002 = " %20.6f f26
* f27 = usd_wind_2002; expected 45.525500273446156
scalar f27 = f25/f26
display "usd_wind_2002 = " %20.6f f27
* f28 = n_wind_2002; expected 15.0
quietly summarize value if role == "p_wind_2002"
scalar f28 = r(N)
display "n_wind_2002 = " %20.6f f28
* f29 = pm_wind_2003; expected 27364.043425
quietly summarize value if role == "pm_wind_2003"
scalar f29 = r(sum)
display "pm_wind_2003 = " %20.6f f29
* f30 = mw_wind_2003; expected 570.25
quietly summarize value if role == "m_wind_2003"
scalar f30 = r(sum)
display "mw_wind_2003 = " %20.6f f30
* f31 = usd_wind_2003; expected 47.98604721613327
scalar f31 = f29/f30
display "usd_wind_2003 = " %20.6f f31
* f32 = n_wind_2003; expected 9.0
quietly summarize value if role == "p_wind_2003"
scalar f32 = r(N)
display "n_wind_2003 = " %20.6f f32
* f33 = pm_wind_2004; expected 28389.627084000003
quietly summarize value if role == "pm_wind_2004"
scalar f33 = r(sum)
display "pm_wind_2004 = " %20.6f f33
* f34 = mw_wind_2004; expected 546.76
quietly summarize value if role == "m_wind_2004"
scalar f34 = r(sum)
display "mw_wind_2004 = " %20.6f f34
* f35 = usd_wind_2004; expected 51.92337969858805
scalar f35 = f33/f34
display "usd_wind_2004 = " %20.6f f35
* f36 = n_wind_2004; expected 13.0
quietly summarize value if role == "p_wind_2004"
scalar f36 = r(N)
display "n_wind_2004 = " %20.6f f36
* f37 = pm_wind_2005; expected 85315.73064
quietly summarize value if role == "pm_wind_2005"
scalar f37 = r(sum)
display "pm_wind_2005 = " %20.6f f37
* f38 = mw_wind_2005; expected 1642.9
quietly summarize value if role == "m_wind_2005"
scalar f38 = r(sum)
display "mw_wind_2005 = " %20.6f f38
* f39 = usd_wind_2005; expected 51.92995960801022
scalar f39 = f37/f38
display "usd_wind_2005 = " %20.6f f39
* f40 = n_wind_2005; expected 17.0
quietly summarize value if role == "p_wind_2005"
scalar f40 = r(N)
display "n_wind_2005 = " %20.6f f40
* f41 = pm_wind_2006; expected 158611.37892
quietly summarize value if role == "pm_wind_2006"
scalar f41 = r(sum)
display "pm_wind_2006 = " %20.6f f41
* f42 = mw_wind_2006; expected 2435.5
quietly summarize value if role == "m_wind_2006"
scalar f42 = r(sum)
display "mw_wind_2006 = " %20.6f f42
* f43 = usd_wind_2006; expected 65.12477065079038
scalar f43 = f41/f42
display "usd_wind_2006 = " %20.6f f43
* f44 = n_wind_2006; expected 31.0
quietly summarize value if role == "p_wind_2006"
scalar f44 = r(N)
display "n_wind_2006 = " %20.6f f44
* f45 = pm_wind_2007; expected 127533.59473
quietly summarize value if role == "pm_wind_2007"
scalar f45 = r(sum)
display "pm_wind_2007 = " %20.6f f45
* f46 = mw_wind_2007; expected 1781.3933333333334
quietly summarize value if role == "m_wind_2007"
scalar f46 = r(sum)
display "mw_wind_2007 = " %20.6f f46
* f47 = usd_wind_2007; expected 71.59204671062726
scalar f47 = f45/f46
display "usd_wind_2007 = " %20.6f f47
* f48 = n_wind_2007; expected 26.0
quietly summarize value if role == "p_wind_2007"
scalar f48 = r(N)
display "n_wind_2007 = " %20.6f f48
* f49 = pm_wind_2008; expected 326110.05578666663
quietly summarize value if role == "pm_wind_2008"
scalar f49 = r(sum)
display "pm_wind_2008 = " %20.6f f49
* f50 = mw_wind_2008; expected 3489.266666666667
quietly summarize value if role == "m_wind_2008"
scalar f50 = r(sum)
display "mw_wind_2008 = " %20.6f f50
* f51 = usd_wind_2008; expected 93.46091512638758
scalar f51 = f49/f50
display "usd_wind_2008 = " %20.6f f51
* f52 = n_wind_2008; expected 40.0
quietly summarize value if role == "p_wind_2008"
scalar f52 = r(N)
display "n_wind_2008 = " %20.6f f52
* f53 = pm_wind_2009; expected 390873.861125
quietly summarize value if role == "pm_wind_2009"
scalar f53 = r(sum)
display "pm_wind_2009 = " %20.6f f53
* f54 = mw_wind_2009; expected 4048.4
quietly summarize value if role == "m_wind_2009"
scalar f54 = r(sum)
display "mw_wind_2009 = " %20.6f f54
* f55 = usd_wind_2009; expected 96.55020776726607
scalar f55 = f53/f54
display "usd_wind_2009 = " %20.6f f55
* f56 = n_wind_2009; expected 49.0
quietly summarize value if role == "p_wind_2009"
scalar f56 = r(N)
display "n_wind_2009 = " %20.6f f56
* f57 = pm_wind_2010; expected 423643.134726
quietly summarize value if role == "pm_wind_2010"
scalar f57 = r(sum)
display "pm_wind_2010 = " %20.6f f57
* f58 = mw_wind_2010; expected 4864.84
quietly summarize value if role == "m_wind_2010"
scalar f58 = r(sum)
display "mw_wind_2010 = " %20.6f f58
* f59 = usd_wind_2010; expected 87.08264500497447
scalar f59 = f57/f58
display "usd_wind_2010 = " %20.6f f59
* f60 = n_wind_2010; expected 51.0
quietly summarize value if role == "p_wind_2010"
scalar f60 = r(N)
display "n_wind_2010 = " %20.6f f60
* f61 = pm_wind_2011; expected 272432.85982199997
quietly summarize value if role == "pm_wind_2011"
scalar f61 = r(sum)
display "pm_wind_2011 = " %20.6f f61
* f62 = mw_wind_2011; expected 4633.87
quietly summarize value if role == "m_wind_2011"
scalar f62 = r(sum)
display "mw_wind_2011 = " %20.6f f62
* f63 = usd_wind_2011; expected 58.79164927414882
scalar f63 = f61/f62
display "usd_wind_2011 = " %20.6f f63
* f64 = n_wind_2011; expected 43.0
quietly summarize value if role == "p_wind_2011"
scalar f64 = r(N)
display "n_wind_2011 = " %20.6f f64
* f65 = pm_wind_2012; expected 54107.66277
quietly summarize value if role == "pm_wind_2012"
scalar f65 = r(sum)
display "pm_wind_2012 = " %20.6f f65
* f66 = mw_wind_2012; expected 1101.3999999999999
quietly summarize value if role == "m_wind_2012"
scalar f66 = r(sum)
display "mw_wind_2012 = " %20.6f f66
* f67 = usd_wind_2012; expected 49.12626000544762
scalar f67 = f65/f66
display "usd_wind_2012 = " %20.6f f67
* f68 = n_wind_2012; expected 14.0
quietly summarize value if role == "p_wind_2012"
scalar f68 = r(N)
display "n_wind_2012 = " %20.6f f68
* f69 = pm_wind_2013; expected 182605.73324
quietly summarize value if role == "pm_wind_2013"
scalar f69 = r(sum)
display "pm_wind_2013 = " %20.6f f69
* f70 = mw_wind_2013; expected 5305.5
quietly summarize value if role == "m_wind_2013"
scalar f70 = r(sum)
display "mw_wind_2013 = " %20.6f f70
* f71 = usd_wind_2013; expected 34.41819493732919
scalar f71 = f69/f70
display "usd_wind_2013 = " %20.6f f71
* f72 = n_wind_2013; expected 36.0
quietly summarize value if role == "p_wind_2013"
scalar f72 = r(N)
display "n_wind_2013 = " %20.6f f72
* f73 = pm_wind_2014; expected 69521.018545
quietly summarize value if role == "pm_wind_2014"
scalar f73 = r(sum)
display "pm_wind_2014 = " %20.6f f73
* f74 = mw_wind_2014; expected 2154.65
quietly summarize value if role == "m_wind_2014"
scalar f74 = r(sum)
display "mw_wind_2014 = " %20.6f f74
* f75 = usd_wind_2014; expected 32.265573779964264
scalar f75 = f73/f74
display "usd_wind_2014 = " %20.6f f75
* f76 = n_wind_2014; expected 18.0
quietly summarize value if role == "p_wind_2014"
scalar f76 = r(N)
display "n_wind_2014 = " %20.6f f76
* f77 = pm_wind_2015; expected 135439.291496
quietly summarize value if role == "pm_wind_2015"
scalar f77 = r(sum)
display "pm_wind_2015 = " %20.6f f77
* f78 = mw_wind_2015; expected 3562.21
quietly summarize value if role == "m_wind_2015"
scalar f78 = r(sum)
display "mw_wind_2015 = " %20.6f f78
* f79 = usd_wind_2015; expected 38.02114179006852
scalar f79 = f77/f78
display "usd_wind_2015 = " %20.6f f79
* f80 = n_wind_2015; expected 28.0
quietly summarize value if role == "p_wind_2015"
scalar f80 = r(N)
display "n_wind_2015 = " %20.6f f80
* f81 = pm_wind_2016; expected 76040.070372
quietly summarize value if role == "pm_wind_2016"
scalar f81 = r(sum)
display "pm_wind_2016 = " %20.6f f81
* f82 = mw_wind_2016; expected 2497.68
quietly summarize value if role == "m_wind_2016"
scalar f82 = r(sum)
display "mw_wind_2016 = " %20.6f f82
* f83 = usd_wind_2016; expected 30.444280441049298
scalar f83 = f81/f82
display "usd_wind_2016 = " %20.6f f83
* f84 = n_wind_2016; expected 22.0
quietly summarize value if role == "p_wind_2016"
scalar f84 = r(N)
display "n_wind_2016 = " %20.6f f84
* f85 = pm_wind_2017; expected 93087.75809049999
quietly summarize value if role == "pm_wind_2017"
scalar f85 = r(sum)
display "pm_wind_2017 = " %20.6f f85
* f86 = mw_wind_2017; expected 3773.705
quietly summarize value if role == "m_wind_2017"
scalar f86 = r(sum)
display "mw_wind_2017 = " %20.6f f86
* f87 = usd_wind_2017; expected 24.66747085172264
scalar f87 = f85/f86
display "usd_wind_2017 = " %20.6f f87
* f88 = n_wind_2017; expected 33.0
quietly summarize value if role == "p_wind_2017"
scalar f88 = r(N)
display "n_wind_2017 = " %20.6f f88
* f89 = pm_wind_2018; expected 65238.553282
quietly summarize value if role == "pm_wind_2018"
scalar f89 = r(sum)
display "pm_wind_2018 = " %20.6f f89
* f90 = mw_wind_2018; expected 3080.49
quietly summarize value if role == "m_wind_2018"
scalar f90 = r(sum)
display "mw_wind_2018 = " %20.6f f90
* f91 = usd_wind_2018; expected 21.17797924421115
scalar f91 = f89/f90
display "usd_wind_2018 = " %20.6f f91
* f92 = n_wind_2018; expected 21.0
quietly summarize value if role == "p_wind_2018"
scalar f92 = r(N)
display "n_wind_2018 = " %20.6f f92
* f93 = pm_wind_2019; expected 111536.354234
quietly summarize value if role == "pm_wind_2019"
scalar f93 = r(sum)
display "pm_wind_2019 = " %20.6f f93
* f94 = mw_wind_2019; expected 4078.22
quietly summarize value if role == "m_wind_2019"
scalar f94 = r(sum)
display "mw_wind_2019 = " %20.6f f94
* f95 = usd_wind_2019; expected 27.349273514915822
scalar f95 = f93/f94
display "usd_wind_2019 = " %20.6f f95
* f96 = n_wind_2019; expected 28.0
quietly summarize value if role == "p_wind_2019"
scalar f96 = r(N)
display "n_wind_2019 = " %20.6f f96
* f97 = pm_wind_2020; expected 74938.46861858058
quietly summarize value if role == "pm_wind_2020"
scalar f97 = r(sum)
display "pm_wind_2020 = " %20.6f f97
* f98 = mw_wind_2020; expected 2502.2299999999996
quietly summarize value if role == "m_wind_2020"
scalar f98 = r(sum)
display "mw_wind_2020 = " %20.6f f98
* f99 = usd_wind_2020; expected 29.948673230910263
scalar f99 = f97/f98
display "usd_wind_2020 = " %20.6f f99
* f100 = n_wind_2020; expected 18.0
quietly summarize value if role == "p_wind_2020"
scalar f100 = r(N)
display "n_wind_2020 = " %20.6f f100
* f101 = pm_wind_2021; expected 48410.77101
quietly summarize value if role == "pm_wind_2021"
scalar f101 = r(sum)
display "pm_wind_2021 = " %20.6f f101
* f102 = mw_wind_2021; expected 1850.1
quietly summarize value if role == "m_wind_2021"
scalar f102 = r(sum)
display "mw_wind_2021 = " %20.6f f102
* f103 = usd_wind_2021; expected 26.166569920544834
scalar f103 = f101/f102
display "usd_wind_2021 = " %20.6f f103
* f104 = n_wind_2021; expected 12.0
quietly summarize value if role == "p_wind_2021"
scalar f104 = r(N)
display "n_wind_2021 = " %20.6f f104
* f105 = pm_wind_2022; expected 107939.2739788
quietly summarize value if role == "pm_wind_2022"
scalar f105 = r(sum)
display "pm_wind_2022 = " %20.6f f105
* f106 = mw_wind_2022; expected 3397.458
quietly summarize value if role == "m_wind_2022"
scalar f106 = r(sum)
display "mw_wind_2022 = " %20.6f f106
* f107 = usd_wind_2022; expected 31.770598482394778
scalar f107 = f105/f106
display "usd_wind_2022 = " %20.6f f107
* f108 = n_wind_2022; expected 16.0
quietly summarize value if role == "p_wind_2022"
scalar f108 = r(N)
display "n_wind_2022 = " %20.6f f108
* f109 = pm_wind_2023; expected 63862.165016000006
quietly summarize value if role == "pm_wind_2023"
scalar f109 = r(sum)
display "pm_wind_2023 = " %20.6f f109
* f110 = mw_wind_2023; expected 1171.29
quietly summarize value if role == "m_wind_2023"
scalar f110 = r(sum)
display "mw_wind_2023 = " %20.6f f110
* f111 = usd_wind_2023; expected 54.5229319946384
scalar f111 = f109/f110
display "usd_wind_2023 = " %20.6f f111
* f112 = n_wind_2023; expected 14.0
quietly summarize value if role == "p_wind_2023"
scalar f112 = r(N)
display "n_wind_2023 = " %20.6f f112
* f113 = pm_wind_2024; expected 75541.1791
quietly summarize value if role == "pm_wind_2024"
scalar f113 = r(sum)
display "pm_wind_2024 = " %20.6f f113
* f114 = mw_wind_2024; expected 1055.0
quietly summarize value if role == "m_wind_2024"
scalar f114 = r(sum)
display "mw_wind_2024 = " %20.6f f114
* f115 = usd_wind_2024; expected 71.6030133649289
scalar f115 = f113/f114
display "usd_wind_2024 = " %20.6f f115
* f116 = n_wind_2024; expected 5.0
quietly summarize value if role == "p_wind_2024"
scalar f116 = r(N)
display "n_wind_2024 = " %20.6f f116
* f117 = pm_wind_2025; expected 7213.321
quietly summarize value if role == "pm_wind_2025"
scalar f117 = r(sum)
display "pm_wind_2025 = " %20.6f f117
* f118 = mw_wind_2025; expected 170.0
quietly summarize value if role == "m_wind_2025"
scalar f118 = r(sum)
display "mw_wind_2025 = " %20.6f f118
* f119 = usd_wind_2025; expected 42.4313
scalar f119 = f117/f118
display "usd_wind_2025 = " %20.6f f119
* f120 = n_wind_2025; expected 1.0
quietly summarize value if role == "p_wind_2025"
scalar f120 = r(N)
display "n_wind_2025 = " %20.6f f120
* f121 = pm_solar_2006; expected 1964.9259000000002
quietly summarize value if role == "pm_solar_2006"
scalar f121 = r(sum)
display "pm_solar_2006 = " %20.6f f121
* f122 = mw_solar_2006; expected 7.0
quietly summarize value if role == "m_solar_2006"
scalar f122 = r(sum)
display "mw_solar_2006 = " %20.6f f122
* f123 = usd_solar_2006; expected 280.7037
scalar f123 = f121/f122
display "usd_solar_2006 = " %20.6f f123
* f124 = n_solar_2006; expected 1.0
quietly summarize value if role == "p_solar_2006"
scalar f124 = r(N)
display "n_solar_2006 = " %20.6f f124
* f125 = pm_solar_2007; expected 1265.925
quietly summarize value if role == "pm_solar_2007"
scalar f125 = r(sum)
display "pm_solar_2007 = " %20.6f f125
* f126 = mw_solar_2007; expected 5.0
quietly summarize value if role == "m_solar_2007"
scalar f126 = r(sum)
display "mw_solar_2007 = " %20.6f f126
* f127 = usd_solar_2007; expected 253.185
scalar f127 = f125/f126
display "usd_solar_2007 = " %20.6f f127
* f128 = n_solar_2007; expected 1.0
quietly summarize value if role == "p_solar_2007"
scalar f128 = r(N)
display "n_solar_2007 = " %20.6f f128
* f129 = pm_solar_2008; expected 127119.556
quietly summarize value if role == "pm_solar_2008"
scalar f129 = r(sum)
display "pm_solar_2008 = " %20.6f f129
* f130 = mw_solar_2008; expected 770.0
quietly summarize value if role == "m_solar_2008"
scalar f130 = r(sum)
display "mw_solar_2008 = " %20.6f f130
* f131 = usd_solar_2008; expected 165.09033246753248
scalar f131 = f129/f130
display "usd_solar_2008 = " %20.6f f131
* f132 = n_solar_2008; expected 3.0
quietly summarize value if role == "p_solar_2008"
scalar f132 = r(N)
display "n_solar_2008 = " %20.6f f132
* f133 = pm_solar_2009; expected 195409.080268
quietly summarize value if role == "pm_solar_2009"
scalar f133 = r(sum)
display "pm_solar_2009 = " %20.6f f133
* f134 = mw_solar_2009; expected 1029.68
quietly summarize value if role == "m_solar_2009"
scalar f134 = r(sum)
display "mw_solar_2009 = " %20.6f f134
* f135 = usd_solar_2009; expected 189.7765133517209
scalar f135 = f133/f134
display "usd_solar_2009 = " %20.6f f135
* f136 = n_solar_2009; expected 16.0
quietly summarize value if role == "p_solar_2009"
scalar f136 = r(N)
display "n_solar_2009 = " %20.6f f136
* f137 = pm_solar_2010; expected 272796.496085
quietly summarize value if role == "pm_solar_2010"
scalar f137 = r(sum)
display "pm_solar_2010 = " %20.6f f137
* f138 = mw_solar_2010; expected 1753.45
quietly summarize value if role == "m_solar_2010"
scalar f138 = r(sum)
display "mw_solar_2010 = " %20.6f f138
* f139 = usd_solar_2010; expected 155.57700309960362
scalar f139 = f137/f138
display "usd_solar_2010 = " %20.6f f139
* f140 = n_solar_2010; expected 31.0
quietly summarize value if role == "p_solar_2010"
scalar f140 = r(N)
display "n_solar_2010 = " %20.6f f140
* f141 = pm_solar_2011; expected 227206.93959999998
quietly summarize value if role == "pm_solar_2011"
scalar f141 = r(sum)
display "pm_solar_2011 = " %20.6f f141
* f142 = mw_solar_2011; expected 1811.0
quietly summarize value if role == "m_solar_2011"
scalar f142 = r(sum)
display "mw_solar_2011 = " %20.6f f142
* f143 = usd_solar_2011; expected 125.45938133627828
scalar f143 = f141/f142
display "usd_solar_2011 = " %20.6f f143
* f144 = n_solar_2011; expected 21.0
quietly summarize value if role == "p_solar_2011"
scalar f144 = r(N)
display "n_solar_2011 = " %20.6f f144
* f145 = pm_solar_2012; expected 107248.97484
quietly summarize value if role == "pm_solar_2012"
scalar f145 = r(sum)
display "pm_solar_2012 = " %20.6f f145
* f146 = mw_solar_2012; expected 1112.8
quietly summarize value if role == "m_solar_2012"
scalar f146 = r(sum)
display "mw_solar_2012 = " %20.6f f146
* f147 = usd_solar_2012; expected 96.37758342918764
scalar f147 = f145/f146
display "usd_solar_2012 = " %20.6f f147
* f148 = n_solar_2012; expected 19.0
quietly summarize value if role == "p_solar_2012"
scalar f148 = r(N)
display "n_solar_2012 = " %20.6f f148
* f149 = pm_solar_2013; expected 55343.8281998
quietly summarize value if role == "pm_solar_2013"
scalar f149 = r(sum)
display "pm_solar_2013 = " %20.6f f149
* f150 = mw_solar_2013; expected 708.114
quietly summarize value if role == "m_solar_2013"
scalar f150 = r(sum)
display "mw_solar_2013 = " %20.6f f150
* f151 = usd_solar_2013; expected 78.15666432212892
scalar f151 = f149/f150
display "usd_solar_2013 = " %20.6f f151
* f152 = n_solar_2013; expected 24.0
quietly summarize value if role == "p_solar_2013"
scalar f152 = r(N)
display "n_solar_2013 = " %20.6f f152
* f153 = pm_solar_2014; expected 138196.611648
quietly summarize value if role == "pm_solar_2014"
scalar f153 = r(sum)
display "pm_solar_2014 = " %20.6f f153
* f154 = mw_solar_2014; expected 2232.216
quietly summarize value if role == "m_solar_2014"
scalar f154 = r(sum)
display "mw_solar_2014 = " %20.6f f154
* f155 = usd_solar_2014; expected 61.910053349675835
scalar f155 = f153/f154
display "usd_solar_2014 = " %20.6f f155
* f156 = n_solar_2014; expected 43.0
quietly summarize value if role == "p_solar_2014"
scalar f156 = r(N)
display "n_solar_2014 = " %20.6f f156
* f157 = pm_solar_2015; expected 184936.5412272
quietly summarize value if role == "pm_solar_2015"
scalar f157 = r(sum)
display "pm_solar_2015 = " %20.6f f157
* f158 = mw_solar_2015; expected 3619.317
quietly summarize value if role == "m_solar_2015"
scalar f158 = r(sum)
display "mw_solar_2015 = " %20.6f f158
* f159 = usd_solar_2015; expected 51.09708302069148
scalar f159 = f157/f158
display "usd_solar_2015 = " %20.6f f159
* f160 = n_solar_2015; expected 60.0
quietly summarize value if role == "p_solar_2015"
scalar f160 = r(N)
display "n_solar_2015 = " %20.6f f160
* f161 = pm_solar_2016; expected 63230.422768
quietly summarize value if role == "pm_solar_2016"
scalar f161 = r(sum)
display "pm_solar_2016 = " %20.6f f161
* f162 = mw_solar_2016; expected 1501.26
quietly summarize value if role == "m_solar_2016"
scalar f162 = r(sum)
display "mw_solar_2016 = " %20.6f f162
* f163 = usd_solar_2016; expected 42.118235860543805
scalar f163 = f161/f162
display "usd_solar_2016 = " %20.6f f163
* f164 = n_solar_2016; expected 25.0
quietly summarize value if role == "p_solar_2016"
scalar f164 = r(N)
display "n_solar_2016 = " %20.6f f164
* f165 = pm_solar_2017; expected 113926.8086214
quietly summarize value if role == "pm_solar_2017"
scalar f165 = r(sum)
display "pm_solar_2017 = " %20.6f f165
* f166 = mw_solar_2017; expected 2803.93
quietly summarize value if role == "m_solar_2017"
scalar f166 = r(sum)
display "mw_solar_2017 = " %20.6f f166
* f167 = usd_solar_2017; expected 40.631117260915936
scalar f167 = f165/f166
display "usd_solar_2017 = " %20.6f f167
* f168 = n_solar_2017; expected 48.0
quietly summarize value if role == "p_solar_2017"
scalar f168 = r(N)
display "n_solar_2017 = " %20.6f f168
* f169 = pm_solar_2018; expected 139351.7858001658
quietly summarize value if role == "pm_solar_2018"
scalar f169 = r(sum)
display "pm_solar_2018 = " %20.6f f169
* f170 = mw_solar_2018; expected 4693.0994815
quietly summarize value if role == "m_solar_2018"
scalar f170 = r(sum)
display "mw_solar_2018 = " %20.6f f170
* f171 = usd_solar_2018; expected 29.692911123977797
scalar f171 = f169/f170
display "usd_solar_2018 = " %20.6f f171
* f172 = n_solar_2018; expected 62.0
quietly summarize value if role == "p_solar_2018"
scalar f172 = r(N)
display "n_solar_2018 = " %20.6f f172
* f173 = pm_solar_2019; expected 129054.2549149146
quietly summarize value if role == "pm_solar_2019"
scalar f173 = r(sum)
display "pm_solar_2019 = " %20.6f f173
* f174 = mw_solar_2019; expected 5117.7276923
quietly summarize value if role == "m_solar_2019"
scalar f174 = r(sum)
display "mw_solar_2019 = " %20.6f f174
* f175 = usd_solar_2019; expected 25.21710076702328
scalar f175 = f173/f174
display "usd_solar_2019 = " %20.6f f175
* f176 = n_solar_2019; expected 53.0
quietly summarize value if role == "p_solar_2019"
scalar f176 = r(N)
display "n_solar_2019 = " %20.6f f176
* f177 = pm_solar_2020; expected 99815.21322
quietly summarize value if role == "pm_solar_2020"
scalar f177 = r(sum)
display "pm_solar_2020 = " %20.6f f177
* f178 = mw_solar_2020; expected 3781.76
quietly summarize value if role == "m_solar_2020"
scalar f178 = r(sum)
display "mw_solar_2020 = " %20.6f f178
* f179 = usd_solar_2020; expected 26.39385186262481
scalar f179 = f177/f178
display "usd_solar_2020 = " %20.6f f179
* f180 = n_solar_2020; expected 41.0
quietly summarize value if role == "p_solar_2020"
scalar f180 = r(N)
display "n_solar_2020 = " %20.6f f180
* f181 = pm_solar_2021; expected 80082.58605
quietly summarize value if role == "pm_solar_2021"
scalar f181 = r(sum)
display "pm_solar_2021 = " %20.6f f181
* f182 = mw_solar_2021; expected 3453.0
quietly summarize value if role == "m_solar_2021"
scalar f182 = r(sum)
display "mw_solar_2021 = " %20.6f f182
* f183 = usd_solar_2021; expected 23.192176672458732
scalar f183 = f181/f182
display "usd_solar_2021 = " %20.6f f183
* f184 = n_solar_2021; expected 29.0
quietly summarize value if role == "p_solar_2021"
scalar f184 = r(N)
display "n_solar_2021 = " %20.6f f184
* f185 = pm_solar_2022; expected 67116.60904
quietly summarize value if role == "pm_solar_2022"
scalar f185 = r(sum)
display "pm_solar_2022 = " %20.6f f185
* f186 = mw_solar_2022; expected 1857.8
quietly summarize value if role == "m_solar_2022"
scalar f186 = r(sum)
display "mw_solar_2022 = " %20.6f f186
* f187 = usd_solar_2022; expected 36.12692918505759
scalar f187 = f185/f186
display "usd_solar_2022 = " %20.6f f187
* f188 = n_solar_2022; expected 23.0
quietly summarize value if role == "p_solar_2022"
scalar f188 = r(N)
display "n_solar_2022 = " %20.6f f188
* f189 = pm_solar_2023; expected 113487.194032
quietly summarize value if role == "pm_solar_2023"
scalar f189 = r(sum)
display "pm_solar_2023 = " %20.6f f189
* f190 = mw_solar_2023; expected 2147.41
quietly summarize value if role == "m_solar_2023"
scalar f190 = r(sum)
display "mw_solar_2023 = " %20.6f f190
* f191 = usd_solar_2023; expected 52.848405303132616
scalar f191 = f189/f190
display "usd_solar_2023 = " %20.6f f191
* f192 = n_solar_2023; expected 17.0
quietly summarize value if role == "p_solar_2023"
scalar f192 = r(N)
display "n_solar_2023 = " %20.6f f192
* f193 = pm_solar_2024; expected 143512.541891
quietly summarize value if role == "pm_solar_2024"
scalar f193 = r(sum)
display "pm_solar_2024 = " %20.6f f193
* f194 = mw_solar_2024; expected 2693.52
quietly summarize value if role == "m_solar_2024"
scalar f194 = r(sum)
display "mw_solar_2024 = " %20.6f f194
* f195 = usd_solar_2024; expected 53.28066689350738
scalar f195 = f193/f194
display "usd_solar_2024 = " %20.6f f195
* f196 = n_solar_2024; expected 24.0
quietly summarize value if role == "p_solar_2024"
scalar f196 = r(N)
display "n_solar_2024 = " %20.6f f196
* f197 = pm_solar_2025; expected 16794.891455
quietly summarize value if role == "pm_solar_2025"
scalar f197 = r(sum)
display "pm_solar_2025 = " %20.6f f197
* f198 = mw_solar_2025; expected 452.15
quietly summarize value if role == "m_solar_2025"
scalar f198 = r(sum)
display "mw_solar_2025 = " %20.6f f198
* f199 = usd_solar_2025; expected 37.144512783368356
scalar f199 = f197/f198
display "usd_solar_2025 = " %20.6f f199
* f200 = n_solar_2025; expected 5.0
quietly summarize value if role == "p_solar_2025"
scalar f200 = r(N)
display "n_solar_2025 = " %20.6f f200
