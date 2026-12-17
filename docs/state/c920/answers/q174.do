* Reprint the figures of question q174 of chain 920 from q174.csv (Stata; not run here).
* Did the US produce more natural gas in 2026 than in any year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q174.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = y1973; expected 14837.172
quietly summarize value if role == "y1973"
scalar f1 = r(sum)
display "y1973 = " %20.6f f1
* f2 = y1974; expected 14297.088
quietly summarize value if role == "y1974"
scalar f2 = r(sum)
display "y1974 = " %20.6f f2
* f3 = y1975; expected 13196.425
quietly summarize value if role == "y1975"
scalar f3 = r(sum)
display "y1975 = " %20.6f f3
* f4 = y1976; expected 13043.76
quietly summarize value if role == "y1976"
scalar f4 = r(sum)
display "y1976 = " %20.6f f4
* f5 = y1977; expected 13159.669
quietly summarize value if role == "y1977"
scalar f5 = r(sum)
display "y1977 = " %20.6f f5
* f6 = y1978; expected 13117.587
quietly summarize value if role == "y1978"
scalar f6 = r(sum)
display "y1978 = " %20.6f f6
* f7 = y1979; expected 13323.029
quietly summarize value if role == "y1979"
scalar f7 = r(sum)
display "y1979 = " %20.6f f7
* f8 = y1980; expected 13321.584
quietly summarize value if role == "y1980"
scalar f8 = r(sum)
display "y1980 = " %20.6f f8
* f9 = y1981; expected 13261.651
quietly summarize value if role == "y1981"
scalar f9 = r(sum)
display "y1981 = " %20.6f f9
* f10 = y1982; expected 12505.62
quietly summarize value if role == "y1982"
scalar f10 = r(sum)
display "y1982 = " %20.6f f10
* f11 = y1983; expected 11140.365
quietly summarize value if role == "y1983"
scalar f11 = r(sum)
display "y1983 = " %20.6f f11
* f12 = y1984; expected 12073.835
quietly summarize value if role == "y1984"
scalar f12 = r(sum)
display "y1984 = " %20.6f f12
* f13 = y1985; expected 11308.57
quietly summarize value if role == "y1985"
scalar f13 = r(sum)
display "y1985 = " %20.6f f13
* f14 = y1986; expected 11018.631
quietly summarize value if role == "y1986"
scalar f14 = r(sum)
display "y1986 = " %20.6f f14
* f15 = y1987; expected 11354.499
quietly summarize value if role == "y1987"
scalar f15 = r(sum)
display "y1987 = " %20.6f f15
* f16 = y1988; expected 11753.153
quietly summarize value if role == "y1988"
scalar f16 = r(sum)
display "y1988 = " %20.6f f16
* f17 = y1989; expected 11932.333
quietly summarize value if role == "y1989"
scalar f17 = r(sum)
display "y1989 = " %20.6f f17
* f18 = y1990; expected 12170.402
quietly summarize value if role == "y1990"
scalar f18 = r(sum)
display "y1990 = " %20.6f f18
* f19 = y1991; expected 12015.427
quietly summarize value if role == "y1991"
scalar f19 = r(sum)
display "y1991 = " %20.6f f19
* f20 = y1992; expected 12131.066
quietly summarize value if role == "y1992"
scalar f20 = r(sum)
display "y1992 = " %20.6f f20
* f21 = y1993; expected 12232.182
quietly summarize value if role == "y1993"
scalar f21 = r(sum)
display "y1993 = " %20.6f f21
* f22 = y1994; expected 12841.005000000001
quietly summarize value if role == "y1994"
scalar f22 = r(sum)
display "y1994 = " %20.6f f22
* f23 = y1995; expected 12657.849
quietly summarize value if role == "y1995"
scalar f23 = r(sum)
display "y1995 = " %20.6f f23
* f24 = y1996; expected 12907.235
quietly summarize value if role == "y1996"
scalar f24 = r(sum)
display "y1996 = " %20.6f f24
* f25 = y1997; expected 12941.256
quietly summarize value if role == "y1997"
scalar f25 = r(sum)
display "y1997 = " %20.6f f25
* f26 = y1998; expected 13240.275
quietly summarize value if role == "y1998"
scalar f26 = r(sum)
display "y1998 = " %20.6f f26
* f27 = y1999; expected 12888.397
quietly summarize value if role == "y1999"
scalar f27 = r(sum)
display "y1999 = " %20.6f f27
* f28 = y2000; expected 13045.373
quietly summarize value if role == "y2000"
scalar f28 = r(sum)
display "y2000 = " %20.6f f28
* f29 = y2001; expected 13458.913
quietly summarize value if role == "y2001"
scalar f29 = r(sum)
display "y2001 = " %20.6f f29
* f30 = y2002; expected 12995.572
quietly summarize value if role == "y2002"
scalar f30 = r(sum)
display "y2002 = " %20.6f f30
* f31 = y2003; expected 13119.837
quietly summarize value if role == "y2003"
scalar f31 = r(sum)
display "y2003 = " %20.6f f31
* f32 = y2004; expected 12837.822
quietly summarize value if role == "y2004"
scalar f32 = r(sum)
display "y2004 = " %20.6f f32
* f33 = y2005; expected 12689.822
quietly summarize value if role == "y2005"
scalar f33 = r(sum)
display "y2005 = " %20.6f f33
* f34 = y2006; expected 12560.279
quietly summarize value if role == "y2006"
scalar f34 = r(sum)
display "y2006 = " %20.6f f34
* f35 = y2007; expected 13030.608
quietly summarize value if role == "y2007"
scalar f35 = r(sum)
display "y2007 = " %20.6f f35
* f36 = y2008; expected 13938.389
quietly summarize value if role == "y2008"
scalar f36 = r(sum)
display "y2008 = " %20.6f f36
* f37 = y2009; expected 14197.568
quietly summarize value if role == "y2009"
scalar f37 = r(sum)
display "y2009 = " %20.6f f37
* f38 = y2010; expected 14309.823
quietly summarize value if role == "y2010"
scalar f38 = r(sum)
display "y2010 = " %20.6f f38
* f39 = y2011; expected 15307.002
quietly summarize value if role == "y2011"
scalar f39 = r(sum)
display "y2011 = " %20.6f f39
* f40 = y2012; expected 16319.324999999999
quietly summarize value if role == "y2012"
scalar f40 = r(sum)
display "y2012 = " %20.6f f40
* f41 = y2013; expected 16466.897
quietly summarize value if role == "y2013"
scalar f41 = r(sum)
display "y2013 = " %20.6f f41
* f42 = y2014; expected 17547.358
quietly summarize value if role == "y2014"
scalar f42 = r(sum)
display "y2014 = " %20.6f f42
* f43 = y2015; expected 18682.919
quietly summarize value if role == "y2015"
scalar f43 = r(sum)
display "y2015 = " %20.6f f43
* f44 = y2016; expected 18519.518
quietly summarize value if role == "y2016"
scalar f44 = r(sum)
display "y2016 = " %20.6f f44
* f45 = y2017; expected 18418.687
quietly summarize value if role == "y2017"
scalar f45 = r(sum)
display "y2017 = " %20.6f f45
* f46 = y2018; expected 20660.639
quietly summarize value if role == "y2018"
scalar f46 = r(sum)
display "y2018 = " %20.6f f46
* f47 = y2019; expected 23011.72
quietly summarize value if role == "y2019"
scalar f47 = r(sum)
display "y2019 = " %20.6f f47
* f48 = y2020; expected 23467.432
quietly summarize value if role == "y2020"
scalar f48 = r(sum)
display "y2020 = " %20.6f f48
* f49 = y2021; expected 23460.224
quietly summarize value if role == "y2021"
scalar f49 = r(sum)
display "y2021 = " %20.6f f49
* f50 = y2022; expected 24724.964
quietly summarize value if role == "y2022"
scalar f50 = r(sum)
display "y2022 = " %20.6f f50
* f51 = y2023; expected 25809.585
quietly summarize value if role == "y2023"
scalar f51 = r(sum)
display "y2023 = " %20.6f f51
* f52 = y2024; expected 25974.895
quietly summarize value if role == "y2024"
scalar f52 = r(sum)
display "y2024 = " %20.6f f52
* f53 = y2025; expected 26877.68
quietly summarize value if role == "y2025"
scalar f53 = r(sum)
display "y2025 = " %20.6f f53
* f54 = y2026; expected 28147.417999999998
quietly summarize value if role == "y2026"
scalar f54 = r(sum)
display "y2026 = " %20.6f f54
* f55 = pct25; expected 4.724135416449626
scalar f55 = (f54/f53-1)*100
display "pct25 = " %20.6f f55
* f56 = pct16; expected 51.98785411153788
scalar f56 = (f54/f44-1)*100
display "pct16 = " %20.6f f56
