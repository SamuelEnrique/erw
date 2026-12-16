* Reprint the figures of question q247 of chain 920 from q247.csv (Stata; not run here).
* How much does the country spend on energy for each American, every fuel and every use, and is it more than in 2001?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q247.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd_1990; expected 474652200000.0
quietly summarize value if role == "usd1990"
assert r(N) == 1
scalar f1 = r(mean)
display "usd_1990 = " %20.6f f1
* f2 = pop_1990; expected 249623000.0
quietly summarize value if role == "pop1990"
assert r(N) == 1
scalar f2 = r(mean)
display "pop_1990 = " %20.6f f2
* f3 = pp_1990; expected 1901.4762261490328
scalar f3 = f1/f2
display "pp_1990 = " %20.6f f3
* f4 = usd_1991; expected 472439600000.0
quietly summarize value if role == "usd1991"
assert r(N) == 1
scalar f4 = r(mean)
display "usd_1991 = " %20.6f f4
* f5 = pop_1991; expected 252981000.0
quietly summarize value if role == "pop1991"
assert r(N) == 1
scalar f5 = r(mean)
display "pop_1991 = " %20.6f f5
* f6 = pp_1991; expected 1867.4904439463833
scalar f6 = f4/f5
display "pp_1991 = " %20.6f f6
* f7 = usd_1992; expected 476845000000.0
quietly summarize value if role == "usd1992"
assert r(N) == 1
scalar f7 = r(mean)
display "usd_1992 = " %20.6f f7
* f8 = pop_1992; expected 256514000.0
quietly summarize value if role == "pop1992"
assert r(N) == 1
scalar f8 = r(mean)
display "pop_1992 = " %20.6f f8
* f9 = pp_1992; expected 1858.9433715118862
scalar f9 = f7/f8
display "pp_1992 = " %20.6f f9
* f10 = usd_1993; expected 492274600000.0
quietly summarize value if role == "usd1993"
assert r(N) == 1
scalar f10 = r(mean)
display "usd_1993 = " %20.6f f10
* f11 = pop_1993; expected 259919000.0
quietly summarize value if role == "pop1993"
assert r(N) == 1
scalar f11 = r(mean)
display "pop_1993 = " %20.6f f11
* f12 = pp_1993; expected 1893.9538856336012
scalar f12 = f10/f11
display "pp_1993 = " %20.6f f12
* f13 = usd_1994; expected 504856400000.0
quietly summarize value if role == "usd1994"
assert r(N) == 1
scalar f13 = r(mean)
display "usd_1994 = " %20.6f f13
* f14 = pop_1994; expected 263126000.0
quietly summarize value if role == "pop1994"
assert r(N) == 1
scalar f14 = r(mean)
display "pop_1994 = " %20.6f f14
* f15 = pp_1994; expected 1918.6868648480195
scalar f15 = f13/f14
display "pp_1994 = " %20.6f f15
* f16 = usd_1995; expected 514623500000.0
quietly summarize value if role == "usd1995"
assert r(N) == 1
scalar f16 = r(mean)
display "usd_1995 = " %20.6f f16
* f17 = pop_1995; expected 266278000.0
quietly summarize value if role == "pop1995"
assert r(N) == 1
scalar f17 = r(mean)
display "pop_1995 = " %20.6f f17
* f18 = pp_1995; expected 1932.6549696182185
scalar f18 = f16/f17
display "pp_1995 = " %20.6f f18
* f19 = usd_1996; expected 560292900000.0
quietly summarize value if role == "usd1996"
assert r(N) == 1
scalar f19 = r(mean)
display "usd_1996 = " %20.6f f19
* f20 = pop_1996; expected 269394000.0
quietly summarize value if role == "pop1996"
assert r(N) == 1
scalar f20 = r(mean)
display "pop_1996 = " %20.6f f20
* f21 = pp_1996; expected 2079.8269449208224
scalar f21 = f19/f20
display "pp_1996 = " %20.6f f21
* f22 = usd_1997; expected 567961800000.0
quietly summarize value if role == "usd1997"
assert r(N) == 1
scalar f22 = r(mean)
display "usd_1997 = " %20.6f f22
* f23 = pop_1997; expected 272647000.0
quietly summarize value if role == "pop1997"
assert r(N) == 1
scalar f23 = r(mean)
display "pop_1997 = " %20.6f f23
* f24 = pp_1997; expected 2083.1397374627263
scalar f24 = f22/f23
display "pp_1997 = " %20.6f f24
* f25 = usd_1998; expected 526282600000.0
quietly summarize value if role == "usd1998"
assert r(N) == 1
scalar f25 = r(mean)
display "usd_1998 = " %20.6f f25
* f26 = pop_1998; expected 275854000.0
quietly summarize value if role == "pop1998"
assert r(N) == 1
scalar f26 = r(mean)
display "pop_1998 = " %20.6f f26
* f27 = pp_1998; expected 1907.8302290341992
scalar f27 = f25/f26
display "pp_1998 = " %20.6f f27
* f28 = usd_1999; expected 558626700000.0
quietly summarize value if role == "usd1999"
assert r(N) == 1
scalar f28 = r(mean)
display "usd_1999 = " %20.6f f28
* f29 = pop_1999; expected 279040000.0
quietly summarize value if role == "pop1999"
assert r(N) == 1
scalar f29 = r(mean)
display "pop_1999 = " %20.6f f29
* f30 = pp_1999; expected 2001.9592173165138
scalar f30 = f28/f29
display "pp_1999 = " %20.6f f30
* f31 = usd_2000; expected 687710900000.0
quietly summarize value if role == "usd2000"
assert r(N) == 1
scalar f31 = r(mean)
display "usd_2000 = " %20.6f f31
* f32 = pop_2000; expected 282162000.0
quietly summarize value if role == "pop2000"
assert r(N) == 1
scalar f32 = r(mean)
display "pop_2000 = " %20.6f f32
* f33 = pp_2000; expected 2437.290988864553
scalar f33 = f31/f32
display "pp_2000 = " %20.6f f33
* f34 = usd_2001; expected 696242100000.0
quietly summarize value if role == "usd2001"
assert r(N) == 1
scalar f34 = r(mean)
display "usd_2001 = " %20.6f f34
* f35 = pop_2001; expected 284969000.0
quietly summarize value if role == "pop2001"
assert r(N) == 1
scalar f35 = r(mean)
display "pop_2001 = " %20.6f f35
* f36 = pp_2001; expected 2443.22049064986
scalar f36 = f34/f35
display "pp_2001 = " %20.6f f36
* f37 = usd_2002; expected 663964400000.0
quietly summarize value if role == "usd2002"
assert r(N) == 1
scalar f37 = r(mean)
display "usd_2002 = " %20.6f f37
* f38 = pop_2002; expected 287625000.0
quietly summarize value if role == "pop2002"
assert r(N) == 1
scalar f38 = r(mean)
display "pop_2002 = " %20.6f f38
* f39 = pp_2002; expected 2308.437722729248
scalar f39 = f37/f38
display "pp_2002 = " %20.6f f39
* f40 = usd_2003; expected 755070300000.0
quietly summarize value if role == "usd2003"
assert r(N) == 1
scalar f40 = r(mean)
display "usd_2003 = " %20.6f f40
* f41 = pop_2003; expected 290108000.0
quietly summarize value if role == "pop2003"
assert r(N) == 1
scalar f41 = r(mean)
display "pop_2003 = " %20.6f f41
* f42 = pp_2003; expected 2602.721400306093
scalar f42 = f40/f41
display "pp_2003 = " %20.6f f42
* f43 = usd_2004; expected 871210200000.0
quietly summarize value if role == "usd2004"
assert r(N) == 1
scalar f43 = r(mean)
display "usd_2004 = " %20.6f f43
* f44 = pop_2004; expected 292805000.0
quietly summarize value if role == "pop2004"
assert r(N) == 1
scalar f44 = r(mean)
display "pop_2004 = " %20.6f f44
* f45 = pp_2004; expected 2975.39386280972
scalar f45 = f43/f44
display "pp_2004 = " %20.6f f45
* f46 = usd_2005; expected 1045730400000.0
quietly summarize value if role == "usd2005"
assert r(N) == 1
scalar f46 = r(mean)
display "usd_2005 = " %20.6f f46
* f47 = pop_2005; expected 295517000.0
quietly summarize value if role == "pop2005"
assert r(N) == 1
scalar f47 = r(mean)
display "pop_2005 = " %20.6f f47
* f48 = pp_2005; expected 3538.647184425938
scalar f48 = f46/f47
display "pp_2005 = " %20.6f f48
* f49 = usd_2006; expected 1158820600000.0
quietly summarize value if role == "usd2006"
assert r(N) == 1
scalar f49 = r(mean)
display "usd_2006 = " %20.6f f49
* f50 = pop_2006; expected 298380000.0
quietly summarize value if role == "pop2006"
assert r(N) == 1
scalar f50 = r(mean)
display "pop_2006 = " %20.6f f50
* f51 = pp_2006; expected 3883.707353039748
scalar f51 = f49/f50
display "pp_2006 = " %20.6f f51
* f52 = usd_2007; expected 1233868700000.0
quietly summarize value if role == "usd2007"
assert r(N) == 1
scalar f52 = r(mean)
display "usd_2007 = " %20.6f f52
* f53 = pop_2007; expected 301231000.0
quietly summarize value if role == "pop2007"
assert r(N) == 1
scalar f53 = r(mean)
display "pop_2007 = " %20.6f f53
* f54 = pp_2007; expected 4096.088052026518
scalar f54 = f52/f53
display "pp_2007 = " %20.6f f54
* f55 = usd_2008; expected 1408759300000.0
quietly summarize value if role == "usd2008"
assert r(N) == 1
scalar f55 = r(mean)
display "usd_2008 = " %20.6f f55
* f56 = pop_2008; expected 304094000.0
quietly summarize value if role == "pop2008"
assert r(N) == 1
scalar f56 = r(mean)
display "pop_2008 = " %20.6f f56
* f57 = pp_2008; expected 4632.644182390971
scalar f57 = f55/f56
display "pp_2008 = " %20.6f f57
* f58 = usd_2009; expected 1066508700000.0
quietly summarize value if role == "usd2009"
assert r(N) == 1
scalar f58 = r(mean)
display "usd_2009 = " %20.6f f58
* f59 = pop_2009; expected 306772000.0
quietly summarize value if role == "pop2009"
assert r(N) == 1
scalar f59 = r(mean)
display "pop_2009 = " %20.6f f59
* f60 = pp_2009; expected 3476.5516409581055
scalar f60 = f58/f59
display "pp_2009 = " %20.6f f60
* f61 = usd_2010; expected 1214267200000.0
quietly summarize value if role == "usd2010"
assert r(N) == 1
scalar f61 = r(mean)
display "usd_2010 = " %20.6f f61
* f62 = pop_2010; expected 309327000.0
quietly summarize value if role == "pop2010"
assert r(N) == 1
scalar f62 = r(mean)
display "pop_2010 = " %20.6f f62
* f63 = pp_2010; expected 3925.513130117966
scalar f63 = f61/f62
display "pp_2010 = " %20.6f f63
* f64 = usd_2011; expected 1392401000000.0
quietly summarize value if role == "usd2011"
assert r(N) == 1
scalar f64 = r(mean)
display "usd_2011 = " %20.6f f64
* f65 = pop_2011; expected 311583000.0
quietly summarize value if role == "pop2011"
assert r(N) == 1
scalar f65 = r(mean)
display "pop_2011 = " %20.6f f65
* f66 = pp_2011; expected 4468.796436262569
scalar f66 = f64/f65
display "pp_2011 = " %20.6f f66
* f67 = usd_2012; expected 1355104400000.0
quietly summarize value if role == "usd2012"
assert r(N) == 1
scalar f67 = r(mean)
display "usd_2012 = " %20.6f f67
* f68 = pop_2012; expected 313878000.0
quietly summarize value if role == "pop2012"
assert r(N) == 1
scalar f68 = r(mean)
display "pop_2012 = " %20.6f f68
* f69 = pp_2012; expected 4317.296529224731
scalar f69 = f67/f68
display "pp_2012 = " %20.6f f69
* f70 = usd_2013; expected 1376256000000.0
quietly summarize value if role == "usd2013"
assert r(N) == 1
scalar f70 = r(mean)
display "usd_2013 = " %20.6f f70
* f71 = pop_2013; expected 316060000.0
quietly summarize value if role == "pop2013"
assert r(N) == 1
scalar f71 = r(mean)
display "pop_2013 = " %20.6f f71
* f72 = pp_2013; expected 4354.41371891413
scalar f72 = f70/f71
display "pp_2013 = " %20.6f f72
* f73 = usd_2014; expected 1395259800000.0
quietly summarize value if role == "usd2014"
assert r(N) == 1
scalar f73 = r(mean)
display "usd_2014 = " %20.6f f73
* f74 = pop_2014; expected 318386000.0
quietly summarize value if role == "pop2014"
assert r(N) == 1
scalar f74 = r(mean)
display "pop_2014 = " %20.6f f74
* f75 = pp_2014; expected 4382.290050441917
scalar f75 = f73/f74
display "pp_2014 = " %20.6f f75
* f76 = usd_2015; expected 1128336900000.0
quietly summarize value if role == "usd2015"
assert r(N) == 1
scalar f76 = r(mean)
display "usd_2015 = " %20.6f f76
* f77 = pop_2015; expected 320739000.0
quietly summarize value if role == "pop2015"
assert r(N) == 1
scalar f77 = r(mean)
display "pop_2015 = " %20.6f f77
* f78 = pp_2015; expected 3517.92859614827
scalar f78 = f76/f77
display "pp_2015 = " %20.6f f78
* f79 = usd_2016; expected 1038804800000.0
quietly summarize value if role == "usd2016"
assert r(N) == 1
scalar f79 = r(mean)
display "usd_2016 = " %20.6f f79
* f80 = pop_2016; expected 323072000.0
quietly summarize value if role == "pop2016"
assert r(N) == 1
scalar f80 = r(mean)
display "pop_2016 = " %20.6f f80
* f81 = pp_2016; expected 3215.3971870047544
scalar f81 = f79/f80
display "pp_2016 = " %20.6f f81
* f82 = usd_2017; expected 1136199300000.0
quietly summarize value if role == "usd2017"
assert r(N) == 1
scalar f82 = r(mean)
display "usd_2017 = " %20.6f f82
* f83 = pop_2017; expected 325122000.0
quietly summarize value if role == "pop2017"
assert r(N) == 1
scalar f83 = r(mean)
display "pop_2017 = " %20.6f f83
* f84 = pp_2017; expected 3494.6859947957996
scalar f84 = f82/f83
display "pp_2017 = " %20.6f f84
* f85 = usd_2018; expected 1271888800000.0
quietly summarize value if role == "usd2018"
assert r(N) == 1
scalar f85 = r(mean)
display "usd_2018 = " %20.6f f85
* f86 = pop_2018; expected 326838000.0
quietly summarize value if role == "pop2018"
assert r(N) == 1
scalar f86 = r(mean)
display "pop_2018 = " %20.6f f86
* f87 = pp_2018; expected 3891.4960928655787
scalar f87 = f85/f86
display "pp_2018 = " %20.6f f87
* f88 = usd_2019; expected 1223754500000.0
quietly summarize value if role == "usd2019"
assert r(N) == 1
scalar f88 = r(mean)
display "usd_2019 = " %20.6f f88
* f89 = pop_2019; expected 328330000.0
quietly summarize value if role == "pop2019"
assert r(N) == 1
scalar f89 = r(mean)
display "pop_2019 = " %20.6f f89
* f90 = pp_2019; expected 3727.2089056741693
scalar f90 = f88/f89
display "pp_2019 = " %20.6f f90
* f91 = usd_2020; expected 1007573500000.0
quietly summarize value if role == "usd2020"
assert r(N) == 1
scalar f91 = r(mean)
display "usd_2020 = " %20.6f f91
* f92 = pop_2020; expected 331578000.0
quietly summarize value if role == "pop2020"
assert r(N) == 1
scalar f92 = r(mean)
display "pop_2020 = " %20.6f f92
* f93 = pp_2020; expected 3038.722412222765
scalar f93 = f91/f92
display "pp_2020 = " %20.6f f93
* f94 = usd_2021; expected 1316788400000.0
quietly summarize value if role == "usd2021"
assert r(N) == 1
scalar f94 = r(mean)
display "usd_2021 = " %20.6f f94
* f95 = pop_2021; expected 332100000.0
quietly summarize value if role == "pop2021"
assert r(N) == 1
scalar f95 = r(mean)
display "pop_2021 = " %20.6f f95
* f96 = pp_2021; expected 3965.0358325805482
scalar f96 = f94/f95
display "pp_2021 = " %20.6f f96
* f97 = usd_2022; expected 1719511200000.0
quietly summarize value if role == "usd2022"
assert r(N) == 1
scalar f97 = r(mean)
display "usd_2022 = " %20.6f f97
* f98 = pop_2022; expected 333996000.0
quietly summarize value if role == "pop2022"
assert r(N) == 1
scalar f98 = r(mean)
display "pop_2022 = " %20.6f f98
* f99 = pp_2022; expected 5148.298782021341
scalar f99 = f97/f98
display "pp_2022 = " %20.6f f99
* f100 = usd_2023; expected 1568118500000.0
quietly summarize value if role == "usd2023"
assert r(N) == 1
scalar f100 = r(mean)
display "usd_2023 = " %20.6f f100
* f101 = pop_2023; expected 336755000.0
quietly summarize value if role == "pop2023"
assert r(N) == 1
scalar f101 = r(mean)
display "pop_2023 = " %20.6f f101
* f102 = pp_2023; expected 4656.555953141007
scalar f102 = f100/f101
display "pp_2023 = " %20.6f f102
* f103 = usd_2024; expected 1509651500000.0
quietly summarize value if role == "usd2024"
assert r(N) == 1
scalar f103 = r(mean)
display "usd_2024 = " %20.6f f103
* f104 = pop_2024; expected 340004000.0
quietly summarize value if role == "pop2024"
assert r(N) == 1
scalar f104 = r(mean)
display "pop_2024 = " %20.6f f104
* f105 = pp_2024; expected 4440.099234126657
scalar f105 = f103/f104
display "pp_2024 = " %20.6f f105
* f106 = pp_pct_2001; expected 81.73141765627783
scalar f106 = (f105/f36-1)*100
display "pp_pct_2001 = " %20.6f f106
