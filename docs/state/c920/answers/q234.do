* Reprint the figures of question q234 of chain 920 from q234.csv (Stata; not run here).
* What share of the world's coal does the US mine now, against 2008?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q234.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_1980; expected 829700000.0
quietly summarize value if role == "us1980"
assert r(N) == 1
scalar f1 = r(mean)
display "us_1980 = " %20.6f f1
* f2 = world_1980; expected 4152697408.090903
quietly summarize value if role == "world1980"
assert r(N) == 1
scalar f2 = r(mean)
display "world_1980 = " %20.6f f2
* f3 = us_pct_1980; expected 19.979784666791637
scalar f3 = f1/f2*100
display "us_pct_1980 = " %20.6f f3
* f4 = us_1981; expected 823775000.0
quietly summarize value if role == "us1981"
assert r(N) == 1
scalar f4 = r(mean)
display "us_1981 = " %20.6f f4
* f5 = world_1981; expected 4184630521.1619854
quietly summarize value if role == "world1981"
assert r(N) == 1
scalar f5 = r(mean)
display "world_1981 = " %20.6f f5
* f6 = us_pct_1981; expected 19.68572842534386
scalar f6 = f4/f5*100
display "us_pct_1981 = " %20.6f f6
* f7 = us_1982; expected 838112000.0
quietly summarize value if role == "us1982"
assert r(N) == 1
scalar f7 = r(mean)
display "us_1982 = " %20.6f f7
* f8 = world_1982; expected 4352129548.110473
quietly summarize value if role == "world1982"
assert r(N) == 1
scalar f8 = r(mean)
display "world_1982 = " %20.6f f8
* f9 = us_pct_1982; expected 19.257514987435886
scalar f9 = f7/f8*100
display "us_pct_1982 = " %20.6f f9
* f10 = us_1983; expected 782091000.0
quietly summarize value if role == "us1983"
assert r(N) == 1
scalar f10 = r(mean)
display "us_1983 = " %20.6f f10
* f11 = world_1983; expected 4395284980.753051
quietly summarize value if role == "world1983"
assert r(N) == 1
scalar f11 = r(mean)
display "world_1983 = " %20.6f f11
* f12 = us_pct_1983; expected 17.793863274503835
scalar f12 = f10/f11*100
display "us_pct_1983 = " %20.6f f12
* f13 = us_1984; expected 895920735.0
quietly summarize value if role == "us1984"
assert r(N) == 1
scalar f13 = r(mean)
display "us_1984 = " %20.6f f13
* f14 = world_1984; expected 4616385697.135955
quietly summarize value if role == "world1984"
assert r(N) == 1
scalar f14 = r(mean)
display "world_1984 = " %20.6f f14
* f15 = us_pct_1984; expected 19.407406438241
scalar f15 = f13/f14*100
display "us_pct_1984 = " %20.6f f15
* f16 = us_1985; expected 883638375.0
quietly summarize value if role == "us1985"
assert r(N) == 1
scalar f16 = r(mean)
display "us_1985 = " %20.6f f16
* f17 = world_1985; expected 4832914865.900351
quietly summarize value if role == "world1985"
assert r(N) == 1
scalar f17 = r(mean)
display "world_1985 = " %20.6f f17
* f18 = us_pct_1985; expected 18.283756273769622
scalar f18 = f16/f17*100
display "us_pct_1985 = " %20.6f f18
* f19 = us_1986; expected 890314951.0
quietly summarize value if role == "us1986"
assert r(N) == 1
scalar f19 = r(mean)
display "us_1986 = " %20.6f f19
* f20 = world_1986; expected 4952924041.52724
quietly summarize value if role == "world1986"
assert r(N) == 1
scalar f20 = r(mean)
display "world_1986 = " %20.6f f20
* f21 = us_pct_1986; expected 17.97554219558494
scalar f21 = f19/f20*100
display "us_pct_1986 = " %20.6f f21
* f22 = us_1987; expected 918761459.0
quietly summarize value if role == "us1987"
assert r(N) == 1
scalar f22 = r(mean)
display "us_1987 = " %20.6f f22
* f23 = world_1987; expected 5075805777.371704
quietly summarize value if role == "world1987"
assert r(N) == 1
scalar f23 = r(mean)
display "world_1987 = " %20.6f f23
* f24 = us_pct_1987; expected 18.10080013494414
scalar f24 = f22/f23*100
display "us_pct_1987 = " %20.6f f24
* f25 = us_1988; expected 950264509.0
quietly summarize value if role == "us1988"
assert r(N) == 1
scalar f25 = r(mean)
display "us_1988 = " %20.6f f25
* f26 = world_1988; expected 5184929764.610693
quietly summarize value if role == "world1988"
assert r(N) == 1
scalar f26 = r(mean)
display "world_1988 = " %20.6f f26
* f27 = us_pct_1988; expected 18.3274326199354
scalar f27 = f25/f26*100
display "us_pct_1988 = " %20.6f f27
* f28 = us_1989; expected 980728996.0
quietly summarize value if role == "us1989"
assert r(N) == 1
scalar f28 = r(mean)
display "us_1989 = " %20.6f f28
* f29 = world_1989; expected 5267406314.84411
quietly summarize value if role == "world1989"
assert r(N) == 1
scalar f29 = r(mean)
display "world_1989 = " %20.6f f29
* f30 = us_pct_1989; expected 18.618821814375732
scalar f30 = f28/f29*100
display "us_pct_1989 = " %20.6f f30
* f31 = us_1990; expected 1029076247.0
quietly summarize value if role == "us1990"
assert r(N) == 1
scalar f31 = r(mean)
display "us_1990 = " %20.6f f31
* f32 = world_1990; expected 5182782553.376617
quietly summarize value if role == "world1990"
assert r(N) == 1
scalar f32 = r(mean)
display "world_1990 = " %20.6f f32
* f33 = us_pct_1990; expected 19.85567089496259
scalar f33 = f31/f32*100
display "us_pct_1990 = " %20.6f f33
* f34 = us_1991; expected 995984080.0
quietly summarize value if role == "us1991"
assert r(N) == 1
scalar f34 = r(mean)
display "us_1991 = " %20.6f f34
* f35 = world_1991; expected 4999910453.864538
quietly summarize value if role == "world1991"
assert r(N) == 1
scalar f35 = r(mean)
display "world_1991 = " %20.6f f35
* f36 = us_pct_1991; expected 19.920038352490543
scalar f36 = f34/f35*100
display "us_pct_1991 = " %20.6f f36
* f37 = us_1992; expected 997544861.0
quietly summarize value if role == "us1992"
assert r(N) == 1
scalar f37 = r(mean)
display "us_1992 = " %20.6f f37
* f38 = world_1992; expected 4902959625.816872
quietly summarize value if role == "world1992"
assert r(N) == 1
scalar f38 = r(mean)
display "world_1992 = " %20.6f f38
* f39 = us_pct_1992; expected 20.345769435819108
scalar f39 = f37/f38*100
display "us_pct_1992 = " %20.6f f39
* f40 = us_1993; expected 945424263.0
quietly summarize value if role == "us1993"
assert r(N) == 1
scalar f40 = r(mean)
display "us_1993 = " %20.6f f40
* f41 = world_1993; expected 4775148081.072803
quietly summarize value if role == "world1993"
assert r(N) == 1
scalar f41 = r(mean)
display "world_1993 = " %20.6f f41
* f42 = us_pct_1993; expected 19.79884700848057
scalar f42 = f40/f41*100
display "us_pct_1993 = " %20.6f f42
* f43 = us_1994; expected 1033504032.0
quietly summarize value if role == "us1994"
assert r(N) == 1
scalar f43 = r(mean)
display "us_1994 = " %20.6f f43
* f44 = world_1994; expected 4865962413.882505
quietly summarize value if role == "world1994"
assert r(N) == 1
scalar f44 = r(mean)
display "world_1994 = " %20.6f f44
* f45 = us_pct_1994; expected 21.239457769986696
scalar f45 = f43/f44*100
display "us_pct_1994 = " %20.6f f45
* f46 = us_1995; expected 1032973772.0
quietly summarize value if role == "us1995"
assert r(N) == 1
scalar f46 = r(mean)
display "us_1995 = " %20.6f f46
* f47 = world_1995; expected 4952231819.240099
quietly summarize value if role == "world1995"
assert r(N) == 1
scalar f47 = r(mean)
display "world_1995 = " %20.6f f47
* f48 = us_pct_1995; expected 20.858752370734248
scalar f48 = f46/f47*100
display "us_pct_1995 = " %20.6f f48
* f49 = us_1996; expected 1063855513.0
quietly summarize value if role == "us1996"
assert r(N) == 1
scalar f49 = r(mean)
display "us_1996 = " %20.6f f49
* f50 = world_1996; expected 5061719063.42883
quietly summarize value if role == "world1996"
assert r(N) == 1
scalar f50 = r(mean)
display "world_1996 = " %20.6f f50
* f51 = us_pct_1996; expected 21.01767205308585
scalar f51 = f49/f50*100
display "us_pct_1996 = " %20.6f f51
* f52 = us_1997; expected 1089931788.0
quietly summarize value if role == "us1997"
assert r(N) == 1
scalar f52 = r(mean)
display "us_1997 = " %20.6f f52
* f53 = world_1997; expected 5065333120.533793
quietly summarize value if role == "world1997"
assert r(N) == 1
scalar f53 = r(mean)
display "world_1997 = " %20.6f f53
* f54 = us_pct_1997; expected 21.51747500241684
scalar f54 = f52/f53*100
display "us_pct_1997 = " %20.6f f54
* f55 = us_1998; expected 1117535167.0
quietly summarize value if role == "us1998"
assert r(N) == 1
scalar f55 = r(mean)
display "us_1998 = " %20.6f f55
* f56 = world_1998; expected 5039930680.6025305
quietly summarize value if role == "world1998"
assert r(N) == 1
scalar f56 = r(mean)
display "world_1998 = " %20.6f f56
* f57 = us_pct_1998; expected 22.17362177819472
scalar f57 = f55/f56*100
display "us_pct_1998 = " %20.6f f57
* f58 = us_1999; expected 1100431448.0
quietly summarize value if role == "us1999"
assert r(N) == 1
scalar f58 = r(mean)
display "us_1999 = " %20.6f f58
* f59 = world_1999; expected 4974112029.0459
quietly summarize value if role == "world1999"
assert r(N) == 1
scalar f59 = r(mean)
display "world_1999 = " %20.6f f59
* f60 = us_pct_1999; expected 22.123173776025247
scalar f60 = f58/f59*100
display "us_pct_1999 = " %20.6f f60
* f61 = us_2000; expected 1073611561.0
quietly summarize value if role == "us2000"
assert r(N) == 1
scalar f61 = r(mean)
display "us_2000 = " %20.6f f61
* f62 = world_2000; expected 5130962640.469257
quietly summarize value if role == "world2000"
assert r(N) == 1
scalar f62 = r(mean)
display "world_2000 = " %20.6f f62
* f63 = us_pct_2000; expected 20.92417419944051
scalar f63 = f61/f62*100
display "us_pct_2000 = " %20.6f f63
* f64 = us_2001; expected 1127688806.0
quietly summarize value if role == "us2001"
assert r(N) == 1
scalar f64 = r(mean)
display "us_2001 = " %20.6f f64
* f65 = world_2001; expected 5370160979.895001
quietly summarize value if role == "world2001"
assert r(N) == 1
scalar f65 = r(mean)
display "world_2001 = " %20.6f f65
* f66 = us_pct_2001; expected 20.999162040428235
scalar f66 = f64/f65*100
display "us_pct_2001 = " %20.6f f66
* f67 = us_2002; expected 1094283061.0
quietly summarize value if role == "us2002"
assert r(N) == 1
scalar f67 = r(mean)
display "us_2002 = " %20.6f f67
* f68 = world_2002; expected 5426307728.9724245
quietly summarize value if role == "world2002"
assert r(N) == 1
scalar f68 = r(mean)
display "world_2002 = " %20.6f f68
* f69 = us_pct_2002; expected 20.166255134358614
scalar f69 = f67/f68*100
display "us_pct_2002 = " %20.6f f69
* f70 = us_2003; expected 1071752573.0
quietly summarize value if role == "us2003"
assert r(N) == 1
scalar f70 = r(mean)
display "us_2003 = " %20.6f f70
* f71 = world_2003; expected 5820356313.8403
quietly summarize value if role == "world2003"
assert r(N) == 1
scalar f71 = r(mean)
display "world_2003 = " %20.6f f71
* f72 = us_pct_2003; expected 18.413865323871427
scalar f72 = f70/f71*100
display "us_pct_2003 = " %20.6f f72
* f73 = us_2004; expected 1112098870.0
quietly summarize value if role == "us2004"
assert r(N) == 1
scalar f73 = r(mean)
display "us_2004 = " %20.6f f73
* f74 = world_2004; expected 6262150823.292999
quietly summarize value if role == "world2004"
assert r(N) == 1
scalar f74 = r(mean)
display "world_2004 = " %20.6f f74
* f75 = us_pct_2004; expected 17.75905597583794
scalar f75 = f73/f74*100
display "us_pct_2004 = " %20.6f f75
* f76 = us_2005; expected 1131498099.0
quietly summarize value if role == "us2005"
assert r(N) == 1
scalar f76 = r(mean)
display "us_2005 = " %20.6f f76
* f77 = world_2005; expected 6662264723.915186
quietly summarize value if role == "world2005"
assert r(N) == 1
scalar f77 = r(mean)
display "world_2005 = " %20.6f f77
* f78 = us_pct_2005; expected 16.983685666802163
scalar f78 = f76/f77*100
display "us_pct_2005 = " %20.6f f78
* f79 = us_2006; expected 1162749659.0
quietly summarize value if role == "us2006"
assert r(N) == 1
scalar f79 = r(mean)
display "us_2006 = " %20.6f f79
* f80 = world_2006; expected 7028006628.283452
quietly summarize value if role == "world2006"
assert r(N) == 1
scalar f80 = r(mean)
display "world_2006 = " %20.6f f80
* f81 = us_pct_2006; expected 16.5445156855806
scalar f81 = f79/f80*100
display "us_pct_2006 = " %20.6f f81
* f82 = us_2007; expected 1146635345.0
quietly summarize value if role == "us2007"
assert r(N) == 1
scalar f82 = r(mean)
display "us_2007 = " %20.6f f82
* f83 = world_2007; expected 7335483917.407988
quietly summarize value if role == "world2007"
assert r(N) == 1
scalar f83 = r(mean)
display "world_2007 = " %20.6f f83
* f84 = us_pct_2007; expected 15.631352449412317
scalar f84 = f82/f83*100
display "us_pct_2007 = " %20.6f f84
* f85 = us_2008; expected 1171808669.0
quietly summarize value if role == "us2008"
assert r(N) == 1
scalar f85 = r(mean)
display "us_2008 = " %20.6f f85
* f86 = world_2008; expected 7569224124.112475
quietly summarize value if role == "world2008"
assert r(N) == 1
scalar f86 = r(mean)
display "world_2008 = " %20.6f f86
* f87 = us_pct_2008; expected 15.481225681600485
scalar f87 = f85/f86*100
display "us_pct_2008 = " %20.6f f87
* f88 = us_2009; expected 1074923392.0
quietly summarize value if role == "us2009"
assert r(N) == 1
scalar f88 = r(mean)
display "us_2009 = " %20.6f f88
* f89 = world_2009; expected 7670485285.40295
quietly summarize value if role == "world2009"
assert r(N) == 1
scalar f89 = r(mean)
display "world_2009 = " %20.6f f89
* f90 = us_pct_2009; expected 14.013759912239133
scalar f90 = f88/f89*100
display "us_pct_2009 = " %20.6f f90
* f91 = us_2010; expected 1084368148.0
quietly summarize value if role == "us2010"
assert r(N) == 1
scalar f91 = r(mean)
display "us_2010 = " %20.6f f91
* f92 = world_2010; expected 8199351018.347937
quietly summarize value if role == "world2010"
assert r(N) == 1
scalar f92 = r(mean)
display "world_2010 = " %20.6f f92
* f93 = us_pct_2010; expected 13.225048489489918
scalar f93 = f91/f92*100
display "us_pct_2010 = " %20.6f f93
* f94 = us_2011; expected 1095627536.0
quietly summarize value if role == "us2011"
assert r(N) == 1
scalar f94 = r(mean)
display "us_2011 = " %20.6f f94
* f95 = world_2011; expected 8637220219.838684
quietly summarize value if role == "world2011"
assert r(N) == 1
scalar f95 = r(mean)
display "world_2011 = " %20.6f f95
* f96 = us_pct_2011; expected 12.684955438365133
scalar f96 = f94/f95*100
display "us_pct_2011 = " %20.6f f96
* f97 = us_2012; expected 1016458418.0
quietly summarize value if role == "us2012"
assert r(N) == 1
scalar f97 = r(mean)
display "us_2012 = " %20.6f f97
* f98 = world_2012; expected 8874979049.299612
quietly summarize value if role == "world2012"
assert r(N) == 1
scalar f98 = r(mean)
display "world_2012 = " %20.6f f98
* f99 = us_pct_2012; expected 11.453079633807315
scalar f99 = f97/f98*100
display "us_pct_2012 = " %20.6f f99
* f100 = us_2013; expected 984841779.0
quietly summarize value if role == "us2013"
assert r(N) == 1
scalar f100 = r(mean)
display "us_2013 = " %20.6f f100
* f101 = world_2013; expected 8989810598.399162
quietly summarize value if role == "world2013"
assert r(N) == 1
scalar f101 = r(mean)
display "world_2013 = " %20.6f f101
* f102 = us_pct_2013; expected 10.955089300495088
scalar f102 = f100/f101*100
display "us_pct_2013 = " %20.6f f102
* f103 = us_2014; expected 1000049043.110059
quietly summarize value if role == "us2014"
assert r(N) == 1
scalar f103 = r(mean)
display "us_2014 = " %20.6f f103
* f104 = world_2014; expected 8910622447.1676
quietly summarize value if role == "world2014"
assert r(N) == 1
scalar f104 = r(mean)
display "world_2014 = " %20.6f f104
* f105 = us_pct_2014; expected 11.22311094471231
scalar f105 = f103/f104*100
display "us_pct_2014 = " %20.6f f105
* f106 = us_2015; expected 896940563.0
quietly summarize value if role == "us2015"
assert r(N) == 1
scalar f106 = r(mean)
display "us_2015 = " %20.6f f106
* f107 = world_2015; expected 8707681527.464352
quietly summarize value if role == "world2015"
assert r(N) == 1
scalar f107 = r(mean)
display "world_2015 = " %20.6f f107
* f108 = us_pct_2015; expected 10.300566920953829
scalar f108 = f106/f107*100
display "us_pct_2015 = " %20.6f f108
* f109 = us_2016; expected 728364497.999996
quietly summarize value if role == "us2016"
assert r(N) == 1
scalar f109 = r(mean)
display "us_2016 = " %20.6f f109
* f110 = world_2016; expected 8177698313.23452
quietly summarize value if role == "world2016"
assert r(N) == 1
scalar f110 = r(mean)
display "world_2016 = " %20.6f f110
* f111 = us_pct_2016; expected 8.906717637421702
scalar f111 = f109/f110*100
display "us_pct_2016 = " %20.6f f111
* f112 = us_2017; expected 774609357.0
quietly summarize value if role == "us2017"
assert r(N) == 1
scalar f112 = r(mean)
display "us_2017 = " %20.6f f112
* f113 = world_2017; expected 8409327660.069974
quietly summarize value if role == "world2017"
assert r(N) == 1
scalar f113 = r(mean)
display "world_2017 = " %20.6f f113
* f114 = us_pct_2017; expected 9.2113113950605
scalar f114 = f112/f113*100
display "us_pct_2017 = " %20.6f f114
* f115 = us_2018; expected 756167095.0
quietly summarize value if role == "us2018"
assert r(N) == 1
scalar f115 = r(mean)
display "us_2018 = " %20.6f f115
* f116 = world_2018; expected 8733252418.512104
quietly summarize value if role == "world2018"
assert r(N) == 1
scalar f116 = r(mean)
display "world_2018 = " %20.6f f116
* f117 = us_pct_2018; expected 8.658482072465153
scalar f117 = f115/f116*100
display "us_pct_2018 = " %20.6f f117
* f118 = us_2019; expected 706307337.12
quietly summarize value if role == "us2019"
assert r(N) == 1
scalar f118 = r(mean)
display "us_2019 = " %20.6f f118
* f119 = world_2019; expected 8883611697.54269
quietly summarize value if role == "world2019"
assert r(N) == 1
scalar f119 = r(mean)
display "world_2019 = " %20.6f f119
* f120 = us_pct_2019; expected 7.9506777329694955
scalar f120 = f118/f119*100
display "us_pct_2019 = " %20.6f f120
* f121 = us_2020; expected 535434000.0
quietly summarize value if role == "us2020"
assert r(N) == 1
scalar f121 = r(mean)
display "us_2020 = " %20.6f f121
* f122 = world_2020; expected 8473590417.6611
quietly summarize value if role == "world2020"
assert r(N) == 1
scalar f122 = r(mean)
display "world_2020 = " %20.6f f122
* f123 = us_pct_2020; expected 6.318856277074951
scalar f123 = f121/f122*100
display "us_pct_2020 = " %20.6f f123
* f124 = us_2021; expected 577431278.0
quietly summarize value if role == "us2021"
assert r(N) == 1
scalar f124 = r(mean)
display "us_2021 = " %20.6f f124
* f125 = world_2021; expected 8890556006.542093
quietly summarize value if role == "world2021"
assert r(N) == 1
scalar f125 = r(mean)
display "world_2021 = " %20.6f f125
* f126 = us_pct_2021; expected 6.494883757271183
scalar f126 = f124/f125*100
display "us_pct_2021 = " %20.6f f126
* f127 = us_2022; expected 594155282.0
quietly summarize value if role == "us2022"
assert r(N) == 1
scalar f127 = r(mean)
display "us_2022 = " %20.6f f127
* f128 = world_2022; expected 9217738812.962402
quietly summarize value if role == "world2022"
assert r(N) == 1
scalar f128 = r(mean)
display "world_2022 = " %20.6f f128
* f129 = us_pct_2022; expected 6.445781270830454
scalar f129 = f127/f128*100
display "us_pct_2022 = " %20.6f f129
* f130 = us_2023; expected 577954017.0
quietly summarize value if role == "us2023"
assert r(N) == 1
scalar f130 = r(mean)
display "us_2023 = " %20.6f f130
* f131 = world_2023; expected 9588602495.47571
quietly summarize value if role == "world2023"
assert r(N) == 1
scalar f131 = r(mean)
display "world_2023 = " %20.6f f131
* f132 = us_pct_2023; expected 6.027510445580595
scalar f132 = f130/f131*100
display "us_pct_2023 = " %20.6f f132
* f133 = us_2024; expected 512540324.0
quietly summarize value if role == "us2024"
assert r(N) == 1
scalar f133 = r(mean)
display "us_2024 = " %20.6f f133
* f134 = world_2024; expected 9697235845.688477
quietly summarize value if role == "world2024"
assert r(N) == 1
scalar f134 = r(mean)
display "world_2024 = " %20.6f f134
* f135 = us_pct_2024; expected 5.285427024319332
scalar f135 = f133/f134*100
display "us_pct_2024 = " %20.6f f135
* f136 = china_2008; expected 3200453026.9360003
quietly summarize value if role == "china2008"
assert r(N) == 1
scalar f136 = r(mean)
display "china_2008 = " %20.6f f136
* f137 = china_pct_2008; expected 42.28244499645157
scalar f137 = f136/f86*100
display "china_pct_2008 = " %20.6f f137
* f138 = india_2008; expected 544930808.6800001
quietly summarize value if role == "india2008"
assert r(N) == 1
scalar f138 = r(mean)
display "india_2008 = " %20.6f f138
* f139 = india_pct_2008; expected 7.199295459412699
scalar f139 = f138/f86*100
display "india_pct_2008 = " %20.6f f139
* f140 = china_2024; expected 4852926893.36909
quietly summarize value if role == "china2024"
assert r(N) == 1
scalar f140 = r(mean)
display "china_2024 = " %20.6f f140
* f141 = china_pct_2024; expected 50.04443503894739
scalar f141 = f140/f134*100
display "china_pct_2024 = " %20.6f f141
* f142 = india_2024; expected 1116581654.7048657
quietly summarize value if role == "india2024"
assert r(N) == 1
scalar f142 = r(mean)
display "india_2024 = " %20.6f f142
* f143 = india_pct_2024; expected 11.514432282280863
scalar f143 = f142/f134*100
display "india_pct_2024 = " %20.6f f143
* f144 = us_peak_year; expected 2008
quietly summarize value if role == "us_all"
levelsof label if role == "us_all" & value == r(max), local(f144) clean
display "us_peak_year = `f144'"
* f145 = us_peak; expected 1171808669.0
quietly summarize value if role == "us_all"
scalar f145 = r(max)
display "us_peak = " %20.6f f145
