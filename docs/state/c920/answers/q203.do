* Reprint the figures of question q203 of chain 920 from q203.csv (Stata; not run here).
* Do homes or businesses use more of the country's electricity, and has that changed?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q203.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = RES_2001; expected 939196255.4
quietly summarize value if role == "RES2001"
scalar f1 = r(sum)
display "RES_2001 = " %20.6f f1
* f2 = COM_2001; expected 825028606.77
quietly summarize value if role == "COM2001"
scalar f2 = r(sum)
display "COM_2001 = " %20.6f f2
* f3 = IND_2001; expected 755470124.85
quietly summarize value if role == "IND2001"
scalar f3 = r(sum)
display "IND_2001 = " %20.6f f3
* f4 = ALL_2001; expected 2605254733.55
quietly summarize value if role == "ALL2001"
scalar f4 = r(sum)
display "ALL_2001 = " %20.6f f4
* f5 = RES_share_2001; expected 36.05007384902521
scalar f5 = f1/f4*100
display "RES_share_2001 = " %20.6f f5
* f6 = COM_share_2001; expected 31.66786710510226
scalar f6 = f2/f4*100
display "COM_share_2001 = " %20.6f f6
* f7 = IND_share_2001; expected 28.997936943408725
scalar f7 = f3/f4*100
display "IND_share_2001 = " %20.6f f7
* f8 = RES_2002; expected 972559843.29
quietly summarize value if role == "RES2002"
scalar f8 = r(sum)
display "RES_2002 = " %20.6f f8
* f9 = COM_2002; expected 833034875.05
quietly summarize value if role == "COM2002"
scalar f9 = r(sum)
display "COM_2002 = " %20.6f f9
* f10 = IND_2002; expected 747091860.9399999
quietly summarize value if role == "IND2002"
scalar f10 = r(sum)
display "IND_2002 = " %20.6f f10
* f11 = ALL_2002; expected 2631792063.4700003
quietly summarize value if role == "ALL2002"
scalar f11 = r(sum)
display "ALL_2002 = " %20.6f f11
* f12 = RES_share_2002; expected 36.95428133511757
scalar f12 = f8/f11*100
display "RES_share_2002 = " %20.6f f12
* f13 = COM_share_2002; expected 31.652761880877815
scalar f13 = f9/f11*100
display "COM_share_2002 = " %20.6f f13
* f14 = IND_share_2002; expected 28.387191804012218
scalar f14 = f10/f11*100
display "IND_share_2002 = " %20.6f f14
* f15 = RES_2003; expected 986300517.53
quietly summarize value if role == "RES2003"
scalar f15 = r(sum)
display "RES_2003 = " %20.6f f15
* f16 = COM_2003; expected 908216910.55
quietly summarize value if role == "COM2003"
scalar f16 = r(sum)
display "COM_2003 = " %20.6f f16
* f17 = IND_2003; expected 759940186.2
quietly summarize value if role == "IND2003"
scalar f17 = r(sum)
display "IND_2003 = " %20.6f f17
* f18 = ALL_2003; expected 2659541426.71
quietly summarize value if role == "ALL2003"
scalar f18 = r(sum)
display "ALL_2003 = " %20.6f f18
* f19 = RES_share_2003; expected 37.085360191215685
scalar f19 = f15/f18*100
display "RES_share_2003 = " %20.6f f19
* f20 = COM_share_2003; expected 34.14938009345147
scalar f20 = f16/f18*100
display "COM_share_2003 = " %20.6f f20
* f21 = IND_share_2003; expected 28.574105993155673
scalar f21 = f17/f18*100
display "IND_share_2003 = " %20.6f f21
* f22 = RES_2004; expected 994909236.64
quietly summarize value if role == "RES2004"
scalar f22 = r(sum)
display "RES_2004 = " %20.6f f22
* f23 = COM_2004; expected 930366025.13
quietly summarize value if role == "COM2004"
scalar f23 = r(sum)
display "COM_2004 = " %20.6f f23
* f24 = IND_2004; expected 764846639.29
quietly summarize value if role == "IND2004"
scalar f24 = r(sum)
display "IND_2004 = " %20.6f f24
* f25 = ALL_2004; expected 2695529953.02
quietly summarize value if role == "ALL2004"
scalar f25 = r(sum)
display "ALL_2004 = " %20.6f f25
* f26 = RES_share_2004; expected 36.90959677614898
scalar f26 = f22/f25*100
display "RES_share_2004 = " %20.6f f26
* f27 = COM_share_2004; expected 34.51514326849318
scalar f27 = f23/f25*100
display "COM_share_2004 = " %20.6f f27
* f28 = IND_share_2004; expected 28.374629576387612
scalar f28 = f24/f25*100
display "IND_share_2004 = " %20.6f f28
* f29 = RES_2005; expected 1044677435.58
quietly summarize value if role == "RES2005"
scalar f29 = r(sum)
display "RES_2005 = " %20.6f f29
* f30 = COM_2005; expected 964274375.45
quietly summarize value if role == "COM2005"
scalar f30 = r(sum)
display "COM_2005 = " %20.6f f30
* f31 = IND_2005; expected 766813476.14
quietly summarize value if role == "IND2005"
scalar f31 = r(sum)
display "IND_2005 = " %20.6f f31
* f32 = ALL_2005; expected 2781414064.11
quietly summarize value if role == "ALL2005"
scalar f32 = r(sum)
display "ALL_2005 = " %20.6f f32
* f33 = RES_share_2005; expected 37.55922029229679
scalar f33 = f29/f32*100
display "RES_share_2005 = " %20.6f f33
* f34 = COM_share_2005; expected 34.6684942703254
scalar f34 = f30/f32*100
display "COM_share_2005 = " %20.6f f34
* f35 = IND_share_2005; expected 27.569195325305362
scalar f35 = f31/f32*100
display "IND_share_2005 = " %20.6f f35
* f36 = RES_2006; expected 1045549372.02
quietly summarize value if role == "RES2006"
scalar f36 = r(sum)
display "RES_2006 = " %20.6f f36
* f37 = COM_2006; expected 984967026.4100001
quietly summarize value if role == "COM2006"
scalar f37 = r(sum)
display "COM_2006 = " %20.6f f37
* f38 = IND_2006; expected 765369802.9300001
quietly summarize value if role == "IND2006"
scalar f38 = r(sum)
display "IND_2006 = " %20.6f f38
* f39 = ALL_2006; expected 2801431609.09
quietly summarize value if role == "ALL2006"
scalar f39 = r(sum)
display "ALL_2006 = " %20.6f f39
* f40 = RES_share_2006; expected 37.32196669115295
scalar f40 = f36/f39*100
display "RES_share_2006 = " %20.6f f40
* f41 = COM_share_2006; expected 35.15941717848863
scalar f41 = f37/f39*100
display "COM_share_2006 = " %20.6f f41
* f42 = IND_share_2006; expected 27.320667063459673
scalar f42 = f38/f39*100
display "IND_share_2006 = " %20.6f f42
* f43 = RES_2007; expected 1075174288.65
quietly summarize value if role == "RES2007"
scalar f43 = r(sum)
display "RES_2007 = " %20.6f f43
* f44 = COM_2007; expected 1011322173.24
quietly summarize value if role == "COM2007"
scalar f44 = r(sum)
display "COM_2007 = " %20.6f f44
* f45 = IND_2007; expected 770093453.14
quietly summarize value if role == "IND2007"
scalar f45 = r(sum)
display "IND_2007 = " %20.6f f45
* f46 = ALL_2007; expected 2862774484.44
quietly summarize value if role == "ALL2007"
scalar f46 = r(sum)
display "ALL_2007 = " %20.6f f46
* f47 = RES_share_2007; expected 37.55707250060669
scalar f47 = f43/f46*100
display "RES_share_2007 = " %20.6f f47
* f48 = COM_share_2007; expected 35.32664478941062
scalar f48 = f44/f46*100
display "COM_share_2007 = " %20.6f f48
* f49 = IND_share_2007; expected 26.90024859889169
scalar f49 = f45/f46*100
display "IND_share_2007 = " %20.6f f49
* f50 = RES_2008; expected 1063589171.76
quietly summarize value if role == "RES2008"
scalar f50 = r(sum)
display "RES_2008 = " %20.6f f50
* f51 = COM_2008; expected 1015683200.81
quietly summarize value if role == "COM2008"
scalar f51 = r(sum)
display "COM_2008 = " %20.6f f51
* f52 = IND_2008; expected 769944571.19
quietly summarize value if role == "IND2008"
scalar f52 = r(sum)
display "IND_2008 = " %20.6f f52
* f53 = ALL_2008; expected 2854956006.36
quietly summarize value if role == "ALL2008"
scalar f53 = r(sum)
display "ALL_2008 = " %20.6f f53
* f54 = RES_share_2008; expected 37.254135243787886
scalar f54 = f50/f53*100
display "RES_share_2008 = " %20.6f f54
* f55 = COM_share_2008; expected 35.576141928189344
scalar f55 = f51/f53*100
display "COM_share_2008 = " %20.6f f55
* f56 = IND_share_2008; expected 26.968701775956987
scalar f56 = f52/f53*100
display "IND_share_2008 = " %20.6f f56
* f57 = RES_2009; expected 1049164920.75
quietly summarize value if role == "RES2009"
scalar f57 = r(sum)
display "RES_2009 = " %20.6f f57
* f58 = COM_2009; expected 990959975.2
quietly summarize value if role == "COM2009"
scalar f58 = r(sum)
display "COM_2009 = " %20.6f f58
* f59 = IND_2009; expected 685212252.55
quietly summarize value if role == "IND2009"
scalar f59 = r(sum)
display "IND_2009 = " %20.6f f59
* f60 = ALL_2009; expected 2731229922.04
quietly summarize value if role == "ALL2009"
scalar f60 = r(sum)
display "ALL_2009 = " %20.6f f60
* f61 = RES_share_2009; expected 38.41364332909628
scalar f61 = f57/f60*100
display "RES_share_2009 = " %20.6f f61
* f62 = COM_share_2009; expected 36.28255414175589
scalar f62 = f58/f60*100
display "COM_share_2009 = " %20.6f f62
* f63 = IND_share_2009; expected 25.088047220799474
scalar f63 = f59/f60*100
display "IND_share_2009 = " %20.6f f63
* f64 = RES_2010; expected 1125840346.58
quietly summarize value if role == "RES2010"
scalar f64 = r(sum)
display "RES_2010 = " %20.6f f64
* f65 = COM_2010; expected 1012193317.55
quietly summarize value if role == "COM2010"
scalar f65 = r(sum)
display "COM_2010 = " %20.6f f65
* f66 = IND_2010; expected 729213378.63
quietly summarize value if role == "IND2010"
scalar f66 = r(sum)
display "IND_2010 = " %20.6f f66
* f67 = ALL_2010; expected 2873053808.86
quietly summarize value if role == "ALL2010"
scalar f67 = r(sum)
display "ALL_2010 = " %20.6f f67
* f68 = RES_share_2010; expected 39.18619077401556
scalar f68 = f64/f67*100
display "RES_share_2010 = " %20.6f f68
* f69 = COM_share_2010; expected 35.23057293353056
scalar f69 = f65/f67*100
display "COM_share_2010 = " %20.6f f69
* f70 = IND_share_2010; expected 25.381125002992714
scalar f70 = f66/f67*100
display "IND_share_2010 = " %20.6f f70
* f71 = RES_2011; expected 1118654453.37
quietly summarize value if role == "RES2011"
scalar f71 = r(sum)
display "RES_2011 = " %20.6f f71
* f72 = COM_2011; expected 1013989376.71
quietly summarize value if role == "COM2011"
scalar f72 = r(sum)
display "COM_2011 = " %20.6f f72
* f73 = IND_2011; expected 746179817.0799999
quietly summarize value if role == "IND2011"
scalar f73 = r(sum)
display "IND_2011 = " %20.6f f73
* f74 = ALL_2011; expected 2884633930.65
quietly summarize value if role == "ALL2011"
scalar f74 = r(sum)
display "ALL_2011 = " %20.6f f74
* f75 = RES_share_2011; expected 38.77977172368389
scalar f75 = f71/f74*100
display "RES_share_2011 = " %20.6f f75
* f76 = COM_share_2011; expected 35.151405727295035
scalar f76 = f72/f74*100
display "COM_share_2011 = " %20.6f f76
* f77 = IND_share_2011; expected 25.86740068303439
scalar f77 = f73/f74*100
display "IND_share_2011 = " %20.6f f77
* f78 = RES_2012; expected 1066502440.53
quietly summarize value if role == "RES2012"
scalar f78 = r(sum)
display "RES_2012 = " %20.6f f78
* f79 = COM_2012; expected 1010867098.78
quietly summarize value if role == "COM2012"
scalar f79 = r(sum)
display "COM_2012 = " %20.6f f79
* f80 = IND_2012; expected 745511219.87
quietly summarize value if role == "IND2012"
scalar f80 = r(sum)
display "IND_2012 = " %20.6f f80
* f81 = ALL_2012; expected 2828414281.1
quietly summarize value if role == "ALL2012"
scalar f81 = r(sum)
display "ALL_2012 = " %20.6f f81
* f82 = RES_share_2012; expected 37.70672661556588
scalar f82 = f78/f81*100
display "RES_share_2012 = " %20.6f f82
* f83 = COM_share_2012; expected 35.739711312264454
scalar f83 = f79/f81*100
display "COM_share_2012 = " %20.6f f83
* f84 = IND_share_2012; expected 26.357921640109343
scalar f84 = f80/f81*100
display "IND_share_2012 = " %20.6f f84
* f85 = RES_2013; expected 1069049037.44
quietly summarize value if role == "RES2013"
scalar f85 = r(sum)
display "RES_2013 = " %20.6f f85
* f86 = COM_2013; expected 1013025271.83
quietly summarize value if role == "COM2013"
scalar f86 = r(sum)
display "COM_2013 = " %20.6f f86
* f87 = IND_2013; expected 744673433.59
quietly summarize value if role == "IND2013"
scalar f87 = r(sum)
display "IND_2013 = " %20.6f f87
* f88 = ALL_2013; expected 2832528703.43
quietly summarize value if role == "ALL2013"
scalar f88 = r(sum)
display "ALL_2013 = " %20.6f f88
* f89 = RES_share_2013; expected 37.741860696608455
scalar f89 = f85/f88*100
display "RES_share_2013 = " %20.6f f89
* f90 = COM_share_2013; expected 35.76398963241909
scalar f90 = f86/f88*100
display "COM_share_2013 = " %20.6f f90
* f91 = IND_share_2013; expected 26.290057809061253
scalar f91 = f87/f88*100
display "IND_share_2013 = " %20.6f f91
* f92 = RES_2014; expected 1088884237.91
quietly summarize value if role == "RES2014"
scalar f92 = r(sum)
display "RES_2014 = " %20.6f f92
* f93 = COM_2014; expected 1026819446.49
quietly summarize value if role == "COM2014"
scalar f93 = r(sum)
display "COM_2014 = " %20.6f f93
* f94 = IND_2014; expected 751415256.59
quietly summarize value if role == "IND2014"
scalar f94 = r(sum)
display "IND_2014 = " %20.6f f94
* f95 = ALL_2014; expected 2872988207.2200003
quietly summarize value if role == "ALL2014"
scalar f95 = r(sum)
display "ALL_2014 = " %20.6f f95
* f96 = RES_share_2014; expected 37.90075556779403
scalar f96 = f92/f95*100
display "RES_share_2014 = " %20.6f f96
* f97 = COM_share_2014; expected 35.74046854454669
scalar f97 = f93/f95*100
display "COM_share_2014 = " %20.6f f97
* f98 = IND_share_2014; expected 26.154484543363115
scalar f98 = f94/f95*100
display "IND_share_2014 = " %20.6f f98
* f99 = RES_2015; expected 1100399265.26
quietly summarize value if role == "RES2015"
scalar f99 = r(sum)
display "RES_2015 = " %20.6f f99
* f100 = COM_2015; expected 1036960372.1899999
quietly summarize value if role == "COM2015"
scalar f100 = r(sum)
display "COM_2015 = " %20.6f f100
* f101 = IND_2015; expected 746539851.28
quietly summarize value if role == "IND2015"
scalar f101 = r(sum)
display "IND_2015 = " %20.6f f101
* f102 = ALL_2015; expected 2889676957.88
quietly summarize value if role == "ALL2015"
scalar f102 = r(sum)
display "ALL_2015 = " %20.6f f102
* f103 = RES_share_2015; expected 38.08035573870179
scalar f103 = f99/f102*100
display "RES_share_2015 = " %20.6f f103
* f104 = COM_share_2015; expected 35.88499293536125
scalar f104 = f100/f102*100
display "COM_share_2015 = " %20.6f f104
* f105 = IND_share_2015; expected 25.834716550035957
scalar f105 = f101/f102*100
display "IND_share_2015 = " %20.6f f105
* f106 = RES_2016; expected 1095025240.41
quietly summarize value if role == "RES2016"
scalar f106 = r(sum)
display "RES_2016 = " %20.6f f106
* f107 = COM_2016; expected 1038996621.01
quietly summarize value if role == "COM2016"
scalar f107 = r(sum)
display "COM_2016 = " %20.6f f107
* f108 = IND_2016; expected 738080144.41
quietly summarize value if role == "IND2016"
scalar f108 = r(sum)
display "IND_2016 = " %20.6f f108
* f109 = ALL_2016; expected 2877741753.13
quietly summarize value if role == "ALL2016"
scalar f109 = r(sum)
display "ALL_2016 = " %20.6f f109
* f110 = RES_share_2016; expected 38.05154646760734
scalar f110 = f106/f109*100
display "RES_share_2016 = " %20.6f f110
* f111 = COM_share_2016; expected 36.10458165260752
scalar f111 = f107/f109*100
display "COM_share_2016 = " %20.6f f111
* f112 = IND_share_2016; expected 25.647893651583605
scalar f112 = f108/f109*100
display "IND_share_2016 = " %20.6f f112
* f113 = RES_2017; expected 1055511517.01
quietly summarize value if role == "RES2017"
scalar f113 = r(sum)
display "RES_2017 = " %20.6f f113
* f114 = COM_2017; expected 1025321881.0799999
quietly summarize value if role == "COM2017"
scalar f114 = r(sum)
display "COM_2017 = " %20.6f f114
* f115 = IND_2017; expected 741785413.4300001
quietly summarize value if role == "IND2017"
scalar f115 = r(sum)
display "IND_2017 = " %20.6f f115
* f116 = ALL_2017; expected 2828253712.44
quietly summarize value if role == "ALL2017"
scalar f116 = r(sum)
display "ALL_2017 = " %20.6f f116
* f117 = RES_share_2017; expected 37.32025568877927
scalar f117 = f113/f116*100
display "RES_share_2017 = " %20.6f f117
* f118 = COM_share_2017; expected 36.252825429704146
scalar f118 = f114/f116*100
display "COM_share_2017 = " %20.6f f118
* f119 = IND_share_2017; expected 26.227682833660797
scalar f119 = f115/f116*100
display "IND_share_2017 = " %20.6f f119
* f120 = RES_2018; expected 1135073945.86
quietly summarize value if role == "RES2018"
scalar f120 = r(sum)
display "RES_2018 = " %20.6f f120
* f121 = COM_2018; expected 1052640308.84
quietly summarize value if role == "COM2018"
scalar f121 = r(sum)
display "COM_2018 = " %20.6f f121
* f122 = IND_2018; expected 753947315.8100001
quietly summarize value if role == "IND2018"
scalar f122 = r(sum)
display "IND_2018 = " %20.6f f122
* f123 = ALL_2018; expected 2947424863.14
quietly summarize value if role == "ALL2018"
scalar f123 = r(sum)
display "ALL_2018 = " %20.6f f123
* f124 = RES_share_2018; expected 38.51069996915083
scalar f124 = f120/f123*100
display "RES_share_2018 = " %20.6f f124
* f125 = COM_share_2018; expected 35.71389798614183
scalar f125 = f121/f123*100
display "COM_share_2018 = " %20.6f f125
* f126 = IND_share_2018; expected 25.579865503570204
scalar f126 = f122/f123*100
display "IND_share_2018 = " %20.6f f126
* f127 = RES_2019; expected 1108760702.08
quietly summarize value if role == "RES2019"
scalar f127 = r(sum)
display "RES_2019 = " %20.6f f127
* f128 = COM_2019; expected 1034730163.12
quietly summarize value if role == "COM2019"
scalar f128 = r(sum)
display "COM_2019 = " %20.6f f128
* f129 = IND_2019; expected 758237302.5
quietly summarize value if role == "IND2019"
scalar f129 = r(sum)
display "IND_2019 = " %20.6f f129
* f130 = ALL_2019; expected 2907554525.26
quietly summarize value if role == "ALL2019"
scalar f130 = r(sum)
display "ALL_2019 = " %20.6f f130
* f131 = RES_share_2019; expected 38.13378880593312
scalar f131 = f127/f130*100
display "RES_share_2019 = " %20.6f f131
* f132 = COM_share_2019; expected 35.58764432895621
scalar f132 = f128/f130*100
display "COM_share_2019 = " %20.6f f132
* f133 = IND_share_2019; expected 26.07817999327791
scalar f133 = f129/f130*100
display "IND_share_2019 = " %20.6f f133
* f134 = RES_2020; expected 1129669414.81
quietly summarize value if role == "RES2020"
scalar f134 = r(sum)
display "RES_2020 = " %20.6f f134
* f135 = COM_2020; expected 975618570.6800001
quietly summarize value if role == "COM2020"
scalar f135 = r(sum)
display "COM_2020 = " %20.6f f135
* f136 = IND_2020; expected 718052050.5
quietly summarize value if role == "IND2020"
scalar f136 = r(sum)
display "IND_2020 = " %20.6f f136
* f137 = ALL_2020; expected 2828218400.35
quietly summarize value if role == "ALL2020"
scalar f137 = r(sum)
display "ALL_2020 = " %20.6f f137
* f138 = RES_share_2020; expected 39.94279277265858
scalar f138 = f134/f137*100
display "RES_share_2020 = " %20.6f f138
* f139 = COM_share_2020; expected 34.49587098928656
scalar f139 = f135/f137*100
display "COM_share_2020 = " %20.6f f139
* f140 = IND_share_2020; expected 25.3888472831921
scalar f140 = f136/f137*100
display "IND_share_2020 = " %20.6f f140
* f141 = RES_2021; expected 1148208196.18
quietly summarize value if role == "RES2021"
scalar f141 = r(sum)
display "RES_2021 = " %20.6f f141
* f142 = COM_2021; expected 1006171376.97
quietly summarize value if role == "COM2021"
scalar f142 = r(sum)
display "COM_2021 = " %20.6f f142
* f143 = IND_2021; expected 750057051.36
quietly summarize value if role == "IND2021"
scalar f143 = r(sum)
display "IND_2021 = " %20.6f f143
* f144 = ALL_2021; expected 2909225803.5299997
quietly summarize value if role == "ALL2021"
scalar f144 = r(sum)
display "ALL_2021 = " %20.6f f144
* f145 = RES_share_2021; expected 39.46782662201009
scalar f145 = f141/f144*100
display "RES_share_2021 = " %20.6f f145
* f146 = COM_share_2021; expected 34.58553735324122
scalar f146 = f142/f144*100
display "COM_share_2021 = " %20.6f f146
* f147 = IND_share_2021; expected 25.782015629377923
scalar f147 = f143/f144*100
display "IND_share_2021 = " %20.6f f147
* f148 = RES_2022; expected 1174887190.97
quietly summarize value if role == "RES2022"
scalar f148 = r(sum)
display "RES_2022 = " %20.6f f148
* f149 = COM_2022; expected 1058234040.26
quietly summarize value if role == "COM2022"
scalar f149 = r(sum)
display "COM_2022 = " %20.6f f149
* f150 = IND_2022; expected 771893645.06
quietly summarize value if role == "IND2022"
scalar f150 = r(sum)
display "IND_2022 = " %20.6f f150
* f151 = ALL_2022; expected 3009939594.57
quietly summarize value if role == "ALL2022"
scalar f151 = r(sum)
display "ALL_2022 = " %20.6f f151
* f152 = RES_share_2022; expected 39.033580377809685
scalar f152 = f148/f151*100
display "RES_share_2022 = " %20.6f f152
* f153 = COM_share_2022; expected 35.15798264420583
scalar f153 = f149/f151*100
display "COM_share_2022 = " %20.6f f153
* f154 = IND_share_2022; expected 25.644821791524112
scalar f154 = f150/f151*100
display "IND_share_2022 = " %20.6f f154
* f155 = RES_2023; expected 1125887861.92
quietly summarize value if role == "RES2023"
scalar f155 = r(sum)
display "RES_2023 = " %20.6f f155
* f156 = COM_2023; expected 1068632592.6899999
quietly summarize value if role == "COM2023"
scalar f156 = r(sum)
display "COM_2023 = " %20.6f f156
* f157 = IND_2023; expected 759589299.48
quietly summarize value if role == "IND2023"
scalar f157 = r(sum)
display "IND_2023 = " %20.6f f157
* f158 = ALL_2023; expected 2959297633.19
quietly summarize value if role == "ALL2023"
scalar f158 = r(sum)
display "ALL_2023 = " %20.6f f158
* f159 = RES_share_2023; expected 38.04577982601702
scalar f159 = f155/f158*100
display "RES_share_2023 = " %20.6f f159
* f160 = COM_share_2023; expected 36.11102109854555
scalar f160 = f156/f158*100
display "COM_share_2023 = " %20.6f f160
* f161 = IND_share_2023; expected 25.667891291529006
scalar f161 = f157/f158*100
display "IND_share_2023 = " %20.6f f161
* f162 = RES_2024; expected 1152504690.1200001
quietly summarize value if role == "RES2024"
scalar f162 = r(sum)
display "RES_2024 = " %20.6f f162
* f163 = COM_2024; expected 1100799775.71
quietly summarize value if role == "COM2024"
scalar f163 = r(sum)
display "COM_2024 = " %20.6f f163
* f164 = IND_2024; expected 776934066.25
quietly summarize value if role == "IND2024"
scalar f164 = r(sum)
display "IND_2024 = " %20.6f f164
* f165 = ALL_2024; expected 3035496111.45
quietly summarize value if role == "ALL2024"
scalar f165 = r(sum)
display "ALL_2024 = " %20.6f f165
* f166 = RES_share_2024; expected 37.96758907951524
scalar f166 = f162/f165*100
display "RES_share_2024 = " %20.6f f166
* f167 = COM_share_2024; expected 36.26424595168295
scalar f167 = f163/f165*100
display "COM_share_2024 = " %20.6f f167
* f168 = IND_share_2024; expected 25.594961670989363
scalar f168 = f164/f165*100
display "IND_share_2024 = " %20.6f f168
* f169 = RES_2025; expected 1179674807.15
quietly summarize value if role == "RES2025"
scalar f169 = r(sum)
display "RES_2025 = " %20.6f f169
* f170 = COM_2025; expected 1138238511.93
quietly summarize value if role == "COM2025"
scalar f170 = r(sum)
display "COM_2025 = " %20.6f f170
* f171 = IND_2025; expected 791384457.34
quietly summarize value if role == "IND2025"
scalar f171 = r(sum)
display "IND_2025 = " %20.6f f171
* f172 = ALL_2025; expected 3114844003.21
quietly summarize value if role == "ALL2025"
scalar f172 = r(sum)
display "ALL_2025 = " %20.6f f172
* f173 = RES_share_2025; expected 37.87267696020369
scalar f173 = f169/f172*100
display "RES_share_2025 = " %20.6f f173
* f174 = COM_share_2025; expected 36.54239219546755
scalar f174 = f170/f172*100
display "COM_share_2025 = " %20.6f f174
* f175 = IND_share_2025; expected 25.40687291320013
scalar f175 = f171/f172*100
display "IND_share_2025 = " %20.6f f175
* f176 = RES_2026; expected 1204880777.0
quietly summarize value if role == "RES2026"
scalar f176 = r(sum)
display "RES_2026 = " %20.6f f176
* f177 = COM_2026; expected 1184249966.17
quietly summarize value if role == "COM2026"
scalar f177 = r(sum)
display "COM_2026 = " %20.6f f177
* f178 = IND_2026; expected 794629421.12
quietly summarize value if role == "IND2026"
scalar f178 = r(sum)
display "IND_2026 = " %20.6f f178
* f179 = ALL_2026; expected 3189191158.9700003
quietly summarize value if role == "ALL2026"
scalar f179 = r(sum)
display "ALL_2026 = " %20.6f f179
* f180 = RES_share_2026; expected 37.78013662213761
scalar f180 = f176/f179*100
display "RES_share_2026 = " %20.6f f180
* f181 = COM_share_2026; expected 37.13323871600323
scalar f181 = f177/f179*100
display "COM_share_2026 = " %20.6f f181
* f182 = IND_share_2026; expected 24.916330866056903
scalar f182 = f178/f179*100
display "IND_share_2026 = " %20.6f f182
* f183 = RES_pct; expected 28.288498817198327
scalar f183 = (f176/f1-1)*100
display "RES_pct = " %20.6f f183
* f184 = COM_pct; expected 43.540473197209174
scalar f184 = (f177/f2-1)*100
display "COM_pct = " %20.6f f184
* f185 = IND_pct; expected 5.1834341268988116
scalar f185 = (f178/f3-1)*100
display "IND_pct = " %20.6f f185
* f186 = ALL_pct; expected 22.413793856707077
scalar f186 = (f179/f4-1)*100
display "ALL_pct = " %20.6f f186
