* Reprint the figures of question q291 of chain 920 from q291.csv (Stata; not run here).
* In how many years since 2001 did American homes buy less electricity than the year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q291.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_2001; expected 1201606592.99
quietly summarize value if role == "s2001"
scalar f1 = r(sum)
display "mwh_2001 = " %20.6f f1
* f2 = mwh_2002; expected 1265179869.0
quietly summarize value if role == "s2002"
scalar f2 = r(sum)
display "mwh_2002 = " %20.6f f2
* f3 = mwh_2003; expected 1275823910.0
quietly summarize value if role == "s2003"
scalar f3 = r(sum)
display "mwh_2003 = " %20.6f f3
* f4 = mwh_2004; expected 1291981578.0
quietly summarize value if role == "s2004"
scalar f4 = r(sum)
display "mwh_2004 = " %20.6f f4
* f5 = mwh_2005; expected 1359227107.01
quietly summarize value if role == "s2005"
scalar f5 = r(sum)
display "mwh_2005 = " %20.6f f5
* f6 = mwh_2006; expected 1351520036.0
quietly summarize value if role == "s2006"
scalar f6 = r(sum)
display "mwh_2006 = " %20.6f f6
* f7 = mwh_2007; expected 1392240996.01
quietly summarize value if role == "s2007"
scalar f7 = r(sum)
display "mwh_2007 = " %20.6f f7
* f8 = mwh_2008; expected 1380661744.95
quietly summarize value if role == "s2008"
scalar f8 = r(sum)
display "mwh_2008 = " %20.6f f8
* f9 = mwh_2009; expected 1364758152.98
quietly summarize value if role == "s2009"
scalar f9 = r(sum)
display "mwh_2009 = " %20.6f f9
* f10 = mwh_2010; expected 1445708402.93
quietly summarize value if role == "s2010"
scalar f10 = r(sum)
display "mwh_2010 = " %20.6f f10
* f11 = mwh_2011; expected 1422801093.0
quietly summarize value if role == "s2011"
scalar f11 = r(sum)
display "mwh_2011 = " %20.6f f11
* f12 = mwh_2012; expected 1374514707.97
quietly summarize value if role == "s2012"
scalar f12 = r(sum)
display "mwh_2012 = " %20.6f f12
* f13 = mwh_2013; expected 1394812128.93
quietly summarize value if role == "s2013"
scalar f13 = r(sum)
display "mwh_2013 = " %20.6f f13
* f14 = mwh_2014; expected 1407208311.0
quietly summarize value if role == "s2014"
scalar f14 = r(sum)
display "mwh_2014 = " %20.6f f14
* f15 = mwh_2015; expected 1404096498.74
quietly summarize value if role == "s2015"
scalar f15 = r(sum)
display "mwh_2015 = " %20.6f f15
* f16 = mwh_2016; expected 1411058153.0
quietly summarize value if role == "s2016"
scalar f16 = r(sum)
display "mwh_2016 = " %20.6f f16
* f17 = mwh_2017; expected 1378647742.1
quietly summarize value if role == "s2017"
scalar f17 = r(sum)
display "mwh_2017 = " %20.6f f17
* f18 = mwh_2018; expected 1469093058.95
quietly summarize value if role == "s2018"
scalar f18 = r(sum)
display "mwh_2018 = " %20.6f f18
* f19 = mwh_2019; expected 1440288909.0
quietly summarize value if role == "s2019"
scalar f19 = r(sum)
display "mwh_2019 = " %20.6f f19
* f20 = mwh_2020; expected 1464605045.79
quietly summarize value if role == "s2020"
scalar f20 = r(sum)
display "mwh_2020 = " %20.6f f20
* f21 = mwh_2021; expected 1470486882.06
quietly summarize value if role == "s2021"
scalar f21 = r(sum)
display "mwh_2021 = " %20.6f f21
* f22 = mwh_2022; expected 1509233162.35
quietly summarize value if role == "s2022"
scalar f22 = r(sum)
display "mwh_2022 = " %20.6f f22
* f23 = mwh_2023; expected 1450025183.91
quietly summarize value if role == "s2023"
scalar f23 = r(sum)
display "mwh_2023 = " %20.6f f23
* f24 = mwh_2024; expected 1482873585.88
quietly summarize value if role == "s2024"
scalar f24 = r(sum)
display "mwh_2024 = " %20.6f f24
* f25 = mwh_2025; expected 1519150969.1
quietly summarize value if role == "s2025"
scalar f25 = r(sum)
display "mwh_2025 = " %20.6f f25
* f26 = chg_2002; expected 5.290689680039828
scalar f26 = (f2/f1-1)*100
display "chg_2002 = " %20.6f f26
* f27 = chg_2003; expected 0.8413065415286081
scalar f27 = (f3/f2-1)*100
display "chg_2003 = " %20.6f f27
* f28 = chg_2004; expected 1.2664496936728442
scalar f28 = (f4/f3-1)*100
display "chg_2004 = " %20.6f f28
* f29 = chg_2005; expected 5.2048365205095815
scalar f29 = (f5/f4-1)*100
display "chg_2005 = " %20.6f f29
* f30 = chg_2006; expected -0.5670186365657304
scalar f30 = (f6/f5-1)*100
display "chg_2006 = " %20.6f f30
* f31 = chg_2007; expected 3.012974941201696
scalar f31 = (f7/f6-1)*100
display "chg_2007 = " %20.6f f31
* f32 = chg_2008; expected -0.831698757124999
scalar f32 = (f8/f7-1)*100
display "chg_2008 = " %20.6f f32
* f33 = chg_2009; expected -1.1518818442076806
scalar f33 = (f9/f8-1)*100
display "chg_2009 = " %20.6f f33
* f34 = chg_2010; expected 5.93147216400518
scalar f34 = (f10/f9-1)*100
display "chg_2010 = " %20.6f f34
* f35 = chg_2011; expected -1.5845041699677487
scalar f35 = (f11/f10-1)*100
display "chg_2011 = " %20.6f f35
* f36 = chg_2012; expected -3.393755126247988
scalar f36 = (f12/f11-1)*100
display "chg_2012 = " %20.6f f36
* f37 = chg_2013; expected 1.4766972548425406
scalar f37 = (f13/f12-1)*100
display "chg_2013 = " %20.6f f37
* f38 = chg_2014; expected 0.8887348921685634
scalar f38 = (f14/f13-1)*100
display "chg_2014 = " %20.6f f38
* f39 = chg_2015; expected -0.22113373234617928
scalar f39 = (f15/f14-1)*100
display "chg_2015 = " %20.6f f39
* f40 = chg_2016; expected 0.4958102428321176
scalar f40 = (f16/f15-1)*100
display "chg_2016 = " %20.6f f40
* f41 = chg_2017; expected -2.2968869731621933
scalar f41 = (f17/f16-1)*100
display "chg_2017 = " %20.6f f41
* f42 = chg_2018; expected 6.560437020136201
scalar f42 = (f18/f17-1)*100
display "chg_2018 = " %20.6f f42
* f43 = chg_2019; expected -1.9606756545829107
scalar f43 = (f19/f18-1)*100
display "chg_2019 = " %20.6f f43
* f44 = chg_2020; expected 1.6882818883110495
scalar f44 = (f20/f19-1)*100
display "chg_2020 = " %20.6f f44
* f45 = chg_2021; expected 0.40159879872783133
scalar f45 = (f21/f20-1)*100
display "chg_2021 = " %20.6f f45
* f46 = chg_2022; expected 2.6349286595280796
scalar f46 = (f22/f21-1)*100
display "chg_2022 = " %20.6f f46
* f47 = chg_2023; expected -3.923050454828869
scalar f47 = (f23/f22-1)*100
display "chg_2023 = " %20.6f f47
* f48 = chg_2024; expected 2.2653676870234785
scalar f48 = (f24/f23-1)*100
display "chg_2024 = " %20.6f f48
* f49 = chg_2025; expected 2.446424534460312
scalar f49 = (f25/f24-1)*100
display "chg_2025 = " %20.6f f49
* f50 = mwh_2026p; expected 1204880777.0
quietly summarize value if role == "s26p"
scalar f50 = r(sum)
display "mwh_2026p = " %20.6f f50
* f51 = mwh_2025p; expected 1179674807.15
quietly summarize value if role == "s25p"
scalar f51 = r(sum)
display "mwh_2025p = " %20.6f f51
* f52 = chg_2026p; expected 2.1366879836058894
scalar f52 = (f50/f51-1)*100
display "chg_2026p = " %20.6f f52
* f53 = chg_all; expected 26.42665061614242
scalar f53 = (f25/f1-1)*100
display "chg_all = " %20.6f f53
