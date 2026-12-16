* Reprint the figures of question q401 of chain 920 from q401.csv (Stata; not run here).
* How full is Lake Powell going into this winter, against a year ago and against its fullest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q401.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = af_913_newest; expected 139818.46
quietly summarize value if role == "n913"
assert r(N) == 1
scalar f1 = r(mean)
display "af_913_newest = " %20.6f f1
* f2 = af_913_year_before; expected 396160.01
quietly summarize value if role == "y913"
assert r(N) == 1
scalar f2 = r(mean)
display "af_913_year_before = " %20.6f f2
* f3 = af_913_max; expected 831720.813
quietly summarize value if role == "m913"
assert r(N) == 1
scalar f3 = r(mean)
display "af_913_max = " %20.6f f3
* f4 = change_913; expected -64.7065689442001
scalar f4 = (f1/f2-1)*100
display "change_913 = " %20.6f f4
* f5 = of_max_913; expected 16.81074440059732
scalar f5 = f1/f3*100
display "of_max_913 = " %20.6f f5
* f6 = af_914_newest; expected 109246.04
quietly summarize value if role == "n914"
assert r(N) == 1
scalar f6 = r(mean)
display "af_914_newest = " %20.6f f6
* f7 = af_914_year_before; expected 112357.8
quietly summarize value if role == "y914"
assert r(N) == 1
scalar f7 = r(mean)
display "af_914_year_before = " %20.6f f7
* f8 = af_914_max; expected 120132.031
quietly summarize value if role == "m914"
assert r(N) == 1
scalar f8 = r(mean)
display "af_914_max = " %20.6f f8
* f9 = change_914; expected -2.7695095489587818
scalar f9 = (f6/f7-1)*100
display "change_914 = " %20.6f f9
* f10 = of_max_914; expected 90.9383110321343
scalar f10 = f6/f8*100
display "of_max_914 = " %20.6f f10
* f11 = af_915_newest; expected 15767.97
quietly summarize value if role == "n915"
assert r(N) == 1
scalar f11 = r(mean)
display "af_915_newest = " %20.6f f11
* f12 = af_915_year_before; expected 16492.25
quietly summarize value if role == "y915"
assert r(N) == 1
scalar f12 = r(mean)
display "af_915_year_before = " %20.6f f12
* f13 = af_915_max; expected 20097.0
quietly summarize value if role == "m915"
assert r(N) == 1
scalar f13 = r(mean)
display "af_915_max = " %20.6f f13
* f14 = change_915; expected -4.391638496869743
scalar f14 = (f11/f12-1)*100
display "change_915 = " %20.6f f14
* f15 = of_max_915; expected 78.45932228690849
scalar f15 = f11/f13*100
display "of_max_915 = " %20.6f f15
* f16 = af_917_newest; expected 2441796.7
quietly summarize value if role == "n917"
assert r(N) == 1
scalar f16 = r(mean)
display "af_917_newest = " %20.6f f16
* f17 = af_917_year_before; expected 2994774.87
quietly summarize value if role == "y917"
assert r(N) == 1
scalar f17 = r(mean)
display "af_917_year_before = " %20.6f f17
* f18 = af_917_max; expected 3913631.0
quietly summarize value if role == "m917"
assert r(N) == 1
scalar f18 = r(mean)
display "af_917_max = " %20.6f f18
* f19 = change_917; expected -18.464765934141813
scalar f19 = (f16/f17-1)*100
display "change_917 = " %20.6f f19
* f20 = of_max_917; expected 62.39210339452034
scalar f20 = f16/f18*100
display "of_max_917 = " %20.6f f20
* f21 = bm_1969; expected 738717.5
quietly summarize value if role == "bm1969"
assert r(N) == 1
scalar f21 = r(mean)
display "bm_1969 = " %20.6f f21
* f22 = bm_1970; expected 785250.0
quietly summarize value if role == "bm1970"
assert r(N) == 1
scalar f22 = r(mean)
display "bm_1970 = " %20.6f f22
* f23 = bm_1971; expected 513885.25
quietly summarize value if role == "bm1971"
assert r(N) == 1
scalar f23 = r(mean)
display "bm_1971 = " %20.6f f23
* f24 = bm_1972; expected 533725.3
quietly summarize value if role == "bm1972"
assert r(N) == 1
scalar f24 = r(mean)
display "bm_1972 = " %20.6f f24
* f25 = bm_1973; expected 717077.375
quietly summarize value if role == "bm1973"
assert r(N) == 1
scalar f25 = r(mean)
display "bm_1973 = " %20.6f f25
* f26 = bm_1974; expected 556174.25
quietly summarize value if role == "bm1974"
assert r(N) == 1
scalar f26 = r(mean)
display "bm_1974 = " %20.6f f26
* f27 = bm_1975; expected 670392.94
quietly summarize value if role == "bm1975"
assert r(N) == 1
scalar f27 = r(mean)
display "bm_1975 = " %20.6f f27
* f28 = bm_1976; expected 590242.4
quietly summarize value if role == "bm1976"
assert r(N) == 1
scalar f28 = r(mean)
display "bm_1976 = " %20.6f f28
* f29 = bm_1977; expected 216814.2
quietly summarize value if role == "bm1977"
assert r(N) == 1
scalar f29 = r(mean)
display "bm_1977 = " %20.6f f29
* f30 = bm_1978; expected 698518.0
quietly summarize value if role == "bm1978"
assert r(N) == 1
scalar f30 = r(mean)
display "bm_1978 = " %20.6f f30
* f31 = bm_1979; expected 669481.06
quietly summarize value if role == "bm1979"
assert r(N) == 1
scalar f31 = r(mean)
display "bm_1979 = " %20.6f f31
* f32 = bm_1980; expected 707420.22
quietly summarize value if role == "bm1980"
assert r(N) == 1
scalar f32 = r(mean)
display "bm_1980 = " %20.6f f32
* f33 = bm_1981; expected 361888.09
quietly summarize value if role == "bm1981"
assert r(N) == 1
scalar f33 = r(mean)
display "bm_1981 = " %20.6f f33
* f34 = bm_1982; expected 732274.09
quietly summarize value if role == "bm1982"
assert r(N) == 1
scalar f34 = r(mean)
display "bm_1982 = " %20.6f f34
* f35 = bm_1983; expected 705557.07
quietly summarize value if role == "bm1983"
assert r(N) == 1
scalar f35 = r(mean)
display "bm_1983 = " %20.6f f35
* f36 = bm_1984; expected 781702.12
quietly summarize value if role == "bm1984"
assert r(N) == 1
scalar f36 = r(mean)
display "bm_1984 = " %20.6f f36
* f37 = bm_1985; expected 708522.22
quietly summarize value if role == "bm1985"
assert r(N) == 1
scalar f37 = r(mean)
display "bm_1985 = " %20.6f f37
* f38 = bm_1986; expected 708776.64
quietly summarize value if role == "bm1986"
assert r(N) == 1
scalar f38 = r(mean)
display "bm_1986 = " %20.6f f38
* f39 = bm_1987; expected 663236.82
quietly summarize value if role == "bm1987"
assert r(N) == 1
scalar f39 = r(mean)
display "bm_1987 = " %20.6f f39
* f40 = bm_1988; expected 438973.46
quietly summarize value if role == "bm1988"
assert r(N) == 1
scalar f40 = r(mean)
display "bm_1988 = " %20.6f f40
* f41 = bm_1989; expected 563350.61
quietly summarize value if role == "bm1989"
assert r(N) == 1
scalar f41 = r(mean)
display "bm_1989 = " %20.6f f41
* f42 = bm_1990; expected 622636.16
quietly summarize value if role == "bm1990"
assert r(N) == 1
scalar f42 = r(mean)
display "bm_1990 = " %20.6f f42
* f43 = bm_1991; expected 656257.06
quietly summarize value if role == "bm1991"
assert r(N) == 1
scalar f43 = r(mean)
display "bm_1991 = " %20.6f f43
* f44 = bm_1992; expected 579168.52
quietly summarize value if role == "bm1992"
assert r(N) == 1
scalar f44 = r(mean)
display "bm_1992 = " %20.6f f44
* f45 = bm_1993; expected 704457.16
quietly summarize value if role == "bm1993"
assert r(N) == 1
scalar f45 = r(mean)
display "bm_1993 = " %20.6f f45
* f46 = bm_1994; expected 606228.68
quietly summarize value if role == "bm1994"
assert r(N) == 1
scalar f46 = r(mean)
display "bm_1994 = " %20.6f f46
* f47 = bm_1995; expected 748886.26
quietly summarize value if role == "bm1995"
assert r(N) == 1
scalar f47 = r(mean)
display "bm_1995 = " %20.6f f47
* f48 = bm_1996; expected 672980.93
quietly summarize value if role == "bm1996"
assert r(N) == 1
scalar f48 = r(mean)
display "bm_1996 = " %20.6f f48
* f49 = bm_1997; expected 730639.44
quietly summarize value if role == "bm1997"
assert r(N) == 1
scalar f49 = r(mean)
display "bm_1997 = " %20.6f f49
* f50 = bm_1998; expected 607179.33
quietly summarize value if role == "bm1998"
assert r(N) == 1
scalar f50 = r(mean)
display "bm_1998 = " %20.6f f50
* f51 = bm_1999; expected 683039.28
quietly summarize value if role == "bm1999"
assert r(N) == 1
scalar f51 = r(mean)
display "bm_1999 = " %20.6f f51
* f52 = bm_2000; expected 528531.81
quietly summarize value if role == "bm2000"
assert r(N) == 1
scalar f52 = r(mean)
display "bm_2000 = " %20.6f f52
* f53 = bm_2001; expected 565268.6
quietly summarize value if role == "bm2001"
assert r(N) == 1
scalar f53 = r(mean)
display "bm_2001 = " %20.6f f53
* f54 = bm_2002; expected 262813.07
quietly summarize value if role == "bm2002"
assert r(N) == 1
scalar f54 = r(mean)
display "bm_2002 = " %20.6f f54
* f55 = bm_2003; expected 371429.83
quietly summarize value if role == "bm2003"
assert r(N) == 1
scalar f55 = r(mean)
display "bm_2003 = " %20.6f f55
* f56 = bm_2004; expected 478611.62
quietly summarize value if role == "bm2004"
assert r(N) == 1
scalar f56 = r(mean)
display "bm_2004 = " %20.6f f56
* f57 = bm_2005; expected 578082.33
quietly summarize value if role == "bm2005"
assert r(N) == 1
scalar f57 = r(mean)
display "bm_2005 = " %20.6f f57
* f58 = bm_2006; expected 659209.29
quietly summarize value if role == "bm2006"
assert r(N) == 1
scalar f58 = r(mean)
display "bm_2006 = " %20.6f f58
* f59 = bm_2007; expected 663648.4
quietly summarize value if role == "bm2007"
assert r(N) == 1
scalar f59 = r(mean)
display "bm_2007 = " %20.6f f59
* f60 = bm_2008; expected 609796.9
quietly summarize value if role == "bm2008"
assert r(N) == 1
scalar f60 = r(mean)
display "bm_2008 = " %20.6f f60
* f61 = bm_2009; expected 612976.13
quietly summarize value if role == "bm2009"
assert r(N) == 1
scalar f61 = r(mean)
display "bm_2009 = " %20.6f f61
* f62 = bm_2010; expected 557996.53
quietly summarize value if role == "bm2010"
assert r(N) == 1
scalar f62 = r(mean)
display "bm_2010 = " %20.6f f62
* f63 = bm_2011; expected 656338.99
quietly summarize value if role == "bm2011"
assert r(N) == 1
scalar f63 = r(mean)
display "bm_2011 = " %20.6f f63
* f64 = bm_2012; expected 326046.85
quietly summarize value if role == "bm2012"
assert r(N) == 1
scalar f64 = r(mean)
display "bm_2012 = " %20.6f f64
* f65 = bm_2013; expected 349921.12
quietly summarize value if role == "bm2013"
assert r(N) == 1
scalar f65 = r(mean)
display "bm_2013 = " %20.6f f65
* f66 = bm_2014; expected 590086.2
quietly summarize value if role == "bm2014"
assert r(N) == 1
scalar f66 = r(mean)
display "bm_2014 = " %20.6f f66
* f67 = bm_2015; expected 682038.75
quietly summarize value if role == "bm2015"
assert r(N) == 1
scalar f67 = r(mean)
display "bm_2015 = " %20.6f f67
* f68 = bm_2016; expected 622876.49
quietly summarize value if role == "bm2016"
assert r(N) == 1
scalar f68 = r(mean)
display "bm_2016 = " %20.6f f68
* f69 = bm_2017; expected 685292.9
quietly summarize value if role == "bm2017"
assert r(N) == 1
scalar f69 = r(mean)
display "bm_2017 = " %20.6f f69
* f70 = bm_2018; expected 253475.06
quietly summarize value if role == "bm2018"
assert r(N) == 1
scalar f70 = r(mean)
display "bm_2018 = " %20.6f f70
* f71 = bm_2019; expected 697116.27
quietly summarize value if role == "bm2019"
assert r(N) == 1
scalar f71 = r(mean)
display "bm_2019 = " %20.6f f71
* f72 = bm_2020; expected 397250.55
quietly summarize value if role == "bm2020"
assert r(N) == 1
scalar f72 = r(mean)
display "bm_2020 = " %20.6f f72
* f73 = bm_2021; expected 214907.21
quietly summarize value if role == "bm2021"
assert r(N) == 1
scalar f73 = r(mean)
display "bm_2021 = " %20.6f f73
* f74 = bm_2022; expected 271226.13
quietly summarize value if role == "bm2022"
assert r(N) == 1
scalar f74 = r(mean)
display "bm_2022 = " %20.6f f74
* f75 = bm_2023; expected 607885.85
quietly summarize value if role == "bm2023"
assert r(N) == 1
scalar f75 = r(mean)
display "bm_2023 = " %20.6f f75
* f76 = bm_2024; expected 527565.56
quietly summarize value if role == "bm2024"
assert r(N) == 1
scalar f76 = r(mean)
display "bm_2024 = " %20.6f f76
* f77 = bm_2025; expected 396160.01
quietly summarize value if role == "bm2025"
assert r(N) == 1
scalar f77 = r(mean)
display "bm_2025 = " %20.6f f77
* f78 = bm_2026; expected 139818.46
quietly summarize value if role == "bm2026"
assert r(N) == 1
scalar f78 = r(mean)
display "bm_2026 = " %20.6f f78
* f79 = bm_years; expected 58.0
quietly summarize value if role == "bmall"
scalar f79 = r(N)
display "bm_years = " %20.6f f79
* f80 = bm_least; expected 139818.46
quietly summarize value if role == "bmall"
scalar f80 = r(min)
display "bm_least = " %20.6f f80
* f81 = bm_least_label; expected Blue Mesa Reservoir, 2026-10-22
quietly summarize value if role == "bmall"
levelsof label if role == "bmall" & value == r(min), local(f81) clean
display "bm_least_label = `f81'"
* f82 = bm_release_mean_2026; expected 886.1582099115068
quietly summarize value if role == "rel2026"
scalar f82 = r(mean)
display "bm_release_mean_2026 = " %20.6f f82
* f83 = bm_release_days_2026; expected 365.0
quietly summarize value if role == "rel2026"
scalar f83 = r(N)
display "bm_release_days_2026 = " %20.6f f83
* f84 = bm_release_mean_2025; expected 1099.502021580822
quietly summarize value if role == "rel2025"
scalar f84 = r(mean)
display "bm_release_mean_2025 = " %20.6f f84
* f85 = bm_release_days_2025; expected 365.0
quietly summarize value if role == "rel2025"
scalar f85 = r(N)
display "bm_release_days_2025 = " %20.6f f85
