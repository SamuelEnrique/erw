* Reprint the figures of question q345 of chain 920 from q345.csv (Stata; not run here).
* How much more CO2 is in the air this December than in the year I was born, 1990?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q345.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = yr_1959; expected 315.97999999999996
quietly summarize value if role == "y1959"
scalar f1 = r(mean)
display "yr_1959 = " %20.6f f1
* f2 = yr_1960; expected 316.90833333333336
quietly summarize value if role == "y1960"
scalar f2 = r(mean)
display "yr_1960 = " %20.6f f2
* f3 = yr_1961; expected 317.6433333333334
quietly summarize value if role == "y1961"
scalar f3 = r(mean)
display "yr_1961 = " %20.6f f3
* f4 = yr_1962; expected 318.45416666666665
quietly summarize value if role == "y1962"
scalar f4 = r(mean)
display "yr_1962 = " %20.6f f4
* f5 = yr_1963; expected 318.99083333333334
quietly summarize value if role == "y1963"
scalar f5 = r(mean)
display "yr_1963 = " %20.6f f5
* f6 = yr_1965; expected 320.0366666666667
quietly summarize value if role == "y1965"
scalar f6 = r(mean)
display "yr_1965 = " %20.6f f6
* f7 = yr_1966; expected 321.3675
quietly summarize value if role == "y1966"
scalar f7 = r(mean)
display "yr_1966 = " %20.6f f7
* f8 = yr_1967; expected 322.18
quietly summarize value if role == "y1967"
scalar f8 = r(mean)
display "yr_1967 = " %20.6f f8
* f9 = yr_1968; expected 323.05
quietly summarize value if role == "y1968"
scalar f9 = r(mean)
display "yr_1968 = " %20.6f f9
* f10 = yr_1969; expected 324.62166666666667
quietly summarize value if role == "y1969"
scalar f10 = r(mean)
display "yr_1969 = " %20.6f f10
* f11 = yr_1970; expected 325.6816666666667
quietly summarize value if role == "y1970"
scalar f11 = r(mean)
display "yr_1970 = " %20.6f f11
* f12 = yr_1971; expected 326.31916666666666
quietly summarize value if role == "y1971"
scalar f12 = r(mean)
display "yr_1971 = " %20.6f f12
* f13 = yr_1972; expected 327.45666666666665
quietly summarize value if role == "y1972"
scalar f13 = r(mean)
display "yr_1972 = " %20.6f f13
* f14 = yr_1973; expected 329.68333333333334
quietly summarize value if role == "y1973"
scalar f14 = r(mean)
display "yr_1973 = " %20.6f f14
* f15 = yr_1974; expected 330.25
quietly summarize value if role == "y1974"
scalar f15 = r(mean)
display "yr_1974 = " %20.6f f15
* f16 = yr_1975; expected 331.16083333333336
quietly summarize value if role == "y1975"
scalar f16 = r(mean)
display "yr_1975 = " %20.6f f16
* f17 = yr_1976; expected 332.1616666666667
quietly summarize value if role == "y1976"
scalar f17 = r(mean)
display "yr_1976 = " %20.6f f17
* f18 = yr_1977; expected 333.9108333333333
quietly summarize value if role == "y1977"
scalar f18 = r(mean)
display "yr_1977 = " %20.6f f18
* f19 = yr_1978; expected 335.515
quietly summarize value if role == "y1978"
scalar f19 = r(mean)
display "yr_1978 = " %20.6f f19
* f20 = yr_1979; expected 336.86083333333335
quietly summarize value if role == "y1979"
scalar f20 = r(mean)
display "yr_1979 = " %20.6f f20
* f21 = yr_1980; expected 338.7
quietly summarize value if role == "y1980"
scalar f21 = r(mean)
display "yr_1980 = " %20.6f f21
* f22 = yr_1981; expected 339.95166666666665
quietly summarize value if role == "y1981"
scalar f22 = r(mean)
display "yr_1981 = " %20.6f f22
* f23 = yr_1982; expected 341.1508333333333
quietly summarize value if role == "y1982"
scalar f23 = r(mean)
display "yr_1982 = " %20.6f f23
* f24 = yr_1983; expected 342.79833333333335
quietly summarize value if role == "y1983"
scalar f24 = r(mean)
display "yr_1983 = " %20.6f f24
* f25 = yr_1984; expected 344.4975
quietly summarize value if role == "y1984"
scalar f25 = r(mean)
display "yr_1984 = " %20.6f f25
* f26 = yr_1985; expected 345.89000000000004
quietly summarize value if role == "y1985"
scalar f26 = r(mean)
display "yr_1985 = " %20.6f f26
* f27 = yr_1986; expected 347.13416666666666
quietly summarize value if role == "y1986"
scalar f27 = r(mean)
display "yr_1986 = " %20.6f f27
* f28 = yr_1987; expected 348.8566666666666
quietly summarize value if role == "y1987"
scalar f28 = r(mean)
display "yr_1987 = " %20.6f f28
* f29 = yr_1988; expected 351.2416666666666
quietly summarize value if role == "y1988"
scalar f29 = r(mean)
display "yr_1988 = " %20.6f f29
* f30 = yr_1989; expected 352.7066666666667
quietly summarize value if role == "y1989"
scalar f30 = r(mean)
display "yr_1989 = " %20.6f f30
* f31 = yr_1990; expected 353.9916666666666
quietly summarize value if role == "y1990"
scalar f31 = r(mean)
display "yr_1990 = " %20.6f f31
* f32 = yr_1991; expected 355.3933333333334
quietly summarize value if role == "y1991"
scalar f32 = r(mean)
display "yr_1991 = " %20.6f f32
* f33 = yr_1992; expected 356.175
quietly summarize value if role == "y1992"
scalar f33 = r(mean)
display "yr_1992 = " %20.6f f33
* f34 = yr_1993; expected 356.8475
quietly summarize value if role == "y1993"
scalar f34 = r(mean)
display "yr_1993 = " %20.6f f34
* f35 = yr_1994; expected 358.71333333333337
quietly summarize value if role == "y1994"
scalar f35 = r(mean)
display "yr_1994 = " %20.6f f35
* f36 = yr_1995; expected 360.7275
quietly summarize value if role == "y1995"
scalar f36 = r(mean)
display "yr_1995 = " %20.6f f36
* f37 = yr_1996; expected 362.5108333333333
quietly summarize value if role == "y1996"
scalar f37 = r(mean)
display "yr_1996 = " %20.6f f37
* f38 = yr_1997; expected 363.6483333333333
quietly summarize value if role == "y1997"
scalar f38 = r(mean)
display "yr_1997 = " %20.6f f38
* f39 = yr_1998; expected 366.52500000000003
quietly summarize value if role == "y1998"
scalar f39 = r(mean)
display "yr_1998 = " %20.6f f39
* f40 = yr_1999; expected 368.21416666666664
quietly summarize value if role == "y1999"
scalar f40 = r(mean)
display "yr_1999 = " %20.6f f40
* f41 = yr_2000; expected 369.38416666666666
quietly summarize value if role == "y2000"
scalar f41 = r(mean)
display "yr_2000 = " %20.6f f41
* f42 = yr_2001; expected 370.9391666666667
quietly summarize value if role == "y2001"
scalar f42 = r(mean)
display "yr_2001 = " %20.6f f42
* f43 = yr_2002; expected 373.0233333333333
quietly summarize value if role == "y2002"
scalar f43 = r(mean)
display "yr_2002 = " %20.6f f43
* f44 = yr_2003; expected 375.5725
quietly summarize value if role == "y2003"
scalar f44 = r(mean)
display "yr_2003 = " %20.6f f44
* f45 = yr_2004; expected 377.30833333333334
quietly summarize value if role == "y2004"
scalar f45 = r(mean)
display "yr_2004 = " %20.6f f45
* f46 = yr_2005; expected 379.56749999999994
quietly summarize value if role == "y2005"
scalar f46 = r(mean)
display "yr_2005 = " %20.6f f46
* f47 = yr_2006; expected 381.77416666666664
quietly summarize value if role == "y2006"
scalar f47 = r(mean)
display "yr_2006 = " %20.6f f47
* f48 = yr_2007; expected 383.5625
quietly summarize value if role == "y2007"
scalar f48 = r(mean)
display "yr_2007 = " %20.6f f48
* f49 = yr_2008; expected 385.41833333333335
quietly summarize value if role == "y2008"
scalar f49 = r(mean)
display "yr_2008 = " %20.6f f49
* f50 = yr_2009; expected 387.3441666666667
quietly summarize value if role == "y2009"
scalar f50 = r(mean)
display "yr_2009 = " %20.6f f50
* f51 = yr_2010; expected 389.91333333333336
quietly summarize value if role == "y2010"
scalar f51 = r(mean)
display "yr_2010 = " %20.6f f51
* f52 = yr_2011; expected 391.69416666666666
quietly summarize value if role == "y2011"
scalar f52 = r(mean)
display "yr_2011 = " %20.6f f52
* f53 = yr_2012; expected 393.9483333333333
quietly summarize value if role == "y2012"
scalar f53 = r(mean)
display "yr_2012 = " %20.6f f53
* f54 = yr_2013; expected 396.64916666666664
quietly summarize value if role == "y2013"
scalar f54 = r(mean)
display "yr_2013 = " %20.6f f54
* f55 = yr_2014; expected 398.705
quietly summarize value if role == "y2014"
scalar f55 = r(mean)
display "yr_2014 = " %20.6f f55
* f56 = yr_2015; expected 400.8666666666666
quietly summarize value if role == "y2015"
scalar f56 = r(mean)
display "yr_2015 = " %20.6f f56
* f57 = yr_2016; expected 404.2091666666667
quietly summarize value if role == "y2016"
scalar f57 = r(mean)
display "yr_2016 = " %20.6f f57
* f58 = yr_2017; expected 406.5158333333333
quietly summarize value if role == "y2017"
scalar f58 = r(mean)
display "yr_2017 = " %20.6f f58
* f59 = yr_2018; expected 408.5275
quietly summarize value if role == "y2018"
scalar f59 = r(mean)
display "yr_2018 = " %20.6f f59
* f60 = yr_2019; expected 411.4241666666667
quietly summarize value if role == "y2019"
scalar f60 = r(mean)
display "yr_2019 = " %20.6f f60
* f61 = yr_2020; expected 413.9475
quietly summarize value if role == "y2020"
scalar f61 = r(mean)
display "yr_2020 = " %20.6f f61
* f62 = yr_2021; expected 416.1133333333333
quietly summarize value if role == "y2021"
scalar f62 = r(mean)
display "yr_2021 = " %20.6f f62
* f63 = yr_2022; expected 418.2175
quietly summarize value if role == "y2022"
scalar f63 = r(mean)
display "yr_2022 = " %20.6f f63
* f64 = yr_2023; expected 420.7733333333333
quietly summarize value if role == "y2023"
scalar f64 = r(mean)
display "yr_2023 = " %20.6f f64
* f65 = yr_2024; expected 424.3475
quietly summarize value if role == "y2024"
scalar f65 = r(mean)
display "yr_2024 = " %20.6f f65
* f66 = yr_2025; expected 427.0291666666667
quietly summarize value if role == "y2025"
scalar f66 = r(mean)
display "yr_2025 = " %20.6f f66
* f67 = m_1959; expected 313.84
quietly summarize value if role == "m1959"
assert r(N) == 1
scalar f67 = r(mean)
display "m_1959 = " %20.6f f67
* f68 = m_1990; expected 350.77
quietly summarize value if role == "m1990"
assert r(N) == 1
scalar f68 = r(mean)
display "m_1990 = " %20.6f f68
* f69 = m_2026; expected 425.61
quietly summarize value if role == "m2026"
assert r(N) == 1
scalar f69 = r(mean)
display "m_2026 = " %20.6f f69
* f70 = now_vs_1990; expected 74.84000000000003
scalar f70 = f69-f68
display "now_vs_1990 = " %20.6f f70
* f71 = now_vs_1990_pct; expected 21.335918122986584
scalar f71 = (f69/f68-1)*100
display "now_vs_1990_pct = " %20.6f f71
