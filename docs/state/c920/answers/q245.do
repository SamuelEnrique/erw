* Reprint the figures of question q245 of chain 920 from q245.csv (Stata; not run here).
* Has the household price of electricity ever fallen from one year to the next, and when last?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q245.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_2001; expected 1201606592.99
quietly summarize value if role == "mwh2001"
scalar f1 = r(sum)
display "mwh_2001 = " %20.6f f1
* f2 = mwh_2002; expected 1265179869.0
quietly summarize value if role == "mwh2002"
scalar f2 = r(sum)
display "mwh_2002 = " %20.6f f2
* f3 = mwh_2003; expected 1275823910.0
quietly summarize value if role == "mwh2003"
scalar f3 = r(sum)
display "mwh_2003 = " %20.6f f3
* f4 = mwh_2004; expected 1291981578.0
quietly summarize value if role == "mwh2004"
scalar f4 = r(sum)
display "mwh_2004 = " %20.6f f4
* f5 = mwh_2005; expected 1359227107.01
quietly summarize value if role == "mwh2005"
scalar f5 = r(sum)
display "mwh_2005 = " %20.6f f5
* f6 = mwh_2006; expected 1351520036.0
quietly summarize value if role == "mwh2006"
scalar f6 = r(sum)
display "mwh_2006 = " %20.6f f6
* f7 = mwh_2007; expected 1392240996.01
quietly summarize value if role == "mwh2007"
scalar f7 = r(sum)
display "mwh_2007 = " %20.6f f7
* f8 = mwh_2008; expected 1380661744.95
quietly summarize value if role == "mwh2008"
scalar f8 = r(sum)
display "mwh_2008 = " %20.6f f8
* f9 = mwh_2009; expected 1364758152.98
quietly summarize value if role == "mwh2009"
scalar f9 = r(sum)
display "mwh_2009 = " %20.6f f9
* f10 = mwh_2010; expected 1445708402.93
quietly summarize value if role == "mwh2010"
scalar f10 = r(sum)
display "mwh_2010 = " %20.6f f10
* f11 = mwh_2011; expected 1422801093.0
quietly summarize value if role == "mwh2011"
scalar f11 = r(sum)
display "mwh_2011 = " %20.6f f11
* f12 = mwh_2012; expected 1374514707.97
quietly summarize value if role == "mwh2012"
scalar f12 = r(sum)
display "mwh_2012 = " %20.6f f12
* f13 = mwh_2013; expected 1394812128.93
quietly summarize value if role == "mwh2013"
scalar f13 = r(sum)
display "mwh_2013 = " %20.6f f13
* f14 = mwh_2014; expected 1407208311.0
quietly summarize value if role == "mwh2014"
scalar f14 = r(sum)
display "mwh_2014 = " %20.6f f14
* f15 = mwh_2015; expected 1404096498.74
quietly summarize value if role == "mwh2015"
scalar f15 = r(sum)
display "mwh_2015 = " %20.6f f15
* f16 = mwh_2016; expected 1411058153.0
quietly summarize value if role == "mwh2016"
scalar f16 = r(sum)
display "mwh_2016 = " %20.6f f16
* f17 = mwh_2017; expected 1378647742.1
quietly summarize value if role == "mwh2017"
scalar f17 = r(sum)
display "mwh_2017 = " %20.6f f17
* f18 = mwh_2018; expected 1469093058.95
quietly summarize value if role == "mwh2018"
scalar f18 = r(sum)
display "mwh_2018 = " %20.6f f18
* f19 = mwh_2019; expected 1440288909.0
quietly summarize value if role == "mwh2019"
scalar f19 = r(sum)
display "mwh_2019 = " %20.6f f19
* f20 = mwh_2020; expected 1464605045.79
quietly summarize value if role == "mwh2020"
scalar f20 = r(sum)
display "mwh_2020 = " %20.6f f20
* f21 = mwh_2021; expected 1470486882.06
quietly summarize value if role == "mwh2021"
scalar f21 = r(sum)
display "mwh_2021 = " %20.6f f21
* f22 = mwh_2022; expected 1509233162.35
quietly summarize value if role == "mwh2022"
scalar f22 = r(sum)
display "mwh_2022 = " %20.6f f22
* f23 = mwh_2023; expected 1450025183.91
quietly summarize value if role == "mwh2023"
scalar f23 = r(sum)
display "mwh_2023 = " %20.6f f23
* f24 = mwh_2024; expected 1482873585.88
quietly summarize value if role == "mwh2024"
scalar f24 = r(sum)
display "mwh_2024 = " %20.6f f24
* f25 = mwh_2025; expected 1519150969.1
quietly summarize value if role == "mwh2025"
scalar f25 = r(sum)
display "mwh_2025 = " %20.6f f25
* f26 = mwh_2026_ytd; expected 1204880777.0
quietly summarize value if role == "mwh2026"
scalar f26 = r(sum)
display "mwh_2026_ytd = " %20.6f f26
* f27 = AL_mwh_2001; expected 27802207.0
quietly summarize value if role == "AL_mwh2001"
scalar f27 = r(sum)
display "AL_mwh_2001 = " %20.6f f27
* f28 = AL_mwh_2002; expected 30021763.0
quietly summarize value if role == "AL_mwh2002"
scalar f28 = r(sum)
display "AL_mwh_2002 = " %20.6f f28
* f29 = AL_mwh_2003; expected 29416418.0
quietly summarize value if role == "AL_mwh2003"
scalar f29 = r(sum)
display "AL_mwh_2003 = " %20.6f f29
* f30 = AL_mwh_2004; expected 30109114.990000002
quietly summarize value if role == "AL_mwh2004"
scalar f30 = r(sum)
display "AL_mwh_2004 = " %20.6f f30
* f31 = AL_mwh_2005; expected 31315099.99
quietly summarize value if role == "AL_mwh2005"
scalar f31 = r(sum)
display "AL_mwh_2005 = " %20.6f f31
* f32 = AL_mwh_2006; expected 32277083.0
quietly summarize value if role == "AL_mwh2006"
scalar f32 = r(sum)
display "AL_mwh_2006 = " %20.6f f32
* f33 = AL_mwh_2007; expected 32783444.01
quietly summarize value if role == "AL_mwh2007"
scalar f33 = r(sum)
display "AL_mwh_2007 = " %20.6f f33
* f34 = AL_mwh_2008; expected 32184540.0
quietly summarize value if role == "AL_mwh2008"
scalar f34 = r(sum)
display "AL_mwh_2008 = " %20.6f f34
* f35 = AL_mwh_2009; expected 31489411.01
quietly summarize value if role == "AL_mwh2009"
scalar f35 = r(sum)
display "AL_mwh_2009 = " %20.6f f35
* f36 = AL_mwh_2010; expected 35529292.01
quietly summarize value if role == "AL_mwh2010"
scalar f36 = r(sum)
display "AL_mwh_2010 = " %20.6f f36
* f37 = AL_mwh_2011; expected 33002814.98
quietly summarize value if role == "AL_mwh2011"
scalar f37 = r(sum)
display "AL_mwh_2011 = " %20.6f f37
* f38 = AL_mwh_2012; expected 30632261.02
quietly summarize value if role == "AL_mwh2012"
scalar f38 = r(sum)
display "AL_mwh_2012 = " %20.6f f38
* f39 = AL_mwh_2013; expected 31378659.02
quietly summarize value if role == "AL_mwh2013"
scalar f39 = r(sum)
display "AL_mwh_2013 = " %20.6f f39
* f40 = AL_mwh_2014; expected 32929597.99
quietly summarize value if role == "AL_mwh2014"
scalar f40 = r(sum)
display "AL_mwh_2014 = " %20.6f f40
* f41 = AL_mwh_2015; expected 31908530.01
quietly summarize value if role == "AL_mwh2015"
scalar f41 = r(sum)
display "AL_mwh_2015 = " %20.6f f41
* f42 = AL_mwh_2016; expected 32055545.990000002
quietly summarize value if role == "AL_mwh2016"
scalar f42 = r(sum)
display "AL_mwh_2016 = " %20.6f f42
* f43 = AL_mwh_2017; expected 30181045.05
quietly summarize value if role == "AL_mwh2017"
scalar f43 = r(sum)
display "AL_mwh_2017 = " %20.6f f43
* f44 = AL_mwh_2018; expected 33080380.03
quietly summarize value if role == "AL_mwh2018"
scalar f44 = r(sum)
display "AL_mwh_2018 = " %20.6f f44
* f45 = AL_mwh_2019; expected 32415646.01
quietly summarize value if role == "AL_mwh2019"
scalar f45 = r(sum)
display "AL_mwh_2019 = " %20.6f f45
* f46 = AL_mwh_2020; expected 31331040.99
quietly summarize value if role == "AL_mwh2020"
scalar f46 = r(sum)
display "AL_mwh_2020 = " %20.6f f46
* f47 = AL_mwh_2021; expected 31585153.009999998
quietly summarize value if role == "AL_mwh2021"
scalar f47 = r(sum)
display "AL_mwh_2021 = " %20.6f f47
* f48 = AL_mwh_2022; expected 32923573.0
quietly summarize value if role == "AL_mwh2022"
scalar f48 = r(sum)
display "AL_mwh_2022 = " %20.6f f48
* f49 = AL_mwh_2023; expected 31409652.01
quietly summarize value if role == "AL_mwh2023"
scalar f49 = r(sum)
display "AL_mwh_2023 = " %20.6f f49
* f50 = AL_mwh_2024; expected 32899071.0
quietly summarize value if role == "AL_mwh2024"
scalar f50 = r(sum)
display "AL_mwh_2024 = " %20.6f f50
* f51 = AL_mwh_2025; expected 33304290.0
quietly summarize value if role == "AL_mwh2025"
scalar f51 = r(sum)
display "AL_mwh_2025 = " %20.6f f51
* f52 = AR_mwh_2001; expected 15103945.99
quietly summarize value if role == "AR_mwh2001"
scalar f52 = r(sum)
display "AR_mwh_2001 = " %20.6f f52
* f53 = AR_mwh_2002; expected 15527374.01
quietly summarize value if role == "AR_mwh2002"
scalar f53 = r(sum)
display "AR_mwh_2002 = " %20.6f f53
* f54 = AR_mwh_2003; expected 15598301.0
quietly summarize value if role == "AR_mwh2003"
scalar f54 = r(sum)
display "AR_mwh_2003 = " %20.6f f54
* f55 = AR_mwh_2004; expected 15619397.0
quietly summarize value if role == "AR_mwh2004"
scalar f55 = r(sum)
display "AR_mwh_2004 = " %20.6f f55
* f56 = AR_mwh_2005; expected 17133693.0
quietly summarize value if role == "AR_mwh2005"
scalar f56 = r(sum)
display "AR_mwh_2005 = " %20.6f f56
* f57 = AR_mwh_2006; expected 17065080.99
quietly summarize value if role == "AR_mwh2006"
scalar f57 = r(sum)
display "AR_mwh_2006 = " %20.6f f57
* f58 = AR_mwh_2007; expected 17414562.02
quietly summarize value if role == "AR_mwh2007"
scalar f58 = r(sum)
display "AR_mwh_2007 = " %20.6f f58
* f59 = AR_mwh_2008; expected 17392466.99
quietly summarize value if role == "AR_mwh2008"
scalar f59 = r(sum)
display "AR_mwh_2008 = " %20.6f f59
* f60 = AR_mwh_2009; expected 16985526.0
quietly summarize value if role == "AR_mwh2009"
scalar f60 = r(sum)
display "AR_mwh_2009 = " %20.6f f60
* f61 = AR_mwh_2010; expected 19230961.02
quietly summarize value if role == "AR_mwh2010"
scalar f61 = r(sum)
display "AR_mwh_2010 = " %20.6f f61
* f62 = AR_mwh_2011; expected 18787349.0
quietly summarize value if role == "AR_mwh2011"
scalar f62 = r(sum)
display "AR_mwh_2011 = " %20.6f f62
* f63 = AR_mwh_2012; expected 17909301.01
quietly summarize value if role == "AR_mwh2012"
scalar f63 = r(sum)
display "AR_mwh_2012 = " %20.6f f63
* f64 = AR_mwh_2013; expected 18219287.02
quietly summarize value if role == "AR_mwh2013"
scalar f64 = r(sum)
display "AR_mwh_2013 = " %20.6f f64
* f65 = AR_mwh_2014; expected 18441119.01
quietly summarize value if role == "AR_mwh2014"
scalar f65 = r(sum)
display "AR_mwh_2014 = " %20.6f f65
* f66 = AR_mwh_2015; expected 18273389.0
quietly summarize value if role == "AR_mwh2015"
scalar f66 = r(sum)
display "AR_mwh_2015 = " %20.6f f66
* f67 = AR_mwh_2016; expected 17784233.01
quietly summarize value if role == "AR_mwh2016"
scalar f67 = r(sum)
display "AR_mwh_2016 = " %20.6f f67
* f68 = AR_mwh_2017; expected 17026779.02
quietly summarize value if role == "AR_mwh2017"
scalar f68 = r(sum)
display "AR_mwh_2017 = " %20.6f f68
* f69 = AR_mwh_2018; expected 19259203.990000002
quietly summarize value if role == "AR_mwh2018"
scalar f69 = r(sum)
display "AR_mwh_2018 = " %20.6f f69
* f70 = AR_mwh_2019; expected 18732315.98
quietly summarize value if role == "AR_mwh2019"
scalar f70 = r(sum)
display "AR_mwh_2019 = " %20.6f f70
* f71 = AR_mwh_2020; expected 17980206.01
quietly summarize value if role == "AR_mwh2020"
scalar f71 = r(sum)
display "AR_mwh_2020 = " %20.6f f71
* f72 = AR_mwh_2021; expected 18918015.01
quietly summarize value if role == "AR_mwh2021"
scalar f72 = r(sum)
display "AR_mwh_2021 = " %20.6f f72
* f73 = AR_mwh_2022; expected 19250661.0
quietly summarize value if role == "AR_mwh2022"
scalar f73 = r(sum)
display "AR_mwh_2022 = " %20.6f f73
* f74 = AR_mwh_2023; expected 18373971.01
quietly summarize value if role == "AR_mwh2023"
scalar f74 = r(sum)
display "AR_mwh_2023 = " %20.6f f74
* f75 = AR_mwh_2024; expected 18580638.03
quietly summarize value if role == "AR_mwh2024"
scalar f75 = r(sum)
display "AR_mwh_2024 = " %20.6f f75
* f76 = AR_mwh_2025; expected 19246458.01
quietly summarize value if role == "AR_mwh2025"
scalar f76 = r(sum)
display "AR_mwh_2025 = " %20.6f f76
* f77 = AZ_mwh_2001; expected 26200171.98
quietly summarize value if role == "AZ_mwh2001"
scalar f77 = r(sum)
display "AZ_mwh_2001 = " %20.6f f77
* f78 = AZ_mwh_2002; expected 26412614.0
quietly summarize value if role == "AZ_mwh2002"
scalar f78 = r(sum)
display "AZ_mwh_2002 = " %20.6f f78
* f79 = AZ_mwh_2003; expected 27741520.0
quietly summarize value if role == "AZ_mwh2003"
scalar f79 = r(sum)
display "AZ_mwh_2003 = " %20.6f f79
* f80 = AZ_mwh_2004; expected 28920651.0
quietly summarize value if role == "AZ_mwh2004"
scalar f80 = r(sum)
display "AZ_mwh_2004 = " %20.6f f80
* f81 = AZ_mwh_2005; expected 30543645.01
quietly summarize value if role == "AZ_mwh2005"
scalar f81 = r(sum)
display "AZ_mwh_2005 = " %20.6f f81
* f82 = AZ_mwh_2006; expected 32367474.990000002
quietly summarize value if role == "AZ_mwh2006"
scalar f82 = r(sum)
display "AZ_mwh_2006 = " %20.6f f82
* f83 = AZ_mwh_2007; expected 34436656.98
quietly summarize value if role == "AZ_mwh2007"
scalar f83 = r(sum)
display "AZ_mwh_2007 = " %20.6f f83
* f84 = AZ_mwh_2008; expected 33236370.009999998
quietly summarize value if role == "AZ_mwh2008"
scalar f84 = r(sum)
display "AZ_mwh_2008 = " %20.6f f84
* f85 = AZ_mwh_2009; expected 32846843.009999998
quietly summarize value if role == "AZ_mwh2009"
scalar f85 = r(sum)
display "AZ_mwh_2009 = " %20.6f f85
* f86 = AZ_mwh_2010; expected 32448138.01
quietly summarize value if role == "AZ_mwh2010"
scalar f86 = r(sum)
display "AZ_mwh_2010 = " %20.6f f86
* f87 = AZ_mwh_2011; expected 33079074.01
quietly summarize value if role == "AZ_mwh2011"
scalar f87 = r(sum)
display "AZ_mwh_2011 = " %20.6f f87
* f88 = AZ_mwh_2012; expected 32922970.009999998
quietly summarize value if role == "AZ_mwh2012"
scalar f88 = r(sum)
display "AZ_mwh_2012 = " %20.6f f88
* f89 = AZ_mwh_2013; expected 33103602.02
quietly summarize value if role == "AZ_mwh2013"
scalar f89 = r(sum)
display "AZ_mwh_2013 = " %20.6f f89
* f90 = AZ_mwh_2014; expected 32346079.0
quietly summarize value if role == "AZ_mwh2014"
scalar f90 = r(sum)
display "AZ_mwh_2014 = " %20.6f f90
* f91 = AZ_mwh_2015; expected 33167204.98
quietly summarize value if role == "AZ_mwh2015"
scalar f91 = r(sum)
display "AZ_mwh_2015 = " %20.6f f91
* f92 = AZ_mwh_2016; expected 33690783.019999996
quietly summarize value if role == "AZ_mwh2016"
scalar f92 = r(sum)
display "AZ_mwh_2016 = " %20.6f f92
* f93 = AZ_mwh_2017; expected 34251219.98
quietly summarize value if role == "AZ_mwh2017"
scalar f93 = r(sum)
display "AZ_mwh_2017 = " %20.6f f93
* f94 = AZ_mwh_2018; expected 34660297.02
quietly summarize value if role == "AZ_mwh2018"
scalar f94 = r(sum)
display "AZ_mwh_2018 = " %20.6f f94
* f95 = AZ_mwh_2019; expected 34720050.02
quietly summarize value if role == "AZ_mwh2019"
scalar f95 = r(sum)
display "AZ_mwh_2019 = " %20.6f f95
* f96 = AZ_mwh_2020; expected 38707416.01
quietly summarize value if role == "AZ_mwh2020"
scalar f96 = r(sum)
display "AZ_mwh_2020 = " %20.6f f96
* f97 = AZ_mwh_2021; expected 37130339.0
quietly summarize value if role == "AZ_mwh2021"
scalar f97 = r(sum)
display "AZ_mwh_2021 = " %20.6f f97
* f98 = AZ_mwh_2022; expected 38367633.01
quietly summarize value if role == "AZ_mwh2022"
scalar f98 = r(sum)
display "AZ_mwh_2022 = " %20.6f f98
* f99 = AZ_mwh_2023; expected 38992364.99
quietly summarize value if role == "AZ_mwh2023"
scalar f99 = r(sum)
display "AZ_mwh_2023 = " %20.6f f99
* f100 = AZ_mwh_2024; expected 40434930.980000004
quietly summarize value if role == "AZ_mwh2024"
scalar f100 = r(sum)
display "AZ_mwh_2024 = " %20.6f f100
* f101 = AZ_mwh_2025; expected 39595028.01
quietly summarize value if role == "AZ_mwh2025"
scalar f101 = r(sum)
display "AZ_mwh_2025 = " %20.6f f101
* f102 = CA_mwh_2001; expected 76667632.0
quietly summarize value if role == "CA_mwh2001"
scalar f102 = r(sum)
display "CA_mwh_2001 = " %20.6f f102
* f103 = CA_mwh_2002; expected 77202300.01
quietly summarize value if role == "CA_mwh2002"
scalar f103 = r(sum)
display "CA_mwh_2002 = " %20.6f f103
* f104 = CA_mwh_2003; expected 82925898.99
quietly summarize value if role == "CA_mwh2003"
scalar f104 = r(sum)
display "CA_mwh_2003 = " %20.6f f104
* f105 = CA_mwh_2004; expected 83361251.01
quietly summarize value if role == "CA_mwh2004"
scalar f105 = r(sum)
display "CA_mwh_2004 = " %20.6f f105
* f106 = CA_mwh_2005; expected 85610409.99
quietly summarize value if role == "CA_mwh2005"
scalar f106 = r(sum)
display "CA_mwh_2005 = " %20.6f f106
* f107 = CA_mwh_2006; expected 89835749.01
quietly summarize value if role == "CA_mwh2006"
scalar f107 = r(sum)
display "CA_mwh_2006 = " %20.6f f107
* f108 = CA_mwh_2007; expected 89158461.01
quietly summarize value if role == "CA_mwh2007"
scalar f108 = r(sum)
display "CA_mwh_2007 = " %20.6f f108
* f109 = CA_mwh_2008; expected 91230818.01
quietly summarize value if role == "CA_mwh2008"
scalar f109 = r(sum)
display "CA_mwh_2008 = " %20.6f f109
* f110 = CA_mwh_2009; expected 89798789.02
quietly summarize value if role == "CA_mwh2009"
scalar f110 = r(sum)
display "CA_mwh_2009 = " %20.6f f110
* f111 = CA_mwh_2010; expected 87256946.03
quietly summarize value if role == "CA_mwh2010"
scalar f111 = r(sum)
display "CA_mwh_2010 = " %20.6f f111
* f112 = CA_mwh_2011; expected 88398416.01
quietly summarize value if role == "CA_mwh2011"
scalar f112 = r(sum)
display "CA_mwh_2011 = " %20.6f f112
* f113 = CA_mwh_2012; expected 90109995.02
quietly summarize value if role == "CA_mwh2012"
scalar f113 = r(sum)
display "CA_mwh_2012 = " %20.6f f113
* f114 = CA_mwh_2013; expected 89241933.98
quietly summarize value if role == "CA_mwh2013"
scalar f114 = r(sum)
display "CA_mwh_2013 = " %20.6f f114
* f115 = CA_mwh_2014; expected 89360680.0
quietly summarize value if role == "CA_mwh2014"
scalar f115 = r(sum)
display "CA_mwh_2014 = " %20.6f f115
* f116 = CA_mwh_2015; expected 89386373.01
quietly summarize value if role == "CA_mwh2015"
scalar f116 = r(sum)
display "CA_mwh_2015 = " %20.6f f116
* f117 = CA_mwh_2016; expected 88311068.99
quietly summarize value if role == "CA_mwh2016"
scalar f117 = r(sum)
display "CA_mwh_2016 = " %20.6f f117
* f118 = CA_mwh_2017; expected 90123505.01
quietly summarize value if role == "CA_mwh2017"
scalar f118 = r(sum)
display "CA_mwh_2017 = " %20.6f f118
* f119 = CA_mwh_2018; expected 89099984.97
quietly summarize value if role == "CA_mwh2018"
scalar f119 = r(sum)
display "CA_mwh_2018 = " %20.6f f119
* f120 = CA_mwh_2019; expected 87523987.01
quietly summarize value if role == "CA_mwh2019"
scalar f120 = r(sum)
display "CA_mwh_2019 = " %20.6f f120
* f121 = CA_mwh_2020; expected 94934563.02
quietly summarize value if role == "CA_mwh2020"
scalar f121 = r(sum)
display "CA_mwh_2020 = " %20.6f f121
* f122 = CA_mwh_2021; expected 90284143.0
quietly summarize value if role == "CA_mwh2021"
scalar f122 = r(sum)
display "CA_mwh_2021 = " %20.6f f122
* f123 = CA_mwh_2022; expected 89542207.97
quietly summarize value if role == "CA_mwh2022"
scalar f123 = r(sum)
display "CA_mwh_2022 = " %20.6f f123
* f124 = CA_mwh_2023; expected 82820898.02
quietly summarize value if role == "CA_mwh2023"
scalar f124 = r(sum)
display "CA_mwh_2023 = " %20.6f f124
* f125 = CA_mwh_2024; expected 85850538.02
quietly summarize value if role == "CA_mwh2024"
scalar f125 = r(sum)
display "CA_mwh_2024 = " %20.6f f125
* f126 = CA_mwh_2025; expected 85113825.0
quietly summarize value if role == "CA_mwh2025"
scalar f126 = r(sum)
display "CA_mwh_2025 = " %20.6f f126
* f127 = CO_mwh_2001; expected 14470251.01
quietly summarize value if role == "CO_mwh2001"
scalar f127 = r(sum)
display "CO_mwh_2001 = " %20.6f f127
* f128 = CO_mwh_2002; expected 15424846.02
quietly summarize value if role == "CO_mwh2002"
scalar f128 = r(sum)
display "CO_mwh_2002 = " %20.6f f128
* f129 = CO_mwh_2003; expected 15724839.01
quietly summarize value if role == "CO_mwh2003"
scalar f129 = r(sum)
display "CO_mwh_2003 = " %20.6f f129
* f130 = CO_mwh_2004; expected 15532167.99
quietly summarize value if role == "CO_mwh2004"
scalar f130 = r(sum)
display "CO_mwh_2004 = " %20.6f f130
* f131 = CO_mwh_2005; expected 16436380.98
quietly summarize value if role == "CO_mwh2005"
scalar f131 = r(sum)
display "CO_mwh_2005 = " %20.6f f131
* f132 = CO_mwh_2006; expected 16951534.0
quietly summarize value if role == "CO_mwh2006"
scalar f132 = r(sum)
display "CO_mwh_2006 = " %20.6f f132
* f133 = CO_mwh_2007; expected 17634181.990000002
quietly summarize value if role == "CO_mwh2007"
scalar f133 = r(sum)
display "CO_mwh_2007 = " %20.6f f133
* f134 = CO_mwh_2008; expected 17720490.99
quietly summarize value if role == "CO_mwh2008"
scalar f134 = r(sum)
display "CO_mwh_2008 = " %20.6f f134
* f135 = CO_mwh_2009; expected 17412630.0
quietly summarize value if role == "CO_mwh2009"
scalar f135 = r(sum)
display "CO_mwh_2009 = " %20.6f f135
* f136 = CO_mwh_2010; expected 18102386.0
quietly summarize value if role == "CO_mwh2010"
scalar f136 = r(sum)
display "CO_mwh_2010 = " %20.6f f136
* f137 = CO_mwh_2011; expected 18276799.0
quietly summarize value if role == "CO_mwh2011"
scalar f137 = r(sum)
display "CO_mwh_2011 = " %20.6f f137
* f138 = CO_mwh_2012; expected 18220365.0
quietly summarize value if role == "CO_mwh2012"
scalar f138 = r(sum)
display "CO_mwh_2012 = " %20.6f f138
* f139 = CO_mwh_2013; expected 18528908.02
quietly summarize value if role == "CO_mwh2013"
scalar f139 = r(sum)
display "CO_mwh_2013 = " %20.6f f139
* f140 = CO_mwh_2014; expected 18092932.02
quietly summarize value if role == "CO_mwh2014"
scalar f140 = r(sum)
display "CO_mwh_2014 = " %20.6f f140
* f141 = CO_mwh_2015; expected 18384936.0
quietly summarize value if role == "CO_mwh2015"
scalar f141 = r(sum)
display "CO_mwh_2015 = " %20.6f f141
* f142 = CO_mwh_2016; expected 18833722.0
quietly summarize value if role == "CO_mwh2016"
scalar f142 = r(sum)
display "CO_mwh_2016 = " %20.6f f142
* f143 = CO_mwh_2017; expected 18614999.990000002
quietly summarize value if role == "CO_mwh2017"
scalar f143 = r(sum)
display "CO_mwh_2017 = " %20.6f f143
* f144 = CO_mwh_2018; expected 19286952.02
quietly summarize value if role == "CO_mwh2018"
scalar f144 = r(sum)
display "CO_mwh_2018 = " %20.6f f144
* f145 = CO_mwh_2019; expected 19404743.0
quietly summarize value if role == "CO_mwh2019"
scalar f145 = r(sum)
display "CO_mwh_2019 = " %20.6f f145
* f146 = CO_mwh_2020; expected 20482502.009999998
quietly summarize value if role == "CO_mwh2020"
scalar f146 = r(sum)
display "CO_mwh_2020 = " %20.6f f146
* f147 = CO_mwh_2021; expected 20625005.0
quietly summarize value if role == "CO_mwh2021"
scalar f147 = r(sum)
display "CO_mwh_2021 = " %20.6f f147
* f148 = CO_mwh_2022; expected 20593942.009999998
quietly summarize value if role == "CO_mwh2022"
scalar f148 = r(sum)
display "CO_mwh_2022 = " %20.6f f148
* f149 = CO_mwh_2023; expected 19999332.99
quietly summarize value if role == "CO_mwh2023"
scalar f149 = r(sum)
display "CO_mwh_2023 = " %20.6f f149
* f150 = CO_mwh_2024; expected 20693690.01
quietly summarize value if role == "CO_mwh2024"
scalar f150 = r(sum)
display "CO_mwh_2024 = " %20.6f f150
* f151 = CO_mwh_2025; expected 20548680.990000002
quietly summarize value if role == "CO_mwh2025"
scalar f151 = r(sum)
display "CO_mwh_2025 = " %20.6f f151
* f152 = CT_mwh_2001; expected 11974616.99
quietly summarize value if role == "CT_mwh2001"
scalar f152 = r(sum)
display "CT_mwh_2001 = " %20.6f f152
* f153 = CT_mwh_2002; expected 12472812.99
quietly summarize value if role == "CT_mwh2002"
scalar f153 = r(sum)
display "CT_mwh_2002 = " %20.6f f153
* f154 = CT_mwh_2003; expected 13178336.01
quietly summarize value if role == "CT_mwh2003"
scalar f154 = r(sum)
display "CT_mwh_2003 = " %20.6f f154
* f155 = CT_mwh_2004; expected 13211390.02
quietly summarize value if role == "CT_mwh2004"
scalar f155 = r(sum)
display "CT_mwh_2004 = " %20.6f f155
* f156 = CT_mwh_2005; expected 13802962.0
quietly summarize value if role == "CT_mwh2005"
scalar f156 = r(sum)
display "CT_mwh_2005 = " %20.6f f156
* f157 = CT_mwh_2006; expected 12963468.0
quietly summarize value if role == "CT_mwh2006"
scalar f157 = r(sum)
display "CT_mwh_2006 = " %20.6f f157
* f158 = CT_mwh_2007; expected 13372090.0
quietly summarize value if role == "CT_mwh2007"
scalar f158 = r(sum)
display "CT_mwh_2007 = " %20.6f f158
* f159 = CT_mwh_2008; expected 12729693.99
quietly summarize value if role == "CT_mwh2008"
scalar f159 = r(sum)
display "CT_mwh_2008 = " %20.6f f159
* f160 = CT_mwh_2009; expected 12578225.0
quietly summarize value if role == "CT_mwh2009"
scalar f160 = r(sum)
display "CT_mwh_2009 = " %20.6f f160
* f161 = CT_mwh_2010; expected 13065275.01
quietly summarize value if role == "CT_mwh2010"
scalar f161 = r(sum)
display "CT_mwh_2010 = " %20.6f f161
* f162 = CT_mwh_2011; expected 12918796.01
quietly summarize value if role == "CT_mwh2011"
scalar f162 = r(sum)
display "CT_mwh_2011 = " %20.6f f162
* f163 = CT_mwh_2012; expected 12757633.0
quietly summarize value if role == "CT_mwh2012"
scalar f163 = r(sum)
display "CT_mwh_2012 = " %20.6f f163
* f164 = CT_mwh_2013; expected 13135451.0
quietly summarize value if role == "CT_mwh2013"
scalar f164 = r(sum)
display "CT_mwh_2013 = " %20.6f f164
* f165 = CT_mwh_2014; expected 12777579.0
quietly summarize value if role == "CT_mwh2014"
scalar f165 = r(sum)
display "CT_mwh_2014 = " %20.6f f165
* f166 = CT_mwh_2015; expected 12892862.0
quietly summarize value if role == "CT_mwh2015"
scalar f166 = r(sum)
display "CT_mwh_2015 = " %20.6f f166
* f167 = CT_mwh_2016; expected 12676983.0
quietly summarize value if role == "CT_mwh2016"
scalar f167 = r(sum)
display "CT_mwh_2016 = " %20.6f f167
* f168 = CT_mwh_2017; expected 12379520.01
quietly summarize value if role == "CT_mwh2017"
scalar f168 = r(sum)
display "CT_mwh_2017 = " %20.6f f168
* f169 = CT_mwh_2018; expected 13061372.01
quietly summarize value if role == "CT_mwh2018"
scalar f169 = r(sum)
display "CT_mwh_2018 = " %20.6f f169
* f170 = CT_mwh_2019; expected 12493550.01
quietly summarize value if role == "CT_mwh2019"
scalar f170 = r(sum)
display "CT_mwh_2019 = " %20.6f f170
* f171 = CT_mwh_2020; expected 12981839.01
quietly summarize value if role == "CT_mwh2020"
scalar f171 = r(sum)
display "CT_mwh_2020 = " %20.6f f171
* f172 = CT_mwh_2021; expected 13092128.01
quietly summarize value if role == "CT_mwh2021"
scalar f172 = r(sum)
display "CT_mwh_2021 = " %20.6f f172
* f173 = CT_mwh_2022; expected 13190687.02
quietly summarize value if role == "CT_mwh2022"
scalar f173 = r(sum)
display "CT_mwh_2022 = " %20.6f f173
* f174 = CT_mwh_2023; expected 12553299.0
quietly summarize value if role == "CT_mwh2023"
scalar f174 = r(sum)
display "CT_mwh_2023 = " %20.6f f174
* f175 = CT_mwh_2024; expected 12941903.01
quietly summarize value if role == "CT_mwh2024"
scalar f175 = r(sum)
display "CT_mwh_2024 = " %20.6f f175
* f176 = CT_mwh_2025; expected 13367238.02
quietly summarize value if role == "CT_mwh2025"
scalar f176 = r(sum)
display "CT_mwh_2025 = " %20.6f f176
* f177 = DC_mwh_2001; expected 1698867.99
quietly summarize value if role == "DC_mwh2001"
scalar f177 = r(sum)
display "DC_mwh_2001 = " %20.6f f177
* f178 = DC_mwh_2002; expected 1790103.0
quietly summarize value if role == "DC_mwh2002"
scalar f178 = r(sum)
display "DC_mwh_2002 = " %20.6f f178
* f179 = DC_mwh_2003; expected 1754304.0
quietly summarize value if role == "DC_mwh2003"
scalar f179 = r(sum)
display "DC_mwh_2003 = " %20.6f f179
* f180 = DC_mwh_2004; expected 1834434.0
quietly summarize value if role == "DC_mwh2004"
scalar f180 = r(sum)
display "DC_mwh_2004 = " %20.6f f180
* f181 = DC_mwh_2005; expected 1938270.0
quietly summarize value if role == "DC_mwh2005"
scalar f181 = r(sum)
display "DC_mwh_2005 = " %20.6f f181
* f182 = DC_mwh_2006; expected 1822110.0
quietly summarize value if role == "DC_mwh2006"
scalar f182 = r(sum)
display "DC_mwh_2006 = " %20.6f f182
* f183 = DC_mwh_2007; expected 1969563.01
quietly summarize value if role == "DC_mwh2007"
scalar f183 = r(sum)
display "DC_mwh_2007 = " %20.6f f183
* f184 = DC_mwh_2008; expected 1915640.0
quietly summarize value if role == "DC_mwh2008"
scalar f184 = r(sum)
display "DC_mwh_2008 = " %20.6f f184
* f185 = DC_mwh_2009; expected 1899655.0
quietly summarize value if role == "DC_mwh2009"
scalar f185 = r(sum)
display "DC_mwh_2009 = " %20.6f f185
* f186 = DC_mwh_2010; expected 2123312.02
quietly summarize value if role == "DC_mwh2010"
scalar f186 = r(sum)
display "DC_mwh_2010 = " %20.6f f186
* f187 = DC_mwh_2011; expected 2061392.0
quietly summarize value if role == "DC_mwh2011"
scalar f187 = r(sum)
display "DC_mwh_2011 = " %20.6f f187
* f188 = DC_mwh_2012; expected 2002526.99
quietly summarize value if role == "DC_mwh2012"
scalar f188 = r(sum)
display "DC_mwh_2012 = " %20.6f f188
* f189 = DC_mwh_2013; expected 2033618.0
quietly summarize value if role == "DC_mwh2013"
scalar f189 = r(sum)
display "DC_mwh_2013 = " %20.6f f189
* f190 = DC_mwh_2014; expected 2072205.01
quietly summarize value if role == "DC_mwh2014"
scalar f190 = r(sum)
display "DC_mwh_2014 = " %20.6f f190
* f191 = DC_mwh_2015; expected 2497559.02
quietly summarize value if role == "DC_mwh2015"
scalar f191 = r(sum)
display "DC_mwh_2015 = " %20.6f f191
* f192 = DC_mwh_2016; expected 2501892.01
quietly summarize value if role == "DC_mwh2016"
scalar f192 = r(sum)
display "DC_mwh_2016 = " %20.6f f192
* f193 = DC_mwh_2017; expected 2394652.02
quietly summarize value if role == "DC_mwh2017"
scalar f193 = r(sum)
display "DC_mwh_2017 = " %20.6f f193
* f194 = DC_mwh_2018; expected 2592242.01
quietly summarize value if role == "DC_mwh2018"
scalar f194 = r(sum)
display "DC_mwh_2018 = " %20.6f f194
* f195 = DC_mwh_2019; expected 2546920.02
quietly summarize value if role == "DC_mwh2019"
scalar f195 = r(sum)
display "DC_mwh_2019 = " %20.6f f195
* f196 = DC_mwh_2020; expected 2452589.01
quietly summarize value if role == "DC_mwh2020"
scalar f196 = r(sum)
display "DC_mwh_2020 = " %20.6f f196
* f197 = DC_mwh_2021; expected 2528049.01
quietly summarize value if role == "DC_mwh2021"
scalar f197 = r(sum)
display "DC_mwh_2021 = " %20.6f f197
* f198 = DC_mwh_2022; expected 2519079.0
quietly summarize value if role == "DC_mwh2022"
scalar f198 = r(sum)
display "DC_mwh_2022 = " %20.6f f198
* f199 = DC_mwh_2023; expected 2371637.02
quietly summarize value if role == "DC_mwh2023"
scalar f199 = r(sum)
display "DC_mwh_2023 = " %20.6f f199
* f200 = DC_mwh_2024; expected 2445805.01
quietly summarize value if role == "DC_mwh2024"
scalar f200 = r(sum)
display "DC_mwh_2024 = " %20.6f f200
* f201 = DC_mwh_2025; expected 2489890.02
quietly summarize value if role == "DC_mwh2025"
scalar f201 = r(sum)
display "DC_mwh_2025 = " %20.6f f201
* f202 = DE_mwh_2001; expected 3733993.0
quietly summarize value if role == "DE_mwh2001"
scalar f202 = r(sum)
display "DE_mwh_2001 = " %20.6f f202
* f203 = DE_mwh_2002; expected 4020308.0
quietly summarize value if role == "DE_mwh2002"
scalar f203 = r(sum)
display "DE_mwh_2002 = " %20.6f f203
* f204 = DE_mwh_2003; expected 4190390.01
quietly summarize value if role == "DE_mwh2003"
scalar f204 = r(sum)
display "DE_mwh_2003 = " %20.6f f204
* f205 = DE_mwh_2004; expected 4304532.99
quietly summarize value if role == "DE_mwh2004"
scalar f205 = r(sum)
display "DE_mwh_2004 = " %20.6f f205
* f206 = DE_mwh_2005; expected 4594009.01
quietly summarize value if role == "DE_mwh2005"
scalar f206 = r(sum)
display "DE_mwh_2005 = " %20.6f f206
* f207 = DE_mwh_2006; expected 4258637.97
quietly summarize value if role == "DE_mwh2006"
scalar f207 = r(sum)
display "DE_mwh_2006 = " %20.6f f207
* f208 = DE_mwh_2007; expected 4469619.01
quietly summarize value if role == "DE_mwh2007"
scalar f208 = r(sum)
display "DE_mwh_2007 = " %20.6f f208
* f209 = DE_mwh_2008; expected 4428194.0
quietly summarize value if role == "DE_mwh2008"
scalar f209 = r(sum)
display "DE_mwh_2008 = " %20.6f f209
* f210 = DE_mwh_2009; expected 4334912.01
quietly summarize value if role == "DE_mwh2009"
scalar f210 = r(sum)
display "DE_mwh_2009 = " %20.6f f210
* f211 = DE_mwh_2010; expected 4759973.01
quietly summarize value if role == "DE_mwh2010"
scalar f211 = r(sum)
display "DE_mwh_2010 = " %20.6f f211
* f212 = DE_mwh_2011; expected 4632094.0
quietly summarize value if role == "DE_mwh2011"
scalar f212 = r(sum)
display "DE_mwh_2011 = " %20.6f f212
* f213 = DE_mwh_2012; expected 4521682.01
quietly summarize value if role == "DE_mwh2012"
scalar f213 = r(sum)
display "DE_mwh_2012 = " %20.6f f213
* f214 = DE_mwh_2013; expected 4570013.0
quietly summarize value if role == "DE_mwh2013"
scalar f214 = r(sum)
display "DE_mwh_2013 = " %20.6f f214
* f215 = DE_mwh_2014; expected 4644841.0
quietly summarize value if role == "DE_mwh2014"
scalar f215 = r(sum)
display "DE_mwh_2014 = " %20.6f f215
* f216 = DE_mwh_2015; expected 4848997.98
quietly summarize value if role == "DE_mwh2015"
scalar f216 = r(sum)
display "DE_mwh_2015 = " %20.6f f216
* f217 = DE_mwh_2016; expected 4763105.99
quietly summarize value if role == "DE_mwh2016"
scalar f217 = r(sum)
display "DE_mwh_2016 = " %20.6f f217
* f218 = DE_mwh_2017; expected 4662598.0
quietly summarize value if role == "DE_mwh2017"
scalar f218 = r(sum)
display "DE_mwh_2017 = " %20.6f f218
* f219 = DE_mwh_2018; expected 5070175.01
quietly summarize value if role == "DE_mwh2018"
scalar f219 = r(sum)
display "DE_mwh_2018 = " %20.6f f219
* f220 = DE_mwh_2019; expected 5004131.01
quietly summarize value if role == "DE_mwh2019"
scalar f220 = r(sum)
display "DE_mwh_2019 = " %20.6f f220
* f221 = DE_mwh_2020; expected 4991134.03
quietly summarize value if role == "DE_mwh2020"
scalar f221 = r(sum)
display "DE_mwh_2020 = " %20.6f f221
* f222 = DE_mwh_2021; expected 5170380.01
quietly summarize value if role == "DE_mwh2021"
scalar f222 = r(sum)
display "DE_mwh_2021 = " %20.6f f222
* f223 = DE_mwh_2022; expected 5210069.01
quietly summarize value if role == "DE_mwh2022"
scalar f223 = r(sum)
display "DE_mwh_2022 = " %20.6f f223
* f224 = DE_mwh_2023; expected 4931846.99
quietly summarize value if role == "DE_mwh2023"
scalar f224 = r(sum)
display "DE_mwh_2023 = " %20.6f f224
* f225 = DE_mwh_2024; expected 5174514.01
quietly summarize value if role == "DE_mwh2024"
scalar f225 = r(sum)
display "DE_mwh_2024 = " %20.6f f225
* f226 = DE_mwh_2025; expected 5320069.01
quietly summarize value if role == "DE_mwh2025"
scalar f226 = r(sum)
display "DE_mwh_2025 = " %20.6f f226
* f227 = FL_mwh_2001; expected 101377094.99
quietly summarize value if role == "FL_mwh2001"
scalar f227 = r(sum)
display "FL_mwh_2001 = " %20.6f f227
* f228 = FL_mwh_2002; expected 108163825.02
quietly summarize value if role == "FL_mwh2002"
scalar f228 = r(sum)
display "FL_mwh_2002 = " %20.6f f228
* f229 = FL_mwh_2003; expected 112649865.01
quietly summarize value if role == "FL_mwh2003"
scalar f229 = r(sum)
display "FL_mwh_2003 = " %20.6f f229
* f230 = FL_mwh_2004; expected 112203012.0
quietly summarize value if role == "FL_mwh2004"
scalar f230 = r(sum)
display "FL_mwh_2004 = " %20.6f f230
* f231 = FL_mwh_2005; expected 115791458.99
quietly summarize value if role == "FL_mwh2005"
scalar f231 = r(sum)
display "FL_mwh_2005 = " %20.6f f231
* f232 = FL_mwh_2006; expected 117053005.00999999
quietly summarize value if role == "FL_mwh2006"
scalar f232 = r(sum)
display "FL_mwh_2006 = " %20.6f f232
* f233 = FL_mwh_2007; expected 117816204.99
quietly summarize value if role == "FL_mwh2007"
scalar f233 = r(sum)
display "FL_mwh_2007 = " %20.6f f233
* f234 = FL_mwh_2008; expected 113936978.01
quietly summarize value if role == "FL_mwh2008"
scalar f234 = r(sum)
display "FL_mwh_2008 = " %20.6f f234
* f235 = FL_mwh_2009; expected 115473511.03
quietly summarize value if role == "FL_mwh2009"
scalar f235 = r(sum)
display "FL_mwh_2009 = " %20.6f f235
* f236 = FL_mwh_2010; expected 122244649.99
quietly summarize value if role == "FL_mwh2010"
scalar f236 = r(sum)
display "FL_mwh_2010 = " %20.6f f236
* f237 = FL_mwh_2011; expected 116341105.0
quietly summarize value if role == "FL_mwh2011"
scalar f237 = r(sum)
display "FL_mwh_2011 = " %20.6f f237
* f238 = FL_mwh_2012; expected 112127056.01
quietly summarize value if role == "FL_mwh2012"
scalar f238 = r(sum)
display "FL_mwh_2012 = " %20.6f f238
* f239 = FL_mwh_2013; expected 113293912.99
quietly summarize value if role == "FL_mwh2013"
scalar f239 = r(sum)
display "FL_mwh_2013 = " %20.6f f239
* f240 = FL_mwh_2014; expected 116535263.01
quietly summarize value if role == "FL_mwh2014"
scalar f240 = r(sum)
display "FL_mwh_2014 = " %20.6f f240
* f241 = FL_mwh_2015; expected 122759472.01
quietly summarize value if role == "FL_mwh2015"
scalar f241 = r(sum)
display "FL_mwh_2015 = " %20.6f f241
* f242 = FL_mwh_2016; expected 123320547.0
quietly summarize value if role == "FL_mwh2016"
scalar f242 = r(sum)
display "FL_mwh_2016 = " %20.6f f242
* f243 = FL_mwh_2017; expected 121462622.0
quietly summarize value if role == "FL_mwh2017"
scalar f243 = r(sum)
display "FL_mwh_2017 = " %20.6f f243
* f244 = FL_mwh_2018; expected 125528047.0
quietly summarize value if role == "FL_mwh2018"
scalar f244 = r(sum)
display "FL_mwh_2018 = " %20.6f f244
* f245 = FL_mwh_2019; expected 127181551.03
quietly summarize value if role == "FL_mwh2019"
scalar f245 = r(sum)
display "FL_mwh_2019 = " %20.6f f245
* f246 = FL_mwh_2020; expected 133298868.99
quietly summarize value if role == "FL_mwh2020"
scalar f246 = r(sum)
display "FL_mwh_2020 = " %20.6f f246
* f247 = FL_mwh_2021; expected 130412464.0
quietly summarize value if role == "FL_mwh2021"
scalar f247 = r(sum)
display "FL_mwh_2021 = " %20.6f f247
* f248 = FL_mwh_2022; expected 134245975.01
quietly summarize value if role == "FL_mwh2022"
scalar f248 = r(sum)
display "FL_mwh_2022 = " %20.6f f248
* f249 = FL_mwh_2023; expected 135805021.99
quietly summarize value if role == "FL_mwh2023"
scalar f249 = r(sum)
display "FL_mwh_2023 = " %20.6f f249
* f250 = FL_mwh_2024; expected 138370720.03
quietly summarize value if role == "FL_mwh2024"
scalar f250 = r(sum)
display "FL_mwh_2024 = " %20.6f f250
* f251 = FL_mwh_2025; expected 141435638.99
quietly summarize value if role == "FL_mwh2025"
scalar f251 = r(sum)
display "FL_mwh_2025 = " %20.6f f251
* f252 = GA_mwh_2001; expected 44380213.0
quietly summarize value if role == "GA_mwh2001"
scalar f252 = r(sum)
display "GA_mwh_2001 = " %20.6f f252
* f253 = GA_mwh_2002; expected 48599732.02
quietly summarize value if role == "GA_mwh2002"
scalar f253 = r(sum)
display "GA_mwh_2002 = " %20.6f f253
* f254 = GA_mwh_2003; expected 48174230.0
quietly summarize value if role == "GA_mwh2003"
scalar f254 = r(sum)
display "GA_mwh_2003 = " %20.6f f254
* f255 = GA_mwh_2004; expected 51123501.99
quietly summarize value if role == "GA_mwh2004"
scalar f255 = r(sum)
display "GA_mwh_2004 = " %20.6f f255
* f256 = GA_mwh_2005; expected 52826512.01
quietly summarize value if role == "GA_mwh2005"
scalar f256 = r(sum)
display "GA_mwh_2005 = " %20.6f f256
* f257 = GA_mwh_2006; expected 54520611.99
quietly summarize value if role == "GA_mwh2006"
scalar f257 = r(sum)
display "GA_mwh_2006 = " %20.6f f257
* f258 = GA_mwh_2007; expected 56223367.01
quietly summarize value if role == "GA_mwh2007"
scalar f258 = r(sum)
display "GA_mwh_2007 = " %20.6f f258
* f259 = GA_mwh_2008; expected 55586624.019999996
quietly summarize value if role == "GA_mwh2008"
scalar f259 = r(sum)
display "GA_mwh_2008 = " %20.6f f259
* f260 = GA_mwh_2009; expected 55157559.0
quietly summarize value if role == "GA_mwh2009"
scalar f260 = r(sum)
display "GA_mwh_2009 = " %20.6f f260
* f261 = GA_mwh_2010; expected 61554497.98
quietly summarize value if role == "GA_mwh2010"
scalar f261 = r(sum)
display "GA_mwh_2010 = " %20.6f f261
* f262 = GA_mwh_2011; expected 57749519.01
quietly summarize value if role == "GA_mwh2011"
scalar f262 = r(sum)
display "GA_mwh_2011 = " %20.6f f262
* f263 = GA_mwh_2012; expected 53660167.0
quietly summarize value if role == "GA_mwh2012"
scalar f263 = r(sum)
display "GA_mwh_2012 = " %20.6f f263
* f264 = GA_mwh_2013; expected 53544411.0
quietly summarize value if role == "GA_mwh2013"
scalar f264 = r(sum)
display "GA_mwh_2013 = " %20.6f f264
* f265 = GA_mwh_2014; expected 57167387.01
quietly summarize value if role == "GA_mwh2014"
scalar f265 = r(sum)
display "GA_mwh_2014 = " %20.6f f265
* f266 = GA_mwh_2015; expected 56421650.0
quietly summarize value if role == "GA_mwh2015"
scalar f266 = r(sum)
display "GA_mwh_2015 = " %20.6f f266
* f267 = GA_mwh_2016; expected 57889378.99
quietly summarize value if role == "GA_mwh2016"
scalar f267 = r(sum)
display "GA_mwh_2016 = " %20.6f f267
* f268 = GA_mwh_2017; expected 54771449.0
quietly summarize value if role == "GA_mwh2017"
scalar f268 = r(sum)
display "GA_mwh_2017 = " %20.6f f268
* f269 = GA_mwh_2018; expected 59689105.980000004
quietly summarize value if role == "GA_mwh2018"
scalar f269 = r(sum)
display "GA_mwh_2018 = " %20.6f f269
* f270 = GA_mwh_2019; expected 59331490.989999995
quietly summarize value if role == "GA_mwh2019"
scalar f270 = r(sum)
display "GA_mwh_2019 = " %20.6f f270
* f271 = GA_mwh_2020; expected 58220280.0
quietly summarize value if role == "GA_mwh2020"
scalar f271 = r(sum)
display "GA_mwh_2020 = " %20.6f f271
* f272 = GA_mwh_2021; expected 58684962.02
quietly summarize value if role == "GA_mwh2021"
scalar f272 = r(sum)
display "GA_mwh_2021 = " %20.6f f272
* f273 = GA_mwh_2022; expected 61140241.01
quietly summarize value if role == "GA_mwh2022"
scalar f273 = r(sum)
display "GA_mwh_2022 = " %20.6f f273
* f274 = GA_mwh_2023; expected 58412499.01
quietly summarize value if role == "GA_mwh2023"
scalar f274 = r(sum)
display "GA_mwh_2023 = " %20.6f f274
* f275 = GA_mwh_2024; expected 62062952.99
quietly summarize value if role == "GA_mwh2024"
scalar f275 = r(sum)
display "GA_mwh_2024 = " %20.6f f275
* f276 = GA_mwh_2025; expected 62917702.99
quietly summarize value if role == "GA_mwh2025"
scalar f276 = r(sum)
display "GA_mwh_2025 = " %20.6f f276
* f277 = HI_mwh_2001; expected 2802470.0
quietly summarize value if role == "HI_mwh2001"
scalar f277 = r(sum)
display "HI_mwh_2001 = " %20.6f f277
* f278 = HI_mwh_2002; expected 2898379.99
quietly summarize value if role == "HI_mwh2002"
scalar f278 = r(sum)
display "HI_mwh_2002 = " %20.6f f278
* f279 = HI_mwh_2003; expected 3027624.0
quietly summarize value if role == "HI_mwh2003"
scalar f279 = r(sum)
display "HI_mwh_2003 = " %20.6f f279
* f280 = HI_mwh_2004; expected 3162192.01
quietly summarize value if role == "HI_mwh2004"
scalar f280 = r(sum)
display "HI_mwh_2004 = " %20.6f f280
* f281 = HI_mwh_2005; expected 3164065.0
quietly summarize value if role == "HI_mwh2005"
scalar f281 = r(sum)
display "HI_mwh_2005 = " %20.6f f281
* f282 = HI_mwh_2006; expected 3182431.9899999998
quietly summarize value if role == "HI_mwh2006"
scalar f282 = r(sum)
display "HI_mwh_2006 = " %20.6f f282
* f283 = HI_mwh_2007; expected 3200725.0
quietly summarize value if role == "HI_mwh2007"
scalar f283 = r(sum)
display "HI_mwh_2007 = " %20.6f f283
* f284 = HI_mwh_2008; expected 3085237.0100000002
quietly summarize value if role == "HI_mwh2008"
scalar f284 = r(sum)
display "HI_mwh_2008 = " %20.6f f284
* f285 = HI_mwh_2009; expected 3055273.0
quietly summarize value if role == "HI_mwh2009"
scalar f285 = r(sum)
display "HI_mwh_2009 = " %20.6f f285
* f286 = HI_mwh_2010; expected 2989499.01
quietly summarize value if role == "HI_mwh2010"
scalar f286 = r(sum)
display "HI_mwh_2010 = " %20.6f f286
* f287 = HI_mwh_2011; expected 2928743.0
quietly summarize value if role == "HI_mwh2011"
scalar f287 = r(sum)
display "HI_mwh_2011 = " %20.6f f287
* f288 = HI_mwh_2012; expected 2739298.01
quietly summarize value if role == "HI_mwh2012"
scalar f288 = r(sum)
display "HI_mwh_2012 = " %20.6f f288
* f289 = HI_mwh_2013; expected 2608853.0
quietly summarize value if role == "HI_mwh2013"
scalar f289 = r(sum)
display "HI_mwh_2013 = " %20.6f f289
* f290 = HI_mwh_2014; expected 2583769.9899999998
quietly summarize value if role == "HI_mwh2014"
scalar f290 = r(sum)
display "HI_mwh_2014 = " %20.6f f290
* f291 = HI_mwh_2015; expected 2641336.02
quietly summarize value if role == "HI_mwh2015"
scalar f291 = r(sum)
display "HI_mwh_2015 = " %20.6f f291
* f292 = HI_mwh_2016; expected 2611726.99
quietly summarize value if role == "HI_mwh2016"
scalar f292 = r(sum)
display "HI_mwh_2016 = " %20.6f f292
* f293 = HI_mwh_2017; expected 2629679.02
quietly summarize value if role == "HI_mwh2017"
scalar f293 = r(sum)
display "HI_mwh_2017 = " %20.6f f293
* f294 = HI_mwh_2018; expected 2710698.02
quietly summarize value if role == "HI_mwh2018"
scalar f294 = r(sum)
display "HI_mwh_2018 = " %20.6f f294
* f295 = HI_mwh_2019; expected 2759774.01
quietly summarize value if role == "HI_mwh2019"
scalar f295 = r(sum)
display "HI_mwh_2019 = " %20.6f f295
* f296 = HI_mwh_2020; expected 2849114.01
quietly summarize value if role == "HI_mwh2020"
scalar f296 = r(sum)
display "HI_mwh_2020 = " %20.6f f296
* f297 = HI_mwh_2021; expected 2825082.02
quietly summarize value if role == "HI_mwh2021"
scalar f297 = r(sum)
display "HI_mwh_2021 = " %20.6f f297
* f298 = HI_mwh_2022; expected 2748479.0100000002
quietly summarize value if role == "HI_mwh2022"
scalar f298 = r(sum)
display "HI_mwh_2022 = " %20.6f f298
* f299 = HI_mwh_2023; expected 2693161.0
quietly summarize value if role == "HI_mwh2023"
scalar f299 = r(sum)
display "HI_mwh_2023 = " %20.6f f299
* f300 = HI_mwh_2024; expected 2651594.02
quietly summarize value if role == "HI_mwh2024"
scalar f300 = r(sum)
display "HI_mwh_2024 = " %20.6f f300
* f301 = HI_mwh_2025; expected 2772081.0
quietly summarize value if role == "HI_mwh2025"
scalar f301 = r(sum)
display "HI_mwh_2025 = " %20.6f f301
* f302 = IA_mwh_2001; expected 12429672.0
quietly summarize value if role == "IA_mwh2001"
scalar f302 = r(sum)
display "IA_mwh_2001 = " %20.6f f302
* f303 = IA_mwh_2002; expected 12920571.01
quietly summarize value if role == "IA_mwh2002"
scalar f303 = r(sum)
display "IA_mwh_2002 = " %20.6f f303
* f304 = IA_mwh_2003; expected 12767551.0
quietly summarize value if role == "IA_mwh2003"
scalar f304 = r(sum)
display "IA_mwh_2003 = " %20.6f f304
* f305 = IA_mwh_2004; expected 12625127.0
quietly summarize value if role == "IA_mwh2004"
scalar f305 = r(sum)
display "IA_mwh_2004 = " %20.6f f305
* f306 = IA_mwh_2005; expected 13570603.99
quietly summarize value if role == "IA_mwh2005"
scalar f306 = r(sum)
display "IA_mwh_2005 = " %20.6f f306
* f307 = IA_mwh_2006; expected 13344308.01
quietly summarize value if role == "IA_mwh2006"
scalar f307 = r(sum)
display "IA_mwh_2006 = " %20.6f f307
* f308 = IA_mwh_2007; expected 14060335.99
quietly summarize value if role == "IA_mwh2007"
scalar f308 = r(sum)
display "IA_mwh_2007 = " %20.6f f308
* f309 = IA_mwh_2008; expected 14073160.0
quietly summarize value if role == "IA_mwh2008"
scalar f309 = r(sum)
display "IA_mwh_2008 = " %20.6f f309
* f310 = IA_mwh_2009; expected 13723413.02
quietly summarize value if role == "IA_mwh2009"
scalar f310 = r(sum)
display "IA_mwh_2009 = " %20.6f f310
* f311 = IA_mwh_2010; expected 14554887.98
quietly summarize value if role == "IA_mwh2010"
scalar f311 = r(sum)
display "IA_mwh_2010 = " %20.6f f311
* f312 = IA_mwh_2011; expected 14326770.99
quietly summarize value if role == "IA_mwh2011"
scalar f312 = r(sum)
display "IA_mwh_2011 = " %20.6f f312
* f313 = IA_mwh_2012; expected 13987612.99
quietly summarize value if role == "IA_mwh2012"
scalar f313 = r(sum)
display "IA_mwh_2012 = " %20.6f f313
* f314 = IA_mwh_2013; expected 14625866.01
quietly summarize value if role == "IA_mwh2013"
scalar f314 = r(sum)
display "IA_mwh_2013 = " %20.6f f314
* f315 = IA_mwh_2014; expected 14426581.98
quietly summarize value if role == "IA_mwh2014"
scalar f315 = r(sum)
display "IA_mwh_2014 = " %20.6f f315
* f316 = IA_mwh_2015; expected 13786327.92
quietly summarize value if role == "IA_mwh2015"
scalar f316 = r(sum)
display "IA_mwh_2015 = " %20.6f f316
* f317 = IA_mwh_2016; expected 14093678.03
quietly summarize value if role == "IA_mwh2016"
scalar f317 = r(sum)
display "IA_mwh_2016 = " %20.6f f317
* f318 = IA_mwh_2017; expected 13721868.99
quietly summarize value if role == "IA_mwh2017"
scalar f318 = r(sum)
display "IA_mwh_2017 = " %20.6f f318
* f319 = IA_mwh_2018; expected 14840349.03
quietly summarize value if role == "IA_mwh2018"
scalar f319 = r(sum)
display "IA_mwh_2018 = " %20.6f f319
* f320 = IA_mwh_2019; expected 14494821.01
quietly summarize value if role == "IA_mwh2019"
scalar f320 = r(sum)
display "IA_mwh_2019 = " %20.6f f320
* f321 = IA_mwh_2020; expected 14567482.98
quietly summarize value if role == "IA_mwh2020"
scalar f321 = r(sum)
display "IA_mwh_2020 = " %20.6f f321
* f322 = IA_mwh_2021; expected 14651755.01
quietly summarize value if role == "IA_mwh2021"
scalar f322 = r(sum)
display "IA_mwh_2021 = " %20.6f f322
* f323 = IA_mwh_2022; expected 15192858.99
quietly summarize value if role == "IA_mwh2022"
scalar f323 = r(sum)
display "IA_mwh_2022 = " %20.6f f323
* f324 = IA_mwh_2023; expected 14581845.0
quietly summarize value if role == "IA_mwh2023"
scalar f324 = r(sum)
display "IA_mwh_2023 = " %20.6f f324
* f325 = IA_mwh_2024; expected 14468849.98
quietly summarize value if role == "IA_mwh2024"
scalar f325 = r(sum)
display "IA_mwh_2024 = " %20.6f f325
* f326 = IA_mwh_2025; expected 15089329.0
quietly summarize value if role == "IA_mwh2025"
scalar f326 = r(sum)
display "IA_mwh_2025 = " %20.6f f326
* f327 = ID_mwh_2001; expected 6905546.01
quietly summarize value if role == "ID_mwh2001"
scalar f327 = r(sum)
display "ID_mwh_2001 = " %20.6f f327
* f328 = ID_mwh_2002; expected 7055912.0
quietly summarize value if role == "ID_mwh2002"
scalar f328 = r(sum)
display "ID_mwh_2002 = " %20.6f f328
* f329 = ID_mwh_2003; expected 7089744.0
quietly summarize value if role == "ID_mwh2003"
scalar f329 = r(sum)
display "ID_mwh_2003 = " %20.6f f329
* f330 = ID_mwh_2004; expected 7313929.01
quietly summarize value if role == "ID_mwh2004"
scalar f330 = r(sum)
display "ID_mwh_2004 = " %20.6f f330
* f331 = ID_mwh_2005; expected 7600765.98
quietly summarize value if role == "ID_mwh2005"
scalar f331 = r(sum)
display "ID_mwh_2005 = " %20.6f f331
* f332 = ID_mwh_2006; expected 8057475.0
quietly summarize value if role == "ID_mwh2006"
scalar f332 = r(sum)
display "ID_mwh_2006 = " %20.6f f332
* f333 = ID_mwh_2007; expected 8339433.0
quietly summarize value if role == "ID_mwh2007"
scalar f333 = r(sum)
display "ID_mwh_2007 = " %20.6f f333
* f334 = ID_mwh_2008; expected 8539743.01
quietly summarize value if role == "ID_mwh2008"
scalar f334 = r(sum)
display "ID_mwh_2008 = " %20.6f f334
* f335 = ID_mwh_2009; expected 8553610.0
quietly summarize value if role == "ID_mwh2009"
scalar f335 = r(sum)
display "ID_mwh_2009 = " %20.6f f335
* f336 = ID_mwh_2010; expected 8136736.02
quietly summarize value if role == "ID_mwh2010"
scalar f336 = r(sum)
display "ID_mwh_2010 = " %20.6f f336
* f337 = ID_mwh_2011; expected 8389866.0
quietly summarize value if role == "ID_mwh2011"
scalar f337 = r(sum)
display "ID_mwh_2011 = " %20.6f f337
* f338 = ID_mwh_2012; expected 8159349.0
quietly summarize value if role == "ID_mwh2012"
scalar f338 = r(sum)
display "ID_mwh_2012 = " %20.6f f338
* f339 = ID_mwh_2013; expected 8619262.0
quietly summarize value if role == "ID_mwh2013"
scalar f339 = r(sum)
display "ID_mwh_2013 = " %20.6f f339
* f340 = ID_mwh_2014; expected 8134912.98
quietly summarize value if role == "ID_mwh2014"
scalar f340 = r(sum)
display "ID_mwh_2014 = " %20.6f f340
* f341 = ID_mwh_2015; expected 8054693.0200000005
quietly summarize value if role == "ID_mwh2015"
scalar f341 = r(sum)
display "ID_mwh_2015 = " %20.6f f341
* f342 = ID_mwh_2016; expected 8172021.99
quietly summarize value if role == "ID_mwh2016"
scalar f342 = r(sum)
display "ID_mwh_2016 = " %20.6f f342
* f343 = ID_mwh_2017; expected 8727901.01
quietly summarize value if role == "ID_mwh2017"
scalar f343 = r(sum)
display "ID_mwh_2017 = " %20.6f f343
* f344 = ID_mwh_2018; expected 8427578.0
quietly summarize value if role == "ID_mwh2018"
scalar f344 = r(sum)
display "ID_mwh_2018 = " %20.6f f344
* f345 = ID_mwh_2019; expected 8696843.0
quietly summarize value if role == "ID_mwh2019"
scalar f345 = r(sum)
display "ID_mwh_2019 = " %20.6f f345
* f346 = ID_mwh_2020; expected 8970751.01
quietly summarize value if role == "ID_mwh2020"
scalar f346 = r(sum)
display "ID_mwh_2020 = " %20.6f f346
* f347 = ID_mwh_2021; expected 9300842.99
quietly summarize value if role == "ID_mwh2021"
scalar f347 = r(sum)
display "ID_mwh_2021 = " %20.6f f347
* f348 = ID_mwh_2022; expected 9963653.01
quietly summarize value if role == "ID_mwh2022"
scalar f348 = r(sum)
display "ID_mwh_2022 = " %20.6f f348
* f349 = ID_mwh_2023; expected 9793265.01
quietly summarize value if role == "ID_mwh2023"
scalar f349 = r(sum)
display "ID_mwh_2023 = " %20.6f f349
* f350 = ID_mwh_2024; expected 9832269.0
quietly summarize value if role == "ID_mwh2024"
scalar f350 = r(sum)
display "ID_mwh_2024 = " %20.6f f350
* f351 = ID_mwh_2025; expected 9936216.01
quietly summarize value if role == "ID_mwh2025"
scalar f351 = r(sum)
display "ID_mwh_2025 = " %20.6f f351
* f352 = IL_mwh_2001; expected 41820004.99
quietly summarize value if role == "IL_mwh2001"
scalar f352 = r(sum)
display "IL_mwh_2001 = " %20.6f f352
* f353 = IL_mwh_2002; expected 45030069.01
quietly summarize value if role == "IL_mwh2002"
scalar f353 = r(sum)
display "IL_mwh_2002 = " %20.6f f353
* f354 = IL_mwh_2003; expected 43161332.0
quietly summarize value if role == "IL_mwh2003"
scalar f354 = r(sum)
display "IL_mwh_2003 = " %20.6f f354
* f355 = IL_mwh_2004; expected 43442532.99
quietly summarize value if role == "IL_mwh2004"
scalar f355 = r(sum)
display "IL_mwh_2004 = " %20.6f f355
* f356 = IL_mwh_2005; expected 48592600.99
quietly summarize value if role == "IL_mwh2005"
scalar f356 = r(sum)
display "IL_mwh_2005 = " %20.6f f356
* f357 = IL_mwh_2006; expected 46381486.0
quietly summarize value if role == "IL_mwh2006"
scalar f357 = r(sum)
display "IL_mwh_2006 = " %20.6f f357
* f358 = IL_mwh_2007; expected 48036260.99
quietly summarize value if role == "IL_mwh2007"
scalar f358 = r(sum)
display "IL_mwh_2007 = " %20.6f f358
* f359 = IL_mwh_2008; expected 46780346.019999996
quietly summarize value if role == "IL_mwh2008"
scalar f359 = r(sum)
display "IL_mwh_2008 = " %20.6f f359
* f360 = IL_mwh_2009; expected 44324492.01
quietly summarize value if role == "IL_mwh2009"
scalar f360 = r(sum)
display "IL_mwh_2009 = " %20.6f f360
* f361 = IL_mwh_2010; expected 48582984.019999996
quietly summarize value if role == "IL_mwh2010"
scalar f361 = r(sum)
display "IL_mwh_2010 = " %20.6f f361
* f362 = IL_mwh_2011; expected 47057002.05
quietly summarize value if role == "IL_mwh2011"
scalar f362 = r(sum)
display "IL_mwh_2011 = " %20.6f f362
* f363 = IL_mwh_2012; expected 46901870.01
quietly summarize value if role == "IL_mwh2012"
scalar f363 = r(sum)
display "IL_mwh_2012 = " %20.6f f363
* f364 = IL_mwh_2013; expected 46372234.01
quietly summarize value if role == "IL_mwh2013"
scalar f364 = r(sum)
display "IL_mwh_2013 = " %20.6f f364
* f365 = IL_mwh_2014; expected 46009457.99
quietly summarize value if role == "IL_mwh2014"
scalar f365 = r(sum)
display "IL_mwh_2014 = " %20.6f f365
* f366 = IL_mwh_2015; expected 44645638.0
quietly summarize value if role == "IL_mwh2015"
scalar f366 = r(sum)
display "IL_mwh_2015 = " %20.6f f366
* f367 = IL_mwh_2016; expected 45990051.99
quietly summarize value if role == "IL_mwh2016"
scalar f367 = r(sum)
display "IL_mwh_2016 = " %20.6f f367
* f368 = IL_mwh_2017; expected 43717391.03
quietly summarize value if role == "IL_mwh2017"
scalar f368 = r(sum)
display "IL_mwh_2017 = " %20.6f f368
* f369 = IL_mwh_2018; expected 47225915.01
quietly summarize value if role == "IL_mwh2018"
scalar f369 = r(sum)
display "IL_mwh_2018 = " %20.6f f369
* f370 = IL_mwh_2019; expected 45220258.01
quietly summarize value if role == "IL_mwh2019"
scalar f370 = r(sum)
display "IL_mwh_2019 = " %20.6f f370
* f371 = IL_mwh_2020; expected 46170538.0
quietly summarize value if role == "IL_mwh2020"
scalar f371 = r(sum)
display "IL_mwh_2020 = " %20.6f f371
* f372 = IL_mwh_2021; expected 46813067.99
quietly summarize value if role == "IL_mwh2021"
scalar f372 = r(sum)
display "IL_mwh_2021 = " %20.6f f372
* f373 = IL_mwh_2022; expected 46479195.0
quietly summarize value if role == "IL_mwh2022"
scalar f373 = r(sum)
display "IL_mwh_2022 = " %20.6f f373
* f374 = IL_mwh_2023; expected 43319747.02
quietly summarize value if role == "IL_mwh2023"
scalar f374 = r(sum)
display "IL_mwh_2023 = " %20.6f f374
* f375 = IL_mwh_2024; expected 44850718.99
quietly summarize value if role == "IL_mwh2024"
scalar f375 = r(sum)
display "IL_mwh_2024 = " %20.6f f375
* f376 = IL_mwh_2025; expected 46625606.0
quietly summarize value if role == "IL_mwh2025"
scalar f376 = r(sum)
display "IL_mwh_2025 = " %20.6f f376
* f377 = IN_mwh_2001; expected 29419675.0
quietly summarize value if role == "IN_mwh2001"
scalar f377 = r(sum)
display "IN_mwh_2001 = " %20.6f f377
* f378 = IN_mwh_2002; expected 31567900.0
quietly summarize value if role == "IN_mwh2002"
scalar f378 = r(sum)
display "IN_mwh_2002 = " %20.6f f378
* f379 = IN_mwh_2003; expected 30726178.02
quietly summarize value if role == "IN_mwh2003"
scalar f379 = r(sum)
display "IN_mwh_2003 = " %20.6f f379
* f380 = IN_mwh_2004; expected 31192229.02
quietly summarize value if role == "IN_mwh2004"
scalar f380 = r(sum)
display "IN_mwh_2004 = " %20.6f f380
* f381 = IN_mwh_2005; expected 33628670.0
quietly summarize value if role == "IN_mwh2005"
scalar f381 = r(sum)
display "IN_mwh_2005 = " %20.6f f381
* f382 = IN_mwh_2006; expected 32286466.99
quietly summarize value if role == "IN_mwh2006"
scalar f382 = r(sum)
display "IN_mwh_2006 = " %20.6f f382
* f383 = IN_mwh_2007; expected 34646057.01
quietly summarize value if role == "IN_mwh2007"
scalar f383 = r(sum)
display "IN_mwh_2007 = " %20.6f f383
* f384 = IN_mwh_2008; expected 33980410.99
quietly summarize value if role == "IN_mwh2008"
scalar f384 = r(sum)
display "IN_mwh_2008 = " %20.6f f384
* f385 = IN_mwh_2009; expected 32548113.03
quietly summarize value if role == "IN_mwh2009"
scalar f385 = r(sum)
display "IN_mwh_2009 = " %20.6f f385
* f386 = IN_mwh_2010; expected 35058372.01
quietly summarize value if role == "IN_mwh2010"
scalar f386 = r(sum)
display "IN_mwh_2010 = " %20.6f f386
* f387 = IN_mwh_2011; expected 33912098.0
quietly summarize value if role == "IN_mwh2011"
scalar f387 = r(sum)
display "IN_mwh_2011 = " %20.6f f387
* f388 = IN_mwh_2012; expected 32963522.04
quietly summarize value if role == "IN_mwh2012"
scalar f388 = r(sum)
display "IN_mwh_2012 = " %20.6f f388
* f389 = IN_mwh_2013; expected 33406629.98
quietly summarize value if role == "IN_mwh2013"
scalar f389 = r(sum)
display "IN_mwh_2013 = " %20.6f f389
* f390 = IN_mwh_2014; expected 33703965.0
quietly summarize value if role == "IN_mwh2014"
scalar f390 = r(sum)
display "IN_mwh_2014 = " %20.6f f390
* f391 = IN_mwh_2015; expected 32441693.009999998
quietly summarize value if role == "IN_mwh2015"
scalar f391 = r(sum)
display "IN_mwh_2015 = " %20.6f f391
* f392 = IN_mwh_2016; expected 33025955.01
quietly summarize value if role == "IN_mwh2016"
scalar f392 = r(sum)
display "IN_mwh_2016 = " %20.6f f392
* f393 = IN_mwh_2017; expected 31551558.03
quietly summarize value if role == "IN_mwh2017"
scalar f393 = r(sum)
display "IN_mwh_2017 = " %20.6f f393
* f394 = IN_mwh_2018; expected 34574663.99
quietly summarize value if role == "IN_mwh2018"
scalar f394 = r(sum)
display "IN_mwh_2018 = " %20.6f f394
* f395 = IN_mwh_2019; expected 33249234.0
quietly summarize value if role == "IN_mwh2019"
scalar f395 = r(sum)
display "IN_mwh_2019 = " %20.6f f395
* f396 = IN_mwh_2020; expected 32878355.02
quietly summarize value if role == "IN_mwh2020"
scalar f396 = r(sum)
display "IN_mwh_2020 = " %20.6f f396
* f397 = IN_mwh_2021; expected 33471970.01
quietly summarize value if role == "IN_mwh2021"
scalar f397 = r(sum)
display "IN_mwh_2021 = " %20.6f f397
* f398 = IN_mwh_2022; expected 34058498.0
quietly summarize value if role == "IN_mwh2022"
scalar f398 = r(sum)
display "IN_mwh_2022 = " %20.6f f398
* f399 = IN_mwh_2023; expected 31739242.99
quietly summarize value if role == "IN_mwh2023"
scalar f399 = r(sum)
display "IN_mwh_2023 = " %20.6f f399
* f400 = IN_mwh_2024; expected 33048641.0
quietly summarize value if role == "IN_mwh2024"
scalar f400 = r(sum)
display "IN_mwh_2024 = " %20.6f f400
* f401 = IN_mwh_2025; expected 34713250.0
quietly summarize value if role == "IN_mwh2025"
scalar f401 = r(sum)
display "IN_mwh_2025 = " %20.6f f401
* f402 = KS_mwh_2001; expected 12062329.02
quietly summarize value if role == "KS_mwh2001"
scalar f402 = r(sum)
display "KS_mwh_2001 = " %20.6f f402
* f403 = KS_mwh_2002; expected 12745301.01
quietly summarize value if role == "KS_mwh2002"
scalar f403 = r(sum)
display "KS_mwh_2002 = " %20.6f f403
* f404 = KS_mwh_2003; expected 12602296.01
quietly summarize value if role == "KS_mwh2003"
scalar f404 = r(sum)
display "KS_mwh_2003 = " %20.6f f404
* f405 = KS_mwh_2004; expected 12416599.0
quietly summarize value if role == "KS_mwh2004"
scalar f405 = r(sum)
display "KS_mwh_2004 = " %20.6f f405
* f406 = KS_mwh_2005; expected 13406146.0
quietly summarize value if role == "KS_mwh2005"
scalar f406 = r(sum)
display "KS_mwh_2005 = " %20.6f f406
* f407 = KS_mwh_2006; expected 13502670.99
quietly summarize value if role == "KS_mwh2006"
scalar f407 = r(sum)
display "KS_mwh_2006 = " %20.6f f407
* f408 = KS_mwh_2007; expected 13806496.0
quietly summarize value if role == "KS_mwh2007"
scalar f408 = r(sum)
display "KS_mwh_2007 = " %20.6f f408
* f409 = KS_mwh_2008; expected 13501924.0
quietly summarize value if role == "KS_mwh2008"
scalar f409 = r(sum)
display "KS_mwh_2008 = " %20.6f f409
* f410 = KS_mwh_2009; expected 13149100.01
quietly summarize value if role == "KS_mwh2009"
scalar f410 = r(sum)
display "KS_mwh_2009 = " %20.6f f410
* f411 = KS_mwh_2010; expected 14334086.0
quietly summarize value if role == "KS_mwh2010"
scalar f411 = r(sum)
display "KS_mwh_2010 = " %20.6f f411
* f412 = KS_mwh_2011; expected 14343747.97
quietly summarize value if role == "KS_mwh2011"
scalar f412 = r(sum)
display "KS_mwh_2011 = " %20.6f f412
* f413 = KS_mwh_2012; expected 13796678.99
quietly summarize value if role == "KS_mwh2012"
scalar f413 = r(sum)
display "KS_mwh_2012 = " %20.6f f413
* f414 = KS_mwh_2013; expected 13593003.03
quietly summarize value if role == "KS_mwh2013"
scalar f414 = r(sum)
display "KS_mwh_2013 = " %20.6f f414
* f415 = KS_mwh_2014; expected 13684952.04
quietly summarize value if role == "KS_mwh2014"
scalar f415 = r(sum)
display "KS_mwh_2014 = " %20.6f f415
* f416 = KS_mwh_2015; expected 13241682.02
quietly summarize value if role == "KS_mwh2015"
scalar f416 = r(sum)
display "KS_mwh_2015 = " %20.6f f416
* f417 = KS_mwh_2016; expected 13509235.02
quietly summarize value if role == "KS_mwh2016"
scalar f417 = r(sum)
display "KS_mwh_2016 = " %20.6f f417
* f418 = KS_mwh_2017; expected 13013421.98
quietly summarize value if role == "KS_mwh2017"
scalar f418 = r(sum)
display "KS_mwh_2017 = " %20.6f f418
* f419 = KS_mwh_2018; expected 14187192.0
quietly summarize value if role == "KS_mwh2018"
scalar f419 = r(sum)
display "KS_mwh_2018 = " %20.6f f419
* f420 = KS_mwh_2019; expected 13630661.0
quietly summarize value if role == "KS_mwh2019"
scalar f420 = r(sum)
display "KS_mwh_2019 = " %20.6f f420
* f421 = KS_mwh_2020; expected 13592444.0
quietly summarize value if role == "KS_mwh2020"
scalar f421 = r(sum)
display "KS_mwh_2020 = " %20.6f f421
* f422 = KS_mwh_2021; expected 13769410.02
quietly summarize value if role == "KS_mwh2021"
scalar f422 = r(sum)
display "KS_mwh_2021 = " %20.6f f422
* f423 = KS_mwh_2022; expected 14443522.03
quietly summarize value if role == "KS_mwh2022"
scalar f423 = r(sum)
display "KS_mwh_2022 = " %20.6f f423
* f424 = KS_mwh_2023; expected 13815433.99
quietly summarize value if role == "KS_mwh2023"
scalar f424 = r(sum)
display "KS_mwh_2023 = " %20.6f f424
* f425 = KS_mwh_2024; expected 13839988.97
quietly summarize value if role == "KS_mwh2024"
scalar f425 = r(sum)
display "KS_mwh_2024 = " %20.6f f425
* f426 = KS_mwh_2025; expected 13943811.98
quietly summarize value if role == "KS_mwh2025"
scalar f426 = r(sum)
display "KS_mwh_2025 = " %20.6f f426
* f427 = KY_mwh_2001; expected 23698315.990000002
quietly summarize value if role == "KY_mwh2001"
scalar f427 = r(sum)
display "KY_mwh_2001 = " %20.6f f427
* f428 = KY_mwh_2002; expected 25347156.97
quietly summarize value if role == "KY_mwh2002"
scalar f428 = r(sum)
display "KY_mwh_2002 = " %20.6f f428
* f429 = KY_mwh_2003; expected 24703644.990000002
quietly summarize value if role == "KY_mwh2003"
scalar f429 = r(sum)
display "KY_mwh_2003 = " %20.6f f429
* f430 = KY_mwh_2004; expected 25186568.0
quietly summarize value if role == "KY_mwh2004"
scalar f430 = r(sum)
display "KY_mwh_2004 = " %20.6f f430
* f431 = KY_mwh_2005; expected 26947109.0
quietly summarize value if role == "KY_mwh2005"
scalar f431 = r(sum)
display "KY_mwh_2005 = " %20.6f f431
* f432 = KY_mwh_2006; expected 25948877.98
quietly summarize value if role == "KY_mwh2006"
scalar f432 = r(sum)
display "KY_mwh_2006 = " %20.6f f432
* f433 = KY_mwh_2007; expected 28003953.0
quietly summarize value if role == "KY_mwh2007"
scalar f433 = r(sum)
display "KY_mwh_2007 = " %20.6f f433
* f434 = KY_mwh_2008; expected 27561641.03
quietly summarize value if role == "KY_mwh2008"
scalar f434 = r(sum)
display "KY_mwh_2008 = " %20.6f f434
* f435 = KY_mwh_2009; expected 26560669.0
quietly summarize value if role == "KY_mwh2009"
scalar f435 = r(sum)
display "KY_mwh_2009 = " %20.6f f435
* f436 = KY_mwh_2010; expected 29136517.99
quietly summarize value if role == "KY_mwh2010"
scalar f436 = r(sum)
display "KY_mwh_2010 = " %20.6f f436
* f437 = KY_mwh_2011; expected 27197836.0
quietly summarize value if role == "KY_mwh2011"
scalar f437 = r(sum)
display "KY_mwh_2011 = " %20.6f f437
* f438 = KY_mwh_2012; expected 26096706.98
quietly summarize value if role == "KY_mwh2012"
scalar f438 = r(sum)
display "KY_mwh_2012 = " %20.6f f438
* f439 = KY_mwh_2013; expected 26788097.990000002
quietly summarize value if role == "KY_mwh2013"
scalar f439 = r(sum)
display "KY_mwh_2013 = " %20.6f f439
* f440 = KY_mwh_2014; expected 27399767.98
quietly summarize value if role == "KY_mwh2014"
scalar f440 = r(sum)
display "KY_mwh_2014 = " %20.6f f440
* f441 = KY_mwh_2015; expected 26168093.0
quietly summarize value if role == "KY_mwh2015"
scalar f441 = r(sum)
display "KY_mwh_2015 = " %20.6f f441
* f442 = KY_mwh_2016; expected 26338436.990000002
quietly summarize value if role == "KY_mwh2016"
scalar f442 = r(sum)
display "KY_mwh_2016 = " %20.6f f442
* f443 = KY_mwh_2017; expected 24882581.98
quietly summarize value if role == "KY_mwh2017"
scalar f443 = r(sum)
display "KY_mwh_2017 = " %20.6f f443
* f444 = KY_mwh_2018; expected 27712721.98
quietly summarize value if role == "KY_mwh2018"
scalar f444 = r(sum)
display "KY_mwh_2018 = " %20.6f f444
* f445 = KY_mwh_2019; expected 26573076.009999998
quietly summarize value if role == "KY_mwh2019"
scalar f445 = r(sum)
display "KY_mwh_2019 = " %20.6f f445
* f446 = KY_mwh_2020; expected 25935096.02
quietly summarize value if role == "KY_mwh2020"
scalar f446 = r(sum)
display "KY_mwh_2020 = " %20.6f f446
* f447 = KY_mwh_2021; expected 26434371.03
quietly summarize value if role == "KY_mwh2021"
scalar f447 = r(sum)
display "KY_mwh_2021 = " %20.6f f447
* f448 = KY_mwh_2022; expected 26840186.01
quietly summarize value if role == "KY_mwh2022"
scalar f448 = r(sum)
display "KY_mwh_2022 = " %20.6f f448
* f449 = KY_mwh_2023; expected 24552708.0
quietly summarize value if role == "KY_mwh2023"
scalar f449 = r(sum)
display "KY_mwh_2023 = " %20.6f f449
* f450 = KY_mwh_2024; expected 26085708.99
quietly summarize value if role == "KY_mwh2024"
scalar f450 = r(sum)
display "KY_mwh_2024 = " %20.6f f450
* f451 = KY_mwh_2025; expected 27428973.0
quietly summarize value if role == "KY_mwh2025"
scalar f451 = r(sum)
display "KY_mwh_2025 = " %20.6f f451
* f452 = LA_mwh_2001; expected 25800335.0
quietly summarize value if role == "LA_mwh2001"
scalar f452 = r(sum)
display "LA_mwh_2001 = " %20.6f f452
* f453 = LA_mwh_2002; expected 28157092.01
quietly summarize value if role == "LA_mwh2002"
scalar f453 = r(sum)
display "LA_mwh_2002 = " %20.6f f453
* f454 = LA_mwh_2003; expected 28572305.0
quietly summarize value if role == "LA_mwh2003"
scalar f454 = r(sum)
display "LA_mwh_2003 = " %20.6f f454
* f455 = LA_mwh_2004; expected 28862995.990000002
quietly summarize value if role == "LA_mwh2004"
scalar f455 = r(sum)
display "LA_mwh_2004 = " %20.6f f455
* f456 = LA_mwh_2005; expected 28654171.0
quietly summarize value if role == "LA_mwh2005"
scalar f456 = r(sum)
display "LA_mwh_2005 = " %20.6f f456
* f457 = LA_mwh_2006; expected 28112801.0
quietly summarize value if role == "LA_mwh2006"
scalar f457 = r(sum)
display "LA_mwh_2006 = " %20.6f f457
* f458 = LA_mwh_2007; expected 28877812.01
quietly summarize value if role == "LA_mwh2007"
scalar f458 = r(sum)
display "LA_mwh_2007 = " %20.6f f458
* f459 = LA_mwh_2008; expected 28848402.0
quietly summarize value if role == "LA_mwh2008"
scalar f459 = r(sum)
display "LA_mwh_2008 = " %20.6f f459
* f460 = LA_mwh_2009; expected 29746798.009999998
quietly summarize value if role == "LA_mwh2009"
scalar f460 = r(sum)
display "LA_mwh_2009 = " %20.6f f460
* f461 = LA_mwh_2010; expected 32678931.009999998
quietly summarize value if role == "LA_mwh2010"
scalar f461 = r(sum)
display "LA_mwh_2010 = " %20.6f f461
* f462 = LA_mwh_2011; expected 32019040.02
quietly summarize value if role == "LA_mwh2011"
scalar f462 = r(sum)
display "LA_mwh_2011 = " %20.6f f462
* f463 = LA_mwh_2012; expected 30026587.99
quietly summarize value if role == "LA_mwh2012"
scalar f463 = r(sum)
display "LA_mwh_2012 = " %20.6f f463
* f464 = LA_mwh_2013; expected 30709206.009999998
quietly summarize value if role == "LA_mwh2013"
scalar f464 = r(sum)
display "LA_mwh_2013 = " %20.6f f464
* f465 = LA_mwh_2014; expected 31400683.0
quietly summarize value if role == "LA_mwh2014"
scalar f465 = r(sum)
display "LA_mwh_2014 = " %20.6f f465
* f466 = LA_mwh_2015; expected 31545313.009999998
quietly summarize value if role == "LA_mwh2015"
scalar f466 = r(sum)
display "LA_mwh_2015 = " %20.6f f466
* f467 = LA_mwh_2016; expected 30650067.01
quietly summarize value if role == "LA_mwh2016"
scalar f467 = r(sum)
display "LA_mwh_2016 = " %20.6f f467
* f468 = LA_mwh_2017; expected 29531960.0
quietly summarize value if role == "LA_mwh2017"
scalar f468 = r(sum)
display "LA_mwh_2017 = " %20.6f f468
* f469 = LA_mwh_2018; expected 32065538.02
quietly summarize value if role == "LA_mwh2018"
scalar f469 = r(sum)
display "LA_mwh_2018 = " %20.6f f469
* f470 = LA_mwh_2019; expected 30986024.009999998
quietly summarize value if role == "LA_mwh2019"
scalar f470 = r(sum)
display "LA_mwh_2019 = " %20.6f f470
* f471 = LA_mwh_2020; expected 30440746.03
quietly summarize value if role == "LA_mwh2020"
scalar f471 = r(sum)
display "LA_mwh_2020 = " %20.6f f471
* f472 = LA_mwh_2021; expected 30408224.02
quietly summarize value if role == "LA_mwh2021"
scalar f472 = r(sum)
display "LA_mwh_2021 = " %20.6f f472
* f473 = LA_mwh_2022; expected 31444708.0
quietly summarize value if role == "LA_mwh2022"
scalar f473 = r(sum)
display "LA_mwh_2022 = " %20.6f f473
* f474 = LA_mwh_2023; expected 31746570.0
quietly summarize value if role == "LA_mwh2023"
scalar f474 = r(sum)
display "LA_mwh_2023 = " %20.6f f474
* f475 = LA_mwh_2024; expected 30974840.01
quietly summarize value if role == "LA_mwh2024"
scalar f475 = r(sum)
display "LA_mwh_2024 = " %20.6f f475
* f476 = LA_mwh_2025; expected 31699833.03
quietly summarize value if role == "LA_mwh2025"
scalar f476 = r(sum)
display "LA_mwh_2025 = " %20.6f f476
* f477 = MA_mwh_2001; expected 17983531.0
quietly summarize value if role == "MA_mwh2001"
scalar f477 = r(sum)
display "MA_mwh_2001 = " %20.6f f477
* f478 = MA_mwh_2002; expected 18694666.009999998
quietly summarize value if role == "MA_mwh2002"
scalar f478 = r(sum)
display "MA_mwh_2002 = " %20.6f f478
* f479 = MA_mwh_2003; expected 19590790.990000002
quietly summarize value if role == "MA_mwh2003"
scalar f479 = r(sum)
display "MA_mwh_2003 = " %20.6f f479
* f480 = MA_mwh_2004; expected 19768528.98
quietly summarize value if role == "MA_mwh2004"
scalar f480 = r(sum)
display "MA_mwh_2004 = " %20.6f f480
* f481 = MA_mwh_2005; expected 20539324.01
quietly summarize value if role == "MA_mwh2005"
scalar f481 = r(sum)
display "MA_mwh_2005 = " %20.6f f481
* f482 = MA_mwh_2006; expected 19624430.01
quietly summarize value if role == "MA_mwh2006"
scalar f482 = r(sum)
display "MA_mwh_2006 = " %20.6f f482
* f483 = MA_mwh_2007; expected 20137533.0
quietly summarize value if role == "MA_mwh2007"
scalar f483 = r(sum)
display "MA_mwh_2007 = " %20.6f f483
* f484 = MA_mwh_2008; expected 19638491.01
quietly summarize value if role == "MA_mwh2008"
scalar f484 = r(sum)
display "MA_mwh_2008 = " %20.6f f484
* f485 = MA_mwh_2009; expected 19474647.02
quietly summarize value if role == "MA_mwh2009"
scalar f485 = r(sum)
display "MA_mwh_2009 = " %20.6f f485
* f486 = MA_mwh_2010; expected 21409005.01
quietly summarize value if role == "MA_mwh2010"
scalar f486 = r(sum)
display "MA_mwh_2010 = " %20.6f f486
* f487 = MA_mwh_2011; expected 20472512.0
quietly summarize value if role == "MA_mwh2011"
scalar f487 = r(sum)
display "MA_mwh_2011 = " %20.6f f487
* f488 = MA_mwh_2012; expected 20313469.0
quietly summarize value if role == "MA_mwh2012"
scalar f488 = r(sum)
display "MA_mwh_2012 = " %20.6f f488
* f489 = MA_mwh_2013; expected 20727624.009999998
quietly summarize value if role == "MA_mwh2013"
scalar f489 = r(sum)
display "MA_mwh_2013 = " %20.6f f489
* f490 = MA_mwh_2014; expected 20071160.0
quietly summarize value if role == "MA_mwh2014"
scalar f490 = r(sum)
display "MA_mwh_2014 = " %20.6f f490
* f491 = MA_mwh_2015; expected 20175317.02
quietly summarize value if role == "MA_mwh2015"
scalar f491 = r(sum)
display "MA_mwh_2015 = " %20.6f f491
* f492 = MA_mwh_2016; expected 19692895.99
quietly summarize value if role == "MA_mwh2016"
scalar f492 = r(sum)
display "MA_mwh_2016 = " %20.6f f492
* f493 = MA_mwh_2017; expected 19337799.0
quietly summarize value if role == "MA_mwh2017"
scalar f493 = r(sum)
display "MA_mwh_2017 = " %20.6f f493
* f494 = MA_mwh_2018; expected 20284674.02
quietly summarize value if role == "MA_mwh2018"
scalar f494 = r(sum)
display "MA_mwh_2018 = " %20.6f f494
* f495 = MA_mwh_2019; expected 19314571.0
quietly summarize value if role == "MA_mwh2019"
scalar f495 = r(sum)
display "MA_mwh_2019 = " %20.6f f495
* f496 = MA_mwh_2020; expected 20345178.009999998
quietly summarize value if role == "MA_mwh2020"
scalar f496 = r(sum)
display "MA_mwh_2020 = " %20.6f f496
* f497 = MA_mwh_2021; expected 20305269.01
quietly summarize value if role == "MA_mwh2021"
scalar f497 = r(sum)
display "MA_mwh_2021 = " %20.6f f497
* f498 = MA_mwh_2022; expected 20006890.99
quietly summarize value if role == "MA_mwh2022"
scalar f498 = r(sum)
display "MA_mwh_2022 = " %20.6f f498
* f499 = MA_mwh_2023; expected 19365824.99
quietly summarize value if role == "MA_mwh2023"
scalar f499 = r(sum)
display "MA_mwh_2023 = " %20.6f f499
* f500 = MA_mwh_2024; expected 19992634.990000002
quietly summarize value if role == "MA_mwh2024"
scalar f500 = r(sum)
display "MA_mwh_2024 = " %20.6f f500
* f501 = MA_mwh_2025; expected 20861216.0
quietly summarize value if role == "MA_mwh2025"
scalar f501 = r(sum)
display "MA_mwh_2025 = " %20.6f f501
* f502 = MD_mwh_2001; expected 24294096.01
quietly summarize value if role == "MD_mwh2001"
scalar f502 = r(sum)
display "MD_mwh_2001 = " %20.6f f502
* f503 = MD_mwh_2002; expected 25489053.02
quietly summarize value if role == "MD_mwh2002"
scalar f503 = r(sum)
display "MD_mwh_2002 = " %20.6f f503
* f504 = MD_mwh_2003; expected 26671274.0
quietly summarize value if role == "MD_mwh2003"
scalar f504 = r(sum)
display "MD_mwh_2003 = " %20.6f f504
* f505 = MD_mwh_2004; expected 27951977.99
quietly summarize value if role == "MD_mwh2004"
scalar f505 = r(sum)
display "MD_mwh_2004 = " %20.6f f505
* f506 = MD_mwh_2005; expected 28439645.0
quietly summarize value if role == "MD_mwh2005"
scalar f506 = r(sum)
display "MD_mwh_2005 = " %20.6f f506
* f507 = MD_mwh_2006; expected 26905386.0
quietly summarize value if role == "MD_mwh2006"
scalar f507 = r(sum)
display "MD_mwh_2006 = " %20.6f f507
* f508 = MD_mwh_2007; expected 28194802.02
quietly summarize value if role == "MD_mwh2007"
scalar f508 = r(sum)
display "MD_mwh_2007 = " %20.6f f508
* f509 = MD_mwh_2008; expected 27144255.020000003
quietly summarize value if role == "MD_mwh2008"
scalar f509 = r(sum)
display "MD_mwh_2008 = " %20.6f f509
* f510 = MD_mwh_2009; expected 26944566.01
quietly summarize value if role == "MD_mwh2009"
scalar f510 = r(sum)
display "MD_mwh_2009 = " %20.6f f510
* f511 = MD_mwh_2010; expected 28934074.01
quietly summarize value if role == "MD_mwh2010"
scalar f511 = r(sum)
display "MD_mwh_2010 = " %20.6f f511
* f512 = MD_mwh_2011; expected 27295675.0
quietly summarize value if role == "MD_mwh2011"
scalar f512 = r(sum)
display "MD_mwh_2011 = " %20.6f f512
* f513 = MD_mwh_2012; expected 26678158.01
quietly summarize value if role == "MD_mwh2012"
scalar f513 = r(sum)
display "MD_mwh_2012 = " %20.6f f513
* f514 = MD_mwh_2013; expected 27448367.0
quietly summarize value if role == "MD_mwh2013"
scalar f514 = r(sum)
display "MD_mwh_2013 = " %20.6f f514
* f515 = MD_mwh_2014; expected 27487633.02
quietly summarize value if role == "MD_mwh2014"
scalar f515 = r(sum)
display "MD_mwh_2014 = " %20.6f f515
* f516 = MD_mwh_2015; expected 27403336.009999998
quietly summarize value if role == "MD_mwh2015"
scalar f516 = r(sum)
display "MD_mwh_2015 = " %20.6f f516
* f517 = MD_mwh_2016; expected 27316871.009999998
quietly summarize value if role == "MD_mwh2016"
scalar f517 = r(sum)
display "MD_mwh_2016 = " %20.6f f517
* f518 = MD_mwh_2017; expected 26084176.03
quietly summarize value if role == "MD_mwh2017"
scalar f518 = r(sum)
display "MD_mwh_2017 = " %20.6f f518
* f519 = MD_mwh_2018; expected 28138474.01
quietly summarize value if role == "MD_mwh2018"
scalar f519 = r(sum)
display "MD_mwh_2018 = " %20.6f f519
* f520 = MD_mwh_2019; expected 27533693.0
quietly summarize value if role == "MD_mwh2019"
scalar f520 = r(sum)
display "MD_mwh_2019 = " %20.6f f520
* f521 = MD_mwh_2020; expected 27306375.0
quietly summarize value if role == "MD_mwh2020"
scalar f521 = r(sum)
display "MD_mwh_2020 = " %20.6f f521
* f522 = MD_mwh_2021; expected 27964545.0
quietly summarize value if role == "MD_mwh2021"
scalar f522 = r(sum)
display "MD_mwh_2021 = " %20.6f f522
* f523 = MD_mwh_2022; expected 28065379.009999998
quietly summarize value if role == "MD_mwh2022"
scalar f523 = r(sum)
display "MD_mwh_2022 = " %20.6f f523
* f524 = MD_mwh_2023; expected 26107722.02
quietly summarize value if role == "MD_mwh2023"
scalar f524 = r(sum)
display "MD_mwh_2023 = " %20.6f f524
* f525 = MD_mwh_2024; expected 27327356.009999998
quietly summarize value if role == "MD_mwh2024"
scalar f525 = r(sum)
display "MD_mwh_2024 = " %20.6f f525
* f526 = MD_mwh_2025; expected 28008354.01
quietly summarize value if role == "MD_mwh2025"
scalar f526 = r(sum)
display "MD_mwh_2025 = " %20.6f f526
* f527 = ME_mwh_2001; expected 3902940.02
quietly summarize value if role == "ME_mwh2001"
scalar f527 = r(sum)
display "ME_mwh_2001 = " %20.6f f527
* f528 = ME_mwh_2002; expected 4043100.0
quietly summarize value if role == "ME_mwh2002"
scalar f528 = r(sum)
display "ME_mwh_2002 = " %20.6f f528
* f529 = ME_mwh_2003; expected 4218951.99
quietly summarize value if role == "ME_mwh2003"
scalar f529 = r(sum)
display "ME_mwh_2003 = " %20.6f f529
* f530 = ME_mwh_2004; expected 4331109.01
quietly summarize value if role == "ME_mwh2004"
scalar f530 = r(sum)
display "ME_mwh_2004 = " %20.6f f530
* f531 = ME_mwh_2005; expected 4503453.99
quietly summarize value if role == "ME_mwh2005"
scalar f531 = r(sum)
display "ME_mwh_2005 = " %20.6f f531
* f532 = ME_mwh_2006; expected 4351048.99
quietly summarize value if role == "ME_mwh2006"
scalar f532 = r(sum)
display "ME_mwh_2006 = " %20.6f f532
* f533 = ME_mwh_2007; expected 4413151.0
quietly summarize value if role == "ME_mwh2007"
scalar f533 = r(sum)
display "ME_mwh_2007 = " %20.6f f533
* f534 = ME_mwh_2008; expected 4351309.01
quietly summarize value if role == "ME_mwh2008"
scalar f534 = r(sum)
display "ME_mwh_2008 = " %20.6f f534
* f535 = ME_mwh_2009; expected 4360002.01
quietly summarize value if role == "ME_mwh2009"
scalar f535 = r(sum)
display "ME_mwh_2009 = " %20.6f f535
* f536 = ME_mwh_2010; expected 4371834.99
quietly summarize value if role == "ME_mwh2010"
scalar f536 = r(sum)
display "ME_mwh_2010 = " %20.6f f536
* f537 = ME_mwh_2011; expected 4381536.01
quietly summarize value if role == "ME_mwh2011"
scalar f537 = r(sum)
display "ME_mwh_2011 = " %20.6f f537
* f538 = ME_mwh_2012; expected 4480736.01
quietly summarize value if role == "ME_mwh2012"
scalar f538 = r(sum)
display "ME_mwh_2012 = " %20.6f f538
* f539 = ME_mwh_2013; expected 4662303.01
quietly summarize value if role == "ME_mwh2013"
scalar f539 = r(sum)
display "ME_mwh_2013 = " %20.6f f539
* f540 = ME_mwh_2014; expected 4660604.99
quietly summarize value if role == "ME_mwh2014"
scalar f540 = r(sum)
display "ME_mwh_2014 = " %20.6f f540
* f541 = ME_mwh_2015; expected 4662300.99
quietly summarize value if role == "ME_mwh2015"
scalar f541 = r(sum)
display "ME_mwh_2015 = " %20.6f f541
* f542 = ME_mwh_2016; expected 4585824.99
quietly summarize value if role == "ME_mwh2016"
scalar f542 = r(sum)
display "ME_mwh_2016 = " %20.6f f542
* f543 = ME_mwh_2017; expected 4638535.0
quietly summarize value if role == "ME_mwh2017"
scalar f543 = r(sum)
display "ME_mwh_2017 = " %20.6f f543
* f544 = ME_mwh_2018; expected 4872001.0
quietly summarize value if role == "ME_mwh2018"
scalar f544 = r(sum)
display "ME_mwh_2018 = " %20.6f f544
* f545 = ME_mwh_2019; expected 4793809.01
quietly summarize value if role == "ME_mwh2019"
scalar f545 = r(sum)
display "ME_mwh_2019 = " %20.6f f545
* f546 = ME_mwh_2020; expected 4905263.01
quietly summarize value if role == "ME_mwh2020"
scalar f546 = r(sum)
display "ME_mwh_2020 = " %20.6f f546
* f547 = ME_mwh_2021; expected 5062265.99
quietly summarize value if role == "ME_mwh2021"
scalar f547 = r(sum)
display "ME_mwh_2021 = " %20.6f f547
* f548 = ME_mwh_2022; expected 5090874.02
quietly summarize value if role == "ME_mwh2022"
scalar f548 = r(sum)
display "ME_mwh_2022 = " %20.6f f548
* f549 = ME_mwh_2023; expected 4918678.01
quietly summarize value if role == "ME_mwh2023"
scalar f549 = r(sum)
display "ME_mwh_2023 = " %20.6f f549
* f550 = ME_mwh_2024; expected 4901491.99
quietly summarize value if role == "ME_mwh2024"
scalar f550 = r(sum)
display "ME_mwh_2024 = " %20.6f f550
* f551 = ME_mwh_2025; expected 4793977.02
quietly summarize value if role == "ME_mwh2025"
scalar f551 = r(sum)
display "ME_mwh_2025 = " %20.6f f551
* f552 = MI_mwh_2001; expected 32304798.0
quietly summarize value if role == "MI_mwh2001"
scalar f552 = r(sum)
display "MI_mwh_2001 = " %20.6f f552
* f553 = MI_mwh_2002; expected 34336160.99
quietly summarize value if role == "MI_mwh2002"
scalar f553 = r(sum)
display "MI_mwh_2002 = " %20.6f f553
* f554 = MI_mwh_2003; expected 33669474.0
quietly summarize value if role == "MI_mwh2003"
scalar f554 = r(sum)
display "MI_mwh_2003 = " %20.6f f554
* f555 = MI_mwh_2004; expected 33103585.98
quietly summarize value if role == "MI_mwh2004"
scalar f555 = r(sum)
display "MI_mwh_2004 = " %20.6f f555
* f556 = MI_mwh_2005; expected 36094954.0
quietly summarize value if role == "MI_mwh2005"
scalar f556 = r(sum)
display "MI_mwh_2005 = " %20.6f f556
* f557 = MI_mwh_2006; expected 34622099.01
quietly summarize value if role == "MI_mwh2006"
scalar f557 = r(sum)
display "MI_mwh_2006 = " %20.6f f557
* f558 = MI_mwh_2007; expected 35366081.0
quietly summarize value if role == "MI_mwh2007"
scalar f558 = r(sum)
display "MI_mwh_2007 = " %20.6f f558
* f559 = MI_mwh_2008; expected 34297437.99
quietly summarize value if role == "MI_mwh2008"
scalar f559 = r(sum)
display "MI_mwh_2008 = " %20.6f f559
* f560 = MI_mwh_2009; expected 32854122.0
quietly summarize value if role == "MI_mwh2009"
scalar f560 = r(sum)
display "MI_mwh_2009 = " %20.6f f560
* f561 = MI_mwh_2010; expected 34680715.04
quietly summarize value if role == "MI_mwh2010"
scalar f561 = r(sum)
display "MI_mwh_2010 = " %20.6f f561
* f562 = MI_mwh_2011; expected 34811337.01
quietly summarize value if role == "MI_mwh2011"
scalar f562 = r(sum)
display "MI_mwh_2011 = " %20.6f f562
* f563 = MI_mwh_2012; expected 34461139.99
quietly summarize value if role == "MI_mwh2012"
scalar f563 = r(sum)
display "MI_mwh_2012 = " %20.6f f563
* f564 = MI_mwh_2013; expected 34013167.99
quietly summarize value if role == "MI_mwh2013"
scalar f564 = r(sum)
display "MI_mwh_2013 = " %20.6f f564
* f565 = MI_mwh_2014; expected 33514991.01
quietly summarize value if role == "MI_mwh2014"
scalar f565 = r(sum)
display "MI_mwh_2014 = " %20.6f f565
* f566 = MI_mwh_2015; expected 33357875.99
quietly summarize value if role == "MI_mwh2015"
scalar f566 = r(sum)
display "MI_mwh_2015 = " %20.6f f566
* f567 = MI_mwh_2016; expected 34543262.02
quietly summarize value if role == "MI_mwh2016"
scalar f567 = r(sum)
display "MI_mwh_2016 = " %20.6f f567
* f568 = MI_mwh_2017; expected 32977374.0
quietly summarize value if role == "MI_mwh2017"
scalar f568 = r(sum)
display "MI_mwh_2017 = " %20.6f f568
* f569 = MI_mwh_2018; expected 35131422.0
quietly summarize value if role == "MI_mwh2018"
scalar f569 = r(sum)
display "MI_mwh_2018 = " %20.6f f569
* f570 = MI_mwh_2019; expected 33495725.02
quietly summarize value if role == "MI_mwh2019"
scalar f570 = r(sum)
display "MI_mwh_2019 = " %20.6f f570
* f571 = MI_mwh_2020; expected 35862911.79
quietly summarize value if role == "MI_mwh2020"
scalar f571 = r(sum)
display "MI_mwh_2020 = " %20.6f f571
* f572 = MI_mwh_2021; expected 35868100.0
quietly summarize value if role == "MI_mwh2021"
scalar f572 = r(sum)
display "MI_mwh_2021 = " %20.6f f572
* f573 = MI_mwh_2022; expected 35034971.019999996
quietly summarize value if role == "MI_mwh2022"
scalar f573 = r(sum)
display "MI_mwh_2022 = " %20.6f f573
* f574 = MI_mwh_2023; expected 32533717.0
quietly summarize value if role == "MI_mwh2023"
scalar f574 = r(sum)
display "MI_mwh_2023 = " %20.6f f574
* f575 = MI_mwh_2024; expected 33504932.02
quietly summarize value if role == "MI_mwh2024"
scalar f575 = r(sum)
display "MI_mwh_2024 = " %20.6f f575
* f576 = MI_mwh_2025; expected 34574788.01
quietly summarize value if role == "MI_mwh2025"
scalar f576 = r(sum)
display "MI_mwh_2025 = " %20.6f f576
* f577 = MN_mwh_2001; expected 19399685.990000002
quietly summarize value if role == "MN_mwh2001"
scalar f577 = r(sum)
display "MN_mwh_2001 = " %20.6f f577
* f578 = MN_mwh_2002; expected 20450926.99
quietly summarize value if role == "MN_mwh2002"
scalar f578 = r(sum)
display "MN_mwh_2002 = " %20.6f f578
* f579 = MN_mwh_2003; expected 20637751.0
quietly summarize value if role == "MN_mwh2003"
scalar f579 = r(sum)
display "MN_mwh_2003 = " %20.6f f579
* f580 = MN_mwh_2004; expected 20507412.009999998
quietly summarize value if role == "MN_mwh2004"
scalar f580 = r(sum)
display "MN_mwh_2004 = " %20.6f f580
* f581 = MN_mwh_2005; expected 21743000.99
quietly summarize value if role == "MN_mwh2005"
scalar f581 = r(sum)
display "MN_mwh_2005 = " %20.6f f581
* f582 = MN_mwh_2006; expected 21909406.0
quietly summarize value if role == "MN_mwh2006"
scalar f582 = r(sum)
display "MN_mwh_2006 = " %20.6f f582
* f583 = MN_mwh_2007; expected 22645637.02
quietly summarize value if role == "MN_mwh2007"
scalar f583 = r(sum)
display "MN_mwh_2007 = " %20.6f f583
* f584 = MN_mwh_2008; expected 22357408.01
quietly summarize value if role == "MN_mwh2008"
scalar f584 = r(sum)
display "MN_mwh_2008 = " %20.6f f584
* f585 = MN_mwh_2009; expected 22033958.98
quietly summarize value if role == "MN_mwh2009"
scalar f585 = r(sum)
display "MN_mwh_2009 = " %20.6f f585
* f586 = MN_mwh_2010; expected 22464797.009999998
quietly summarize value if role == "MN_mwh2010"
scalar f586 = r(sum)
display "MN_mwh_2010 = " %20.6f f586
* f587 = MN_mwh_2011; expected 22523727.04
quietly summarize value if role == "MN_mwh2011"
scalar f587 = r(sum)
display "MN_mwh_2011 = " %20.6f f587
* f588 = MN_mwh_2012; expected 22059630.98
quietly summarize value if role == "MN_mwh2012"
scalar f588 = r(sum)
display "MN_mwh_2012 = " %20.6f f588
* f589 = MN_mwh_2013; expected 22849541.99
quietly summarize value if role == "MN_mwh2013"
scalar f589 = r(sum)
display "MN_mwh_2013 = " %20.6f f589
* f590 = MN_mwh_2014; expected 22791465.99
quietly summarize value if role == "MN_mwh2014"
scalar f590 = r(sum)
display "MN_mwh_2014 = " %20.6f f590
* f591 = MN_mwh_2015; expected 21713969.96
quietly summarize value if role == "MN_mwh2015"
scalar f591 = r(sum)
display "MN_mwh_2015 = " %20.6f f591
* f592 = MN_mwh_2016; expected 21803791.01
quietly summarize value if role == "MN_mwh2016"
scalar f592 = r(sum)
display "MN_mwh_2016 = " %20.6f f592
* f593 = MN_mwh_2017; expected 21573800.04
quietly summarize value if role == "MN_mwh2017"
scalar f593 = r(sum)
display "MN_mwh_2017 = " %20.6f f593
* f594 = MN_mwh_2018; expected 22837140.01
quietly summarize value if role == "MN_mwh2018"
scalar f594 = r(sum)
display "MN_mwh_2018 = " %20.6f f594
* f595 = MN_mwh_2019; expected 22288152.009999998
quietly summarize value if role == "MN_mwh2019"
scalar f595 = r(sum)
display "MN_mwh_2019 = " %20.6f f595
* f596 = MN_mwh_2020; expected 22935672.02
quietly summarize value if role == "MN_mwh2020"
scalar f596 = r(sum)
display "MN_mwh_2020 = " %20.6f f596
* f597 = MN_mwh_2021; expected 23246054.98
quietly summarize value if role == "MN_mwh2021"
scalar f597 = r(sum)
display "MN_mwh_2021 = " %20.6f f597
* f598 = MN_mwh_2022; expected 23418313.03
quietly summarize value if role == "MN_mwh2022"
scalar f598 = r(sum)
display "MN_mwh_2022 = " %20.6f f598
* f599 = MN_mwh_2023; expected 23023275.02
quietly summarize value if role == "MN_mwh2023"
scalar f599 = r(sum)
display "MN_mwh_2023 = " %20.6f f599
* f600 = MN_mwh_2024; expected 22062757.97
quietly summarize value if role == "MN_mwh2024"
scalar f600 = r(sum)
display "MN_mwh_2024 = " %20.6f f600
* f601 = MN_mwh_2025; expected 23246776.0
quietly summarize value if role == "MN_mwh2025"
scalar f601 = r(sum)
display "MN_mwh_2025 = " %20.6f f601
* f602 = MO_mwh_2001; expected 30168329.01
quietly summarize value if role == "MO_mwh2001"
scalar f602 = r(sum)
display "MO_mwh_2001 = " %20.6f f602
* f603 = MO_mwh_2002; expected 31684209.0
quietly summarize value if role == "MO_mwh2002"
scalar f603 = r(sum)
display "MO_mwh_2002 = " %20.6f f603
* f604 = MO_mwh_2003; expected 31421927.0
quietly summarize value if role == "MO_mwh2003"
scalar f604 = r(sum)
display "MO_mwh_2003 = " %20.6f f604
* f605 = MO_mwh_2004; expected 31350643.009999998
quietly summarize value if role == "MO_mwh2004"
scalar f605 = r(sum)
display "MO_mwh_2004 = " %20.6f f605
* f606 = MO_mwh_2005; expected 34411988.01
quietly summarize value if role == "MO_mwh2005"
scalar f606 = r(sum)
display "MO_mwh_2005 = " %20.6f f606
* f607 = MO_mwh_2006; expected 33880156.0
quietly summarize value if role == "MO_mwh2006"
scalar f607 = r(sum)
display "MO_mwh_2006 = " %20.6f f607
* f608 = MO_mwh_2007; expected 35872486.0
quietly summarize value if role == "MO_mwh2007"
scalar f608 = r(sum)
display "MO_mwh_2007 = " %20.6f f608
* f609 = MO_mwh_2008; expected 35389940.98
quietly summarize value if role == "MO_mwh2008"
scalar f609 = r(sum)
display "MO_mwh_2008 = " %20.6f f609
* f610 = MO_mwh_2009; expected 34220694.03
quietly summarize value if role == "MO_mwh2009"
scalar f610 = r(sum)
display "MO_mwh_2009 = " %20.6f f610
* f611 = MO_mwh_2010; expected 37302279.0
quietly summarize value if role == "MO_mwh2010"
scalar f611 = r(sum)
display "MO_mwh_2010 = " %20.6f f611
* f612 = MO_mwh_2011; expected 35941243.01
quietly summarize value if role == "MO_mwh2011"
scalar f612 = r(sum)
display "MO_mwh_2011 = " %20.6f f612
* f613 = MO_mwh_2012; expected 34336614.98
quietly summarize value if role == "MO_mwh2012"
scalar f613 = r(sum)
display "MO_mwh_2012 = " %20.6f f613
* f614 = MO_mwh_2013; expected 35318203.980000004
quietly summarize value if role == "MO_mwh2013"
scalar f614 = r(sum)
display "MO_mwh_2013 = " %20.6f f614
* f615 = MO_mwh_2014; expected 35792643.97
quietly summarize value if role == "MO_mwh2014"
scalar f615 = r(sum)
display "MO_mwh_2014 = " %20.6f f615
* f616 = MO_mwh_2015; expected 33911760.0
quietly summarize value if role == "MO_mwh2015"
scalar f616 = r(sum)
display "MO_mwh_2015 = " %20.6f f616
* f617 = MO_mwh_2016; expected 34354932.0
quietly summarize value if role == "MO_mwh2016"
scalar f617 = r(sum)
display "MO_mwh_2016 = " %20.6f f617
* f618 = MO_mwh_2017; expected 33051080.0
quietly summarize value if role == "MO_mwh2017"
scalar f618 = r(sum)
display "MO_mwh_2017 = " %20.6f f618
* f619 = MO_mwh_2018; expected 37463390.019999996
quietly summarize value if role == "MO_mwh2018"
scalar f619 = r(sum)
display "MO_mwh_2018 = " %20.6f f619
* f620 = MO_mwh_2019; expected 35691426.0
quietly summarize value if role == "MO_mwh2019"
scalar f620 = r(sum)
display "MO_mwh_2019 = " %20.6f f620
* f621 = MO_mwh_2020; expected 34950370.0
quietly summarize value if role == "MO_mwh2020"
scalar f621 = r(sum)
display "MO_mwh_2020 = " %20.6f f621
* f622 = MO_mwh_2021; expected 35668409.02
quietly summarize value if role == "MO_mwh2021"
scalar f622 = r(sum)
display "MO_mwh_2021 = " %20.6f f622
* f623 = MO_mwh_2022; expected 37244970.03
quietly summarize value if role == "MO_mwh2022"
scalar f623 = r(sum)
display "MO_mwh_2022 = " %20.6f f623
* f624 = MO_mwh_2023; expected 34964572.99
quietly summarize value if role == "MO_mwh2023"
scalar f624 = r(sum)
display "MO_mwh_2023 = " %20.6f f624
* f625 = MO_mwh_2024; expected 35226895.01
quietly summarize value if role == "MO_mwh2024"
scalar f625 = r(sum)
display "MO_mwh_2024 = " %20.6f f625
* f626 = MO_mwh_2025; expected 36770042.02
quietly summarize value if role == "MO_mwh2025"
scalar f626 = r(sum)
display "MO_mwh_2025 = " %20.6f f626
* f627 = MS_mwh_2001; expected 16855661.0
quietly summarize value if role == "MS_mwh2001"
scalar f627 = r(sum)
display "MS_mwh_2001 = " %20.6f f627
* f628 = MS_mwh_2002; expected 17843741.97
quietly summarize value if role == "MS_mwh2002"
scalar f628 = r(sum)
display "MS_mwh_2002 = " %20.6f f628
* f629 = MS_mwh_2003; expected 17669708.99
quietly summarize value if role == "MS_mwh2003"
scalar f629 = r(sum)
display "MS_mwh_2003 = " %20.6f f629
* f630 = MS_mwh_2004; expected 17580026.01
quietly summarize value if role == "MS_mwh2004"
scalar f630 = r(sum)
display "MS_mwh_2004 = " %20.6f f630
* f631 = MS_mwh_2005; expected 17953344.0
quietly summarize value if role == "MS_mwh2005"
scalar f631 = r(sum)
display "MS_mwh_2005 = " %20.6f f631
* f632 = MS_mwh_2006; expected 18276131.01
quietly summarize value if role == "MS_mwh2006"
scalar f632 = r(sum)
display "MS_mwh_2006 = " %20.6f f632
* f633 = MS_mwh_2007; expected 18565874.99
quietly summarize value if role == "MS_mwh2007"
scalar f633 = r(sum)
display "MS_mwh_2007 = " %20.6f f633
* f634 = MS_mwh_2008; expected 18293688.01
quietly summarize value if role == "MS_mwh2008"
scalar f634 = r(sum)
display "MS_mwh_2008 = " %20.6f f634
* f635 = MS_mwh_2009; expected 18095194.0
quietly summarize value if role == "MS_mwh2009"
scalar f635 = r(sum)
display "MS_mwh_2009 = " %20.6f f635
* f636 = MS_mwh_2010; expected 20174826.01
quietly summarize value if role == "MS_mwh2010"
scalar f636 = r(sum)
display "MS_mwh_2010 = " %20.6f f636
* f637 = MS_mwh_2011; expected 19336429.99
quietly summarize value if role == "MS_mwh2011"
scalar f637 = r(sum)
display "MS_mwh_2011 = " %20.6f f637
* f638 = MS_mwh_2012; expected 17992708.01
quietly summarize value if role == "MS_mwh2012"
scalar f638 = r(sum)
display "MS_mwh_2012 = " %20.6f f638
* f639 = MS_mwh_2013; expected 18462415.0
quietly summarize value if role == "MS_mwh2013"
scalar f639 = r(sum)
display "MS_mwh_2013 = " %20.6f f639
* f640 = MS_mwh_2014; expected 18922097.009999998
quietly summarize value if role == "MS_mwh2014"
scalar f640 = r(sum)
display "MS_mwh_2014 = " %20.6f f640
* f641 = MS_mwh_2015; expected 18561101.01
quietly summarize value if role == "MS_mwh2015"
scalar f641 = r(sum)
display "MS_mwh_2015 = " %20.6f f641
* f642 = MS_mwh_2016; expected 18458928.0
quietly summarize value if role == "MS_mwh2016"
scalar f642 = r(sum)
display "MS_mwh_2016 = " %20.6f f642
* f643 = MS_mwh_2017; expected 17444016.03
quietly summarize value if role == "MS_mwh2017"
scalar f643 = r(sum)
display "MS_mwh_2017 = " %20.6f f643
* f644 = MS_mwh_2018; expected 19310526.99
quietly summarize value if role == "MS_mwh2018"
scalar f644 = r(sum)
display "MS_mwh_2018 = " %20.6f f644
* f645 = MS_mwh_2019; expected 18717858.04
quietly summarize value if role == "MS_mwh2019"
scalar f645 = r(sum)
display "MS_mwh_2019 = " %20.6f f645
* f646 = MS_mwh_2020; expected 17994833.01
quietly summarize value if role == "MS_mwh2020"
scalar f646 = r(sum)
display "MS_mwh_2020 = " %20.6f f646
* f647 = MS_mwh_2021; expected 18569935.990000002
quietly summarize value if role == "MS_mwh2021"
scalar f647 = r(sum)
display "MS_mwh_2021 = " %20.6f f647
* f648 = MS_mwh_2022; expected 18917877.02
quietly summarize value if role == "MS_mwh2022"
scalar f648 = r(sum)
display "MS_mwh_2022 = " %20.6f f648
* f649 = MS_mwh_2023; expected 18544190.02
quietly summarize value if role == "MS_mwh2023"
scalar f649 = r(sum)
display "MS_mwh_2023 = " %20.6f f649
* f650 = MS_mwh_2024; expected 18593200.990000002
quietly summarize value if role == "MS_mwh2024"
scalar f650 = r(sum)
display "MS_mwh_2024 = " %20.6f f650
* f651 = MS_mwh_2025; expected 19147827.009999998
quietly summarize value if role == "MS_mwh2025"
scalar f651 = r(sum)
display "MS_mwh_2025 = " %20.6f f651
* f652 = MT_mwh_2001; expected 3886224.01
quietly summarize value if role == "MT_mwh2001"
scalar f652 = r(sum)
display "MT_mwh_2001 = " %20.6f f652
* f653 = MT_mwh_2002; expected 4030663.9899999998
quietly summarize value if role == "MT_mwh2002"
scalar f653 = r(sum)
display "MT_mwh_2002 = " %20.6f f653
* f654 = MT_mwh_2003; expected 4120149.99
quietly summarize value if role == "MT_mwh2003"
scalar f654 = r(sum)
display "MT_mwh_2003 = " %20.6f f654
* f655 = MT_mwh_2004; expected 4052761.0
quietly summarize value if role == "MT_mwh2004"
scalar f655 = r(sum)
display "MT_mwh_2004 = " %20.6f f655
* f656 = MT_mwh_2005; expected 4221448.0
quietly summarize value if role == "MT_mwh2005"
scalar f656 = r(sum)
display "MT_mwh_2005 = " %20.6f f656
* f657 = MT_mwh_2006; expected 4393973.01
quietly summarize value if role == "MT_mwh2006"
scalar f657 = r(sum)
display "MT_mwh_2006 = " %20.6f f657
* f658 = MT_mwh_2007; expected 4541543.99
quietly summarize value if role == "MT_mwh2007"
scalar f658 = r(sum)
display "MT_mwh_2007 = " %20.6f f658
* f659 = MT_mwh_2008; expected 4669467.0
quietly summarize value if role == "MT_mwh2008"
scalar f659 = r(sum)
display "MT_mwh_2008 = " %20.6f f659
* f660 = MT_mwh_2009; expected 4790401.01
quietly summarize value if role == "MT_mwh2009"
scalar f660 = r(sum)
display "MT_mwh_2009 = " %20.6f f660
* f661 = MT_mwh_2010; expected 4742794.01
quietly summarize value if role == "MT_mwh2010"
scalar f661 = r(sum)
display "MT_mwh_2010 = " %20.6f f661
* f662 = MT_mwh_2011; expected 4913110.0200000005
quietly summarize value if role == "MT_mwh2011"
scalar f662 = r(sum)
display "MT_mwh_2011 = " %20.6f f662
* f663 = MT_mwh_2012; expected 4778365.03
quietly summarize value if role == "MT_mwh2012"
scalar f663 = r(sum)
display "MT_mwh_2012 = " %20.6f f663
* f664 = MT_mwh_2013; expected 4926471.01
quietly summarize value if role == "MT_mwh2013"
scalar f664 = r(sum)
display "MT_mwh_2013 = " %20.6f f664
* f665 = MT_mwh_2014; expected 4969243.01
quietly summarize value if role == "MT_mwh2014"
scalar f665 = r(sum)
display "MT_mwh_2014 = " %20.6f f665
* f666 = MT_mwh_2015; expected 4825213.02
quietly summarize value if role == "MT_mwh2015"
scalar f666 = r(sum)
display "MT_mwh_2015 = " %20.6f f666
* f667 = MT_mwh_2016; expected 4852547.01
quietly summarize value if role == "MT_mwh2016"
scalar f667 = r(sum)
display "MT_mwh_2016 = " %20.6f f667
* f668 = MT_mwh_2017; expected 5224588.0200000005
quietly summarize value if role == "MT_mwh2017"
scalar f668 = r(sum)
display "MT_mwh_2017 = " %20.6f f668
* f669 = MT_mwh_2018; expected 5197686.01
quietly summarize value if role == "MT_mwh2018"
scalar f669 = r(sum)
display "MT_mwh_2018 = " %20.6f f669
* f670 = MT_mwh_2019; expected 5308102.99
quietly summarize value if role == "MT_mwh2019"
scalar f670 = r(sum)
display "MT_mwh_2019 = " %20.6f f670
* f671 = MT_mwh_2020; expected 5379965.01
quietly summarize value if role == "MT_mwh2020"
scalar f671 = r(sum)
display "MT_mwh_2020 = " %20.6f f671
* f672 = MT_mwh_2021; expected 5559446.01
quietly summarize value if role == "MT_mwh2021"
scalar f672 = r(sum)
display "MT_mwh_2021 = " %20.6f f672
* f673 = MT_mwh_2022; expected 5894499.0
quietly summarize value if role == "MT_mwh2022"
scalar f673 = r(sum)
display "MT_mwh_2022 = " %20.6f f673
* f674 = MT_mwh_2023; expected 5755522.01
quietly summarize value if role == "MT_mwh2023"
scalar f674 = r(sum)
display "MT_mwh_2023 = " %20.6f f674
* f675 = MT_mwh_2024; expected 5700240.99
quietly summarize value if role == "MT_mwh2024"
scalar f675 = r(sum)
display "MT_mwh_2024 = " %20.6f f675
* f676 = MT_mwh_2025; expected 5790124.99
quietly summarize value if role == "MT_mwh2025"
scalar f676 = r(sum)
display "MT_mwh_2025 = " %20.6f f676
* f677 = NC_mwh_2001; expected 46200716.01
quietly summarize value if role == "NC_mwh2001"
scalar f677 = r(sum)
display "NC_mwh_2001 = " %20.6f f677
* f678 = NC_mwh_2002; expected 49854417.01
quietly summarize value if role == "NC_mwh2002"
scalar f678 = r(sum)
display "NC_mwh_2002 = " %20.6f f678
* f679 = NC_mwh_2003; expected 49348767.0
quietly summarize value if role == "NC_mwh2003"
scalar f679 = r(sum)
display "NC_mwh_2003 = " %20.6f f679
* f680 = NC_mwh_2004; expected 51717380.0
quietly summarize value if role == "NC_mwh2004"
scalar f680 = r(sum)
display "NC_mwh_2004 = " %20.6f f680
* f681 = NC_mwh_2005; expected 54072734.0
quietly summarize value if role == "NC_mwh2005"
scalar f681 = r(sum)
display "NC_mwh_2005 = " %20.6f f681
* f682 = NC_mwh_2006; expected 52851295.99
quietly summarize value if role == "NC_mwh2006"
scalar f682 = r(sum)
display "NC_mwh_2006 = " %20.6f f682
* f683 = NC_mwh_2007; expected 56095471.01
quietly summarize value if role == "NC_mwh2007"
scalar f683 = r(sum)
display "NC_mwh_2007 = " %20.6f f683
* f684 = NC_mwh_2008; expected 55751201.01
quietly summarize value if role == "NC_mwh2008"
scalar f684 = r(sum)
display "NC_mwh_2008 = " %20.6f f684
* f685 = NC_mwh_2009; expected 56311126.01
quietly summarize value if role == "NC_mwh2009"
scalar f685 = r(sum)
display "NC_mwh_2009 = " %20.6f f685
* f686 = NC_mwh_2010; expected 62160107.02
quietly summarize value if role == "NC_mwh2010"
scalar f686 = r(sum)
display "NC_mwh_2010 = " %20.6f f686
* f687 = NC_mwh_2011; expected 58055878.03
quietly summarize value if role == "NC_mwh2011"
scalar f687 = r(sum)
display "NC_mwh_2011 = " %20.6f f687
* f688 = NC_mwh_2012; expected 54671520.98
quietly summarize value if role == "NC_mwh2012"
scalar f688 = r(sum)
display "NC_mwh_2012 = " %20.6f f688
* f689 = NC_mwh_2013; expected 56251297.0
quietly summarize value if role == "NC_mwh2013"
scalar f689 = r(sum)
display "NC_mwh_2013 = " %20.6f f689
* f690 = NC_mwh_2014; expected 58649993.98
quietly summarize value if role == "NC_mwh2014"
scalar f690 = r(sum)
display "NC_mwh_2014 = " %20.6f f690
* f691 = NC_mwh_2015; expected 57901556.99
quietly summarize value if role == "NC_mwh2015"
scalar f691 = r(sum)
display "NC_mwh_2015 = " %20.6f f691
* f692 = NC_mwh_2016; expected 58456809.0
quietly summarize value if role == "NC_mwh2016"
scalar f692 = r(sum)
display "NC_mwh_2016 = " %20.6f f692
* f693 = NC_mwh_2017; expected 56133960.01
quietly summarize value if role == "NC_mwh2017"
scalar f693 = r(sum)
display "NC_mwh_2017 = " %20.6f f693
* f694 = NC_mwh_2018; expected 61622454.010000005
quietly summarize value if role == "NC_mwh2018"
scalar f694 = r(sum)
display "NC_mwh_2018 = " %20.6f f694
* f695 = NC_mwh_2019; expected 59852793.0
quietly summarize value if role == "NC_mwh2019"
scalar f695 = r(sum)
display "NC_mwh_2019 = " %20.6f f695
* f696 = NC_mwh_2020; expected 58641572.01
quietly summarize value if role == "NC_mwh2020"
scalar f696 = r(sum)
display "NC_mwh_2020 = " %20.6f f696
* f697 = NC_mwh_2021; expected 60914684.0
quietly summarize value if role == "NC_mwh2021"
scalar f697 = r(sum)
display "NC_mwh_2021 = " %20.6f f697
* f698 = NC_mwh_2022; expected 62443953.01
quietly summarize value if role == "NC_mwh2022"
scalar f698 = r(sum)
display "NC_mwh_2022 = " %20.6f f698
* f699 = NC_mwh_2023; expected 58737519.97
quietly summarize value if role == "NC_mwh2023"
scalar f699 = r(sum)
display "NC_mwh_2023 = " %20.6f f699
* f700 = NC_mwh_2024; expected 61744941.980000004
quietly summarize value if role == "NC_mwh2024"
scalar f700 = r(sum)
display "NC_mwh_2024 = " %20.6f f700
* f701 = NC_mwh_2025; expected 64684660.03
quietly summarize value if role == "NC_mwh2025"
scalar f701 = r(sum)
display "NC_mwh_2025 = " %20.6f f701
* f702 = ND_mwh_2001; expected 3479808.99
quietly summarize value if role == "ND_mwh2001"
scalar f702 = r(sum)
display "ND_mwh_2001 = " %20.6f f702
* f703 = ND_mwh_2002; expected 3663885.0
quietly summarize value if role == "ND_mwh2002"
scalar f703 = r(sum)
display "ND_mwh_2002 = " %20.6f f703
* f704 = ND_mwh_2003; expected 3707436.0
quietly summarize value if role == "ND_mwh2003"
scalar f704 = r(sum)
display "ND_mwh_2003 = " %20.6f f704
* f705 = ND_mwh_2004; expected 3662780.9899999998
quietly summarize value if role == "ND_mwh2004"
scalar f705 = r(sum)
display "ND_mwh_2004 = " %20.6f f705
* f706 = ND_mwh_2005; expected 3796009.01
quietly summarize value if role == "ND_mwh2005"
scalar f706 = r(sum)
display "ND_mwh_2005 = " %20.6f f706
* f707 = ND_mwh_2006; expected 3853040.02
quietly summarize value if role == "ND_mwh2006"
scalar f707 = r(sum)
display "ND_mwh_2006 = " %20.6f f707
* f708 = ND_mwh_2007; expected 4067284.0
quietly summarize value if role == "ND_mwh2007"
scalar f708 = r(sum)
display "ND_mwh_2007 = " %20.6f f708
* f709 = ND_mwh_2008; expected 4259071.99
quietly summarize value if role == "ND_mwh2008"
scalar f709 = r(sum)
display "ND_mwh_2008 = " %20.6f f709
* f710 = ND_mwh_2009; expected 4449219.99
quietly summarize value if role == "ND_mwh2009"
scalar f710 = r(sum)
display "ND_mwh_2009 = " %20.6f f710
* f711 = ND_mwh_2010; expected 4392596.01
quietly summarize value if role == "ND_mwh2010"
scalar f711 = r(sum)
display "ND_mwh_2010 = " %20.6f f711
* f712 = ND_mwh_2011; expected 4552228.01
quietly summarize value if role == "ND_mwh2011"
scalar f712 = r(sum)
display "ND_mwh_2011 = " %20.6f f712
* f713 = ND_mwh_2012; expected 4484758.01
quietly summarize value if role == "ND_mwh2012"
scalar f713 = r(sum)
display "ND_mwh_2012 = " %20.6f f713
* f714 = ND_mwh_2013; expected 5038846.02
quietly summarize value if role == "ND_mwh2013"
scalar f714 = r(sum)
display "ND_mwh_2013 = " %20.6f f714
* f715 = ND_mwh_2014; expected 5357514.03
quietly summarize value if role == "ND_mwh2014"
scalar f715 = r(sum)
display "ND_mwh_2014 = " %20.6f f715
* f716 = ND_mwh_2015; expected 4862542.0
quietly summarize value if role == "ND_mwh2015"
scalar f716 = r(sum)
display "ND_mwh_2015 = " %20.6f f716
* f717 = ND_mwh_2016; expected 4741298.0
quietly summarize value if role == "ND_mwh2016"
scalar f717 = r(sum)
display "ND_mwh_2016 = " %20.6f f717
* f718 = ND_mwh_2017; expected 4848304.99
quietly summarize value if role == "ND_mwh2017"
scalar f718 = r(sum)
display "ND_mwh_2017 = " %20.6f f718
* f719 = ND_mwh_2018; expected 5133171.01
quietly summarize value if role == "ND_mwh2018"
scalar f719 = r(sum)
display "ND_mwh_2018 = " %20.6f f719
* f720 = ND_mwh_2019; expected 5125431.01
quietly summarize value if role == "ND_mwh2019"
scalar f720 = r(sum)
display "ND_mwh_2019 = " %20.6f f720
* f721 = ND_mwh_2020; expected 5046550.98
quietly summarize value if role == "ND_mwh2020"
scalar f721 = r(sum)
display "ND_mwh_2020 = " %20.6f f721
* f722 = ND_mwh_2021; expected 4888401.0
quietly summarize value if role == "ND_mwh2021"
scalar f722 = r(sum)
display "ND_mwh_2021 = " %20.6f f722
* f723 = ND_mwh_2022; expected 5271904.0
quietly summarize value if role == "ND_mwh2022"
scalar f723 = r(sum)
display "ND_mwh_2022 = " %20.6f f723
* f724 = ND_mwh_2023; expected 5067156.0
quietly summarize value if role == "ND_mwh2023"
scalar f724 = r(sum)
display "ND_mwh_2023 = " %20.6f f724
* f725 = ND_mwh_2024; expected 4910755.03
quietly summarize value if role == "ND_mwh2024"
scalar f725 = r(sum)
display "ND_mwh_2024 = " %20.6f f725
* f726 = ND_mwh_2025; expected 5137259.02
quietly summarize value if role == "ND_mwh2025"
scalar f726 = r(sum)
display "ND_mwh_2025 = " %20.6f f726
* f727 = NE_mwh_2001; expected 8638207.99
quietly summarize value if role == "NE_mwh2001"
scalar f727 = r(sum)
display "NE_mwh_2001 = " %20.6f f727
* f728 = NE_mwh_2002; expected 8956037.01
quietly summarize value if role == "NE_mwh2002"
scalar f728 = r(sum)
display "NE_mwh_2002 = " %20.6f f728
* f729 = NE_mwh_2003; expected 8852219.0
quietly summarize value if role == "NE_mwh2003"
scalar f729 = r(sum)
display "NE_mwh_2003 = " %20.6f f729
* f730 = NE_mwh_2004; expected 8756735.02
quietly summarize value if role == "NE_mwh2004"
scalar f730 = r(sum)
display "NE_mwh_2004 = " %20.6f f730
* f731 = NE_mwh_2005; expected 9309209.01
quietly summarize value if role == "NE_mwh2005"
scalar f731 = r(sum)
display "NE_mwh_2005 = " %20.6f f731
* f732 = NE_mwh_2006; expected 9293507.0
quietly summarize value if role == "NE_mwh2006"
scalar f732 = r(sum)
display "NE_mwh_2006 = " %20.6f f732
* f733 = NE_mwh_2007; expected 9747547.01
quietly summarize value if role == "NE_mwh2007"
scalar f733 = r(sum)
display "NE_mwh_2007 = " %20.6f f733
* f734 = NE_mwh_2008; expected 9755626.04
quietly summarize value if role == "NE_mwh2008"
scalar f734 = r(sum)
display "NE_mwh_2008 = " %20.6f f734
* f735 = NE_mwh_2009; expected 9626939.0
quietly summarize value if role == "NE_mwh2009"
scalar f735 = r(sum)
display "NE_mwh_2009 = " %20.6f f735
* f736 = NE_mwh_2010; expected 10106673.0
quietly summarize value if role == "NE_mwh2010"
scalar f736 = r(sum)
display "NE_mwh_2010 = " %20.6f f736
* f737 = NE_mwh_2011; expected 9946973.02
quietly summarize value if role == "NE_mwh2011"
scalar f737 = r(sum)
display "NE_mwh_2011 = " %20.6f f737
* f738 = NE_mwh_2012; expected 9680143.0
quietly summarize value if role == "NE_mwh2012"
scalar f738 = r(sum)
display "NE_mwh_2012 = " %20.6f f738
* f739 = NE_mwh_2013; expected 10062159.01
quietly summarize value if role == "NE_mwh2013"
scalar f739 = r(sum)
display "NE_mwh_2013 = " %20.6f f739
* f740 = NE_mwh_2014; expected 10028238.01
quietly summarize value if role == "NE_mwh2014"
scalar f740 = r(sum)
display "NE_mwh_2014 = " %20.6f f740
* f741 = NE_mwh_2015; expected 9532131.94
quietly summarize value if role == "NE_mwh2015"
scalar f741 = r(sum)
display "NE_mwh_2015 = " %20.6f f741
* f742 = NE_mwh_2016; expected 9738351.01
quietly summarize value if role == "NE_mwh2016"
scalar f742 = r(sum)
display "NE_mwh_2016 = " %20.6f f742
* f743 = NE_mwh_2017; expected 9667990.01
quietly summarize value if role == "NE_mwh2017"
scalar f743 = r(sum)
display "NE_mwh_2017 = " %20.6f f743
* f744 = NE_mwh_2018; expected 10412008.01
quietly summarize value if role == "NE_mwh2018"
scalar f744 = r(sum)
display "NE_mwh_2018 = " %20.6f f744
* f745 = NE_mwh_2019; expected 10307904.99
quietly summarize value if role == "NE_mwh2019"
scalar f745 = r(sum)
display "NE_mwh_2019 = " %20.6f f745
* f746 = NE_mwh_2020; expected 10514944.01
quietly summarize value if role == "NE_mwh2020"
scalar f746 = r(sum)
display "NE_mwh_2020 = " %20.6f f746
* f747 = NE_mwh_2021; expected 10492369.02
quietly summarize value if role == "NE_mwh2021"
scalar f747 = r(sum)
display "NE_mwh_2021 = " %20.6f f747
* f748 = NE_mwh_2022; expected 10983649.02
quietly summarize value if role == "NE_mwh2022"
scalar f748 = r(sum)
display "NE_mwh_2022 = " %20.6f f748
* f749 = NE_mwh_2023; expected 10670550.01
quietly summarize value if role == "NE_mwh2023"
scalar f749 = r(sum)
display "NE_mwh_2023 = " %20.6f f749
* f750 = NE_mwh_2024; expected 10391014.01
quietly summarize value if role == "NE_mwh2024"
scalar f750 = r(sum)
display "NE_mwh_2024 = " %20.6f f750
* f751 = NE_mwh_2025; expected 10687424.02
quietly summarize value if role == "NE_mwh2025"
scalar f751 = r(sum)
display "NE_mwh_2025 = " %20.6f f751
* f752 = NH_mwh_2001; expected 3789290.0
quietly summarize value if role == "NH_mwh2001"
scalar f752 = r(sum)
display "NH_mwh_2001 = " %20.6f f752
* f753 = NH_mwh_2002; expected 4002520.01
quietly summarize value if role == "NH_mwh2002"
scalar f753 = r(sum)
display "NH_mwh_2002 = " %20.6f f753
* f754 = NH_mwh_2003; expected 4251834.01
quietly summarize value if role == "NH_mwh2003"
scalar f754 = r(sum)
display "NH_mwh_2003 = " %20.6f f754
* f755 = NH_mwh_2004; expected 4281737.98
quietly summarize value if role == "NH_mwh2004"
scalar f755 = r(sum)
display "NH_mwh_2004 = " %20.6f f755
* f756 = NH_mwh_2005; expected 4495375.99
quietly summarize value if role == "NH_mwh2005"
scalar f756 = r(sum)
display "NH_mwh_2005 = " %20.6f f756
* f757 = NH_mwh_2006; expected 4400596.99
quietly summarize value if role == "NH_mwh2006"
scalar f757 = r(sum)
display "NH_mwh_2006 = " %20.6f f757
* f758 = NH_mwh_2007; expected 4492870.0
quietly summarize value if role == "NH_mwh2007"
scalar f758 = r(sum)
display "NH_mwh_2007 = " %20.6f f758
* f759 = NH_mwh_2008; expected 4393951.02
quietly summarize value if role == "NH_mwh2008"
scalar f759 = r(sum)
display "NH_mwh_2008 = " %20.6f f759
* f760 = NH_mwh_2009; expected 4421521.99
quietly summarize value if role == "NH_mwh2009"
scalar f760 = r(sum)
display "NH_mwh_2009 = " %20.6f f760
* f761 = NH_mwh_2010; expected 4485468.99
quietly summarize value if role == "NH_mwh2010"
scalar f761 = r(sum)
display "NH_mwh_2010 = " %20.6f f761
* f762 = NH_mwh_2011; expected 4454088.01
quietly summarize value if role == "NH_mwh2011"
scalar f762 = r(sum)
display "NH_mwh_2011 = " %20.6f f762
* f763 = NH_mwh_2012; expected 4439208.02
quietly summarize value if role == "NH_mwh2012"
scalar f763 = r(sum)
display "NH_mwh_2012 = " %20.6f f763
* f764 = NH_mwh_2013; expected 4553871.01
quietly summarize value if role == "NH_mwh2013"
scalar f764 = r(sum)
display "NH_mwh_2013 = " %20.6f f764
* f765 = NH_mwh_2014; expected 4510486.99
quietly summarize value if role == "NH_mwh2014"
scalar f765 = r(sum)
display "NH_mwh_2014 = " %20.6f f765
* f766 = NH_mwh_2015; expected 4526948.0
quietly summarize value if role == "NH_mwh2015"
scalar f766 = r(sum)
display "NH_mwh_2015 = " %20.6f f766
* f767 = NH_mwh_2016; expected 4438407.03
quietly summarize value if role == "NH_mwh2016"
scalar f767 = r(sum)
display "NH_mwh_2016 = " %20.6f f767
* f768 = NH_mwh_2017; expected 4441497.02
quietly summarize value if role == "NH_mwh2017"
scalar f768 = r(sum)
display "NH_mwh_2017 = " %20.6f f768
* f769 = NH_mwh_2018; expected 4641012.99
quietly summarize value if role == "NH_mwh2018"
scalar f769 = r(sum)
display "NH_mwh_2018 = " %20.6f f769
* f770 = NH_mwh_2019; expected 4506830.02
quietly summarize value if role == "NH_mwh2019"
scalar f770 = r(sum)
display "NH_mwh_2019 = " %20.6f f770
* f771 = NH_mwh_2020; expected 4790374.01
quietly summarize value if role == "NH_mwh2020"
scalar f771 = r(sum)
display "NH_mwh_2020 = " %20.6f f771
* f772 = NH_mwh_2021; expected 4831911.02
quietly summarize value if role == "NH_mwh2021"
scalar f772 = r(sum)
display "NH_mwh_2021 = " %20.6f f772
* f773 = NH_mwh_2022; expected 4808322.01
quietly summarize value if role == "NH_mwh2022"
scalar f773 = r(sum)
display "NH_mwh_2022 = " %20.6f f773
* f774 = NH_mwh_2023; expected 4654977.99
quietly summarize value if role == "NH_mwh2023"
scalar f774 = r(sum)
display "NH_mwh_2023 = " %20.6f f774
* f775 = NH_mwh_2024; expected 4847442.99
quietly summarize value if role == "NH_mwh2024"
scalar f775 = r(sum)
display "NH_mwh_2024 = " %20.6f f775
* f776 = NH_mwh_2025; expected 5053198.02
quietly summarize value if role == "NH_mwh2025"
scalar f776 = r(sum)
display "NH_mwh_2025 = " %20.6f f776
* f777 = NJ_mwh_2001; expected 25491423.0
quietly summarize value if role == "NJ_mwh2001"
scalar f777 = r(sum)
display "NJ_mwh_2001 = " %20.6f f777
* f778 = NJ_mwh_2002; expected 27171374.01
quietly summarize value if role == "NJ_mwh2002"
scalar f778 = r(sum)
display "NJ_mwh_2002 = " %20.6f f778
* f779 = NJ_mwh_2003; expected 27367126.01
quietly summarize value if role == "NJ_mwh2003"
scalar f779 = r(sum)
display "NJ_mwh_2003 = " %20.6f f779
* f780 = NJ_mwh_2004; expected 28020125.0
quietly summarize value if role == "NJ_mwh2004"
scalar f780 = r(sum)
display "NJ_mwh_2004 = " %20.6f f780
* f781 = NJ_mwh_2005; expected 29973443.02
quietly summarize value if role == "NJ_mwh2005"
scalar f781 = r(sum)
display "NJ_mwh_2005 = " %20.6f f781
* f782 = NJ_mwh_2006; expected 28621555.990000002
quietly summarize value if role == "NJ_mwh2006"
scalar f782 = r(sum)
display "NJ_mwh_2006 = " %20.6f f782
* f783 = NJ_mwh_2007; expected 29751646.990000002
quietly summarize value if role == "NJ_mwh2007"
scalar f783 = r(sum)
display "NJ_mwh_2007 = " %20.6f f783
* f784 = NJ_mwh_2008; expected 29111023.0
quietly summarize value if role == "NJ_mwh2008"
scalar f784 = r(sum)
display "NJ_mwh_2008 = " %20.6f f784
* f785 = NJ_mwh_2009; expected 27832943.990000002
quietly summarize value if role == "NJ_mwh2009"
scalar f785 = r(sum)
display "NJ_mwh_2009 = " %20.6f f785
* f786 = NJ_mwh_2010; expected 30307268.03
quietly summarize value if role == "NJ_mwh2010"
scalar f786 = r(sum)
display "NJ_mwh_2010 = " %20.6f f786
* f787 = NJ_mwh_2011; expected 29398870.03
quietly summarize value if role == "NJ_mwh2011"
scalar f787 = r(sum)
display "NJ_mwh_2011 = " %20.6f f787
* f788 = NJ_mwh_2012; expected 28662957.99
quietly summarize value if role == "NJ_mwh2012"
scalar f788 = r(sum)
display "NJ_mwh_2012 = " %20.6f f788
* f789 = NJ_mwh_2013; expected 28544638.01
quietly summarize value if role == "NJ_mwh2013"
scalar f789 = r(sum)
display "NJ_mwh_2013 = " %20.6f f789
* f790 = NJ_mwh_2014; expected 27892582.0
quietly summarize value if role == "NJ_mwh2014"
scalar f790 = r(sum)
display "NJ_mwh_2014 = " %20.6f f790
* f791 = NJ_mwh_2015; expected 29142283.0
quietly summarize value if role == "NJ_mwh2015"
scalar f791 = r(sum)
display "NJ_mwh_2015 = " %20.6f f791
* f792 = NJ_mwh_2016; expected 29090725.99
quietly summarize value if role == "NJ_mwh2016"
scalar f792 = r(sum)
display "NJ_mwh_2016 = " %20.6f f792
* f793 = NJ_mwh_2017; expected 27761879.0
quietly summarize value if role == "NJ_mwh2017"
scalar f793 = r(sum)
display "NJ_mwh_2017 = " %20.6f f793
* f794 = NJ_mwh_2018; expected 29530688.98
quietly summarize value if role == "NJ_mwh2018"
scalar f794 = r(sum)
display "NJ_mwh_2018 = " %20.6f f794
* f795 = NJ_mwh_2019; expected 28612554.99
quietly summarize value if role == "NJ_mwh2019"
scalar f795 = r(sum)
display "NJ_mwh_2019 = " %20.6f f795
* f796 = NJ_mwh_2020; expected 29676857.0
quietly summarize value if role == "NJ_mwh2020"
scalar f796 = r(sum)
display "NJ_mwh_2020 = " %20.6f f796
* f797 = NJ_mwh_2021; expected 30090371.0
quietly summarize value if role == "NJ_mwh2021"
scalar f797 = r(sum)
display "NJ_mwh_2021 = " %20.6f f797
* f798 = NJ_mwh_2022; expected 30062191.990000002
quietly summarize value if role == "NJ_mwh2022"
scalar f798 = r(sum)
display "NJ_mwh_2022 = " %20.6f f798
* f799 = NJ_mwh_2023; expected 28414871.0
quietly summarize value if role == "NJ_mwh2023"
scalar f799 = r(sum)
display "NJ_mwh_2023 = " %20.6f f799
* f800 = NJ_mwh_2024; expected 29692962.02
quietly summarize value if role == "NJ_mwh2024"
scalar f800 = r(sum)
display "NJ_mwh_2024 = " %20.6f f800
* f801 = NJ_mwh_2025; expected 30403688.0
quietly summarize value if role == "NJ_mwh2025"
scalar f801 = r(sum)
display "NJ_mwh_2025 = " %20.6f f801
* f802 = NM_mwh_2001; expected 4999477.01
quietly summarize value if role == "NM_mwh2001"
scalar f802 = r(sum)
display "NM_mwh_2001 = " %20.6f f802
* f803 = NM_mwh_2002; expected 5238134.01
quietly summarize value if role == "NM_mwh2002"
scalar f803 = r(sum)
display "NM_mwh_2002 = " %20.6f f803
* f804 = NM_mwh_2003; expected 5418037.99
quietly summarize value if role == "NM_mwh2003"
scalar f804 = r(sum)
display "NM_mwh_2003 = " %20.6f f804
* f805 = NM_mwh_2004; expected 5634820.99
quietly summarize value if role == "NM_mwh2004"
scalar f805 = r(sum)
display "NM_mwh_2004 = " %20.6f f805
* f806 = NM_mwh_2005; expected 5864834.0
quietly summarize value if role == "NM_mwh2005"
scalar f806 = r(sum)
display "NM_mwh_2005 = " %20.6f f806
* f807 = NM_mwh_2006; expected 6009426.9799999995
quietly summarize value if role == "NM_mwh2006"
scalar f807 = r(sum)
display "NM_mwh_2006 = " %20.6f f807
* f808 = NM_mwh_2007; expected 6387363.0
quietly summarize value if role == "NM_mwh2007"
scalar f808 = r(sum)
display "NM_mwh_2007 = " %20.6f f808
* f809 = NM_mwh_2008; expected 6378856.03
quietly summarize value if role == "NM_mwh2008"
scalar f809 = r(sum)
display "NM_mwh_2008 = " %20.6f f809
* f810 = NM_mwh_2009; expected 6503772.04
quietly summarize value if role == "NM_mwh2009"
scalar f810 = r(sum)
display "NM_mwh_2009 = " %20.6f f810
* f811 = NM_mwh_2010; expected 6752473.01
quietly summarize value if role == "NM_mwh2010"
scalar f811 = r(sum)
display "NM_mwh_2010 = " %20.6f f811
* f812 = NM_mwh_2011; expected 6873748.0
quietly summarize value if role == "NM_mwh2011"
scalar f812 = r(sum)
display "NM_mwh_2011 = " %20.6f f812
* f813 = NM_mwh_2012; expected 6763820.0
quietly summarize value if role == "NM_mwh2012"
scalar f813 = r(sum)
display "NM_mwh_2012 = " %20.6f f813
* f814 = NM_mwh_2013; expected 6803987.0
quietly summarize value if role == "NM_mwh2013"
scalar f814 = r(sum)
display "NM_mwh_2013 = " %20.6f f814
* f815 = NM_mwh_2014; expected 6611970.0200000005
quietly summarize value if role == "NM_mwh2014"
scalar f815 = r(sum)
display "NM_mwh_2014 = " %20.6f f815
* f816 = NM_mwh_2015; expected 6641724.01
quietly summarize value if role == "NM_mwh2015"
scalar f816 = r(sum)
display "NM_mwh_2015 = " %20.6f f816
* f817 = NM_mwh_2016; expected 6642511.02
quietly summarize value if role == "NM_mwh2016"
scalar f817 = r(sum)
display "NM_mwh_2016 = " %20.6f f817
* f818 = NM_mwh_2017; expected 6497206.99
quietly summarize value if role == "NM_mwh2017"
scalar f818 = r(sum)
display "NM_mwh_2017 = " %20.6f f818
* f819 = NM_mwh_2018; expected 6826442.0
quietly summarize value if role == "NM_mwh2018"
scalar f819 = r(sum)
display "NM_mwh_2018 = " %20.6f f819
* f820 = NM_mwh_2019; expected 6871561.02
quietly summarize value if role == "NM_mwh2019"
scalar f820 = r(sum)
display "NM_mwh_2019 = " %20.6f f820
* f821 = NM_mwh_2020; expected 7282079.0
quietly summarize value if role == "NM_mwh2020"
scalar f821 = r(sum)
display "NM_mwh_2020 = " %20.6f f821
* f822 = NM_mwh_2021; expected 7088358.01
quietly summarize value if role == "NM_mwh2021"
scalar f822 = r(sum)
display "NM_mwh_2021 = " %20.6f f822
* f823 = NM_mwh_2022; expected 7282636.02
quietly summarize value if role == "NM_mwh2022"
scalar f823 = r(sum)
display "NM_mwh_2022 = " %20.6f f823
* f824 = NM_mwh_2023; expected 7336277.02
quietly summarize value if role == "NM_mwh2023"
scalar f824 = r(sum)
display "NM_mwh_2023 = " %20.6f f824
* f825 = NM_mwh_2024; expected 7347619.99
quietly summarize value if role == "NM_mwh2024"
scalar f825 = r(sum)
display "NM_mwh_2024 = " %20.6f f825
* f826 = NM_mwh_2025; expected 7239364.01
quietly summarize value if role == "NM_mwh2025"
scalar f826 = r(sum)
display "NM_mwh_2025 = " %20.6f f826
* f827 = NV_mwh_2001; expected 9606868.99
quietly summarize value if role == "NV_mwh2001"
scalar f827 = r(sum)
display "NV_mwh_2001 = " %20.6f f827
* f828 = NV_mwh_2002; expected 9702083.01
quietly summarize value if role == "NV_mwh2002"
scalar f828 = r(sum)
display "NV_mwh_2002 = " %20.6f f828
* f829 = NV_mwh_2003; expected 10339935.01
quietly summarize value if role == "NV_mwh2003"
scalar f829 = r(sum)
display "NV_mwh_2003 = " %20.6f f829
* f830 = NV_mwh_2004; expected 10672590.0
quietly summarize value if role == "NV_mwh2004"
scalar f830 = r(sum)
display "NV_mwh_2004 = " %20.6f f830
* f831 = NV_mwh_2005; expected 11079816.01
quietly summarize value if role == "NV_mwh2005"
scalar f831 = r(sum)
display "NV_mwh_2005 = " %20.6f f831
* f832 = NV_mwh_2006; expected 11978120.01
quietly summarize value if role == "NV_mwh2006"
scalar f832 = r(sum)
display "NV_mwh_2006 = " %20.6f f832
* f833 = NV_mwh_2007; expected 12390180.0
quietly summarize value if role == "NV_mwh2007"
scalar f833 = r(sum)
display "NV_mwh_2007 = " %20.6f f833
* f834 = NV_mwh_2008; expected 12060515.0
quietly summarize value if role == "NV_mwh2008"
scalar f834 = r(sum)
display "NV_mwh_2008 = " %20.6f f834
* f835 = NV_mwh_2009; expected 11880150.01
quietly summarize value if role == "NV_mwh2009"
scalar f835 = r(sum)
display "NV_mwh_2009 = " %20.6f f835
* f836 = NV_mwh_2010; expected 11614669.01
quietly summarize value if role == "NV_mwh2010"
scalar f836 = r(sum)
display "NV_mwh_2010 = " %20.6f f836
* f837 = NV_mwh_2011; expected 11493278.98
quietly summarize value if role == "NV_mwh2011"
scalar f837 = r(sum)
display "NV_mwh_2011 = " %20.6f f837
* f838 = NV_mwh_2012; expected 12122718.0
quietly summarize value if role == "NV_mwh2012"
scalar f838 = r(sum)
display "NV_mwh_2012 = " %20.6f f838
* f839 = NV_mwh_2013; expected 12142431.01
quietly summarize value if role == "NV_mwh2013"
scalar f839 = r(sum)
display "NV_mwh_2013 = " %20.6f f839
* f840 = NV_mwh_2014; expected 11916521.0
quietly summarize value if role == "NV_mwh2014"
scalar f840 = r(sum)
display "NV_mwh_2014 = " %20.6f f840
* f841 = NV_mwh_2015; expected 12338538.01
quietly summarize value if role == "NV_mwh2015"
scalar f841 = r(sum)
display "NV_mwh_2015 = " %20.6f f841
* f842 = NV_mwh_2016; expected 12691942.02
quietly summarize value if role == "NV_mwh2016"
scalar f842 = r(sum)
display "NV_mwh_2016 = " %20.6f f842
* f843 = NV_mwh_2017; expected 12936791.0
quietly summarize value if role == "NV_mwh2017"
scalar f843 = r(sum)
display "NV_mwh_2017 = " %20.6f f843
* f844 = NV_mwh_2018; expected 13449743.01
quietly summarize value if role == "NV_mwh2018"
scalar f844 = r(sum)
display "NV_mwh_2018 = " %20.6f f844
* f845 = NV_mwh_2019; expected 12867637.02
quietly summarize value if role == "NV_mwh2019"
scalar f845 = r(sum)
display "NV_mwh_2019 = " %20.6f f845
* f846 = NV_mwh_2020; expected 14321607.01
quietly summarize value if role == "NV_mwh2020"
scalar f846 = r(sum)
display "NV_mwh_2020 = " %20.6f f846
* f847 = NV_mwh_2021; expected 14373357.01
quietly summarize value if role == "NV_mwh2021"
scalar f847 = r(sum)
display "NV_mwh_2021 = " %20.6f f847
* f848 = NV_mwh_2022; expected 14306529.0
quietly summarize value if role == "NV_mwh2022"
scalar f848 = r(sum)
display "NV_mwh_2022 = " %20.6f f848
* f849 = NV_mwh_2023; expected 13508819.99
quietly summarize value if role == "NV_mwh2023"
scalar f849 = r(sum)
display "NV_mwh_2023 = " %20.6f f849
* f850 = NV_mwh_2024; expected 14631493.0
quietly summarize value if role == "NV_mwh2024"
scalar f850 = r(sum)
display "NV_mwh_2024 = " %20.6f f850
* f851 = NV_mwh_2025; expected 13905209.02
quietly summarize value if role == "NV_mwh2025"
scalar f851 = r(sum)
display "NV_mwh_2025 = " %20.6f f851
* f852 = NY_mwh_2001; expected 44235593.0
quietly summarize value if role == "NY_mwh2001"
scalar f852 = r(sum)
display "NY_mwh_2001 = " %20.6f f852
* f853 = NY_mwh_2002; expected 46457030.02
quietly summarize value if role == "NY_mwh2002"
scalar f853 = r(sum)
display "NY_mwh_2002 = " %20.6f f853
* f854 = NY_mwh_2003; expected 47115887.0
quietly summarize value if role == "NY_mwh2003"
scalar f854 = r(sum)
display "NY_mwh_2003 = " %20.6f f854
* f855 = NY_mwh_2004; expected 47378876.0
quietly summarize value if role == "NY_mwh2004"
scalar f855 = r(sum)
display "NY_mwh_2004 = " %20.6f f855
* f856 = NY_mwh_2005; expected 50532849.99
quietly summarize value if role == "NY_mwh2005"
scalar f856 = r(sum)
display "NY_mwh_2005 = " %20.6f f856
* f857 = NY_mwh_2006; expected 48426749.0
quietly summarize value if role == "NY_mwh2006"
scalar f857 = r(sum)
display "NY_mwh_2006 = " %20.6f f857
* f858 = NY_mwh_2007; expected 50241444.0
quietly summarize value if role == "NY_mwh2007"
scalar f858 = r(sum)
display "NY_mwh_2007 = " %20.6f f858
* f859 = NY_mwh_2008; expected 49033950.0
quietly summarize value if role == "NY_mwh2008"
scalar f859 = r(sum)
display "NY_mwh_2008 = " %20.6f f859
* f860 = NY_mwh_2009; expected 48245841.0
quietly summarize value if role == "NY_mwh2009"
scalar f860 = r(sum)
display "NY_mwh_2009 = " %20.6f f860
* f861 = NY_mwh_2010; expected 50945648.0
quietly summarize value if role == "NY_mwh2010"
scalar f861 = r(sum)
display "NY_mwh_2010 = " %20.6f f861
* f862 = NY_mwh_2011; expected 51239599.01
quietly summarize value if role == "NY_mwh2011"
scalar f862 = r(sum)
display "NY_mwh_2011 = " %20.6f f862
* f863 = NY_mwh_2012; expected 50691505.99
quietly summarize value if role == "NY_mwh2012"
scalar f863 = r(sum)
display "NY_mwh_2012 = " %20.6f f863
* f864 = NY_mwh_2013; expected 50777368.99
quietly summarize value if role == "NY_mwh2013"
scalar f864 = r(sum)
display "NY_mwh_2013 = " %20.6f f864
* f865 = NY_mwh_2014; expected 49974914.0
quietly summarize value if role == "NY_mwh2014"
scalar f865 = r(sum)
display "NY_mwh_2014 = " %20.6f f865
* f866 = NY_mwh_2015; expected 51012745.01
quietly summarize value if role == "NY_mwh2015"
scalar f866 = r(sum)
display "NY_mwh_2015 = " %20.6f f866
* f867 = NY_mwh_2016; expected 50831287.04
quietly summarize value if role == "NY_mwh2016"
scalar f867 = r(sum)
display "NY_mwh_2016 = " %20.6f f867
* f868 = NY_mwh_2017; expected 49080757.02
quietly summarize value if role == "NY_mwh2017"
scalar f868 = r(sum)
display "NY_mwh_2017 = " %20.6f f868
* f869 = NY_mwh_2018; expected 52153245.99
quietly summarize value if role == "NY_mwh2018"
scalar f869 = r(sum)
display "NY_mwh_2018 = " %20.6f f869
* f870 = NY_mwh_2019; expected 50141003.01
quietly summarize value if role == "NY_mwh2019"
scalar f870 = r(sum)
display "NY_mwh_2019 = " %20.6f f870
* f871 = NY_mwh_2020; expected 52257144.01
quietly summarize value if role == "NY_mwh2020"
scalar f871 = r(sum)
display "NY_mwh_2020 = " %20.6f f871
* f872 = NY_mwh_2021; expected 52156882.0
quietly summarize value if role == "NY_mwh2021"
scalar f872 = r(sum)
display "NY_mwh_2021 = " %20.6f f872
* f873 = NY_mwh_2022; expected 52227412.99
quietly summarize value if role == "NY_mwh2022"
scalar f873 = r(sum)
display "NY_mwh_2022 = " %20.6f f873
* f874 = NY_mwh_2023; expected 50113258.02
quietly summarize value if role == "NY_mwh2023"
scalar f874 = r(sum)
display "NY_mwh_2023 = " %20.6f f874
* f875 = NY_mwh_2024; expected 50857373.01
quietly summarize value if role == "NY_mwh2024"
scalar f875 = r(sum)
display "NY_mwh_2024 = " %20.6f f875
* f876 = NY_mwh_2025; expected 52505369.04
quietly summarize value if role == "NY_mwh2025"
scalar f876 = r(sum)
display "NY_mwh_2025 = " %20.6f f876
* f877 = OH_mwh_2001; expected 47346163.0
quietly summarize value if role == "OH_mwh2001"
scalar f877 = r(sum)
display "OH_mwh_2001 = " %20.6f f877
* f878 = OH_mwh_2002; expected 50863642.99
quietly summarize value if role == "OH_mwh2002"
scalar f878 = r(sum)
display "OH_mwh_2002 = " %20.6f f878
* f879 = OH_mwh_2003; expected 49620578.01
quietly summarize value if role == "OH_mwh2003"
scalar f879 = r(sum)
display "OH_mwh_2003 = " %20.6f f879
* f880 = OH_mwh_2004; expected 50300037.99
quietly summarize value if role == "OH_mwh2004"
scalar f880 = r(sum)
display "OH_mwh_2004 = " %20.6f f880
* f881 = OH_mwh_2005; expected 53904244.0
quietly summarize value if role == "OH_mwh2005"
scalar f881 = r(sum)
display "OH_mwh_2005 = " %20.6f f881
* f882 = OH_mwh_2006; expected 51375231.97
quietly summarize value if role == "OH_mwh2006"
scalar f882 = r(sum)
display "OH_mwh_2006 = " %20.6f f882
* f883 = OH_mwh_2007; expected 54375758.98
quietly summarize value if role == "OH_mwh2007"
scalar f883 = r(sum)
display "OH_mwh_2007 = " %20.6f f883
* f884 = OH_mwh_2008; expected 53410599.01
quietly summarize value if role == "OH_mwh2008"
scalar f884 = r(sum)
display "OH_mwh_2008 = " %20.6f f884
* f885 = OH_mwh_2009; expected 51405162.019999996
quietly summarize value if role == "OH_mwh2009"
scalar f885 = r(sum)
display "OH_mwh_2009 = " %20.6f f885
* f886 = OH_mwh_2010; expected 54474377.0
quietly summarize value if role == "OH_mwh2010"
scalar f886 = r(sum)
display "OH_mwh_2010 = " %20.6f f886
* f887 = OH_mwh_2011; expected 53687111.02
quietly summarize value if role == "OH_mwh2011"
scalar f887 = r(sum)
display "OH_mwh_2011 = " %20.6f f887
* f888 = OH_mwh_2012; expected 52287769.04
quietly summarize value if role == "OH_mwh2012"
scalar f888 = r(sum)
display "OH_mwh_2012 = " %20.6f f888
* f889 = OH_mwh_2013; expected 52158093.99
quietly summarize value if role == "OH_mwh2013"
scalar f889 = r(sum)
display "OH_mwh_2013 = " %20.6f f889
* f890 = OH_mwh_2014; expected 52804334.03
quietly summarize value if role == "OH_mwh2014"
scalar f890 = r(sum)
display "OH_mwh_2014 = " %20.6f f890
* f891 = OH_mwh_2015; expected 51492953.98
quietly summarize value if role == "OH_mwh2015"
scalar f891 = r(sum)
display "OH_mwh_2015 = " %20.6f f891
* f892 = OH_mwh_2016; expected 52524141.03
quietly summarize value if role == "OH_mwh2016"
scalar f892 = r(sum)
display "OH_mwh_2016 = " %20.6f f892
* f893 = OH_mwh_2017; expected 49795540.019999996
quietly summarize value if role == "OH_mwh2017"
scalar f893 = r(sum)
display "OH_mwh_2017 = " %20.6f f893
* f894 = OH_mwh_2018; expected 54451714.0
quietly summarize value if role == "OH_mwh2018"
scalar f894 = r(sum)
display "OH_mwh_2018 = " %20.6f f894
* f895 = OH_mwh_2019; expected 52226097.010000005
quietly summarize value if role == "OH_mwh2019"
scalar f895 = r(sum)
display "OH_mwh_2019 = " %20.6f f895
* f896 = OH_mwh_2020; expected 52552770.0
quietly summarize value if role == "OH_mwh2020"
scalar f896 = r(sum)
display "OH_mwh_2020 = " %20.6f f896
* f897 = OH_mwh_2021; expected 53171192.980000004
quietly summarize value if role == "OH_mwh2021"
scalar f897 = r(sum)
display "OH_mwh_2021 = " %20.6f f897
* f898 = OH_mwh_2022; expected 53312216.01
quietly summarize value if role == "OH_mwh2022"
scalar f898 = r(sum)
display "OH_mwh_2022 = " %20.6f f898
* f899 = OH_mwh_2023; expected 49713538.019999996
quietly summarize value if role == "OH_mwh2023"
scalar f899 = r(sum)
display "OH_mwh_2023 = " %20.6f f899
* f900 = OH_mwh_2024; expected 52174355.99
quietly summarize value if role == "OH_mwh2024"
scalar f900 = r(sum)
display "OH_mwh_2024 = " %20.6f f900
* f901 = OH_mwh_2025; expected 54014836.019999996
quietly summarize value if role == "OH_mwh2025"
scalar f901 = r(sum)
display "OH_mwh_2025 = " %20.6f f901
* f902 = OK_mwh_2001; expected 19795853.02
quietly summarize value if role == "OK_mwh2001"
scalar f902 = r(sum)
display "OK_mwh_2001 = " %20.6f f902
* f903 = OK_mwh_2002; expected 19927272.0
quietly summarize value if role == "OK_mwh2002"
scalar f903 = r(sum)
display "OK_mwh_2002 = " %20.6f f903
* f904 = OK_mwh_2003; expected 20161967.0
quietly summarize value if role == "OK_mwh2003"
scalar f904 = r(sum)
display "OK_mwh_2003 = " %20.6f f904
* f905 = OK_mwh_2004; expected 19699041.01
quietly summarize value if role == "OK_mwh2004"
scalar f905 = r(sum)
display "OK_mwh_2004 = " %20.6f f905
* f906 = OK_mwh_2005; expected 21309313.99
quietly summarize value if role == "OK_mwh2005"
scalar f906 = r(sum)
display "OK_mwh_2005 = " %20.6f f906
* f907 = OK_mwh_2006; expected 21690395.01
quietly summarize value if role == "OK_mwh2006"
scalar f907 = r(sum)
display "OK_mwh_2006 = " %20.6f f907
* f908 = OK_mwh_2007; expected 21360556.99
quietly summarize value if role == "OK_mwh2007"
scalar f908 = r(sum)
display "OK_mwh_2007 = " %20.6f f908
* f909 = OK_mwh_2008; expected 21861112.03
quietly summarize value if role == "OK_mwh2008"
scalar f909 = r(sum)
display "OK_mwh_2008 = " %20.6f f909
* f910 = OK_mwh_2009; expected 21640955.02
quietly summarize value if role == "OK_mwh2009"
scalar f910 = r(sum)
display "OK_mwh_2009 = " %20.6f f910
* f911 = OK_mwh_2010; expected 23688861.02
quietly summarize value if role == "OK_mwh2010"
scalar f911 = r(sum)
display "OK_mwh_2010 = " %20.6f f911
* f912 = OK_mwh_2011; expected 24425027.01
quietly summarize value if role == "OK_mwh2011"
scalar f912 = r(sum)
display "OK_mwh_2011 = " %20.6f f912
* f913 = OK_mwh_2012; expected 22809680.02
quietly summarize value if role == "OK_mwh2012"
scalar f913 = r(sum)
display "OK_mwh_2012 = " %20.6f f913
* f914 = OK_mwh_2013; expected 23199967.990000002
quietly summarize value if role == "OK_mwh2013"
scalar f914 = r(sum)
display "OK_mwh_2013 = " %20.6f f914
* f915 = OK_mwh_2014; expected 23351144.01
quietly summarize value if role == "OK_mwh2014"
scalar f915 = r(sum)
display "OK_mwh_2014 = " %20.6f f915
* f916 = OK_mwh_2015; expected 22615823.97
quietly summarize value if role == "OK_mwh2015"
scalar f916 = r(sum)
display "OK_mwh_2015 = " %20.6f f916
* f917 = OK_mwh_2016; expected 22789714.99
quietly summarize value if role == "OK_mwh2016"
scalar f917 = r(sum)
display "OK_mwh_2016 = " %20.6f f917
* f918 = OK_mwh_2017; expected 21837595.99
quietly summarize value if role == "OK_mwh2017"
scalar f918 = r(sum)
display "OK_mwh_2017 = " %20.6f f918
* f919 = OK_mwh_2018; expected 24116808.009999998
quietly summarize value if role == "OK_mwh2018"
scalar f919 = r(sum)
display "OK_mwh_2018 = " %20.6f f919
* f920 = OK_mwh_2019; expected 23805972.01
quietly summarize value if role == "OK_mwh2019"
scalar f920 = r(sum)
display "OK_mwh_2019 = " %20.6f f920
* f921 = OK_mwh_2020; expected 23232473.0
quietly summarize value if role == "OK_mwh2020"
scalar f921 = r(sum)
display "OK_mwh_2020 = " %20.6f f921
* f922 = OK_mwh_2021; expected 23745867.02
quietly summarize value if role == "OK_mwh2021"
scalar f922 = r(sum)
display "OK_mwh_2021 = " %20.6f f922
* f923 = OK_mwh_2022; expected 25479144.03
quietly summarize value if role == "OK_mwh2022"
scalar f923 = r(sum)
display "OK_mwh_2022 = " %20.6f f923
* f924 = OK_mwh_2023; expected 23817506.009999998
quietly summarize value if role == "OK_mwh2023"
scalar f924 = r(sum)
display "OK_mwh_2023 = " %20.6f f924
* f925 = OK_mwh_2024; expected 24328279.04
quietly summarize value if role == "OK_mwh2024"
scalar f925 = r(sum)
display "OK_mwh_2024 = " %20.6f f925
* f926 = OK_mwh_2025; expected 24229540.03
quietly summarize value if role == "OK_mwh2025"
scalar f926 = r(sum)
display "OK_mwh_2025 = " %20.6f f926
* f927 = OR_mwh_2001; expected 17502995.99
quietly summarize value if role == "OR_mwh2001"
scalar f927 = r(sum)
display "OR_mwh_2001 = " %20.6f f927
* f928 = OR_mwh_2002; expected 17553984.009999998
quietly summarize value if role == "OR_mwh2002"
scalar f928 = r(sum)
display "OR_mwh_2002 = " %20.6f f928
* f929 = OR_mwh_2003; expected 17735560.0
quietly summarize value if role == "OR_mwh2003"
scalar f929 = r(sum)
display "OR_mwh_2003 = " %20.6f f929
* f930 = OR_mwh_2004; expected 18000708.009999998
quietly summarize value if role == "OR_mwh2004"
scalar f930 = r(sum)
display "OR_mwh_2004 = " %20.6f f930
* f931 = OR_mwh_2005; expected 18338814.98
quietly summarize value if role == "OR_mwh2005"
scalar f931 = r(sum)
display "OR_mwh_2005 = " %20.6f f931
* f932 = OR_mwh_2006; expected 18977579.01
quietly summarize value if role == "OR_mwh2006"
scalar f932 = r(sum)
display "OR_mwh_2006 = " %20.6f f932
* f933 = OR_mwh_2007; expected 19374458.01
quietly summarize value if role == "OR_mwh2007"
scalar f933 = r(sum)
display "OR_mwh_2007 = " %20.6f f933
* f934 = OR_mwh_2008; expected 19909844.02
quietly summarize value if role == "OR_mwh2008"
scalar f934 = r(sum)
display "OR_mwh_2008 = " %20.6f f934
* f935 = OR_mwh_2009; expected 19804315.02
quietly summarize value if role == "OR_mwh2009"
scalar f935 = r(sum)
display "OR_mwh_2009 = " %20.6f f935
* f936 = OR_mwh_2010; expected 18838666.009999998
quietly summarize value if role == "OR_mwh2010"
scalar f936 = r(sum)
display "OR_mwh_2010 = " %20.6f f936
* f937 = OR_mwh_2011; expected 19429175.0
quietly summarize value if role == "OR_mwh2011"
scalar f937 = r(sum)
display "OR_mwh_2011 = " %20.6f f937
* f938 = OR_mwh_2012; expected 18854659.0
quietly summarize value if role == "OR_mwh2012"
scalar f938 = r(sum)
display "OR_mwh_2012 = " %20.6f f938
* f939 = OR_mwh_2013; expected 19328558.02
quietly summarize value if role == "OR_mwh2013"
scalar f939 = r(sum)
display "OR_mwh_2013 = " %20.6f f939
* f940 = OR_mwh_2014; expected 18617613.0
quietly summarize value if role == "OR_mwh2014"
scalar f940 = r(sum)
display "OR_mwh_2014 = " %20.6f f940
* f941 = OR_mwh_2015; expected 18269006.98
quietly summarize value if role == "OR_mwh2015"
scalar f941 = r(sum)
display "OR_mwh_2015 = " %20.6f f941
* f942 = OR_mwh_2016; expected 18573242.01
quietly summarize value if role == "OR_mwh2016"
scalar f942 = r(sum)
display "OR_mwh_2016 = " %20.6f f942
* f943 = OR_mwh_2017; expected 20065930.0
quietly summarize value if role == "OR_mwh2017"
scalar f943 = r(sum)
display "OR_mwh_2017 = " %20.6f f943
* f944 = OR_mwh_2018; expected 18930583.009999998
quietly summarize value if role == "OR_mwh2018"
scalar f944 = r(sum)
display "OR_mwh_2018 = " %20.6f f944
* f945 = OR_mwh_2019; expected 19286181.990000002
quietly summarize value if role == "OR_mwh2019"
scalar f945 = r(sum)
display "OR_mwh_2019 = " %20.6f f945
* f946 = OR_mwh_2020; expected 19628011.0
quietly summarize value if role == "OR_mwh2020"
scalar f946 = r(sum)
display "OR_mwh_2020 = " %20.6f f946
* f947 = OR_mwh_2021; expected 20285346.0
quietly summarize value if role == "OR_mwh2021"
scalar f947 = r(sum)
display "OR_mwh_2021 = " %20.6f f947
* f948 = OR_mwh_2022; expected 20725898.99
quietly summarize value if role == "OR_mwh2022"
scalar f948 = r(sum)
display "OR_mwh_2022 = " %20.6f f948
* f949 = OR_mwh_2023; expected 20444544.0
quietly summarize value if role == "OR_mwh2023"
scalar f949 = r(sum)
display "OR_mwh_2023 = " %20.6f f949
* f950 = OR_mwh_2024; expected 19767745.02
quietly summarize value if role == "OR_mwh2024"
scalar f950 = r(sum)
display "OR_mwh_2024 = " %20.6f f950
* f951 = OR_mwh_2025; expected 19630147.990000002
quietly summarize value if role == "OR_mwh2025"
scalar f951 = r(sum)
display "OR_mwh_2025 = " %20.6f f951
* f952 = PA_mwh_2001; expected 46029989.01
quietly summarize value if role == "PA_mwh2001"
scalar f952 = r(sum)
display "PA_mwh_2001 = " %20.6f f952
* f953 = PA_mwh_2002; expected 48729955.99
quietly summarize value if role == "PA_mwh2002"
scalar f953 = r(sum)
display "PA_mwh_2002 = " %20.6f f953
* f954 = PA_mwh_2003; expected 49651001.0
quietly summarize value if role == "PA_mwh2003"
scalar f954 = r(sum)
display "PA_mwh_2003 = " %20.6f f954
* f955 = PA_mwh_2004; expected 50663389.0
quietly summarize value if role == "PA_mwh2004"
scalar f955 = r(sum)
display "PA_mwh_2004 = " %20.6f f955
* f956 = PA_mwh_2005; expected 53661476.0
quietly summarize value if role == "PA_mwh2005"
scalar f956 = r(sum)
display "PA_mwh_2005 = " %20.6f f956
* f957 = PA_mwh_2006; expected 51790116.99
quietly summarize value if role == "PA_mwh2006"
scalar f957 = r(sum)
display "PA_mwh_2006 = " %20.6f f957
* f958 = PA_mwh_2007; expected 54586820.0
quietly summarize value if role == "PA_mwh2007"
scalar f958 = r(sum)
display "PA_mwh_2007 = " %20.6f f958
* f959 = PA_mwh_2008; expected 54059762.010000005
quietly summarize value if role == "PA_mwh2008"
scalar f959 = r(sum)
display "PA_mwh_2008 = " %20.6f f959
* f960 = PA_mwh_2009; expected 52905995.0
quietly summarize value if role == "PA_mwh2009"
scalar f960 = r(sum)
display "PA_mwh_2009 = " %20.6f f960
* f961 = PA_mwh_2010; expected 55252837.01
quietly summarize value if role == "PA_mwh2010"
scalar f961 = r(sum)
display "PA_mwh_2010 = " %20.6f f961
* f962 = PA_mwh_2011; expected 54795633.01
quietly summarize value if role == "PA_mwh2011"
scalar f962 = r(sum)
display "PA_mwh_2011 = " %20.6f f962
* f963 = PA_mwh_2012; expected 52876058.01
quietly summarize value if role == "PA_mwh2012"
scalar f963 = r(sum)
display "PA_mwh_2012 = " %20.6f f963
* f964 = PA_mwh_2013; expected 54251847.03
quietly summarize value if role == "PA_mwh2013"
scalar f964 = r(sum)
display "PA_mwh_2013 = " %20.6f f964
* f965 = PA_mwh_2014; expected 54195335.019999996
quietly summarize value if role == "PA_mwh2014"
scalar f965 = r(sum)
display "PA_mwh_2014 = " %20.6f f965
* f966 = PA_mwh_2015; expected 54418663.01
quietly summarize value if role == "PA_mwh2015"
scalar f966 = r(sum)
display "PA_mwh_2015 = " %20.6f f966
* f967 = PA_mwh_2016; expected 53877130.0
quietly summarize value if role == "PA_mwh2016"
scalar f967 = r(sum)
display "PA_mwh_2016 = " %20.6f f967
* f968 = PA_mwh_2017; expected 51724498.01
quietly summarize value if role == "PA_mwh2017"
scalar f968 = r(sum)
display "PA_mwh_2017 = " %20.6f f968
* f969 = PA_mwh_2018; expected 55896453.010000005
quietly summarize value if role == "PA_mwh2018"
scalar f969 = r(sum)
display "PA_mwh_2018 = " %20.6f f969
* f970 = PA_mwh_2019; expected 54396182.0
quietly summarize value if role == "PA_mwh2019"
scalar f970 = r(sum)
display "PA_mwh_2019 = " %20.6f f970
* f971 = PA_mwh_2020; expected 55307093.01
quietly summarize value if role == "PA_mwh2020"
scalar f971 = r(sum)
display "PA_mwh_2020 = " %20.6f f971
* f972 = PA_mwh_2021; expected 55945175.99
quietly summarize value if role == "PA_mwh2021"
scalar f972 = r(sum)
display "PA_mwh_2021 = " %20.6f f972
* f973 = PA_mwh_2022; expected 56413218.18
quietly summarize value if role == "PA_mwh2022"
scalar f973 = r(sum)
display "PA_mwh_2022 = " %20.6f f973
* f974 = PA_mwh_2023; expected 52327643.019999996
quietly summarize value if role == "PA_mwh2023"
scalar f974 = r(sum)
display "PA_mwh_2023 = " %20.6f f974
* f975 = PA_mwh_2024; expected 54272558.0
quietly summarize value if role == "PA_mwh2024"
scalar f975 = r(sum)
display "PA_mwh_2024 = " %20.6f f975
* f976 = PA_mwh_2025; expected 56056917.019999996
quietly summarize value if role == "PA_mwh2025"
scalar f976 = r(sum)
display "PA_mwh_2025 = " %20.6f f976
* f977 = RI_mwh_2001; expected 2699059.0
quietly summarize value if role == "RI_mwh2001"
scalar f977 = r(sum)
display "RI_mwh_2001 = " %20.6f f977
* f978 = RI_mwh_2002; expected 2828887.0100000002
quietly summarize value if role == "RI_mwh2002"
scalar f978 = r(sum)
display "RI_mwh_2002 = " %20.6f f978
* f979 = RI_mwh_2003; expected 2998208.99
quietly summarize value if role == "RI_mwh2003"
scalar f979 = r(sum)
display "RI_mwh_2003 = " %20.6f f979
* f980 = RI_mwh_2004; expected 3000354.99
quietly summarize value if role == "RI_mwh2004"
scalar f980 = r(sum)
display "RI_mwh_2004 = " %20.6f f980
* f981 = RI_mwh_2005; expected 3171377.0
quietly summarize value if role == "RI_mwh2005"
scalar f981 = r(sum)
display "RI_mwh_2005 = " %20.6f f981
* f982 = RI_mwh_2006; expected 3008443.01
quietly summarize value if role == "RI_mwh2006"
scalar f982 = r(sum)
display "RI_mwh_2006 = " %20.6f f982
* f983 = RI_mwh_2007; expected 3131775.01
quietly summarize value if role == "RI_mwh2007"
scalar f983 = r(sum)
display "RI_mwh_2007 = " %20.6f f983
* f984 = RI_mwh_2008; expected 3042684.0100000002
quietly summarize value if role == "RI_mwh2008"
scalar f984 = r(sum)
display "RI_mwh_2008 = " %20.6f f984
* f985 = RI_mwh_2009; expected 2936698.99
quietly summarize value if role == "RI_mwh2009"
scalar f985 = r(sum)
display "RI_mwh_2009 = " %20.6f f985
* f986 = RI_mwh_2010; expected 3117808.02
quietly summarize value if role == "RI_mwh2010"
scalar f986 = r(sum)
display "RI_mwh_2010 = " %20.6f f986
* f987 = RI_mwh_2011; expected 3129446.0
quietly summarize value if role == "RI_mwh2011"
scalar f987 = r(sum)
display "RI_mwh_2011 = " %20.6f f987
* f988 = RI_mwh_2012; expected 3121366.9899999998
quietly summarize value if role == "RI_mwh2012"
scalar f988 = r(sum)
display "RI_mwh_2012 = " %20.6f f988
* f989 = RI_mwh_2013; expected 3164692.0
quietly summarize value if role == "RI_mwh2013"
scalar f989 = r(sum)
display "RI_mwh_2013 = " %20.6f f989
* f990 = RI_mwh_2014; expected 3070347.0
quietly summarize value if role == "RI_mwh2014"
scalar f990 = r(sum)
display "RI_mwh_2014 = " %20.6f f990
* f991 = RI_mwh_2015; expected 3135506.01
quietly summarize value if role == "RI_mwh2015"
scalar f991 = r(sum)
display "RI_mwh_2015 = " %20.6f f991
* f992 = RI_mwh_2016; expected 3081561.99
quietly summarize value if role == "RI_mwh2016"
scalar f992 = r(sum)
display "RI_mwh_2016 = " %20.6f f992
* f993 = RI_mwh_2017; expected 3028266.98
quietly summarize value if role == "RI_mwh2017"
scalar f993 = r(sum)
display "RI_mwh_2017 = " %20.6f f993
* f994 = RI_mwh_2018; expected 3124168.02
quietly summarize value if role == "RI_mwh2018"
scalar f994 = r(sum)
display "RI_mwh_2018 = " %20.6f f994
* f995 = RI_mwh_2019; expected 2983012.01
quietly summarize value if role == "RI_mwh2019"
scalar f995 = r(sum)
display "RI_mwh_2019 = " %20.6f f995
* f996 = RI_mwh_2020; expected 3148021.02
quietly summarize value if role == "RI_mwh2020"
scalar f996 = r(sum)
display "RI_mwh_2020 = " %20.6f f996
* f997 = RI_mwh_2021; expected 3131533.02
quietly summarize value if role == "RI_mwh2021"
scalar f997 = r(sum)
display "RI_mwh_2021 = " %20.6f f997
* f998 = RI_mwh_2022; expected 3168338.99
quietly summarize value if role == "RI_mwh2022"
scalar f998 = r(sum)
display "RI_mwh_2022 = " %20.6f f998
* f999 = RI_mwh_2023; expected 2995162.0
quietly summarize value if role == "RI_mwh2023"
scalar f999 = r(sum)
display "RI_mwh_2023 = " %20.6f f999
* f1000 = RI_mwh_2024; expected 3111332.0
quietly summarize value if role == "RI_mwh2024"
scalar f1000 = r(sum)
display "RI_mwh_2024 = " %20.6f f1000
* f1001 = RI_mwh_2025; expected 3134178.0100000002
quietly summarize value if role == "RI_mwh2025"
scalar f1001 = r(sum)
display "RI_mwh_2025 = " %20.6f f1001
* f1002 = SC_mwh_2001; expected 24874643.01
quietly summarize value if role == "SC_mwh2001"
scalar f1002 = r(sum)
display "SC_mwh_2001 = " %20.6f f1002
* f1003 = SC_mwh_2002; expected 26786631.0
quietly summarize value if role == "SC_mwh2002"
scalar f1003 = r(sum)
display "SC_mwh_2002 = " %20.6f f1003
* f1004 = SC_mwh_2003; expected 26421639.0
quietly summarize value if role == "SC_mwh2003"
scalar f1004 = r(sum)
display "SC_mwh_2003 = " %20.6f f1004
* f1005 = SC_mwh_2004; expected 27909738.02
quietly summarize value if role == "SC_mwh2004"
scalar f1005 = r(sum)
display "SC_mwh_2004 = " %20.6f f1005
* f1006 = SC_mwh_2005; expected 28675762.98
quietly summarize value if role == "SC_mwh2005"
scalar f1006 = r(sum)
display "SC_mwh_2005 = " %20.6f f1006
* f1007 = SC_mwh_2006; expected 28539116.99
quietly summarize value if role == "SC_mwh2006"
scalar f1007 = r(sum)
display "SC_mwh_2006 = " %20.6f f1007
* f1008 = SC_mwh_2007; expected 29569241.01
quietly summarize value if role == "SC_mwh2007"
scalar f1008 = r(sum)
display "SC_mwh_2007 = " %20.6f f1008
* f1009 = SC_mwh_2008; expected 29727267.0
quietly summarize value if role == "SC_mwh2008"
scalar f1009 = r(sum)
display "SC_mwh_2008 = " %20.6f f1009
* f1010 = SC_mwh_2009; expected 29556322.99
quietly summarize value if role == "SC_mwh2009"
scalar f1010 = r(sum)
display "SC_mwh_2009 = " %20.6f f1010
* f1011 = SC_mwh_2010; expected 32852086.01
quietly summarize value if role == "SC_mwh2010"
scalar f1011 = r(sum)
display "SC_mwh_2010 = " %20.6f f1011
* f1012 = SC_mwh_2011; expected 30801731.0
quietly summarize value if role == "SC_mwh2011"
scalar f1012 = r(sum)
display "SC_mwh_2011 = " %20.6f f1012
* f1013 = SC_mwh_2012; expected 28366262.990000002
quietly summarize value if role == "SC_mwh2012"
scalar f1013 = r(sum)
display "SC_mwh_2012 = " %20.6f f1013
* f1014 = SC_mwh_2013; expected 28812518.0
quietly summarize value if role == "SC_mwh2013"
scalar f1014 = r(sum)
display "SC_mwh_2013 = " %20.6f f1014
* f1015 = SC_mwh_2014; expected 30715986.01
quietly summarize value if role == "SC_mwh2014"
scalar f1015 = r(sum)
display "SC_mwh_2014 = " %20.6f f1015
* f1016 = SC_mwh_2015; expected 30059188.01
quietly summarize value if role == "SC_mwh2015"
scalar f1016 = r(sum)
display "SC_mwh_2015 = " %20.6f f1016
* f1017 = SC_mwh_2016; expected 30615595.99
quietly summarize value if role == "SC_mwh2016"
scalar f1017 = r(sum)
display "SC_mwh_2016 = " %20.6f f1017
* f1018 = SC_mwh_2017; expected 29224971.0
quietly summarize value if role == "SC_mwh2017"
scalar f1018 = r(sum)
display "SC_mwh_2017 = " %20.6f f1018
* f1019 = SC_mwh_2018; expected 31852419.0
quietly summarize value if role == "SC_mwh2018"
scalar f1019 = r(sum)
display "SC_mwh_2018 = " %20.6f f1019
* f1020 = SC_mwh_2019; expected 31159957.01
quietly summarize value if role == "SC_mwh2019"
scalar f1020 = r(sum)
display "SC_mwh_2019 = " %20.6f f1020
* f1021 = SC_mwh_2020; expected 30826017.01
quietly summarize value if role == "SC_mwh2020"
scalar f1021 = r(sum)
display "SC_mwh_2020 = " %20.6f f1021
* f1022 = SC_mwh_2021; expected 31385795.99
quietly summarize value if role == "SC_mwh2021"
scalar f1022 = r(sum)
display "SC_mwh_2021 = " %20.6f f1022
* f1023 = SC_mwh_2022; expected 32287075.009999998
quietly summarize value if role == "SC_mwh2022"
scalar f1023 = r(sum)
display "SC_mwh_2022 = " %20.6f f1023
* f1024 = SC_mwh_2023; expected 30898329.01
quietly summarize value if role == "SC_mwh2023"
scalar f1024 = r(sum)
display "SC_mwh_2023 = " %20.6f f1024
* f1025 = SC_mwh_2024; expected 32544816.02
quietly summarize value if role == "SC_mwh2024"
scalar f1025 = r(sum)
display "SC_mwh_2024 = " %20.6f f1025
* f1026 = SC_mwh_2025; expected 33649192.01
quietly summarize value if role == "SC_mwh2025"
scalar f1026 = r(sum)
display "SC_mwh_2025 = " %20.6f f1026
* f1027 = SD_mwh_2001; expected 3580418.0
quietly summarize value if role == "SD_mwh2001"
scalar f1027 = r(sum)
display "SD_mwh_2001 = " %20.6f f1027
* f1028 = SD_mwh_2002; expected 3733016.0
quietly summarize value if role == "SD_mwh2002"
scalar f1028 = r(sum)
display "SD_mwh_2002 = " %20.6f f1028
* f1029 = SD_mwh_2003; expected 3739838.01
quietly summarize value if role == "SD_mwh2003"
scalar f1029 = r(sum)
display "SD_mwh_2003 = " %20.6f f1029
* f1030 = SD_mwh_2004; expected 3695725.01
quietly summarize value if role == "SD_mwh2004"
scalar f1030 = r(sum)
display "SD_mwh_2004 = " %20.6f f1030
* f1031 = SD_mwh_2005; expected 3972979.02
quietly summarize value if role == "SD_mwh2005"
scalar f1031 = r(sum)
display "SD_mwh_2005 = " %20.6f f1031
* f1032 = SD_mwh_2006; expected 4050931.01
quietly summarize value if role == "SD_mwh2006"
scalar f1032 = r(sum)
display "SD_mwh_2006 = " %20.6f f1032
* f1033 = SD_mwh_2007; expected 4260638.01
quietly summarize value if role == "SD_mwh2007"
scalar f1033 = r(sum)
display "SD_mwh_2007 = " %20.6f f1033
* f1034 = SD_mwh_2008; expected 4405631.0
quietly summarize value if role == "SD_mwh2008"
scalar f1034 = r(sum)
display "SD_mwh_2008 = " %20.6f f1034
* f1035 = SD_mwh_2009; expected 4511308.01
quietly summarize value if role == "SD_mwh2009"
scalar f1035 = r(sum)
display "SD_mwh_2009 = " %20.6f f1035
* f1036 = SD_mwh_2010; expected 4628123.03
quietly summarize value if role == "SD_mwh2010"
scalar f1036 = r(sum)
display "SD_mwh_2010 = " %20.6f f1036
* f1037 = SD_mwh_2011; expected 4646384.01
quietly summarize value if role == "SD_mwh2011"
scalar f1037 = r(sum)
display "SD_mwh_2011 = " %20.6f f1037
* f1038 = SD_mwh_2012; expected 4453732.0
quietly summarize value if role == "SD_mwh2012"
scalar f1038 = r(sum)
display "SD_mwh_2012 = " %20.6f f1038
* f1039 = SD_mwh_2013; expected 4824150.0
quietly summarize value if role == "SD_mwh2013"
scalar f1039 = r(sum)
display "SD_mwh_2013 = " %20.6f f1039
* f1040 = SD_mwh_2014; expected 4827368.01
quietly summarize value if role == "SD_mwh2014"
scalar f1040 = r(sum)
display "SD_mwh_2014 = " %20.6f f1040
* f1041 = SD_mwh_2015; expected 4571324.99
quietly summarize value if role == "SD_mwh2015"
scalar f1041 = r(sum)
display "SD_mwh_2015 = " %20.6f f1041
* f1042 = SD_mwh_2016; expected 4618724.02
quietly summarize value if role == "SD_mwh2016"
scalar f1042 = r(sum)
display "SD_mwh_2016 = " %20.6f f1042
* f1043 = SD_mwh_2017; expected 4652890.0
quietly summarize value if role == "SD_mwh2017"
scalar f1043 = r(sum)
display "SD_mwh_2017 = " %20.6f f1043
* f1044 = SD_mwh_2018; expected 5018360.0
quietly summarize value if role == "SD_mwh2018"
scalar f1044 = r(sum)
display "SD_mwh_2018 = " %20.6f f1044
* f1045 = SD_mwh_2019; expected 5057032.0
quietly summarize value if role == "SD_mwh2019"
scalar f1045 = r(sum)
display "SD_mwh_2019 = " %20.6f f1045
* f1046 = SD_mwh_2020; expected 5070024.01
quietly summarize value if role == "SD_mwh2020"
scalar f1046 = r(sum)
display "SD_mwh_2020 = " %20.6f f1046
* f1047 = SD_mwh_2021; expected 5043964.01
quietly summarize value if role == "SD_mwh2021"
scalar f1047 = r(sum)
display "SD_mwh_2021 = " %20.6f f1047
* f1048 = SD_mwh_2022; expected 5322906.01
quietly summarize value if role == "SD_mwh2022"
scalar f1048 = r(sum)
display "SD_mwh_2022 = " %20.6f f1048
* f1049 = SD_mwh_2023; expected 5245818.99
quietly summarize value if role == "SD_mwh2023"
scalar f1049 = r(sum)
display "SD_mwh_2023 = " %20.6f f1049
* f1050 = SD_mwh_2024; expected 5170066.99
quietly summarize value if role == "SD_mwh2024"
scalar f1050 = r(sum)
display "SD_mwh_2024 = " %20.6f f1050
* f1051 = SD_mwh_2025; expected 5266829.01
quietly summarize value if role == "SD_mwh2025"
scalar f1051 = r(sum)
display "SD_mwh_2025 = " %20.6f f1051
* f1052 = TN_mwh_2001; expected 36931533.99
quietly summarize value if role == "TN_mwh2001"
scalar f1052 = r(sum)
display "TN_mwh_2001 = " %20.6f f1052
* f1053 = TN_mwh_2002; expected 38751810.02
quietly summarize value if role == "TN_mwh2002"
scalar f1053 = r(sum)
display "TN_mwh_2002 = " %20.6f f1053
* f1054 = TN_mwh_2003; expected 37696941.0
quietly summarize value if role == "TN_mwh2003"
scalar f1054 = r(sum)
display "TN_mwh_2003 = " %20.6f f1054
* f1055 = TN_mwh_2004; expected 38525656.0
quietly summarize value if role == "TN_mwh2004"
scalar f1055 = r(sum)
display "TN_mwh_2004 = " %20.6f f1055
* f1056 = TN_mwh_2005; expected 41132285.99
quietly summarize value if role == "TN_mwh2005"
scalar f1056 = r(sum)
display "TN_mwh_2005 = " %20.6f f1056
* f1057 = TN_mwh_2006; expected 40815857.0
quietly summarize value if role == "TN_mwh2006"
scalar f1057 = r(sum)
display "TN_mwh_2006 = " %20.6f f1057
* f1058 = TN_mwh_2007; expected 42879971.99
quietly summarize value if role == "TN_mwh2007"
scalar f1058 = r(sum)
display "TN_mwh_2007 = " %20.6f f1058
* f1059 = TN_mwh_2008; expected 41946551.980000004
quietly summarize value if role == "TN_mwh2008"
scalar f1059 = r(sum)
display "TN_mwh_2008 = " %20.6f f1059
* f1060 = TN_mwh_2009; expected 40274908.0
quietly summarize value if role == "TN_mwh2009"
scalar f1060 = r(sum)
display "TN_mwh_2009 = " %20.6f f1060
* f1061 = TN_mwh_2010; expected 45191027.01
quietly summarize value if role == "TN_mwh2010"
scalar f1061 = r(sum)
display "TN_mwh_2010 = " %20.6f f1061
* f1062 = TN_mwh_2011; expected 43067861.0
quietly summarize value if role == "TN_mwh2011"
scalar f1062 = r(sum)
display "TN_mwh_2011 = " %20.6f f1062
* f1063 = TN_mwh_2012; expected 39753631.01
quietly summarize value if role == "TN_mwh2012"
scalar f1063 = r(sum)
display "TN_mwh_2012 = " %20.6f f1063
* f1064 = TN_mwh_2013; expected 40905924.0
quietly summarize value if role == "TN_mwh2013"
scalar f1064 = r(sum)
display "TN_mwh_2013 = " %20.6f f1064
* f1065 = TN_mwh_2014; expected 42538248.0
quietly summarize value if role == "TN_mwh2014"
scalar f1065 = r(sum)
display "TN_mwh_2014 = " %20.6f f1065
* f1066 = TN_mwh_2015; expected 41667411.0
quietly summarize value if role == "TN_mwh2015"
scalar f1066 = r(sum)
display "TN_mwh_2015 = " %20.6f f1066
* f1067 = TN_mwh_2016; expected 41773888.019999996
quietly summarize value if role == "TN_mwh2016"
scalar f1067 = r(sum)
display "TN_mwh_2016 = " %20.6f f1067
* f1068 = TN_mwh_2017; expected 39292527.99
quietly summarize value if role == "TN_mwh2017"
scalar f1068 = r(sum)
display "TN_mwh_2017 = " %20.6f f1068
* f1069 = TN_mwh_2018; expected 44381957.02
quietly summarize value if role == "TN_mwh2018"
scalar f1069 = r(sum)
display "TN_mwh_2018 = " %20.6f f1069
* f1070 = TN_mwh_2019; expected 42573183.01
quietly summarize value if role == "TN_mwh2019"
scalar f1070 = r(sum)
display "TN_mwh_2019 = " %20.6f f1070
* f1071 = TN_mwh_2020; expected 41084911.0
quietly summarize value if role == "TN_mwh2020"
scalar f1071 = r(sum)
display "TN_mwh_2020 = " %20.6f f1071
* f1072 = TN_mwh_2021; expected 42840441.99
quietly summarize value if role == "TN_mwh2021"
scalar f1072 = r(sum)
display "TN_mwh_2021 = " %20.6f f1072
* f1073 = TN_mwh_2022; expected 43603987.01
quietly summarize value if role == "TN_mwh2022"
scalar f1073 = r(sum)
display "TN_mwh_2022 = " %20.6f f1073
* f1074 = TN_mwh_2023; expected 41350566.99
quietly summarize value if role == "TN_mwh2023"
scalar f1074 = r(sum)
display "TN_mwh_2023 = " %20.6f f1074
* f1075 = TN_mwh_2024; expected 43827503.0
quietly summarize value if role == "TN_mwh2024"
scalar f1075 = r(sum)
display "TN_mwh_2024 = " %20.6f f1075
* f1076 = TN_mwh_2025; expected 45320108.0
quietly summarize value if role == "TN_mwh2025"
scalar f1076 = r(sum)
display "TN_mwh_2025 = " %20.6f f1076
* f1077 = TX_mwh_2001; expected 117342779.01
quietly summarize value if role == "TX_mwh2001"
scalar f1077 = r(sum)
display "TX_mwh_2001 = " %20.6f f1077
* f1078 = TX_mwh_2002; expected 121435110.0
quietly summarize value if role == "TX_mwh2002"
scalar f1078 = r(sum)
display "TX_mwh_2002 = " %20.6f f1078
* f1079 = TX_mwh_2003; expected 121354826.0
quietly summarize value if role == "TX_mwh2003"
scalar f1079 = r(sum)
display "TX_mwh_2003 = " %20.6f f1079
* f1080 = TX_mwh_2004; expected 120329879.98
quietly summarize value if role == "TX_mwh2004"
scalar f1080 = r(sum)
display "TX_mwh_2004 = " %20.6f f1080
* f1081 = TX_mwh_2005; expected 126561913.00999999
quietly summarize value if role == "TX_mwh2005"
scalar f1081 = r(sum)
display "TX_mwh_2005 = " %20.6f f1081
* f1082 = TX_mwh_2006; expected 126843224.99000001
quietly summarize value if role == "TX_mwh2006"
scalar f1082 = r(sum)
display "TX_mwh_2006 = " %20.6f f1082
* f1083 = TX_mwh_2007; expected 124921214.01
quietly summarize value if role == "TX_mwh2007"
scalar f1083 = r(sum)
display "TX_mwh_2007 = " %20.6f f1083
* f1084 = TX_mwh_2008; expected 128240048.01
quietly summarize value if role == "TX_mwh2008"
scalar f1084 = r(sum)
display "TX_mwh_2008 = " %20.6f f1084
* f1085 = TX_mwh_2009; expected 129814899.99
quietly summarize value if role == "TX_mwh2009"
scalar f1085 = r(sum)
display "TX_mwh_2009 = " %20.6f f1085
* f1086 = TX_mwh_2010; expected 137161401.99
quietly summarize value if role == "TX_mwh2010"
scalar f1086 = r(sum)
display "TX_mwh_2010 = " %20.6f f1086
* f1087 = TX_mwh_2011; expected 145654228.03
quietly summarize value if role == "TX_mwh2011"
scalar f1087 = r(sum)
display "TX_mwh_2011 = " %20.6f f1087
* f1088 = TX_mwh_2012; expected 137411633.0
quietly summarize value if role == "TX_mwh2012"
scalar f1088 = r(sum)
display "TX_mwh_2012 = " %20.6f f1088
* f1089 = TX_mwh_2013; expected 140272607.05
quietly summarize value if role == "TX_mwh2013"
scalar f1089 = r(sum)
display "TX_mwh_2013 = " %20.6f f1089
* f1090 = TX_mwh_2014; expected 140899743.99
quietly summarize value if role == "TX_mwh2014"
scalar f1090 = r(sum)
display "TX_mwh_2014 = " %20.6f f1090
* f1091 = TX_mwh_2015; expected 145651913.01
quietly summarize value if role == "TX_mwh2015"
scalar f1091 = r(sum)
display "TX_mwh_2015 = " %20.6f f1091
* f1092 = TX_mwh_2016; expected 145973180.95
quietly summarize value if role == "TX_mwh2016"
scalar f1092 = r(sum)
display "TX_mwh_2016 = " %20.6f f1092
* f1093 = TX_mwh_2017; expected 144242131.03
quietly summarize value if role == "TX_mwh2017"
scalar f1093 = r(sum)
display "TX_mwh_2017 = " %20.6f f1093
* f1094 = TX_mwh_2018; expected 157267913.01
quietly summarize value if role == "TX_mwh2018"
scalar f1094 = r(sum)
display "TX_mwh_2018 = " %20.6f f1094
* f1095 = TX_mwh_2019; expected 155481342.02
quietly summarize value if role == "TX_mwh2019"
scalar f1095 = r(sum)
display "TX_mwh_2019 = " %20.6f f1095
* f1096 = TX_mwh_2020; expected 156414819.0
quietly summarize value if role == "TX_mwh2020"
scalar f1096 = r(sum)
display "TX_mwh_2020 = " %20.6f f1096
* f1097 = TX_mwh_2021; expected 155075135.98
quietly summarize value if role == "TX_mwh2021"
scalar f1097 = r(sum)
display "TX_mwh_2021 = " %20.6f f1097
* f1098 = TX_mwh_2022; expected 170596460.03
quietly summarize value if role == "TX_mwh2022"
scalar f1098 = r(sum)
display "TX_mwh_2022 = " %20.6f f1098
* f1099 = TX_mwh_2023; expected 168610874.99
quietly summarize value if role == "TX_mwh2023"
scalar f1099 = r(sum)
display "TX_mwh_2023 = " %20.6f f1099
* f1100 = TX_mwh_2024; expected 165051743.01
quietly summarize value if role == "TX_mwh2024"
scalar f1100 = r(sum)
display "TX_mwh_2024 = " %20.6f f1100
* f1101 = TX_mwh_2025; expected 170458129.01
quietly summarize value if role == "TX_mwh2025"
scalar f1101 = r(sum)
display "TX_mwh_2025 = " %20.6f f1101
* f1102 = UT_mwh_2001; expected 6692983.0
quietly summarize value if role == "UT_mwh2001"
scalar f1102 = r(sum)
display "UT_mwh_2001 = " %20.6f f1102
* f1103 = UT_mwh_2002; expected 6938291.01
quietly summarize value if role == "UT_mwh2002"
scalar f1103 = r(sum)
display "UT_mwh_2002 = " %20.6f f1103
* f1104 = UT_mwh_2003; expected 7166407.0
quietly summarize value if role == "UT_mwh2003"
scalar f1104 = r(sum)
display "UT_mwh_2003 = " %20.6f f1104
* f1105 = UT_mwh_2004; expected 7324848.0
quietly summarize value if role == "UT_mwh2004"
scalar f1105 = r(sum)
display "UT_mwh_2004 = " %20.6f f1105
* f1106 = UT_mwh_2005; expected 7567279.0
quietly summarize value if role == "UT_mwh2005"
scalar f1106 = r(sum)
display "UT_mwh_2005 = " %20.6f f1106
* f1107 = UT_mwh_2006; expected 8232050.0
quietly summarize value if role == "UT_mwh2006"
scalar f1107 = r(sum)
display "UT_mwh_2006 = " %20.6f f1107
* f1108 = UT_mwh_2007; expected 8751547.0
quietly summarize value if role == "UT_mwh2007"
scalar f1108 = r(sum)
display "UT_mwh_2007 = " %20.6f f1108
* f1109 = UT_mwh_2008; expected 8786278.02
quietly summarize value if role == "UT_mwh2008"
scalar f1109 = r(sum)
display "UT_mwh_2008 = " %20.6f f1109
* f1110 = UT_mwh_2009; expected 8725274.01
quietly summarize value if role == "UT_mwh2009"
scalar f1110 = r(sum)
display "UT_mwh_2009 = " %20.6f f1110
* f1111 = UT_mwh_2010; expected 8834230.01
quietly summarize value if role == "UT_mwh2010"
scalar f1111 = r(sum)
display "UT_mwh_2010 = " %20.6f f1111
* f1112 = UT_mwh_2011; expected 8946741.02
quietly summarize value if role == "UT_mwh2011"
scalar f1112 = r(sum)
display "UT_mwh_2011 = " %20.6f f1112
* f1113 = UT_mwh_2012; expected 9188204.01
quietly summarize value if role == "UT_mwh2012"
scalar f1113 = r(sum)
display "UT_mwh_2012 = " %20.6f f1113
* f1114 = UT_mwh_2013; expected 9401748.02
quietly summarize value if role == "UT_mwh2013"
scalar f1114 = r(sum)
display "UT_mwh_2013 = " %20.6f f1114
* f1115 = UT_mwh_2014; expected 8963971.0
quietly summarize value if role == "UT_mwh2014"
scalar f1115 = r(sum)
display "UT_mwh_2014 = " %20.6f f1115
* f1116 = UT_mwh_2015; expected 9117152.99
quietly summarize value if role == "UT_mwh2015"
scalar f1116 = r(sum)
display "UT_mwh_2015 = " %20.6f f1116
* f1117 = UT_mwh_2016; expected 9370656.03
quietly summarize value if role == "UT_mwh2016"
scalar f1117 = r(sum)
display "UT_mwh_2016 = " %20.6f f1117
* f1118 = UT_mwh_2017; expected 9510783.02
quietly summarize value if role == "UT_mwh2017"
scalar f1118 = r(sum)
display "UT_mwh_2017 = " %20.6f f1118
* f1119 = UT_mwh_2018; expected 9714507.02
quietly summarize value if role == "UT_mwh2018"
scalar f1119 = r(sum)
display "UT_mwh_2018 = " %20.6f f1119
* f1120 = UT_mwh_2019; expected 9739525.0
quietly summarize value if role == "UT_mwh2019"
scalar f1120 = r(sum)
display "UT_mwh_2019 = " %20.6f f1120
* f1121 = UT_mwh_2020; expected 10546793.0
quietly summarize value if role == "UT_mwh2020"
scalar f1121 = r(sum)
display "UT_mwh_2020 = " %20.6f f1121
* f1122 = UT_mwh_2021; expected 10950415.03
quietly summarize value if role == "UT_mwh2021"
scalar f1122 = r(sum)
display "UT_mwh_2021 = " %20.6f f1122
* f1123 = UT_mwh_2022; expected 11344264.99
quietly summarize value if role == "UT_mwh2022"
scalar f1123 = r(sum)
display "UT_mwh_2022 = " %20.6f f1123
* f1124 = UT_mwh_2023; expected 11328264.02
quietly summarize value if role == "UT_mwh2023"
scalar f1124 = r(sum)
display "UT_mwh_2023 = " %20.6f f1124
* f1125 = UT_mwh_2024; expected 11825248.02
quietly summarize value if role == "UT_mwh2024"
scalar f1125 = r(sum)
display "UT_mwh_2024 = " %20.6f f1125
* f1126 = UT_mwh_2025; expected 11922485.01
quietly summarize value if role == "UT_mwh2025"
scalar f1126 = r(sum)
display "UT_mwh_2025 = " %20.6f f1126
* f1127 = VA_mwh_2001; expected 37325231.01
quietly summarize value if role == "VA_mwh2001"
scalar f1127 = r(sum)
display "VA_mwh_2001 = " %20.6f f1127
* f1128 = VA_mwh_2002; expected 40358372.99
quietly summarize value if role == "VA_mwh2002"
scalar f1128 = r(sum)
display "VA_mwh_2002 = " %20.6f f1128
* f1129 = VA_mwh_2003; expected 40876706.01
quietly summarize value if role == "VA_mwh2003"
scalar f1129 = r(sum)
display "VA_mwh_2003 = " %20.6f f1129
* f1130 = VA_mwh_2004; expected 42503394.99
quietly summarize value if role == "VA_mwh2004"
scalar f1130 = r(sum)
display "VA_mwh_2004 = " %20.6f f1130
* f1131 = VA_mwh_2005; expected 44661839.01
quietly summarize value if role == "VA_mwh2005"
scalar f1131 = r(sum)
display "VA_mwh_2005 = " %20.6f f1131
* f1132 = VA_mwh_2006; expected 42906018.01
quietly summarize value if role == "VA_mwh2006"
scalar f1132 = r(sum)
display "VA_mwh_2006 = " %20.6f f1132
* f1133 = VA_mwh_2007; expected 45480519.0
quietly summarize value if role == "VA_mwh2007"
scalar f1133 = r(sum)
display "VA_mwh_2007 = " %20.6f f1133
* f1134 = VA_mwh_2008; expected 44596588.0
quietly summarize value if role == "VA_mwh2008"
scalar f1134 = r(sum)
display "VA_mwh_2008 = " %20.6f f1134
* f1135 = VA_mwh_2009; expected 44763019.0
quietly summarize value if role == "VA_mwh2009"
scalar f1135 = r(sum)
display "VA_mwh_2009 = " %20.6f f1135
* f1136 = VA_mwh_2010; expected 48438958.019999996
quietly summarize value if role == "VA_mwh2010"
scalar f1136 = r(sum)
display "VA_mwh_2010 = " %20.6f f1136
* f1137 = VA_mwh_2011; expected 45771144.02
quietly summarize value if role == "VA_mwh2011"
scalar f1137 = r(sum)
display "VA_mwh_2011 = " %20.6f f1137
* f1138 = VA_mwh_2012; expected 43534675.01
quietly summarize value if role == "VA_mwh2012"
scalar f1138 = r(sum)
display "VA_mwh_2012 = " %20.6f f1138
* f1139 = VA_mwh_2013; expected 45416253.01
quietly summarize value if role == "VA_mwh2013"
scalar f1139 = r(sum)
display "VA_mwh_2013 = " %20.6f f1139
* f1140 = VA_mwh_2014; expected 46443715.980000004
quietly summarize value if role == "VA_mwh2014"
scalar f1140 = r(sum)
display "VA_mwh_2014 = " %20.6f f1140
* f1141 = VA_mwh_2015; expected 45928411.0
quietly summarize value if role == "VA_mwh2015"
scalar f1141 = r(sum)
display "VA_mwh_2015 = " %20.6f f1141
* f1142 = VA_mwh_2016; expected 45186057.01
quietly summarize value if role == "VA_mwh2016"
scalar f1142 = r(sum)
display "VA_mwh_2016 = " %20.6f f1142
* f1143 = VA_mwh_2017; expected 43982440.019999996
quietly summarize value if role == "VA_mwh2017"
scalar f1143 = r(sum)
display "VA_mwh_2017 = " %20.6f f1143
* f1144 = VA_mwh_2018; expected 47962606.019999996
quietly summarize value if role == "VA_mwh2018"
scalar f1144 = r(sum)
display "VA_mwh_2018 = " %20.6f f1144
* f1145 = VA_mwh_2019; expected 46666163.019999996
quietly summarize value if role == "VA_mwh2019"
scalar f1145 = r(sum)
display "VA_mwh_2019 = " %20.6f f1145
* f1146 = VA_mwh_2020; expected 46088846.01
quietly summarize value if role == "VA_mwh2020"
scalar f1146 = r(sum)
display "VA_mwh_2020 = " %20.6f f1146
* f1147 = VA_mwh_2021; expected 46634411.01
quietly summarize value if role == "VA_mwh2021"
scalar f1147 = r(sum)
display "VA_mwh_2021 = " %20.6f f1147
* f1148 = VA_mwh_2022; expected 46717547.01
quietly summarize value if role == "VA_mwh2022"
scalar f1148 = r(sum)
display "VA_mwh_2022 = " %20.6f f1148
* f1149 = VA_mwh_2023; expected 43095838.03
quietly summarize value if role == "VA_mwh2023"
scalar f1149 = r(sum)
display "VA_mwh_2023 = " %20.6f f1149
* f1150 = VA_mwh_2024; expected 45272825.0
quietly summarize value if role == "VA_mwh2024"
scalar f1150 = r(sum)
display "VA_mwh_2024 = " %20.6f f1150
* f1151 = VA_mwh_2025; expected 47172714.01
quietly summarize value if role == "VA_mwh2025"
scalar f1151 = r(sum)
display "VA_mwh_2025 = " %20.6f f1151
* f1152 = VT_mwh_2001; expected 2009403.01
quietly summarize value if role == "VT_mwh2001"
scalar f1152 = r(sum)
display "VT_mwh_2001 = " %20.6f f1152
* f1153 = VT_mwh_2002; expected 2046817.99
quietly summarize value if role == "VT_mwh2002"
scalar f1153 = r(sum)
display "VT_mwh_2002 = " %20.6f f1153
* f1154 = VT_mwh_2003; expected 2011389.01
quietly summarize value if role == "VT_mwh2003"
scalar f1154 = r(sum)
display "VT_mwh_2003 = " %20.6f f1154
* f1155 = VT_mwh_2004; expected 2109493.99
quietly summarize value if role == "VT_mwh2004"
scalar f1155 = r(sum)
display "VT_mwh_2004 = " %20.6f f1155
* f1156 = VT_mwh_2005; expected 2188639.01
quietly summarize value if role == "VT_mwh2005"
scalar f1156 = r(sum)
display "VT_mwh_2005 = " %20.6f f1156
* f1157 = VT_mwh_2006; expected 2142237.0
quietly summarize value if role == "VT_mwh2006"
scalar f1157 = r(sum)
display "VT_mwh_2006 = " %20.6f f1157
* f1158 = VT_mwh_2007; expected 2169646.0
quietly summarize value if role == "VT_mwh2007"
scalar f1158 = r(sum)
display "VT_mwh_2007 = " %20.6f f1158
* f1159 = VT_mwh_2008; expected 2133497.01
quietly summarize value if role == "VT_mwh2008"
scalar f1159 = r(sum)
display "VT_mwh_2008 = " %20.6f f1159
* f1160 = VT_mwh_2009; expected 2121828.0
quietly summarize value if role == "VT_mwh2009"
scalar f1160 = r(sum)
display "VT_mwh_2009 = " %20.6f f1160
* f1161 = VT_mwh_2010; expected 2127934.99
quietly summarize value if role == "VT_mwh2010"
scalar f1161 = r(sum)
display "VT_mwh_2010 = " %20.6f f1161
* f1162 = VT_mwh_2011; expected 2124533.01
quietly summarize value if role == "VT_mwh2011"
scalar f1162 = r(sum)
display "VT_mwh_2011 = " %20.6f f1162
* f1163 = VT_mwh_2012; expected 2095283.0
quietly summarize value if role == "VT_mwh2012"
scalar f1163 = r(sum)
display "VT_mwh_2012 = " %20.6f f1163
* f1164 = VT_mwh_2013; expected 2125435.0100000002
quietly summarize value if role == "VT_mwh2013"
scalar f1164 = r(sum)
display "VT_mwh_2013 = " %20.6f f1164
* f1165 = VT_mwh_2014; expected 2121347.0
quietly summarize value if role == "VT_mwh2014"
scalar f1165 = r(sum)
display "VT_mwh_2014 = " %20.6f f1165
* f1166 = VT_mwh_2015; expected 2088939.99
quietly summarize value if role == "VT_mwh2015"
scalar f1166 = r(sum)
display "VT_mwh_2015 = " %20.6f f1166
* f1167 = VT_mwh_2016; expected 2056402.0
quietly summarize value if role == "VT_mwh2016"
scalar f1167 = r(sum)
display "VT_mwh_2016 = " %20.6f f1167
* f1168 = VT_mwh_2017; expected 2023424.0
quietly summarize value if role == "VT_mwh2017"
scalar f1168 = r(sum)
display "VT_mwh_2017 = " %20.6f f1168
* f1169 = VT_mwh_2018; expected 2116044.99
quietly summarize value if role == "VT_mwh2018"
scalar f1169 = r(sum)
display "VT_mwh_2018 = " %20.6f f1169
* f1170 = VT_mwh_2019; expected 2081545.04
quietly summarize value if role == "VT_mwh2019"
scalar f1170 = r(sum)
display "VT_mwh_2019 = " %20.6f f1170
* f1171 = VT_mwh_2020; expected 2157000.99
quietly summarize value if role == "VT_mwh2020"
scalar f1171 = r(sum)
display "VT_mwh_2020 = " %20.6f f1171
* f1172 = VT_mwh_2021; expected 2174489.02
quietly summarize value if role == "VT_mwh2021"
scalar f1172 = r(sum)
display "VT_mwh_2021 = " %20.6f f1172
* f1173 = VT_mwh_2022; expected 2186667.01
quietly summarize value if role == "VT_mwh2022"
scalar f1173 = r(sum)
display "VT_mwh_2022 = " %20.6f f1173
* f1174 = VT_mwh_2023; expected 2176314.0
quietly summarize value if role == "VT_mwh2023"
scalar f1174 = r(sum)
display "VT_mwh_2023 = " %20.6f f1174
* f1175 = VT_mwh_2024; expected 2230155.0100000002
quietly summarize value if role == "VT_mwh2024"
scalar f1175 = r(sum)
display "VT_mwh_2024 = " %20.6f f1175
* f1176 = VT_mwh_2025; expected 2228407.0
quietly summarize value if role == "VT_mwh2025"
scalar f1176 = r(sum)
display "VT_mwh_2025 = " %20.6f f1176
* f1177 = WA_mwh_2001; expected 31608471.0
quietly summarize value if role == "WA_mwh2001"
scalar f1177 = r(sum)
display "WA_mwh_2001 = " %20.6f f1177
* f1178 = WA_mwh_2002; expected 32065996.99
quietly summarize value if role == "WA_mwh2002"
scalar f1178 = r(sum)
display "WA_mwh_2002 = " %20.6f f1178
* f1179 = WA_mwh_2003; expected 31872045.01
quietly summarize value if role == "WA_mwh2003"
scalar f1179 = r(sum)
display "WA_mwh_2003 = " %20.6f f1179
* f1180 = WA_mwh_2004; expected 32454682.01
quietly summarize value if role == "WA_mwh2004"
scalar f1180 = r(sum)
display "WA_mwh_2004 = " %20.6f f1180
* f1181 = WA_mwh_2005; expected 33212197.01
quietly summarize value if role == "WA_mwh2005"
scalar f1181 = r(sum)
display "WA_mwh_2005 = " %20.6f f1181
* f1182 = WA_mwh_2006; expected 34438565.0
quietly summarize value if role == "WA_mwh2006"
scalar f1182 = r(sum)
display "WA_mwh_2006 = " %20.6f f1182
* f1183 = WA_mwh_2007; expected 35388778.99
quietly summarize value if role == "WA_mwh2007"
scalar f1183 = r(sum)
display "WA_mwh_2007 = " %20.6f f1183
* f1184 = WA_mwh_2008; expected 36335847.02
quietly summarize value if role == "WA_mwh2008"
scalar f1184 = r(sum)
display "WA_mwh_2008 = " %20.6f f1184
* f1185 = WA_mwh_2009; expected 36768183.99
quietly summarize value if role == "WA_mwh2009"
scalar f1185 = r(sum)
display "WA_mwh_2009 = " %20.6f f1185
* f1186 = WA_mwh_2010; expected 34906926.01
quietly summarize value if role == "WA_mwh2010"
scalar f1186 = r(sum)
display "WA_mwh_2010 = " %20.6f f1186
* f1187 = WA_mwh_2011; expected 36376143.01
quietly summarize value if role == "WA_mwh2011"
scalar f1187 = r(sum)
display "WA_mwh_2011 = " %20.6f f1187
* f1188 = WA_mwh_2012; expected 35510961.0
quietly summarize value if role == "WA_mwh2012"
scalar f1188 = r(sum)
display "WA_mwh_2012 = " %20.6f f1188
* f1189 = WA_mwh_2013; expected 35983486.01
quietly summarize value if role == "WA_mwh2013"
scalar f1189 = r(sum)
display "WA_mwh_2013 = " %20.6f f1189
* f1190 = WA_mwh_2014; expected 35082958.0
quietly summarize value if role == "WA_mwh2014"
scalar f1190 = r(sum)
display "WA_mwh_2014 = " %20.6f f1190
* f1191 = WA_mwh_2015; expected 34071987.0
quietly summarize value if role == "WA_mwh2015"
scalar f1191 = r(sum)
display "WA_mwh_2015 = " %20.6f f1191
* f1192 = WA_mwh_2016; expected 34211747.99
quietly summarize value if role == "WA_mwh2016"
scalar f1192 = r(sum)
display "WA_mwh_2016 = " %20.6f f1192
* f1193 = WA_mwh_2017; expected 37282901.019999996
quietly summarize value if role == "WA_mwh2017"
scalar f1193 = r(sum)
display "WA_mwh_2017 = " %20.6f f1193
* f1194 = WA_mwh_2018; expected 35338977.99
quietly summarize value if role == "WA_mwh2018"
scalar f1194 = r(sum)
display "WA_mwh_2018 = " %20.6f f1194
* f1195 = WA_mwh_2019; expected 36512423.99
quietly summarize value if role == "WA_mwh2019"
scalar f1195 = r(sum)
display "WA_mwh_2019 = " %20.6f f1195
* f1196 = WA_mwh_2020; expected 36858797.99
quietly summarize value if role == "WA_mwh2020"
scalar f1196 = r(sum)
display "WA_mwh_2020 = " %20.6f f1196
* f1197 = WA_mwh_2021; expected 38021233.0
quietly summarize value if role == "WA_mwh2021"
scalar f1197 = r(sum)
display "WA_mwh_2021 = " %20.6f f1197
* f1198 = WA_mwh_2022; expected 39775849.01
quietly summarize value if role == "WA_mwh2022"
scalar f1198 = r(sum)
display "WA_mwh_2022 = " %20.6f f1198
* f1199 = WA_mwh_2023; expected 38940142.0
quietly summarize value if role == "WA_mwh2023"
scalar f1199 = r(sum)
display "WA_mwh_2023 = " %20.6f f1199
* f1200 = WA_mwh_2024; expected 38626766.01
quietly summarize value if role == "WA_mwh2024"
scalar f1200 = r(sum)
display "WA_mwh_2024 = " %20.6f f1200
* f1201 = WA_mwh_2025; expected 38623803.99
quietly summarize value if role == "WA_mwh2025"
scalar f1201 = r(sum)
display "WA_mwh_2025 = " %20.6f f1201
* f1202 = WI_mwh_2001; expected 20417899.009999998
quietly summarize value if role == "WI_mwh2001"
scalar f1202 = r(sum)
display "WI_mwh_2001 = " %20.6f f1202
* f1203 = WI_mwh_2002; expected 21575371.009999998
quietly summarize value if role == "WI_mwh2002"
scalar f1203 = r(sum)
display "WI_mwh_2002 = " %20.6f f1203
* f1204 = WI_mwh_2003; expected 21364143.009999998
quietly summarize value if role == "WI_mwh2003"
scalar f1204 = r(sum)
display "WI_mwh_2003 = " %20.6f f1204
* f1205 = WI_mwh_2004; expected 21192325.01
quietly summarize value if role == "WI_mwh2004"
scalar f1205 = r(sum)
display "WI_mwh_2004 = " %20.6f f1205
* f1206 = WI_mwh_2005; expected 22458357.01
quietly summarize value if role == "WI_mwh2005"
scalar f1206 = r(sum)
display "WI_mwh_2005 = " %20.6f f1206
* f1207 = WI_mwh_2006; expected 21779467.99
quietly summarize value if role == "WI_mwh2006"
scalar f1207 = r(sum)
display "WI_mwh_2006 = " %20.6f f1207
* f1208 = WI_mwh_2007; expected 22374048.01
quietly summarize value if role == "WI_mwh2007"
scalar f1208 = r(sum)
display "WI_mwh_2007 = " %20.6f f1208
* f1209 = WI_mwh_2008; expected 21976106.0
quietly summarize value if role == "WI_mwh2008"
scalar f1209 = r(sum)
display "WI_mwh_2008 = " %20.6f f1209
* f1210 = WI_mwh_2009; expected 21421045.0
quietly summarize value if role == "WI_mwh2009"
scalar f1210 = r(sum)
display "WI_mwh_2009 = " %20.6f f1210
* f1211 = WI_mwh_2010; expected 22299492.990000002
quietly summarize value if role == "WI_mwh2010"
scalar f1211 = r(sum)
display "WI_mwh_2010 = " %20.6f f1211
* f1212 = WI_mwh_2011; expected 22149941.0
quietly summarize value if role == "WI_mwh2011"
scalar f1212 = r(sum)
display "WI_mwh_2011 = " %20.6f f1212
* f1213 = WI_mwh_2012; expected 22026353.01
quietly summarize value if role == "WI_mwh2012"
scalar f1213 = r(sum)
display "WI_mwh_2012 = " %20.6f f1213
* f1214 = WI_mwh_2013; expected 22095922.0
quietly summarize value if role == "WI_mwh2013"
scalar f1214 = r(sum)
display "WI_mwh_2013 = " %20.6f f1214
* f1215 = WI_mwh_2014; expected 21925711.99
quietly summarize value if role == "WI_mwh2014"
scalar f1215 = r(sum)
display "WI_mwh_2014 = " %20.6f f1215
* f1216 = WI_mwh_2015; expected 21214786.97
quietly summarize value if role == "WI_mwh2015"
scalar f1216 = r(sum)
display "WI_mwh_2015 = " %20.6f f1216
* f1217 = WI_mwh_2016; expected 21814249.0
quietly summarize value if role == "WI_mwh2016"
scalar f1217 = r(sum)
display "WI_mwh_2016 = " %20.6f f1217
* f1218 = WI_mwh_2017; expected 21233154.0
quietly summarize value if role == "WI_mwh2017"
scalar f1218 = r(sum)
display "WI_mwh_2017 = " %20.6f f1218
* f1219 = WI_mwh_2018; expected 22441334.990000002
quietly summarize value if role == "WI_mwh2018"
scalar f1219 = r(sum)
display "WI_mwh_2018 = " %20.6f f1219
* f1220 = WI_mwh_2019; expected 21995360.0
quietly summarize value if role == "WI_mwh2019"
scalar f1220 = r(sum)
display "WI_mwh_2019 = " %20.6f f1220
* f1221 = WI_mwh_2020; expected 22846734.03
quietly summarize value if role == "WI_mwh2020"
scalar f1221 = r(sum)
display "WI_mwh_2020 = " %20.6f f1221
* f1222 = WI_mwh_2021; expected 22864047.0
quietly summarize value if role == "WI_mwh2021"
scalar f1222 = r(sum)
display "WI_mwh_2021 = " %20.6f f1222
* f1223 = WI_mwh_2022; expected 22887928.06
quietly summarize value if role == "WI_mwh2022"
scalar f1223 = r(sum)
display "WI_mwh_2022 = " %20.6f f1223
* f1224 = WI_mwh_2023; expected 22218861.0
quietly summarize value if role == "WI_mwh2023"
scalar f1224 = r(sum)
display "WI_mwh_2023 = " %20.6f f1224
* f1225 = WI_mwh_2024; expected 22016558.98
quietly summarize value if role == "WI_mwh2024"
scalar f1225 = r(sum)
display "WI_mwh_2024 = " %20.6f f1225
* f1226 = WI_mwh_2025; expected 22954686.0
quietly summarize value if role == "WI_mwh2025"
scalar f1226 = r(sum)
display "WI_mwh_2025 = " %20.6f f1226
* f1227 = WV_mwh_2001; expected 9828180.0
quietly summarize value if role == "WV_mwh2001"
scalar f1227 = r(sum)
display "WV_mwh_2001 = " %20.6f f1227
* f1228 = WV_mwh_2002; expected 10444146.01
quietly summarize value if role == "WV_mwh2002"
scalar f1228 = r(sum)
display "WV_mwh_2002 = " %20.6f f1228
* f1229 = WV_mwh_2003; expected 10473404.0
quietly summarize value if role == "WV_mwh2003"
scalar f1229 = r(sum)
display "WV_mwh_2003 = " %20.6f f1229
* f1230 = WV_mwh_2004; expected 10755869.0
quietly summarize value if role == "WV_mwh2004"
scalar f1230 = r(sum)
display "WV_mwh_2004 = " %20.6f f1230
* f1231 = WV_mwh_2005; expected 11384443.0
quietly summarize value if role == "WV_mwh2005"
scalar f1231 = r(sum)
display "WV_mwh_2005 = " %20.6f f1231
* f1232 = WV_mwh_2006; expected 11014418.01
quietly summarize value if role == "WV_mwh2006"
scalar f1232 = r(sum)
display "WV_mwh_2006 = " %20.6f f1232
* f1233 = WV_mwh_2007; expected 11749310.01
quietly summarize value if role == "WV_mwh2007"
scalar f1233 = r(sum)
display "WV_mwh_2007 = " %20.6f f1233
* f1234 = WV_mwh_2008; expected 11762543.0
quietly summarize value if role == "WV_mwh2008"
scalar f1234 = r(sum)
display "WV_mwh_2008 = " %20.6f f1234
* f1235 = WV_mwh_2009; expected 11587693.02
quietly summarize value if role == "WV_mwh2009"
scalar f1235 = r(sum)
display "WV_mwh_2009 = " %20.6f f1235
* f1236 = WV_mwh_2010; expected 12442583.0
quietly summarize value if role == "WV_mwh2010"
scalar f1236 = r(sum)
display "WV_mwh_2010 = " %20.6f f1236
* f1237 = WV_mwh_2011; expected 11746151.01
quietly summarize value if role == "WV_mwh2011"
scalar f1237 = r(sum)
display "WV_mwh_2011 = " %20.6f f1237
* f1238 = WV_mwh_2012; expected 11194679.0
quietly summarize value if role == "WV_mwh2012"
scalar f1238 = r(sum)
display "WV_mwh_2012 = " %20.6f f1238
* f1239 = WV_mwh_2013; expected 11581825.01
quietly summarize value if role == "WV_mwh2013"
scalar f1239 = r(sum)
display "WV_mwh_2013 = " %20.6f f1239
* f1240 = WV_mwh_2014; expected 11990728.01
quietly summarize value if role == "WV_mwh2014"
scalar f1240 = r(sum)
display "WV_mwh_2014 = " %20.6f f1240
* f1241 = WV_mwh_2015; expected 11437451.0
quietly summarize value if role == "WV_mwh2015"
scalar f1241 = r(sum)
display "WV_mwh_2015 = " %20.6f f1241
* f1242 = WV_mwh_2016; expected 11375581.0
quietly summarize value if role == "WV_mwh2016"
scalar f1242 = r(sum)
display "WV_mwh_2016 = " %20.6f f1242
* f1243 = WV_mwh_2017; expected 10573463.01
quietly summarize value if role == "WV_mwh2017"
scalar f1243 = r(sum)
display "WV_mwh_2017 = " %20.6f f1243
* f1244 = WV_mwh_2018; expected 11679455.0
quietly summarize value if role == "WV_mwh2018"
scalar f1244 = r(sum)
display "WV_mwh_2018 = " %20.6f f1244
* f1245 = WV_mwh_2019; expected 11153219.01
quietly summarize value if role == "WV_mwh2019"
scalar f1245 = r(sum)
display "WV_mwh_2019 = " %20.6f f1245
* f1246 = WV_mwh_2020; expected 10877498.99
quietly summarize value if role == "WV_mwh2020"
scalar f1246 = r(sum)
display "WV_mwh_2020 = " %20.6f f1246
* f1247 = WV_mwh_2021; expected 11050705.02
quietly summarize value if role == "WV_mwh2021"
scalar f1247 = r(sum)
display "WV_mwh_2021 = " %20.6f f1247
* f1248 = WV_mwh_2022; expected 11136970.01
quietly summarize value if role == "WV_mwh2022"
scalar f1248 = r(sum)
display "WV_mwh_2022 = " %20.6f f1248
* f1249 = WV_mwh_2023; expected 10233824.01
quietly summarize value if role == "WV_mwh2023"
scalar f1249 = r(sum)
display "WV_mwh_2023 = " %20.6f f1249
* f1250 = WV_mwh_2024; expected 10674503.01
quietly summarize value if role == "WV_mwh2024"
scalar f1250 = r(sum)
display "WV_mwh_2024 = " %20.6f f1250
* f1251 = WV_mwh_2025; expected 11161711.01
quietly summarize value if role == "WV_mwh2025"
scalar f1251 = r(sum)
display "WV_mwh_2025 = " %20.6f f1251
* f1252 = WY_mwh_2001; expected 2145532.02
quietly summarize value if role == "WY_mwh2001"
scalar f1252 = r(sum)
display "WY_mwh_2001 = " %20.6f f1252
* f1253 = WY_mwh_2002; expected 2232285.02
quietly summarize value if role == "WY_mwh2002"
scalar f1253 = r(sum)
display "WY_mwh_2002 = " %20.6f f1253
* f1254 = WY_mwh_2003; expected 2286200.98
quietly summarize value if role == "WY_mwh2003"
scalar f1254 = r(sum)
display "WY_mwh_2003 = " %20.6f f1254
* f1255 = WY_mwh_2004; expected 2261814.0100000002
quietly summarize value if role == "WY_mwh2004"
scalar f1255 = r(sum)
display "WY_mwh_2004 = " %20.6f f1255
* f1256 = WY_mwh_2005; expected 2376532.01
quietly summarize value if role == "WY_mwh2005"
scalar f1256 = r(sum)
display "WY_mwh_2005 = " %20.6f f1256
* f1257 = WY_mwh_2006; expected 2467934.9899999998
quietly summarize value if role == "WY_mwh2006"
scalar f1257 = r(sum)
display "WY_mwh_2006 = " %20.6f f1257
* f1258 = WY_mwh_2007; expected 2592118.99
quietly summarize value if role == "WY_mwh2007"
scalar f1258 = r(sum)
display "WY_mwh_2007 = " %20.6f f1258
* f1259 = WY_mwh_2008; expected 2718705.01
quietly summarize value if role == "WY_mwh2008"
scalar f1259 = r(sum)
display "WY_mwh_2008 = " %20.6f f1259
* f1260 = WY_mwh_2009; expected 2719524.0
quietly summarize value if role == "WY_mwh2009"
scalar f1260 = r(sum)
display "WY_mwh_2009 = " %20.6f f1260
* f1261 = WY_mwh_2010; expected 2727200.99
quietly summarize value if role == "WY_mwh2010"
scalar f1261 = r(sum)
display "WY_mwh_2010 = " %20.6f f1261
* f1262 = WY_mwh_2011; expected 2802726.0
quietly summarize value if role == "WY_mwh2011"
scalar f1262 = r(sum)
display "WY_mwh_2011 = " %20.6f f1262
* f1263 = WY_mwh_2012; expected 2716527.99
quietly summarize value if role == "WY_mwh2012"
scalar f1263 = r(sum)
display "WY_mwh_2012 = " %20.6f f1263
* f1264 = WY_mwh_2013; expected 2829496.01
quietly summarize value if role == "WY_mwh2013"
scalar f1264 = r(sum)
display "WY_mwh_2013 = " %20.6f f1264
* f1265 = WY_mwh_2014; expected 2752313.02
quietly summarize value if role == "WY_mwh2014"
scalar f1265 = r(sum)
display "WY_mwh_2014 = " %20.6f f1265
* f1266 = WY_mwh_2015; expected 2676702.0
quietly summarize value if role == "WY_mwh2015"
scalar f1266 = r(sum)
display "WY_mwh_2015 = " %20.6f f1266
* f1267 = WY_mwh_2016; expected 2751073.01
quietly summarize value if role == "WY_mwh2016"
scalar f1267 = r(sum)
display "WY_mwh_2016 = " %20.6f f1267
* f1268 = WY_mwh_2017; expected 2772371.0100000002
quietly summarize value if role == "WY_mwh2017"
scalar f1268 = r(sum)
display "WY_mwh_2017 = " %20.6f f1268
* f1269 = WY_mwh_2018; expected 2748356.0
quietly summarize value if role == "WY_mwh2018"
scalar f1269 = r(sum)
display "WY_mwh_2018 = " %20.6f f1269
* f1270 = WY_mwh_2019; expected 2849378.0
quietly summarize value if role == "WY_mwh2019"
scalar f1270 = r(sum)
display "WY_mwh_2019 = " %20.6f f1270
* f1271 = WY_mwh_2020; expected 2879528.02
quietly summarize value if role == "WY_mwh2020"
scalar f1271 = r(sum)
display "WY_mwh_2020 = " %20.6f f1271
* f1272 = WY_mwh_2021; expected 2897498.02
quietly summarize value if role == "WY_mwh2021"
scalar f1272 = r(sum)
display "WY_mwh_2021 = " %20.6f f1272
* f1273 = WY_mwh_2022; expected 3008680.02
quietly summarize value if role == "WY_mwh2022"
scalar f1273 = r(sum)
display "WY_mwh_2022 = " %20.6f f1273
* f1274 = WY_mwh_2023; expected 2947863.0
quietly summarize value if role == "WY_mwh2023"
scalar f1274 = r(sum)
display "WY_mwh_2023 = " %20.6f f1274
* f1275 = WY_mwh_2024; expected 2968051.0
quietly summarize value if role == "WY_mwh2024"
scalar f1275 = r(sum)
display "WY_mwh_2024 = " %20.6f f1275
* f1276 = WY_mwh_2025; expected 2930750.99
quietly summarize value if role == "WY_mwh2025"
scalar f1276 = r(sum)
display "WY_mwh_2025 = " %20.6f f1276
* f1277 = seds_1990; expected 22.96
quietly summarize value if role == "seds1990"
assert r(N) == 1
scalar f1277 = r(mean)
display "seds_1990 = " %20.6f f1277
* f1278 = seds_1991; expected 23.57
quietly summarize value if role == "seds1991"
assert r(N) == 1
scalar f1278 = r(mean)
display "seds_1991 = " %20.6f f1278
* f1279 = seds_1992; expected 24.06
quietly summarize value if role == "seds1992"
assert r(N) == 1
scalar f1279 = r(mean)
display "seds_1992 = " %20.6f f1279
* f1280 = seds_1993; expected 24.4
quietly summarize value if role == "seds1993"
assert r(N) == 1
scalar f1280 = r(mean)
display "seds_1993 = " %20.6f f1280
* f1281 = seds_1994; expected 24.57
quietly summarize value if role == "seds1994"
assert r(N) == 1
scalar f1281 = r(mean)
display "seds_1994 = " %20.6f f1281
* f1282 = seds_1995; expected 24.63
quietly summarize value if role == "seds1995"
assert r(N) == 1
scalar f1282 = r(mean)
display "seds_1995 = " %20.6f f1282
* f1283 = seds_1996; expected 24.5
quietly summarize value if role == "seds1996"
assert r(N) == 1
scalar f1283 = r(mean)
display "seds_1996 = " %20.6f f1283
* f1284 = seds_1997; expected 24.71
quietly summarize value if role == "seds1997"
assert r(N) == 1
scalar f1284 = r(mean)
display "seds_1997 = " %20.6f f1284
* f1285 = seds_1998; expected 24.21
quietly summarize value if role == "seds1998"
assert r(N) == 1
scalar f1285 = r(mean)
display "seds_1998 = " %20.6f f1285
* f1286 = seds_1999; expected 23.93
quietly summarize value if role == "seds1999"
assert r(N) == 1
scalar f1286 = r(mean)
display "seds_1999 = " %20.6f f1286
* f1287 = seds_2000; expected 24.14
quietly summarize value if role == "seds2000"
assert r(N) == 1
scalar f1287 = r(mean)
display "seds_2000 = " %20.6f f1287
* f1288 = seds_2001; expected 25.16
quietly summarize value if role == "seds2001"
assert r(N) == 1
scalar f1288 = r(mean)
display "seds_2001 = " %20.6f f1288
* f1289 = seds_2002; expected 24.75
quietly summarize value if role == "seds2002"
assert r(N) == 1
scalar f1289 = r(mean)
display "seds_2002 = " %20.6f f1289
* f1290 = seds_2003; expected 25.56
quietly summarize value if role == "seds2003"
assert r(N) == 1
scalar f1290 = r(mean)
display "seds_2003 = " %20.6f f1290
* f1291 = seds_2004; expected 26.22
quietly summarize value if role == "seds2004"
assert r(N) == 1
scalar f1291 = r(mean)
display "seds_2004 = " %20.6f f1291
* f1292 = seds_2005; expected 27.68
quietly summarize value if role == "seds2005"
assert r(N) == 1
scalar f1292 = r(mean)
display "seds_2005 = " %20.6f f1292
* f1293 = seds_2006; expected 30.49
quietly summarize value if role == "seds2006"
assert r(N) == 1
scalar f1293 = r(mean)
display "seds_2006 = " %20.6f f1293
* f1294 = seds_2007; expected 31.22
quietly summarize value if role == "seds2007"
assert r(N) == 1
scalar f1294 = r(mean)
display "seds_2007 = " %20.6f f1294
* f1295 = seds_2008; expected 33.01
quietly summarize value if role == "seds2008"
assert r(N) == 1
scalar f1295 = r(mean)
display "seds_2008 = " %20.6f f1295
* f1296 = seds_2009; expected 33.73
quietly summarize value if role == "seds2009"
assert r(N) == 1
scalar f1296 = r(mean)
display "seds_2009 = " %20.6f f1296
* f1297 = seds_2010; expected 33.81
quietly summarize value if role == "seds2010"
assert r(N) == 1
scalar f1297 = r(mean)
display "seds_2010 = " %20.6f f1297
* f1298 = seds_2011; expected 34.34
quietly summarize value if role == "seds2011"
assert r(N) == 1
scalar f1298 = r(mean)
display "seds_2011 = " %20.6f f1298
* f1299 = seds_2012; expected 34.82
quietly summarize value if role == "seds2012"
assert r(N) == 1
scalar f1299 = r(mean)
display "seds_2012 = " %20.6f f1299
* f1300 = seds_2013; expected 35.54
quietly summarize value if role == "seds2013"
assert r(N) == 1
scalar f1300 = r(mean)
display "seds_2013 = " %20.6f f1300
* f1301 = seds_2014; expected 36.69
quietly summarize value if role == "seds2014"
assert r(N) == 1
scalar f1301 = r(mean)
display "seds_2014 = " %20.6f f1301
* f1302 = seds_2015; expected 37.08
quietly summarize value if role == "seds2015"
assert r(N) == 1
scalar f1302 = r(mean)
display "seds_2015 = " %20.6f f1302
* f1303 = seds_2016; expected 36.78
quietly summarize value if role == "seds2016"
assert r(N) == 1
scalar f1303 = r(mean)
display "seds_2016 = " %20.6f f1303
* f1304 = seds_2017; expected 37.77
quietly summarize value if role == "seds2017"
assert r(N) == 1
scalar f1304 = r(mean)
display "seds_2017 = " %20.6f f1304
* f1305 = seds_2018; expected 37.71
quietly summarize value if role == "seds2018"
assert r(N) == 1
scalar f1305 = r(mean)
display "seds_2018 = " %20.6f f1305
* f1306 = seds_2019; expected 38.14
quietly summarize value if role == "seds2019"
assert r(N) == 1
scalar f1306 = r(mean)
display "seds_2019 = " %20.6f f1306
* f1307 = seds_2020; expected 38.55
quietly summarize value if role == "seds2020"
assert r(N) == 1
scalar f1307 = r(mean)
display "seds_2020 = " %20.6f f1307
* f1308 = seds_2021; expected 40.03
quietly summarize value if role == "seds2021"
assert r(N) == 1
scalar f1308 = r(mean)
display "seds_2021 = " %20.6f f1308
* f1309 = seds_2022; expected 44.08
quietly summarize value if role == "seds2022"
assert r(N) == 1
scalar f1309 = r(mean)
display "seds_2022 = " %20.6f f1309
* f1310 = seds_2023; expected 46.89
quietly summarize value if role == "seds2023"
assert r(N) == 1
scalar f1310 = r(mean)
display "seds_2023 = " %20.6f f1310
* f1311 = seds_2024; expected 48.3
quietly summarize value if role == "seds2024"
assert r(N) == 1
scalar f1311 = r(mean)
display "seds_2024 = " %20.6f f1311
