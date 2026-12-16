* Reprint the figures of question q232 of chain 920 from q232.csv (Stata; not run here).
* Where does the crude oil the US imports come from: does most of it come from the Middle East?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q232.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_sum_2001; expected 84520.0
quietly summarize value if role == "total2001"
scalar f1 = r(sum)
display "total_sum_2001 = " %20.6f f1
* f2 = gulf_sum_2001; expected 23926.0
quietly summarize value if role == "gulf2001"
scalar f2 = r(sum)
display "gulf_sum_2001 = " %20.6f f2
* f3 = canada_sum_2001; expected 12134.0
quietly summarize value if role == "canada2001"
scalar f3 = r(sum)
display "canada_sum_2001 = " %20.6f f3
* f4 = mexico_sum_2001; expected 12029.0
quietly summarize value if role == "mexico2001"
scalar f4 = r(sum)
display "mexico_sum_2001 = " %20.6f f4
* f5 = opec_sum_2001; expected 44331.0
quietly summarize value if role == "opec2001"
scalar f5 = r(sum)
display "opec_sum_2001 = " %20.6f f5
* f6 = saudi_sum_2001; expected 15085.0
quietly summarize value if role == "saudi2001"
scalar f6 = r(sum)
display "saudi_sum_2001 = " %20.6f f6
* f7 = iraq_sum_2001; expected 6308.0
quietly summarize value if role == "iraq2001"
scalar f7 = r(sum)
display "iraq_sum_2001 = " %20.6f f7
* f8 = venezuela_sum_2001; expected 11867.0
quietly summarize value if role == "venezuela2001"
scalar f8 = r(sum)
display "venezuela_sum_2001 = " %20.6f f8
* f9 = brazil_sum_2001; expected 120.0
quietly summarize value if role == "brazil2001"
scalar f9 = r(sum)
display "brazil_sum_2001 = " %20.6f f9
* f10 = colombia_sum_2001; expected 2417.0
quietly summarize value if role == "colombia2001"
scalar f10 = r(sum)
display "colombia_sum_2001 = " %20.6f f10
* f11 = gulf_pct_2001; expected 28.30809275911027
scalar f11 = f2/f1*100
display "gulf_pct_2001 = " %20.6f f11
* f12 = canada_pct_2001; expected 14.356365357311878
scalar f12 = f3/f1*100
display "canada_pct_2001 = " %20.6f f12
* f13 = mexico_pct_2001; expected 14.232134406057737
scalar f13 = f4/f1*100
display "mexico_pct_2001 = " %20.6f f13
* f14 = opec_pct_2001; expected 52.450307619498346
scalar f14 = f5/f1*100
display "opec_pct_2001 = " %20.6f f14
* f15 = saudi_pct_2001; expected 17.847846663511596
scalar f15 = f6/f1*100
display "saudi_pct_2001 = " %20.6f f15
* f16 = iraq_pct_2001; expected 7.463322290582111
scalar f16 = f7/f1*100
display "iraq_pct_2001 = " %20.6f f16
* f17 = venezuela_pct_2001; expected 14.04046379555135
scalar f17 = f8/f1*100
display "venezuela_pct_2001 = " %20.6f f17
* f18 = brazil_pct_2001; expected 0.14197823000473261
scalar f18 = f9/f1*100
display "brazil_pct_2001 = " %20.6f f18
* f19 = colombia_pct_2001; expected 2.859678182678656
scalar f19 = f10/f1*100
display "colombia_pct_2001 = " %20.6f f19
* f20 = total_sum_2002; expected 81734.0
quietly summarize value if role == "total2002"
scalar f20 = r(sum)
display "total_sum_2002 = " %20.6f f20
* f21 = gulf_sum_2002; expected 19896.0
quietly summarize value if role == "gulf2002"
scalar f21 = r(sum)
display "gulf_sum_2002 = " %20.6f f21
* f22 = canada_sum_2002; expected 12777.0
quietly summarize value if role == "canada2002"
scalar f22 = r(sum)
display "canada_sum_2002 = " %20.6f f22
* f23 = mexico_sum_2002; expected 13210.0
quietly summarize value if role == "mexico2002"
scalar f23 = r(sum)
display "mexico_sum_2002 = " %20.6f f23
* f24 = opec_sum_2002; expected 36788.0
quietly summarize value if role == "opec2002"
scalar f24 = r(sum)
display "opec_sum_2002 = " %20.6f f24
* f25 = saudi_sum_2002; expected 13301.0
quietly summarize value if role == "saudi2002"
scalar f25 = r(sum)
display "saudi_sum_2002 = " %20.6f f25
* f26 = iraq_sum_2002; expected 4473.0
quietly summarize value if role == "iraq2002"
scalar f26 = r(sum)
display "iraq_sum_2002 = " %20.6f f26
* f27 = venezuela_sum_2002; expected 10849.0
quietly summarize value if role == "venezuela2002"
scalar f27 = r(sum)
display "venezuela_sum_2002 = " %20.6f f27
* f28 = brazil_sum_2002; expected 594.0
quietly summarize value if role == "brazil2002"
scalar f28 = r(sum)
display "brazil_sum_2002 = " %20.6f f28
* f29 = colombia_sum_2002; expected 2137.0
quietly summarize value if role == "colombia2002"
scalar f29 = r(sum)
display "colombia_sum_2002 = " %20.6f f29
* f30 = gulf_pct_2002; expected 24.342378936550276
scalar f30 = f21/f20*100
display "gulf_pct_2002 = " %20.6f f30
* f31 = canada_pct_2002; expected 15.632417353855189
scalar f31 = f22/f20*100
display "canada_pct_2002 = " %20.6f f31
* f32 = mexico_pct_2002; expected 16.162184647759805
scalar f32 = f23/f20*100
display "mexico_pct_2002 = " %20.6f f32
* f33 = opec_pct_2002; expected 45.009420804071745
scalar f33 = f24/f20*100
display "opec_pct_2002 = " %20.6f f33
* f34 = saudi_pct_2002; expected 16.273521423153156
scalar f34 = f25/f20*100
display "saudi_pct_2002 = " %20.6f f34
* f35 = iraq_pct_2002; expected 5.4726307289500085
scalar f35 = f26/f20*100
display "iraq_pct_2002 = " %20.6f f35
* f36 = venezuela_pct_2002; expected 13.273545892774122
scalar f36 = f27/f20*100
display "venezuela_pct_2002 = " %20.6f f36
* f37 = brazil_pct_2002; expected 0.726747742677466
scalar f37 = f28/f20*100
display "brazil_pct_2002 = " %20.6f f37
* f38 = colombia_pct_2002; expected 2.6145790001712874
scalar f38 = f29/f20*100
display "colombia_pct_2002 = " %20.6f f38
* f39 = total_sum_2003; expected 86796.0
quietly summarize value if role == "total2003"
scalar f39 = r(sum)
display "total_sum_2003 = " %20.6f f39
* f40 = gulf_sum_2003; expected 21986.0
quietly summarize value if role == "gulf2003"
scalar f40 = r(sum)
display "gulf_sum_2003 = " %20.6f f40
* f41 = canada_sum_2003; expected 13575.0
quietly summarize value if role == "canada2003"
scalar f41 = r(sum)
display "canada_sum_2003 = " %20.6f f41
* f42 = mexico_sum_2003; expected 13854.0
quietly summarize value if role == "mexico2003"
scalar f42 = r(sum)
display "mexico_sum_2003 = " %20.6f f42
* f43 = opec_sum_2003; expected 40746.0
quietly summarize value if role == "opec2003"
scalar f43 = r(sum)
display "opec_sum_2003 = " %20.6f f43
* f44 = saudi_sum_2003; expected 16239.0
quietly summarize value if role == "saudi2003"
scalar f44 = r(sum)
display "saudi_sum_2003 = " %20.6f f44
* f45 = iraq_sum_2003; expected 3699.0
quietly summarize value if role == "iraq2003"
scalar f45 = r(sum)
display "iraq_sum_2003 = " %20.6f f45
* f46 = venezuela_sum_2003; expected 10168.0
quietly summarize value if role == "venezuela2003"
scalar f46 = r(sum)
display "venezuela_sum_2003 = " %20.6f f46
* f47 = brazil_sum_2003; expected 422.0
quietly summarize value if role == "brazil2003"
scalar f47 = r(sum)
display "brazil_sum_2003 = " %20.6f f47
* f48 = colombia_sum_2003; expected 1539.0
quietly summarize value if role == "colombia2003"
scalar f48 = r(sum)
display "colombia_sum_2003 = " %20.6f f48
* f49 = gulf_pct_2003; expected 25.330660399096733
scalar f49 = f40/f39*100
display "gulf_pct_2003 = " %20.6f f49
* f50 = canada_pct_2003; expected 15.640121664592838
scalar f50 = f41/f39*100
display "canada_pct_2003 = " %20.6f f50
* f51 = mexico_pct_2003; expected 15.961565049080603
scalar f51 = f42/f39*100
display "mexico_pct_2003 = " %20.6f f51
* f52 = opec_pct_2003; expected 46.94455965712706
scalar f52 = f43/f39*100
display "opec_pct_2003 = " %20.6f f52
* f53 = saudi_pct_2003; expected 18.709387529379235
scalar f53 = f44/f39*100
display "saudi_pct_2003 = " %20.6f f53
* f54 = iraq_pct_2003; expected 4.261717129821651
scalar f54 = f45/f39*100
display "iraq_pct_2003 = " %20.6f f54
* f55 = venezuela_pct_2003; expected 11.714825567998526
scalar f55 = f46/f39*100
display "venezuela_pct_2003 = " %20.6f f55
* f56 = brazil_pct_2003; expected 0.4861975206230702
scalar f56 = f47/f39*100
display "brazil_pct_2003 = " %20.6f f56
* f57 = colombia_pct_2003; expected 1.773123185400249
scalar f57 = f48/f39*100
display "colombia_pct_2003 = " %20.6f f57
* f58 = total_sum_2004; expected 90307.0
quietly summarize value if role == "total2004"
scalar f58 = r(sum)
display "total_sum_2004 = " %20.6f f58
* f59 = gulf_sum_2004; expected 21420.0
quietly summarize value if role == "gulf2004"
scalar f59 = r(sum)
display "gulf_sum_2004 = " %20.6f f59
* f60 = canada_sum_2004; expected 14581.0
quietly summarize value if role == "canada2004"
scalar f60 = r(sum)
display "canada_sum_2004 = " %20.6f f60
* f61 = mexico_sum_2004; expected 14295.0
quietly summarize value if role == "mexico2004"
scalar f61 = r(sum)
display "mexico_sum_2004 = " %20.6f f61
* f62 = opec_sum_2004; expected 45416.0
quietly summarize value if role == "opec2004"
scalar f62 = r(sum)
display "opec_sum_2004 = " %20.6f f62
* f63 = saudi_sum_2004; expected 13259.0
quietly summarize value if role == "saudi2004"
scalar f63 = r(sum)
display "saudi_sum_2004 = " %20.6f f63
* f64 = iraq_sum_2004; expected 5960.0
quietly summarize value if role == "iraq2004"
scalar f64 = r(sum)
display "iraq_sum_2004 = " %20.6f f64
* f65 = venezuela_sum_2004; expected 11609.0
quietly summarize value if role == "venezuela2004"
scalar f65 = r(sum)
display "venezuela_sum_2004 = " %20.6f f65
* f66 = brazil_sum_2004; expected 588.0
quietly summarize value if role == "brazil2004"
scalar f66 = r(sum)
display "brazil_sum_2004 = " %20.6f f66
* f67 = colombia_sum_2004; expected 1317.0
quietly summarize value if role == "colombia2004"
scalar f67 = r(sum)
display "colombia_sum_2004 = " %20.6f f67
* f68 = gulf_pct_2004; expected 23.719091543291217
scalar f68 = f59/f58*100
display "gulf_pct_2004 = " %20.6f f68
* f69 = canada_pct_2004; expected 16.14603519107046
scalar f69 = f60/f58*100
display "canada_pct_2004 = " %20.6f f69
* f70 = mexico_pct_2004; expected 15.829337703611015
scalar f70 = f61/f58*100
display "mexico_pct_2004 = " %20.6f f70
* f71 = opec_pct_2004; expected 50.290675141461904
scalar f71 = f62/f58*100
display "opec_pct_2004 = " %20.6f f71
* f72 = saudi_pct_2004; expected 14.682139811974709
scalar f72 = f63/f58*100
display "saudi_pct_2004 = " %20.6f f72
* f73 = iraq_pct_2004; expected 6.599709878525474
scalar f73 = f64/f58*100
display "iraq_pct_2004 = " %20.6f f73
* f74 = venezuela_pct_2004; expected 12.855038922785608
scalar f74 = f65/f58*100
display "venezuela_pct_2004 = " %20.6f f74
* f75 = brazil_pct_2004; expected 0.6511123168746609
scalar f75 = f66/f58*100
display "brazil_pct_2004 = " %20.6f f75
* f76 = colombia_pct_2004; expected 1.458358709734572
scalar f76 = f67/f58*100
display "colombia_pct_2004 = " %20.6f f76
* f77 = total_sum_2005; expected 91815.0
quietly summarize value if role == "total2005"
scalar f77 = r(sum)
display "total_sum_2005 = " %20.6f f77
* f78 = gulf_sum_2005; expected 20185.0
quietly summarize value if role == "gulf2005"
scalar f78 = r(sum)
display "gulf_sum_2005 = " %20.6f f78
* f79 = canada_sum_2005; expected 14423.0
quietly summarize value if role == "canada2005"
scalar f79 = r(sum)
display "canada_sum_2005 = " %20.6f f79
* f80 = mexico_sum_2005; expected 13833.0
quietly summarize value if role == "mexico2005"
scalar f80 = r(sum)
display "mexico_sum_2005 = " %20.6f f80
* f81 = opec_sum_2005; expected 44038.0
quietly summarize value if role == "opec2005"
scalar f81 = r(sum)
display "opec_sum_2005 = " %20.6f f81
* f82 = saudi_sum_2005; expected 13429.0
quietly summarize value if role == "saudi2005"
scalar f82 = r(sum)
display "saudi_sum_2005 = " %20.6f f82
* f83 = iraq_sum_2005; expected 4809.0
quietly summarize value if role == "iraq2005"
scalar f83 = r(sum)
display "iraq_sum_2005 = " %20.6f f83
* f84 = venezuela_sum_2005; expected 11793.0
quietly summarize value if role == "venezuela2005"
scalar f84 = r(sum)
display "venezuela_sum_2005 = " %20.6f f84
* f85 = brazil_sum_2005; expected 827.0
quietly summarize value if role == "brazil2005"
scalar f85 = r(sum)
display "brazil_sum_2005 = " %20.6f f85
* f86 = colombia_sum_2005; expected 1347.0
quietly summarize value if role == "colombia2005"
scalar f86 = r(sum)
display "colombia_sum_2005 = " %20.6f f86
* f87 = gulf_pct_2005; expected 21.984425202853565
scalar f87 = f78/f77*100
display "gulf_pct_2005 = " %20.6f f87
* f88 = canada_pct_2005; expected 15.708762184828187
scalar f88 = f79/f77*100
display "canada_pct_2005 = " %20.6f f88
* f89 = mexico_pct_2005; expected 15.066165659206012
scalar f89 = f80/f77*100
display "mexico_pct_2005 = " %20.6f f89
* f90 = opec_pct_2005; expected 47.963840331100585
scalar f90 = f81/f77*100
display "opec_pct_2005 = " %20.6f f90
* f91 = saudi_pct_2005; expected 14.62615041115286
scalar f91 = f82/f77*100
display "saudi_pct_2005 = " %20.6f f91
* f92 = iraq_pct_2005; expected 5.237706257147525
scalar f92 = f83/f77*100
display "iraq_pct_2005 = " %20.6f f92
* f93 = venezuela_pct_2005; expected 12.844306485868323
scalar f93 = f84/f77*100
display "venezuela_pct_2005 = " %20.6f f93
* f94 = brazil_pct_2005; expected 0.900724282524642
scalar f94 = f85/f77*100
display "brazil_pct_2005 = " %20.6f f94
* f95 = colombia_pct_2005; expected 1.4670805423950335
scalar f95 = f86/f77*100
display "colombia_pct_2005 = " %20.6f f95
* f96 = total_sum_2006; expected 91876.0
quietly summarize value if role == "total2006"
scalar f96 = r(sum)
display "total_sum_2006 = " %20.6f f96
* f97 = gulf_sum_2006; expected 19532.0
quietly summarize value if role == "gulf2006"
scalar f97 = r(sum)
display "gulf_sum_2006 = " %20.6f f97
* f98 = canada_sum_2006; expected 15991.0
quietly summarize value if role == "canada2006"
scalar f98 = r(sum)
display "canada_sum_2006 = " %20.6f f98
* f99 = mexico_sum_2006; expected 14752.0
quietly summarize value if role == "mexico2006"
scalar f99 = r(sum)
display "mexico_sum_2006 = " %20.6f f99
* f100 = opec_sum_2006; expected 43387.0
quietly summarize value if role == "opec2006"
scalar f100 = r(sum)
display "opec_sum_2006 = " %20.6f f100
* f101 = saudi_sum_2006; expected 12828.0
quietly summarize value if role == "saudi2006"
scalar f101 = r(sum)
display "saudi_sum_2006 = " %20.6f f101
* f102 = iraq_sum_2006; expected 5135.0
quietly summarize value if role == "iraq2006"
scalar f102 = r(sum)
display "iraq_sum_2006 = " %20.6f f102
* f103 = venezuela_sum_2006; expected 10455.0
quietly summarize value if role == "venezuela2006"
scalar f103 = r(sum)
display "venezuela_sum_2006 = " %20.6f f103
* f104 = brazil_sum_2006; expected 1144.0
quietly summarize value if role == "brazil2006"
scalar f104 = r(sum)
display "brazil_sum_2006 = " %20.6f f104
* f105 = colombia_sum_2006; expected 1449.0
quietly summarize value if role == "colombia2006"
scalar f105 = r(sum)
display "colombia_sum_2006 = " %20.6f f105
* f106 = gulf_pct_2006; expected 21.25908833645348
scalar f106 = f97/f96*100
display "gulf_pct_2006 = " %20.6f f106
* f107 = canada_pct_2006; expected 17.40498062606121
scalar f107 = f98/f96*100
display "canada_pct_2006 = " %20.6f f107
* f108 = mexico_pct_2006; expected 16.056423875658496
scalar f108 = f99/f96*100
display "mexico_pct_2006 = " %20.6f f108
* f109 = opec_pct_2006; expected 47.22343158169707
scalar f109 = f100/f96*100
display "opec_pct_2006 = " %20.6f f109
* f110 = saudi_pct_2006; expected 13.962297009012147
scalar f110 = f101/f96*100
display "saudi_pct_2006 = " %20.6f f110
* f111 = iraq_pct_2006; expected 5.589054813008838
scalar f111 = f102/f96*100
display "iraq_pct_2006 = " %20.6f f111
* f112 = venezuela_pct_2006; expected 11.379467978579825
scalar f112 = f103/f96*100
display "venezuela_pct_2006 = " %20.6f f112
* f113 = brazil_pct_2006; expected 1.245156515303235
scalar f113 = f104/f96*100
display "brazil_pct_2006 = " %20.6f f113
* f114 = colombia_pct_2006; expected 1.57712569114894
scalar f114 = f105/f96*100
display "colombia_pct_2006 = " %20.6f f114
* f115 = total_sum_2007; expected 90666.0
quietly summarize value if role == "total2007"
scalar f115 = r(sum)
display "total_sum_2007 = " %20.6f f115
* f116 = gulf_sum_2007; expected 18870.0
quietly summarize value if role == "gulf2007"
scalar f116 = r(sum)
display "gulf_sum_2007 = " %20.6f f116
* f117 = canada_sum_2007; expected 17045.0
quietly summarize value if role == "canada2007"
scalar f117 = r(sum)
display "canada_sum_2007 = " %20.6f f117
* f118 = mexico_sum_2007; expected 12857.0
quietly summarize value if role == "mexico2007"
scalar f118 = r(sum)
display "mexico_sum_2007 = " %20.6f f118
* f119 = opec_sum_2007; expected 48538.0
quietly summarize value if role == "opec2007"
scalar f119 = r(sum)
display "opec_sum_2007 = " %20.6f f119
* f120 = saudi_sum_2007; expected 12766.0
quietly summarize value if role == "saudi2007"
scalar f120 = r(sum)
display "saudi_sum_2007 = " %20.6f f120
* f121 = iraq_sum_2007; expected 4427.0
quietly summarize value if role == "iraq2007"
scalar f121 = r(sum)
display "iraq_sum_2007 = " %20.6f f121
* f122 = venezuela_sum_2007; expected 10085.0
quietly summarize value if role == "venezuela2007"
scalar f122 = r(sum)
display "venezuela_sum_2007 = " %20.6f f122
* f123 = brazil_sum_2007; expected 1552.0
quietly summarize value if role == "brazil2007"
scalar f123 = r(sum)
display "brazil_sum_2007 = " %20.6f f123
* f124 = colombia_sum_2007; expected 1168.0
quietly summarize value if role == "colombia2007"
scalar f124 = r(sum)
display "colombia_sum_2007 = " %20.6f f124
* f125 = gulf_pct_2007; expected 20.812653034213486
scalar f125 = f116/f115*100
display "gulf_pct_2007 = " %20.6f f125
* f126 = canada_pct_2007; expected 18.79977058654843
scalar f126 = f117/f115*100
display "canada_pct_2007 = " %20.6f f126
* f127 = mexico_pct_2007; expected 14.180618975139522
scalar f127 = f118/f115*100
display "mexico_pct_2007 = " %20.6f f127
* f128 = opec_pct_2007; expected 53.534952462885755
scalar f128 = f119/f115*100
display "opec_pct_2007 = " %20.6f f128
* f129 = saudi_pct_2007; expected 14.080250590077867
scalar f129 = f120/f115*100
display "saudi_pct_2007 = " %20.6f f129
* f130 = iraq_pct_2007; expected 4.882756490856551
scalar f130 = f121/f115*100
display "iraq_pct_2007 = " %20.6f f130
* f131 = venezuela_pct_2007; expected 11.123243553261421
scalar f131 = f122/f115*100
display "venezuela_pct_2007 = " %20.6f f131
* f132 = brazil_pct_2007; expected 1.7117772924800916
scalar f132 = f123/f115*100
display "brazil_pct_2007 = " %20.6f f132
* f133 = colombia_pct_2007; expected 1.288244766505636
scalar f133 = f124/f115*100
display "colombia_pct_2007 = " %20.6f f133
* f134 = total_sum_2008; expected 87918.0
quietly summarize value if role == "total2008"
scalar f134 = r(sum)
display "total_sum_2008 = " %20.6f f134
* f135 = gulf_sum_2008; expected 21474.0
quietly summarize value if role == "gulf2008"
scalar f135 = r(sum)
display "gulf_sum_2008 = " %20.6f f135
* f136 = canada_sum_2008; expected 17359.0
quietly summarize value if role == "canada2008"
scalar f136 = r(sum)
display "canada_sum_2008 = " %20.6f f136
* f137 = mexico_sum_2008; expected 10559.0
quietly summarize value if role == "mexico2008"
scalar f137 = r(sum)
display "mexico_sum_2008 = " %20.6f f137
* f138 = opec_sum_2008; expected 49293.0
quietly summarize value if role == "opec2008"
scalar f138 = r(sum)
display "opec_sum_2008 = " %20.6f f138
* f139 = saudi_sum_2008; expected 13727.0
quietly summarize value if role == "saudi2008"
scalar f139 = r(sum)
display "saudi_sum_2008 = " %20.6f f139
* f140 = iraq_sum_2008; expected 5953.0
quietly summarize value if role == "iraq2008"
scalar f140 = r(sum)
display "iraq_sum_2008 = " %20.6f f140
* f141 = venezuela_sum_2008; expected 9331.0
quietly summarize value if role == "venezuela2008"
scalar f141 = r(sum)
display "venezuela_sum_2008 = " %20.6f f141
* f142 = brazil_sum_2008; expected 1932.0
quietly summarize value if role == "brazil2008"
scalar f142 = r(sum)
display "brazil_sum_2008 = " %20.6f f142
* f143 = colombia_sum_2008; expected 1664.0
quietly summarize value if role == "colombia2008"
scalar f143 = r(sum)
display "colombia_sum_2008 = " %20.6f f143
* f144 = gulf_pct_2008; expected 24.425032416569987
scalar f144 = f135/f134*100
display "gulf_pct_2008 = " %20.6f f144
* f145 = canada_pct_2008; expected 19.744534680042765
scalar f145 = f136/f134*100
display "canada_pct_2008 = " %20.6f f145
* f146 = mexico_pct_2008; expected 12.0100548238131
scalar f146 = f137/f134*100
display "mexico_pct_2008 = " %20.6f f146
* f147 = opec_pct_2008; expected 56.06701699310721
scalar f147 = f138/f134*100
display "opec_pct_2008 = " %20.6f f147
* f148 = saudi_pct_2008; expected 15.61341249800951
scalar f148 = f139/f134*100
display "saudi_pct_2008 = " %20.6f f148
* f149 = iraq_pct_2008; expected 6.771082144725766
scalar f149 = f140/f134*100
display "iraq_pct_2008 = " %20.6f f149
* f150 = venezuela_pct_2008; expected 10.61329875565868
scalar f150 = f141/f134*100
display "venezuela_pct_2008 = " %20.6f f150
* f151 = brazil_pct_2008; expected 2.197502217975841
scalar f151 = f142/f134*100
display "brazil_pct_2008 = " %20.6f f151
* f152 = colombia_pct_2008; expected 1.8926727177597307
scalar f152 = f143/f134*100
display "colombia_pct_2008 = " %20.6f f152
* f153 = total_sum_2009; expected 82699.0
quietly summarize value if role == "total2009"
scalar f153 = r(sum)
display "total_sum_2009 = " %20.6f f153
* f154 = gulf_sum_2009; expected 15415.0
quietly summarize value if role == "gulf2009"
scalar f154 = r(sum)
display "gulf_sum_2009 = " %20.6f f154
* f155 = canada_sum_2009; expected 17329.0
quietly summarize value if role == "canada2009"
scalar f155 = r(sum)
display "canada_sum_2009 = " %20.6f f155
* f156 = mexico_sum_2009; expected 10086.0
quietly summarize value if role == "mexico2009"
scalar f156 = r(sum)
display "mexico_sum_2009 = " %20.6f f156
* f157 = opec_sum_2009; expected 39934.0
quietly summarize value if role == "opec2009"
scalar f157 = r(sum)
display "opec_sum_2009 = " %20.6f f157
* f158 = saudi_sum_2009; expected 9120.0
quietly summarize value if role == "saudi2009"
scalar f158 = r(sum)
display "saudi_sum_2009 = " %20.6f f158
* f159 = iraq_sum_2009; expected 4113.0
quietly summarize value if role == "iraq2009"
scalar f159 = r(sum)
display "iraq_sum_2009 = " %20.6f f159
* f160 = venezuela_sum_2009; expected 8971.0
quietly summarize value if role == "venezuela2009"
scalar f160 = r(sum)
display "venezuela_sum_2009 = " %20.6f f160
* f161 = brazil_sum_2009; expected 2937.0
quietly summarize value if role == "brazil2009"
scalar f161 = r(sum)
display "brazil_sum_2009 = " %20.6f f161
* f162 = colombia_sum_2009; expected 2333.0
quietly summarize value if role == "colombia2009"
scalar f162 = r(sum)
display "colombia_sum_2009 = " %20.6f f162
* f163 = gulf_pct_2009; expected 18.639886818462134
scalar f163 = f154/f153*100
display "gulf_pct_2009 = " %20.6f f163
* f164 = canada_pct_2009; expected 20.95430416329097
scalar f164 = f155/f153*100
display "canada_pct_2009 = " %20.6f f164
* f165 = mexico_pct_2009; expected 12.196036227765752
scalar f165 = f156/f153*100
display "mexico_pct_2009 = " %20.6f f165
* f166 = opec_pct_2009; expected 48.28837108066603
scalar f166 = f157/f153*100
display "opec_pct_2009 = " %20.6f f166
* f167 = saudi_pct_2009; expected 11.02794471517189
scalar f167 = f158/f153*100
display "saudi_pct_2009 = " %20.6f f167
* f168 = iraq_pct_2009; expected 4.973457962006796
scalar f168 = f159/f153*100
display "iraq_pct_2009 = " %20.6f f168
* f169 = venezuela_pct_2009; expected 10.847773249978838
scalar f169 = f160/f153*100
display "venezuela_pct_2009 = " %20.6f f169
* f170 = brazil_pct_2009; expected 3.551433511892526
scalar f170 = f161/f153*100
display "brazil_pct_2009 = " %20.6f f170
* f171 = colombia_pct_2009; expected 2.821074015405265
scalar f171 = f162/f153*100
display "colombia_pct_2009 = " %20.6f f171
* f172 = total_sum_2010; expected 84606.0
quietly summarize value if role == "total2010"
scalar f172 = r(sum)
display "total_sum_2010 = " %20.6f f172
* f173 = gulf_sum_2010; expected 15683.0
quietly summarize value if role == "gulf2010"
scalar f173 = r(sum)
display "gulf_sum_2010 = " %20.6f f173
* f174 = canada_sum_2010; expected 17738.0
quietly summarize value if role == "canada2010"
scalar f174 = r(sum)
display "canada_sum_2010 = " %20.6f f174
* f175 = mexico_sum_2010; expected 10172.0
quietly summarize value if role == "mexico2010"
scalar f175 = r(sum)
display "mexico_sum_2010 = " %20.6f f175
* f176 = opec_sum_2010; expected 42281.0
quietly summarize value if role == "opec2010"
scalar f176 = r(sum)
display "opec_sum_2010 = " %20.6f f176
* f177 = saudi_sum_2010; expected 9641.0
quietly summarize value if role == "saudi2010"
scalar f177 = r(sum)
display "saudi_sum_2010 = " %20.6f f177
* f178 = iraq_sum_2010; expected 4185.0
quietly summarize value if role == "iraq2010"
scalar f178 = r(sum)
display "iraq_sum_2010 = " %20.6f f178
* f179 = venezuela_sum_2010; expected 8345.0
quietly summarize value if role == "venezuela2010"
scalar f179 = r(sum)
display "venezuela_sum_2010 = " %20.6f f179
* f180 = brazil_sum_2010; expected 2422.0
quietly summarize value if role == "brazil2010"
scalar f180 = r(sum)
display "brazil_sum_2010 = " %20.6f f180
* f181 = colombia_sum_2010; expected 2961.0
quietly summarize value if role == "colombia2010"
scalar f181 = r(sum)
display "colombia_sum_2010 = " %20.6f f181
* f182 = gulf_pct_2010; expected 18.536510412973076
scalar f182 = f173/f172*100
display "gulf_pct_2010 = " %20.6f f182
* f183 = canada_pct_2010; expected 20.965416164338226
scalar f183 = f174/f172*100
display "canada_pct_2010 = " %20.6f f183
* f184 = mexico_pct_2010; expected 12.022787981939816
scalar f184 = f175/f172*100
display "mexico_pct_2010 = " %20.6f f184
* f185 = opec_pct_2010; expected 49.973997116043776
scalar f185 = f176/f172*100
display "opec_pct_2010 = " %20.6f f185
* f186 = saudi_pct_2010; expected 11.395172919178309
scalar f186 = f177/f172*100
display "saudi_pct_2010 = " %20.6f f186
* f187 = iraq_pct_2010; expected 4.9464576980356
scalar f187 = f178/f172*100
display "iraq_pct_2010 = " %20.6f f187
* f188 = venezuela_pct_2010; expected 9.863366664302768
scalar f188 = f179/f172*100
display "venezuela_pct_2010 = " %20.6f f188
* f189 = brazil_pct_2010; expected 2.8626811337257405
scalar f189 = f180/f172*100
display "brazil_pct_2010 = " %20.6f f189
* f190 = colombia_pct_2010; expected 3.4997517906531455
scalar f190 = f181/f172*100
display "colombia_pct_2010 = " %20.6f f190
* f191 = total_sum_2011; expected 80809.0
quietly summarize value if role == "total2011"
scalar f191 = r(sum)
display "total_sum_2011 = " %20.6f f191
* f192 = gulf_sum_2011; expected 16435.0
quietly summarize value if role == "gulf2011"
scalar f192 = r(sum)
display "gulf_sum_2011 = " %20.6f f192
* f193 = canada_sum_2011; expected 19687.0
quietly summarize value if role == "canada2011"
scalar f193 = r(sum)
display "canada_sum_2011 = " %20.6f f193
* f194 = mexico_sum_2011; expected 10020.0
quietly summarize value if role == "mexico2011"
scalar f194 = r(sum)
display "mexico_sum_2011 = " %20.6f f194
* f195 = opec_sum_2011; expected 38755.0
quietly summarize value if role == "opec2011"
scalar f195 = r(sum)
display "opec_sum_2011 = " %20.6f f195
* f196 = saudi_sum_2011; expected 10616.0
quietly summarize value if role == "saudi2011"
scalar f196 = r(sum)
display "saudi_sum_2011 = " %20.6f f196
* f197 = iraq_sum_2011; expected 4230.0
quietly summarize value if role == "iraq2011"
scalar f197 = r(sum)
display "iraq_sum_2011 = " %20.6f f197
* f198 = venezuela_sum_2011; expected 8037.0
quietly summarize value if role == "venezuela2011"
scalar f198 = r(sum)
display "venezuela_sum_2011 = " %20.6f f198
* f199 = brazil_sum_2011; expected 2035.0
quietly summarize value if role == "brazil2011"
scalar f199 = r(sum)
display "brazil_sum_2011 = " %20.6f f199
* f200 = colombia_sum_2011; expected 3390.0
quietly summarize value if role == "colombia2011"
scalar f200 = r(sum)
display "colombia_sum_2011 = " %20.6f f200
* f201 = gulf_pct_2011; expected 20.338081154326872
scalar f201 = f192/f191*100
display "gulf_pct_2011 = " %20.6f f201
* f202 = canada_pct_2011; expected 24.362385377866328
scalar f202 = f193/f191*100
display "canada_pct_2011 = " %20.6f f202
* f203 = mexico_pct_2011; expected 12.399608954448144
scalar f203 = f194/f191*100
display "mexico_pct_2011 = " %20.6f f203
* f204 = opec_pct_2011; expected 47.95876696902573
scalar f204 = f195/f191*100
display "opec_pct_2011 = " %20.6f f204
* f205 = saudi_pct_2011; expected 13.137150564912325
scalar f205 = f196/f191*100
display "saudi_pct_2011 = " %20.6f f205
* f206 = iraq_pct_2011; expected 5.234565456817928
scalar f206 = f197/f191*100
display "iraq_pct_2011 = " %20.6f f206
* f207 = venezuela_pct_2011; expected 9.945674367954064
scalar f207 = f198/f191*100
display "venezuela_pct_2011 = " %20.6f f207
* f208 = brazil_pct_2011; expected 2.518283854521155
scalar f208 = f199/f191*100
display "brazil_pct_2011 = " %20.6f f208
* f209 = colombia_pct_2011; expected 4.195077280995928
scalar f209 = f200/f191*100
display "colombia_pct_2011 = " %20.6f f209
* f210 = total_sum_2012; expected 78438.0
quietly summarize value if role == "total2012"
scalar f210 = r(sum)
display "total_sum_2012 = " %20.6f f210
* f211 = gulf_sum_2012; expected 19728.0
quietly summarize value if role == "gulf2012"
scalar f211 = r(sum)
display "gulf_sum_2012 = " %20.6f f211
* f212 = canada_sum_2012; expected 22070.0
quietly summarize value if role == "canada2012"
scalar f212 = r(sum)
display "canada_sum_2012 = " %20.6f f212
* f213 = mexico_sum_2012; expected 8725.0
quietly summarize value if role == "mexico2012"
scalar f213 = r(sum)
display "mexico_sum_2012 = " %20.6f f213
* f214 = opec_sum_2012; expected 36985.0
quietly summarize value if role == "opec2012"
scalar f214 = r(sum)
display "opec_sum_2012 = " %20.6f f214
* f215 = saudi_sum_2012; expected 12750.0
quietly summarize value if role == "saudi2012"
scalar f215 = r(sum)
display "saudi_sum_2012 = " %20.6f f215
* f216 = iraq_sum_2012; expected 4155.0
quietly summarize value if role == "iraq2012"
scalar f216 = r(sum)
display "iraq_sum_2012 = " %20.6f f216
* f217 = venezuela_sum_2012; expected 7933.0
quietly summarize value if role == "venezuela2012"
scalar f217 = r(sum)
display "venezuela_sum_2012 = " %20.6f f217
* f218 = brazil_sum_2012; expected 2124.0
quietly summarize value if role == "brazil2012"
scalar f218 = r(sum)
display "brazil_sum_2012 = " %20.6f f218
* f219 = colombia_sum_2012; expected 3703.0
quietly summarize value if role == "colombia2012"
scalar f219 = r(sum)
display "colombia_sum_2012 = " %20.6f f219
* f220 = gulf_pct_2012; expected 25.151074734184963
scalar f220 = f211/f210*100
display "gulf_pct_2012 = " %20.6f f220
* f221 = canada_pct_2012; expected 28.136872434279304
scalar f221 = f212/f210*100
display "canada_pct_2012 = " %20.6f f221
* f222 = mexico_pct_2012; expected 11.123435069736608
scalar f222 = f213/f210*100
display "mexico_pct_2012 = " %20.6f f222
* f223 = opec_pct_2012; expected 47.15189066523879
scalar f223 = f214/f210*100
display "opec_pct_2012 = " %20.6f f223
* f224 = saudi_pct_2012; expected 16.25487646293888
scalar f224 = f215/f210*100
display "saudi_pct_2012 = " %20.6f f224
* f225 = iraq_pct_2012; expected 5.297177388510671
scalar f225 = f216/f210*100
display "iraq_pct_2012 = " %20.6f f225
* f226 = venezuela_pct_2012; expected 10.113720390626991
scalar f226 = f217/f210*100
display "venezuela_pct_2012 = " %20.6f f226
* f227 = brazil_pct_2012; expected 2.707871184884877
scalar f227 = f218/f210*100
display "brazil_pct_2012 = " %20.6f f227
* f228 = colombia_pct_2012; expected 4.720926081746092
scalar f228 = f219/f210*100
display "colombia_pct_2012 = " %20.6f f228
* f229 = total_sum_2013; expected 70058.0
quietly summarize value if role == "total2013"
scalar f229 = r(sum)
display "total_sum_2013 = " %20.6f f229
* f230 = gulf_sum_2013; expected 17638.0
quietly summarize value if role == "gulf2013"
scalar f230 = r(sum)
display "gulf_sum_2013 = " %20.6f f230
* f231 = canada_sum_2013; expected 23047.0
quietly summarize value if role == "canada2013"
scalar f231 = r(sum)
display "canada_sum_2013 = " %20.6f f231
* f232 = mexico_sum_2013; expected 7434.0
quietly summarize value if role == "mexico2013"
scalar f232 = r(sum)
display "mexico_sum_2013 = " %20.6f f232
* f233 = opec_sum_2013; expected 31903.0
quietly summarize value if role == "opec2013"
scalar f233 = r(sum)
display "opec_sum_2013 = " %20.6f f233
* f234 = saudi_sum_2013; expected 11446.0
quietly summarize value if role == "saudi2013"
scalar f234 = r(sum)
display "saudi_sum_2013 = " %20.6f f234
* f235 = iraq_sum_2013; expected 3361.0
quietly summarize value if role == "iraq2013"
scalar f235 = r(sum)
display "iraq_sum_2013 = " %20.6f f235
* f236 = venezuela_sum_2013; expected 6766.0
quietly summarize value if role == "venezuela2013"
scalar f236 = r(sum)
display "venezuela_sum_2013 = " %20.6f f236
* f237 = brazil_sum_2013; expected 1049.0
quietly summarize value if role == "brazil2013"
scalar f237 = r(sum)
display "brazil_sum_2013 = " %20.6f f237
* f238 = colombia_sum_2013; expected 3522.0
quietly summarize value if role == "colombia2013"
scalar f238 = r(sum)
display "colombia_sum_2013 = " %20.6f f238
* f239 = gulf_pct_2013; expected 25.176282508778442
scalar f239 = f230/f229*100
display "gulf_pct_2013 = " %20.6f f239
* f240 = canada_pct_2013; expected 32.897028176653635
scalar f240 = f231/f229*100
display "canada_pct_2013 = " %20.6f f240
* f241 = mexico_pct_2013; expected 10.611207856347598
scalar f241 = f232/f229*100
display "mexico_pct_2013 = " %20.6f f241
* f242 = opec_pct_2013; expected 45.53798281423963
scalar f242 = f233/f229*100
display "opec_pct_2013 = " %20.6f f242
* f243 = saudi_pct_2013; expected 16.337891461360588
scalar f243 = f234/f229*100
display "saudi_pct_2013 = " %20.6f f243
* f244 = iraq_pct_2013; expected 4.797453538496675
scalar f244 = f235/f229*100
display "iraq_pct_2013 = " %20.6f f244
* f245 = venezuela_pct_2013; expected 9.657712181335466
scalar f245 = f236/f229*100
display "venezuela_pct_2013 = " %20.6f f245
* f246 = brazil_pct_2013; expected 1.49733078306546
scalar f246 = f237/f229*100
display "brazil_pct_2013 = " %20.6f f246
* f247 = colombia_pct_2013; expected 5.027263124839418
scalar f247 = f238/f229*100
display "colombia_pct_2013 = " %20.6f f247
* f248 = total_sum_2014; expected 66450.0
quietly summarize value if role == "total2014"
scalar f248 = r(sum)
display "total_sum_2014 = " %20.6f f248
* f249 = gulf_sum_2014; expected 17951.0
quietly summarize value if role == "gulf2014"
scalar f249 = r(sum)
display "gulf_sum_2014 = " %20.6f f249
* f250 = canada_sum_2014; expected 25255.0
quietly summarize value if role == "canada2014"
scalar f250 = r(sum)
display "canada_sum_2014 = " %20.6f f250
* f251 = mexico_sum_2014; expected 7003.0
quietly summarize value if role == "mexico2014"
scalar f251 = r(sum)
display "mexico_sum_2014 = " %20.6f f251
* f252 = opec_sum_2014; expected 28427.0
quietly summarize value if role == "opec2014"
scalar f252 = r(sum)
display "opec_sum_2014 = " %20.6f f252
* f253 = saudi_sum_2014; expected 11286.0
quietly summarize value if role == "saudi2014"
scalar f253 = r(sum)
display "saudi_sum_2014 = " %20.6f f253
* f254 = iraq_sum_2014; expected 3435.0
quietly summarize value if role == "iraq2014"
scalar f254 = r(sum)
display "iraq_sum_2014 = " %20.6f f254
* f255 = venezuela_sum_2014; expected 6750.0
quietly summarize value if role == "venezuela2014"
scalar f255 = r(sum)
display "venezuela_sum_2014 = " %20.6f f255
* f256 = brazil_sum_2014; expected 1080.0
quietly summarize value if role == "brazil2014"
scalar f256 = r(sum)
display "brazil_sum_2014 = " %20.6f f256
* f257 = colombia_sum_2014; expected 2529.0
quietly summarize value if role == "colombia2014"
scalar f257 = r(sum)
display "colombia_sum_2014 = " %20.6f f257
* f258 = gulf_pct_2014; expected 27.014296463506394
scalar f258 = f249/f248*100
display "gulf_pct_2014 = " %20.6f f258
* f259 = canada_pct_2014; expected 38.00601956358164
scalar f259 = f250/f248*100
display "canada_pct_2014 = " %20.6f f259
* f260 = mexico_pct_2014; expected 10.53875094055681
scalar f260 = f251/f248*100
display "mexico_pct_2014 = " %20.6f f260
* f261 = opec_pct_2014; expected 42.779533483822426
scalar f261 = f252/f248*100
display "opec_pct_2014 = " %20.6f f261
* f262 = saudi_pct_2014; expected 16.984198645598195
scalar f262 = f253/f248*100
display "saudi_pct_2014 = " %20.6f f262
* f263 = iraq_pct_2014; expected 5.169300225733634
scalar f263 = f254/f248*100
display "iraq_pct_2014 = " %20.6f f263
* f264 = venezuela_pct_2014; expected 10.15801354401806
scalar f264 = f255/f248*100
display "venezuela_pct_2014 = " %20.6f f264
* f265 = brazil_pct_2014; expected 1.6252821670428894
scalar f265 = f256/f248*100
display "brazil_pct_2014 = " %20.6f f265
* f266 = colombia_pct_2014; expected 3.805869074492099
scalar f266 = f257/f248*100
display "colombia_pct_2014 = " %20.6f f266
* f267 = total_sum_2015; expected 65942.0
quietly summarize value if role == "total2015"
scalar f267 = r(sum)
display "total_sum_2015 = " %20.6f f267
* f268 = gulf_sum_2015; expected 12935.0
quietly summarize value if role == "gulf2015"
scalar f268 = r(sum)
display "gulf_sum_2015 = " %20.6f f268
* f269 = canada_sum_2015; expected 28493.0
quietly summarize value if role == "canada2015"
scalar f269 = r(sum)
display "canada_sum_2015 = " %20.6f f269
* f270 = mexico_sum_2015; expected 6229.0
quietly summarize value if role == "mexico2015"
scalar f270 = r(sum)
display "mexico_sum_2015 = " %20.6f f270
* f271 = opec_sum_2015; expected 23383.0
quietly summarize value if role == "opec2015"
scalar f271 = r(sum)
display "opec_sum_2015 = " %20.6f f271
* f272 = saudi_sum_2015; expected 9285.0
quietly summarize value if role == "saudi2015"
scalar f272 = r(sum)
display "saudi_sum_2015 = " %20.6f f272
* f273 = iraq_sum_2015; expected 1660.0
quietly summarize value if role == "iraq2015"
scalar f273 = r(sum)
display "iraq_sum_2015 = " %20.6f f273
* f274 = venezuela_sum_2015; expected 6926.0
quietly summarize value if role == "venezuela2015"
scalar f274 = r(sum)
display "venezuela_sum_2015 = " %20.6f f274
* f275 = brazil_sum_2015; expected 1829.0
quietly summarize value if role == "brazil2015"
scalar f275 = r(sum)
display "brazil_sum_2015 = " %20.6f f275
* f276 = colombia_sum_2015; expected 3572.0
quietly summarize value if role == "colombia2015"
scalar f276 = r(sum)
display "colombia_sum_2015 = " %20.6f f276
* f277 = gulf_pct_2015; expected 19.61572290801007
scalar f277 = f268/f267*100
display "gulf_pct_2015 = " %20.6f f277
* f278 = canada_pct_2015; expected 43.20918382821267
scalar f278 = f269/f267*100
display "canada_pct_2015 = " %20.6f f278
* f279 = mexico_pct_2015; expected 9.446179976342847
scalar f279 = f270/f267*100
display "mexico_pct_2015 = " %20.6f f279
* f280 = opec_pct_2015; expected 35.45994965272512
scalar f280 = f271/f267*100
display "opec_pct_2015 = " %20.6f f280
* f281 = saudi_pct_2015; expected 14.080555639804675
scalar f281 = f272/f267*100
display "saudi_pct_2015 = " %20.6f f281
* f282 = iraq_pct_2015; expected 2.5173637438961514
scalar f282 = f273/f267*100
display "iraq_pct_2015 = " %20.6f f282
* f283 = venezuela_pct_2015; expected 10.503169451942616
scalar f283 = f274/f267*100
display "venezuela_pct_2015 = " %20.6f f283
* f284 = brazil_pct_2015; expected 2.773649570834976
scalar f284 = f275/f267*100
display "brazil_pct_2015 = " %20.6f f284
* f285 = colombia_pct_2015; expected 5.416881501925935
scalar f285 = f276/f267*100
display "colombia_pct_2015 = " %20.6f f285
* f286 = total_sum_2016; expected 70791.0
quietly summarize value if role == "total2016"
scalar f286 = r(sum)
display "total_sum_2016 = " %20.6f f286
* f287 = gulf_sum_2016; expected 15625.0
quietly summarize value if role == "gulf2016"
scalar f287 = r(sum)
display "gulf_sum_2016 = " %20.6f f287
* f288 = canada_sum_2016; expected 28616.0
quietly summarize value if role == "canada2016"
scalar f288 = r(sum)
display "canada_sum_2016 = " %20.6f f288
* f289 = mexico_sum_2016; expected 5292.0
quietly summarize value if role == "mexico2016"
scalar f289 = r(sum)
display "mexico_sum_2016 = " %20.6f f289
* f290 = opec_sum_2016; expected 28503.0
quietly summarize value if role == "opec2016"
scalar f290 = r(sum)
display "opec_sum_2016 = " %20.6f f290
* f291 = saudi_sum_2016; expected 10143.0
quietly summarize value if role == "saudi2016"
scalar f291 = r(sum)
display "saudi_sum_2016 = " %20.6f f291
* f292 = iraq_sum_2016; expected 3510.0
quietly summarize value if role == "iraq2016"
scalar f292 = r(sum)
display "iraq_sum_2016 = " %20.6f f292
* f293 = venezuela_sum_2016; expected 6659.0
quietly summarize value if role == "venezuela2016"
scalar f293 = r(sum)
display "venezuela_sum_2016 = " %20.6f f293
* f294 = brazil_sum_2016; expected 1286.0
quietly summarize value if role == "brazil2016"
scalar f294 = r(sum)
display "brazil_sum_2016 = " %20.6f f294
* f295 = colombia_sum_2016; expected 4295.0
quietly summarize value if role == "colombia2016"
scalar f295 = r(sum)
display "colombia_sum_2016 = " %20.6f f295
* f296 = gulf_pct_2016; expected 22.07201480414177
scalar f296 = f287/f286*100
display "gulf_pct_2016 = " %20.6f f296
* f297 = canada_pct_2016; expected 40.42321764066054
scalar f297 = f288/f286*100
display "canada_pct_2016 = " %20.6f f297
* f298 = mexico_pct_2016; expected 7.475526549985167
scalar f298 = f289/f286*100
display "mexico_pct_2016 = " %20.6f f298
* f299 = opec_pct_2016; expected 40.26359282959698
scalar f299 = f290/f286*100
display "opec_pct_2016 = " %20.6f f299
* f300 = saudi_pct_2016; expected 14.32809255413824
scalar f300 = f291/f286*100
display "saudi_pct_2016 = " %20.6f f300
* f301 = iraq_pct_2016; expected 4.958257405602407
scalar f301 = f292/f286*100
display "iraq_pct_2016 = " %20.6f f301
* f302 = venezuela_pct_2016; expected 9.406562981169923
scalar f302 = f293/f286*100
display "venezuela_pct_2016 = " %20.6f f302
* f303 = brazil_pct_2016; expected 1.8166151064400842
scalar f303 = f294/f286*100
display "brazil_pct_2016 = " %20.6f f303
* f304 = colombia_pct_2016; expected 6.06715542936249
scalar f304 = f295/f286*100
display "colombia_pct_2016 = " %20.6f f304
* f305 = total_sum_2017; expected 72462.0
quietly summarize value if role == "total2017"
scalar f305 = r(sum)
display "total_sum_2017 = " %20.6f f305
* f306 = gulf_sum_2017; expected 16235.0
quietly summarize value if role == "gulf2017"
scalar f306 = r(sum)
display "gulf_sum_2017 = " %20.6f f306
* f307 = canada_sum_2017; expected 30963.0
quietly summarize value if role == "canada2017"
scalar f307 = r(sum)
display "canada_sum_2017 = " %20.6f f307
* f308 = mexico_sum_2017; expected 5137.0
quietly summarize value if role == "mexico2017"
scalar f308 = r(sum)
display "mexico_sum_2017 = " %20.6f f308
* f309 = opec_sum_2017; expected 29057.0
quietly summarize value if role == "opec2017"
scalar f309 = r(sum)
display "opec_sum_2017 = " %20.6f f309
* f310 = saudi_sum_2017; expected 9376.0
quietly summarize value if role == "saudi2017"
scalar f310 = r(sum)
display "saudi_sum_2017 = " %20.6f f310
* f311 = iraq_sum_2017; expected 5268.0
quietly summarize value if role == "iraq2017"
scalar f311 = r(sum)
display "iraq_sum_2017 = " %20.6f f311
* f312 = venezuela_sum_2017; expected 5975.0
quietly summarize value if role == "venezuela2017"
scalar f312 = r(sum)
display "venezuela_sum_2017 = " %20.6f f312
* f313 = brazil_sum_2017; expected 1877.0
quietly summarize value if role == "brazil2017"
scalar f313 = r(sum)
display "brazil_sum_2017 = " %20.6f f313
* f314 = colombia_sum_2017; expected 3124.0
quietly summarize value if role == "colombia2017"
scalar f314 = r(sum)
display "colombia_sum_2017 = " %20.6f f314
* f315 = gulf_pct_2017; expected 22.40484667825895
scalar f315 = f306/f305*100
display "gulf_pct_2017 = " %20.6f f315
* f316 = canada_pct_2017; expected 42.72998261157572
scalar f316 = f307/f305*100
display "canada_pct_2017 = " %20.6f f316
* f317 = mexico_pct_2017; expected 7.089232977284646
scalar f317 = f308/f305*100
display "mexico_pct_2017 = " %20.6f f317
* f318 = opec_pct_2017; expected 40.09963843117772
scalar f318 = f309/f305*100
display "opec_pct_2017 = " %20.6f f318
* f319 = saudi_pct_2017; expected 12.93919571637548
scalar f319 = f310/f305*100
display "saudi_pct_2017 = " %20.6f f319
* f320 = iraq_pct_2017; expected 7.270017388424277
scalar f320 = f311/f305*100
display "iraq_pct_2017 = " %20.6f f320
* f321 = venezuela_pct_2017; expected 8.245701195109161
scalar f321 = f312/f305*100
display "venezuela_pct_2017 = " %20.6f f321
* f322 = brazil_pct_2017; expected 2.5903232038861748
scalar f322 = f313/f305*100
display "brazil_pct_2017 = " %20.6f f322
* f323 = colombia_pct_2017; expected 4.311225193894732
scalar f323 = f314/f305*100
display "colombia_pct_2017 = " %20.6f f323
* f324 = total_sum_2018; expected 71229.0
quietly summarize value if role == "total2018"
scalar f324 = r(sum)
display "total_sum_2018 = " %20.6f f324
* f325 = gulf_sum_2018; expected 13668.0
quietly summarize value if role == "gulf2018"
scalar f325 = r(sum)
display "gulf_sum_2018 = " %20.6f f325
* f326 = canada_sum_2018; expected 33263.0
quietly summarize value if role == "canada2018"
scalar f326 = r(sum)
display "canada_sum_2018 = " %20.6f f326
* f327 = mexico_sum_2018; expected 6161.0
quietly summarize value if role == "mexico2018"
scalar f327 = r(sum)
display "mexico_sum_2018 = " %20.6f f327
* f328 = opec_sum_2018; expected 23977.0
quietly summarize value if role == "opec2018"
scalar f328 = r(sum)
display "opec_sum_2018 = " %20.6f f328
* f329 = saudi_sum_2018; expected 7539.0
quietly summarize value if role == "saudi2018"
scalar f329 = r(sum)
display "saudi_sum_2018 = " %20.6f f329
* f330 = iraq_sum_2018; expected 5235.0
quietly summarize value if role == "iraq2018"
scalar f330 = r(sum)
display "iraq_sum_2018 = " %20.6f f330
* f331 = venezuela_sum_2018; expected 4547.0
quietly summarize value if role == "venezuela2018"
scalar f331 = r(sum)
display "venezuela_sum_2018 = " %20.6f f331
* f332 = brazil_sum_2018; expected 1268.0
quietly summarize value if role == "brazil2018"
scalar f332 = r(sum)
display "brazil_sum_2018 = " %20.6f f332
* f333 = colombia_sum_2018; expected 2879.0
quietly summarize value if role == "colombia2018"
scalar f333 = r(sum)
display "colombia_sum_2018 = " %20.6f f333
* f334 = gulf_pct_2018; expected 19.188813545044855
scalar f334 = f325/f324*100
display "gulf_pct_2018 = " %20.6f f334
* f335 = canada_pct_2018; expected 46.698676101026265
scalar f335 = f326/f324*100
display "canada_pct_2018 = " %20.6f f335
* f336 = mexico_pct_2018; expected 8.649566889890353
scalar f336 = f327/f324*100
display "mexico_pct_2018 = " %20.6f f336
* f337 = opec_pct_2018; expected 33.66185121228713
scalar f337 = f328/f324*100
display "opec_pct_2018 = " %20.6f f337
* f338 = saudi_pct_2018; expected 10.584172177062714
scalar f338 = f329/f324*100
display "saudi_pct_2018 = " %20.6f f338
* f339 = iraq_pct_2018; expected 7.3495345996714825
scalar f339 = f330/f324*100
display "iraq_pct_2018 = " %20.6f f339
* f340 = venezuela_pct_2018; expected 6.3836358786449345
scalar f340 = f331/f324*100
display "venezuela_pct_2018 = " %20.6f f340
* f341 = brazil_pct_2018; expected 1.7801738056128824
scalar f341 = f332/f324*100
display "brazil_pct_2018 = " %20.6f f341
* f342 = colombia_pct_2018; expected 4.041893049179407
scalar f342 = f333/f324*100
display "colombia_pct_2018 = " %20.6f f342
* f343 = total_sum_2019; expected 62681.0
quietly summarize value if role == "total2019"
scalar f343 = r(sum)
display "total_sum_2019 = " %20.6f f343
* f344 = gulf_sum_2019; expected 8386.0
quietly summarize value if role == "gulf2019"
scalar f344 = r(sum)
display "gulf_sum_2019 = " %20.6f f344
* f345 = canada_sum_2019; expected 34481.0
quietly summarize value if role == "canada2019"
scalar f345 = r(sum)
display "canada_sum_2019 = " %20.6f f345
* f346 = mexico_sum_2019; expected 5543.0
quietly summarize value if role == "mexico2019"
scalar f346 = r(sum)
display "mexico_sum_2019 = " %20.6f f346
* f347 = opec_sum_2019; expected 14031.0
quietly summarize value if role == "opec2019"
scalar f347 = r(sum)
display "opec_sum_2019 = " %20.6f f347
* f348 = saudi_sum_2019; expected 4781.0
quietly summarize value if role == "saudi2019"
scalar f348 = r(sum)
display "saudi_sum_2019 = " %20.6f f348
* f349 = iraq_sum_2019; expected 3110.0
quietly summarize value if role == "iraq2019"
scalar f349 = r(sum)
display "iraq_sum_2019 = " %20.6f f349
* f350 = venezuela_sum_2019; expected 975.0
quietly summarize value if role == "venezuela2019"
scalar f350 = r(sum)
display "venezuela_sum_2019 = " %20.6f f350
* f351 = brazil_sum_2019; expected 1040.0
quietly summarize value if role == "brazil2019"
scalar f351 = r(sum)
display "brazil_sum_2019 = " %20.6f f351
* f352 = colombia_sum_2019; expected 3089.0
quietly summarize value if role == "colombia2019"
scalar f352 = r(sum)
display "colombia_sum_2019 = " %20.6f f352
* f353 = gulf_pct_2019; expected 13.378854836393803
scalar f353 = f344/f343*100
display "gulf_pct_2019 = " %20.6f f353
* f354 = canada_pct_2019; expected 55.010290199582016
scalar f354 = f345/f343*100
display "canada_pct_2019 = " %20.6f f354
* f355 = mexico_pct_2019; expected 8.843190121408401
scalar f355 = f346/f343*100
display "mexico_pct_2019 = " %20.6f f355
* f356 = opec_pct_2019; expected 22.384773695378186
scalar f356 = f347/f343*100
display "opec_pct_2019 = " %20.6f f356
* f357 = saudi_pct_2019; expected 7.627510728929021
scalar f357 = f348/f343*100
display "saudi_pct_2019 = " %20.6f f357
* f358 = iraq_pct_2019; expected 4.961631116287232
scalar f358 = f349/f343*100
display "iraq_pct_2019 = " %20.6f f358
* f359 = venezuela_pct_2019; expected 1.5554952856527497
scalar f359 = f350/f343*100
display "venezuela_pct_2019 = " %20.6f f359
* f360 = brazil_pct_2019; expected 1.659194971362933
scalar f360 = f351/f343*100
display "brazil_pct_2019 = " %20.6f f360
* f361 = colombia_pct_2019; expected 4.928128140903942
scalar f361 = f352/f343*100
display "colombia_pct_2019 = " %20.6f f361
* f362 = total_sum_2020; expected 53947.0
quietly summarize value if role == "total2020"
scalar f362 = r(sum)
display "total_sum_2020 = " %20.6f f362
* f363 = gulf_sum_2020; expected 7344.0
quietly summarize value if role == "gulf2020"
scalar f363 = r(sum)
display "gulf_sum_2020 = " %20.6f f363
* f364 = canada_sum_2020; expected 32205.0
quietly summarize value if role == "canada2020"
scalar f364 = r(sum)
display "canada_sum_2020 = " %20.6f f364
* f365 = mexico_sum_2020; expected 6195.0
quietly summarize value if role == "mexico2020"
scalar f365 = r(sum)
display "mexico_sum_2020 = " %20.6f f365
* f366 = opec_sum_2020; expected 8309.0
quietly summarize value if role == "opec2020"
scalar f366 = r(sum)
display "opec_sum_2020 = " %20.6f f366
* f367 = saudi_sum_2020; expected 5322.0
quietly summarize value if role == "saudi2020"
scalar f367 = r(sum)
display "saudi_sum_2020 = " %20.6f f367
* f368 = iraq_sum_2020; expected 1790.0
quietly summarize value if role == "iraq2020"
scalar f368 = r(sum)
display "iraq_sum_2020 = " %20.6f f368
* f369 = brazil_sum_2020; expected 576.0
quietly summarize value if role == "brazil2020"
scalar f369 = r(sum)
display "brazil_sum_2020 = " %20.6f f369
* f370 = colombia_sum_2020; expected 2440.0
quietly summarize value if role == "colombia2020"
scalar f370 = r(sum)
display "colombia_sum_2020 = " %20.6f f370
* f371 = gulf_pct_2020; expected 13.613361261979351
scalar f371 = f363/f362*100
display "gulf_pct_2020 = " %20.6f f371
* f372 = canada_pct_2020; expected 59.6974808608449
scalar f372 = f364/f362*100
display "canada_pct_2020 = " %20.6f f372
* f373 = mexico_pct_2020; expected 11.483493058001372
scalar f373 = f365/f362*100
display "mexico_pct_2020 = " %20.6f f373
* f374 = opec_pct_2020; expected 15.402153965929525
scalar f374 = f366/f362*100
display "opec_pct_2020 = " %20.6f f374
* f375 = saudi_pct_2020; expected 9.865238104065101
scalar f375 = f367/f362*100
display "saudi_pct_2020 = " %20.6f f375
* f376 = iraq_pct_2020; expected 3.318071440487886
scalar f376 = f368/f362*100
display "iraq_pct_2020 = " %20.6f f376
* f377 = brazil_pct_2020; expected 1.0677146087826943
scalar f377 = f369/f362*100
display "brazil_pct_2020 = " %20.6f f377
* f378 = colombia_pct_2020; expected 4.522957717760024
scalar f378 = f370/f362*100
display "colombia_pct_2020 = " %20.6f f378
* f379 = total_sum_2021; expected 54608.0
quietly summarize value if role == "total2021"
scalar f379 = r(sum)
display "total_sum_2021 = " %20.6f f379
* f380 = gulf_sum_2021; expected 4575.0
quietly summarize value if role == "gulf2021"
scalar f380 = r(sum)
display "gulf_sum_2021 = " %20.6f f380
* f381 = canada_sum_2021; expected 33450.0
quietly summarize value if role == "canada2021"
scalar f381 = r(sum)
display "canada_sum_2021 = " %20.6f f381
* f382 = mexico_sum_2021; expected 5472.0
quietly summarize value if role == "mexico2021"
scalar f382 = r(sum)
display "mexico_sum_2021 = " %20.6f f382
* f383 = opec_sum_2021; expected 6922.0
quietly summarize value if role == "opec2021"
scalar f383 = r(sum)
display "opec_sum_2021 = " %20.6f f383
* f384 = saudi_sum_2021; expected 2942.0
quietly summarize value if role == "saudi2021"
scalar f384 = r(sum)
display "saudi_sum_2021 = " %20.6f f384
* f385 = iraq_sum_2021; expected 1242.0
quietly summarize value if role == "iraq2021"
scalar f385 = r(sum)
display "iraq_sum_2021 = " %20.6f f385
* f386 = brazil_sum_2021; expected 878.0
quietly summarize value if role == "brazil2021"
scalar f386 = r(sum)
display "brazil_sum_2021 = " %20.6f f386
* f387 = colombia_sum_2021; expected 1578.0
quietly summarize value if role == "colombia2021"
scalar f387 = r(sum)
display "colombia_sum_2021 = " %20.6f f387
* f388 = gulf_pct_2021; expected 8.37789334895986
scalar f388 = f380/f379*100
display "gulf_pct_2021 = " %20.6f f388
* f389 = canada_pct_2021; expected 61.25476120714913
scalar f389 = f381/f379*100
display "canada_pct_2021 = " %20.6f f389
* f390 = mexico_pct_2021; expected 10.020509815411662
scalar f390 = f382/f379*100
display "mexico_pct_2021 = " %20.6f f390
* f391 = opec_pct_2021; expected 12.67579841781424
scalar f391 = f383/f379*100
display "opec_pct_2021 = " %20.6f f391
* f392 = saudi_pct_2021; expected 5.387489012598887
scalar f392 = f384/f379*100
display "saudi_pct_2021 = " %20.6f f392
* f393 = iraq_pct_2021; expected 2.274392030471726
scalar f393 = f385/f379*100
display "iraq_pct_2021 = " %20.6f f393
* f394 = brazil_pct_2021; expected 1.6078230295927338
scalar f394 = f386/f379*100
display "brazil_pct_2021 = " %20.6f f394
* f395 = colombia_pct_2021; expected 2.8896864928215646
scalar f395 = f387/f379*100
display "colombia_pct_2021 = " %20.6f f395
* f396 = total_sum_2022; expected 56871.0
quietly summarize value if role == "total2022"
scalar f396 = r(sum)
display "total_sum_2022 = " %20.6f f396
* f397 = gulf_sum_2022; expected 6658.0
quietly summarize value if role == "gulf2022"
scalar f397 = r(sum)
display "gulf_sum_2022 = " %20.6f f397
* f398 = canada_sum_2022; expected 34526.0
quietly summarize value if role == "canada2022"
scalar f398 = r(sum)
display "canada_sum_2022 = " %20.6f f398
* f399 = mexico_sum_2022; expected 5882.0
quietly summarize value if role == "mexico2022"
scalar f399 = r(sum)
display "mexico_sum_2022 = " %20.6f f399
* f400 = opec_sum_2022; expected 8702.0
quietly summarize value if role == "opec2022"
scalar f400 = r(sum)
display "opec_sum_2022 = " %20.6f f400
* f401 = saudi_sum_2022; expected 4114.0
quietly summarize value if role == "saudi2022"
scalar f401 = r(sum)
display "saudi_sum_2022 = " %20.6f f401
* f402 = iraq_sum_2022; expected 2193.0
quietly summarize value if role == "iraq2022"
scalar f402 = r(sum)
display "iraq_sum_2022 = " %20.6f f402
* f403 = brazil_sum_2022; expected 1215.0
quietly summarize value if role == "brazil2022"
scalar f403 = r(sum)
display "brazil_sum_2022 = " %20.6f f403
* f404 = colombia_sum_2022; expected 2037.0
quietly summarize value if role == "colombia2022"
scalar f404 = r(sum)
display "colombia_sum_2022 = " %20.6f f404
* f405 = gulf_pct_2022; expected 11.707196989678396
scalar f405 = f397/f396*100
display "gulf_pct_2022 = " %20.6f f405
* f406 = canada_pct_2022; expected 60.709324611840835
scalar f406 = f398/f396*100
display "canada_pct_2022 = " %20.6f f406
* f407 = mexico_pct_2022; expected 10.3427054210406
scalar f407 = f399/f396*100
display "mexico_pct_2022 = " %20.6f f407
* f408 = opec_pct_2022; expected 15.30129591531712
scalar f408 = f400/f396*100
display "opec_pct_2022 = " %20.6f f408
* f409 = saudi_pct_2022; expected 7.233915352288513
scalar f409 = f401/f396*100
display "saudi_pct_2022 = " %20.6f f409
* f410 = iraq_pct_2022; expected 3.8560953737405708
scalar f410 = f402/f396*100
display "iraq_pct_2022 = " %20.6f f410
* f411 = brazil_pct_2022; expected 2.1364139895553094
scalar f411 = f403/f396*100
display "brazil_pct_2022 = " %20.6f f411
* f412 = colombia_pct_2022; expected 3.58179036767421
scalar f412 = f404/f396*100
display "colombia_pct_2022 = " %20.6f f412
* f413 = total_sum_2023; expected 58414.0
quietly summarize value if role == "total2023"
scalar f413 = r(sum)
display "total_sum_2023 = " %20.6f f413
* f414 = gulf_sum_2023; expected 5897.0
quietly summarize value if role == "gulf2023"
scalar f414 = r(sum)
display "gulf_sum_2023 = " %20.6f f414
* f415 = canada_sum_2023; expected 34663.0
quietly summarize value if role == "canada2023"
scalar f415 = r(sum)
display "canada_sum_2023 = " %20.6f f415
* f416 = mexico_sum_2023; expected 6591.0
quietly summarize value if role == "mexico2023"
scalar f416 = r(sum)
display "mexico_sum_2023 = " %20.6f f416
* f417 = opec_sum_2023; expected 9737.0
quietly summarize value if role == "opec2023"
scalar f417 = r(sum)
display "opec_sum_2023 = " %20.6f f417
* f418 = saudi_sum_2023; expected 3457.0
quietly summarize value if role == "saudi2023"
scalar f418 = r(sum)
display "saudi_sum_2023 = " %20.6f f418
* f419 = iraq_sum_2023; expected 2049.0
quietly summarize value if role == "iraq2023"
scalar f419 = r(sum)
display "iraq_sum_2023 = " %20.6f f419
* f420 = venezuela_sum_2023; expected 1104.0
quietly summarize value if role == "venezuela2023"
scalar f420 = r(sum)
display "venezuela_sum_2023 = " %20.6f f420
* f421 = brazil_sum_2023; expected 1509.0
quietly summarize value if role == "brazil2023"
scalar f421 = r(sum)
display "brazil_sum_2023 = " %20.6f f421
* f422 = colombia_sum_2023; expected 1825.0
quietly summarize value if role == "colombia2023"
scalar f422 = r(sum)
display "colombia_sum_2023 = " %20.6f f422
* f423 = gulf_pct_2023; expected 10.095182661690691
scalar f423 = f414/f413*100
display "gulf_pct_2023 = " %20.6f f423
* f424 = canada_pct_2023; expected 59.34022665799294
scalar f424 = f415/f413*100
display "canada_pct_2023 = " %20.6f f424
* f425 = mexico_pct_2023; expected 11.283254014448591
scalar f425 = f416/f413*100
display "mexico_pct_2023 = " %20.6f f425
* f426 = opec_pct_2023; expected 16.668949224500977
scalar f426 = f417/f413*100
display "opec_pct_2023 = " %20.6f f426
* f427 = saudi_pct_2023; expected 5.918101824904989
scalar f427 = f418/f413*100
display "saudi_pct_2023 = " %20.6f f427
* f428 = iraq_pct_2023; expected 3.5077207518745506
scalar f428 = f419/f413*100
display "iraq_pct_2023 = " %20.6f f428
* f429 = venezuela_pct_2023; expected 1.889957886807957
scalar f429 = f420/f413*100
display "venezuela_pct_2023 = " %20.6f f429
* f430 = brazil_pct_2023; expected 2.5832848289793544
scalar f430 = f421/f413*100
display "brazil_pct_2023 = " %20.6f f430
* f431 = colombia_pct_2023; expected 3.1242510357106172
scalar f431 = f422/f413*100
display "colombia_pct_2023 = " %20.6f f431
* f432 = total_sum_2024; expected 59560.0
quietly summarize value if role == "total2024"
scalar f432 = r(sum)
display "total_sum_2024 = " %20.6f f432
* f433 = gulf_sum_2024; expected 4933.0
quietly summarize value if role == "gulf2024"
scalar f433 = r(sum)
display "gulf_sum_2024 = " %20.6f f433
* f434 = canada_sum_2024; expected 36560.0
quietly summarize value if role == "canada2024"
scalar f434 = r(sum)
display "canada_sum_2024 = " %20.6f f434
* f435 = mexico_sum_2024; expected 4286.0
quietly summarize value if role == "mexico2024"
scalar f435 = r(sum)
display "mexico_sum_2024 = " %20.6f f435
* f436 = opec_sum_2024; expected 9139.0
quietly summarize value if role == "opec2024"
scalar f436 = r(sum)
display "opec_sum_2024 = " %20.6f f436
* f437 = saudi_sum_2024; expected 2695.0
quietly summarize value if role == "saudi2024"
scalar f437 = r(sum)
display "saudi_sum_2024 = " %20.6f f437
* f438 = iraq_sum_2024; expected 1769.0
quietly summarize value if role == "iraq2024"
scalar f438 = r(sum)
display "iraq_sum_2024 = " %20.6f f438
* f439 = venezuela_sum_2024; expected 1904.0
quietly summarize value if role == "venezuela2024"
scalar f439 = r(sum)
display "venezuela_sum_2024 = " %20.6f f439
* f440 = brazil_sum_2024; expected 1914.0
quietly summarize value if role == "brazil2024"
scalar f440 = r(sum)
display "brazil_sum_2024 = " %20.6f f440
* f441 = colombia_sum_2024; expected 1892.0
quietly summarize value if role == "colombia2024"
scalar f441 = r(sum)
display "colombia_sum_2024 = " %20.6f f441
* f442 = gulf_pct_2024; expected 8.282404298186702
scalar f442 = f433/f432*100
display "gulf_pct_2024 = " %20.6f f442
* f443 = canada_pct_2024; expected 61.383478844862324
scalar f443 = f434/f432*100
display "canada_pct_2024 = " %20.6f f443
* f444 = mexico_pct_2024; expected 7.196104768300874
scalar f444 = f435/f432*100
display "mexico_pct_2024 = " %20.6f f444
* f445 = opec_pct_2024; expected 15.344190732034924
scalar f445 = f436/f432*100
display "opec_pct_2024 = " %20.6f f445
* f446 = saudi_pct_2024; expected 4.524848891873741
scalar f446 = f437/f432*100
display "saudi_pct_2024 = " %20.6f f446
* f447 = iraq_pct_2024; expected 2.9701141705842846
scalar f447 = f438/f432*100
display "iraq_pct_2024 = " %20.6f f447
* f448 = venezuela_pct_2024; expected 3.1967763599731365
scalar f448 = f439/f432*100
display "venezuela_pct_2024 = " %20.6f f448
* f449 = brazil_pct_2024; expected 3.213566151779718
scalar f449 = f440/f432*100
display "brazil_pct_2024 = " %20.6f f449
* f450 = colombia_pct_2024; expected 3.1766286098052383
scalar f450 = f441/f432*100
display "colombia_pct_2024 = " %20.6f f450
* f451 = total_sum_2025; expected 55906.0
quietly summarize value if role == "total2025"
scalar f451 = r(sum)
display "total_sum_2025 = " %20.6f f451
* f452 = gulf_sum_2025; expected 4358.0
quietly summarize value if role == "gulf2025"
scalar f452 = r(sum)
display "gulf_sum_2025 = " %20.6f f452
* f453 = canada_sum_2025; expected 35222.0
quietly summarize value if role == "canada2025"
scalar f453 = r(sum)
display "canada_sum_2025 = " %20.6f f453
* f454 = mexico_sum_2025; expected 3562.0
quietly summarize value if role == "mexico2025"
scalar f454 = r(sum)
display "mexico_sum_2025 = " %20.6f f454
* f455 = opec_sum_2025; expected 7422.0
quietly summarize value if role == "opec2025"
scalar f455 = r(sum)
display "opec_sum_2025 = " %20.6f f455
* f456 = saudi_sum_2025; expected 2373.0
quietly summarize value if role == "saudi2025"
scalar f456 = r(sum)
display "saudi_sum_2025 = " %20.6f f456
* f457 = iraq_sum_2025; expected 1570.0
quietly summarize value if role == "iraq2025"
scalar f457 = r(sum)
display "iraq_sum_2025 = " %20.6f f457
* f458 = venezuela_sum_2025; expected 1271.0
quietly summarize value if role == "venezuela2025"
scalar f458 = r(sum)
display "venezuela_sum_2025 = " %20.6f f458
* f459 = brazil_sum_2025; expected 1983.0
quietly summarize value if role == "brazil2025"
scalar f459 = r(sum)
display "brazil_sum_2025 = " %20.6f f459
* f460 = colombia_sum_2025; expected 1839.0
quietly summarize value if role == "colombia2025"
scalar f460 = r(sum)
display "colombia_sum_2025 = " %20.6f f460
* f461 = gulf_pct_2025; expected 7.795227703645405
scalar f461 = f452/f451*100
display "gulf_pct_2025 = " %20.6f f461
* f462 = canada_pct_2025; expected 63.002182234464996
scalar f462 = f453/f451*100
display "canada_pct_2025 = " %20.6f f462
* f463 = mexico_pct_2025; expected 6.371409151075019
scalar f463 = f454/f451*100
display "mexico_pct_2025 = " %20.6f f463
* f464 = opec_pct_2025; expected 13.275855900976637
scalar f464 = f455/f451*100
display "opec_pct_2025 = " %20.6f f464
* f465 = saudi_pct_2025; expected 4.244624906092369
scalar f465 = f456/f451*100
display "saudi_pct_2025 = " %20.6f f465
* f466 = iraq_pct_2025; expected 2.808285336099882
scalar f466 = f457/f451*100
display "iraq_pct_2025 = " %20.6f f466
* f467 = venezuela_pct_2025; expected 2.273459020498694
scalar f467 = f458/f451*100
display "venezuela_pct_2025 = " %20.6f f467
* f468 = brazil_pct_2025; expected 3.547025364003863
scalar f468 = f459/f451*100
display "brazil_pct_2025 = " %20.6f f468
* f469 = colombia_pct_2025; expected 3.289450148463492
scalar f469 = f460/f451*100
display "colombia_pct_2025 = " %20.6f f469
* f470 = total_sum_2026; expected 56885.0
quietly summarize value if role == "total2026"
scalar f470 = r(sum)
display "total_sum_2026 = " %20.6f f470
* f471 = gulf_sum_2026; expected 3897.0
quietly summarize value if role == "gulf2026"
scalar f471 = r(sum)
display "gulf_sum_2026 = " %20.6f f471
* f472 = canada_sum_2026; expected 36097.0
quietly summarize value if role == "canada2026"
scalar f472 = r(sum)
display "canada_sum_2026 = " %20.6f f472
* f473 = mexico_sum_2026; expected 2549.0
quietly summarize value if role == "mexico2026"
scalar f473 = r(sum)
display "mexico_sum_2026 = " %20.6f f473
* f474 = opec_sum_2026; expected 9443.0
quietly summarize value if role == "opec2026"
scalar f474 = r(sum)
display "opec_sum_2026 = " %20.6f f474
* f475 = saudi_sum_2026; expected 2296.0
quietly summarize value if role == "saudi2026"
scalar f475 = r(sum)
display "saudi_sum_2026 = " %20.6f f475
* f476 = iraq_sum_2026; expected 940.0
quietly summarize value if role == "iraq2026"
scalar f476 = r(sum)
display "iraq_sum_2026 = " %20.6f f476
* f477 = venezuela_sum_2026; expected 4373.0
quietly summarize value if role == "venezuela2026"
scalar f477 = r(sum)
display "venezuela_sum_2026 = " %20.6f f477
* f478 = brazil_sum_2026; expected 1510.0
quietly summarize value if role == "brazil2026"
scalar f478 = r(sum)
display "brazil_sum_2026 = " %20.6f f478
* f479 = colombia_sum_2026; expected 1678.0
quietly summarize value if role == "colombia2026"
scalar f479 = r(sum)
display "colombia_sum_2026 = " %20.6f f479
* f480 = gulf_pct_2026; expected 6.85066361958337
scalar f480 = f471/f470*100
display "gulf_pct_2026 = " %20.6f f480
* f481 = canada_pct_2026; expected 63.45609563153731
scalar f481 = f472/f470*100
display "canada_pct_2026 = " %20.6f f481
* f482 = mexico_pct_2026; expected 4.480970378834491
scalar f482 = f473/f470*100
display "mexico_pct_2026 = " %20.6f f482
* f483 = opec_pct_2026; expected 16.600158213940404
scalar f483 = f474/f470*100
display "opec_pct_2026 = " %20.6f f483
* f484 = saudi_pct_2026; expected 4.036213413026281
scalar f484 = f475/f470*100
display "saudi_pct_2026 = " %20.6f f484
* f485 = iraq_pct_2026; expected 1.6524567109079722
scalar f485 = f476/f470*100
display "iraq_pct_2026 = " %20.6f f485
* f486 = venezuela_pct_2026; expected 7.687439571064428
scalar f486 = f477/f470*100
display "venezuela_pct_2026 = " %20.6f f486
* f487 = brazil_pct_2026; expected 2.654478333479828
scalar f487 = f478/f470*100
display "brazil_pct_2026 = " %20.6f f487
* f488 = colombia_pct_2026; expected 2.949811022237848
scalar f488 = f479/f470*100
display "colombia_pct_2026 = " %20.6f f488
