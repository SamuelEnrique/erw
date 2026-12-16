* Reprint the figures of question q386 of chain 920 from q386.csv (Stata; not run here).
* How many years of oil does America have left in the ground, at the rate it pumps now?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q386.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = reserves_1977; expected 31780000.0
quietly summarize value if role == "r1977"
assert r(N) == 1
scalar f1 = r(mean)
display "reserves_1977 = " %20.6f f1
* f2 = production_1977; expected 2862000.0
quietly summarize value if role == "p1977"
assert r(N) == 1
scalar f2 = r(mean)
display "production_1977 = " %20.6f f2
* f3 = years_1977; expected 11.104122990915444
scalar f3 = f1/f2
display "years_1977 = " %20.6f f3
* f4 = reserves_1978; expected 31355000.0
quietly summarize value if role == "r1978"
assert r(N) == 1
scalar f4 = r(mean)
display "reserves_1978 = " %20.6f f4
* f5 = production_1978; expected 3008000.0
quietly summarize value if role == "p1978"
assert r(N) == 1
scalar f5 = r(mean)
display "production_1978 = " %20.6f f5
* f6 = years_1978; expected 10.423869680851064
scalar f6 = f4/f5
display "years_1978 = " %20.6f f6
* f7 = reserves_1979; expected 29810000.0
quietly summarize value if role == "r1979"
assert r(N) == 1
scalar f7 = r(mean)
display "reserves_1979 = " %20.6f f7
* f8 = production_1979; expected 2955000.0
quietly summarize value if role == "p1979"
assert r(N) == 1
scalar f8 = r(mean)
display "production_1979 = " %20.6f f8
* f9 = years_1979; expected 10.08798646362098
scalar f9 = f7/f8
display "years_1979 = " %20.6f f9
* f10 = reserves_1980; expected 29805000.0
quietly summarize value if role == "r1980"
assert r(N) == 1
scalar f10 = r(mean)
display "reserves_1980 = " %20.6f f10
* f11 = production_1980; expected 2975000.0
quietly summarize value if role == "p1980"
assert r(N) == 1
scalar f11 = r(mean)
display "production_1980 = " %20.6f f11
* f12 = years_1980; expected 10.018487394957983
scalar f12 = f10/f11
display "years_1980 = " %20.6f f12
* f13 = reserves_1981; expected 29426000.0
quietly summarize value if role == "r1981"
assert r(N) == 1
scalar f13 = r(mean)
display "reserves_1981 = " %20.6f f13
* f14 = production_1981; expected 2949000.0
quietly summarize value if role == "p1981"
assert r(N) == 1
scalar f14 = r(mean)
display "production_1981 = " %20.6f f14
* f15 = years_1981; expected 9.978297728043405
scalar f15 = f13/f14
display "years_1981 = " %20.6f f15
* f16 = reserves_1982; expected 27858000.0
quietly summarize value if role == "r1982"
assert r(N) == 1
scalar f16 = r(mean)
display "reserves_1982 = " %20.6f f16
* f17 = production_1982; expected 2950000.0
quietly summarize value if role == "p1982"
assert r(N) == 1
scalar f17 = r(mean)
display "production_1982 = " %20.6f f17
* f18 = years_1982; expected 9.443389830508474
scalar f18 = f16/f17
display "years_1982 = " %20.6f f18
* f19 = reserves_1983; expected 27735000.0
quietly summarize value if role == "r1983"
assert r(N) == 1
scalar f19 = r(mean)
display "reserves_1983 = " %20.6f f19
* f20 = production_1983; expected 3020000.0
quietly summarize value if role == "p1983"
assert r(N) == 1
scalar f20 = r(mean)
display "production_1983 = " %20.6f f20
* f21 = years_1983; expected 9.183774834437086
scalar f21 = f19/f20
display "years_1983 = " %20.6f f21
* f22 = reserves_1984; expected 28446000.0
quietly summarize value if role == "r1984"
assert r(N) == 1
scalar f22 = r(mean)
display "reserves_1984 = " %20.6f f22
* f23 = production_1984; expected 3037000.0
quietly summarize value if role == "p1984"
assert r(N) == 1
scalar f23 = r(mean)
display "production_1984 = " %20.6f f23
* f24 = years_1984; expected 9.366480079025354
scalar f24 = f22/f23
display "years_1984 = " %20.6f f24
* f25 = reserves_1985; expected 28416000.0
quietly summarize value if role == "r1985"
assert r(N) == 1
scalar f25 = r(mean)
display "reserves_1985 = " %20.6f f25
* f26 = production_1985; expected 3052000.0
quietly summarize value if role == "p1985"
assert r(N) == 1
scalar f26 = r(mean)
display "production_1985 = " %20.6f f26
* f27 = years_1985; expected 9.310615989515073
scalar f27 = f25/f26
display "years_1985 = " %20.6f f27
* f28 = reserves_1986; expected 26889000.0
quietly summarize value if role == "r1986"
assert r(N) == 1
scalar f28 = r(mean)
display "reserves_1986 = " %20.6f f28
* f29 = production_1986; expected 2973000.0
quietly summarize value if role == "p1986"
assert r(N) == 1
scalar f29 = r(mean)
display "production_1986 = " %20.6f f29
* f30 = years_1986; expected 9.044399596367306
scalar f30 = f28/f29
display "years_1986 = " %20.6f f30
* f31 = reserves_1987; expected 27256000.0
quietly summarize value if role == "r1987"
assert r(N) == 1
scalar f31 = r(mean)
display "reserves_1987 = " %20.6f f31
* f32 = production_1987; expected 2873000.0
quietly summarize value if role == "p1987"
assert r(N) == 1
scalar f32 = r(mean)
display "production_1987 = " %20.6f f32
* f33 = years_1987; expected 9.486947441698574
scalar f33 = f31/f32
display "years_1987 = " %20.6f f33
* f34 = reserves_1988; expected 26825000.0
quietly summarize value if role == "r1988"
assert r(N) == 1
scalar f34 = r(mean)
display "reserves_1988 = " %20.6f f34
* f35 = production_1988; expected 2811000.0
quietly summarize value if role == "p1988"
assert r(N) == 1
scalar f35 = r(mean)
display "production_1988 = " %20.6f f35
* f36 = years_1988; expected 9.542867307008182
scalar f36 = f34/f35
display "years_1988 = " %20.6f f36
* f37 = reserves_1989; expected 26501000.0
quietly summarize value if role == "r1989"
assert r(N) == 1
scalar f37 = r(mean)
display "reserves_1989 = " %20.6f f37
* f38 = production_1989; expected 2586000.0
quietly summarize value if role == "p1989"
assert r(N) == 1
scalar f38 = r(mean)
display "production_1989 = " %20.6f f38
* f39 = years_1989; expected 10.247873163186389
scalar f39 = f37/f38
display "years_1989 = " %20.6f f39
* f40 = reserves_1990; expected 26254000.0
quietly summarize value if role == "r1990"
assert r(N) == 1
scalar f40 = r(mean)
display "reserves_1990 = " %20.6f f40
* f41 = production_1990; expected 2505000.0
quietly summarize value if role == "p1990"
assert r(N) == 1
scalar f41 = r(mean)
display "production_1990 = " %20.6f f41
* f42 = years_1990; expected 10.48063872255489
scalar f42 = f40/f41
display "years_1990 = " %20.6f f42
* f43 = reserves_1991; expected 24682000.0
quietly summarize value if role == "r1991"
assert r(N) == 1
scalar f43 = r(mean)
display "reserves_1991 = " %20.6f f43
* f44 = production_1991; expected 2512000.0
quietly summarize value if role == "p1991"
assert r(N) == 1
scalar f44 = r(mean)
display "production_1991 = " %20.6f f44
* f45 = years_1991; expected 9.825636942675159
scalar f45 = f43/f44
display "years_1991 = " %20.6f f45
* f46 = reserves_1992; expected 23745000.0
quietly summarize value if role == "r1992"
assert r(N) == 1
scalar f46 = r(mean)
display "reserves_1992 = " %20.6f f46
* f47 = production_1992; expected 2446000.0
quietly summarize value if role == "p1992"
assert r(N) == 1
scalar f47 = r(mean)
display "production_1992 = " %20.6f f47
* f48 = years_1992; expected 9.707686017988554
scalar f48 = f46/f47
display "years_1992 = " %20.6f f48
* f49 = reserves_1993; expected 22957000.0
quietly summarize value if role == "r1993"
assert r(N) == 1
scalar f49 = r(mean)
display "reserves_1993 = " %20.6f f49
* f50 = production_1993; expected 2339000.0
quietly summarize value if role == "p1993"
assert r(N) == 1
scalar f50 = r(mean)
display "production_1993 = " %20.6f f50
* f51 = years_1993; expected 9.814878153056862
scalar f51 = f49/f50
display "years_1993 = " %20.6f f51
* f52 = reserves_1994; expected 22457000.0
quietly summarize value if role == "r1994"
assert r(N) == 1
scalar f52 = r(mean)
display "reserves_1994 = " %20.6f f52
* f53 = production_1994; expected 2268000.0
quietly summarize value if role == "p1994"
assert r(N) == 1
scalar f53 = r(mean)
display "production_1994 = " %20.6f f53
* f54 = years_1994; expected 9.901675485008818
scalar f54 = f52/f53
display "years_1994 = " %20.6f f54
* f55 = reserves_1995; expected 22351000.0
quietly summarize value if role == "r1995"
assert r(N) == 1
scalar f55 = r(mean)
display "reserves_1995 = " %20.6f f55
* f56 = production_1995; expected 2213000.0
quietly summarize value if role == "p1995"
assert r(N) == 1
scalar f56 = r(mean)
display "production_1995 = " %20.6f f56
* f57 = years_1995; expected 10.099864437415274
scalar f57 = f55/f56
display "years_1995 = " %20.6f f57
* f58 = reserves_1996; expected 22017000.0
quietly summarize value if role == "r1996"
assert r(N) == 1
scalar f58 = r(mean)
display "reserves_1996 = " %20.6f f58
* f59 = production_1996; expected 2173000.0
quietly summarize value if role == "p1996"
assert r(N) == 1
scalar f59 = r(mean)
display "production_1996 = " %20.6f f59
* f60 = years_1996; expected 10.132075471698114
scalar f60 = f58/f59
display "years_1996 = " %20.6f f60
* f61 = reserves_1997; expected 22546000.0
quietly summarize value if role == "r1997"
assert r(N) == 1
scalar f61 = r(mean)
display "reserves_1997 = " %20.6f f61
* f62 = production_1997; expected 2138000.0
quietly summarize value if role == "p1997"
assert r(N) == 1
scalar f62 = r(mean)
display "production_1997 = " %20.6f f62
* f63 = years_1997; expected 10.54536950420954
scalar f63 = f61/f62
display "years_1997 = " %20.6f f63
* f64 = reserves_1998; expected 21034000.0
quietly summarize value if role == "r1998"
assert r(N) == 1
scalar f64 = r(mean)
display "reserves_1998 = " %20.6f f64
* f65 = production_1998; expected 1991000.0
quietly summarize value if role == "p1998"
assert r(N) == 1
scalar f65 = r(mean)
display "production_1998 = " %20.6f f65
* f66 = years_1998; expected 10.564540431943747
scalar f66 = f64/f65
display "years_1998 = " %20.6f f66
* f67 = reserves_1999; expected 21765000.0
quietly summarize value if role == "r1999"
assert r(N) == 1
scalar f67 = r(mean)
display "reserves_1999 = " %20.6f f67
* f68 = production_1999; expected 1952000.0
quietly summarize value if role == "p1999"
assert r(N) == 1
scalar f68 = r(mean)
display "production_1999 = " %20.6f f68
* f69 = years_1999; expected 11.150102459016393
scalar f69 = f67/f68
display "years_1999 = " %20.6f f69
* f70 = reserves_2000; expected 22045000.0
quietly summarize value if role == "r2000"
assert r(N) == 1
scalar f70 = r(mean)
display "reserves_2000 = " %20.6f f70
* f71 = production_2000; expected 1880000.0
quietly summarize value if role == "p2000"
assert r(N) == 1
scalar f71 = r(mean)
display "production_2000 = " %20.6f f71
* f72 = years_2000; expected 11.726063829787234
scalar f72 = f70/f71
display "years_2000 = " %20.6f f72
* f73 = reserves_2001; expected 22446000.0
quietly summarize value if role == "r2001"
assert r(N) == 1
scalar f73 = r(mean)
display "reserves_2001 = " %20.6f f73
* f74 = production_2001; expected 1915000.0
quietly summarize value if role == "p2001"
assert r(N) == 1
scalar f74 = r(mean)
display "production_2001 = " %20.6f f74
* f75 = years_2001; expected 11.721148825065274
scalar f75 = f73/f74
display "years_2001 = " %20.6f f75
* f76 = reserves_2002; expected 22677000.0
quietly summarize value if role == "r2002"
assert r(N) == 1
scalar f76 = r(mean)
display "reserves_2002 = " %20.6f f76
* f77 = production_2002; expected 1875000.0
quietly summarize value if role == "p2002"
assert r(N) == 1
scalar f77 = r(mean)
display "production_2002 = " %20.6f f77
* f78 = years_2002; expected 12.0944
scalar f78 = f76/f77
display "years_2002 = " %20.6f f78
* f79 = reserves_2003; expected 21891000.0
quietly summarize value if role == "r2003"
assert r(N) == 1
scalar f79 = r(mean)
display "reserves_2003 = " %20.6f f79
* f80 = production_2003; expected 1877000.0
quietly summarize value if role == "p2003"
assert r(N) == 1
scalar f80 = r(mean)
display "production_2003 = " %20.6f f80
* f81 = years_2003; expected 11.662759722962173
scalar f81 = f79/f80
display "years_2003 = " %20.6f f81
* f82 = reserves_2004; expected 21371000.0
quietly summarize value if role == "r2004"
assert r(N) == 1
scalar f82 = r(mean)
display "reserves_2004 = " %20.6f f82
* f83 = production_2004; expected 1819000.0
quietly summarize value if role == "p2004"
assert r(N) == 1
scalar f83 = r(mean)
display "production_2004 = " %20.6f f83
* f84 = years_2004; expected 11.748763056624519
scalar f84 = f82/f83
display "years_2004 = " %20.6f f84
* f85 = reserves_2005; expected 21757000.0
quietly summarize value if role == "r2005"
assert r(N) == 1
scalar f85 = r(mean)
display "reserves_2005 = " %20.6f f85
* f86 = production_2005; expected 1733000.0
quietly summarize value if role == "p2005"
assert r(N) == 1
scalar f86 = r(mean)
display "production_2005 = " %20.6f f86
* f87 = years_2005; expected 12.554529717253319
scalar f87 = f85/f86
display "years_2005 = " %20.6f f87
* f88 = reserves_2006; expected 20972000.0
quietly summarize value if role == "r2006"
assert r(N) == 1
scalar f88 = r(mean)
display "reserves_2006 = " %20.6f f88
* f89 = production_2006; expected 1652000.0
quietly summarize value if role == "p2006"
assert r(N) == 1
scalar f89 = r(mean)
display "production_2006 = " %20.6f f89
* f90 = years_2006; expected 12.694915254237289
scalar f90 = f88/f89
display "years_2006 = " %20.6f f90
* f91 = reserves_2007; expected 21317000.0
quietly summarize value if role == "r2007"
assert r(N) == 1
scalar f91 = r(mean)
display "reserves_2007 = " %20.6f f91
* f92 = production_2007; expected 1691000.0
quietly summarize value if role == "p2007"
assert r(N) == 1
scalar f92 = r(mean)
display "production_2007 = " %20.6f f92
* f93 = years_2007; expected 12.60615020697812
scalar f93 = f91/f92
display "years_2007 = " %20.6f f93
* f94 = reserves_2008; expected 19121000.0
quietly summarize value if role == "r2008"
assert r(N) == 1
scalar f94 = r(mean)
display "reserves_2008 = " %20.6f f94
* f95 = production_2008; expected 1672000.0
quietly summarize value if role == "p2008"
assert r(N) == 1
scalar f95 = r(mean)
display "production_2008 = " %20.6f f95
* f96 = years_2008; expected 11.436004784688995
scalar f96 = f94/f95
display "years_2008 = " %20.6f f96
* f97 = reserves_2009; expected 20682000.0
quietly summarize value if role == "r2009"
assert r(N) == 1
scalar f97 = r(mean)
display "reserves_2009 = " %20.6f f97
* f98 = production_2009; expected 1751000.0
quietly summarize value if role == "p2009"
assert r(N) == 1
scalar f98 = r(mean)
display "production_2009 = " %20.6f f98
* f99 = years_2009; expected 11.811536264991433
scalar f99 = f97/f98
display "years_2009 = " %20.6f f99
* f100 = reserves_2010; expected 23267000.0
quietly summarize value if role == "r2010"
assert r(N) == 1
scalar f100 = r(mean)
display "reserves_2010 = " %20.6f f100
* f101 = production_2010; expected 1767000.0
quietly summarize value if role == "p2010"
assert r(N) == 1
scalar f101 = r(mean)
display "production_2010 = " %20.6f f101
* f102 = years_2010; expected 13.167515563101302
scalar f102 = f100/f101
display "years_2010 = " %20.6f f102
* f103 = reserves_2011; expected 26544000.0
quietly summarize value if role == "r2011"
assert r(N) == 1
scalar f103 = r(mean)
display "reserves_2011 = " %20.6f f103
* f104 = production_2011; expected 1834000.0
quietly summarize value if role == "p2011"
assert r(N) == 1
scalar f104 = r(mean)
display "production_2011 = " %20.6f f104
* f105 = years_2011; expected 14.473282442748092
scalar f105 = f103/f104
display "years_2011 = " %20.6f f105
* f106 = reserves_2012; expected 30529000.0
quietly summarize value if role == "r2012"
assert r(N) == 1
scalar f106 = r(mean)
display "reserves_2012 = " %20.6f f106
* f107 = production_2012; expected 2112000.0
quietly summarize value if role == "p2012"
assert r(N) == 1
scalar f107 = r(mean)
display "production_2012 = " %20.6f f107
* f108 = years_2012; expected 14.45501893939394
scalar f108 = f106/f107
display "years_2012 = " %20.6f f108
* f109 = reserves_2013; expected 33371000.0
quietly summarize value if role == "r2013"
assert r(N) == 1
scalar f109 = r(mean)
display "reserves_2013 = " %20.6f f109
* f110 = production_2013; expected 2418000.0
quietly summarize value if role == "p2013"
assert r(N) == 1
scalar f110 = r(mean)
display "production_2013 = " %20.6f f110
* f111 = years_2013; expected 13.801075268817204
scalar f111 = f109/f110
display "years_2013 = " %20.6f f111
* f112 = reserves_2014; expected 36385000.0
quietly summarize value if role == "r2014"
assert r(N) == 1
scalar f112 = r(mean)
display "reserves_2014 = " %20.6f f112
* f113 = production_2014; expected 2874000.0
quietly summarize value if role == "p2014"
assert r(N) == 1
scalar f113 = r(mean)
display "production_2014 = " %20.6f f113
* f114 = years_2014; expected 12.660055671537926
scalar f114 = f112/f113
display "years_2014 = " %20.6f f114
* f115 = reserves_2015; expected 32318000.0
quietly summarize value if role == "r2015"
assert r(N) == 1
scalar f115 = r(mean)
display "reserves_2015 = " %20.6f f115
* f116 = production_2015; expected 3104000.0
quietly summarize value if role == "p2015"
assert r(N) == 1
scalar f116 = r(mean)
display "production_2015 = " %20.6f f116
* f117 = years_2015; expected 10.411726804123711
scalar f117 = f115/f116
display "years_2015 = " %20.6f f117
* f118 = reserves_2016; expected 32773000.0
quietly summarize value if role == "r2016"
assert r(N) == 1
scalar f118 = r(mean)
display "reserves_2016 = " %20.6f f118
* f119 = production_2016; expected 2953000.0
quietly summarize value if role == "p2016"
assert r(N) == 1
scalar f119 = r(mean)
display "production_2016 = " %20.6f f119
* f120 = years_2016; expected 11.098205215035557
scalar f120 = f118/f119
display "years_2016 = " %20.6f f120
* f121 = reserves_2017; expected 39160000.0
quietly summarize value if role == "r2017"
assert r(N) == 1
scalar f121 = r(mean)
display "reserves_2017 = " %20.6f f121
* f122 = production_2017; expected 3157000.0
quietly summarize value if role == "p2017"
assert r(N) == 1
scalar f122 = r(mean)
display "production_2017 = " %20.6f f122
* f123 = years_2017; expected 12.404181184668989
scalar f123 = f121/f122
display "years_2017 = " %20.6f f123
* f124 = reserves_2018; expected 43824000.0
quietly summarize value if role == "r2018"
assert r(N) == 1
scalar f124 = r(mean)
display "reserves_2018 = " %20.6f f124
* f125 = production_2018; expected 3696000.0
quietly summarize value if role == "p2018"
assert r(N) == 1
scalar f125 = r(mean)
display "production_2018 = " %20.6f f125
* f126 = years_2018; expected 11.857142857142858
scalar f126 = f124/f125
display "years_2018 = " %20.6f f126
* f127 = reserves_2019; expected 44191000.0
quietly summarize value if role == "r2019"
assert r(N) == 1
scalar f127 = r(mean)
display "reserves_2019 = " %20.6f f127
* f128 = production_2019; expected 4169000.0
quietly summarize value if role == "p2019"
assert r(N) == 1
scalar f128 = r(mean)
display "production_2019 = " %20.6f f128
* f129 = years_2019; expected 10.599904053729912
scalar f129 = f127/f128
display "years_2019 = " %20.6f f129
* f130 = reserves_2020; expected 35835000.0
quietly summarize value if role == "r2020"
assert r(N) == 1
scalar f130 = r(mean)
display "reserves_2020 = " %20.6f f130
* f131 = production_2020; expected 3846000.0
quietly summarize value if role == "p2020"
assert r(N) == 1
scalar f131 = r(mean)
display "production_2020 = " %20.6f f131
* f132 = years_2020; expected 9.317472698907956
scalar f132 = f130/f131
display "years_2020 = " %20.6f f132
* f133 = reserves_2021; expected 41151000.0
quietly summarize value if role == "r2021"
assert r(N) == 1
scalar f133 = r(mean)
display "reserves_2021 = " %20.6f f133
* f134 = production_2021; expected 3834000.0
quietly summarize value if role == "p2021"
assert r(N) == 1
scalar f134 = r(mean)
display "production_2021 = " %20.6f f134
* f135 = years_2021; expected 10.73317683881064
scalar f135 = f133/f134
display "years_2021 = " %20.6f f135
* f136 = production_after_first; expected 111355000.0
quietly summarize value if role == "p_after"
scalar f136 = r(sum)
display "production_after_first = " %20.6f f136
* f137 = after_over_first_reserves; expected 3.5039332913782255
scalar f137 = f136/f1
display "after_over_first_reserves = " %20.6f f137
