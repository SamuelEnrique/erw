* Reprint the figures of question q362 of chain 920 from q362.csv (Stata; not run here).
* How many billion-dollar weather disasters hit the US in 2025, against the 1980s?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q362.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_1980; expected 3.0
quietly summarize value if role == "y1980"
scalar f1 = r(N)
display "n_1980 = " %20.6f f1
* f2 = usd_1980; expected 45673800000.0
quietly summarize value if role == "y1980"
scalar f2 = r(sum)
display "usd_1980 = " %20.6f f2
* f3 = n_1981; expected 2.0
quietly summarize value if role == "y1981"
scalar f3 = r(N)
display "n_1981 = " %20.6f f3
* f4 = usd_1981; expected 3485500000.0
quietly summarize value if role == "y1981"
scalar f4 = r(sum)
display "usd_1981 = " %20.6f f4
* f5 = n_1982; expected 5.0
quietly summarize value if role == "y1982"
scalar f5 = r(N)
display "n_1982 = " %20.6f f5
* f6 = usd_1982; expected 15180700000.0
quietly summarize value if role == "y1982"
scalar f6 = r(sum)
display "usd_1982 = " %20.6f f6
* f7 = n_1983; expected 4.0
quietly summarize value if role == "y1983"
scalar f7 = r(N)
display "n_1983 = " %20.6f f7
* f8 = usd_1983; expected 26755500000.0
quietly summarize value if role == "y1983"
scalar f8 = r(sum)
display "usd_1983 = " %20.6f f8
* f9 = n_1984; expected 2.0
quietly summarize value if role == "y1984"
scalar f9 = r(N)
display "n_1984 = " %20.6f f9
* f10 = usd_1984; expected 3213800000.0
quietly summarize value if role == "y1984"
scalar f10 = r(sum)
display "usd_1984 = " %20.6f f10
* f11 = n_1985; expected 7.0
quietly summarize value if role == "y1985"
scalar f11 = r(N)
display "n_1985 = " %20.6f f11
* f12 = usd_1985; expected 22528600000.0
quietly summarize value if role == "y1985"
scalar f12 = r(sum)
display "usd_1985 = " %20.6f f12
* f13 = n_1986; expected 3.0
quietly summarize value if role == "y1986"
scalar f13 = r(N)
display "n_1986 = " %20.6f f13
* f14 = usd_1986; expected 7869600000.0
quietly summarize value if role == "y1986"
scalar f14 = r(sum)
display "usd_1986 = " %20.6f f14
* f15 = n_1988; expected 1.0
quietly summarize value if role == "y1988"
scalar f15 = r(N)
display "n_1988 = " %20.6f f15
* f16 = usd_1988; expected 54610400000.0
quietly summarize value if role == "y1988"
scalar f16 = r(sum)
display "usd_1988 = " %20.6f f16
* f17 = n_1989; expected 6.0
quietly summarize value if role == "y1989"
scalar f17 = r(N)
display "n_1989 = " %20.6f f17
* f18 = usd_1989; expected 40330600000.0
quietly summarize value if role == "y1989"
scalar f18 = r(sum)
display "usd_1989 = " %20.6f f18
* f19 = n_1990; expected 4.0
quietly summarize value if role == "y1990"
scalar f19 = r(N)
display "n_1990 = " %20.6f f19
* f20 = usd_1990; expected 14589400000.0
quietly summarize value if role == "y1990"
scalar f20 = r(sum)
display "usd_1990 = " %20.6f f20
* f21 = n_1991; expected 4.0
quietly summarize value if role == "y1991"
scalar f21 = r(N)
display "n_1991 = " %20.6f f21
* f22 = usd_1991; expected 19611000000.0
quietly summarize value if role == "y1991"
scalar f22 = r(sum)
display "usd_1991 = " %20.6f f22
* f23 = n_1992; expected 7.0
quietly summarize value if role == "y1992"
scalar f23 = r(N)
display "n_1992 = " %20.6f f23
* f24 = usd_1992; expected 80029800000.0
quietly summarize value if role == "y1992"
scalar f24 = r(sum)
display "usd_1992 = " %20.6f f24
* f25 = n_1993; expected 5.0
quietly summarize value if role == "y1993"
scalar f25 = r(N)
display "n_1993 = " %20.6f f25
* f26 = usd_1993; expected 65718900000.0
quietly summarize value if role == "y1993"
scalar f26 = r(sum)
display "usd_1993 = " %20.6f f26
* f27 = n_1994; expected 6.0
quietly summarize value if role == "y1994"
scalar f27 = r(N)
display "n_1994 = " %20.6f f27
* f28 = usd_1994; expected 16580800000.0
quietly summarize value if role == "y1994"
scalar f28 = r(sum)
display "usd_1994 = " %20.6f f28
* f29 = n_1995; expected 7.0
quietly summarize value if role == "y1995"
scalar f29 = r(N)
display "n_1995 = " %20.6f f29
* f30 = usd_1995; expected 35519500000.0
quietly summarize value if role == "y1995"
scalar f30 = r(sum)
display "usd_1995 = " %20.6f f30
* f31 = n_1996; expected 5.0
quietly summarize value if role == "y1996"
scalar f31 = r(N)
display "n_1996 = " %20.6f f31
* f32 = usd_1996; expected 23203600000.0
quietly summarize value if role == "y1996"
scalar f32 = r(sum)
display "usd_1996 = " %20.6f f32
* f33 = n_1997; expected 4.0
quietly summarize value if role == "y1997"
scalar f33 = r(N)
display "n_1997 = " %20.6f f33
* f34 = usd_1997; expected 17157300000.0
quietly summarize value if role == "y1997"
scalar f34 = r(sum)
display "usd_1997 = " %20.6f f34
* f35 = n_1998; expected 10.0
quietly summarize value if role == "y1998"
scalar f35 = r(N)
display "n_1998 = " %20.6f f35
* f36 = usd_1998; expected 38196900000.0
quietly summarize value if role == "y1998"
scalar f36 = r(sum)
display "usd_1998 = " %20.6f f36
* f37 = n_1999; expected 5.0
quietly summarize value if role == "y1999"
scalar f37 = r(N)
display "n_1999 = " %20.6f f37
* f38 = usd_1999; expected 24500000000.0
quietly summarize value if role == "y1999"
scalar f38 = r(sum)
display "usd_1999 = " %20.6f f38
* f39 = n_2000; expected 5.0
quietly summarize value if role == "y2000"
scalar f39 = r(N)
display "n_2000 = " %20.6f f39
* f40 = usd_2000; expected 15541700000.0
quietly summarize value if role == "y2000"
scalar f40 = r(sum)
display "usd_2000 = " %20.6f f40
* f41 = n_2001; expected 3.0
quietly summarize value if role == "y2001"
scalar f41 = r(N)
display "n_2001 = " %20.6f f41
* f42 = usd_2001; expected 21787000000.0
quietly summarize value if role == "y2001"
scalar f42 = r(sum)
display "usd_2001 = " %20.6f f42
* f43 = n_2002; expected 6.0
quietly summarize value if role == "y2002"
scalar f43 = r(N)
display "n_2002 = " %20.6f f43
* f44 = usd_2002; expected 27205100000.0
quietly summarize value if role == "y2002"
scalar f44 = r(sum)
display "usd_2002 = " %20.6f f44
* f45 = n_2003; expected 7.0
quietly summarize value if role == "y2003"
scalar f45 = r(N)
display "n_2003 = " %20.6f f45
* f46 = usd_2003; expected 38429800000.0
quietly summarize value if role == "y2003"
scalar f46 = r(sum)
display "usd_2003 = " %20.6f f46
* f47 = n_2004; expected 6.0
quietly summarize value if role == "y2004"
scalar f47 = r(N)
display "n_2004 = " %20.6f f47
* f48 = usd_2004; expected 92309700000.0
quietly summarize value if role == "y2004"
scalar f48 = r(sum)
display "usd_2004 = " %20.6f f48
* f49 = n_2005; expected 6.0
quietly summarize value if role == "y2005"
scalar f49 = r(N)
display "n_2005 = " %20.6f f49
* f50 = usd_2005; expected 268618200000.0
quietly summarize value if role == "y2005"
scalar f50 = r(sum)
display "usd_2005 = " %20.6f f50
* f51 = n_2006; expected 8.0
quietly summarize value if role == "y2006"
scalar f51 = r(N)
display "n_2006 = " %20.6f f51
* f52 = usd_2006; expected 25227500000.0
quietly summarize value if role == "y2006"
scalar f52 = r(sum)
display "usd_2006 = " %20.6f f52
* f53 = n_2007; expected 5.0
quietly summarize value if role == "y2007"
scalar f53 = r(N)
display "n_2007 = " %20.6f f53
* f54 = usd_2007; expected 18868500000.0
quietly summarize value if role == "y2007"
scalar f54 = r(sum)
display "usd_2007 = " %20.6f f54
* f55 = n_2008; expected 12.0
quietly summarize value if role == "y2008"
scalar f55 = r(N)
display "n_2008 = " %20.6f f55
* f56 = usd_2008; expected 94135200000.0
quietly summarize value if role == "y2008"
scalar f56 = r(sum)
display "usd_2008 = " %20.6f f56
* f57 = n_2009; expected 9.0
quietly summarize value if role == "y2009"
scalar f57 = r(N)
display "n_2009 = " %20.6f f57
* f58 = usd_2009; expected 19812800000.0
quietly summarize value if role == "y2009"
scalar f58 = r(sum)
display "usd_2009 = " %20.6f f58
* f59 = n_2010; expected 7.0
quietly summarize value if role == "y2010"
scalar f59 = r(N)
display "n_2010 = " %20.6f f59
* f60 = usd_2010; expected 20182000000.0
quietly summarize value if role == "y2010"
scalar f60 = r(sum)
display "usd_2010 = " %20.6f f60
* f61 = n_2011; expected 18.0
quietly summarize value if role == "y2011"
scalar f61 = r(N)
display "n_2011 = " %20.6f f61
* f62 = usd_2011; expected 97935900000.0
quietly summarize value if role == "y2011"
scalar f62 = r(sum)
display "usd_2011 = " %20.6f f62
* f63 = n_2012; expected 11.0
quietly summarize value if role == "y2012"
scalar f63 = r(N)
display "n_2012 = " %20.6f f63
* f64 = usd_2012; expected 158808300000.0
quietly summarize value if role == "y2012"
scalar f64 = r(sum)
display "usd_2012 = " %20.6f f64
* f65 = n_2013; expected 10.0
quietly summarize value if role == "y2013"
scalar f65 = r(N)
display "n_2013 = " %20.6f f65
* f66 = usd_2013; expected 32317500000.0
quietly summarize value if role == "y2013"
scalar f66 = r(sum)
display "usd_2013 = " %20.6f f66
* f67 = n_2014; expected 10.0
quietly summarize value if role == "y2014"
scalar f67 = r(N)
display "n_2014 = " %20.6f f67
* f68 = usd_2014; expected 25537600000.0
quietly summarize value if role == "y2014"
scalar f68 = r(sum)
display "usd_2014 = " %20.6f f68
* f69 = n_2015; expected 11.0
quietly summarize value if role == "y2015"
scalar f69 = r(N)
display "n_2015 = " %20.6f f69
* f70 = usd_2015; expected 30909400000.0
quietly summarize value if role == "y2015"
scalar f70 = r(sum)
display "usd_2015 = " %20.6f f70
* f71 = n_2016; expected 15.0
quietly summarize value if role == "y2016"
scalar f71 = r(N)
display "n_2016 = " %20.6f f71
* f72 = usd_2016; expected 61209900000.0
quietly summarize value if role == "y2016"
scalar f72 = r(sum)
display "usd_2016 = " %20.6f f72
* f73 = n_2017; expected 19.0
quietly summarize value if role == "y2017"
scalar f73 = r(N)
display "n_2017 = " %20.6f f73
* f74 = usd_2017; expected 395936200000.0
quietly summarize value if role == "y2017"
scalar f74 = r(sum)
display "usd_2017 = " %20.6f f74
* f75 = n_2018; expected 16.0
quietly summarize value if role == "y2018"
scalar f75 = r(N)
display "n_2018 = " %20.6f f75
* f76 = usd_2018; expected 116033900000.0
quietly summarize value if role == "y2018"
scalar f76 = r(sum)
display "usd_2018 = " %20.6f f76
* f77 = n_2019; expected 14.0
quietly summarize value if role == "y2019"
scalar f77 = r(N)
display "n_2019 = " %20.6f f77
* f78 = usd_2019; expected 55515500000.0
quietly summarize value if role == "y2019"
scalar f78 = r(sum)
display "usd_2019 = " %20.6f f78
* f79 = n_2020; expected 22.0
quietly summarize value if role == "y2020"
scalar f79 = r(N)
display "n_2020 = " %20.6f f79
* f80 = usd_2020; expected 120584700000.0
quietly summarize value if role == "y2020"
scalar f80 = r(sum)
display "usd_2020 = " %20.6f f80
* f81 = n_2021; expected 20.0
quietly summarize value if role == "y2021"
scalar f81 = r(N)
display "n_2021 = " %20.6f f81
* f82 = usd_2021; expected 164298800000.0
quietly summarize value if role == "y2021"
scalar f82 = r(sum)
display "usd_2021 = " %20.6f f82
* f83 = n_2022; expected 19.0
quietly summarize value if role == "y2022"
scalar f83 = r(N)
display "n_2022 = " %20.6f f83
* f84 = usd_2022; expected 188463400000.0
quietly summarize value if role == "y2022"
scalar f84 = r(sum)
display "usd_2022 = " %20.6f f84
* f85 = n_2023; expected 27.0
quietly summarize value if role == "y2023"
scalar f85 = r(N)
display "n_2023 = " %20.6f f85
* f86 = usd_2023; expected 90468600000.0
quietly summarize value if role == "y2023"
scalar f86 = r(sum)
display "usd_2023 = " %20.6f f86
* f87 = n_2024; expected 27.0
quietly summarize value if role == "y2024"
scalar f87 = r(N)
display "n_2024 = " %20.6f f87
* f88 = usd_2024; expected 182713600000.0
quietly summarize value if role == "y2024"
scalar f88 = r(sum)
display "usd_2024 = " %20.6f f88
* f89 = n_1980s; expected 33.0
quietly summarize value if role == "d1980s"
scalar f89 = r(N)
display "n_1980s = " %20.6f f89
* f90 = usd_1980s; expected 219648500000.0
quietly summarize value if role == "d1980s"
scalar f90 = r(sum)
display "usd_1980s = " %20.6f f90
* f91 = n_2015_24; expected 190.0
quietly summarize value if role == "d2015_24"
scalar f91 = r(N)
display "n_2015_24 = " %20.6f f91
* f92 = usd_2015_24; expected 1406134000000.0
quietly summarize value if role == "d2015_24"
scalar f92 = r(sum)
display "usd_2015_24 = " %20.6f f92
