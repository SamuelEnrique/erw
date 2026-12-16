* Reprint the figures of question q265 of chain 920 from q265.csv (Stata; not run here).
* On a December day in Texas, how much dearer is wholesale power at its dearest hour than at its cheapest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q265.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hi_2025-07-01; expected 113.22
quietly summarize value if role == "h2025-07-01"
scalar f1 = r(max)
display "hi_2025-07-01 = " %20.6f f1
* f2 = lo_2025-07-01; expected 25.26
quietly summarize value if role == "h2025-07-01"
scalar f2 = r(min)
display "lo_2025-07-01 = " %20.6f f2
* f3 = gap_2025-07-01; expected 87.96
scalar f3 = f1-f2
display "gap_2025-07-01 = " %20.6f f3
* f4 = hi_2025-07-02; expected 64.71
quietly summarize value if role == "h2025-07-02"
scalar f4 = r(max)
display "hi_2025-07-02 = " %20.6f f4
* f5 = lo_2025-07-02; expected 28.77
quietly summarize value if role == "h2025-07-02"
scalar f5 = r(min)
display "lo_2025-07-02 = " %20.6f f5
* f6 = gap_2025-07-02; expected 35.94
scalar f6 = f4-f5
display "gap_2025-07-02 = " %20.6f f6
* f7 = hi_2025-07-03; expected 49.92
quietly summarize value if role == "h2025-07-03"
scalar f7 = r(max)
display "hi_2025-07-03 = " %20.6f f7
* f8 = lo_2025-07-03; expected 28.9
quietly summarize value if role == "h2025-07-03"
scalar f8 = r(min)
display "lo_2025-07-03 = " %20.6f f8
* f9 = gap_2025-07-03; expected 21.020000000000003
scalar f9 = f7-f8
display "gap_2025-07-03 = " %20.6f f9
* f10 = hi_2025-07-04; expected 40.58
quietly summarize value if role == "h2025-07-04"
scalar f10 = r(max)
display "hi_2025-07-04 = " %20.6f f10
* f11 = lo_2025-07-04; expected 24.63
quietly summarize value if role == "h2025-07-04"
scalar f11 = r(min)
display "lo_2025-07-04 = " %20.6f f11
* f12 = gap_2025-07-04; expected 15.95
scalar f12 = f10-f11
display "gap_2025-07-04 = " %20.6f f12
* f13 = hi_2025-07-05; expected 52.62
quietly summarize value if role == "h2025-07-05"
scalar f13 = r(max)
display "hi_2025-07-05 = " %20.6f f13
* f14 = lo_2025-07-05; expected 20.43
quietly summarize value if role == "h2025-07-05"
scalar f14 = r(min)
display "lo_2025-07-05 = " %20.6f f14
* f15 = gap_2025-07-05; expected 32.19
scalar f15 = f13-f14
display "gap_2025-07-05 = " %20.6f f15
* f16 = hi_2025-07-06; expected 59.86
quietly summarize value if role == "h2025-07-06"
scalar f16 = r(max)
display "hi_2025-07-06 = " %20.6f f16
* f17 = lo_2025-07-06; expected 21.0
quietly summarize value if role == "h2025-07-06"
scalar f17 = r(min)
display "lo_2025-07-06 = " %20.6f f17
* f18 = gap_2025-07-06; expected 38.86
scalar f18 = f16-f17
display "gap_2025-07-06 = " %20.6f f18
* f19 = hi_2025-07-07; expected 67.42
quietly summarize value if role == "h2025-07-07"
scalar f19 = r(max)
display "hi_2025-07-07 = " %20.6f f19
* f20 = lo_2025-07-07; expected 23.9
quietly summarize value if role == "h2025-07-07"
scalar f20 = r(min)
display "lo_2025-07-07 = " %20.6f f20
* f21 = gap_2025-07-07; expected 43.52
scalar f21 = f19-f20
display "gap_2025-07-07 = " %20.6f f21
* f22 = hi_2025-07-08; expected 71.4
quietly summarize value if role == "h2025-07-08"
scalar f22 = r(max)
display "hi_2025-07-08 = " %20.6f f22
* f23 = lo_2025-07-08; expected 18.51
quietly summarize value if role == "h2025-07-08"
scalar f23 = r(min)
display "lo_2025-07-08 = " %20.6f f23
* f24 = gap_2025-07-08; expected 52.89
scalar f24 = f22-f23
display "gap_2025-07-08 = " %20.6f f24
* f25 = hi_2025-07-09; expected 53.39
quietly summarize value if role == "h2025-07-09"
scalar f25 = r(max)
display "hi_2025-07-09 = " %20.6f f25
* f26 = lo_2025-07-09; expected 21.45
quietly summarize value if role == "h2025-07-09"
scalar f26 = r(min)
display "lo_2025-07-09 = " %20.6f f26
* f27 = gap_2025-07-09; expected 31.94
scalar f27 = f25-f26
display "gap_2025-07-09 = " %20.6f f27
* f28 = hi_2025-07-10; expected 54.93
quietly summarize value if role == "h2025-07-10"
scalar f28 = r(max)
display "hi_2025-07-10 = " %20.6f f28
* f29 = lo_2025-07-10; expected 15.87
quietly summarize value if role == "h2025-07-10"
scalar f29 = r(min)
display "lo_2025-07-10 = " %20.6f f29
* f30 = gap_2025-07-10; expected 39.06
scalar f30 = f28-f29
display "gap_2025-07-10 = " %20.6f f30
* f31 = hi_2025-07-11; expected 53.27
quietly summarize value if role == "h2025-07-11"
scalar f31 = r(max)
display "hi_2025-07-11 = " %20.6f f31
* f32 = lo_2025-07-11; expected 11.51
quietly summarize value if role == "h2025-07-11"
scalar f32 = r(min)
display "lo_2025-07-11 = " %20.6f f32
* f33 = gap_2025-07-11; expected 41.760000000000005
scalar f33 = f31-f32
display "gap_2025-07-11 = " %20.6f f33
* f34 = hi_2025-07-12; expected 68.26
quietly summarize value if role == "h2025-07-12"
scalar f34 = r(max)
display "hi_2025-07-12 = " %20.6f f34
* f35 = lo_2025-07-12; expected 18.59
quietly summarize value if role == "h2025-07-12"
scalar f35 = r(min)
display "lo_2025-07-12 = " %20.6f f35
* f36 = gap_2025-07-12; expected 49.67
scalar f36 = f34-f35
display "gap_2025-07-12 = " %20.6f f36
* f37 = hi_2025-07-13; expected 79.48
quietly summarize value if role == "h2025-07-13"
scalar f37 = r(max)
display "hi_2025-07-13 = " %20.6f f37
* f38 = lo_2025-07-13; expected 24.66
quietly summarize value if role == "h2025-07-13"
scalar f38 = r(min)
display "lo_2025-07-13 = " %20.6f f38
* f39 = gap_2025-07-13; expected 54.82000000000001
scalar f39 = f37-f38
display "gap_2025-07-13 = " %20.6f f39
* f40 = hi_2025-07-14; expected 79.67
quietly summarize value if role == "h2025-07-14"
scalar f40 = r(max)
display "hi_2025-07-14 = " %20.6f f40
* f41 = lo_2025-07-14; expected 28.73
quietly summarize value if role == "h2025-07-14"
scalar f41 = r(min)
display "lo_2025-07-14 = " %20.6f f41
* f42 = gap_2025-07-14; expected 50.94
scalar f42 = f40-f41
display "gap_2025-07-14 = " %20.6f f42
* f43 = hi_2025-07-15; expected 61.19
quietly summarize value if role == "h2025-07-15"
scalar f43 = r(max)
display "hi_2025-07-15 = " %20.6f f43
* f44 = lo_2025-07-15; expected 18.0
quietly summarize value if role == "h2025-07-15"
scalar f44 = r(min)
display "lo_2025-07-15 = " %20.6f f44
* f45 = gap_2025-07-15; expected 43.19
scalar f45 = f43-f44
display "gap_2025-07-15 = " %20.6f f45
* f46 = hi_2025-07-16; expected 73.56
quietly summarize value if role == "h2025-07-16"
scalar f46 = r(max)
display "hi_2025-07-16 = " %20.6f f46
* f47 = lo_2025-07-16; expected 14.24
quietly summarize value if role == "h2025-07-16"
scalar f47 = r(min)
display "lo_2025-07-16 = " %20.6f f47
* f48 = gap_2025-07-16; expected 59.32
scalar f48 = f46-f47
display "gap_2025-07-16 = " %20.6f f48
* f49 = hi_2025-07-17; expected 90.02
quietly summarize value if role == "h2025-07-17"
scalar f49 = r(max)
display "hi_2025-07-17 = " %20.6f f49
* f50 = lo_2025-07-17; expected 18.37
quietly summarize value if role == "h2025-07-17"
scalar f50 = r(min)
display "lo_2025-07-17 = " %20.6f f50
* f51 = gap_2025-07-17; expected 71.64999999999999
scalar f51 = f49-f50
display "gap_2025-07-17 = " %20.6f f51
* f52 = hi_2025-07-18; expected 60.76
quietly summarize value if role == "h2025-07-18"
scalar f52 = r(max)
display "hi_2025-07-18 = " %20.6f f52
* f53 = lo_2025-07-18; expected 19.22
quietly summarize value if role == "h2025-07-18"
scalar f53 = r(min)
display "lo_2025-07-18 = " %20.6f f53
* f54 = gap_2025-07-18; expected 41.54
scalar f54 = f52-f53
display "gap_2025-07-18 = " %20.6f f54
* f55 = hi_2025-07-19; expected 55.07
quietly summarize value if role == "h2025-07-19"
scalar f55 = r(max)
display "hi_2025-07-19 = " %20.6f f55
* f56 = lo_2025-07-19; expected 12.77
quietly summarize value if role == "h2025-07-19"
scalar f56 = r(min)
display "lo_2025-07-19 = " %20.6f f56
* f57 = gap_2025-07-19; expected 42.3
scalar f57 = f55-f56
display "gap_2025-07-19 = " %20.6f f57
* f58 = hi_2025-07-20; expected 52.38
quietly summarize value if role == "h2025-07-20"
scalar f58 = r(max)
display "hi_2025-07-20 = " %20.6f f58
* f59 = lo_2025-07-20; expected 9.67
quietly summarize value if role == "h2025-07-20"
scalar f59 = r(min)
display "lo_2025-07-20 = " %20.6f f59
* f60 = gap_2025-07-20; expected 42.71
scalar f60 = f58-f59
display "gap_2025-07-20 = " %20.6f f60
* f61 = hi_2025-07-21; expected 68.86
quietly summarize value if role == "h2025-07-21"
scalar f61 = r(max)
display "hi_2025-07-21 = " %20.6f f61
* f62 = lo_2025-07-21; expected 13.19
quietly summarize value if role == "h2025-07-21"
scalar f62 = r(min)
display "lo_2025-07-21 = " %20.6f f62
* f63 = gap_2025-07-21; expected 55.67
scalar f63 = f61-f62
display "gap_2025-07-21 = " %20.6f f63
* f64 = hi_2025-07-22; expected 60.62
quietly summarize value if role == "h2025-07-22"
scalar f64 = r(max)
display "hi_2025-07-22 = " %20.6f f64
* f65 = lo_2025-07-22; expected 15.11
quietly summarize value if role == "h2025-07-22"
scalar f65 = r(min)
display "lo_2025-07-22 = " %20.6f f65
* f66 = gap_2025-07-22; expected 45.51
scalar f66 = f64-f65
display "gap_2025-07-22 = " %20.6f f66
* f67 = hi_2025-07-23; expected 76.71
quietly summarize value if role == "h2025-07-23"
scalar f67 = r(max)
display "hi_2025-07-23 = " %20.6f f67
* f68 = lo_2025-07-23; expected 15.37
quietly summarize value if role == "h2025-07-23"
scalar f68 = r(min)
display "lo_2025-07-23 = " %20.6f f68
* f69 = gap_2025-07-23; expected 61.339999999999996
scalar f69 = f67-f68
display "gap_2025-07-23 = " %20.6f f69
* f70 = hi_2025-07-24; expected 128.28
quietly summarize value if role == "h2025-07-24"
scalar f70 = r(max)
display "hi_2025-07-24 = " %20.6f f70
* f71 = lo_2025-07-24; expected 15.2
quietly summarize value if role == "h2025-07-24"
scalar f71 = r(min)
display "lo_2025-07-24 = " %20.6f f71
* f72 = gap_2025-07-24; expected 113.08
scalar f72 = f70-f71
display "gap_2025-07-24 = " %20.6f f72
* f73 = hi_2025-07-25; expected 124.77
quietly summarize value if role == "h2025-07-25"
scalar f73 = r(max)
display "hi_2025-07-25 = " %20.6f f73
* f74 = lo_2025-07-25; expected 22.19
quietly summarize value if role == "h2025-07-25"
scalar f74 = r(min)
display "lo_2025-07-25 = " %20.6f f74
* f75 = gap_2025-07-25; expected 102.58
scalar f75 = f73-f74
display "gap_2025-07-25 = " %20.6f f75
* f76 = hi_2025-07-26; expected 48.92
quietly summarize value if role == "h2025-07-26"
scalar f76 = r(max)
display "hi_2025-07-26 = " %20.6f f76
* f77 = lo_2025-07-26; expected 18.79
quietly summarize value if role == "h2025-07-26"
scalar f77 = r(min)
display "lo_2025-07-26 = " %20.6f f77
* f78 = gap_2025-07-26; expected 30.130000000000003
scalar f78 = f76-f77
display "gap_2025-07-26 = " %20.6f f78
* f79 = hi_2025-07-27; expected 52.94
quietly summarize value if role == "h2025-07-27"
scalar f79 = r(max)
display "hi_2025-07-27 = " %20.6f f79
* f80 = lo_2025-07-27; expected 13.24
quietly summarize value if role == "h2025-07-27"
scalar f80 = r(min)
display "lo_2025-07-27 = " %20.6f f80
* f81 = gap_2025-07-27; expected 39.699999999999996
scalar f81 = f79-f80
display "gap_2025-07-27 = " %20.6f f81
* f82 = hi_2025-07-28; expected 90.3
quietly summarize value if role == "h2025-07-28"
scalar f82 = r(max)
display "hi_2025-07-28 = " %20.6f f82
* f83 = lo_2025-07-28; expected 15.68
quietly summarize value if role == "h2025-07-28"
scalar f83 = r(min)
display "lo_2025-07-28 = " %20.6f f83
* f84 = gap_2025-07-28; expected 74.62
scalar f84 = f82-f83
display "gap_2025-07-28 = " %20.6f f84
* f85 = hi_2025-07-29; expected 135.29
quietly summarize value if role == "h2025-07-29"
scalar f85 = r(max)
display "hi_2025-07-29 = " %20.6f f85
* f86 = lo_2025-07-29; expected 14.62
quietly summarize value if role == "h2025-07-29"
scalar f86 = r(min)
display "lo_2025-07-29 = " %20.6f f86
* f87 = gap_2025-07-29; expected 120.66999999999999
scalar f87 = f85-f86
display "gap_2025-07-29 = " %20.6f f87
* f88 = hi_2025-07-30; expected 477.86
quietly summarize value if role == "h2025-07-30"
scalar f88 = r(max)
display "hi_2025-07-30 = " %20.6f f88
* f89 = lo_2025-07-30; expected 18.85
quietly summarize value if role == "h2025-07-30"
scalar f89 = r(min)
display "lo_2025-07-30 = " %20.6f f89
* f90 = gap_2025-07-30; expected 459.01
scalar f90 = f88-f89
display "gap_2025-07-30 = " %20.6f f90
* f91 = hi_2025-07-31; expected 198.04
quietly summarize value if role == "h2025-07-31"
scalar f91 = r(max)
display "hi_2025-07-31 = " %20.6f f91
* f92 = lo_2025-07-31; expected 19.42
quietly summarize value if role == "h2025-07-31"
scalar f92 = r(min)
display "lo_2025-07-31 = " %20.6f f92
* f93 = gap_2025-07-31; expected 178.62
scalar f93 = f91-f92
display "gap_2025-07-31 = " %20.6f f93
* f94 = hi_2025-12-01; expected 109.1
quietly summarize value if role == "h2025-12-01"
scalar f94 = r(max)
display "hi_2025-12-01 = " %20.6f f94
* f95 = lo_2025-12-01; expected 55.44
quietly summarize value if role == "h2025-12-01"
scalar f95 = r(min)
display "lo_2025-12-01 = " %20.6f f95
* f96 = gap_2025-12-01; expected 53.66
scalar f96 = f94-f95
display "gap_2025-12-01 = " %20.6f f96
* f97 = hi_2025-12-02; expected 152.75
quietly summarize value if role == "h2025-12-02"
scalar f97 = r(max)
display "hi_2025-12-02 = " %20.6f f97
* f98 = lo_2025-12-02; expected 13.58
quietly summarize value if role == "h2025-12-02"
scalar f98 = r(min)
display "lo_2025-12-02 = " %20.6f f98
* f99 = gap_2025-12-02; expected 139.17
scalar f99 = f97-f98
display "gap_2025-12-02 = " %20.6f f99
* f100 = hi_2025-12-03; expected 50.29
quietly summarize value if role == "h2025-12-03"
scalar f100 = r(max)
display "hi_2025-12-03 = " %20.6f f100
* f101 = lo_2025-12-03; expected 23.48
quietly summarize value if role == "h2025-12-03"
scalar f101 = r(min)
display "lo_2025-12-03 = " %20.6f f101
* f102 = gap_2025-12-03; expected 26.81
scalar f102 = f100-f101
display "gap_2025-12-03 = " %20.6f f102
* f103 = hi_2025-12-04; expected 105.05
quietly summarize value if role == "h2025-12-04"
scalar f103 = r(max)
display "hi_2025-12-04 = " %20.6f f103
* f104 = lo_2025-12-04; expected 25.09
quietly summarize value if role == "h2025-12-04"
scalar f104 = r(min)
display "lo_2025-12-04 = " %20.6f f104
* f105 = gap_2025-12-04; expected 79.96
scalar f105 = f103-f104
display "gap_2025-12-04 = " %20.6f f105
* f106 = hi_2025-12-05; expected 78.55
quietly summarize value if role == "h2025-12-05"
scalar f106 = r(max)
display "hi_2025-12-05 = " %20.6f f106
* f107 = lo_2025-12-05; expected 31.33
quietly summarize value if role == "h2025-12-05"
scalar f107 = r(min)
display "lo_2025-12-05 = " %20.6f f107
* f108 = gap_2025-12-05; expected 47.22
scalar f108 = f106-f107
display "gap_2025-12-05 = " %20.6f f108
* f109 = hi_2025-12-06; expected 57.1
quietly summarize value if role == "h2025-12-06"
scalar f109 = r(max)
display "hi_2025-12-06 = " %20.6f f109
* f110 = lo_2025-12-06; expected 6.15
quietly summarize value if role == "h2025-12-06"
scalar f110 = r(min)
display "lo_2025-12-06 = " %20.6f f110
* f111 = gap_2025-12-06; expected 50.95
scalar f111 = f109-f110
display "gap_2025-12-06 = " %20.6f f111
* f112 = hi_2025-12-07; expected 53.52
quietly summarize value if role == "h2025-12-07"
scalar f112 = r(max)
display "hi_2025-12-07 = " %20.6f f112
* f113 = lo_2025-12-07; expected 6.62
quietly summarize value if role == "h2025-12-07"
scalar f113 = r(min)
display "lo_2025-12-07 = " %20.6f f113
* f114 = gap_2025-12-07; expected 46.900000000000006
scalar f114 = f112-f113
display "gap_2025-12-07 = " %20.6f f114
* f115 = hi_2025-12-08; expected 77.09
quietly summarize value if role == "h2025-12-08"
scalar f115 = r(max)
display "hi_2025-12-08 = " %20.6f f115
* f116 = lo_2025-12-08; expected 8.54
quietly summarize value if role == "h2025-12-08"
scalar f116 = r(min)
display "lo_2025-12-08 = " %20.6f f116
* f117 = gap_2025-12-08; expected 68.55000000000001
scalar f117 = f115-f116
display "gap_2025-12-08 = " %20.6f f117
* f118 = hi_2025-12-09; expected 59.48
quietly summarize value if role == "h2025-12-09"
scalar f118 = r(max)
display "hi_2025-12-09 = " %20.6f f118
* f119 = lo_2025-12-09; expected 6.06
quietly summarize value if role == "h2025-12-09"
scalar f119 = r(min)
display "lo_2025-12-09 = " %20.6f f119
* f120 = gap_2025-12-09; expected 53.419999999999995
scalar f120 = f118-f119
display "gap_2025-12-09 = " %20.6f f120
* f121 = hi_2025-12-10; expected 69.93
quietly summarize value if role == "h2025-12-10"
scalar f121 = r(max)
display "hi_2025-12-10 = " %20.6f f121
* f122 = lo_2025-12-10; expected 4.16
quietly summarize value if role == "h2025-12-10"
scalar f122 = r(min)
display "lo_2025-12-10 = " %20.6f f122
* f123 = gap_2025-12-10; expected 65.77000000000001
scalar f123 = f121-f122
display "gap_2025-12-10 = " %20.6f f123
* f124 = hi_2025-12-11; expected 44.58
quietly summarize value if role == "h2025-12-11"
scalar f124 = r(max)
display "hi_2025-12-11 = " %20.6f f124
* f125 = lo_2025-12-11; expected 7.02
quietly summarize value if role == "h2025-12-11"
scalar f125 = r(min)
display "lo_2025-12-11 = " %20.6f f125
* f126 = gap_2025-12-11; expected 37.56
scalar f126 = f124-f125
display "gap_2025-12-11 = " %20.6f f126
* f127 = hi_2025-12-12; expected 60.37
quietly summarize value if role == "h2025-12-12"
scalar f127 = r(max)
display "hi_2025-12-12 = " %20.6f f127
* f128 = lo_2025-12-12; expected 14.95
quietly summarize value if role == "h2025-12-12"
scalar f128 = r(min)
display "lo_2025-12-12 = " %20.6f f128
* f129 = gap_2025-12-12; expected 45.42
scalar f129 = f127-f128
display "gap_2025-12-12 = " %20.6f f129
* f130 = hi_2025-12-13; expected 60.55
quietly summarize value if role == "h2025-12-13"
scalar f130 = r(max)
display "hi_2025-12-13 = " %20.6f f130
* f131 = lo_2025-12-13; expected 23.83
quietly summarize value if role == "h2025-12-13"
scalar f131 = r(min)
display "lo_2025-12-13 = " %20.6f f131
* f132 = gap_2025-12-13; expected 36.72
scalar f132 = f130-f131
display "gap_2025-12-13 = " %20.6f f132
* f133 = hi_2025-12-14; expected 81.68
quietly summarize value if role == "h2025-12-14"
scalar f133 = r(max)
display "hi_2025-12-14 = " %20.6f f133
* f134 = lo_2025-12-14; expected 16.22
quietly summarize value if role == "h2025-12-14"
scalar f134 = r(min)
display "lo_2025-12-14 = " %20.6f f134
* f135 = gap_2025-12-14; expected 65.46000000000001
scalar f135 = f133-f134
display "gap_2025-12-14 = " %20.6f f135
* f136 = hi_2025-12-15; expected 108.97
quietly summarize value if role == "h2025-12-15"
scalar f136 = r(max)
display "hi_2025-12-15 = " %20.6f f136
* f137 = lo_2025-12-15; expected 19.07
quietly summarize value if role == "h2025-12-15"
scalar f137 = r(min)
display "lo_2025-12-15 = " %20.6f f137
* f138 = gap_2025-12-15; expected 89.9
scalar f138 = f136-f137
display "gap_2025-12-15 = " %20.6f f138
* f139 = hi_2025-12-16; expected 48.01
quietly summarize value if role == "h2025-12-16"
scalar f139 = r(max)
display "hi_2025-12-16 = " %20.6f f139
* f140 = lo_2025-12-16; expected 22.3
quietly summarize value if role == "h2025-12-16"
scalar f140 = r(min)
display "lo_2025-12-16 = " %20.6f f140
* f141 = gap_2025-12-16; expected 25.709999999999997
scalar f141 = f139-f140
display "gap_2025-12-16 = " %20.6f f141
* f142 = hi_2025-12-17; expected 61.0
quietly summarize value if role == "h2025-12-17"
scalar f142 = r(max)
display "hi_2025-12-17 = " %20.6f f142
* f143 = lo_2025-12-17; expected 20.29
quietly summarize value if role == "h2025-12-17"
scalar f143 = r(min)
display "lo_2025-12-17 = " %20.6f f143
* f144 = gap_2025-12-17; expected 40.71
scalar f144 = f142-f143
display "gap_2025-12-17 = " %20.6f f144
* f145 = hi_2025-12-18; expected 55.22
quietly summarize value if role == "h2025-12-18"
scalar f145 = r(max)
display "hi_2025-12-18 = " %20.6f f145
* f146 = lo_2025-12-18; expected 2.48
quietly summarize value if role == "h2025-12-18"
scalar f146 = r(min)
display "lo_2025-12-18 = " %20.6f f146
* f147 = gap_2025-12-18; expected 52.74
scalar f147 = f145-f146
display "gap_2025-12-18 = " %20.6f f147
* f148 = hi_2025-12-19; expected 36.18
quietly summarize value if role == "h2025-12-19"
scalar f148 = r(max)
display "hi_2025-12-19 = " %20.6f f148
* f149 = lo_2025-12-19; expected 1.47
quietly summarize value if role == "h2025-12-19"
scalar f149 = r(min)
display "lo_2025-12-19 = " %20.6f f149
* f150 = gap_2025-12-19; expected 34.71
scalar f150 = f148-f149
display "gap_2025-12-19 = " %20.6f f150
* f151 = hi_2025-12-20; expected 38.29
quietly summarize value if role == "h2025-12-20"
scalar f151 = r(max)
display "hi_2025-12-20 = " %20.6f f151
* f152 = lo_2025-12-20; expected 6.68
quietly summarize value if role == "h2025-12-20"
scalar f152 = r(min)
display "lo_2025-12-20 = " %20.6f f152
* f153 = gap_2025-12-20; expected 31.61
scalar f153 = f151-f152
display "gap_2025-12-20 = " %20.6f f153
* f154 = hi_2025-12-21; expected 58.13
quietly summarize value if role == "h2025-12-21"
scalar f154 = r(max)
display "hi_2025-12-21 = " %20.6f f154
* f155 = lo_2025-12-21; expected 24.07
quietly summarize value if role == "h2025-12-21"
scalar f155 = r(min)
display "lo_2025-12-21 = " %20.6f f155
* f156 = gap_2025-12-21; expected 34.06
scalar f156 = f154-f155
display "gap_2025-12-21 = " %20.6f f156
* f157 = hi_2025-12-22; expected 28.1
quietly summarize value if role == "h2025-12-22"
scalar f157 = r(max)
display "hi_2025-12-22 = " %20.6f f157
* f158 = lo_2025-12-22; expected 12.71
quietly summarize value if role == "h2025-12-22"
scalar f158 = r(min)
display "lo_2025-12-22 = " %20.6f f158
* f159 = gap_2025-12-22; expected 15.39
scalar f159 = f157-f158
display "gap_2025-12-22 = " %20.6f f159
* f160 = hi_2025-12-23; expected 40.5
quietly summarize value if role == "h2025-12-23"
scalar f160 = r(max)
display "hi_2025-12-23 = " %20.6f f160
* f161 = lo_2025-12-23; expected 13.96
quietly summarize value if role == "h2025-12-23"
scalar f161 = r(min)
display "lo_2025-12-23 = " %20.6f f161
* f162 = gap_2025-12-23; expected 26.54
scalar f162 = f160-f161
display "gap_2025-12-23 = " %20.6f f162
* f163 = hi_2025-12-24; expected 38.25
quietly summarize value if role == "h2025-12-24"
scalar f163 = r(max)
display "hi_2025-12-24 = " %20.6f f163
* f164 = lo_2025-12-24; expected 14.12
quietly summarize value if role == "h2025-12-24"
scalar f164 = r(min)
display "lo_2025-12-24 = " %20.6f f164
* f165 = gap_2025-12-24; expected 24.130000000000003
scalar f165 = f163-f164
display "gap_2025-12-24 = " %20.6f f165
* f166 = hi_2025-12-25; expected 38.34
quietly summarize value if role == "h2025-12-25"
scalar f166 = r(max)
display "hi_2025-12-25 = " %20.6f f166
* f167 = lo_2025-12-25; expected 13.83
quietly summarize value if role == "h2025-12-25"
scalar f167 = r(min)
display "lo_2025-12-25 = " %20.6f f167
* f168 = gap_2025-12-25; expected 24.510000000000005
scalar f168 = f166-f167
display "gap_2025-12-25 = " %20.6f f168
* f169 = hi_2025-12-26; expected 61.62
quietly summarize value if role == "h2025-12-26"
scalar f169 = r(max)
display "hi_2025-12-26 = " %20.6f f169
* f170 = lo_2025-12-26; expected 13.56
quietly summarize value if role == "h2025-12-26"
scalar f170 = r(min)
display "lo_2025-12-26 = " %20.6f f170
* f171 = gap_2025-12-26; expected 48.059999999999995
scalar f171 = f169-f170
display "gap_2025-12-26 = " %20.6f f171
* f172 = hi_2025-12-27; expected 24.52
quietly summarize value if role == "h2025-12-27"
scalar f172 = r(max)
display "hi_2025-12-27 = " %20.6f f172
* f173 = lo_2025-12-27; expected 7.85
quietly summarize value if role == "h2025-12-27"
scalar f173 = r(min)
display "lo_2025-12-27 = " %20.6f f173
* f174 = gap_2025-12-27; expected 16.67
scalar f174 = f172-f173
display "gap_2025-12-27 = " %20.6f f174
* f175 = hi_2025-12-28; expected 19.0
quietly summarize value if role == "h2025-12-28"
scalar f175 = r(max)
display "hi_2025-12-28 = " %20.6f f175
* f176 = lo_2025-12-28; expected 6.66
quietly summarize value if role == "h2025-12-28"
scalar f176 = r(min)
display "lo_2025-12-28 = " %20.6f f176
* f177 = gap_2025-12-28; expected 12.34
scalar f177 = f175-f176
display "gap_2025-12-28 = " %20.6f f177
* f178 = hi_2025-12-29; expected 65.1
quietly summarize value if role == "h2025-12-29"
scalar f178 = r(max)
display "hi_2025-12-29 = " %20.6f f178
* f179 = lo_2025-12-29; expected 15.71
quietly summarize value if role == "h2025-12-29"
scalar f179 = r(min)
display "lo_2025-12-29 = " %20.6f f179
* f180 = gap_2025-12-29; expected 49.38999999999999
scalar f180 = f178-f179
display "gap_2025-12-29 = " %20.6f f180
* f181 = hi_2025-12-30; expected 74.92
quietly summarize value if role == "h2025-12-30"
scalar f181 = r(max)
display "hi_2025-12-30 = " %20.6f f181
* f182 = lo_2025-12-30; expected 10.22
quietly summarize value if role == "h2025-12-30"
scalar f182 = r(min)
display "lo_2025-12-30 = " %20.6f f182
* f183 = gap_2025-12-30; expected 64.7
scalar f183 = f181-f182
display "gap_2025-12-30 = " %20.6f f183
* f184 = hi_2025-12-31; expected 49.5
quietly summarize value if role == "h2025-12-31"
scalar f184 = r(max)
display "hi_2025-12-31 = " %20.6f f184
* f185 = lo_2025-12-31; expected 10.46
quietly summarize value if role == "h2025-12-31"
scalar f185 = r(min)
display "lo_2025-12-31 = " %20.6f f185
* f186 = gap_2025-12-31; expected 39.04
scalar f186 = f184-f185
display "gap_2025-12-31 = " %20.6f f186
* f187 = hi_2026-12-01; expected 37.09
quietly summarize value if role == "h2026-12-01"
scalar f187 = r(max)
display "hi_2026-12-01 = " %20.6f f187
* f188 = lo_2026-12-01; expected 13.04
quietly summarize value if role == "h2026-12-01"
scalar f188 = r(min)
display "lo_2026-12-01 = " %20.6f f188
* f189 = gap_2026-12-01; expected 24.050000000000004
scalar f189 = f187-f188
display "gap_2026-12-01 = " %20.6f f189
* f190 = hi_2026-12-02; expected 27.38
quietly summarize value if role == "h2026-12-02"
scalar f190 = r(max)
display "hi_2026-12-02 = " %20.6f f190
* f191 = lo_2026-12-02; expected 11.83
quietly summarize value if role == "h2026-12-02"
scalar f191 = r(min)
display "lo_2026-12-02 = " %20.6f f191
* f192 = gap_2026-12-02; expected 15.549999999999999
scalar f192 = f190-f191
display "gap_2026-12-02 = " %20.6f f192
* f193 = hi_2026-12-03; expected 35.12
quietly summarize value if role == "h2026-12-03"
scalar f193 = r(max)
display "hi_2026-12-03 = " %20.6f f193
* f194 = lo_2026-12-03; expected 16.35
quietly summarize value if role == "h2026-12-03"
scalar f194 = r(min)
display "lo_2026-12-03 = " %20.6f f194
* f195 = gap_2026-12-03; expected 18.769999999999996
scalar f195 = f193-f194
display "gap_2026-12-03 = " %20.6f f195
* f196 = hi_2026-12-04; expected 48.49
quietly summarize value if role == "h2026-12-04"
scalar f196 = r(max)
display "hi_2026-12-04 = " %20.6f f196
* f197 = lo_2026-12-04; expected 20.29
quietly summarize value if role == "h2026-12-04"
scalar f197 = r(min)
display "lo_2026-12-04 = " %20.6f f197
* f198 = gap_2026-12-04; expected 28.200000000000003
scalar f198 = f196-f197
display "gap_2026-12-04 = " %20.6f f198
* f199 = hi_2026-12-05; expected 27.47
quietly summarize value if role == "h2026-12-05"
scalar f199 = r(max)
display "hi_2026-12-05 = " %20.6f f199
* f200 = lo_2026-12-05; expected 18.26
quietly summarize value if role == "h2026-12-05"
scalar f200 = r(min)
display "lo_2026-12-05 = " %20.6f f200
* f201 = gap_2026-12-05; expected 9.209999999999997
scalar f201 = f199-f200
display "gap_2026-12-05 = " %20.6f f201
* f202 = hi_2026-12-06; expected 22.22
quietly summarize value if role == "h2026-12-06"
scalar f202 = r(max)
display "hi_2026-12-06 = " %20.6f f202
* f203 = lo_2026-12-06; expected 0.6
quietly summarize value if role == "h2026-12-06"
scalar f203 = r(min)
display "lo_2026-12-06 = " %20.6f f203
* f204 = gap_2026-12-06; expected 21.619999999999997
scalar f204 = f202-f203
display "gap_2026-12-06 = " %20.6f f204
* f205 = hi_2026-12-07; expected 63.96
quietly summarize value if role == "h2026-12-07"
scalar f205 = r(max)
display "hi_2026-12-07 = " %20.6f f205
* f206 = lo_2026-12-07; expected 15.15
quietly summarize value if role == "h2026-12-07"
scalar f206 = r(min)
display "lo_2026-12-07 = " %20.6f f206
* f207 = gap_2026-12-07; expected 48.81
scalar f207 = f205-f206
display "gap_2026-12-07 = " %20.6f f207
* f208 = hi_2026-12-08; expected 65.14
quietly summarize value if role == "h2026-12-08"
scalar f208 = r(max)
display "hi_2026-12-08 = " %20.6f f208
* f209 = lo_2026-12-08; expected 19.71
quietly summarize value if role == "h2026-12-08"
scalar f209 = r(min)
display "lo_2026-12-08 = " %20.6f f209
* f210 = gap_2026-12-08; expected 45.43
scalar f210 = f208-f209
display "gap_2026-12-08 = " %20.6f f210
* f211 = hi_2026-12-09; expected 42.74
quietly summarize value if role == "h2026-12-09"
scalar f211 = r(max)
display "hi_2026-12-09 = " %20.6f f211
* f212 = lo_2026-12-09; expected 16.53
quietly summarize value if role == "h2026-12-09"
scalar f212 = r(min)
display "lo_2026-12-09 = " %20.6f f212
* f213 = gap_2026-12-09; expected 26.21
scalar f213 = f211-f212
display "gap_2026-12-09 = " %20.6f f213
* f214 = hi_2026-12-10; expected 38.69
quietly summarize value if role == "h2026-12-10"
scalar f214 = r(max)
display "hi_2026-12-10 = " %20.6f f214
* f215 = lo_2026-12-10; expected 13.06
quietly summarize value if role == "h2026-12-10"
scalar f215 = r(min)
display "lo_2026-12-10 = " %20.6f f215
* f216 = gap_2026-12-10; expected 25.629999999999995
scalar f216 = f214-f215
display "gap_2026-12-10 = " %20.6f f216
* f217 = hi_2026-12-11; expected 23.75
quietly summarize value if role == "h2026-12-11"
scalar f217 = r(max)
display "hi_2026-12-11 = " %20.6f f217
* f218 = lo_2026-12-11; expected -0.8
quietly summarize value if role == "h2026-12-11"
scalar f218 = r(min)
display "lo_2026-12-11 = " %20.6f f218
* f219 = gap_2026-12-11; expected 24.55
scalar f219 = f217-f218
display "gap_2026-12-11 = " %20.6f f219
* f220 = hi_2026-12-12; expected 34.23
quietly summarize value if role == "h2026-12-12"
scalar f220 = r(max)
display "hi_2026-12-12 = " %20.6f f220
* f221 = lo_2026-12-12; expected 10.8
quietly summarize value if role == "h2026-12-12"
scalar f221 = r(min)
display "lo_2026-12-12 = " %20.6f f221
* f222 = gap_2026-12-12; expected 23.429999999999996
scalar f222 = f220-f221
display "gap_2026-12-12 = " %20.6f f222
* f223 = hi_2026-12-13; expected 26.06
quietly summarize value if role == "h2026-12-13"
scalar f223 = r(max)
display "hi_2026-12-13 = " %20.6f f223
* f224 = lo_2026-12-13; expected 19.83
quietly summarize value if role == "h2026-12-13"
scalar f224 = r(min)
display "lo_2026-12-13 = " %20.6f f224
* f225 = gap_2026-12-13; expected 6.23
scalar f225 = f223-f224
display "gap_2026-12-13 = " %20.6f f225
* f226 = hi_2026-12-14; expected 43.99
quietly summarize value if role == "h2026-12-14"
scalar f226 = r(max)
display "hi_2026-12-14 = " %20.6f f226
* f227 = lo_2026-12-14; expected 15.06
quietly summarize value if role == "h2026-12-14"
scalar f227 = r(min)
display "lo_2026-12-14 = " %20.6f f227
* f228 = gap_2026-12-14; expected 28.93
scalar f228 = f226-f227
display "gap_2026-12-14 = " %20.6f f228
