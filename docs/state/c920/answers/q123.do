* Reprint the figures of question q123 of chain 920 from q123.csv (Stata; not run here).
* Is gasoline cheaper at Christmas than in summer, year after year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q123.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = x1991; expected 1.0636666666666665
quietly summarize value if role == "x1991"
scalar f1 = r(mean)
display "x1991 = " %20.6f f1
* f2 = s1991; expected 1.1115384615384616
quietly summarize value if role == "s1991"
scalar f2 = r(mean)
display "s1991 = " %20.6f f2
* f3 = d1991; expected -4.306805074971177
scalar f3 = (f1/f2-1)*100
display "d1991 = " %20.6f f3
* f4 = x1992; expected 1.0715
quietly summarize value if role == "x1992"
scalar f4 = r(mean)
display "x1992 = " %20.6f f4
* f5 = s1992; expected 1.1342142857142856
quietly summarize value if role == "s1992"
scalar f5 = r(mean)
display "s1992 = " %20.6f f5
* f6 = d1992; expected -5.529315448076078
scalar f6 = (f4/f5-1)*100
display "d1992 = " %20.6f f6
* f7 = x1993; expected 1.001
quietly summarize value if role == "x1993"
scalar f7 = r(mean)
display "x1993 = " %20.6f f7
* f8 = s1993; expected 1.0775384615384616
quietly summarize value if role == "s1993"
scalar f8 = r(mean)
display "s1993 = " %20.6f f8
* f9 = d1993; expected -7.103083952027422
scalar f9 = (f7/f8-1)*100
display "d1993 = " %20.6f f9
* f10 = x1994; expected 1.0819999999999999
quietly summarize value if role == "x1994"
scalar f10 = r(mean)
display "x1994 = " %20.6f f10
* f11 = s1994; expected 1.1160769230769232
quietly summarize value if role == "s1994"
scalar f11 = r(mean)
display "s1994 = " %20.6f f11
* f12 = d1994; expected -3.0532772761734273
scalar f12 = (f10/f11-1)*100
display "d1994 = " %20.6f f12
* f13 = x1995; expected 1.08
quietly summarize value if role == "x1995"
scalar f13 = r(mean)
display "x1995 = " %20.6f f13
* f14 = s1995; expected 1.1560000000000001
quietly summarize value if role == "s1995"
scalar f14 = r(mean)
display "s1995 = " %20.6f f14
* f15 = d1995; expected -6.57439446366782
scalar f15 = (f13/f14-1)*100
display "d1995 = " %20.6f f15
* f16 = x1996; expected 1.2313333333333334
quietly summarize value if role == "x1996"
scalar f16 = r(mean)
display "x1996 = " %20.6f f16
* f17 = s1996; expected 1.2304615384615385
quietly summarize value if role == "s1996"
scalar f17 = r(mean)
display "s1996 = " %20.6f f17
* f18 = d1996; expected 0.07085104609485526
scalar f18 = (f16/f17-1)*100
display "d1996 = " %20.6f f18
* f19 = x1997; expected 1.1213333333333333
quietly summarize value if role == "x1997"
scalar f19 = r(mean)
display "x1997 = " %20.6f f19
* f20 = s1997; expected 1.1983846153846154
quietly summarize value if role == "s1997"
scalar f20 = r(mean)
display "s1997 = " %20.6f f20
* f21 = d1997; expected -6.429595395511056
scalar f21 = (f19/f20-1)*100
display "d1997 = " %20.6f f21
* f22 = x1998; expected 0.9405
quietly summarize value if role == "x1998"
scalar f22 = r(mean)
display "x1998 = " %20.6f f22
* f23 = s1998; expected 1.0480714285714285
quietly summarize value if role == "s1998"
scalar f23 = r(mean)
display "s1998 = " %20.6f f23
* f24 = d1998; expected -10.26374974442854
scalar f24 = (f22/f23-1)*100
display "d1998 = " %20.6f f24
* f25 = x1999; expected 1.271
quietly summarize value if role == "x1999"
scalar f25 = r(mean)
display "x1999 = " %20.6f f25
* f26 = s1999; expected 1.1685384615384615
quietly summarize value if role == "s1999"
scalar f26 = r(mean)
display "s1999 = " %20.6f f26
* f27 = d1999; expected 8.768349680732012
scalar f27 = (f25/f26-1)*100
display "d1999 = " %20.6f f27
* f28 = x2000; expected 1.418
quietly summarize value if role == "x2000"
scalar f28 = r(mean)
display "x2000 = " %20.6f f28
* f29 = s2000; expected 1.5496923076923077
quietly summarize value if role == "s2000"
scalar f29 = r(mean)
display "s2000 = " %20.6f f29
* f30 = d2000; expected -8.497964856547213
scalar f30 = (f28/f29-1)*100
display "d2000 = " %20.6f f30
* f31 = x2001; expected 1.0756666666666668
quietly summarize value if role == "x2001"
scalar f31 = r(mean)
display "x2001 = " %20.6f f31
* f32 = s2001; expected 1.480846153846154
quietly summarize value if role == "s2001"
scalar f32 = r(mean)
display "s2001 = " %20.6f f32
* f33 = d2001; expected -27.361349193981265
scalar f33 = (f31/f32-1)*100
display "d2001 = " %20.6f f33
* f34 = x2002; expected 1.4016666666666666
quietly summarize value if role == "x2002"
scalar f34 = r(mean)
display "x2002 = " %20.6f f34
* f35 = s2002; expected 1.392076923076923
quietly summarize value if role == "s2002"
scalar f35 = r(mean)
display "s2002 = " %20.6f f35
* f36 = d2002; expected 0.6888802932346172
scalar f36 = (f34/f35-1)*100
display "d2002 = " %20.6f f36
* f37 = x2003; expected 1.476
quietly summarize value if role == "x2003"
scalar f37 = r(mean)
display "x2003 = " %20.6f f37
* f38 = s2003; expected 1.5380769230769231
quietly summarize value if role == "s2003"
scalar f38 = r(mean)
display "s2003 = " %20.6f f38
* f39 = d2003; expected -4.036009002250562
scalar f39 = (f37/f38-1)*100
display "d2003 = " %20.6f f39
* f40 = x2004; expected 1.803
quietly summarize value if role == "x2004"
scalar f40 = r(mean)
display "x2004 = " %20.6f f40
* f41 = s2004; expected 1.9163076923076923
quietly summarize value if role == "s2004"
scalar f41 = r(mean)
display "s2004 = " %20.6f f41
* f42 = d2004; expected -5.912813102119463
scalar f42 = (f40/f41-1)*100
display "d2004 = " %20.6f f42
* f43 = x2005; expected 2.2039999999999997
quietly summarize value if role == "x2005"
scalar f43 = r(mean)
display "x2005 = " %20.6f f43
* f44 = s2005; expected 2.324076923076923
quietly summarize value if role == "s2005"
scalar f44 = r(mean)
display "s2005 = " %20.6f f44
* f45 = d2005; expected -5.166650117499105
scalar f45 = (f43/f44-1)*100
display "d2005 = " %20.6f f45
* f46 = x2006; expected 2.3305
quietly summarize value if role == "x2006"
scalar f46 = r(mean)
display "x2006 = " %20.6f f46
* f47 = s2006; expected 2.942153846153846
quietly summarize value if role == "s2006"
scalar f47 = r(mean)
display "s2006 = " %20.6f f47
* f48 = d2006; expected -20.789322317506798
scalar f48 = (f46/f47-1)*100
display "d2006 = " %20.6f f48
* f49 = x2007; expected 3.0103333333333335
quietly summarize value if role == "x2007"
scalar f49 = r(mean)
display "x2007 = " %20.6f f49
* f50 = s2007; expected 2.9376923076923074
quietly summarize value if role == "s2007"
scalar f50 = r(mean)
display "s2007 = " %20.6f f50
* f51 = d2007; expected 2.4727240988042354
scalar f51 = (f49/f50-1)*100
display "d2007 = " %20.6f f51
* f52 = x2008; expected 1.6416666666666666
quietly summarize value if role == "x2008"
scalar f52 = r(mean)
display "x2008 = " %20.6f f52
* f53 = s2008; expected 3.9716153846153848
quietly summarize value if role == "s2008"
scalar f53 = r(mean)
display "s2008 = " %20.6f f53
* f54 = d2008; expected -58.66501391283015
scalar f54 = (f52/f53-1)*100
display "d2008 = " %20.6f f54
* f55 = x2009; expected 2.598
quietly summarize value if role == "x2009"
scalar f55 = r(mean)
display "x2009 = " %20.6f f55
* f56 = s2009; expected 2.5957857142857144
quietly summarize value if role == "s2009"
scalar f56 = r(mean)
display "s2009 = " %20.6f f56
* f57 = d2009; expected 0.08530310118046724
scalar f57 = (f55/f56-1)*100
display "d2009 = " %20.6f f57
* f58 = x2010; expected 3.0170000000000003
quietly summarize value if role == "x2010"
scalar f58 = r(mean)
display "x2010 = " %20.6f f58
* f59 = s2010; expected 2.73
quietly summarize value if role == "s2010"
scalar f59 = r(mean)
display "s2010 = " %20.6f f59
* f60 = d2010; expected 10.51282051282052
scalar f60 = (f58/f59-1)*100
display "d2010 = " %20.6f f60
* f61 = x2011; expected 3.2435
quietly summarize value if role == "x2011"
scalar f61 = r(mean)
display "x2011 = " %20.6f f61
* f62 = s2011; expected 3.6552307692307693
quietly summarize value if role == "s2011"
scalar f62 = r(mean)
display "s2011 = " %20.6f f62
* f63 = d2011; expected -11.264152531672211
scalar f63 = (f61/f62-1)*100
display "d2011 = " %20.6f f63
* f64 = x2012; expected 3.269666666666667
quietly summarize value if role == "x2012"
scalar f64 = r(mean)
display "x2012 = " %20.6f f64
* f65 = s2012; expected 3.556692307692308
quietly summarize value if role == "s2012"
scalar f65 = r(mean)
display "s2012 = " %20.6f f65
* f66 = d2012; expected -8.07001607659089
scalar f66 = (f64/f65-1)*100
display "d2012 = " %20.6f f66
* f67 = x2013; expected 3.280333333333333
quietly summarize value if role == "x2013"
scalar f67 = r(mean)
display "x2013 = " %20.6f f67
* f68 = s2013; expected 3.596461538461538
quietly summarize value if role == "s2013"
scalar f68 = r(mean)
display "s2013 = " %20.6f f68
* f69 = d2013; expected -8.789978754046002
scalar f69 = (f67/f68-1)*100
display "d2013 = " %20.6f f69
* f70 = x2014; expected 2.4186666666666667
quietly summarize value if role == "x2014"
scalar f70 = r(mean)
display "x2014 = " %20.6f f70
* f71 = s2014; expected 3.603769230769231
quietly summarize value if role == "s2014"
scalar f71 = r(mean)
display "s2014 = " %20.6f f71
* f72 = d2014; expected -32.88508470476069
scalar f72 = (f70/f71-1)*100
display "d2014 = " %20.6f f72
* f73 = x2015; expected 2.03
quietly summarize value if role == "x2015"
scalar f73 = r(mean)
display "x2015 = " %20.6f f73
* f74 = s2015; expected 2.7402142857142855
quietly summarize value if role == "s2015"
scalar f74 = r(mean)
display "s2015 = " %20.6f f74
* f75 = d2015; expected -25.91820243463754
scalar f75 = (f73/f74-1)*100
display "d2015 = " %20.6f f75
* f76 = x2016; expected 2.2865
quietly summarize value if role == "x2016"
scalar f76 = r(mean)
display "x2016 = " %20.6f f76
* f77 = s2016; expected 2.2543076923076923
quietly summarize value if role == "s2016"
scalar f77 = r(mean)
display "s2016 = " %20.6f f77
* f78 = d2016; expected 1.4280352146318176
scalar f78 = (f76/f77-1)*100
display "d2016 = " %20.6f f78
* f79 = x2017; expected 2.4610000000000003
quietly summarize value if role == "x2017"
scalar f79 = r(mean)
display "x2017 = " %20.6f f79
* f80 = s2017; expected 2.3389230769230767
quietly summarize value if role == "s2017"
scalar f80 = r(mean)
display "s2017 = " %20.6f f80
* f81 = d2017; expected 5.219364599092313
scalar f81 = (f79/f80-1)*100
display "d2017 = " %20.6f f81
* f82 = x2018; expected 2.3186666666666667
quietly summarize value if role == "x2018"
scalar f82 = r(mean)
display "x2018 = " %20.6f f82
* f83 = s2018; expected 2.857615384615385
quietly summarize value if role == "s2018"
scalar f83 = r(mean)
display "s2018 = " %20.6f f83
* f84 = d2018; expected -18.860085960142502
scalar f84 = (f82/f83-1)*100
display "d2018 = " %20.6f f84
* f85 = x2019; expected 2.5463333333333336
quietly summarize value if role == "x2019"
scalar f85 = r(mean)
display "x2019 = " %20.6f f85
* f86 = s2019; expected 2.695923076923077
quietly summarize value if role == "s2019"
scalar f86 = r(mean)
display "s2019 = " %20.6f f86
* f87 = d2019; expected -5.548739311971529
scalar f87 = (f85/f86-1)*100
display "d2019 = " %20.6f f87
* f88 = x2020; expected 2.2335000000000003
quietly summarize value if role == "x2020"
scalar f88 = r(mean)
display "x2020 = " %20.6f f88
* f89 = s2020; expected 2.146857142857143
quietly summarize value if role == "s2020"
scalar f89 = r(mean)
display "s2020 = " %20.6f f89
* f90 = d2020; expected 4.0357998402981154
scalar f90 = (f88/f89-1)*100
display "d2020 = " %20.6f f90
* f91 = x2021; expected 3.285
quietly summarize value if role == "x2021"
scalar f91 = r(mean)
display "x2021 = " %20.6f f91
* f92 = s2021; expected 3.122153846153846
quietly summarize value if role == "s2021"
scalar f92 = r(mean)
display "s2021 = " %20.6f f92
* f93 = d2021; expected 5.215827338129508
scalar f93 = (f91/f92-1)*100
display "d2021 = " %20.6f f93
* f94 = x2022; expected 3.1055
quietly summarize value if role == "x2022"
scalar f94 = r(mean)
display "x2022 = " %20.6f f94
* f95 = s2022; expected 4.448307692307693
quietly summarize value if role == "s2022"
scalar f95 = r(mean)
display "s2022 = " %20.6f f95
* f96 = d2022; expected -30.186933665352434
scalar f96 = (f94/f95-1)*100
display "d2022 = " %20.6f f96
* f97 = x2023; expected 3.0845000000000002
quietly summarize value if role == "x2023"
scalar f97 = r(mean)
display "x2023 = " %20.6f f97
* f98 = s2023; expected 3.663692307692308
quietly summarize value if role == "s2023"
scalar f98 = r(mean)
display "s2023 = " %20.6f f98
* f99 = d2023; expected -15.80897791215251
scalar f99 = (f97/f98-1)*100
display "d2023 = " %20.6f f99
* f100 = x2024; expected 3.015333333333333
quietly summarize value if role == "x2024"
scalar f100 = r(mean)
display "x2024 = " %20.6f f100
* f101 = s2024; expected 3.4456923076923074
quietly summarize value if role == "s2024"
scalar f101 = r(mean)
display "s2024 = " %20.6f f101
* f102 = d2024; expected -12.489767974877585
scalar f102 = (f100/f101-1)*100
display "d2024 = " %20.6f f102
* f103 = x2025; expected 2.849
quietly summarize value if role == "x2025"
scalar f103 = r(mean)
display "x2025 = " %20.6f f103
* f104 = s2025; expected 3.136923076923077
quietly summarize value if role == "s2025"
scalar f104 = r(mean)
display "s2025 = " %20.6f f104
* f105 = d2025; expected -9.17851888180481
scalar f105 = (f103/f104-1)*100
display "d2025 = " %20.6f f105
