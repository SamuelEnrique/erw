* Reprint the figures of question q508 of chain 920 from q508.csv (Stata; not run here).
* Does Britain now buy more electricity from its neighbours than it sells them?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q508.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = imports_mwh_2025; expected 43929487.9
quietly summarize value if role == "imports_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "imports_mwh_2025 = " %20.6f f1
* f2 = exports_mwh_2025; expected 14199730.8
quietly summarize value if role == "exports_2025"
assert r(N) == 1
scalar f2 = r(mean)
display "exports_mwh_2025 = " %20.6f f2
* f3 = net_imports_mwh_2025; expected 29729757.1
quietly summarize value if role == "net_imports_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "net_imports_mwh_2025 = " %20.6f f3
* f4 = imports_mwh_2015; expected 22960871.44
quietly summarize value if role == "imports_2015"
assert r(N) == 1
scalar f4 = r(mean)
display "imports_mwh_2015 = " %20.6f f4
* f5 = exports_mwh_2015; expected 1855312.622
quietly summarize value if role == "exports_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "exports_mwh_2015 = " %20.6f f5
* f6 = net_imports_mwh_2015; expected 21105558.818
quietly summarize value if role == "net_imports_2015"
assert r(N) == 1
scalar f6 = r(mean)
display "net_imports_mwh_2015 = " %20.6f f6
* f7 = net_imports_mwh_2025_belgium; expected 1990198.5
quietly summarize value if role == "link_belgium"
assert r(N) == 1
scalar f7 = r(mean)
display "net_imports_mwh_2025_belgium = " %20.6f f7
* f8 = net_imports_mwh_2025_denmark; expected 2542211.5
quietly summarize value if role == "link_denmark"
assert r(N) == 1
scalar f8 = r(mean)
display "net_imports_mwh_2025_denmark = " %20.6f f8
* f9 = net_imports_mwh_2025_france; expected 21936444.5
quietly summarize value if role == "link_france"
assert r(N) == 1
scalar f9 = r(mean)
display "net_imports_mwh_2025_france = " %20.6f f9
* f10 = net_imports_mwh_2025_ireland_northern_ireland; expected -1640883.4
quietly summarize value if role == "link_ireland_northern_ireland"
assert r(N) == 1
scalar f10 = r(mean)
display "net_imports_mwh_2025_ireland_northern_ireland = " %20.6f f10
* f11 = net_imports_mwh_2025_ireland_wales; expected -4499424.0
quietly summarize value if role == "link_ireland_wales"
assert r(N) == 1
scalar f11 = r(mean)
display "net_imports_mwh_2025_ireland_wales = " %20.6f f11
* f12 = net_imports_mwh_2025_netherlands; expected 440946.5
quietly summarize value if role == "link_netherlands"
assert r(N) == 1
scalar f12 = r(mean)
display "net_imports_mwh_2025_netherlands = " %20.6f f12
* f13 = net_imports_mwh_2025_norway; expected 8960263.5
quietly summarize value if role == "link_norway"
assert r(N) == 1
scalar f13 = r(mean)
display "net_imports_mwh_2025_norway = " %20.6f f13
* f14 = imports_over_exports_2025; expected 3.0936845577382353
scalar f14 = f1/f2
display "imports_over_exports_2025 = " %20.6f f14
* f15 = fr_net_1998; expected 12787372.0
quietly summarize value if role == "fr_net_1998"
assert r(N) == 1
scalar f15 = r(mean)
display "fr_net_1998 = " %20.6f f15
* f16 = fr_net_1999; expected 14484490.0
quietly summarize value if role == "fr_net_1999"
assert r(N) == 1
scalar f16 = r(mean)
display "fr_net_1999 = " %20.6f f16
* f17 = fr_net_2000; expected 14266310.0
quietly summarize value if role == "fr_net_2000"
assert r(N) == 1
scalar f17 = r(mean)
display "fr_net_2000 = " %20.6f f17
* f18 = fr_net_2001; expected 10369451.0
quietly summarize value if role == "fr_net_2001"
assert r(N) == 1
scalar f18 = r(mean)
display "fr_net_2001 = " %20.6f f18
* f19 = fr_net_2002; expected 8421433.0
quietly summarize value if role == "fr_net_2002"
assert r(N) == 1
scalar f19 = r(mean)
display "fr_net_2002 = " %20.6f f19
* f20 = fr_net_2003; expected 2127240.0
quietly summarize value if role == "fr_net_2003"
assert r(N) == 1
scalar f20 = r(mean)
display "fr_net_2003 = " %20.6f f20
* f21 = fr_net_2004; expected 9298723.0
quietly summarize value if role == "fr_net_2004"
assert r(N) == 1
scalar f21 = r(mean)
display "fr_net_2004 = " %20.6f f21
* f22 = fr_net_2005; expected 10393909.0
quietly summarize value if role == "fr_net_2005"
assert r(N) == 1
scalar f22 = r(mean)
display "fr_net_2005 = " %20.6f f22
* f23 = fr_net_2006; expected 9730862.311
quietly summarize value if role == "fr_net_2006"
assert r(N) == 1
scalar f23 = r(mean)
display "fr_net_2006 = " %20.6f f23
* f24 = fr_net_2007; expected 6545714.0
quietly summarize value if role == "fr_net_2007"
assert r(N) == 1
scalar f24 = r(mean)
display "fr_net_2007 = " %20.6f f24
* f25 = fr_net_2008; expected 11243877.375
quietly summarize value if role == "fr_net_2008"
assert r(N) == 1
scalar f25 = r(mean)
display "fr_net_2008 = " %20.6f f25
* f26 = fr_net_2009; expected 3227703.565
quietly summarize value if role == "fr_net_2009"
assert r(N) == 1
scalar f26 = r(mean)
display "fr_net_2009 = " %20.6f f26
* f27 = fr_net_2010; expected 2895216.345
quietly summarize value if role == "fr_net_2010"
assert r(N) == 1
scalar f27 = r(mean)
display "fr_net_2010 = " %20.6f f27
* f28 = fr_net_2011; expected 4677678.216
quietly summarize value if role == "fr_net_2011"
assert r(N) == 1
scalar f28 = r(mean)
display "fr_net_2011 = " %20.6f f28
* f29 = fr_net_2012; expected 6364712.08
quietly summarize value if role == "fr_net_2012"
assert r(N) == 1
scalar f29 = r(mean)
display "fr_net_2012 = " %20.6f f29
* f30 = fr_net_2013; expected 10302382.927
quietly summarize value if role == "fr_net_2013"
assert r(N) == 1
scalar f30 = r(mean)
display "fr_net_2013 = " %20.6f f30
* f31 = fr_net_2014; expected 14951363.404
quietly summarize value if role == "fr_net_2014"
assert r(N) == 1
scalar f31 = r(mean)
display "fr_net_2014 = " %20.6f f31
* f32 = fr_net_2015; expected 13837958.7
quietly summarize value if role == "fr_net_2015"
assert r(N) == 1
scalar f32 = r(mean)
display "fr_net_2015 = " %20.6f f32
* f33 = fr_net_2016; expected 9727660.565
quietly summarize value if role == "fr_net_2016"
assert r(N) == 1
scalar f33 = r(mean)
display "fr_net_2016 = " %20.6f f33
* f34 = fr_net_2017; expected 7181352.0
quietly summarize value if role == "fr_net_2017"
assert r(N) == 1
scalar f34 = r(mean)
display "fr_net_2017 = " %20.6f f34
* f35 = fr_net_2018; expected 12890296.0
quietly summarize value if role == "fr_net_2018"
assert r(N) == 1
scalar f35 = r(mean)
display "fr_net_2018 = " %20.6f f35
* f36 = fr_net_2019; expected 11146752.0
quietly summarize value if role == "fr_net_2019"
assert r(N) == 1
scalar f36 = r(mean)
display "fr_net_2019 = " %20.6f f36
* f37 = fr_net_2020; expected 8732259.0
quietly summarize value if role == "fr_net_2020"
assert r(N) == 1
scalar f37 = r(mean)
display "fr_net_2020 = " %20.6f f37
* f38 = fr_net_2021; expected 13681348.0
quietly summarize value if role == "fr_net_2021"
assert r(N) == 1
scalar f38 = r(mean)
display "fr_net_2021 = " %20.6f f38
* f39 = fr_net_2022; expected -9983570.5
quietly summarize value if role == "fr_net_2022"
assert r(N) == 1
scalar f39 = r(mean)
display "fr_net_2022 = " %20.6f f39
* f40 = fr_net_2023; expected 12868015.5
quietly summarize value if role == "fr_net_2023"
assert r(N) == 1
scalar f40 = r(mean)
display "fr_net_2023 = " %20.6f f40
* f41 = fr_net_2024; expected 19450174.0
quietly summarize value if role == "fr_net_2024"
assert r(N) == 1
scalar f41 = r(mean)
display "fr_net_2024 = " %20.6f f41
* f42 = fr_net_2025; expected 21936444.5
quietly summarize value if role == "fr_net_2025"
assert r(N) == 1
scalar f42 = r(mean)
display "fr_net_2025 = " %20.6f f42
* f43 = uk_exports_1998; expected 130580.0
quietly summarize value if role == "uk_exports_1998"
assert r(N) == 1
scalar f43 = r(mean)
display "uk_exports_1998 = " %20.6f f43
* f44 = uk_exports_1999; expected 262854.0
quietly summarize value if role == "uk_exports_1999"
assert r(N) == 1
scalar f44 = r(mean)
display "uk_exports_1999 = " %20.6f f44
* f45 = uk_exports_2000; expected 134045.0
quietly summarize value if role == "uk_exports_2000"
assert r(N) == 1
scalar f45 = r(mean)
display "uk_exports_2000 = " %20.6f f45
* f46 = uk_exports_2001; expected 263645.0
quietly summarize value if role == "uk_exports_2001"
assert r(N) == 1
scalar f46 = r(mean)
display "uk_exports_2001 = " %20.6f f46
* f47 = uk_exports_2002; expected 768574.0
quietly summarize value if role == "uk_exports_2002"
assert r(N) == 1
scalar f47 = r(mean)
display "uk_exports_2002 = " %20.6f f47
* f48 = uk_exports_2003; expected 2958988.0
quietly summarize value if role == "uk_exports_2003"
assert r(N) == 1
scalar f48 = r(mean)
display "uk_exports_2003 = " %20.6f f48
* f49 = uk_exports_2004; expected 2302485.0
quietly summarize value if role == "uk_exports_2004"
assert r(N) == 1
scalar f49 = r(mean)
display "uk_exports_2004 = " %20.6f f49
* f50 = uk_exports_2005; expected 2839179.0
quietly summarize value if role == "uk_exports_2005"
assert r(N) == 1
scalar f50 = r(mean)
display "uk_exports_2005 = " %20.6f f50
* f51 = uk_exports_2006; expected 2649279.971
quietly summarize value if role == "uk_exports_2006"
assert r(N) == 1
scalar f51 = r(mean)
display "uk_exports_2006 = " %20.6f f51
* f52 = uk_exports_2007; expected 3398405.0
quietly summarize value if role == "uk_exports_2007"
assert r(N) == 1
scalar f52 = r(mean)
display "uk_exports_2007 = " %20.6f f52
* f53 = uk_exports_2008; expected 1271576.226
quietly summarize value if role == "uk_exports_2008"
assert r(N) == 1
scalar f53 = r(mean)
display "uk_exports_2008 = " %20.6f f53
* f54 = uk_exports_2009; expected 3748253.752
quietly summarize value if role == "uk_exports_2009"
assert r(N) == 1
scalar f54 = r(mean)
display "uk_exports_2009 = " %20.6f f54
* f55 = uk_exports_2010; expected 4482003.416
quietly summarize value if role == "uk_exports_2010"
assert r(N) == 1
scalar f55 = r(mean)
display "uk_exports_2010 = " %20.6f f55
* f56 = uk_exports_2011; expected 2466979.489
quietly summarize value if role == "uk_exports_2011"
assert r(N) == 1
scalar f56 = r(mean)
display "uk_exports_2011 = " %20.6f f56
* f57 = uk_exports_2012; expected 1910394.508
quietly summarize value if role == "uk_exports_2012"
assert r(N) == 1
scalar f57 = r(mean)
display "uk_exports_2012 = " %20.6f f57
* f58 = uk_exports_2013; expected 3101920.818
quietly summarize value if role == "uk_exports_2013"
assert r(N) == 1
scalar f58 = r(mean)
display "uk_exports_2013 = " %20.6f f58
* f59 = uk_exports_2014; expected 2723347.075
quietly summarize value if role == "uk_exports_2014"
assert r(N) == 1
scalar f59 = r(mean)
display "uk_exports_2014 = " %20.6f f59
* f60 = uk_exports_2015; expected 1855312.622
quietly summarize value if role == "uk_exports_2015"
assert r(N) == 1
scalar f60 = r(mean)
display "uk_exports_2015 = " %20.6f f60
* f61 = uk_exports_2016; expected 2272866.072
quietly summarize value if role == "uk_exports_2016"
assert r(N) == 1
scalar f61 = r(mean)
display "uk_exports_2016 = " %20.6f f61
* f62 = uk_exports_2017; expected 3407049.2
quietly summarize value if role == "uk_exports_2017"
assert r(N) == 1
scalar f62 = r(mean)
display "uk_exports_2017 = " %20.6f f62
* f63 = uk_exports_2018; expected 2224763.9
quietly summarize value if role == "uk_exports_2018"
assert r(N) == 1
scalar f63 = r(mean)
display "uk_exports_2018 = " %20.6f f63
* f64 = uk_exports_2019; expected 3385116.5
quietly summarize value if role == "uk_exports_2019"
assert r(N) == 1
scalar f64 = r(mean)
display "uk_exports_2019 = " %20.6f f64
* f65 = uk_exports_2020; expected 4480842.55
quietly summarize value if role == "uk_exports_2020"
assert r(N) == 1
scalar f65 = r(mean)
display "uk_exports_2020 = " %20.6f f65
* f66 = uk_exports_2021; expected 4194316.0
quietly summarize value if role == "uk_exports_2021"
assert r(N) == 1
scalar f66 = r(mean)
display "uk_exports_2021 = " %20.6f f66
* f67 = uk_exports_2022; expected 20815955.3
quietly summarize value if role == "uk_exports_2022"
assert r(N) == 1
scalar f67 = r(mean)
display "uk_exports_2022 = " %20.6f f67
* f68 = uk_exports_2023; expected 9485550.6
quietly summarize value if role == "uk_exports_2023"
assert r(N) == 1
scalar f68 = r(mean)
display "uk_exports_2023 = " %20.6f f68
* f69 = uk_exports_2024; expected 10325126.1
quietly summarize value if role == "uk_exports_2024"
assert r(N) == 1
scalar f69 = r(mean)
display "uk_exports_2024 = " %20.6f f69
* f70 = uk_exports_2025; expected 14199730.8
quietly summarize value if role == "uk_exports_2025"
assert r(N) == 1
scalar f70 = r(mean)
display "uk_exports_2025 = " %20.6f f70
* f71 = uk_imports_1998; expected 12839329.0
quietly summarize value if role == "uk_imports_1998"
assert r(N) == 1
scalar f71 = r(mean)
display "uk_imports_1998 = " %20.6f f71
* f72 = uk_imports_1999; expected 14507217.0
quietly summarize value if role == "uk_imports_1999"
assert r(N) == 1
scalar f72 = r(mean)
display "uk_imports_1999 = " %20.6f f72
* f73 = uk_imports_2000; expected 14308243.0
quietly summarize value if role == "uk_imports_2000"
assert r(N) == 1
scalar f73 = r(mean)
display "uk_imports_2000 = " %20.6f f73
* f74 = uk_imports_2001; expected 10663484.0
quietly summarize value if role == "uk_imports_2001"
assert r(N) == 1
scalar f74 = r(mean)
display "uk_imports_2001 = " %20.6f f74
* f75 = uk_imports_2002; expected 9182459.0
quietly summarize value if role == "uk_imports_2002"
assert r(N) == 1
scalar f75 = r(mean)
display "uk_imports_2002 = " %20.6f f75
* f76 = uk_imports_2003; expected 5119300.0
quietly summarize value if role == "uk_imports_2003"
assert r(N) == 1
scalar f76 = r(mean)
display "uk_imports_2003 = " %20.6f f76
* f77 = uk_imports_2004; expected 10027322.0
quietly summarize value if role == "uk_imports_2004"
assert r(N) == 1
scalar f77 = r(mean)
display "uk_imports_2004 = " %20.6f f77
* f78 = uk_imports_2005; expected 11160065.0
quietly summarize value if role == "uk_imports_2005"
assert r(N) == 1
scalar f78 = r(mean)
display "uk_imports_2005 = " %20.6f f78
* f79 = uk_imports_2006; expected 10602133.282
quietly summarize value if role == "uk_imports_2006"
assert r(N) == 1
scalar f79 = r(mean)
display "uk_imports_2006 = " %20.6f f79
* f80 = uk_imports_2007; expected 8615405.0
quietly summarize value if role == "uk_imports_2007"
assert r(N) == 1
scalar f80 = r(mean)
display "uk_imports_2007 = " %20.6f f80
* f81 = uk_imports_2008; expected 12293684.784
quietly summarize value if role == "uk_imports_2008"
assert r(N) == 1
scalar f81 = r(mean)
display "uk_imports_2008 = " %20.6f f81
* f82 = uk_imports_2009; expected 6609063.022
quietly summarize value if role == "uk_imports_2009"
assert r(N) == 1
scalar f82 = r(mean)
display "uk_imports_2009 = " %20.6f f82
* f83 = uk_imports_2010; expected 7143507.035
quietly summarize value if role == "uk_imports_2010"
assert r(N) == 1
scalar f83 = r(mean)
display "uk_imports_2010 = " %20.6f f83
* f84 = uk_imports_2011; expected 8690080.419
quietly summarize value if role == "uk_imports_2011"
assert r(N) == 1
scalar f84 = r(mean)
display "uk_imports_2011 = " %20.6f f84
* f85 = uk_imports_2012; expected 13774330.428
quietly summarize value if role == "uk_imports_2012"
assert r(N) == 1
scalar f85 = r(mean)
display "uk_imports_2012 = " %20.6f f85
* f86 = uk_imports_2013; expected 17532810.705
quietly summarize value if role == "uk_imports_2013"
assert r(N) == 1
scalar f86 = r(mean)
display "uk_imports_2013 = " %20.6f f86
* f87 = uk_imports_2014; expected 23243135.428
quietly summarize value if role == "uk_imports_2014"
assert r(N) == 1
scalar f87 = r(mean)
display "uk_imports_2014 = " %20.6f f87
* f88 = uk_imports_2015; expected 22960871.44
quietly summarize value if role == "uk_imports_2015"
assert r(N) == 1
scalar f88 = r(mean)
display "uk_imports_2015 = " %20.6f f88
* f89 = uk_imports_2016; expected 20017923.38
quietly summarize value if role == "uk_imports_2016"
assert r(N) == 1
scalar f89 = r(mean)
display "uk_imports_2016 = " %20.6f f89
* f90 = uk_imports_2017; expected 18166980.2
quietly summarize value if role == "uk_imports_2017"
assert r(N) == 1
scalar f90 = r(mean)
display "uk_imports_2017 = " %20.6f f90
* f91 = uk_imports_2018; expected 21332414.9
quietly summarize value if role == "uk_imports_2018"
assert r(N) == 1
scalar f91 = r(mean)
display "uk_imports_2018 = " %20.6f f91
* f92 = uk_imports_2019; expected 24555586.6
quietly summarize value if role == "uk_imports_2019"
assert r(N) == 1
scalar f92 = r(mean)
display "uk_imports_2019 = " %20.6f f92
* f93 = uk_imports_2020; expected 22390678.36
quietly summarize value if role == "uk_imports_2020"
assert r(N) == 1
scalar f93 = r(mean)
display "uk_imports_2020 = " %20.6f f93
* f94 = uk_imports_2021; expected 28818708.6
quietly summarize value if role == "uk_imports_2021"
assert r(N) == 1
scalar f94 = r(mean)
display "uk_imports_2021 = " %20.6f f94
* f95 = uk_imports_2022; expected 15506397.9
quietly summarize value if role == "uk_imports_2022"
assert r(N) == 1
scalar f95 = r(mean)
display "uk_imports_2022 = " %20.6f f95
* f96 = uk_imports_2023; expected 33319221.3
quietly summarize value if role == "uk_imports_2023"
assert r(N) == 1
scalar f96 = r(mean)
display "uk_imports_2023 = " %20.6f f96
* f97 = uk_imports_2024; expected 43732946.3
quietly summarize value if role == "uk_imports_2024"
assert r(N) == 1
scalar f97 = r(mean)
display "uk_imports_2024 = " %20.6f f97
* f98 = uk_imports_2025; expected 43929487.9
quietly summarize value if role == "uk_imports_2025"
assert r(N) == 1
scalar f98 = r(mean)
display "uk_imports_2025 = " %20.6f f98
* f99 = imports_2025_belgium; expected 3742477.0
quietly summarize value if role == "imp25_belgium"
assert r(N) == 1
scalar f99 = r(mean)
display "imports_2025_belgium = " %20.6f f99
* f100 = imports_2025_denmark; expected 4753759.0
quietly summarize value if role == "imp25_denmark"
assert r(N) == 1
scalar f100 = r(mean)
display "imports_2025_denmark = " %20.6f f100
* f101 = imports_2025_france; expected 22620443.0
quietly summarize value if role == "imp25_france"
assert r(N) == 1
scalar f101 = r(mean)
display "imports_2025_france = " %20.6f f101
* f102 = imports_2025_ireland_northern_ireland; expected 128318.4
quietly summarize value if role == "imp25_ireland_northern_ireland"
assert r(N) == 1
scalar f102 = r(mean)
display "imports_2025_ireland_northern_ireland = " %20.6f f102
* f103 = imports_2025_ireland_wales; expected 345358.0
quietly summarize value if role == "imp25_ireland_wales"
assert r(N) == 1
scalar f103 = r(mean)
display "imports_2025_ireland_wales = " %20.6f f103
* f104 = imports_2025_netherlands; expected 2909631.0
quietly summarize value if role == "imp25_netherlands"
assert r(N) == 1
scalar f104 = r(mean)
display "imports_2025_netherlands = " %20.6f f104
* f105 = imports_2025_norway; expected 9429501.5
quietly summarize value if role == "imp25_norway"
assert r(N) == 1
scalar f105 = r(mean)
display "imports_2025_norway = " %20.6f f105
