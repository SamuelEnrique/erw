* Reprint the figures of question q152 of chain 920 from q152.csv (Stata; not run here).
* Did the country mine more coal this year than last, and against its peak?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q152.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = c1973; expected 9236.067000000001
quietly summarize value if role == "c1973"
scalar f1 = r(sum)
display "c1973 = " %20.6f f1
* f2 = c1974; expected 9704.012999999999
quietly summarize value if role == "c1974"
scalar f2 = r(sum)
display "c1974 = " %20.6f f2
* f3 = c1975; expected 9780.202
quietly summarize value if role == "c1975"
scalar f3 = r(sum)
display "c1975 = " %20.6f f3
* f4 = c1976; expected 10198.199
quietly summarize value if role == "c1976"
scalar f4 = r(sum)
display "c1976 = " %20.6f f4
* f5 = c1977; expected 10348.251
quietly summarize value if role == "c1977"
scalar f5 = r(sum)
display "c1977 = " %20.6f f5
* f6 = c1978; expected 9056.516
quietly summarize value if role == "c1978"
scalar f6 = r(sum)
display "c1978 = " %20.6f f6
* f7 = c1979; expected 11422.642
quietly summarize value if role == "c1979"
scalar f7 = r(sum)
display "c1979 = " %20.6f f7
* f8 = c1980; expected 12279.296
quietly summarize value if role == "c1980"
scalar f8 = r(sum)
display "c1980 = " %20.6f f8
* f9 = c1981; expected 11240.489
quietly summarize value if role == "c1981"
scalar f9 = r(sum)
display "c1981 = " %20.6f f9
* f10 = c1982; expected 12723.309000000001
quietly summarize value if role == "c1982"
scalar f10 = r(sum)
display "c1982 = " %20.6f f10
* f11 = c1983; expected 11194.213
quietly summarize value if role == "c1983"
scalar f11 = r(sum)
display "c1983 = " %20.6f f11
* f12 = c1984; expected 13623.064
quietly summarize value if role == "c1984"
scalar f12 = r(sum)
display "c1984 = " %20.6f f12
* f13 = c1985; expected 12908.712
quietly summarize value if role == "c1985"
scalar f13 = r(sum)
display "c1985 = " %20.6f f13
* f14 = c1986; expected 12969.523
quietly summarize value if role == "c1986"
scalar f14 = r(sum)
display "c1986 = " %20.6f f14
* f15 = c1987; expected 12966.921
quietly summarize value if role == "c1987"
scalar f15 = r(sum)
display "c1987 = " %20.6f f15
* f16 = c1988; expected 13564.323
quietly summarize value if role == "c1988"
scalar f16 = r(sum)
display "c1988 = " %20.6f f16
* f17 = c1989; expected 14029.461
quietly summarize value if role == "c1989"
scalar f17 = r(sum)
display "c1989 = " %20.6f f17
* f18 = c1990; expected 15079.986
quietly summarize value if role == "c1990"
scalar f18 = r(sum)
display "c1990 = " %20.6f f18
* f19 = c1991; expected 14364.345
quietly summarize value if role == "c1991"
scalar f19 = r(sum)
display "c1991 = " %20.6f f19
* f20 = c1992; expected 14442.378
quietly summarize value if role == "c1992"
scalar f20 = r(sum)
display "c1992 = " %20.6f f20
* f21 = c1993; expected 13427.99
quietly summarize value if role == "c1993"
scalar f21 = r(sum)
display "c1993 = " %20.6f f21
* f22 = c1994; expected 14700.255000000001
quietly summarize value if role == "c1994"
scalar f22 = r(sum)
display "c1994 = " %20.6f f22
* f23 = c1995; expected 14681.372
quietly summarize value if role == "c1995"
scalar f23 = r(sum)
display "c1995 = " %20.6f f23
* f24 = c1996; expected 15156.101
quietly summarize value if role == "c1996"
scalar f24 = r(sum)
display "c1996 = " %20.6f f24
* f25 = c1997; expected 15465.091
quietly summarize value if role == "c1997"
scalar f25 = r(sum)
display "c1997 = " %20.6f f25
* f26 = c1998; expected 15908.18
quietly summarize value if role == "c1998"
scalar f26 = r(sum)
display "c1998 = " %20.6f f26
* f27 = c1999; expected 15484.894
quietly summarize value if role == "c1999"
scalar f27 = r(sum)
display "c1999 = " %20.6f f27
* f28 = c2000; expected 15182.792
quietly summarize value if role == "c2000"
scalar f28 = r(sum)
display "c2000 = " %20.6f f28
* f29 = c2001; expected 15722.32
quietly summarize value if role == "c2001"
scalar f29 = r(sum)
display "c2001 = " %20.6f f29
* f30 = c2002; expected 15116.416
quietly summarize value if role == "c2002"
scalar f30 = r(sum)
display "c2002 = " %20.6f f30
* f31 = c2003; expected 14653.293
quietly summarize value if role == "c2003"
scalar f31 = r(sum)
display "c2003 = " %20.6f f31
* f32 = c2004; expected 15146.298999999999
quietly summarize value if role == "c2004"
scalar f32 = r(sum)
display "c2004 = " %20.6f f32
* f33 = c2005; expected 15455.743
quietly summarize value if role == "c2005"
scalar f33 = r(sum)
display "c2005 = " %20.6f f33
* f34 = c2006; expected 15901.346
quietly summarize value if role == "c2006"
scalar f34 = r(sum)
display "c2006 = " %20.6f f34
* f35 = c2007; expected 15678.374
quietly summarize value if role == "c2007"
scalar f35 = r(sum)
display "c2007 = " %20.6f f35
* f36 = c2008; expected 15732.601999999999
quietly summarize value if role == "c2008"
scalar f36 = r(sum)
display "c2008 = " %20.6f f36
* f37 = c2009; expected 14620.573
quietly summarize value if role == "c2009"
scalar f37 = r(sum)
display "c2009 = " %20.6f f37
* f38 = c2010; expected 14530.850999999999
quietly summarize value if role == "c2010"
scalar f38 = r(sum)
display "c2010 = " %20.6f f38
* f39 = c2011; expected 14579.463
quietly summarize value if role == "c2011"
scalar f39 = r(sum)
display "c2011 = " %20.6f f39
* f40 = c2012; expected 13934.689
quietly summarize value if role == "c2012"
scalar f40 = r(sum)
display "c2012 = " %20.6f f40
* f41 = c2013; expected 13464.122
quietly summarize value if role == "c2013"
scalar f41 = r(sum)
display "c2013 = " %20.6f f41
* f42 = c2014; expected 13451.351
quietly summarize value if role == "c2014"
scalar f42 = r(sum)
display "c2014 = " %20.6f f42
* f43 = c2015; expected 12245.324
quietly summarize value if role == "c2015"
scalar f43 = r(sum)
display "c2015 = " %20.6f f43
* f44 = c2016; expected 9353.314
quietly summarize value if role == "c2016"
scalar f44 = r(sum)
display "c2016 = " %20.6f f44
* f45 = c2017; expected 10446.994999999999
quietly summarize value if role == "c2017"
scalar f45 = r(sum)
display "c2017 = " %20.6f f45
* f46 = c2018; expected 10177.337
quietly summarize value if role == "c2018"
scalar f46 = r(sum)
display "c2018 = " %20.6f f46
* f47 = c2019; expected 9741.122
quietly summarize value if role == "c2019"
scalar f47 = r(sum)
display "c2019 = " %20.6f f47
* f48 = c2020; expected 7118.339
quietly summarize value if role == "c2020"
scalar f48 = r(sum)
display "c2020 = " %20.6f f48
* f49 = c2021; expected 7657.763
quietly summarize value if role == "c2021"
scalar f49 = r(sum)
display "c2021 = " %20.6f f49
* f50 = c2022; expected 8044.681
quietly summarize value if role == "c2022"
scalar f50 = r(sum)
display "c2022 = " %20.6f f50
* f51 = c2023; expected 7898.812
quietly summarize value if role == "c2023"
scalar f51 = r(sum)
display "c2023 = " %20.6f f51
* f52 = c2024; expected 6998.9310000000005
quietly summarize value if role == "c2024"
scalar f52 = r(sum)
display "c2024 = " %20.6f f52
* f53 = c2025; expected 7260.941
quietly summarize value if role == "c2025"
scalar f53 = r(sum)
display "c2025 = " %20.6f f53
* f54 = c2026; expected 7104.068
quietly summarize value if role == "c2026"
scalar f54 = r(sum)
display "c2026 = " %20.6f f54
* f55 = pct25; expected -2.160505091557685
scalar f55 = (f54/f53-1)*100
display "pct25 = " %20.6f f55
* f56 = pct08; expected -54.84492647815027
scalar f56 = (f54/f36-1)*100
display "pct08 = " %20.6f f56
