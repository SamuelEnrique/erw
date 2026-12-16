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
* f26 = seds_1990; expected 22.96
quietly summarize value if role == "seds1990"
assert r(N) == 1
scalar f26 = r(mean)
display "seds_1990 = " %20.6f f26
* f27 = seds_1991; expected 23.57
quietly summarize value if role == "seds1991"
assert r(N) == 1
scalar f27 = r(mean)
display "seds_1991 = " %20.6f f27
* f28 = seds_1992; expected 24.06
quietly summarize value if role == "seds1992"
assert r(N) == 1
scalar f28 = r(mean)
display "seds_1992 = " %20.6f f28
* f29 = seds_1993; expected 24.4
quietly summarize value if role == "seds1993"
assert r(N) == 1
scalar f29 = r(mean)
display "seds_1993 = " %20.6f f29
* f30 = seds_1994; expected 24.57
quietly summarize value if role == "seds1994"
assert r(N) == 1
scalar f30 = r(mean)
display "seds_1994 = " %20.6f f30
* f31 = seds_1995; expected 24.63
quietly summarize value if role == "seds1995"
assert r(N) == 1
scalar f31 = r(mean)
display "seds_1995 = " %20.6f f31
* f32 = seds_1996; expected 24.5
quietly summarize value if role == "seds1996"
assert r(N) == 1
scalar f32 = r(mean)
display "seds_1996 = " %20.6f f32
* f33 = seds_1997; expected 24.71
quietly summarize value if role == "seds1997"
assert r(N) == 1
scalar f33 = r(mean)
display "seds_1997 = " %20.6f f33
* f34 = seds_1998; expected 24.21
quietly summarize value if role == "seds1998"
assert r(N) == 1
scalar f34 = r(mean)
display "seds_1998 = " %20.6f f34
* f35 = seds_1999; expected 23.93
quietly summarize value if role == "seds1999"
assert r(N) == 1
scalar f35 = r(mean)
display "seds_1999 = " %20.6f f35
* f36 = seds_2000; expected 24.14
quietly summarize value if role == "seds2000"
assert r(N) == 1
scalar f36 = r(mean)
display "seds_2000 = " %20.6f f36
* f37 = seds_2001; expected 25.16
quietly summarize value if role == "seds2001"
assert r(N) == 1
scalar f37 = r(mean)
display "seds_2001 = " %20.6f f37
* f38 = seds_2002; expected 24.75
quietly summarize value if role == "seds2002"
assert r(N) == 1
scalar f38 = r(mean)
display "seds_2002 = " %20.6f f38
* f39 = seds_2003; expected 25.56
quietly summarize value if role == "seds2003"
assert r(N) == 1
scalar f39 = r(mean)
display "seds_2003 = " %20.6f f39
* f40 = seds_2004; expected 26.22
quietly summarize value if role == "seds2004"
assert r(N) == 1
scalar f40 = r(mean)
display "seds_2004 = " %20.6f f40
* f41 = seds_2005; expected 27.68
quietly summarize value if role == "seds2005"
assert r(N) == 1
scalar f41 = r(mean)
display "seds_2005 = " %20.6f f41
* f42 = seds_2006; expected 30.49
quietly summarize value if role == "seds2006"
assert r(N) == 1
scalar f42 = r(mean)
display "seds_2006 = " %20.6f f42
* f43 = seds_2007; expected 31.22
quietly summarize value if role == "seds2007"
assert r(N) == 1
scalar f43 = r(mean)
display "seds_2007 = " %20.6f f43
* f44 = seds_2008; expected 33.01
quietly summarize value if role == "seds2008"
assert r(N) == 1
scalar f44 = r(mean)
display "seds_2008 = " %20.6f f44
* f45 = seds_2009; expected 33.73
quietly summarize value if role == "seds2009"
assert r(N) == 1
scalar f45 = r(mean)
display "seds_2009 = " %20.6f f45
* f46 = seds_2010; expected 33.81
quietly summarize value if role == "seds2010"
assert r(N) == 1
scalar f46 = r(mean)
display "seds_2010 = " %20.6f f46
* f47 = seds_2011; expected 34.34
quietly summarize value if role == "seds2011"
assert r(N) == 1
scalar f47 = r(mean)
display "seds_2011 = " %20.6f f47
* f48 = seds_2012; expected 34.82
quietly summarize value if role == "seds2012"
assert r(N) == 1
scalar f48 = r(mean)
display "seds_2012 = " %20.6f f48
* f49 = seds_2013; expected 35.54
quietly summarize value if role == "seds2013"
assert r(N) == 1
scalar f49 = r(mean)
display "seds_2013 = " %20.6f f49
* f50 = seds_2014; expected 36.69
quietly summarize value if role == "seds2014"
assert r(N) == 1
scalar f50 = r(mean)
display "seds_2014 = " %20.6f f50
* f51 = seds_2015; expected 37.08
quietly summarize value if role == "seds2015"
assert r(N) == 1
scalar f51 = r(mean)
display "seds_2015 = " %20.6f f51
* f52 = seds_2016; expected 36.78
quietly summarize value if role == "seds2016"
assert r(N) == 1
scalar f52 = r(mean)
display "seds_2016 = " %20.6f f52
* f53 = seds_2017; expected 37.77
quietly summarize value if role == "seds2017"
assert r(N) == 1
scalar f53 = r(mean)
display "seds_2017 = " %20.6f f53
* f54 = seds_2018; expected 37.71
quietly summarize value if role == "seds2018"
assert r(N) == 1
scalar f54 = r(mean)
display "seds_2018 = " %20.6f f54
* f55 = seds_2019; expected 38.14
quietly summarize value if role == "seds2019"
assert r(N) == 1
scalar f55 = r(mean)
display "seds_2019 = " %20.6f f55
* f56 = seds_2020; expected 38.55
quietly summarize value if role == "seds2020"
assert r(N) == 1
scalar f56 = r(mean)
display "seds_2020 = " %20.6f f56
* f57 = seds_2021; expected 40.03
quietly summarize value if role == "seds2021"
assert r(N) == 1
scalar f57 = r(mean)
display "seds_2021 = " %20.6f f57
* f58 = seds_2022; expected 44.08
quietly summarize value if role == "seds2022"
assert r(N) == 1
scalar f58 = r(mean)
display "seds_2022 = " %20.6f f58
* f59 = seds_2023; expected 46.89
quietly summarize value if role == "seds2023"
assert r(N) == 1
scalar f59 = r(mean)
display "seds_2023 = " %20.6f f59
* f60 = seds_2024; expected 48.3
quietly summarize value if role == "seds2024"
assert r(N) == 1
scalar f60 = r(mean)
display "seds_2024 = " %20.6f f60
