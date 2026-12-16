* Reprint the figures of question q521 of chain 920 from q521.csv (Stata; not run here).
* Where in Britain does a home burn the most gas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q521.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = c_east_midlands_2024; expected 22034497.776
quietly summarize value if role == "c_east_midlands_2024"
assert r(N) == 1
scalar f1 = r(mean)
display "c_east_midlands_2024 = " %20.6f f1
* f2 = m_east_midlands_2024; expected 1931236.0
quietly summarize value if role == "m_east_midlands_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "m_east_midlands_2024 = " %20.6f f2
* f3 = mwh_per_home_east_midlands_2024; expected 11.409531396473554
scalar f3 = f1/f2
display "mwh_per_home_east_midlands_2024 = " %20.6f f3
* f4 = kwh_per_home_east_midlands_2024; expected 11409.531396473554
scalar f4 = f3*1000
display "kwh_per_home_east_midlands_2024 = " %20.6f f4
* f5 = c_east_of_england_2024; expected 25690772.274
quietly summarize value if role == "c_east_of_england_2024"
assert r(N) == 1
scalar f5 = r(mean)
display "c_east_of_england_2024 = " %20.6f f5
* f6 = m_east_of_england_2024; expected 2244616.0
quietly summarize value if role == "m_east_of_england_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "m_east_of_england_2024 = " %20.6f f6
* f7 = mwh_per_home_east_of_england_2024; expected 11.445508841601415
scalar f7 = f5/f6
display "mwh_per_home_east_of_england_2024 = " %20.6f f7
* f8 = kwh_per_home_east_of_england_2024; expected 11445.508841601415
scalar f8 = f7*1000
display "kwh_per_home_east_of_england_2024 = " %20.6f f8
* f9 = c_london_2024; expected 35792918.711
quietly summarize value if role == "c_london_2024"
assert r(N) == 1
scalar f9 = r(mean)
display "c_london_2024 = " %20.6f f9
* f10 = m_london_2024; expected 2998751.0
quietly summarize value if role == "m_london_2024"
assert r(N) == 1
scalar f10 = r(mean)
display "m_london_2024 = " %20.6f f10
* f11 = mwh_per_home_london_2024; expected 11.93594223428354
scalar f11 = f9/f10
display "mwh_per_home_london_2024 = " %20.6f f11
* f12 = kwh_per_home_london_2024; expected 11935.94223428354
scalar f12 = f11*1000
display "kwh_per_home_london_2024 = " %20.6f f12
* f13 = c_north_east_2024; expected 13471171.946
quietly summarize value if role == "c_north_east_2024"
assert r(N) == 1
scalar f13 = r(mean)
display "c_north_east_2024 = " %20.6f f13
* f14 = m_north_east_2024; expected 1170949.0
quietly summarize value if role == "m_north_east_2024"
assert r(N) == 1
scalar f14 = r(mean)
display "m_north_east_2024 = " %20.6f f14
* f15 = mwh_per_home_north_east_2024; expected 11.504490755788682
scalar f15 = f13/f14
display "mwh_per_home_north_east_2024 = " %20.6f f15
* f16 = kwh_per_home_north_east_2024; expected 11504.490755788682
scalar f16 = f15*1000
display "kwh_per_home_north_east_2024 = " %20.6f f16
* f17 = c_north_west_2024; expected 33841192.833
quietly summarize value if role == "c_north_west_2024"
assert r(N) == 1
scalar f17 = r(mean)
display "c_north_west_2024 = " %20.6f f17
* f18 = m_north_west_2024; expected 3040306.0
quietly summarize value if role == "m_north_west_2024"
assert r(N) == 1
scalar f18 = r(mean)
display "m_north_west_2024 = " %20.6f f18
* f19 = mwh_per_home_north_west_2024; expected 11.130850918624638
scalar f19 = f17/f18
display "mwh_per_home_north_west_2024 = " %20.6f f19
* f20 = kwh_per_home_north_west_2024; expected 11130.850918624637
scalar f20 = f19*1000
display "kwh_per_home_north_west_2024 = " %20.6f f20
* f21 = c_south_east_2024; expected 40478814.245
quietly summarize value if role == "c_south_east_2024"
assert r(N) == 1
scalar f21 = r(mean)
display "c_south_east_2024 = " %20.6f f21
* f22 = m_south_east_2024; expected 3460481.0
quietly summarize value if role == "m_south_east_2024"
assert r(N) == 1
scalar f22 = r(mean)
display "m_south_east_2024 = " %20.6f f22
* f23 = mwh_per_home_south_east_2024; expected 11.697453112732015
scalar f23 = f21/f22
display "mwh_per_home_south_east_2024 = " %20.6f f23
* f24 = kwh_per_home_south_east_2024; expected 11697.453112732015
scalar f24 = f23*1000
display "kwh_per_home_south_east_2024 = " %20.6f f24
* f25 = c_south_west_2024; expected 19971805.297
quietly summarize value if role == "c_south_west_2024"
assert r(N) == 1
scalar f25 = r(mean)
display "c_south_west_2024 = " %20.6f f25
* f26 = m_south_west_2024; expected 2013841.0
quietly summarize value if role == "m_south_west_2024"
assert r(N) == 1
scalar f26 = r(mean)
display "m_south_west_2024 = " %20.6f f26
* f27 = mwh_per_home_south_west_2024; expected 9.917270180217802
scalar f27 = f25/f26
display "mwh_per_home_south_west_2024 = " %20.6f f27
* f28 = kwh_per_home_south_west_2024; expected 9917.270180217802
scalar f28 = f27*1000
display "kwh_per_home_south_west_2024 = " %20.6f f28
* f29 = c_west_midlands_2024; expected 25818367.615
quietly summarize value if role == "c_west_midlands_2024"
assert r(N) == 1
scalar f29 = r(mean)
display "c_west_midlands_2024 = " %20.6f f29
* f30 = m_west_midlands_2024; expected 2240399.0
quietly summarize value if role == "m_west_midlands_2024"
assert r(N) == 1
scalar f30 = r(mean)
display "m_west_midlands_2024 = " %20.6f f30
* f31 = mwh_per_home_west_midlands_2024; expected 11.524004257723735
scalar f31 = f29/f30
display "mwh_per_home_west_midlands_2024 = " %20.6f f31
* f32 = kwh_per_home_west_midlands_2024; expected 11524.004257723735
scalar f32 = f31*1000
display "kwh_per_home_west_midlands_2024 = " %20.6f f32
* f33 = c_yorkshire_humber_2024; expected 25872386.684
quietly summarize value if role == "c_yorkshire_humber_2024"
assert r(N) == 1
scalar f33 = r(mean)
display "c_yorkshire_humber_2024 = " %20.6f f33
* f34 = m_yorkshire_humber_2024; expected 2230332.0
quietly summarize value if role == "m_yorkshire_humber_2024"
assert r(N) == 1
scalar f34 = r(mean)
display "m_yorkshire_humber_2024 = " %20.6f f34
* f35 = mwh_per_home_yorkshire_humber_2024; expected 11.60024009160968
scalar f35 = f33/f34
display "mwh_per_home_yorkshire_humber_2024 = " %20.6f f35
* f36 = kwh_per_home_yorkshire_humber_2024; expected 11600.24009160968
scalar f36 = f35*1000
display "kwh_per_home_yorkshire_humber_2024 = " %20.6f f36
* f37 = c_scotland_2024; expected 25084558.286
quietly summarize value if role == "c_scotland_2024"
assert r(N) == 1
scalar f37 = r(mean)
display "c_scotland_2024 = " %20.6f f37
* f38 = m_scotland_2024; expected 2177615.0
quietly summarize value if role == "m_scotland_2024"
assert r(N) == 1
scalar f38 = r(mean)
display "m_scotland_2024 = " %20.6f f38
* f39 = mwh_per_home_scotland_2024; expected 11.519280628577594
scalar f39 = f37/f38
display "mwh_per_home_scotland_2024 = " %20.6f f39
* f40 = kwh_per_home_scotland_2024; expected 11519.280628577593
scalar f40 = f39*1000
display "kwh_per_home_scotland_2024 = " %20.6f f40
* f41 = c_wales_2024; expected 12349653.172
quietly summarize value if role == "c_wales_2024"
assert r(N) == 1
scalar f41 = r(mean)
display "c_wales_2024 = " %20.6f f41
* f42 = m_wales_2024; expected 1175740.0
quietly summarize value if role == "m_wales_2024"
assert r(N) == 1
scalar f42 = r(mean)
display "m_wales_2024 = " %20.6f f42
* f43 = mwh_per_home_wales_2024; expected 10.503728011295014
scalar f43 = f41/f42
display "mwh_per_home_wales_2024 = " %20.6f f43
* f44 = kwh_per_home_wales_2024; expected 10503.728011295014
scalar f44 = f43*1000
display "kwh_per_home_wales_2024 = " %20.6f f44
* f45 = c_great_britain_2024; expected 280605464.567
quietly summarize value if role == "c_great_britain_2024"
assert r(N) == 1
scalar f45 = r(mean)
display "c_great_britain_2024 = " %20.6f f45
* f46 = m_great_britain_2024; expected 24702708.0
quietly summarize value if role == "m_great_britain_2024"
assert r(N) == 1
scalar f46 = r(mean)
display "m_great_britain_2024 = " %20.6f f46
* f47 = mwh_per_home_great_britain_2024; expected 11.359299740214716
scalar f47 = f45/f46
display "mwh_per_home_great_britain_2024 = " %20.6f f47
* f48 = kwh_per_home_great_britain_2024; expected 11359.299740214716
scalar f48 = f47*1000
display "kwh_per_home_great_britain_2024 = " %20.6f f48
* f49 = c_east_midlands_2015; expected 23896249.55
quietly summarize value if role == "c_east_midlands_2015"
assert r(N) == 1
scalar f49 = r(mean)
display "c_east_midlands_2015 = " %20.6f f49
* f50 = m_east_midlands_2015; expected 1761317.0
quietly summarize value if role == "m_east_midlands_2015"
assert r(N) == 1
scalar f50 = r(mean)
display "m_east_midlands_2015 = " %20.6f f50
* f51 = mwh_per_home_east_midlands_2015; expected 13.567262196413253
scalar f51 = f49/f50
display "mwh_per_home_east_midlands_2015 = " %20.6f f51
* f52 = kwh_per_home_east_midlands_2015; expected 13567.262196413252
scalar f52 = f51*1000
display "kwh_per_home_east_midlands_2015 = " %20.6f f52
* f53 = c_east_of_england_2015; expected 28093954.963
quietly summarize value if role == "c_east_of_england_2015"
assert r(N) == 1
scalar f53 = r(mean)
display "c_east_of_england_2015 = " %20.6f f53
* f54 = m_east_of_england_2015; expected 2059484.0
quietly summarize value if role == "m_east_of_england_2015"
assert r(N) == 1
scalar f54 = r(mean)
display "m_east_of_england_2015 = " %20.6f f54
* f55 = mwh_per_home_east_of_england_2015; expected 13.641259151806958
scalar f55 = f53/f54
display "mwh_per_home_east_of_england_2015 = " %20.6f f55
* f56 = kwh_per_home_east_of_england_2015; expected 13641.259151806958
scalar f56 = f55*1000
display "kwh_per_home_east_of_england_2015 = " %20.6f f56
* f57 = c_london_2015; expected 40065782.698
quietly summarize value if role == "c_london_2015"
assert r(N) == 1
scalar f57 = r(mean)
display "c_london_2015 = " %20.6f f57
* f58 = m_london_2015; expected 2969156.0
quietly summarize value if role == "m_london_2015"
assert r(N) == 1
scalar f58 = r(mean)
display "m_london_2015 = " %20.6f f58
* f59 = mwh_per_home_london_2015; expected 13.49399718236428
scalar f59 = f57/f58
display "mwh_per_home_london_2015 = " %20.6f f59
* f60 = kwh_per_home_london_2015; expected 13493.99718236428
scalar f60 = f59*1000
display "kwh_per_home_london_2015 = " %20.6f f60
* f61 = c_north_east_2015; expected 14799529.64
quietly summarize value if role == "c_north_east_2015"
assert r(N) == 1
scalar f61 = r(mean)
display "c_north_east_2015 = " %20.6f f61
* f62 = m_north_east_2015; expected 1092894.0
quietly summarize value if role == "m_north_east_2015"
assert r(N) == 1
scalar f62 = r(mean)
display "m_north_east_2015 = " %20.6f f62
* f63 = mwh_per_home_north_east_2015; expected 13.541596568377171
scalar f63 = f61/f62
display "mwh_per_home_north_east_2015 = " %20.6f f63
* f64 = kwh_per_home_north_east_2015; expected 13541.596568377172
scalar f64 = f63*1000
display "kwh_per_home_north_east_2015 = " %20.6f f64
* f65 = c_north_west_2015; expected 37473786.488
quietly summarize value if role == "c_north_west_2015"
assert r(N) == 1
scalar f65 = r(mean)
display "c_north_west_2015 = " %20.6f f65
* f66 = m_north_west_2015; expected 2869201.0
quietly summarize value if role == "m_north_west_2015"
assert r(N) == 1
scalar f66 = r(mean)
display "m_north_west_2015 = " %20.6f f66
* f67 = mwh_per_home_north_west_2015; expected 13.060704526451788
scalar f67 = f65/f66
display "mwh_per_home_north_west_2015 = " %20.6f f67
* f68 = kwh_per_home_north_west_2015; expected 13060.704526451787
scalar f68 = f67*1000
display "kwh_per_home_north_west_2015 = " %20.6f f68
* f69 = c_south_east_2015; expected 44008266.075
quietly summarize value if role == "c_south_east_2015"
assert r(N) == 1
scalar f69 = r(mean)
display "c_south_east_2015 = " %20.6f f69
* f70 = m_south_east_2015; expected 3191121.0
quietly summarize value if role == "m_south_east_2015"
assert r(N) == 1
scalar f70 = r(mean)
display "m_south_east_2015 = " %20.6f f70
* f71 = mwh_per_home_south_east_2015; expected 13.790848443227318
scalar f71 = f69/f70
display "mwh_per_home_south_east_2015 = " %20.6f f71
* f72 = kwh_per_home_south_east_2015; expected 13790.848443227318
scalar f72 = f71*1000
display "kwh_per_home_south_east_2015 = " %20.6f f72
* f73 = c_south_west_2015; expected 21791727.176
quietly summarize value if role == "c_south_west_2015"
assert r(N) == 1
scalar f73 = r(mean)
display "c_south_west_2015 = " %20.6f f73
* f74 = m_south_west_2015; expected 1844375.0
quietly summarize value if role == "m_south_west_2015"
assert r(N) == 1
scalar f74 = r(mean)
display "m_south_west_2015 = " %20.6f f74
* f75 = mwh_per_home_south_west_2015; expected 11.81523669318875
scalar f75 = f73/f74
display "mwh_per_home_south_west_2015 = " %20.6f f75
* f76 = kwh_per_home_south_west_2015; expected 11815.23669318875
scalar f76 = f75*1000
display "kwh_per_home_south_west_2015 = " %20.6f f76
* f77 = c_west_midlands_2015; expected 28000774.782
quietly summarize value if role == "c_west_midlands_2015"
assert r(N) == 1
scalar f77 = r(mean)
display "c_west_midlands_2015 = " %20.6f f77
* f78 = m_west_midlands_2015; expected 2093516.0
quietly summarize value if role == "m_west_midlands_2015"
assert r(N) == 1
scalar f78 = r(mean)
display "m_west_midlands_2015 = " %20.6f f78
* f79 = mwh_per_home_west_midlands_2015; expected 13.374999179370972
scalar f79 = f77/f78
display "mwh_per_home_west_midlands_2015 = " %20.6f f79
* f80 = kwh_per_home_west_midlands_2015; expected 13374.999179370972
scalar f80 = f79*1000
display "kwh_per_home_west_midlands_2015 = " %20.6f f80
* f81 = c_yorkshire_humber_2015; expected 29091883.444
quietly summarize value if role == "c_yorkshire_humber_2015"
assert r(N) == 1
scalar f81 = r(mean)
display "c_yorkshire_humber_2015 = " %20.6f f81
* f82 = m_yorkshire_humber_2015; expected 2101608.0
quietly summarize value if role == "m_yorkshire_humber_2015"
assert r(N) == 1
scalar f82 = r(mean)
display "m_yorkshire_humber_2015 = " %20.6f f82
* f83 = mwh_per_home_yorkshire_humber_2015; expected 13.842678293953963
scalar f83 = f81/f82
display "mwh_per_home_yorkshire_humber_2015 = " %20.6f f83
* f84 = kwh_per_home_yorkshire_humber_2015; expected 13842.678293953963
scalar f84 = f83*1000
display "kwh_per_home_yorkshire_humber_2015 = " %20.6f f84
* f85 = c_scotland_2015; expected 27475056.679
quietly summarize value if role == "c_scotland_2015"
assert r(N) == 1
scalar f85 = r(mean)
display "c_scotland_2015 = " %20.6f f85
* f86 = m_scotland_2015; expected 1987216.0
quietly summarize value if role == "m_scotland_2015"
assert r(N) == 1
scalar f86 = r(mean)
display "m_scotland_2015 = " %20.6f f86
* f87 = mwh_per_home_scotland_2015; expected 13.825903514766388
scalar f87 = f85/f86
display "mwh_per_home_scotland_2015 = " %20.6f f87
* f88 = kwh_per_home_scotland_2015; expected 13825.903514766387
scalar f88 = f87*1000
display "kwh_per_home_scotland_2015 = " %20.6f f88
* f89 = c_wales_2015; expected 13871002.852
quietly summarize value if role == "c_wales_2015"
assert r(N) == 1
scalar f89 = r(mean)
display "c_wales_2015 = " %20.6f f89
* f90 = m_wales_2015; expected 1111936.0
quietly summarize value if role == "m_wales_2015"
assert r(N) == 1
scalar f90 = r(mean)
display "m_wales_2015 = " %20.6f f90
* f91 = mwh_per_home_wales_2015; expected 12.474641393029815
scalar f91 = f89/f90
display "mwh_per_home_wales_2015 = " %20.6f f91
* f92 = kwh_per_home_wales_2015; expected 12474.641393029815
scalar f92 = f91*1000
display "kwh_per_home_wales_2015 = " %20.6f f92
* f93 = c_great_britain_2015; expected 308683488.534
quietly summarize value if role == "c_great_britain_2015"
assert r(N) == 1
scalar f93 = r(mean)
display "c_great_britain_2015 = " %20.6f f93
* f94 = m_great_britain_2015; expected 23090318.0
quietly summarize value if role == "m_great_britain_2015"
assert r(N) == 1
scalar f94 = r(mean)
display "m_great_britain_2015 = " %20.6f f94
* f95 = mwh_per_home_great_britain_2015; expected 13.36852478748885
scalar f95 = f93/f94
display "mwh_per_home_great_britain_2015 = " %20.6f f95
* f96 = kwh_per_home_great_britain_2015; expected 13368.52478748885
scalar f96 = f95*1000
display "kwh_per_home_great_britain_2015 = " %20.6f f96
