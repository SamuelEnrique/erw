* Reprint the figures of question q638 of chain 920 from q638.csv (Stata; not run here).
* How much of Liechtenstein's electricity does it make itself?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q638.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = g1985; expected 48878.0
quietly summarize value if role == "gen1985"
assert r(N) == 1
scalar f1 = r(mean)
display "g1985 = " %20.6f f1
* f2 = c1985; expected 172982.0
quietly summarize value if role == "con1985"
assert r(N) == 1
scalar f2 = r(mean)
display "c1985 = " %20.6f f2
* f3 = own_share_pct_1985; expected 28.256119133782704
scalar f3 = f1/f2*100
display "own_share_pct_1985 = " %20.6f f3
* f4 = g1986; expected 44351.0
quietly summarize value if role == "gen1986"
assert r(N) == 1
scalar f4 = r(mean)
display "g1986 = " %20.6f f4
* f5 = c1986; expected 183170.0
quietly summarize value if role == "con1986"
assert r(N) == 1
scalar f5 = r(mean)
display "c1986 = " %20.6f f5
* f6 = own_share_pct_1986; expected 24.213026150570506
scalar f6 = f4/f5*100
display "own_share_pct_1986 = " %20.6f f6
* f7 = g1987; expected 48776.0
quietly summarize value if role == "gen1987"
assert r(N) == 1
scalar f7 = r(mean)
display "g1987 = " %20.6f f7
* f8 = c1987; expected 196823.0
quietly summarize value if role == "con1987"
assert r(N) == 1
scalar f8 = r(mean)
display "c1987 = " %20.6f f8
* f9 = own_share_pct_1987; expected 24.78165661533459
scalar f9 = f7/f8*100
display "own_share_pct_1987 = " %20.6f f9
* f10 = g1988; expected 61133.0
quietly summarize value if role == "gen1988"
assert r(N) == 1
scalar f10 = r(mean)
display "g1988 = " %20.6f f10
* f11 = c1988; expected 204672.0
quietly summarize value if role == "con1988"
assert r(N) == 1
scalar f11 = r(mean)
display "c1988 = " %20.6f f11
* f12 = own_share_pct_1988; expected 29.868765634771734
scalar f12 = f10/f11*100
display "own_share_pct_1988 = " %20.6f f12
* f13 = g1989; expected 64759.0
quietly summarize value if role == "gen1989"
assert r(N) == 1
scalar f13 = r(mean)
display "g1989 = " %20.6f f13
* f14 = c1989; expected 215127.0
quietly summarize value if role == "con1989"
assert r(N) == 1
scalar f14 = r(mean)
display "c1989 = " %20.6f f14
* f15 = own_share_pct_1989; expected 30.102683531123475
scalar f15 = f13/f14*100
display "own_share_pct_1989 = " %20.6f f15
* f16 = g1990; expected 55535.0
quietly summarize value if role == "gen1990"
assert r(N) == 1
scalar f16 = r(mean)
display "g1990 = " %20.6f f16
* f17 = c1990; expected 221915.0
quietly summarize value if role == "con1990"
assert r(N) == 1
scalar f17 = r(mean)
display "c1990 = " %20.6f f17
* f18 = own_share_pct_1990; expected 25.025347542978167
scalar f18 = f16/f17*100
display "own_share_pct_1990 = " %20.6f f18
* f19 = g1991; expected 55724.0
quietly summarize value if role == "gen1991"
assert r(N) == 1
scalar f19 = r(mean)
display "g1991 = " %20.6f f19
* f20 = c1991; expected 225761.0
quietly summarize value if role == "con1991"
assert r(N) == 1
scalar f20 = r(mean)
display "c1991 = " %20.6f f20
* f21 = own_share_pct_1991; expected 24.68273971146478
scalar f21 = f19/f20*100
display "own_share_pct_1991 = " %20.6f f21
* f22 = g1992; expected 64896.0
quietly summarize value if role == "gen1992"
assert r(N) == 1
scalar f22 = r(mean)
display "g1992 = " %20.6f f22
* f23 = c1992; expected 233791.0
quietly summarize value if role == "con1992"
assert r(N) == 1
scalar f23 = r(mean)
display "c1992 = " %20.6f f23
* f24 = own_share_pct_1992; expected 27.75812584744494
scalar f24 = f22/f23*100
display "own_share_pct_1992 = " %20.6f f24
* f25 = g1993; expected 70669.0
quietly summarize value if role == "gen1993"
assert r(N) == 1
scalar f25 = r(mean)
display "g1993 = " %20.6f f25
* f26 = c1993; expected 235382.0
quietly summarize value if role == "con1993"
assert r(N) == 1
scalar f26 = r(mean)
display "c1993 = " %20.6f f26
* f27 = own_share_pct_1993; expected 30.023111367904086
scalar f27 = f25/f26*100
display "own_share_pct_1993 = " %20.6f f27
* f28 = g1994; expected 67173.0
quietly summarize value if role == "gen1994"
assert r(N) == 1
scalar f28 = r(mean)
display "g1994 = " %20.6f f28
* f29 = c1994; expected 242003.0
quietly summarize value if role == "con1994"
assert r(N) == 1
scalar f29 = r(mean)
display "c1994 = " %20.6f f29
* f30 = own_share_pct_1994; expected 27.7570939203233
scalar f30 = f28/f29*100
display "own_share_pct_1994 = " %20.6f f30
* f31 = g1995; expected 73064.0
quietly summarize value if role == "gen1995"
assert r(N) == 1
scalar f31 = r(mean)
display "g1995 = " %20.6f f31
* f32 = c1995; expected 252593.0
quietly summarize value if role == "con1995"
assert r(N) == 1
scalar f32 = r(mean)
display "c1995 = " %20.6f f32
* f33 = own_share_pct_1995; expected 28.92558384436623
scalar f33 = f31/f32*100
display "own_share_pct_1995 = " %20.6f f33
* f34 = g1996; expected 68461.0
quietly summarize value if role == "gen1996"
assert r(N) == 1
scalar f34 = r(mean)
display "g1996 = " %20.6f f34
* f35 = c1996; expected 259303.0
quietly summarize value if role == "con1996"
assert r(N) == 1
scalar f35 = r(mean)
display "c1996 = " %20.6f f35
* f36 = own_share_pct_1996; expected 26.40193133129968
scalar f36 = f34/f35*100
display "own_share_pct_1996 = " %20.6f f36
* f37 = g1997; expected 66898.0
quietly summarize value if role == "gen1997"
assert r(N) == 1
scalar f37 = r(mean)
display "g1997 = " %20.6f f37
* f38 = c1997; expected 263372.0
quietly summarize value if role == "con1997"
assert r(N) == 1
scalar f38 = r(mean)
display "c1997 = " %20.6f f38
* f39 = own_share_pct_1997; expected 25.400574092918006
scalar f39 = f37/f38*100
display "own_share_pct_1997 = " %20.6f f39
* f40 = g1998; expected 72916.0
quietly summarize value if role == "gen1998"
assert r(N) == 1
scalar f40 = r(mean)
display "g1998 = " %20.6f f40
* f41 = c1998; expected 283639.0
quietly summarize value if role == "con1998"
assert r(N) == 1
scalar f41 = r(mean)
display "c1998 = " %20.6f f41
* f42 = own_share_pct_1998; expected 25.70732515627259
scalar f42 = f40/f41*100
display "own_share_pct_1998 = " %20.6f f42
* f43 = g1999; expected 76579.0
quietly summarize value if role == "gen1999"
assert r(N) == 1
scalar f43 = r(mean)
display "g1999 = " %20.6f f43
* f44 = c1999; expected 295031.0
quietly summarize value if role == "con1999"
assert r(N) == 1
scalar f44 = r(mean)
display "c1999 = " %20.6f f44
* f45 = own_share_pct_1999; expected 25.956255444343135
scalar f45 = f43/f44*100
display "own_share_pct_1999 = " %20.6f f45
* f46 = g2000; expected 81035.0
quietly summarize value if role == "gen2000"
assert r(N) == 1
scalar f46 = r(mean)
display "g2000 = " %20.6f f46
* f47 = c2000; expected 302018.0
quietly summarize value if role == "con2000"
assert r(N) == 1
scalar f47 = r(mean)
display "c2000 = " %20.6f f47
* f48 = own_share_pct_2000; expected 26.831182247415718
scalar f48 = f46/f47*100
display "own_share_pct_2000 = " %20.6f f48
* f49 = g2001; expected 80603.0
quietly summarize value if role == "gen2001"
assert r(N) == 1
scalar f49 = r(mean)
display "g2001 = " %20.6f f49
* f50 = c2001; expected 313450.0
quietly summarize value if role == "con2001"
assert r(N) == 1
scalar f50 = r(mean)
display "c2001 = " %20.6f f50
* f51 = own_share_pct_2001; expected 25.714787047375975
scalar f51 = f49/f50*100
display "own_share_pct_2001 = " %20.6f f51
* f52 = g2002; expected 80857.0
quietly summarize value if role == "gen2002"
assert r(N) == 1
scalar f52 = r(mean)
display "g2002 = " %20.6f f52
* f53 = c2002; expected 318340.0
quietly summarize value if role == "con2002"
assert r(N) == 1
scalar f53 = r(mean)
display "c2002 = " %20.6f f53
* f54 = own_share_pct_2002; expected 25.399572783816044
scalar f54 = f52/f53*100
display "own_share_pct_2002 = " %20.6f f54
* f55 = g2003; expected 59249.0
quietly summarize value if role == "gen2003"
assert r(N) == 1
scalar f55 = r(mean)
display "g2003 = " %20.6f f55
* f56 = c2003; expected 329582.0
quietly summarize value if role == "con2003"
assert r(N) == 1
scalar f56 = r(mean)
display "c2003 = " %20.6f f56
* f57 = own_share_pct_2003; expected 17.977013307765592
scalar f57 = f55/f56*100
display "own_share_pct_2003 = " %20.6f f57
* f58 = g2004; expected 68915.0
quietly summarize value if role == "gen2004"
assert r(N) == 1
scalar f58 = r(mean)
display "g2004 = " %20.6f f58
* f59 = c2004; expected 344715.0
quietly summarize value if role == "con2004"
assert r(N) == 1
scalar f59 = r(mean)
display "c2004 = " %20.6f f59
* f60 = own_share_pct_2004; expected 19.991877347954105
scalar f60 = f58/f59*100
display "own_share_pct_2004 = " %20.6f f60
* f61 = g2005; expected 67756.0
quietly summarize value if role == "gen2005"
assert r(N) == 1
scalar f61 = r(mean)
display "g2005 = " %20.6f f61
* f62 = c2005; expected 353128.0
quietly summarize value if role == "con2005"
assert r(N) == 1
scalar f62 = r(mean)
display "c2005 = " %20.6f f62
* f63 = own_share_pct_2005; expected 19.187376815205816
scalar f63 = f61/f62*100
display "own_share_pct_2005 = " %20.6f f63
* f64 = g2006; expected 67135.0
quietly summarize value if role == "gen2006"
assert r(N) == 1
scalar f64 = r(mean)
display "g2006 = " %20.6f f64
* f65 = c2006; expected 369497.0
quietly summarize value if role == "con2006"
assert r(N) == 1
scalar f65 = r(mean)
display "c2006 = " %20.6f f65
* f66 = own_share_pct_2006; expected 18.169295014573866
scalar f66 = f64/f65*100
display "own_share_pct_2006 = " %20.6f f66
* f67 = g2007; expected 72273.0
quietly summarize value if role == "gen2007"
assert r(N) == 1
scalar f67 = r(mean)
display "g2007 = " %20.6f f67
* f68 = c2007; expected 379013.0
quietly summarize value if role == "con2007"
assert r(N) == 1
scalar f68 = r(mean)
display "c2007 = " %20.6f f68
* f69 = own_share_pct_2007; expected 19.068739066997704
scalar f69 = f67/f68*100
display "own_share_pct_2007 = " %20.6f f69
* f70 = g2008; expected 71393.0
quietly summarize value if role == "gen2008"
assert r(N) == 1
scalar f70 = r(mean)
display "g2008 = " %20.6f f70
* f71 = c2008; expected 386290.0
quietly summarize value if role == "con2008"
assert r(N) == 1
scalar f71 = r(mean)
display "c2008 = " %20.6f f71
* f72 = own_share_pct_2008; expected 18.481710631908673
scalar f72 = f70/f71*100
display "own_share_pct_2008 = " %20.6f f72
* f73 = g2009; expected 71000.0
quietly summarize value if role == "gen2009"
assert r(N) == 1
scalar f73 = r(mean)
display "g2009 = " %20.6f f73
* f74 = c2009; expected 377558.0
quietly summarize value if role == "con2009"
assert r(N) == 1
scalar f74 = r(mean)
display "c2009 = " %20.6f f74
* f75 = own_share_pct_2009; expected 18.805057765959138
scalar f75 = f73/f74*100
display "own_share_pct_2009 = " %20.6f f75
* f76 = g2010; expected 78972.0
quietly summarize value if role == "gen2010"
assert r(N) == 1
scalar f76 = r(mean)
display "g2010 = " %20.6f f76
* f77 = c2010; expected 396580.0
quietly summarize value if role == "con2010"
assert r(N) == 1
scalar f77 = r(mean)
display "c2010 = " %20.6f f77
* f78 = own_share_pct_2010; expected 19.913258358969184
scalar f78 = f76/f77*100
display "own_share_pct_2010 = " %20.6f f78
* f79 = g2011; expected 72239.0
quietly summarize value if role == "gen2011"
assert r(N) == 1
scalar f79 = r(mean)
display "g2011 = " %20.6f f79
* f80 = c2011; expected 398241.0
quietly summarize value if role == "con2011"
assert r(N) == 1
scalar f80 = r(mean)
display "c2011 = " %20.6f f80
* f81 = own_share_pct_2011; expected 18.139518532747758
scalar f81 = f79/f80*100
display "own_share_pct_2011 = " %20.6f f81
* f82 = g2012; expected 85862.0
quietly summarize value if role == "gen2012"
assert r(N) == 1
scalar f82 = r(mean)
display "g2012 = " %20.6f f82
* f83 = c2012; expected 404008.0
quietly summarize value if role == "con2012"
assert r(N) == 1
scalar f83 = r(mean)
display "c2012 = " %20.6f f83
* f84 = own_share_pct_2012; expected 21.252549454466248
scalar f84 = f82/f83*100
display "own_share_pct_2012 = " %20.6f f84
* f85 = g2013; expected 85303.4
quietly summarize value if role == "gen2013"
assert r(N) == 1
scalar f85 = r(mean)
display "g2013 = " %20.6f f85
* f86 = c2013; expected 403893.4
quietly summarize value if role == "con2013"
assert r(N) == 1
scalar f86 = r(mean)
display "c2013 = " %20.6f f86
* f87 = own_share_pct_2013; expected 21.120275795544067
scalar f87 = f85/f86*100
display "own_share_pct_2013 = " %20.6f f87
* f88 = g2014; expected 41445.954
quietly summarize value if role == "gen2014"
assert r(N) == 1
scalar f88 = r(mean)
display "g2014 = " %20.6f f88
* f89 = c2014; expected 396366.954
quietly summarize value if role == "con2014"
assert r(N) == 1
scalar f89 = r(mean)
display "c2014 = " %20.6f f89
* f90 = own_share_pct_2014; expected 10.456460505029892
scalar f90 = f88/f89*100
display "own_share_pct_2014 = " %20.6f f90
* f91 = g2015; expected 70048.48
quietly summarize value if role == "gen2015"
assert r(N) == 1
scalar f91 = r(mean)
display "g2015 = " %20.6f f91
* f92 = c2015; expected 395207.48
quietly summarize value if role == "con2015"
assert r(N) == 1
scalar f92 = r(mean)
display "c2015 = " %20.6f f92
* f93 = own_share_pct_2015; expected 17.724482340263396
scalar f93 = f91/f92*100
display "own_share_pct_2015 = " %20.6f f93
* f94 = g2016; expected 89845.1
quietly summarize value if role == "gen2016"
assert r(N) == 1
scalar f94 = r(mean)
display "g2016 = " %20.6f f94
* f95 = c2016; expected 398915.1
quietly summarize value if role == "con2016"
assert r(N) == 1
scalar f95 = r(mean)
display "c2016 = " %20.6f f95
* f96 = own_share_pct_2016; expected 22.522361274366403
scalar f96 = f94/f95*100
display "own_share_pct_2016 = " %20.6f f96
* f97 = g2017; expected 92762.803
quietly summarize value if role == "gen2017"
assert r(N) == 1
scalar f97 = r(mean)
display "g2017 = " %20.6f f97
* f98 = c2017; expected 406592.803
quietly summarize value if role == "con2017"
assert r(N) == 1
scalar f98 = r(mean)
display "c2017 = " %20.6f f98
* f99 = own_share_pct_2017; expected 22.814669201117166
scalar f99 = f97/f98*100
display "own_share_pct_2017 = " %20.6f f99
* f100 = g2018; expected 88958.0
quietly summarize value if role == "gen2018"
assert r(N) == 1
scalar f100 = r(mean)
display "g2018 = " %20.6f f100
* f101 = c2018; expected 409647.0
quietly summarize value if role == "con2018"
assert r(N) == 1
scalar f101 = r(mean)
display "c2018 = " %20.6f f101
* f102 = own_share_pct_2018; expected 21.71576991897902
scalar f102 = f100/f101*100
display "own_share_pct_2018 = " %20.6f f102
* f103 = g2019; expected 102582.107
quietly summarize value if role == "gen2019"
assert r(N) == 1
scalar f103 = r(mean)
display "g2019 = " %20.6f f103
* f104 = c2019; expected 409973.107
quietly summarize value if role == "con2019"
assert r(N) == 1
scalar f104 = r(mean)
display "c2019 = " %20.6f f104
* f105 = own_share_pct_2019; expected 25.021667335852836
scalar f105 = f103/f104*100
display "own_share_pct_2019 = " %20.6f f105
* f106 = g2020; expected 103715.9
quietly summarize value if role == "gen2020"
assert r(N) == 1
scalar f106 = r(mean)
display "g2020 = " %20.6f f106
* f107 = c2020; expected 402322.9
quietly summarize value if role == "con2020"
assert r(N) == 1
scalar f107 = r(mean)
display "c2020 = " %20.6f f107
* f108 = own_share_pct_2020; expected 25.779268343909827
scalar f108 = f106/f107*100
display "own_share_pct_2020 = " %20.6f f108
* f109 = g2021; expected 106776.639
quietly summarize value if role == "gen2021"
assert r(N) == 1
scalar f109 = r(mean)
display "g2021 = " %20.6f f109
* f110 = c2021; expected 417594.639
quietly summarize value if role == "con2021"
assert r(N) == 1
scalar f110 = r(mean)
display "c2021 = " %20.6f f110
* f111 = own_share_pct_2021; expected 25.56944678592964
scalar f111 = f109/f110*100
display "own_share_pct_2021 = " %20.6f f111
* f112 = g2022; expected 103291.88
quietly summarize value if role == "gen2022"
assert r(N) == 1
scalar f112 = r(mean)
display "g2022 = " %20.6f f112
* f113 = c2022; expected 412116.88
quietly summarize value if role == "con2022"
assert r(N) == 1
scalar f113 = r(mean)
display "c2022 = " %20.6f f113
* f114 = own_share_pct_2022; expected 25.063734346431044
scalar f114 = f112/f113*100
display "own_share_pct_2022 = " %20.6f f114
* f115 = g2023; expected 125494.137
quietly summarize value if role == "gen2023"
assert r(N) == 1
scalar f115 = r(mean)
display "g2023 = " %20.6f f115
* f116 = c2023; expected 401452.137
quietly summarize value if role == "con2023"
assert r(N) == 1
scalar f116 = r(mean)
display "c2023 = " %20.6f f116
* f117 = own_share_pct_2023; expected 31.260049563517455
scalar f117 = f115/f116*100
display "own_share_pct_2023 = " %20.6f f117
* f118 = g2024; expected 142309.084
quietly summarize value if role == "gen2024"
assert r(N) == 1
scalar f118 = r(mean)
display "g2024 = " %20.6f f118
* f119 = c2024; expected 409996.084
quietly summarize value if role == "con2024"
assert r(N) == 1
scalar f119 = r(mean)
display "c2024 = " %20.6f f119
* f120 = own_share_pct_2024; expected 34.70986420445909
scalar f120 = f118/f119*100
display "own_share_pct_2024 = " %20.6f f120
* f121 = g2025; expected 136358.697
quietly summarize value if role == "gen2025"
assert r(N) == 1
scalar f121 = r(mean)
display "g2025 = " %20.6f f121
* f122 = c2025; expected 407584.697
quietly summarize value if role == "con2025"
assert r(N) == 1
scalar f122 = r(mean)
display "c2025 = " %20.6f f122
* f123 = own_share_pct_2025; expected 33.455303401638744
scalar f123 = f121/f122*100
display "own_share_pct_2025 = " %20.6f f123
* f124 = imp; expected 271226.0
quietly summarize value if role == "imp2025"
assert r(N) == 1
scalar f124 = r(mean)
display "imp = " %20.6f f124
* f125 = imports_share_pct_2025; expected 66.54469659836126
scalar f125 = f124/f122*100
display "imports_share_pct_2025 = " %20.6f f125
* f126 = production_mwh_2025; expected 136358.697
scalar f126 = f121*1
display "production_mwh_2025 = " %20.6f f126
* f127 = consumption_mwh_2025; expected 407584.697
scalar f127 = f122*1
display "consumption_mwh_2025 = " %20.6f f127
* f128 = production_mwh_2015; expected 70048.48
scalar f128 = f91*1
display "production_mwh_2015 = " %20.6f f128
