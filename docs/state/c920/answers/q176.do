* Reprint the figures of question q176 of chain 920 from q176.csv (Stata; not run here).
* Did wind and sun together make more electricity than nuclear this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q176.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = NUC25; expected 589437167.0
quietly summarize value if role == "NUC25"
scalar f1 = r(sum)
display "NUC25 = " %20.6f f1
* f2 = WND25; expected 335423644.5
quietly summarize value if role == "WND25"
scalar f2 = r(sum)
display "WND25 = " %20.6f f2
* f3 = SUN25; expected 241315773.67
quietly summarize value if role == "SUN25"
scalar f3 = r(sum)
display "SUN25 = " %20.6f f3
* f4 = DPV25; expected 74002943.62
quietly summarize value if role == "DPV25"
scalar f4 = r(sum)
display "DPV25 = " %20.6f f4
* f5 = NUC26; expected 595750466.0
quietly summarize value if role == "NUC26"
scalar f5 = r(sum)
display "NUC26 = " %20.6f f5
* f6 = WND26; expected 367014437.03
quietly summarize value if role == "WND26"
scalar f6 = r(sum)
display "WND26 = " %20.6f f6
* f7 = SUN26; expected 288377155.65999997
quietly summarize value if role == "SUN26"
scalar f7 = r(sum)
display "SUN26 = " %20.6f f7
* f8 = DPV26; expected 83051073.52
quietly summarize value if role == "DPV26"
scalar f8 = r(sum)
display "DPV26 = " %20.6f f8
* f9 = WS25; expected 576739418.17
quietly summarize value if role == "WS25"
scalar f9 = r(sum)
display "WS25 = " %20.6f f9
* f10 = WS26; expected 655391592.69
quietly summarize value if role == "WS26"
scalar f10 = r(sum)
display "WS26 = " %20.6f f10
* f11 = WSD25; expected 650742361.79
quietly summarize value if role == "WSD25"
scalar f11 = r(sum)
display "WSD25 = " %20.6f f11
* f12 = WSD26; expected 738442666.21
quietly summarize value if role == "WSD26"
scalar f12 = r(sum)
display "WSD26 = " %20.6f f12
* f13 = ws_over_nuc25; expected -2.1542158419745605
scalar f13 = (f9/f1-1)*100
display "ws_over_nuc25 = " %20.6f f13
* f14 = wsd_over_nuc25; expected 10.400632708999158
scalar f14 = (f11/f1-1)*100
display "wsd_over_nuc25 = " %20.6f f14
* f15 = ws_over_nuc26; expected 10.011091907396018
scalar f15 = (f10/f5-1)*100
display "ws_over_nuc26 = " %20.6f f15
* f16 = wsd_over_nuc26; expected 23.951672445691386
scalar f16 = (f12/f5-1)*100
display "wsd_over_nuc26 = " %20.6f f16
* f17 = ws_2001; expected 5548014.0
quietly summarize value if role == "ws_2001"
scalar f17 = r(sum)
display "ws_2001 = " %20.6f f17
* f18 = n_2001; expected 578592752.0
quietly summarize value if role == "n_2001"
scalar f18 = r(sum)
display "n_2001 = " %20.6f f18
* f19 = r_2001; expected 0.00958880660157319
scalar f19 = f17/f18
display "r_2001 = " %20.6f f19
* f20 = ws_2002; expected 8700176.0
quietly summarize value if role == "ws_2002"
scalar f20 = r(sum)
display "ws_2002 = " %20.6f f20
* f21 = n_2002; expected 589145239.0
quietly summarize value if role == "n_2002"
scalar f21 = r(sum)
display "n_2002 = " %20.6f f21
* f22 = r_2002; expected 0.014767455330314568
scalar f22 = f20/f21
display "r_2002 = " %20.6f f22
* f23 = ws_2003; expected 8704274.37
quietly summarize value if role == "ws_2003"
scalar f23 = r(sum)
display "ws_2003 = " %20.6f f23
* f24 = n_2003; expected 575504769.0
quietly summarize value if role == "n_2003"
scalar f24 = r(sum)
display "n_2003 = " %20.6f f24
* f25 = r_2003; expected 0.015124591209078234
scalar f25 = f23/f24
display "r_2003 = " %20.6f f25
* f26 = ws_2004; expected 11529190.96
quietly summarize value if role == "ws_2004"
scalar f26 = r(sum)
display "ws_2004 = " %20.6f f26
* f27 = n_2004; expected 598440545.0
quietly summarize value if role == "n_2004"
scalar f27 = r(sum)
display "n_2004 = " %20.6f f27
* f28 = r_2004; expected 0.01926539078330664
scalar f28 = f26/f27
display "r_2004 = " %20.6f f28
* f29 = ws_2005; expected 13423934.41
quietly summarize value if role == "ws_2005"
scalar f29 = r(sum)
display "ws_2005 = " %20.6f f29
* f30 = n_2005; expected 586102992.0
quietly summarize value if role == "n_2005"
scalar f30 = r(sum)
display "n_2005 = " %20.6f f30
* f31 = r_2005; expected 0.022903712475844176
scalar f31 = f29/f30
display "r_2005 = " %20.6f f31
* f32 = ws_2006; expected 19591851.69
quietly summarize value if role == "ws_2006"
scalar f32 = r(sum)
display "ws_2006 = " %20.6f f32
* f33 = n_2006; expected 597827328.0
quietly summarize value if role == "n_2006"
scalar f33 = r(sum)
display "n_2006 = " %20.6f f33
* f34 = r_2006; expected 0.032771756613307584
scalar f34 = f32/f33
display "r_2006 = " %20.6f f34
* f35 = ws_2007; expected 25020975.86
quietly summarize value if role == "ws_2007"
scalar f35 = r(sum)
display "ws_2007 = " %20.6f f35
* f36 = n_2007; expected 607853207.0
quietly summarize value if role == "n_2007"
scalar f36 = r(sum)
display "n_2007 = " %20.6f f36
* f37 = r_2007; expected 0.041162859012439164
scalar f37 = f35/f36
display "r_2007 = " %20.6f f37
* f38 = ws_2008; expected 39753691.2
quietly summarize value if role == "ws_2008"
scalar f38 = r(sum)
display "ws_2008 = " %20.6f f38
* f39 = n_2008; expected 607048609.0
quietly summarize value if role == "n_2008"
scalar f39 = r(sum)
display "n_2008 = " %20.6f f39
* f40 = r_2008; expected 0.06548683352637416
scalar f40 = f38/f39
display "r_2008 = " %20.6f f40
* f41 = ws_2009; expected 54052731.41
quietly summarize value if role == "ws_2009"
scalar f41 = r(sum)
display "ws_2009 = " %20.6f f41
* f42 = n_2009; expected 611054232.0
quietly summarize value if role == "n_2009"
scalar f42 = r(sum)
display "n_2009 = " %20.6f f42
* f43 = r_2009; expected 0.08845815736040921
scalar f43 = f41/f42
display "r_2009 = " %20.6f f43
* f44 = ws_2010; expected 68917071.15
quietly summarize value if role == "ws_2010"
scalar f44 = r(sum)
display "ws_2010 = " %20.6f f44
* f45 = n_2010; expected 607878957.56
quietly summarize value if role == "n_2010"
scalar f45 = r(sum)
display "n_2010 = " %20.6f f45
* f46 = r_2010; expected 0.11337301660618451
scalar f46 = f44/f45
display "r_2010 = " %20.6f f46
* f47 = ws_2011; expected 87987654.07
quietly summarize value if role == "ws_2011"
scalar f47 = r(sum)
display "ws_2011 = " %20.6f f47
* f48 = n_2011; expected 590556145.0
quietly summarize value if role == "n_2011"
scalar f48 = r(sum)
display "n_2011 = " %20.6f f48
* f49 = r_2011; expected 0.14899117520824373
scalar f49 = f47/f48
display "r_2011 = " %20.6f f49
* f50 = ws_2012; expected 105212999.41
quietly summarize value if role == "ws_2012"
scalar f50 = r(sum)
display "ws_2012 = " %20.6f f50
* f51 = n_2012; expected 584291605.0
quietly summarize value if role == "n_2012"
scalar f51 = r(sum)
display "n_2012 = " %20.6f f51
* f52 = r_2012; expected 0.18006933269219227
scalar f52 = f50/f51
display "r_2012 = " %20.6f f52
* f53 = ws_2013; expected 130808122.33
quietly summarize value if role == "ws_2013"
scalar f53 = r(sum)
display "ws_2013 = " %20.6f f53
* f54 = n_2013; expected 589563906.0
quietly summarize value if role == "n_2013"
scalar f54 = r(sum)
display "n_2013 = " %20.6f f54
* f55 = r_2013; expected 0.22187267741251446
scalar f55 = f53/f54
display "r_2013 = " %20.6f f55
* f56 = ws_2014; expected 147131896.24
quietly summarize value if role == "ws_2014"
scalar f56 = r(sum)
display "ws_2014 = " %20.6f f56
* f57 = n_2014; expected 596272261.0
quietly summarize value if role == "n_2014"
scalar f57 = r(sum)
display "n_2014 = " %20.6f f57
* f58 = r_2014; expected 0.246752877608707
scalar f58 = f56/f57
display "r_2014 = " %20.6f f58
* f59 = ws_2015; expected 154242188.29
quietly summarize value if role == "ws_2015"
scalar f59 = r(sum)
display "ws_2015 = " %20.6f f59
* f60 = n_2015; expected 606709351.0
quietly summarize value if role == "n_2015"
scalar f60 = r(sum)
display "n_2015 = " %20.6f f60
* f61 = r_2015; expected 0.25422747817513036
scalar f61 = f59/f60
display "r_2015 = " %20.6f f61
* f62 = ws_2016; expected 191778234.55
quietly summarize value if role == "ws_2016"
scalar f62 = r(sum)
display "ws_2016 = " %20.6f f62
* f63 = n_2016; expected 608119400.0
quietly summarize value if role == "n_2016"
scalar f63 = r(sum)
display "n_2016 = " %20.6f f63
* f64 = r_2016; expected 0.3153627964343845
scalar f64 = f62/f63
display "r_2016 = " %20.6f f64
* f65 = ws_2017; expected 227511883.03
quietly summarize value if role == "ws_2017"
scalar f65 = r(sum)
display "ws_2017 = " %20.6f f65
* f66 = n_2017; expected 598637425.0
quietly summarize value if role == "n_2017"
scalar f66 = r(sum)
display "n_2017 = " %20.6f f66
* f67 = r_2017; expected 0.38004954840569816
scalar f67 = f65/f66
display "r_2017 = " %20.6f f67
* f68 = ws_2018; expected 257154757.01
quietly summarize value if role == "ws_2018"
scalar f68 = r(sum)
display "ws_2018 = " %20.6f f68
* f69 = n_2018; expected 612075914.0
quietly summarize value if role == "n_2018"
scalar f69 = r(sum)
display "n_2018 = " %20.6f f69
* f70 = r_2018; expected 0.42013539681615375
scalar f70 = f68/f69
display "r_2018 = " %20.6f f70
* f71 = ws_2019; expected 274456053.08
quietly summarize value if role == "ws_2019"
scalar f71 = r(sum)
display "ws_2019 = " %20.6f f71
* f72 = n_2019; expected 610177640.0
quietly summarize value if role == "n_2019"
scalar f72 = r(sum)
display "n_2019 = " %20.6f f72
* f73 = r_2019; expected 0.4497969690924761
scalar f73 = f71/f72
display "r_2019 = " %20.6f f73
* f74 = ws_2020; expected 315230924.39
quietly summarize value if role == "ws_2020"
scalar f74 = r(sum)
display "ws_2020 = " %20.6f f74
* f75 = n_2020; expected 598885443.0
quietly summarize value if role == "n_2020"
scalar f75 = r(sum)
display "n_2020 = " %20.6f f75
* f76 = r_2020; expected 0.5263626425964072
scalar f76 = f74/f75
display "r_2020 = " %20.6f f76
* f77 = ws_2021; expected 362485788.68
quietly summarize value if role == "ws_2021"
scalar f77 = r(sum)
display "ws_2021 = " %20.6f f77
* f78 = n_2021; expected 587774328.0
quietly summarize value if role == "n_2021"
scalar f78 = r(sum)
display "n_2021 = " %20.6f f78
* f79 = r_2021; expected 0.6167091201710327
scalar f79 = f77/f78
display "r_2021 = " %20.6f f79
* f80 = ws_2022; expected 438345083.45
quietly summarize value if role == "ws_2022"
scalar f80 = r(sum)
display "ws_2022 = " %20.6f f80
* f81 = n_2022; expected 581456359.49
quietly summarize value if role == "n_2022"
scalar f81 = r(sum)
display "n_2022 = " %20.6f f81
* f82 = r_2022; expected 0.7538744332153765
scalar f82 = f80/f81
display "r_2022 = " %20.6f f82
* f83 = ws_2023; expected 442488749.3
quietly summarize value if role == "ws_2023"
scalar f83 = r(sum)
display "ws_2023 = " %20.6f f83
* f84 = n_2023; expected 582325547.0
quietly summarize value if role == "n_2023"
scalar f84 = r(sum)
display "n_2023 = " %20.6f f84
* f85 = r_2023; expected 0.7598649098937781
scalar f85 = f83/f84
display "r_2023 = " %20.6f f85
* f86 = ws_2024; expected 506216219.48
quietly summarize value if role == "ws_2024"
scalar f86 = r(sum)
display "ws_2024 = " %20.6f f86
* f87 = n_2024; expected 589987812.0
quietly summarize value if role == "n_2024"
scalar f87 = r(sum)
display "n_2024 = " %20.6f f87
* f88 = r_2024; expected 0.8580113168168295
scalar f88 = f86/f87
display "r_2024 = " %20.6f f88
* f89 = ws_2025; expected 576739418.17
quietly summarize value if role == "ws_2025"
scalar f89 = r(sum)
display "ws_2025 = " %20.6f f89
* f90 = n_2025; expected 589437167.0
quietly summarize value if role == "n_2025"
scalar f90 = r(sum)
display "n_2025 = " %20.6f f90
* f91 = r_2025; expected 0.9784578415802544
scalar f91 = f89/f90
display "r_2025 = " %20.6f f91
* f92 = ws_2026; expected 655391592.69
quietly summarize value if role == "ws_2026"
scalar f92 = r(sum)
display "ws_2026 = " %20.6f f92
* f93 = n_2026; expected 595750466.0
quietly summarize value if role == "n_2026"
scalar f93 = r(sum)
display "n_2026 = " %20.6f f93
* f94 = r_2026; expected 1.1001109190739602
scalar f94 = f92/f93
display "r_2026 = " %20.6f f94
