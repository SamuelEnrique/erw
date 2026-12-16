* Reprint the figures of question q267 of chain 920 from q267.csv (Stata; not run here).
* In which states did a home's electricity bill pass $200 in a single month of 2025, and in which month?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q267.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sales_AK_2025-01; expected 210817.81
quietly summarize value if role == "s_AK_2025-01"
assert r(N) == 1
scalar f1 = r(mean)
display "sales_AK_2025-01 = " %20.6f f1
* f2 = cust_AK_2025-01; expected 299447.0
quietly summarize value if role == "c_AK_2025-01"
assert r(N) == 1
scalar f2 = r(mean)
display "cust_AK_2025-01 = " %20.6f f2
* f3 = mwh_AK_2025-01; expected 0.704023783841548
scalar f3 = f1/f2
display "mwh_AK_2025-01 = " %20.6f f3
* f4 = sales_AK_2025-02; expected 192643.2
quietly summarize value if role == "s_AK_2025-02"
assert r(N) == 1
scalar f4 = r(mean)
display "sales_AK_2025-02 = " %20.6f f4
* f5 = cust_AK_2025-02; expected 299427.0
quietly summarize value if role == "c_AK_2025-02"
assert r(N) == 1
scalar f5 = r(mean)
display "cust_AK_2025-02 = " %20.6f f5
* f6 = mwh_AK_2025-02; expected 0.6433728421284655
scalar f6 = f4/f5
display "mwh_AK_2025-02 = " %20.6f f6
* f7 = sales_AK_2025-03; expected 181579.75
quietly summarize value if role == "s_AK_2025-03"
assert r(N) == 1
scalar f7 = r(mean)
display "sales_AK_2025-03 = " %20.6f f7
* f8 = cust_AK_2025-03; expected 299624.0
quietly summarize value if role == "c_AK_2025-03"
assert r(N) == 1
scalar f8 = r(mean)
display "cust_AK_2025-03 = " %20.6f f8
* f9 = mwh_AK_2025-03; expected 0.6060253851493872
scalar f9 = f7/f8
display "mwh_AK_2025-03 = " %20.6f f9
* f10 = sales_AK_2025-04; expected 160643.28
quietly summarize value if role == "s_AK_2025-04"
assert r(N) == 1
scalar f10 = r(mean)
display "sales_AK_2025-04 = " %20.6f f10
* f11 = cust_AK_2025-04; expected 300025.0
quietly summarize value if role == "c_AK_2025-04"
assert r(N) == 1
scalar f11 = r(mean)
display "cust_AK_2025-04 = " %20.6f f11
* f12 = mwh_AK_2025-04; expected 0.5354329805849513
scalar f12 = f10/f11
display "mwh_AK_2025-04 = " %20.6f f12
* f13 = sales_AK_2025-05; expected 149552.44
quietly summarize value if role == "s_AK_2025-05"
assert r(N) == 1
scalar f13 = r(mean)
display "sales_AK_2025-05 = " %20.6f f13
* f14 = cust_AK_2025-05; expected 300318.0
quietly summarize value if role == "c_AK_2025-05"
assert r(N) == 1
scalar f14 = r(mean)
display "cust_AK_2025-05 = " %20.6f f14
* f15 = mwh_AK_2025-05; expected 0.49798027424263613
scalar f15 = f13/f14
display "mwh_AK_2025-05 = " %20.6f f15
* f16 = sales_AK_2025-06; expected 140595.23
quietly summarize value if role == "s_AK_2025-06"
assert r(N) == 1
scalar f16 = r(mean)
display "sales_AK_2025-06 = " %20.6f f16
* f17 = cust_AK_2025-06; expected 300780.0
quietly summarize value if role == "c_AK_2025-06"
assert r(N) == 1
scalar f17 = r(mean)
display "cust_AK_2025-06 = " %20.6f f17
* f18 = mwh_AK_2025-06; expected 0.46743543453687086
scalar f18 = f16/f17
display "mwh_AK_2025-06 = " %20.6f f18
* f19 = sales_AK_2025-07; expected 147353.15
quietly summarize value if role == "s_AK_2025-07"
assert r(N) == 1
scalar f19 = r(mean)
display "sales_AK_2025-07 = " %20.6f f19
* f20 = cust_AK_2025-07; expected 302081.0
quietly summarize value if role == "c_AK_2025-07"
assert r(N) == 1
scalar f20 = r(mean)
display "cust_AK_2025-07 = " %20.6f f20
* f21 = mwh_AK_2025-07; expected 0.48779350571535446
scalar f21 = f19/f20
display "mwh_AK_2025-07 = " %20.6f f21
* f22 = sales_AK_2025-08; expected 143297.04
quietly summarize value if role == "s_AK_2025-08"
assert r(N) == 1
scalar f22 = r(mean)
display "sales_AK_2025-08 = " %20.6f f22
* f23 = cust_AK_2025-08; expected 302345.0
quietly summarize value if role == "c_AK_2025-08"
assert r(N) == 1
scalar f23 = r(mean)
display "cust_AK_2025-08 = " %20.6f f23
* f24 = mwh_AK_2025-08; expected 0.4739520746167458
scalar f24 = f22/f23
display "mwh_AK_2025-08 = " %20.6f f24
* f25 = sales_AK_2025-09; expected 140653.38
quietly summarize value if role == "s_AK_2025-09"
assert r(N) == 1
scalar f25 = r(mean)
display "sales_AK_2025-09 = " %20.6f f25
* f26 = cust_AK_2025-09; expected 303064.0
quietly summarize value if role == "c_AK_2025-09"
assert r(N) == 1
scalar f26 = r(mean)
display "cust_AK_2025-09 = " %20.6f f26
* f27 = mwh_AK_2025-09; expected 0.4641045455745321
scalar f27 = f25/f26
display "mwh_AK_2025-09 = " %20.6f f27
* f28 = sales_AK_2025-10; expected 158050.4
quietly summarize value if role == "s_AK_2025-10"
assert r(N) == 1
scalar f28 = r(mean)
display "sales_AK_2025-10 = " %20.6f f28
* f29 = cust_AK_2025-10; expected 303689.0
quietly summarize value if role == "c_AK_2025-10"
assert r(N) == 1
scalar f29 = r(mean)
display "cust_AK_2025-10 = " %20.6f f29
* f30 = mwh_AK_2025-10; expected 0.5204350503310953
scalar f30 = f28/f29
display "mwh_AK_2025-10 = " %20.6f f30
* f31 = sales_AK_2025-11; expected 181924.45
quietly summarize value if role == "s_AK_2025-11"
assert r(N) == 1
scalar f31 = r(mean)
display "sales_AK_2025-11 = " %20.6f f31
* f32 = cust_AK_2025-11; expected 303214.0
quietly summarize value if role == "c_AK_2025-11"
assert r(N) == 1
scalar f32 = r(mean)
display "cust_AK_2025-11 = " %20.6f f32
* f33 = mwh_AK_2025-11; expected 0.5999869728970298
scalar f33 = f31/f32
display "mwh_AK_2025-11 = " %20.6f f33
* f34 = sales_AK_2025-12; expected 232226.89
quietly summarize value if role == "s_AK_2025-12"
assert r(N) == 1
scalar f34 = r(mean)
display "sales_AK_2025-12 = " %20.6f f34
* f35 = cust_AK_2025-12; expected 303657.0
quietly summarize value if role == "c_AK_2025-12"
assert r(N) == 1
scalar f35 = r(mean)
display "cust_AK_2025-12 = " %20.6f f35
* f36 = mwh_AK_2025-12; expected 0.7647671221147545
scalar f36 = f34/f35
display "mwh_AK_2025-12 = " %20.6f f36
* f37 = sales_AL_2025-01; expected 3741040.59
quietly summarize value if role == "s_AL_2025-01"
assert r(N) == 1
scalar f37 = r(mean)
display "sales_AL_2025-01 = " %20.6f f37
* f38 = cust_AL_2025-01; expected 2408931.0
quietly summarize value if role == "c_AL_2025-01"
assert r(N) == 1
scalar f38 = r(mean)
display "cust_AL_2025-01 = " %20.6f f38
* f39 = mwh_AL_2025-01; expected 1.5529878564392254
scalar f39 = f37/f38
display "mwh_AL_2025-01 = " %20.6f f39
* f40 = sales_AL_2025-02; expected 2660541.98
quietly summarize value if role == "s_AL_2025-02"
assert r(N) == 1
scalar f40 = r(mean)
display "sales_AL_2025-02 = " %20.6f f40
* f41 = cust_AL_2025-02; expected 2388730.0
quietly summarize value if role == "c_AL_2025-02"
assert r(N) == 1
scalar f41 = r(mean)
display "cust_AL_2025-02 = " %20.6f f41
* f42 = mwh_AL_2025-02; expected 1.11378932738317
scalar f42 = f40/f41
display "mwh_AL_2025-02 = " %20.6f f42
* f43 = sales_AL_2025-03; expected 2231569.45
quietly summarize value if role == "s_AL_2025-03"
assert r(N) == 1
scalar f43 = r(mean)
display "sales_AL_2025-03 = " %20.6f f43
* f44 = cust_AL_2025-03; expected 2412479.0
quietly summarize value if role == "c_AL_2025-03"
assert r(N) == 1
scalar f44 = r(mean)
display "cust_AL_2025-03 = " %20.6f f44
* f45 = mwh_AL_2025-03; expected 0.9250109327376529
scalar f45 = f43/f44
display "mwh_AL_2025-03 = " %20.6f f45
* f46 = sales_AL_2025-04; expected 2078866.4
quietly summarize value if role == "s_AL_2025-04"
assert r(N) == 1
scalar f46 = r(mean)
display "sales_AL_2025-04 = " %20.6f f46
* f47 = cust_AL_2025-04; expected 2415188.0
quietly summarize value if role == "c_AL_2025-04"
assert r(N) == 1
scalar f47 = r(mean)
display "cust_AL_2025-04 = " %20.6f f47
* f48 = mwh_AL_2025-04; expected 0.8607472378961804
scalar f48 = f46/f47
display "mwh_AL_2025-04 = " %20.6f f48
* f49 = sales_AL_2025-05; expected 2373218.41
quietly summarize value if role == "s_AL_2025-05"
assert r(N) == 1
scalar f49 = r(mean)
display "sales_AL_2025-05 = " %20.6f f49
* f50 = cust_AL_2025-05; expected 2416347.0
quietly summarize value if role == "c_AL_2025-05"
assert r(N) == 1
scalar f50 = r(mean)
display "cust_AL_2025-05 = " %20.6f f50
* f51 = mwh_AL_2025-05; expected 0.9821513259478047
scalar f51 = f49/f50
display "mwh_AL_2025-05 = " %20.6f f51
* f52 = sales_AL_2025-06; expected 3009818.05
quietly summarize value if role == "s_AL_2025-06"
assert r(N) == 1
scalar f52 = r(mean)
display "sales_AL_2025-06 = " %20.6f f52
* f53 = cust_AL_2025-06; expected 2423246.0
quietly summarize value if role == "c_AL_2025-06"
assert r(N) == 1
scalar f53 = r(mean)
display "cust_AL_2025-06 = " %20.6f f53
* f54 = mwh_AL_2025-06; expected 1.2420604635270212
scalar f54 = f52/f53
display "mwh_AL_2025-06 = " %20.6f f54
* f55 = sales_AL_2025-07; expected 3718134.64
quietly summarize value if role == "s_AL_2025-07"
assert r(N) == 1
scalar f55 = r(mean)
display "sales_AL_2025-07 = " %20.6f f55
* f56 = cust_AL_2025-07; expected 2427149.0
quietly summarize value if role == "c_AL_2025-07"
assert r(N) == 1
scalar f56 = r(mean)
display "cust_AL_2025-07 = " %20.6f f56
* f57 = mwh_AL_2025-07; expected 1.5318938557130197
scalar f57 = f55/f56
display "mwh_AL_2025-07 = " %20.6f f57
* f58 = sales_AL_2025-08; expected 3306830.76
quietly summarize value if role == "s_AL_2025-08"
assert r(N) == 1
scalar f58 = r(mean)
display "sales_AL_2025-08 = " %20.6f f58
* f59 = cust_AL_2025-08; expected 2435691.0
quietly summarize value if role == "c_AL_2025-08"
assert r(N) == 1
scalar f59 = r(mean)
display "cust_AL_2025-08 = " %20.6f f59
* f60 = mwh_AL_2025-08; expected 1.3576561066243624
scalar f60 = f58/f59
display "mwh_AL_2025-08 = " %20.6f f60
* f61 = sales_AL_2025-09; expected 2915124.53
quietly summarize value if role == "s_AL_2025-09"
assert r(N) == 1
scalar f61 = r(mean)
display "sales_AL_2025-09 = " %20.6f f61
* f62 = cust_AL_2025-09; expected 2435478.0
quietly summarize value if role == "c_AL_2025-09"
assert r(N) == 1
scalar f62 = r(mean)
display "cust_AL_2025-09 = " %20.6f f62
* f63 = mwh_AL_2025-09; expected 1.1969414340839868
scalar f63 = f61/f62
display "mwh_AL_2025-09 = " %20.6f f63
* f64 = sales_AL_2025-10; expected 2286457.34
quietly summarize value if role == "s_AL_2025-10"
assert r(N) == 1
scalar f64 = r(mean)
display "sales_AL_2025-10 = " %20.6f f64
* f65 = cust_AL_2025-10; expected 2436832.0
quietly summarize value if role == "c_AL_2025-10"
assert r(N) == 1
scalar f65 = r(mean)
display "cust_AL_2025-10 = " %20.6f f65
* f66 = mwh_AL_2025-10; expected 0.9382909203424774
scalar f66 = f64/f65
display "mwh_AL_2025-10 = " %20.6f f66
* f67 = sales_AL_2025-11; expected 2169055.98
quietly summarize value if role == "s_AL_2025-11"
assert r(N) == 1
scalar f67 = r(mean)
display "sales_AL_2025-11 = " %20.6f f67
* f68 = cust_AL_2025-11; expected 2436257.0
quietly summarize value if role == "c_AL_2025-11"
assert r(N) == 1
scalar f68 = r(mean)
display "cust_AL_2025-11 = " %20.6f f68
* f69 = mwh_AL_2025-11; expected 0.8903231391433662
scalar f69 = f67/f68
display "mwh_AL_2025-11 = " %20.6f f69
* f70 = sales_AL_2025-12; expected 2813631.87
quietly summarize value if role == "s_AL_2025-12"
assert r(N) == 1
scalar f70 = r(mean)
display "sales_AL_2025-12 = " %20.6f f70
* f71 = cust_AL_2025-12; expected 2439419.0
quietly summarize value if role == "c_AL_2025-12"
assert r(N) == 1
scalar f71 = r(mean)
display "cust_AL_2025-12 = " %20.6f f71
* f72 = mwh_AL_2025-12; expected 1.1534024577163662
scalar f72 = f70/f71
display "mwh_AL_2025-12 = " %20.6f f72
* f73 = sales_AR_2025-01; expected 2087280.78
quietly summarize value if role == "s_AR_2025-01"
assert r(N) == 1
scalar f73 = r(mean)
display "sales_AR_2025-01 = " %20.6f f73
* f74 = cust_AR_2025-01; expected 1481838.0
quietly summarize value if role == "c_AR_2025-01"
assert r(N) == 1
scalar f74 = r(mean)
display "cust_AR_2025-01 = " %20.6f f74
* f75 = mwh_AR_2025-01; expected 1.4085755527932202
scalar f75 = f73/f74
display "mwh_AR_2025-01 = " %20.6f f75
* f76 = sales_AR_2025-02; expected 1825345.28
quietly summarize value if role == "s_AR_2025-02"
assert r(N) == 1
scalar f76 = r(mean)
display "sales_AR_2025-02 = " %20.6f f76
* f77 = cust_AR_2025-02; expected 1482146.0
quietly summarize value if role == "c_AR_2025-02"
assert r(N) == 1
scalar f77 = r(mean)
display "cust_AR_2025-02 = " %20.6f f77
* f78 = mwh_AR_2025-02; expected 1.231555649713321
scalar f78 = f76/f77
display "mwh_AR_2025-02 = " %20.6f f78
* f79 = sales_AR_2025-03; expected 1445534.79
quietly summarize value if role == "s_AR_2025-03"
assert r(N) == 1
scalar f79 = r(mean)
display "sales_AR_2025-03 = " %20.6f f79
* f80 = cust_AR_2025-03; expected 1485224.0
quietly summarize value if role == "c_AR_2025-03"
assert r(N) == 1
scalar f80 = r(mean)
display "cust_AR_2025-03 = " %20.6f f80
* f81 = mwh_AR_2025-03; expected 0.9732772901595989
scalar f81 = f79/f80
display "mwh_AR_2025-03 = " %20.6f f81
* f82 = sales_AR_2025-04; expected 1104766.44
quietly summarize value if role == "s_AR_2025-04"
assert r(N) == 1
scalar f82 = r(mean)
display "sales_AR_2025-04 = " %20.6f f82
* f83 = cust_AR_2025-04; expected 1486280.0
quietly summarize value if role == "c_AR_2025-04"
assert r(N) == 1
scalar f83 = r(mean)
display "cust_AR_2025-04 = " %20.6f f83
* f84 = mwh_AR_2025-04; expected 0.7433097666657695
scalar f84 = f82/f83
display "mwh_AR_2025-04 = " %20.6f f84
* f85 = sales_AR_2025-05; expected 1213735.41
quietly summarize value if role == "s_AR_2025-05"
assert r(N) == 1
scalar f85 = r(mean)
display "sales_AR_2025-05 = " %20.6f f85
* f86 = cust_AR_2025-05; expected 1486536.0
quietly summarize value if role == "c_AR_2025-05"
assert r(N) == 1
scalar f86 = r(mean)
display "cust_AR_2025-05 = " %20.6f f86
* f87 = mwh_AR_2025-05; expected 0.816485715784885
scalar f87 = f85/f86
display "mwh_AR_2025-05 = " %20.6f f87
* f88 = sales_AR_2025-06; expected 1562909.77
quietly summarize value if role == "s_AR_2025-06"
assert r(N) == 1
scalar f88 = r(mean)
display "sales_AR_2025-06 = " %20.6f f88
* f89 = cust_AR_2025-06; expected 1489509.0
quietly summarize value if role == "c_AR_2025-06"
assert r(N) == 1
scalar f89 = r(mean)
display "cust_AR_2025-06 = " %20.6f f89
* f90 = mwh_AR_2025-06; expected 1.0492785004991578
scalar f90 = f88/f89
display "mwh_AR_2025-06 = " %20.6f f90
* f91 = sales_AR_2025-07; expected 2105550.42
quietly summarize value if role == "s_AR_2025-07"
assert r(N) == 1
scalar f91 = r(mean)
display "sales_AR_2025-07 = " %20.6f f91
* f92 = cust_AR_2025-07; expected 1491835.0
quietly summarize value if role == "c_AR_2025-07"
assert r(N) == 1
scalar f92 = r(mean)
display "cust_AR_2025-07 = " %20.6f f92
* f93 = mwh_AR_2025-07; expected 1.411382907627184
scalar f93 = f91/f92
display "mwh_AR_2025-07 = " %20.6f f93
* f94 = sales_AR_2025-08; expected 2144110.81
quietly summarize value if role == "s_AR_2025-08"
assert r(N) == 1
scalar f94 = r(mean)
display "sales_AR_2025-08 = " %20.6f f94
* f95 = cust_AR_2025-08; expected 1496939.0
quietly summarize value if role == "c_AR_2025-08"
assert r(N) == 1
scalar f95 = r(mean)
display "cust_AR_2025-08 = " %20.6f f95
* f96 = mwh_AR_2025-08; expected 1.4323301149879855
scalar f96 = f94/f95
display "mwh_AR_2025-08 = " %20.6f f96
* f97 = sales_AR_2025-09; expected 1658069.53
quietly summarize value if role == "s_AR_2025-09"
assert r(N) == 1
scalar f97 = r(mean)
display "sales_AR_2025-09 = " %20.6f f97
* f98 = cust_AR_2025-09; expected 1498300.0
quietly summarize value if role == "c_AR_2025-09"
assert r(N) == 1
scalar f98 = r(mean)
display "cust_AR_2025-09 = " %20.6f f98
* f99 = mwh_AR_2025-09; expected 1.1066338717212842
scalar f99 = f97/f98
display "mwh_AR_2025-09 = " %20.6f f99
* f100 = sales_AR_2025-10; expected 1355797.61
quietly summarize value if role == "s_AR_2025-10"
assert r(N) == 1
scalar f100 = r(mean)
display "sales_AR_2025-10 = " %20.6f f100
* f101 = cust_AR_2025-10; expected 1498348.0
quietly summarize value if role == "c_AR_2025-10"
assert r(N) == 1
scalar f101 = r(mean)
display "cust_AR_2025-10 = " %20.6f f101
* f102 = mwh_AR_2025-10; expected 0.90486162760587
scalar f102 = f100/f101
display "mwh_AR_2025-10 = " %20.6f f102
* f103 = sales_AR_2025-11; expected 1151921.92
quietly summarize value if role == "s_AR_2025-11"
assert r(N) == 1
scalar f103 = r(mean)
display "sales_AR_2025-11 = " %20.6f f103
* f104 = cust_AR_2025-11; expected 1496459.0
quietly summarize value if role == "c_AR_2025-11"
assert r(N) == 1
scalar f104 = r(mean)
display "cust_AR_2025-11 = " %20.6f f104
* f105 = mwh_AR_2025-11; expected 0.7697651054923655
scalar f105 = f103/f104
display "mwh_AR_2025-11 = " %20.6f f105
* f106 = sales_AR_2025-12; expected 1591435.25
quietly summarize value if role == "s_AR_2025-12"
assert r(N) == 1
scalar f106 = r(mean)
display "sales_AR_2025-12 = " %20.6f f106
* f107 = cust_AR_2025-12; expected 1498935.0
quietly summarize value if role == "c_AR_2025-12"
assert r(N) == 1
scalar f107 = r(mean)
display "cust_AR_2025-12 = " %20.6f f107
* f108 = mwh_AR_2025-12; expected 1.0617106478933376
scalar f108 = f106/f107
display "mwh_AR_2025-12 = " %20.6f f108
* f109 = sales_AZ_2025-01; expected 2704666.34
quietly summarize value if role == "s_AZ_2025-01"
assert r(N) == 1
scalar f109 = r(mean)
display "sales_AZ_2025-01 = " %20.6f f109
* f110 = cust_AZ_2025-01; expected 3175915.0
quietly summarize value if role == "c_AZ_2025-01"
assert r(N) == 1
scalar f110 = r(mean)
display "cust_AZ_2025-01 = " %20.6f f110
* f111 = mwh_AZ_2025-01; expected 0.8516179872572156
scalar f111 = f109/f110
display "mwh_AZ_2025-01 = " %20.6f f111
* f112 = sales_AZ_2025-02; expected 2066748.07
quietly summarize value if role == "s_AZ_2025-02"
assert r(N) == 1
scalar f112 = r(mean)
display "sales_AZ_2025-02 = " %20.6f f112
* f113 = cust_AZ_2025-02; expected 3179303.0
quietly summarize value if role == "c_AZ_2025-02"
assert r(N) == 1
scalar f113 = r(mean)
display "cust_AZ_2025-02 = " %20.6f f113
* f114 = mwh_AZ_2025-02; expected 0.6500632591483102
scalar f114 = f112/f113
display "mwh_AZ_2025-02 = " %20.6f f114
* f115 = sales_AZ_2025-03; expected 2319136.83
quietly summarize value if role == "s_AZ_2025-03"
assert r(N) == 1
scalar f115 = r(mean)
display "sales_AZ_2025-03 = " %20.6f f115
* f116 = cust_AZ_2025-03; expected 3181472.0
quietly summarize value if role == "c_AZ_2025-03"
assert r(N) == 1
scalar f116 = r(mean)
display "cust_AZ_2025-03 = " %20.6f f116
* f117 = mwh_AZ_2025-03; expected 0.7289508849991451
scalar f117 = f115/f116
display "mwh_AZ_2025-03 = " %20.6f f117
* f118 = sales_AZ_2025-04; expected 2441000.88
quietly summarize value if role == "s_AZ_2025-04"
assert r(N) == 1
scalar f118 = r(mean)
display "sales_AZ_2025-04 = " %20.6f f118
* f119 = cust_AZ_2025-04; expected 3182804.0
quietly summarize value if role == "c_AZ_2025-04"
assert r(N) == 1
scalar f119 = r(mean)
display "cust_AZ_2025-04 = " %20.6f f119
* f120 = mwh_AZ_2025-04; expected 0.7669340870502864
scalar f120 = f118/f119
display "mwh_AZ_2025-04 = " %20.6f f120
* f121 = sales_AZ_2025-05; expected 3201954.64
quietly summarize value if role == "s_AZ_2025-05"
assert r(N) == 1
scalar f121 = r(mean)
display "sales_AZ_2025-05 = " %20.6f f121
* f122 = cust_AZ_2025-05; expected 3184137.0
quietly summarize value if role == "c_AZ_2025-05"
assert r(N) == 1
scalar f122 = r(mean)
display "cust_AZ_2025-05 = " %20.6f f122
* f123 = mwh_AZ_2025-05; expected 1.0055957516903324
scalar f123 = f121/f122
display "mwh_AZ_2025-05 = " %20.6f f123
* f124 = sales_AZ_2025-06; expected 4425768.52
quietly summarize value if role == "s_AZ_2025-06"
assert r(N) == 1
scalar f124 = r(mean)
display "sales_AZ_2025-06 = " %20.6f f124
* f125 = cust_AZ_2025-06; expected 3189131.0
quietly summarize value if role == "c_AZ_2025-06"
assert r(N) == 1
scalar f125 = r(mean)
display "cust_AZ_2025-06 = " %20.6f f125
* f126 = mwh_AZ_2025-06; expected 1.3877662974647325
scalar f126 = f124/f125
display "mwh_AZ_2025-06 = " %20.6f f126
* f127 = sales_AZ_2025-07; expected 5310785.54
quietly summarize value if role == "s_AZ_2025-07"
assert r(N) == 1
scalar f127 = r(mean)
display "sales_AZ_2025-07 = " %20.6f f127
* f128 = cust_AZ_2025-07; expected 3192759.0
quietly summarize value if role == "c_AZ_2025-07"
assert r(N) == 1
scalar f128 = r(mean)
display "cust_AZ_2025-07 = " %20.6f f128
* f129 = mwh_AZ_2025-07; expected 1.6633844082813642
scalar f129 = f127/f128
display "mwh_AZ_2025-07 = " %20.6f f129
* f130 = sales_AZ_2025-08; expected 5549227.09
quietly summarize value if role == "s_AZ_2025-08"
assert r(N) == 1
scalar f130 = r(mean)
display "sales_AZ_2025-08 = " %20.6f f130
* f131 = cust_AZ_2025-08; expected 3200338.0
quietly summarize value if role == "c_AZ_2025-08"
assert r(N) == 1
scalar f131 = r(mean)
display "cust_AZ_2025-08 = " %20.6f f131
* f132 = mwh_AZ_2025-08; expected 1.733950317122754
scalar f132 = f130/f131
display "mwh_AZ_2025-08 = " %20.6f f132
* f133 = sales_AZ_2025-09; expected 4200395.87
quietly summarize value if role == "s_AZ_2025-09"
assert r(N) == 1
scalar f133 = r(mean)
display "sales_AZ_2025-09 = " %20.6f f133
* f134 = cust_AZ_2025-09; expected 3229462.0
quietly summarize value if role == "c_AZ_2025-09"
assert r(N) == 1
scalar f134 = r(mean)
display "cust_AZ_2025-09 = " %20.6f f134
* f135 = mwh_AZ_2025-09; expected 1.3006487984685995
scalar f135 = f133/f134
display "mwh_AZ_2025-09 = " %20.6f f135
* f136 = sales_AZ_2025-10; expected 2805610.19
quietly summarize value if role == "s_AZ_2025-10"
assert r(N) == 1
scalar f136 = r(mean)
display "sales_AZ_2025-10 = " %20.6f f136
* f137 = cust_AZ_2025-10; expected 3237105.0
quietly summarize value if role == "c_AZ_2025-10"
assert r(N) == 1
scalar f137 = r(mean)
display "cust_AZ_2025-10 = " %20.6f f137
* f138 = mwh_AZ_2025-10; expected 0.8667034866029987
scalar f138 = f136/f137
display "mwh_AZ_2025-10 = " %20.6f f138
* f139 = sales_AZ_2025-11; expected 2238628.35
quietly summarize value if role == "s_AZ_2025-11"
assert r(N) == 1
scalar f139 = r(mean)
display "sales_AZ_2025-11 = " %20.6f f139
* f140 = cust_AZ_2025-11; expected 3243577.0
quietly summarize value if role == "c_AZ_2025-11"
assert r(N) == 1
scalar f140 = r(mean)
display "cust_AZ_2025-11 = " %20.6f f140
* f141 = mwh_AZ_2025-11; expected 0.6901727167260097
scalar f141 = f139/f140
display "mwh_AZ_2025-11 = " %20.6f f141
* f142 = sales_AZ_2025-12; expected 2331105.69
quietly summarize value if role == "s_AZ_2025-12"
assert r(N) == 1
scalar f142 = r(mean)
display "sales_AZ_2025-12 = " %20.6f f142
* f143 = cust_AZ_2025-12; expected 3246954.0
quietly summarize value if role == "c_AZ_2025-12"
assert r(N) == 1
scalar f143 = r(mean)
display "cust_AZ_2025-12 = " %20.6f f143
* f144 = mwh_AZ_2025-12; expected 0.7179361610912874
scalar f144 = f142/f143
display "mwh_AZ_2025-12 = " %20.6f f144
* f145 = sales_CA_2025-01; expected 7983462.32
quietly summarize value if role == "s_CA_2025-01"
assert r(N) == 1
scalar f145 = r(mean)
display "sales_CA_2025-01 = " %20.6f f145
* f146 = cust_CA_2025-01; expected 14472367.0
quietly summarize value if role == "c_CA_2025-01"
assert r(N) == 1
scalar f146 = r(mean)
display "cust_CA_2025-01 = " %20.6f f146
* f147 = mwh_CA_2025-01; expected 0.5516348721670754
scalar f147 = f145/f146
display "mwh_CA_2025-01 = " %20.6f f147
* f148 = sales_CA_2025-02; expected 6331114.65
quietly summarize value if role == "s_CA_2025-02"
assert r(N) == 1
scalar f148 = r(mean)
display "sales_CA_2025-02 = " %20.6f f148
* f149 = cust_CA_2025-02; expected 13766399.0
quietly summarize value if role == "c_CA_2025-02"
assert r(N) == 1
scalar f149 = r(mean)
display "cust_CA_2025-02 = " %20.6f f149
* f150 = mwh_CA_2025-02; expected 0.4598962045194245
scalar f150 = f148/f149
display "mwh_CA_2025-02 = " %20.6f f150
* f151 = sales_CA_2025-03; expected 6017178.19
quietly summarize value if role == "s_CA_2025-03"
assert r(N) == 1
scalar f151 = r(mean)
display "sales_CA_2025-03 = " %20.6f f151
* f152 = cust_CA_2025-03; expected 14260410.0
quietly summarize value if role == "c_CA_2025-03"
assert r(N) == 1
scalar f152 = r(mean)
display "cust_CA_2025-03 = " %20.6f f152
* f153 = mwh_CA_2025-03; expected 0.4219498731102402
scalar f153 = f151/f152
display "mwh_CA_2025-03 = " %20.6f f153
* f154 = sales_CA_2025-04; expected 5744154.8
quietly summarize value if role == "s_CA_2025-04"
assert r(N) == 1
scalar f154 = r(mean)
display "sales_CA_2025-04 = " %20.6f f154
* f155 = cust_CA_2025-04; expected 14486502.0
quietly summarize value if role == "c_CA_2025-04"
assert r(N) == 1
scalar f155 = r(mean)
display "cust_CA_2025-04 = " %20.6f f155
* f156 = mwh_CA_2025-04; expected 0.3965177238784076
scalar f156 = f154/f155
display "mwh_CA_2025-04 = " %20.6f f156
* f157 = sales_CA_2025-05; expected 5846598.79
quietly summarize value if role == "s_CA_2025-05"
assert r(N) == 1
scalar f157 = r(mean)
display "sales_CA_2025-05 = " %20.6f f157
* f158 = cust_CA_2025-05; expected 14282175.0
quietly summarize value if role == "c_CA_2025-05"
assert r(N) == 1
scalar f158 = r(mean)
display "cust_CA_2025-05 = " %20.6f f158
* f159 = mwh_CA_2025-05; expected 0.40936333506626266
scalar f159 = f157/f158
display "mwh_CA_2025-05 = " %20.6f f159
* f160 = sales_CA_2025-06; expected 7039038.28
quietly summarize value if role == "s_CA_2025-06"
assert r(N) == 1
scalar f160 = r(mean)
display "sales_CA_2025-06 = " %20.6f f160
* f161 = cust_CA_2025-06; expected 14083499.0
quietly summarize value if role == "c_CA_2025-06"
assert r(N) == 1
scalar f161 = r(mean)
display "cust_CA_2025-06 = " %20.6f f161
* f162 = mwh_CA_2025-06; expected 0.4998074896018383
scalar f162 = f160/f161
display "mwh_CA_2025-06 = " %20.6f f162
* f163 = sales_CA_2025-07; expected 8559722.33
quietly summarize value if role == "s_CA_2025-07"
assert r(N) == 1
scalar f163 = r(mean)
display "sales_CA_2025-07 = " %20.6f f163
* f164 = cust_CA_2025-07; expected 14531682.0
quietly summarize value if role == "c_CA_2025-07"
assert r(N) == 1
scalar f164 = r(mean)
display "cust_CA_2025-07 = " %20.6f f164
* f165 = mwh_CA_2025-07; expected 0.5890386487950947
scalar f165 = f163/f164
display "mwh_CA_2025-07 = " %20.6f f165
* f166 = sales_CA_2025-08; expected 9038159.35
quietly summarize value if role == "s_CA_2025-08"
assert r(N) == 1
scalar f166 = r(mean)
display "sales_CA_2025-08 = " %20.6f f166
* f167 = cust_CA_2025-08; expected 14362473.0
quietly summarize value if role == "c_CA_2025-08"
assert r(N) == 1
scalar f167 = r(mean)
display "cust_CA_2025-08 = " %20.6f f167
* f168 = mwh_CA_2025-08; expected 0.6292899105885177
scalar f168 = f166/f167
display "mwh_CA_2025-08 = " %20.6f f168
* f169 = sales_CA_2025-09; expected 9117333.43
quietly summarize value if role == "s_CA_2025-09"
assert r(N) == 1
scalar f169 = r(mean)
display "sales_CA_2025-09 = " %20.6f f169
* f170 = cust_CA_2025-09; expected 14533649.0
quietly summarize value if role == "c_CA_2025-09"
assert r(N) == 1
scalar f170 = r(mean)
display "cust_CA_2025-09 = " %20.6f f170
* f171 = mwh_CA_2025-09; expected 0.627325830560515
scalar f171 = f169/f170
display "mwh_CA_2025-09 = " %20.6f f171
* f172 = sales_CA_2025-10; expected 6635668.13
quietly summarize value if role == "s_CA_2025-10"
assert r(N) == 1
scalar f172 = r(mean)
display "sales_CA_2025-10 = " %20.6f f172
* f173 = cust_CA_2025-10; expected 14813797.0
quietly summarize value if role == "c_CA_2025-10"
assert r(N) == 1
scalar f173 = r(mean)
display "cust_CA_2025-10 = " %20.6f f173
* f174 = mwh_CA_2025-10; expected 0.447938373261089
scalar f174 = f172/f173
display "mwh_CA_2025-10 = " %20.6f f174
* f175 = sales_CA_2025-11; expected 5766991.02
quietly summarize value if role == "s_CA_2025-11"
assert r(N) == 1
scalar f175 = r(mean)
display "sales_CA_2025-11 = " %20.6f f175
* f176 = cust_CA_2025-11; expected 13865177.0
quietly summarize value if role == "c_CA_2025-11"
assert r(N) == 1
scalar f176 = r(mean)
display "cust_CA_2025-11 = " %20.6f f176
* f177 = mwh_CA_2025-11; expected 0.4159334583323386
scalar f177 = f175/f176
display "mwh_CA_2025-11 = " %20.6f f177
* f178 = sales_CA_2025-12; expected 7034403.71
quietly summarize value if role == "s_CA_2025-12"
assert r(N) == 1
scalar f178 = r(mean)
display "sales_CA_2025-12 = " %20.6f f178
* f179 = cust_CA_2025-12; expected 15000882.0
quietly summarize value if role == "c_CA_2025-12"
assert r(N) == 1
scalar f179 = r(mean)
display "cust_CA_2025-12 = " %20.6f f179
* f180 = mwh_CA_2025-12; expected 0.4689326740920967
scalar f180 = f178/f179
display "mwh_CA_2025-12 = " %20.6f f180
* f181 = sales_CO_2025-01; expected 1896742.54
quietly summarize value if role == "s_CO_2025-01"
assert r(N) == 1
scalar f181 = r(mean)
display "sales_CO_2025-01 = " %20.6f f181
* f182 = cust_CO_2025-01; expected 2585858.0
quietly summarize value if role == "c_CO_2025-01"
assert r(N) == 1
scalar f182 = r(mean)
display "cust_CO_2025-01 = " %20.6f f182
* f183 = mwh_CO_2025-01; expected 0.7335060703255941
scalar f183 = f181/f182
display "mwh_CO_2025-01 = " %20.6f f183
* f184 = sales_CO_2025-02; expected 1599366.12
quietly summarize value if role == "s_CO_2025-02"
assert r(N) == 1
scalar f184 = r(mean)
display "sales_CO_2025-02 = " %20.6f f184
* f185 = cust_CO_2025-02; expected 2588834.0
quietly summarize value if role == "c_CO_2025-02"
assert r(N) == 1
scalar f185 = r(mean)
display "cust_CO_2025-02 = " %20.6f f185
* f186 = mwh_CO_2025-02; expected 0.6177940030144845
scalar f186 = f184/f185
display "mwh_CO_2025-02 = " %20.6f f186
* f187 = sales_CO_2025-03; expected 1551019.77
quietly summarize value if role == "s_CO_2025-03"
assert r(N) == 1
scalar f187 = r(mean)
display "sales_CO_2025-03 = " %20.6f f187
* f188 = cust_CO_2025-03; expected 2590793.0
quietly summarize value if role == "c_CO_2025-03"
assert r(N) == 1
scalar f188 = r(mean)
display "cust_CO_2025-03 = " %20.6f f188
* f189 = mwh_CO_2025-03; expected 0.5986660339131686
scalar f189 = f187/f188
display "mwh_CO_2025-03 = " %20.6f f189
* f190 = sales_CO_2025-04; expected 1400825.52
quietly summarize value if role == "s_CO_2025-04"
assert r(N) == 1
scalar f190 = r(mean)
display "sales_CO_2025-04 = " %20.6f f190
* f191 = cust_CO_2025-04; expected 2592271.0
quietly summarize value if role == "c_CO_2025-04"
assert r(N) == 1
scalar f191 = r(mean)
display "cust_CO_2025-04 = " %20.6f f191
* f192 = mwh_CO_2025-04; expected 0.5403854458117998
scalar f192 = f190/f191
display "mwh_CO_2025-04 = " %20.6f f192
* f193 = sales_CO_2025-05; expected 1468725.23
quietly summarize value if role == "s_CO_2025-05"
assert r(N) == 1
scalar f193 = r(mean)
display "sales_CO_2025-05 = " %20.6f f193
* f194 = cust_CO_2025-05; expected 2593925.0
quietly summarize value if role == "c_CO_2025-05"
assert r(N) == 1
scalar f194 = r(mean)
display "cust_CO_2025-05 = " %20.6f f194
* f195 = mwh_CO_2025-05; expected 0.566217307747911
scalar f195 = f193/f194
display "mwh_CO_2025-05 = " %20.6f f195
* f196 = sales_CO_2025-06; expected 1793070.16
quietly summarize value if role == "s_CO_2025-06"
assert r(N) == 1
scalar f196 = r(mean)
display "sales_CO_2025-06 = " %20.6f f196
* f197 = cust_CO_2025-06; expected 2596125.0
quietly summarize value if role == "c_CO_2025-06"
assert r(N) == 1
scalar f197 = r(mean)
display "cust_CO_2025-06 = " %20.6f f197
* f198 = mwh_CO_2025-06; expected 0.6906717357600269
scalar f198 = f196/f197
display "mwh_CO_2025-06 = " %20.6f f198
* f199 = sales_CO_2025-07; expected 2305898.59
quietly summarize value if role == "s_CO_2025-07"
assert r(N) == 1
scalar f199 = r(mean)
display "sales_CO_2025-07 = " %20.6f f199
* f200 = cust_CO_2025-07; expected 2599439.0
quietly summarize value if role == "c_CO_2025-07"
assert r(N) == 1
scalar f200 = r(mean)
display "cust_CO_2025-07 = " %20.6f f200
* f201 = mwh_CO_2025-07; expected 0.8870754766701584
scalar f201 = f199/f200
display "mwh_CO_2025-07 = " %20.6f f201
* f202 = sales_CO_2025-08; expected 2225444.91
quietly summarize value if role == "s_CO_2025-08"
assert r(N) == 1
scalar f202 = r(mean)
display "sales_CO_2025-08 = " %20.6f f202
* f203 = cust_CO_2025-08; expected 2602188.0
quietly summarize value if role == "c_CO_2025-08"
assert r(N) == 1
scalar f203 = r(mean)
display "cust_CO_2025-08 = " %20.6f f203
* f204 = mwh_CO_2025-08; expected 0.8552206489308228
scalar f204 = f202/f203
display "mwh_CO_2025-08 = " %20.6f f204
* f205 = sales_CO_2025-09; expected 1704422.3
quietly summarize value if role == "s_CO_2025-09"
assert r(N) == 1
scalar f205 = r(mean)
display "sales_CO_2025-09 = " %20.6f f205
* f206 = cust_CO_2025-09; expected 2614346.0
quietly summarize value if role == "c_CO_2025-09"
assert r(N) == 1
scalar f206 = r(mean)
display "cust_CO_2025-09 = " %20.6f f206
* f207 = mwh_CO_2025-09; expected 0.6519497801744681
scalar f207 = f205/f206
display "mwh_CO_2025-09 = " %20.6f f207
* f208 = sales_CO_2025-10; expected 1493132.33
quietly summarize value if role == "s_CO_2025-10"
assert r(N) == 1
scalar f208 = r(mean)
display "sales_CO_2025-10 = " %20.6f f208
* f209 = cust_CO_2025-10; expected 2617414.0
quietly summarize value if role == "c_CO_2025-10"
assert r(N) == 1
scalar f209 = r(mean)
display "cust_CO_2025-10 = " %20.6f f209
* f210 = mwh_CO_2025-10; expected 0.5704608938440766
scalar f210 = f208/f209
display "mwh_CO_2025-10 = " %20.6f f210
* f211 = sales_CO_2025-11; expected 1433951.55
quietly summarize value if role == "s_CO_2025-11"
assert r(N) == 1
scalar f211 = r(mean)
display "sales_CO_2025-11 = " %20.6f f211
* f212 = cust_CO_2025-11; expected 2617692.0
quietly summarize value if role == "c_CO_2025-11"
assert r(N) == 1
scalar f212 = r(mean)
display "cust_CO_2025-11 = " %20.6f f212
* f213 = mwh_CO_2025-11; expected 0.5477923109365044
scalar f213 = f211/f212
display "mwh_CO_2025-11 = " %20.6f f213
* f214 = sales_CO_2025-12; expected 1676081.97
quietly summarize value if role == "s_CO_2025-12"
assert r(N) == 1
scalar f214 = r(mean)
display "sales_CO_2025-12 = " %20.6f f214
* f215 = cust_CO_2025-12; expected 2618603.0
quietly summarize value if role == "c_CO_2025-12"
assert r(N) == 1
scalar f215 = r(mean)
display "cust_CO_2025-12 = " %20.6f f215
* f216 = mwh_CO_2025-12; expected 0.640067230504204
scalar f216 = f214/f215
display "mwh_CO_2025-12 = " %20.6f f216
* f217 = sales_CT_2025-01; expected 1384178.62
quietly summarize value if role == "s_CT_2025-01"
assert r(N) == 1
scalar f217 = r(mean)
display "sales_CT_2025-01 = " %20.6f f217
* f218 = cust_CT_2025-01; expected 1565833.0
quietly summarize value if role == "c_CT_2025-01"
assert r(N) == 1
scalar f218 = r(mean)
display "cust_CT_2025-01 = " %20.6f f218
* f219 = mwh_CT_2025-01; expected 0.8839886629033876
scalar f219 = f217/f218
display "mwh_CT_2025-01 = " %20.6f f219
* f220 = sales_CT_2025-02; expected 1139326.78
quietly summarize value if role == "s_CT_2025-02"
assert r(N) == 1
scalar f220 = r(mean)
display "sales_CT_2025-02 = " %20.6f f220
* f221 = cust_CT_2025-02; expected 1567734.0
quietly summarize value if role == "c_CT_2025-02"
assert r(N) == 1
scalar f221 = r(mean)
display "cust_CT_2025-02 = " %20.6f f221
* f222 = mwh_CT_2025-02; expected 0.7267347521964823
scalar f222 = f220/f221
display "mwh_CT_2025-02 = " %20.6f f222
* f223 = sales_CT_2025-03; expected 1005779.81
quietly summarize value if role == "s_CT_2025-03"
assert r(N) == 1
scalar f223 = r(mean)
display "sales_CT_2025-03 = " %20.6f f223
* f224 = cust_CT_2025-03; expected 1568386.0
quietly summarize value if role == "c_CT_2025-03"
assert r(N) == 1
scalar f224 = r(mean)
display "cust_CT_2025-03 = " %20.6f f224
* f225 = mwh_CT_2025-03; expected 0.6412833384128652
scalar f225 = f223/f224
display "mwh_CT_2025-03 = " %20.6f f225
* f226 = sales_CT_2025-04; expected 854582.47
quietly summarize value if role == "s_CT_2025-04"
assert r(N) == 1
scalar f226 = r(mean)
display "sales_CT_2025-04 = " %20.6f f226
* f227 = cust_CT_2025-04; expected 1571766.0
quietly summarize value if role == "c_CT_2025-04"
assert r(N) == 1
scalar f227 = r(mean)
display "cust_CT_2025-04 = " %20.6f f227
* f228 = mwh_CT_2025-04; expected 0.5437084591472268
scalar f228 = f226/f227
display "mwh_CT_2025-04 = " %20.6f f228
* f229 = sales_CT_2025-05; expected 842135.19
quietly summarize value if role == "s_CT_2025-05"
assert r(N) == 1
scalar f229 = r(mean)
display "sales_CT_2025-05 = " %20.6f f229
* f230 = cust_CT_2025-05; expected 1573806.0
quietly summarize value if role == "c_CT_2025-05"
assert r(N) == 1
scalar f230 = r(mean)
display "cust_CT_2025-05 = " %20.6f f230
* f231 = mwh_CT_2025-05; expected 0.5350946622391832
scalar f231 = f229/f230
display "mwh_CT_2025-05 = " %20.6f f231
* f232 = sales_CT_2025-06; expected 1169241.2
quietly summarize value if role == "s_CT_2025-06"
assert r(N) == 1
scalar f232 = r(mean)
display "sales_CT_2025-06 = " %20.6f f232
* f233 = cust_CT_2025-06; expected 1575349.0
quietly summarize value if role == "c_CT_2025-06"
assert r(N) == 1
scalar f233 = r(mean)
display "cust_CT_2025-06 = " %20.6f f233
* f234 = mwh_CT_2025-06; expected 0.7422109005686993
scalar f234 = f232/f233
display "mwh_CT_2025-06 = " %20.6f f234
* f235 = sales_CT_2025-07; expected 1605673.01
quietly summarize value if role == "s_CT_2025-07"
assert r(N) == 1
scalar f235 = r(mean)
display "sales_CT_2025-07 = " %20.6f f235
* f236 = cust_CT_2025-07; expected 1575668.0
quietly summarize value if role == "c_CT_2025-07"
assert r(N) == 1
scalar f236 = r(mean)
display "cust_CT_2025-07 = " %20.6f f236
* f237 = mwh_CT_2025-07; expected 1.0190427234671264
scalar f237 = f235/f236
display "mwh_CT_2025-07 = " %20.6f f237
* f238 = sales_CT_2025-08; expected 1250246.7
quietly summarize value if role == "s_CT_2025-08"
assert r(N) == 1
scalar f238 = r(mean)
display "sales_CT_2025-08 = " %20.6f f238
* f239 = cust_CT_2025-08; expected 1577140.0
quietly summarize value if role == "c_CT_2025-08"
assert r(N) == 1
scalar f239 = r(mean)
display "cust_CT_2025-08 = " %20.6f f239
* f240 = mwh_CT_2025-08; expected 0.792730321975221
scalar f240 = f238/f239
display "mwh_CT_2025-08 = " %20.6f f240
* f241 = sales_CT_2025-09; expected 910069.52
quietly summarize value if role == "s_CT_2025-09"
assert r(N) == 1
scalar f241 = r(mean)
display "sales_CT_2025-09 = " %20.6f f241
* f242 = cust_CT_2025-09; expected 1597711.0
quietly summarize value if role == "c_CT_2025-09"
assert r(N) == 1
scalar f242 = r(mean)
display "cust_CT_2025-09 = " %20.6f f242
* f243 = mwh_CT_2025-09; expected 0.5696083459399103
scalar f243 = f241/f242
display "mwh_CT_2025-09 = " %20.6f f243
* f244 = sales_CT_2025-10; expected 838211.88
quietly summarize value if role == "s_CT_2025-10"
assert r(N) == 1
scalar f244 = r(mean)
display "sales_CT_2025-10 = " %20.6f f244
* f245 = cust_CT_2025-10; expected 1598142.0
quietly summarize value if role == "c_CT_2025-10"
assert r(N) == 1
scalar f245 = r(mean)
display "cust_CT_2025-10 = " %20.6f f245
* f246 = mwh_CT_2025-10; expected 0.524491490743626
scalar f246 = f244/f245
display "mwh_CT_2025-10 = " %20.6f f246
* f247 = sales_CT_2025-11; expected 985032.4
quietly summarize value if role == "s_CT_2025-11"
assert r(N) == 1
scalar f247 = r(mean)
display "sales_CT_2025-11 = " %20.6f f247
* f248 = cust_CT_2025-11; expected 1601485.0
quietly summarize value if role == "c_CT_2025-11"
assert r(N) == 1
scalar f248 = r(mean)
display "cust_CT_2025-11 = " %20.6f f248
* f249 = mwh_CT_2025-11; expected 0.615074384087269
scalar f249 = f247/f248
display "mwh_CT_2025-11 = " %20.6f f249
* f250 = sales_CT_2025-12; expected 1382760.44
quietly summarize value if role == "s_CT_2025-12"
assert r(N) == 1
scalar f250 = r(mean)
display "sales_CT_2025-12 = " %20.6f f250
* f251 = cust_CT_2025-12; expected 1605270.0
quietly summarize value if role == "c_CT_2025-12"
assert r(N) == 1
scalar f251 = r(mean)
display "cust_CT_2025-12 = " %20.6f f251
* f252 = mwh_CT_2025-12; expected 0.8613880780180281
scalar f252 = f250/f251
display "mwh_CT_2025-12 = " %20.6f f252
* f253 = sales_DC_2025-01; expected 271037.78
quietly summarize value if role == "s_DC_2025-01"
assert r(N) == 1
scalar f253 = r(mean)
display "sales_DC_2025-01 = " %20.6f f253
* f254 = cust_DC_2025-01; expected 322532.0
quietly summarize value if role == "c_DC_2025-01"
assert r(N) == 1
scalar f254 = r(mean)
display "cust_DC_2025-01 = " %20.6f f254
* f255 = mwh_DC_2025-01; expected 0.8403438418513512
scalar f255 = f253/f254
display "mwh_DC_2025-01 = " %20.6f f255
* f256 = sales_DC_2025-02; expected 222325.94
quietly summarize value if role == "s_DC_2025-02"
assert r(N) == 1
scalar f256 = r(mean)
display "sales_DC_2025-02 = " %20.6f f256
* f257 = cust_DC_2025-02; expected 323022.0
quietly summarize value if role == "c_DC_2025-02"
assert r(N) == 1
scalar f257 = r(mean)
display "cust_DC_2025-02 = " %20.6f f257
* f258 = mwh_DC_2025-02; expected 0.6882687247308233
scalar f258 = f256/f257
display "mwh_DC_2025-02 = " %20.6f f258
* f259 = sales_DC_2025-03; expected 205933.15
quietly summarize value if role == "s_DC_2025-03"
assert r(N) == 1
scalar f259 = r(mean)
display "sales_DC_2025-03 = " %20.6f f259
* f260 = cust_DC_2025-03; expected 324371.0
quietly summarize value if role == "c_DC_2025-03"
assert r(N) == 1
scalar f260 = r(mean)
display "cust_DC_2025-03 = " %20.6f f260
* f261 = mwh_DC_2025-03; expected 0.6348691775775269
scalar f261 = f259/f260
display "mwh_DC_2025-03 = " %20.6f f261
* f262 = sales_DC_2025-04; expected 158737.61
quietly summarize value if role == "s_DC_2025-04"
assert r(N) == 1
scalar f262 = r(mean)
display "sales_DC_2025-04 = " %20.6f f262
* f263 = cust_DC_2025-04; expected 325128.0
quietly summarize value if role == "c_DC_2025-04"
assert r(N) == 1
scalar f263 = r(mean)
display "cust_DC_2025-04 = " %20.6f f263
* f264 = mwh_DC_2025-04; expected 0.48823112743288793
scalar f264 = f262/f263
display "mwh_DC_2025-04 = " %20.6f f264
* f265 = sales_DC_2025-05; expected 164762.93
quietly summarize value if role == "s_DC_2025-05"
assert r(N) == 1
scalar f265 = r(mean)
display "sales_DC_2025-05 = " %20.6f f265
* f266 = cust_DC_2025-05; expected 324739.0
quietly summarize value if role == "c_DC_2025-05"
assert r(N) == 1
scalar f266 = r(mean)
display "cust_DC_2025-05 = " %20.6f f266
* f267 = mwh_DC_2025-05; expected 0.5073703189330508
scalar f267 = f265/f266
display "mwh_DC_2025-05 = " %20.6f f267
* f268 = sales_DC_2025-06; expected 207977.71
quietly summarize value if role == "s_DC_2025-06"
assert r(N) == 1
scalar f268 = r(mean)
display "sales_DC_2025-06 = " %20.6f f268
* f269 = cust_DC_2025-06; expected 324897.0
quietly summarize value if role == "c_DC_2025-06"
assert r(N) == 1
scalar f269 = r(mean)
display "cust_DC_2025-06 = " %20.6f f269
* f270 = mwh_DC_2025-06; expected 0.6401342887130382
scalar f270 = f268/f269
display "mwh_DC_2025-06 = " %20.6f f270
* f271 = sales_DC_2025-07; expected 281671.65
quietly summarize value if role == "s_DC_2025-07"
assert r(N) == 1
scalar f271 = r(mean)
display "sales_DC_2025-07 = " %20.6f f271
* f272 = cust_DC_2025-07; expected 325300.0
quietly summarize value if role == "c_DC_2025-07"
assert r(N) == 1
scalar f272 = r(mean)
display "cust_DC_2025-07 = " %20.6f f272
* f273 = mwh_DC_2025-07; expected 0.8658827236397173
scalar f273 = f271/f272
display "mwh_DC_2025-07 = " %20.6f f273
* f274 = sales_DC_2025-08; expected 239496.65
quietly summarize value if role == "s_DC_2025-08"
assert r(N) == 1
scalar f274 = r(mean)
display "sales_DC_2025-08 = " %20.6f f274
* f275 = cust_DC_2025-08; expected 325154.0
quietly summarize value if role == "c_DC_2025-08"
assert r(N) == 1
scalar f275 = r(mean)
display "cust_DC_2025-08 = " %20.6f f275
* f276 = mwh_DC_2025-08; expected 0.736563751330139
scalar f276 = f274/f275
display "mwh_DC_2025-08 = " %20.6f f276
* f277 = sales_DC_2025-09; expected 177746.0
quietly summarize value if role == "s_DC_2025-09"
assert r(N) == 1
scalar f277 = r(mean)
display "sales_DC_2025-09 = " %20.6f f277
* f278 = cust_DC_2025-09; expected 325077.0
quietly summarize value if role == "c_DC_2025-09"
assert r(N) == 1
scalar f278 = r(mean)
display "cust_DC_2025-09 = " %20.6f f278
* f279 = mwh_DC_2025-09; expected 0.546781224140742
scalar f279 = f277/f278
display "mwh_DC_2025-09 = " %20.6f f279
* f280 = sales_DC_2025-10; expected 157072.56
quietly summarize value if role == "s_DC_2025-10"
assert r(N) == 1
scalar f280 = r(mean)
display "sales_DC_2025-10 = " %20.6f f280
* f281 = cust_DC_2025-10; expected 325337.0
quietly summarize value if role == "c_DC_2025-10"
assert r(N) == 1
scalar f281 = r(mean)
display "cust_DC_2025-10 = " %20.6f f281
* f282 = mwh_DC_2025-10; expected 0.482799558611532
scalar f282 = f280/f281
display "mwh_DC_2025-10 = " %20.6f f282
* f283 = sales_DC_2025-11; expected 155159.93
quietly summarize value if role == "s_DC_2025-11"
assert r(N) == 1
scalar f283 = r(mean)
display "sales_DC_2025-11 = " %20.6f f283
* f284 = cust_DC_2025-11; expected 325508.0
quietly summarize value if role == "c_DC_2025-11"
assert r(N) == 1
scalar f284 = r(mean)
display "cust_DC_2025-11 = " %20.6f f284
* f285 = mwh_DC_2025-11; expected 0.47667009720191206
scalar f285 = f283/f284
display "mwh_DC_2025-11 = " %20.6f f285
* f286 = sales_DC_2025-12; expected 247968.11
quietly summarize value if role == "s_DC_2025-12"
assert r(N) == 1
scalar f286 = r(mean)
display "sales_DC_2025-12 = " %20.6f f286
* f287 = cust_DC_2025-12; expected 326082.0
quietly summarize value if role == "c_DC_2025-12"
assert r(N) == 1
scalar f287 = r(mean)
display "cust_DC_2025-12 = " %20.6f f287
* f288 = mwh_DC_2025-12; expected 0.7604470961291945
scalar f288 = f286/f287
display "mwh_DC_2025-12 = " %20.6f f288
* f289 = sales_DE_2025-01; expected 575725.53
quietly summarize value if role == "s_DE_2025-01"
assert r(N) == 1
scalar f289 = r(mean)
display "sales_DE_2025-01 = " %20.6f f289
* f290 = cust_DE_2025-01; expected 478693.0
quietly summarize value if role == "c_DE_2025-01"
assert r(N) == 1
scalar f290 = r(mean)
display "cust_DE_2025-01 = " %20.6f f290
* f291 = mwh_DE_2025-01; expected 1.2027030476735612
scalar f291 = f289/f290
display "mwh_DE_2025-01 = " %20.6f f291
* f292 = sales_DE_2025-02; expected 522253.27
quietly summarize value if role == "s_DE_2025-02"
assert r(N) == 1
scalar f292 = r(mean)
display "sales_DE_2025-02 = " %20.6f f292
* f293 = cust_DE_2025-02; expected 479292.0
quietly summarize value if role == "c_DE_2025-02"
assert r(N) == 1
scalar f293 = r(mean)
display "cust_DE_2025-02 = " %20.6f f293
* f294 = mwh_DE_2025-02; expected 1.0896348572477739
scalar f294 = f292/f293
display "mwh_DE_2025-02 = " %20.6f f294
* f295 = sales_DE_2025-03; expected 445417.76
quietly summarize value if role == "s_DE_2025-03"
assert r(N) == 1
scalar f295 = r(mean)
display "sales_DE_2025-03 = " %20.6f f295
* f296 = cust_DE_2025-03; expected 479917.0
quietly summarize value if role == "c_DE_2025-03"
assert r(N) == 1
scalar f296 = r(mean)
display "cust_DE_2025-03 = " %20.6f f296
* f297 = mwh_DE_2025-03; expected 0.928114153072302
scalar f297 = f295/f296
display "mwh_DE_2025-03 = " %20.6f f297
* f298 = sales_DE_2025-04; expected 340121.63
quietly summarize value if role == "s_DE_2025-04"
assert r(N) == 1
scalar f298 = r(mean)
display "sales_DE_2025-04 = " %20.6f f298
* f299 = cust_DE_2025-04; expected 480729.0
quietly summarize value if role == "c_DE_2025-04"
assert r(N) == 1
scalar f299 = r(mean)
display "cust_DE_2025-04 = " %20.6f f299
* f300 = mwh_DE_2025-04; expected 0.7075121950204794
scalar f300 = f298/f299
display "mwh_DE_2025-04 = " %20.6f f300
* f301 = sales_DE_2025-05; expected 314500.29
quietly summarize value if role == "s_DE_2025-05"
assert r(N) == 1
scalar f301 = r(mean)
display "sales_DE_2025-05 = " %20.6f f301
* f302 = cust_DE_2025-05; expected 480584.0
quietly summarize value if role == "c_DE_2025-05"
assert r(N) == 1
scalar f302 = r(mean)
display "cust_DE_2025-05 = " %20.6f f302
* f303 = mwh_DE_2025-05; expected 0.6544127353386713
scalar f303 = f301/f302
display "mwh_DE_2025-05 = " %20.6f f303
* f304 = sales_DE_2025-06; expected 410152.47
quietly summarize value if role == "s_DE_2025-06"
assert r(N) == 1
scalar f304 = r(mean)
display "sales_DE_2025-06 = " %20.6f f304
* f305 = cust_DE_2025-06; expected 481323.0
quietly summarize value if role == "c_DE_2025-06"
assert r(N) == 1
scalar f305 = r(mean)
display "cust_DE_2025-06 = " %20.6f f305
* f306 = mwh_DE_2025-06; expected 0.8521356137146988
scalar f306 = f304/f305
display "mwh_DE_2025-06 = " %20.6f f306
* f307 = sales_DE_2025-07; expected 596303.44
quietly summarize value if role == "s_DE_2025-07"
assert r(N) == 1
scalar f307 = r(mean)
display "sales_DE_2025-07 = " %20.6f f307
* f308 = cust_DE_2025-07; expected 482134.0
quietly summarize value if role == "c_DE_2025-07"
assert r(N) == 1
scalar f308 = r(mean)
display "cust_DE_2025-07 = " %20.6f f308
* f309 = mwh_DE_2025-07; expected 1.2368002256634048
scalar f309 = f307/f308
display "mwh_DE_2025-07 = " %20.6f f309
* f310 = sales_DE_2025-08; expected 519237.89
quietly summarize value if role == "s_DE_2025-08"
assert r(N) == 1
scalar f310 = r(mean)
display "sales_DE_2025-08 = " %20.6f f310
* f311 = cust_DE_2025-08; expected 482479.0
quietly summarize value if role == "c_DE_2025-08"
assert r(N) == 1
scalar f311 = r(mean)
display "cust_DE_2025-08 = " %20.6f f311
* f312 = mwh_DE_2025-08; expected 1.0761875439138284
scalar f312 = f310/f311
display "mwh_DE_2025-08 = " %20.6f f312
* f313 = sales_DE_2025-09; expected 404150.5
quietly summarize value if role == "s_DE_2025-09"
assert r(N) == 1
scalar f313 = r(mean)
display "sales_DE_2025-09 = " %20.6f f313
* f314 = cust_DE_2025-09; expected 483371.0
quietly summarize value if role == "c_DE_2025-09"
assert r(N) == 1
scalar f314 = r(mean)
display "cust_DE_2025-09 = " %20.6f f314
* f315 = mwh_DE_2025-09; expected 0.8361082894919224
scalar f315 = f313/f314
display "mwh_DE_2025-09 = " %20.6f f315
* f316 = sales_DE_2025-10; expected 311423.96
quietly summarize value if role == "s_DE_2025-10"
assert r(N) == 1
scalar f316 = r(mean)
display "sales_DE_2025-10 = " %20.6f f316
* f317 = cust_DE_2025-10; expected 483756.0
quietly summarize value if role == "c_DE_2025-10"
assert r(N) == 1
scalar f317 = r(mean)
display "cust_DE_2025-10 = " %20.6f f317
* f318 = mwh_DE_2025-10; expected 0.6437624752974641
scalar f318 = f316/f317
display "mwh_DE_2025-10 = " %20.6f f318
* f319 = sales_DE_2025-11; expected 338647.66
quietly summarize value if role == "s_DE_2025-11"
assert r(N) == 1
scalar f319 = r(mean)
display "sales_DE_2025-11 = " %20.6f f319
* f320 = cust_DE_2025-11; expected 484210.0
quietly summarize value if role == "c_DE_2025-11"
assert r(N) == 1
scalar f320 = r(mean)
display "cust_DE_2025-11 = " %20.6f f320
* f321 = mwh_DE_2025-11; expected 0.6993817971541273
scalar f321 = f319/f320
display "mwh_DE_2025-11 = " %20.6f f321
* f322 = sales_DE_2025-12; expected 542134.61
quietly summarize value if role == "s_DE_2025-12"
assert r(N) == 1
scalar f322 = r(mean)
display "sales_DE_2025-12 = " %20.6f f322
* f323 = cust_DE_2025-12; expected 485122.0
quietly summarize value if role == "c_DE_2025-12"
assert r(N) == 1
scalar f323 = r(mean)
display "cust_DE_2025-12 = " %20.6f f323
* f324 = mwh_DE_2025-12; expected 1.1175222109077716
scalar f324 = f322/f323
display "mwh_DE_2025-12 = " %20.6f f324
* f325 = sales_FL_2025-01; expected 11156712.35
quietly summarize value if role == "s_FL_2025-01"
assert r(N) == 1
scalar f325 = r(mean)
display "sales_FL_2025-01 = " %20.6f f325
* f326 = cust_FL_2025-01; expected 10556895.0
quietly summarize value if role == "c_FL_2025-01"
assert r(N) == 1
scalar f326 = r(mean)
display "cust_FL_2025-01 = " %20.6f f326
* f327 = mwh_FL_2025-01; expected 1.0568175917255973
scalar f327 = f325/f326
display "mwh_FL_2025-01 = " %20.6f f327
* f328 = sales_FL_2025-02; expected 9937168.1
quietly summarize value if role == "s_FL_2025-02"
assert r(N) == 1
scalar f328 = r(mean)
display "sales_FL_2025-02 = " %20.6f f328
* f329 = cust_FL_2025-02; expected 10563843.0
quietly summarize value if role == "c_FL_2025-02"
assert r(N) == 1
scalar f329 = r(mean)
display "cust_FL_2025-02 = " %20.6f f329
* f330 = mwh_FL_2025-02; expected 0.9406773747016118
scalar f330 = f328/f329
display "mwh_FL_2025-02 = " %20.6f f330
* f331 = sales_FL_2025-03; expected 9267538.13
quietly summarize value if role == "s_FL_2025-03"
assert r(N) == 1
scalar f331 = r(mean)
display "sales_FL_2025-03 = " %20.6f f331
* f332 = cust_FL_2025-03; expected 10588012.0
quietly summarize value if role == "c_FL_2025-03"
assert r(N) == 1
scalar f332 = r(mean)
display "cust_FL_2025-03 = " %20.6f f332
* f333 = mwh_FL_2025-03; expected 0.8752859488636773
scalar f333 = f331/f332
display "mwh_FL_2025-03 = " %20.6f f333
* f334 = sales_FL_2025-04; expected 10179346.22
quietly summarize value if role == "s_FL_2025-04"
assert r(N) == 1
scalar f334 = r(mean)
display "sales_FL_2025-04 = " %20.6f f334
* f335 = cust_FL_2025-04; expected 10601314.0
quietly summarize value if role == "c_FL_2025-04"
assert r(N) == 1
scalar f335 = r(mean)
display "cust_FL_2025-04 = " %20.6f f335
* f336 = mwh_FL_2025-04; expected 0.9601966529809418
scalar f336 = f334/f335
display "mwh_FL_2025-04 = " %20.6f f336
* f337 = sales_FL_2025-05; expected 12391282.62
quietly summarize value if role == "s_FL_2025-05"
assert r(N) == 1
scalar f337 = r(mean)
display "sales_FL_2025-05 = " %20.6f f337
* f338 = cust_FL_2025-05; expected 10614614.0
quietly summarize value if role == "c_FL_2025-05"
assert r(N) == 1
scalar f338 = r(mean)
display "cust_FL_2025-05 = " %20.6f f338
* f339 = mwh_FL_2025-05; expected 1.1673794845483783
scalar f339 = f337/f338
display "mwh_FL_2025-05 = " %20.6f f339
* f340 = sales_FL_2025-06; expected 13970132.16
quietly summarize value if role == "s_FL_2025-06"
assert r(N) == 1
scalar f340 = r(mean)
display "sales_FL_2025-06 = " %20.6f f340
* f341 = cust_FL_2025-06; expected 10636339.0
quietly summarize value if role == "c_FL_2025-06"
assert r(N) == 1
scalar f341 = r(mean)
display "cust_FL_2025-06 = " %20.6f f341
* f342 = mwh_FL_2025-06; expected 1.3134342709460465
scalar f342 = f340/f341
display "mwh_FL_2025-06 = " %20.6f f342
* f343 = sales_FL_2025-07; expected 15228570.52
quietly summarize value if role == "s_FL_2025-07"
assert r(N) == 1
scalar f343 = r(mean)
display "sales_FL_2025-07 = " %20.6f f343
* f344 = cust_FL_2025-07; expected 10651975.0
quietly summarize value if role == "c_FL_2025-07"
assert r(N) == 1
scalar f344 = r(mean)
display "cust_FL_2025-07 = " %20.6f f344
* f345 = mwh_FL_2025-07; expected 1.4296476024399232
scalar f345 = f343/f344
display "mwh_FL_2025-07 = " %20.6f f345
* f346 = sales_FL_2025-08; expected 15488640.1
quietly summarize value if role == "s_FL_2025-08"
assert r(N) == 1
scalar f346 = r(mean)
display "sales_FL_2025-08 = " %20.6f f346
* f347 = cust_FL_2025-08; expected 10670887.0
quietly summarize value if role == "c_FL_2025-08"
assert r(N) == 1
scalar f347 = r(mean)
display "cust_FL_2025-08 = " %20.6f f347
* f348 = mwh_FL_2025-08; expected 1.4514857199781048
scalar f348 = f346/f347
display "mwh_FL_2025-08 = " %20.6f f348
* f349 = sales_FL_2025-09; expected 13210486.87
quietly summarize value if role == "s_FL_2025-09"
assert r(N) == 1
scalar f349 = r(mean)
display "sales_FL_2025-09 = " %20.6f f349
* f350 = cust_FL_2025-09; expected 10816568.0
quietly summarize value if role == "c_FL_2025-09"
assert r(N) == 1
scalar f350 = r(mean)
display "cust_FL_2025-09 = " %20.6f f350
* f351 = mwh_FL_2025-09; expected 1.2213196339171537
scalar f351 = f349/f350
display "mwh_FL_2025-09 = " %20.6f f351
* f352 = sales_FL_2025-10; expected 11748602.97
quietly summarize value if role == "s_FL_2025-10"
assert r(N) == 1
scalar f352 = r(mean)
display "sales_FL_2025-10 = " %20.6f f352
* f353 = cust_FL_2025-10; expected 10822597.0
quietly summarize value if role == "c_FL_2025-10"
assert r(N) == 1
scalar f353 = r(mean)
display "cust_FL_2025-10 = " %20.6f f353
* f354 = mwh_FL_2025-10; expected 1.085562270312754
scalar f354 = f352/f353
display "mwh_FL_2025-10 = " %20.6f f354
* f355 = sales_FL_2025-11; expected 9251213.2
quietly summarize value if role == "s_FL_2025-11"
assert r(N) == 1
scalar f355 = r(mean)
display "sales_FL_2025-11 = " %20.6f f355
* f356 = cust_FL_2025-11; expected 10822077.0
quietly summarize value if role == "c_FL_2025-11"
assert r(N) == 1
scalar f356 = r(mean)
display "cust_FL_2025-11 = " %20.6f f356
* f357 = mwh_FL_2025-11; expected 0.8548463663675651
scalar f357 = f355/f356
display "mwh_FL_2025-11 = " %20.6f f357
* f358 = sales_FL_2025-12; expected 9605945.75
quietly summarize value if role == "s_FL_2025-12"
assert r(N) == 1
scalar f358 = r(mean)
display "sales_FL_2025-12 = " %20.6f f358
* f359 = cust_FL_2025-12; expected 10850501.0
quietly summarize value if role == "c_FL_2025-12"
assert r(N) == 1
scalar f359 = r(mean)
display "cust_FL_2025-12 = " %20.6f f359
* f360 = mwh_FL_2025-12; expected 0.8852997433021756
scalar f360 = f358/f359
display "mwh_FL_2025-12 = " %20.6f f360
* f361 = sales_GA_2025-01; expected 6869548.51
quietly summarize value if role == "s_GA_2025-01"
assert r(N) == 1
scalar f361 = r(mean)
display "sales_GA_2025-01 = " %20.6f f361
* f362 = cust_GA_2025-01; expected 4834465.0
quietly summarize value if role == "c_GA_2025-01"
assert r(N) == 1
scalar f362 = r(mean)
display "cust_GA_2025-01 = " %20.6f f362
* f363 = mwh_GA_2025-01; expected 1.4209531995784435
scalar f363 = f361/f362
display "mwh_GA_2025-01 = " %20.6f f363
* f364 = sales_GA_2025-02; expected 4889555.73
quietly summarize value if role == "s_GA_2025-02"
assert r(N) == 1
scalar f364 = r(mean)
display "sales_GA_2025-02 = " %20.6f f364
* f365 = cust_GA_2025-02; expected 4828124.0
quietly summarize value if role == "c_GA_2025-02"
assert r(N) == 1
scalar f365 = r(mean)
display "cust_GA_2025-02 = " %20.6f f365
* f366 = mwh_GA_2025-02; expected 1.01272372664828
scalar f366 = f364/f365
display "mwh_GA_2025-02 = " %20.6f f366
* f367 = sales_GA_2025-03; expected 4190805.55
quietly summarize value if role == "s_GA_2025-03"
assert r(N) == 1
scalar f367 = r(mean)
display "sales_GA_2025-03 = " %20.6f f367
* f368 = cust_GA_2025-03; expected 4841057.0
quietly summarize value if role == "c_GA_2025-03"
assert r(N) == 1
scalar f368 = r(mean)
display "cust_GA_2025-03 = " %20.6f f368
* f369 = mwh_GA_2025-03; expected 0.8656798608237829
scalar f369 = f367/f368
display "mwh_GA_2025-03 = " %20.6f f369
* f370 = sales_GA_2025-04; expected 3948604.1
quietly summarize value if role == "s_GA_2025-04"
assert r(N) == 1
scalar f370 = r(mean)
display "sales_GA_2025-04 = " %20.6f f370
* f371 = cust_GA_2025-04; expected 4848121.0
quietly summarize value if role == "c_GA_2025-04"
assert r(N) == 1
scalar f371 = r(mean)
display "cust_GA_2025-04 = " %20.6f f371
* f372 = mwh_GA_2025-04; expected 0.8144607158113422
scalar f372 = f370/f371
display "mwh_GA_2025-04 = " %20.6f f372
* f373 = sales_GA_2025-05; expected 4561492.37
quietly summarize value if role == "s_GA_2025-05"
assert r(N) == 1
scalar f373 = r(mean)
display "sales_GA_2025-05 = " %20.6f f373
* f374 = cust_GA_2025-05; expected 4854692.0
quietly summarize value if role == "c_GA_2025-05"
assert r(N) == 1
scalar f374 = r(mean)
display "cust_GA_2025-05 = " %20.6f f374
* f375 = mwh_GA_2025-05; expected 0.9396048956349857
scalar f375 = f373/f374
display "mwh_GA_2025-05 = " %20.6f f375
* f376 = sales_GA_2025-06; expected 5951360.76
quietly summarize value if role == "s_GA_2025-06"
assert r(N) == 1
scalar f376 = r(mean)
display "sales_GA_2025-06 = " %20.6f f376
* f377 = cust_GA_2025-06; expected 4867195.0
quietly summarize value if role == "c_GA_2025-06"
assert r(N) == 1
scalar f377 = r(mean)
display "cust_GA_2025-06 = " %20.6f f377
* f378 = mwh_GA_2025-06; expected 1.22274960423817
scalar f378 = f376/f377
display "mwh_GA_2025-06 = " %20.6f f378
* f379 = sales_GA_2025-07; expected 7251328.97
quietly summarize value if role == "s_GA_2025-07"
assert r(N) == 1
scalar f379 = r(mean)
display "sales_GA_2025-07 = " %20.6f f379
* f380 = cust_GA_2025-07; expected 4875007.0
quietly summarize value if role == "c_GA_2025-07"
assert r(N) == 1
scalar f380 = r(mean)
display "cust_GA_2025-07 = " %20.6f f380
* f381 = mwh_GA_2025-07; expected 1.4874499605846718
scalar f381 = f379/f380
display "mwh_GA_2025-07 = " %20.6f f381
* f382 = sales_GA_2025-08; expected 6206013.74
quietly summarize value if role == "s_GA_2025-08"
assert r(N) == 1
scalar f382 = r(mean)
display "sales_GA_2025-08 = " %20.6f f382
* f383 = cust_GA_2025-08; expected 4898606.0
quietly summarize value if role == "c_GA_2025-08"
assert r(N) == 1
scalar f383 = r(mean)
display "cust_GA_2025-08 = " %20.6f f383
* f384 = mwh_GA_2025-08; expected 1.2668938346950134
scalar f384 = f382/f383
display "mwh_GA_2025-08 = " %20.6f f384
* f385 = sales_GA_2025-09; expected 5327621.75
quietly summarize value if role == "s_GA_2025-09"
assert r(N) == 1
scalar f385 = r(mean)
display "sales_GA_2025-09 = " %20.6f f385
* f386 = cust_GA_2025-09; expected 4893549.0
quietly summarize value if role == "c_GA_2025-09"
assert r(N) == 1
scalar f386 = r(mean)
display "cust_GA_2025-09 = " %20.6f f386
* f387 = mwh_GA_2025-09; expected 1.0887030557985626
scalar f387 = f385/f386
display "mwh_GA_2025-09 = " %20.6f f387
* f388 = sales_GA_2025-10; expected 4234042.94
quietly summarize value if role == "s_GA_2025-10"
assert r(N) == 1
scalar f388 = r(mean)
display "sales_GA_2025-10 = " %20.6f f388
* f389 = cust_GA_2025-10; expected 4899248.0
quietly summarize value if role == "c_GA_2025-10"
assert r(N) == 1
scalar f389 = r(mean)
display "cust_GA_2025-10 = " %20.6f f389
* f390 = mwh_GA_2025-10; expected 0.864223027697312
scalar f390 = f388/f389
display "mwh_GA_2025-10 = " %20.6f f390
* f391 = sales_GA_2025-11; expected 4145598.24
quietly summarize value if role == "s_GA_2025-11"
assert r(N) == 1
scalar f391 = r(mean)
display "sales_GA_2025-11 = " %20.6f f391
* f392 = cust_GA_2025-11; expected 4897871.0
quietly summarize value if role == "c_GA_2025-11"
assert r(N) == 1
scalar f392 = r(mean)
display "cust_GA_2025-11 = " %20.6f f392
* f393 = mwh_GA_2025-11; expected 0.8464082128745327
scalar f393 = f391/f392
display "mwh_GA_2025-11 = " %20.6f f393
* f394 = sales_GA_2025-12; expected 5341730.33
quietly summarize value if role == "s_GA_2025-12"
assert r(N) == 1
scalar f394 = r(mean)
display "sales_GA_2025-12 = " %20.6f f394
* f395 = cust_GA_2025-12; expected 4904772.0
quietly summarize value if role == "c_GA_2025-12"
assert r(N) == 1
scalar f395 = r(mean)
display "cust_GA_2025-12 = " %20.6f f395
* f396 = mwh_GA_2025-12; expected 1.0890884081869656
scalar f396 = f394/f395
display "mwh_GA_2025-12 = " %20.6f f396
* f397 = sales_HI_2025-01; expected 240819.62
quietly summarize value if role == "s_HI_2025-01"
assert r(N) == 1
scalar f397 = r(mean)
display "sales_HI_2025-01 = " %20.6f f397
* f398 = cust_HI_2025-01; expected 447479.0
quietly summarize value if role == "c_HI_2025-01"
assert r(N) == 1
scalar f398 = r(mean)
display "cust_HI_2025-01 = " %20.6f f398
* f399 = mwh_HI_2025-01; expected 0.5381696571235745
scalar f399 = f397/f398
display "mwh_HI_2025-01 = " %20.6f f399
* f400 = sales_HI_2025-02; expected 191071.14
quietly summarize value if role == "s_HI_2025-02"
assert r(N) == 1
scalar f400 = r(mean)
display "sales_HI_2025-02 = " %20.6f f400
* f401 = cust_HI_2025-02; expected 447493.0
quietly summarize value if role == "c_HI_2025-02"
assert r(N) == 1
scalar f401 = r(mean)
display "cust_HI_2025-02 = " %20.6f f401
* f402 = mwh_HI_2025-02; expected 0.426981293562134
scalar f402 = f400/f401
display "mwh_HI_2025-02 = " %20.6f f402
* f403 = sales_HI_2025-03; expected 215061.27
quietly summarize value if role == "s_HI_2025-03"
assert r(N) == 1
scalar f403 = r(mean)
display "sales_HI_2025-03 = " %20.6f f403
* f404 = cust_HI_2025-03; expected 447751.0
quietly summarize value if role == "c_HI_2025-03"
assert r(N) == 1
scalar f404 = r(mean)
display "cust_HI_2025-03 = " %20.6f f404
* f405 = mwh_HI_2025-03; expected 0.4803144381587087
scalar f405 = f403/f404
display "mwh_HI_2025-03 = " %20.6f f405
* f406 = sales_HI_2025-04; expected 210052.56
quietly summarize value if role == "s_HI_2025-04"
assert r(N) == 1
scalar f406 = r(mean)
display "sales_HI_2025-04 = " %20.6f f406
* f407 = cust_HI_2025-04; expected 447976.0
quietly summarize value if role == "c_HI_2025-04"
assert r(N) == 1
scalar f407 = r(mean)
display "cust_HI_2025-04 = " %20.6f f407
* f408 = mwh_HI_2025-04; expected 0.4688924406664643
scalar f408 = f406/f407
display "mwh_HI_2025-04 = " %20.6f f408
* f409 = sales_HI_2025-05; expected 223300.12
quietly summarize value if role == "s_HI_2025-05"
assert r(N) == 1
scalar f409 = r(mean)
display "sales_HI_2025-05 = " %20.6f f409
* f410 = cust_HI_2025-05; expected 448182.0
quietly summarize value if role == "c_HI_2025-05"
assert r(N) == 1
scalar f410 = r(mean)
display "cust_HI_2025-05 = " %20.6f f410
* f411 = mwh_HI_2025-05; expected 0.4982353597422476
scalar f411 = f409/f410
display "mwh_HI_2025-05 = " %20.6f f411
* f412 = sales_HI_2025-06; expected 217780.27
quietly summarize value if role == "s_HI_2025-06"
assert r(N) == 1
scalar f412 = r(mean)
display "sales_HI_2025-06 = " %20.6f f412
* f413 = cust_HI_2025-06; expected 448279.0
quietly summarize value if role == "c_HI_2025-06"
assert r(N) == 1
scalar f413 = r(mean)
display "cust_HI_2025-06 = " %20.6f f413
* f414 = mwh_HI_2025-06; expected 0.4858141246857426
scalar f414 = f412/f413
display "mwh_HI_2025-06 = " %20.6f f414
* f415 = sales_HI_2025-07; expected 244443.94
quietly summarize value if role == "s_HI_2025-07"
assert r(N) == 1
scalar f415 = r(mean)
display "sales_HI_2025-07 = " %20.6f f415
* f416 = cust_HI_2025-07; expected 448503.0
quietly summarize value if role == "c_HI_2025-07"
assert r(N) == 1
scalar f416 = r(mean)
display "cust_HI_2025-07 = " %20.6f f416
* f417 = mwh_HI_2025-07; expected 0.5450218616151954
scalar f417 = f415/f416
display "mwh_HI_2025-07 = " %20.6f f417
* f418 = sales_HI_2025-08; expected 260185.94
quietly summarize value if role == "s_HI_2025-08"
assert r(N) == 1
scalar f418 = r(mean)
display "sales_HI_2025-08 = " %20.6f f418
* f419 = cust_HI_2025-08; expected 448627.0
quietly summarize value if role == "c_HI_2025-08"
assert r(N) == 1
scalar f419 = r(mean)
display "cust_HI_2025-08 = " %20.6f f419
* f420 = mwh_HI_2025-08; expected 0.5799605017085463
scalar f420 = f418/f419
display "mwh_HI_2025-08 = " %20.6f f420
* f421 = sales_HI_2025-09; expected 244996.81
quietly summarize value if role == "s_HI_2025-09"
assert r(N) == 1
scalar f421 = r(mean)
display "sales_HI_2025-09 = " %20.6f f421
* f422 = cust_HI_2025-09; expected 450380.0
quietly summarize value if role == "c_HI_2025-09"
assert r(N) == 1
scalar f422 = r(mean)
display "cust_HI_2025-09 = " %20.6f f422
* f423 = mwh_HI_2025-09; expected 0.5439779963586305
scalar f423 = f421/f422
display "mwh_HI_2025-09 = " %20.6f f423
* f424 = sales_HI_2025-10; expected 249570.51
quietly summarize value if role == "s_HI_2025-10"
assert r(N) == 1
scalar f424 = r(mean)
display "sales_HI_2025-10 = " %20.6f f424
* f425 = cust_HI_2025-10; expected 450481.0
quietly summarize value if role == "c_HI_2025-10"
assert r(N) == 1
scalar f425 = r(mean)
display "cust_HI_2025-10 = " %20.6f f425
* f426 = mwh_HI_2025-10; expected 0.5540089593123795
scalar f426 = f424/f425
display "mwh_HI_2025-10 = " %20.6f f426
* f427 = sales_HI_2025-11; expected 234395.05
quietly summarize value if role == "s_HI_2025-11"
assert r(N) == 1
scalar f427 = r(mean)
display "sales_HI_2025-11 = " %20.6f f427
* f428 = cust_HI_2025-11; expected 450623.0
quietly summarize value if role == "c_HI_2025-11"
assert r(N) == 1
scalar f428 = r(mean)
display "cust_HI_2025-11 = " %20.6f f428
* f429 = mwh_HI_2025-11; expected 0.5201577593686962
scalar f429 = f427/f428
display "mwh_HI_2025-11 = " %20.6f f429
* f430 = sales_HI_2025-12; expected 240403.77
quietly summarize value if role == "s_HI_2025-12"
assert r(N) == 1
scalar f430 = r(mean)
display "sales_HI_2025-12 = " %20.6f f430
* f431 = cust_HI_2025-12; expected 450653.0
quietly summarize value if role == "c_HI_2025-12"
assert r(N) == 1
scalar f431 = r(mean)
display "cust_HI_2025-12 = " %20.6f f431
* f432 = mwh_HI_2025-12; expected 0.5334564953522999
scalar f432 = f430/f431
display "mwh_HI_2025-12 = " %20.6f f432
* f433 = sales_IA_2025-01; expected 1613310.45
quietly summarize value if role == "s_IA_2025-01"
assert r(N) == 1
scalar f433 = r(mean)
display "sales_IA_2025-01 = " %20.6f f433
* f434 = cust_IA_2025-01; expected 1457567.0
quietly summarize value if role == "c_IA_2025-01"
assert r(N) == 1
scalar f434 = r(mean)
display "cust_IA_2025-01 = " %20.6f f434
* f435 = mwh_IA_2025-01; expected 1.1068516575910403
scalar f435 = f433/f434
display "mwh_IA_2025-01 = " %20.6f f435
* f436 = sales_IA_2025-02; expected 1435384.59
quietly summarize value if role == "s_IA_2025-02"
assert r(N) == 1
scalar f436 = r(mean)
display "sales_IA_2025-02 = " %20.6f f436
* f437 = cust_IA_2025-02; expected 1458294.0
quietly summarize value if role == "c_IA_2025-02"
assert r(N) == 1
scalar f437 = r(mean)
display "cust_IA_2025-02 = " %20.6f f437
* f438 = mwh_IA_2025-02; expected 0.9842902665717613
scalar f438 = f436/f437
display "mwh_IA_2025-02 = " %20.6f f438
* f439 = sales_IA_2025-03; expected 1216162.8
quietly summarize value if role == "s_IA_2025-03"
assert r(N) == 1
scalar f439 = r(mean)
display "sales_IA_2025-03 = " %20.6f f439
* f440 = cust_IA_2025-03; expected 1458887.0
quietly summarize value if role == "c_IA_2025-03"
assert r(N) == 1
scalar f440 = r(mean)
display "cust_IA_2025-03 = " %20.6f f440
* f441 = mwh_IA_2025-03; expected 0.8336237145166144
scalar f441 = f439/f440
display "mwh_IA_2025-03 = " %20.6f f441
* f442 = sales_IA_2025-04; expected 946395.7
quietly summarize value if role == "s_IA_2025-04"
assert r(N) == 1
scalar f442 = r(mean)
display "sales_IA_2025-04 = " %20.6f f442
* f443 = cust_IA_2025-04; expected 1458678.0
quietly summarize value if role == "c_IA_2025-04"
assert r(N) == 1
scalar f443 = r(mean)
display "cust_IA_2025-04 = " %20.6f f443
* f444 = mwh_IA_2025-04; expected 0.6488037113057166
scalar f444 = f442/f443
display "mwh_IA_2025-04 = " %20.6f f444
* f445 = sales_IA_2025-05; expected 942145.34
quietly summarize value if role == "s_IA_2025-05"
assert r(N) == 1
scalar f445 = r(mean)
display "sales_IA_2025-05 = " %20.6f f445
* f446 = cust_IA_2025-05; expected 1458708.0
quietly summarize value if role == "c_IA_2025-05"
assert r(N) == 1
scalar f446 = r(mean)
display "cust_IA_2025-05 = " %20.6f f446
* f447 = mwh_IA_2025-05; expected 0.6458765839359214
scalar f447 = f445/f446
display "mwh_IA_2025-05 = " %20.6f f447
* f448 = sales_IA_2025-06; expected 1265155.8
quietly summarize value if role == "s_IA_2025-06"
assert r(N) == 1
scalar f448 = r(mean)
display "sales_IA_2025-06 = " %20.6f f448
* f449 = cust_IA_2025-06; expected 1458788.0
quietly summarize value if role == "c_IA_2025-06"
assert r(N) == 1
scalar f449 = r(mean)
display "cust_IA_2025-06 = " %20.6f f449
* f450 = mwh_IA_2025-06; expected 0.8672650172609043
scalar f450 = f448/f449
display "mwh_IA_2025-06 = " %20.6f f450
* f451 = sales_IA_2025-07; expected 1663554.48
quietly summarize value if role == "s_IA_2025-07"
assert r(N) == 1
scalar f451 = r(mean)
display "sales_IA_2025-07 = " %20.6f f451
* f452 = cust_IA_2025-07; expected 1461329.0
quietly summarize value if role == "c_IA_2025-07"
assert r(N) == 1
scalar f452 = r(mean)
display "cust_IA_2025-07 = " %20.6f f452
* f453 = mwh_IA_2025-07; expected 1.1383846348084516
scalar f453 = f451/f452
display "mwh_IA_2025-07 = " %20.6f f453
* f454 = sales_IA_2025-08; expected 1429506.39
quietly summarize value if role == "s_IA_2025-08"
assert r(N) == 1
scalar f454 = r(mean)
display "sales_IA_2025-08 = " %20.6f f454
* f455 = cust_IA_2025-08; expected 1446393.0
quietly summarize value if role == "c_IA_2025-08"
assert r(N) == 1
scalar f455 = r(mean)
display "cust_IA_2025-08 = " %20.6f f455
* f456 = mwh_IA_2025-08; expected 0.9883250195486288
scalar f456 = f454/f455
display "mwh_IA_2025-08 = " %20.6f f456
* f457 = sales_IA_2025-09; expected 1114947.64
quietly summarize value if role == "s_IA_2025-09"
assert r(N) == 1
scalar f457 = r(mean)
display "sales_IA_2025-09 = " %20.6f f457
* f458 = cust_IA_2025-09; expected 1464470.0
quietly summarize value if role == "c_IA_2025-09"
assert r(N) == 1
scalar f458 = r(mean)
display "cust_IA_2025-09 = " %20.6f f458
* f459 = mwh_IA_2025-09; expected 0.7613318401879178
scalar f459 = f457/f458
display "mwh_IA_2025-09 = " %20.6f f459
* f460 = sales_IA_2025-10; expected 1037381.58
quietly summarize value if role == "s_IA_2025-10"
assert r(N) == 1
scalar f460 = r(mean)
display "sales_IA_2025-10 = " %20.6f f460
* f461 = cust_IA_2025-10; expected 1467987.0
quietly summarize value if role == "c_IA_2025-10"
assert r(N) == 1
scalar f461 = r(mean)
display "cust_IA_2025-10 = " %20.6f f461
* f462 = mwh_IA_2025-10; expected 0.7066694596069311
scalar f462 = f460/f461
display "mwh_IA_2025-10 = " %20.6f f462
* f463 = sales_IA_2025-11; expected 983329.16
quietly summarize value if role == "s_IA_2025-11"
assert r(N) == 1
scalar f463 = r(mean)
display "sales_IA_2025-11 = " %20.6f f463
* f464 = cust_IA_2025-11; expected 1465168.0
quietly summarize value if role == "c_IA_2025-11"
assert r(N) == 1
scalar f464 = r(mean)
display "cust_IA_2025-11 = " %20.6f f464
* f465 = mwh_IA_2025-11; expected 0.6711374804800542
scalar f465 = f463/f464
display "mwh_IA_2025-11 = " %20.6f f465
* f466 = sales_IA_2025-12; expected 1442055.07
quietly summarize value if role == "s_IA_2025-12"
assert r(N) == 1
scalar f466 = r(mean)
display "sales_IA_2025-12 = " %20.6f f466
* f467 = cust_IA_2025-12; expected 1470777.0
quietly summarize value if role == "c_IA_2025-12"
assert r(N) == 1
scalar f467 = r(mean)
display "cust_IA_2025-12 = " %20.6f f467
* f468 = mwh_IA_2025-12; expected 0.98047159426616
scalar f468 = f466/f467
display "mwh_IA_2025-12 = " %20.6f f468
* f469 = sales_ID_2025-01; expected 1121821.24
quietly summarize value if role == "s_ID_2025-01"
assert r(N) == 1
scalar f469 = r(mean)
display "sales_ID_2025-01 = " %20.6f f469
* f470 = cust_ID_2025-01; expected 879115.0
quietly summarize value if role == "c_ID_2025-01"
assert r(N) == 1
scalar f470 = r(mean)
display "cust_ID_2025-01 = " %20.6f f470
* f471 = mwh_ID_2025-01; expected 1.2760801942862994
scalar f471 = f469/f470
display "mwh_ID_2025-01 = " %20.6f f471
* f472 = sales_ID_2025-02; expected 994791.1
quietly summarize value if role == "s_ID_2025-02"
assert r(N) == 1
scalar f472 = r(mean)
display "sales_ID_2025-02 = " %20.6f f472
* f473 = cust_ID_2025-02; expected 880424.0
quietly summarize value if role == "c_ID_2025-02"
assert r(N) == 1
scalar f473 = r(mean)
display "cust_ID_2025-02 = " %20.6f f473
* f474 = mwh_ID_2025-02; expected 1.1299000254422868
scalar f474 = f472/f473
display "mwh_ID_2025-02 = " %20.6f f474
* f475 = sales_ID_2025-03; expected 828565.25
quietly summarize value if role == "s_ID_2025-03"
assert r(N) == 1
scalar f475 = r(mean)
display "sales_ID_2025-03 = " %20.6f f475
* f476 = cust_ID_2025-03; expected 882078.0
quietly summarize value if role == "c_ID_2025-03"
assert r(N) == 1
scalar f476 = r(mean)
display "cust_ID_2025-03 = " %20.6f f476
* f477 = mwh_ID_2025-03; expected 0.9393333129269748
scalar f477 = f475/f476
display "mwh_ID_2025-03 = " %20.6f f477
* f478 = sales_ID_2025-04; expected 675151.36
quietly summarize value if role == "s_ID_2025-04"
assert r(N) == 1
scalar f478 = r(mean)
display "sales_ID_2025-04 = " %20.6f f478
* f479 = cust_ID_2025-04; expected 883375.0
quietly summarize value if role == "c_ID_2025-04"
assert r(N) == 1
scalar f479 = r(mean)
display "cust_ID_2025-04 = " %20.6f f479
* f480 = mwh_ID_2025-04; expected 0.7642862431017404
scalar f480 = f478/f479
display "mwh_ID_2025-04 = " %20.6f f480
* f481 = sales_ID_2025-05; expected 659641.79
quietly summarize value if role == "s_ID_2025-05"
assert r(N) == 1
scalar f481 = r(mean)
display "sales_ID_2025-05 = " %20.6f f481
* f482 = cust_ID_2025-05; expected 884603.0
quietly summarize value if role == "c_ID_2025-05"
assert r(N) == 1
scalar f482 = r(mean)
display "cust_ID_2025-05 = " %20.6f f482
* f483 = mwh_ID_2025-05; expected 0.7456924631727453
scalar f483 = f481/f482
display "mwh_ID_2025-05 = " %20.6f f483
* f484 = sales_ID_2025-06; expected 751701.43
quietly summarize value if role == "s_ID_2025-06"
assert r(N) == 1
scalar f484 = r(mean)
display "sales_ID_2025-06 = " %20.6f f484
* f485 = cust_ID_2025-06; expected 886158.0
quietly summarize value if role == "c_ID_2025-06"
assert r(N) == 1
scalar f485 = r(mean)
display "cust_ID_2025-06 = " %20.6f f485
* f486 = mwh_ID_2025-06; expected 0.8482702068931275
scalar f486 = f484/f485
display "mwh_ID_2025-06 = " %20.6f f486
* f487 = sales_ID_2025-07; expected 939873.97
quietly summarize value if role == "s_ID_2025-07"
assert r(N) == 1
scalar f487 = r(mean)
display "sales_ID_2025-07 = " %20.6f f487
* f488 = cust_ID_2025-07; expected 887929.0
quietly summarize value if role == "c_ID_2025-07"
assert r(N) == 1
scalar f488 = r(mean)
display "cust_ID_2025-07 = " %20.6f f488
* f489 = mwh_ID_2025-07; expected 1.05850126530387
scalar f489 = f487/f488
display "mwh_ID_2025-07 = " %20.6f f489
* f490 = sales_ID_2025-08; expected 882892.86
quietly summarize value if role == "s_ID_2025-08"
assert r(N) == 1
scalar f490 = r(mean)
display "sales_ID_2025-08 = " %20.6f f490
* f491 = cust_ID_2025-08; expected 890005.0
quietly summarize value if role == "c_ID_2025-08"
assert r(N) == 1
scalar f491 = r(mean)
display "cust_ID_2025-08 = " %20.6f f491
* f492 = mwh_ID_2025-08; expected 0.9920088763546272
scalar f492 = f490/f491
display "mwh_ID_2025-08 = " %20.6f f492
* f493 = sales_ID_2025-09; expected 701667.19
quietly summarize value if role == "s_ID_2025-09"
assert r(N) == 1
scalar f493 = r(mean)
display "sales_ID_2025-09 = " %20.6f f493
* f494 = cust_ID_2025-09; expected 891917.0
quietly summarize value if role == "c_ID_2025-09"
assert r(N) == 1
scalar f494 = r(mean)
display "cust_ID_2025-09 = " %20.6f f494
* f495 = mwh_ID_2025-09; expected 0.7866956118114129
scalar f495 = f493/f494
display "mwh_ID_2025-09 = " %20.6f f495
* f496 = sales_ID_2025-10; expected 658989.2
quietly summarize value if role == "s_ID_2025-10"
assert r(N) == 1
scalar f496 = r(mean)
display "sales_ID_2025-10 = " %20.6f f496
* f497 = cust_ID_2025-10; expected 894279.0
quietly summarize value if role == "c_ID_2025-10"
assert r(N) == 1
scalar f497 = r(mean)
display "cust_ID_2025-10 = " %20.6f f497
* f498 = mwh_ID_2025-10; expected 0.7368944143829833
scalar f498 = f496/f497
display "mwh_ID_2025-10 = " %20.6f f498
* f499 = sales_ID_2025-11; expected 769382.32
quietly summarize value if role == "s_ID_2025-11"
assert r(N) == 1
scalar f499 = r(mean)
display "sales_ID_2025-11 = " %20.6f f499
* f500 = cust_ID_2025-11; expected 895130.0
quietly summarize value if role == "c_ID_2025-11"
assert r(N) == 1
scalar f500 = r(mean)
display "cust_ID_2025-11 = " %20.6f f500
* f501 = mwh_ID_2025-11; expected 0.8595202037692848
scalar f501 = f499/f500
display "mwh_ID_2025-11 = " %20.6f f501
* f502 = sales_ID_2025-12; expected 951738.3
quietly summarize value if role == "s_ID_2025-12"
assert r(N) == 1
scalar f502 = r(mean)
display "sales_ID_2025-12 = " %20.6f f502
* f503 = cust_ID_2025-12; expected 897923.0
quietly summarize value if role == "c_ID_2025-12"
assert r(N) == 1
scalar f503 = r(mean)
display "cust_ID_2025-12 = " %20.6f f503
* f504 = mwh_ID_2025-12; expected 1.0599330900311053
scalar f504 = f502/f503
display "mwh_ID_2025-12 = " %20.6f f504
* f505 = sales_IL_2025-01; expected 4457641.18
quietly summarize value if role == "s_IL_2025-01"
assert r(N) == 1
scalar f505 = r(mean)
display "sales_IL_2025-01 = " %20.6f f505
* f506 = cust_IL_2025-01; expected 5393917.0
quietly summarize value if role == "c_IL_2025-01"
assert r(N) == 1
scalar f506 = r(mean)
display "cust_IL_2025-01 = " %20.6f f506
* f507 = mwh_IL_2025-01; expected 0.826420054294495
scalar f507 = f505/f506
display "mwh_IL_2025-01 = " %20.6f f507
* f508 = sales_IL_2025-02; expected 3755806.39
quietly summarize value if role == "s_IL_2025-02"
assert r(N) == 1
scalar f508 = r(mean)
display "sales_IL_2025-02 = " %20.6f f508
* f509 = cust_IL_2025-02; expected 5405160.0
quietly summarize value if role == "c_IL_2025-02"
assert r(N) == 1
scalar f509 = r(mean)
display "cust_IL_2025-02 = " %20.6f f509
* f510 = mwh_IL_2025-02; expected 0.6948557286000785
scalar f510 = f508/f509
display "mwh_IL_2025-02 = " %20.6f f510
* f511 = sales_IL_2025-03; expected 3333719.76
quietly summarize value if role == "s_IL_2025-03"
assert r(N) == 1
scalar f511 = r(mean)
display "sales_IL_2025-03 = " %20.6f f511
* f512 = cust_IL_2025-03; expected 5401374.0
quietly summarize value if role == "c_IL_2025-03"
assert r(N) == 1
scalar f512 = r(mean)
display "cust_IL_2025-03 = " %20.6f f512
* f513 = mwh_IL_2025-03; expected 0.6171984683897097
scalar f513 = f511/f512
display "mwh_IL_2025-03 = " %20.6f f513
* f514 = sales_IL_2025-04; expected 2819967.09
quietly summarize value if role == "s_IL_2025-04"
assert r(N) == 1
scalar f514 = r(mean)
display "sales_IL_2025-04 = " %20.6f f514
* f515 = cust_IL_2025-04; expected 5405770.0
quietly summarize value if role == "c_IL_2025-04"
assert r(N) == 1
scalar f515 = r(mean)
display "cust_IL_2025-04 = " %20.6f f515
* f516 = mwh_IL_2025-04; expected 0.5216587257689469
scalar f516 = f514/f515
display "mwh_IL_2025-04 = " %20.6f f516
* f517 = sales_IL_2025-05; expected 2895362.81
quietly summarize value if role == "s_IL_2025-05"
assert r(N) == 1
scalar f517 = r(mean)
display "sales_IL_2025-05 = " %20.6f f517
* f518 = cust_IL_2025-05; expected 5394083.0
quietly summarize value if role == "c_IL_2025-05"
assert r(N) == 1
scalar f518 = r(mean)
display "cust_IL_2025-05 = " %20.6f f518
* f519 = mwh_IL_2025-05; expected 0.5367664550211778
scalar f519 = f517/f518
display "mwh_IL_2025-05 = " %20.6f f519
* f520 = sales_IL_2025-06; expected 4772115.43
quietly summarize value if role == "s_IL_2025-06"
assert r(N) == 1
scalar f520 = r(mean)
display "sales_IL_2025-06 = " %20.6f f520
* f521 = cust_IL_2025-06; expected 5436227.0
quietly summarize value if role == "c_IL_2025-06"
assert r(N) == 1
scalar f521 = r(mean)
display "cust_IL_2025-06 = " %20.6f f521
* f522 = mwh_IL_2025-06; expected 0.8778359384183184
scalar f522 = f520/f521
display "mwh_IL_2025-06 = " %20.6f f522
* f523 = sales_IL_2025-07; expected 5770076.2
quietly summarize value if role == "s_IL_2025-07"
assert r(N) == 1
scalar f523 = r(mean)
display "sales_IL_2025-07 = " %20.6f f523
* f524 = cust_IL_2025-07; expected 5425268.0
quietly summarize value if role == "c_IL_2025-07"
assert r(N) == 1
scalar f524 = r(mean)
display "cust_IL_2025-07 = " %20.6f f524
* f525 = mwh_IL_2025-07; expected 1.0635559754836075
scalar f525 = f523/f524
display "mwh_IL_2025-07 = " %20.6f f525
* f526 = sales_IL_2025-08; expected 4863950.24
quietly summarize value if role == "s_IL_2025-08"
assert r(N) == 1
scalar f526 = r(mean)
display "sales_IL_2025-08 = " %20.6f f526
* f527 = cust_IL_2025-08; expected 5416538.0
quietly summarize value if role == "c_IL_2025-08"
assert r(N) == 1
scalar f527 = r(mean)
display "cust_IL_2025-08 = " %20.6f f527
* f528 = mwh_IL_2025-08; expected 0.8979813748191188
scalar f528 = f526/f527
display "mwh_IL_2025-08 = " %20.6f f528
* f529 = sales_IL_2025-09; expected 3561293.47
quietly summarize value if role == "s_IL_2025-09"
assert r(N) == 1
scalar f529 = r(mean)
display "sales_IL_2025-09 = " %20.6f f529
* f530 = cust_IL_2025-09; expected 5454020.0
quietly summarize value if role == "c_IL_2025-09"
assert r(N) == 1
scalar f530 = r(mean)
display "cust_IL_2025-09 = " %20.6f f530
* f531 = mwh_IL_2025-09; expected 0.6529667052926099
scalar f531 = f529/f530
display "mwh_IL_2025-09 = " %20.6f f531
* f532 = sales_IL_2025-10; expected 3109087.38
quietly summarize value if role == "s_IL_2025-10"
assert r(N) == 1
scalar f532 = r(mean)
display "sales_IL_2025-10 = " %20.6f f532
* f533 = cust_IL_2025-10; expected 5432126.0
quietly summarize value if role == "c_IL_2025-10"
assert r(N) == 1
scalar f533 = r(mean)
display "cust_IL_2025-10 = " %20.6f f533
* f534 = mwh_IL_2025-10; expected 0.5723518526632114
scalar f534 = f532/f533
display "mwh_IL_2025-10 = " %20.6f f534
* f535 = sales_IL_2025-11; expected 3120834.94
quietly summarize value if role == "s_IL_2025-11"
assert r(N) == 1
scalar f535 = r(mean)
display "sales_IL_2025-11 = " %20.6f f535
* f536 = cust_IL_2025-11; expected 5456327.0
quietly summarize value if role == "c_IL_2025-11"
assert r(N) == 1
scalar f536 = r(mean)
display "cust_IL_2025-11 = " %20.6f f536
* f537 = mwh_IL_2025-11; expected 0.5719662586204969
scalar f537 = f535/f536
display "mwh_IL_2025-11 = " %20.6f f537
* f538 = sales_IL_2025-12; expected 4165751.11
quietly summarize value if role == "s_IL_2025-12"
assert r(N) == 1
scalar f538 = r(mean)
display "sales_IL_2025-12 = " %20.6f f538
* f539 = cust_IL_2025-12; expected 5457379.0
quietly summarize value if role == "c_IL_2025-12"
assert r(N) == 1
scalar f539 = r(mean)
display "cust_IL_2025-12 = " %20.6f f539
* f540 = mwh_IL_2025-12; expected 0.7633245024763718
scalar f540 = f538/f539
display "mwh_IL_2025-12 = " %20.6f f540
* f541 = sales_IN_2025-01; expected 3811142.31
quietly summarize value if role == "s_IN_2025-01"
assert r(N) == 1
scalar f541 = r(mean)
display "sales_IN_2025-01 = " %20.6f f541
* f542 = cust_IN_2025-01; expected 3070322.0
quietly summarize value if role == "c_IN_2025-01"
assert r(N) == 1
scalar f542 = r(mean)
display "cust_IN_2025-01 = " %20.6f f542
* f543 = mwh_IN_2025-01; expected 1.2412842398940567
scalar f543 = f541/f542
display "mwh_IN_2025-01 = " %20.6f f543
* f544 = sales_IN_2025-02; expected 3262838.82
quietly summarize value if role == "s_IN_2025-02"
assert r(N) == 1
scalar f544 = r(mean)
display "sales_IN_2025-02 = " %20.6f f544
* f545 = cust_IN_2025-02; expected 3072457.0
quietly summarize value if role == "c_IN_2025-02"
assert r(N) == 1
scalar f545 = r(mean)
display "cust_IN_2025-02 = " %20.6f f545
* f546 = mwh_IN_2025-02; expected 1.0619640307415206
scalar f546 = f544/f545
display "mwh_IN_2025-02 = " %20.6f f546
* f547 = sales_IN_2025-03; expected 2551675.99
quietly summarize value if role == "s_IN_2025-03"
assert r(N) == 1
scalar f547 = r(mean)
display "sales_IN_2025-03 = " %20.6f f547
* f548 = cust_IN_2025-03; expected 3075900.0
quietly summarize value if role == "c_IN_2025-03"
assert r(N) == 1
scalar f548 = r(mean)
display "cust_IN_2025-03 = " %20.6f f548
* f549 = mwh_IN_2025-03; expected 0.8295705289508762
scalar f549 = f547/f548
display "mwh_IN_2025-03 = " %20.6f f549
* f550 = sales_IN_2025-04; expected 2123271.95
quietly summarize value if role == "s_IN_2025-04"
assert r(N) == 1
scalar f550 = r(mean)
display "sales_IN_2025-04 = " %20.6f f550
* f551 = cust_IN_2025-04; expected 3079631.0
quietly summarize value if role == "c_IN_2025-04"
assert r(N) == 1
scalar f551 = r(mean)
display "cust_IN_2025-04 = " %20.6f f551
* f552 = mwh_IN_2025-04; expected 0.6894566102237574
scalar f552 = f550/f551
display "mwh_IN_2025-04 = " %20.6f f552
* f553 = sales_IN_2025-05; expected 2124967.27
quietly summarize value if role == "s_IN_2025-05"
assert r(N) == 1
scalar f553 = r(mean)
display "sales_IN_2025-05 = " %20.6f f553
* f554 = cust_IN_2025-05; expected 3081009.0
quietly summarize value if role == "c_IN_2025-05"
assert r(N) == 1
scalar f554 = r(mean)
display "cust_IN_2025-05 = " %20.6f f554
* f555 = mwh_IN_2025-05; expected 0.6896984948761915
scalar f555 = f553/f554
display "mwh_IN_2025-05 = " %20.6f f555
* f556 = sales_IN_2025-06; expected 2988638.17
quietly summarize value if role == "s_IN_2025-06"
assert r(N) == 1
scalar f556 = r(mean)
display "sales_IN_2025-06 = " %20.6f f556
* f557 = cust_IN_2025-06; expected 3083590.0
quietly summarize value if role == "c_IN_2025-06"
assert r(N) == 1
scalar f557 = r(mean)
display "cust_IN_2025-06 = " %20.6f f557
* f558 = mwh_IN_2025-06; expected 0.9692073751698507
scalar f558 = f556/f557
display "mwh_IN_2025-06 = " %20.6f f558
* f559 = sales_IN_2025-07; expected 3941024.66
quietly summarize value if role == "s_IN_2025-07"
assert r(N) == 1
scalar f559 = r(mean)
display "sales_IN_2025-07 = " %20.6f f559
* f560 = cust_IN_2025-07; expected 3085993.0
quietly summarize value if role == "c_IN_2025-07"
assert r(N) == 1
scalar f560 = r(mean)
display "cust_IN_2025-07 = " %20.6f f560
* f561 = mwh_IN_2025-07; expected 1.277068567556699
scalar f561 = f559/f560
display "mwh_IN_2025-07 = " %20.6f f561
* f562 = sales_IN_2025-08; expected 3397463.43
quietly summarize value if role == "s_IN_2025-08"
assert r(N) == 1
scalar f562 = r(mean)
display "sales_IN_2025-08 = " %20.6f f562
* f563 = cust_IN_2025-08; expected 3084478.0
quietly summarize value if role == "c_IN_2025-08"
assert r(N) == 1
scalar f563 = r(mean)
display "cust_IN_2025-08 = " %20.6f f563
* f564 = mwh_IN_2025-08; expected 1.1014711176412995
scalar f564 = f562/f563
display "mwh_IN_2025-08 = " %20.6f f564
* f565 = sales_IN_2025-09; expected 2606110.69
quietly summarize value if role == "s_IN_2025-09"
assert r(N) == 1
scalar f565 = r(mean)
display "sales_IN_2025-09 = " %20.6f f565
* f566 = cust_IN_2025-09; expected 3088775.0
quietly summarize value if role == "c_IN_2025-09"
assert r(N) == 1
scalar f566 = r(mean)
display "cust_IN_2025-09 = " %20.6f f566
* f567 = mwh_IN_2025-09; expected 0.8437360086118283
scalar f567 = f565/f566
display "mwh_IN_2025-09 = " %20.6f f567
* f568 = sales_IN_2025-10; expected 2221821.57
quietly summarize value if role == "s_IN_2025-10"
assert r(N) == 1
scalar f568 = r(mean)
display "sales_IN_2025-10 = " %20.6f f568
* f569 = cust_IN_2025-10; expected 3093076.0
quietly summarize value if role == "c_IN_2025-10"
assert r(N) == 1
scalar f569 = r(mean)
display "cust_IN_2025-10 = " %20.6f f569
* f570 = mwh_IN_2025-10; expected 0.7183210402848167
scalar f570 = f568/f569
display "mwh_IN_2025-10 = " %20.6f f570
* f571 = sales_IN_2025-11; expected 2336294.32
quietly summarize value if role == "s_IN_2025-11"
assert r(N) == 1
scalar f571 = r(mean)
display "sales_IN_2025-11 = " %20.6f f571
* f572 = cust_IN_2025-11; expected 3095017.0
quietly summarize value if role == "c_IN_2025-11"
assert r(N) == 1
scalar f572 = r(mean)
display "cust_IN_2025-11 = " %20.6f f572
* f573 = mwh_IN_2025-11; expected 0.7548567003024539
scalar f573 = f571/f572
display "mwh_IN_2025-11 = " %20.6f f573
* f574 = sales_IN_2025-12; expected 3348000.82
quietly summarize value if role == "s_IN_2025-12"
assert r(N) == 1
scalar f574 = r(mean)
display "sales_IN_2025-12 = " %20.6f f574
* f575 = cust_IN_2025-12; expected 3098574.0
quietly summarize value if role == "c_IN_2025-12"
assert r(N) == 1
scalar f575 = r(mean)
display "cust_IN_2025-12 = " %20.6f f575
* f576 = mwh_IN_2025-12; expected 1.0804972932710337
scalar f576 = f574/f575
display "mwh_IN_2025-12 = " %20.6f f576
* f577 = sales_KS_2025-01; expected 1353208.45
quietly summarize value if role == "s_KS_2025-01"
assert r(N) == 1
scalar f577 = r(mean)
display "sales_KS_2025-01 = " %20.6f f577
* f578 = cust_KS_2025-01; expected 1318547.0
quietly summarize value if role == "c_KS_2025-01"
assert r(N) == 1
scalar f578 = r(mean)
display "cust_KS_2025-01 = " %20.6f f578
* f579 = mwh_KS_2025-01; expected 1.0262876105288625
scalar f579 = f577/f578
display "mwh_KS_2025-01 = " %20.6f f579
* f580 = sales_KS_2025-02; expected 1184497.51
quietly summarize value if role == "s_KS_2025-02"
assert r(N) == 1
scalar f580 = r(mean)
display "sales_KS_2025-02 = " %20.6f f580
* f581 = cust_KS_2025-02; expected 1319819.0
quietly summarize value if role == "c_KS_2025-02"
assert r(N) == 1
scalar f581 = r(mean)
display "cust_KS_2025-02 = " %20.6f f581
* f582 = mwh_KS_2025-02; expected 0.8974696606125537
scalar f582 = f580/f581
display "mwh_KS_2025-02 = " %20.6f f582
* f583 = sales_KS_2025-03; expected 903063.63
quietly summarize value if role == "s_KS_2025-03"
assert r(N) == 1
scalar f583 = r(mean)
display "sales_KS_2025-03 = " %20.6f f583
* f584 = cust_KS_2025-03; expected 1320207.0
quietly summarize value if role == "c_KS_2025-03"
assert r(N) == 1
scalar f584 = r(mean)
display "cust_KS_2025-03 = " %20.6f f584
* f585 = mwh_KS_2025-03; expected 0.684031845006124
scalar f585 = f583/f584
display "mwh_KS_2025-03 = " %20.6f f585
* f586 = sales_KS_2025-04; expected 815571.53
quietly summarize value if role == "s_KS_2025-04"
assert r(N) == 1
scalar f586 = r(mean)
display "sales_KS_2025-04 = " %20.6f f586
* f587 = cust_KS_2025-04; expected 1321276.0
quietly summarize value if role == "c_KS_2025-04"
assert r(N) == 1
scalar f587 = r(mean)
display "cust_KS_2025-04 = " %20.6f f587
* f588 = mwh_KS_2025-04; expected 0.6172605345136065
scalar f588 = f586/f587
display "mwh_KS_2025-04 = " %20.6f f588
* f589 = sales_KS_2025-05; expected 893509.63
quietly summarize value if role == "s_KS_2025-05"
assert r(N) == 1
scalar f589 = r(mean)
display "sales_KS_2025-05 = " %20.6f f589
* f590 = cust_KS_2025-05; expected 1324443.0
quietly summarize value if role == "c_KS_2025-05"
assert r(N) == 1
scalar f590 = r(mean)
display "cust_KS_2025-05 = " %20.6f f590
* f591 = mwh_KS_2025-05; expected 0.6746304899493598
scalar f591 = f589/f590
display "mwh_KS_2025-05 = " %20.6f f591
* f592 = sales_KS_2025-06; expected 1420639.28
quietly summarize value if role == "s_KS_2025-06"
assert r(N) == 1
scalar f592 = r(mean)
display "sales_KS_2025-06 = " %20.6f f592
* f593 = cust_KS_2025-06; expected 1325364.0
quietly summarize value if role == "c_KS_2025-06"
assert r(N) == 1
scalar f593 = r(mean)
display "cust_KS_2025-06 = " %20.6f f593
* f594 = mwh_KS_2025-06; expected 1.0718861233593187
scalar f594 = f592/f593
display "mwh_KS_2025-06 = " %20.6f f594
* f595 = sales_KS_2025-07; expected 1724689.48
quietly summarize value if role == "s_KS_2025-07"
assert r(N) == 1
scalar f595 = r(mean)
display "sales_KS_2025-07 = " %20.6f f595
* f596 = cust_KS_2025-07; expected 1327163.0
quietly summarize value if role == "c_KS_2025-07"
assert r(N) == 1
scalar f596 = r(mean)
display "cust_KS_2025-07 = " %20.6f f596
* f597 = mwh_KS_2025-07; expected 1.2995310146530608
scalar f597 = f595/f596
display "mwh_KS_2025-07 = " %20.6f f597
* f598 = sales_KS_2025-08; expected 1541215.24
quietly summarize value if role == "s_KS_2025-08"
assert r(N) == 1
scalar f598 = r(mean)
display "sales_KS_2025-08 = " %20.6f f598
* f599 = cust_KS_2025-08; expected 1330464.0
quietly summarize value if role == "c_KS_2025-08"
assert r(N) == 1
scalar f599 = r(mean)
display "cust_KS_2025-08 = " %20.6f f599
* f600 = mwh_KS_2025-08; expected 1.1584043160882218
scalar f600 = f598/f599
display "mwh_KS_2025-08 = " %20.6f f600
* f601 = sales_KS_2025-09; expected 1175221.13
quietly summarize value if role == "s_KS_2025-09"
assert r(N) == 1
scalar f601 = r(mean)
display "sales_KS_2025-09 = " %20.6f f601
* f602 = cust_KS_2025-09; expected 1332876.0
quietly summarize value if role == "c_KS_2025-09"
assert r(N) == 1
scalar f602 = r(mean)
display "cust_KS_2025-09 = " %20.6f f602
* f603 = mwh_KS_2025-09; expected 0.881718276868966
scalar f603 = f601/f602
display "mwh_KS_2025-09 = " %20.6f f603
* f604 = sales_KS_2025-10; expected 962152.14
quietly summarize value if role == "s_KS_2025-10"
assert r(N) == 1
scalar f604 = r(mean)
display "sales_KS_2025-10 = " %20.6f f604
* f605 = cust_KS_2025-10; expected 1332665.0
quietly summarize value if role == "c_KS_2025-10"
assert r(N) == 1
scalar f605 = r(mean)
display "cust_KS_2025-10 = " %20.6f f605
* f606 = mwh_KS_2025-10; expected 0.7219759954677282
scalar f606 = f604/f605
display "mwh_KS_2025-10 = " %20.6f f606
* f607 = sales_KS_2025-11; expected 870230.33
quietly summarize value if role == "s_KS_2025-11"
assert r(N) == 1
scalar f607 = r(mean)
display "sales_KS_2025-11 = " %20.6f f607
* f608 = cust_KS_2025-11; expected 1333633.0
quietly summarize value if role == "c_KS_2025-11"
assert r(N) == 1
scalar f608 = r(mean)
display "cust_KS_2025-11 = " %20.6f f608
* f609 = mwh_KS_2025-11; expected 0.6525260922607644
scalar f609 = f607/f608
display "mwh_KS_2025-11 = " %20.6f f609
* f610 = sales_KS_2025-12; expected 1099813.63
quietly summarize value if role == "s_KS_2025-12"
assert r(N) == 1
scalar f610 = r(mean)
display "sales_KS_2025-12 = " %20.6f f610
* f611 = cust_KS_2025-12; expected 1334849.0
quietly summarize value if role == "c_KS_2025-12"
assert r(N) == 1
scalar f611 = r(mean)
display "cust_KS_2025-12 = " %20.6f f611
* f612 = mwh_KS_2025-12; expected 0.8239236273166477
scalar f612 = f610/f611
display "mwh_KS_2025-12 = " %20.6f f612
* f613 = sales_KY_2025-01; expected 3195972.75
quietly summarize value if role == "s_KY_2025-01"
assert r(N) == 1
scalar f613 = r(mean)
display "sales_KY_2025-01 = " %20.6f f613
* f614 = cust_KY_2025-01; expected 2080784.0
quietly summarize value if role == "c_KY_2025-01"
assert r(N) == 1
scalar f614 = r(mean)
display "cust_KY_2025-01 = " %20.6f f614
* f615 = mwh_KY_2025-01; expected 1.535946426923698
scalar f615 = f613/f614
display "mwh_KY_2025-01 = " %20.6f f615
* f616 = sales_KY_2025-02; expected 2555825.84
quietly summarize value if role == "s_KY_2025-02"
assert r(N) == 1
scalar f616 = r(mean)
display "sales_KY_2025-02 = " %20.6f f616
* f617 = cust_KY_2025-02; expected 2081991.0
quietly summarize value if role == "c_KY_2025-02"
assert r(N) == 1
scalar f617 = r(mean)
display "cust_KY_2025-02 = " %20.6f f617
* f618 = mwh_KY_2025-02; expected 1.2275873622892701
scalar f618 = f616/f617
display "mwh_KY_2025-02 = " %20.6f f618
* f619 = sales_KY_2025-03; expected 2101367.22
quietly summarize value if role == "s_KY_2025-03"
assert r(N) == 1
scalar f619 = r(mean)
display "sales_KY_2025-03 = " %20.6f f619
* f620 = cust_KY_2025-03; expected 2081977.0
quietly summarize value if role == "c_KY_2025-03"
assert r(N) == 1
scalar f620 = r(mean)
display "cust_KY_2025-03 = " %20.6f f620
* f621 = mwh_KY_2025-03; expected 1.009313368975738
scalar f621 = f619/f620
display "mwh_KY_2025-03 = " %20.6f f621
* f622 = sales_KY_2025-04; expected 1674457.41
quietly summarize value if role == "s_KY_2025-04"
assert r(N) == 1
scalar f622 = r(mean)
display "sales_KY_2025-04 = " %20.6f f622
* f623 = cust_KY_2025-04; expected 2084471.0
quietly summarize value if role == "c_KY_2025-04"
assert r(N) == 1
scalar f623 = r(mean)
display "cust_KY_2025-04 = " %20.6f f623
* f624 = mwh_KY_2025-04; expected 0.8033008902498523
scalar f624 = f622/f623
display "mwh_KY_2025-04 = " %20.6f f624
* f625 = sales_KY_2025-05; expected 1648499.74
quietly summarize value if role == "s_KY_2025-05"
assert r(N) == 1
scalar f625 = r(mean)
display "sales_KY_2025-05 = " %20.6f f625
* f626 = cust_KY_2025-05; expected 2086612.0
quietly summarize value if role == "c_KY_2025-05"
assert r(N) == 1
scalar f626 = r(mean)
display "cust_KY_2025-05 = " %20.6f f626
* f627 = mwh_KY_2025-05; expected 0.7900365472833474
scalar f627 = f625/f626
display "mwh_KY_2025-05 = " %20.6f f627
* f628 = sales_KY_2025-06; expected 2329675.75
quietly summarize value if role == "s_KY_2025-06"
assert r(N) == 1
scalar f628 = r(mean)
display "sales_KY_2025-06 = " %20.6f f628
* f629 = cust_KY_2025-06; expected 2087582.0
quietly summarize value if role == "c_KY_2025-06"
assert r(N) == 1
scalar f629 = r(mean)
display "cust_KY_2025-06 = " %20.6f f629
* f630 = mwh_KY_2025-06; expected 1.115968498482934
scalar f630 = f628/f629
display "mwh_KY_2025-06 = " %20.6f f630
* f631 = sales_KY_2025-07; expected 3028852.53
quietly summarize value if role == "s_KY_2025-07"
assert r(N) == 1
scalar f631 = r(mean)
display "sales_KY_2025-07 = " %20.6f f631
* f632 = cust_KY_2025-07; expected 2090367.0
quietly summarize value if role == "c_KY_2025-07"
assert r(N) == 1
scalar f632 = r(mean)
display "cust_KY_2025-07 = " %20.6f f632
* f633 = mwh_KY_2025-07; expected 1.4489573027128728
scalar f633 = f631/f632
display "mwh_KY_2025-07 = " %20.6f f633
* f634 = sales_KY_2025-08; expected 2659433.97
quietly summarize value if role == "s_KY_2025-08"
assert r(N) == 1
scalar f634 = r(mean)
display "sales_KY_2025-08 = " %20.6f f634
* f635 = cust_KY_2025-08; expected 2091294.0
quietly summarize value if role == "c_KY_2025-08"
assert r(N) == 1
scalar f635 = r(mean)
display "cust_KY_2025-08 = " %20.6f f635
* f636 = mwh_KY_2025-08; expected 1.2716691053481721
scalar f636 = f634/f635
display "mwh_KY_2025-08 = " %20.6f f636
* f637 = sales_KY_2025-09; expected 2056281.72
quietly summarize value if role == "s_KY_2025-09"
assert r(N) == 1
scalar f637 = r(mean)
display "sales_KY_2025-09 = " %20.6f f637
* f638 = cust_KY_2025-09; expected 2093443.0
quietly summarize value if role == "c_KY_2025-09"
assert r(N) == 1
scalar f638 = r(mean)
display "cust_KY_2025-09 = " %20.6f f638
* f639 = mwh_KY_2025-09; expected 0.9822487261415763
scalar f639 = f637/f638
display "mwh_KY_2025-09 = " %20.6f f639
* f640 = sales_KY_2025-10; expected 1748892.95
quietly summarize value if role == "s_KY_2025-10"
assert r(N) == 1
scalar f640 = r(mean)
display "sales_KY_2025-10 = " %20.6f f640
* f641 = cust_KY_2025-10; expected 2095183.0
quietly summarize value if role == "c_KY_2025-10"
assert r(N) == 1
scalar f641 = r(mean)
display "cust_KY_2025-10 = " %20.6f f641
* f642 = mwh_KY_2025-10; expected 0.8347208573189072
scalar f642 = f640/f641
display "mwh_KY_2025-10 = " %20.6f f642
* f643 = sales_KY_2025-11; expected 1800081.61
quietly summarize value if role == "s_KY_2025-11"
assert r(N) == 1
scalar f643 = r(mean)
display "sales_KY_2025-11 = " %20.6f f643
* f644 = cust_KY_2025-11; expected 2096307.0
quietly summarize value if role == "c_KY_2025-11"
assert r(N) == 1
scalar f644 = r(mean)
display "cust_KY_2025-11 = " %20.6f f644
* f645 = mwh_KY_2025-11; expected 0.8586917898952778
scalar f645 = f643/f644
display "mwh_KY_2025-11 = " %20.6f f645
* f646 = sales_KY_2025-12; expected 2629631.51
quietly summarize value if role == "s_KY_2025-12"
assert r(N) == 1
scalar f646 = r(mean)
display "sales_KY_2025-12 = " %20.6f f646
* f647 = cust_KY_2025-12; expected 2097177.0
quietly summarize value if role == "c_KY_2025-12"
assert r(N) == 1
scalar f647 = r(mean)
display "cust_KY_2025-12 = " %20.6f f647
* f648 = mwh_KY_2025-12; expected 1.2538910688034437
scalar f648 = f646/f647
display "mwh_KY_2025-12 = " %20.6f f648
* f649 = sales_LA_2025-01; expected 2973755.2
quietly summarize value if role == "s_LA_2025-01"
assert r(N) == 1
scalar f649 = r(mean)
display "sales_LA_2025-01 = " %20.6f f649
* f650 = cust_LA_2025-01; expected 2147122.0
quietly summarize value if role == "c_LA_2025-01"
assert r(N) == 1
scalar f650 = r(mean)
display "cust_LA_2025-01 = " %20.6f f650
* f651 = mwh_LA_2025-01; expected 1.3849959154626519
scalar f651 = f649/f650
display "mwh_LA_2025-01 = " %20.6f f651
* f652 = sales_LA_2025-02; expected 2521940.81
quietly summarize value if role == "s_LA_2025-02"
assert r(N) == 1
scalar f652 = r(mean)
display "sales_LA_2025-02 = " %20.6f f652
* f653 = cust_LA_2025-02; expected 2146845.0
quietly summarize value if role == "c_LA_2025-02"
assert r(N) == 1
scalar f653 = r(mean)
display "cust_LA_2025-02 = " %20.6f f653
* f654 = mwh_LA_2025-02; expected 1.1747195582354573
scalar f654 = f652/f653
display "mwh_LA_2025-02 = " %20.6f f654
* f655 = sales_LA_2025-03; expected 2023138.94
quietly summarize value if role == "s_LA_2025-03"
assert r(N) == 1
scalar f655 = r(mean)
display "sales_LA_2025-03 = " %20.6f f655
* f656 = cust_LA_2025-03; expected 2149388.0
quietly summarize value if role == "c_LA_2025-03"
assert r(N) == 1
scalar f656 = r(mean)
display "cust_LA_2025-03 = " %20.6f f656
* f657 = mwh_LA_2025-03; expected 0.9412627873608673
scalar f657 = f655/f656
display "mwh_LA_2025-03 = " %20.6f f657
* f658 = sales_LA_2025-04; expected 1929749.31
quietly summarize value if role == "s_LA_2025-04"
assert r(N) == 1
scalar f658 = r(mean)
display "sales_LA_2025-04 = " %20.6f f658
* f659 = cust_LA_2025-04; expected 2151378.0
quietly summarize value if role == "c_LA_2025-04"
assert r(N) == 1
scalar f659 = r(mean)
display "cust_LA_2025-04 = " %20.6f f659
* f660 = mwh_LA_2025-04; expected 0.8969829151362523
scalar f660 = f658/f659
display "mwh_LA_2025-04 = " %20.6f f660
* f661 = sales_LA_2025-05; expected 2321081.87
quietly summarize value if role == "s_LA_2025-05"
assert r(N) == 1
scalar f661 = r(mean)
display "sales_LA_2025-05 = " %20.6f f661
* f662 = cust_LA_2025-05; expected 2152263.0
quietly summarize value if role == "c_LA_2025-05"
assert r(N) == 1
scalar f662 = r(mean)
display "cust_LA_2025-05 = " %20.6f f662
* f663 = mwh_LA_2025-05; expected 1.0784378442597398
scalar f663 = f661/f662
display "mwh_LA_2025-05 = " %20.6f f663
* f664 = sales_LA_2025-06; expected 3013185.96
quietly summarize value if role == "s_LA_2025-06"
assert r(N) == 1
scalar f664 = r(mean)
display "sales_LA_2025-06 = " %20.6f f664
* f665 = cust_LA_2025-06; expected 2144171.0
quietly summarize value if role == "c_LA_2025-06"
assert r(N) == 1
scalar f665 = r(mean)
display "cust_LA_2025-06 = " %20.6f f665
* f666 = mwh_LA_2025-06; expected 1.4052918167440935
scalar f666 = f664/f665
display "mwh_LA_2025-06 = " %20.6f f666
* f667 = sales_LA_2025-07; expected 3548284.92
quietly summarize value if role == "s_LA_2025-07"
assert r(N) == 1
scalar f667 = r(mean)
display "sales_LA_2025-07 = " %20.6f f667
* f668 = cust_LA_2025-07; expected 2171996.0
quietly summarize value if role == "c_LA_2025-07"
assert r(N) == 1
scalar f668 = r(mean)
display "cust_LA_2025-07 = " %20.6f f668
* f669 = mwh_LA_2025-07; expected 1.6336516825997838
scalar f669 = f667/f668
display "mwh_LA_2025-07 = " %20.6f f669
* f670 = sales_LA_2025-08; expected 3521106.7
quietly summarize value if role == "s_LA_2025-08"
assert r(N) == 1
scalar f670 = r(mean)
display "sales_LA_2025-08 = " %20.6f f670
* f671 = cust_LA_2025-08; expected 2162577.0
quietly summarize value if role == "c_LA_2025-08"
assert r(N) == 1
scalar f671 = r(mean)
display "cust_LA_2025-08 = " %20.6f f671
* f672 = mwh_LA_2025-08; expected 1.6281994583314259
scalar f672 = f670/f671
display "mwh_LA_2025-08 = " %20.6f f672
* f673 = sales_LA_2025-09; expected 3093868.28
quietly summarize value if role == "s_LA_2025-09"
assert r(N) == 1
scalar f673 = r(mean)
display "sales_LA_2025-09 = " %20.6f f673
* f674 = cust_LA_2025-09; expected 2164466.0
quietly summarize value if role == "c_LA_2025-09"
assert r(N) == 1
scalar f674 = r(mean)
display "cust_LA_2025-09 = " %20.6f f674
* f675 = mwh_LA_2025-09; expected 1.4293910276252895
scalar f675 = f673/f674
display "mwh_LA_2025-09 = " %20.6f f675
* f676 = sales_LA_2025-10; expected 2506390.85
quietly summarize value if role == "s_LA_2025-10"
assert r(N) == 1
scalar f676 = r(mean)
display "sales_LA_2025-10 = " %20.6f f676
* f677 = cust_LA_2025-10; expected 2163803.0
quietly summarize value if role == "c_LA_2025-10"
assert r(N) == 1
scalar f677 = r(mean)
display "cust_LA_2025-10 = " %20.6f f677
* f678 = mwh_LA_2025-10; expected 1.1583267284498635
scalar f678 = f676/f677
display "mwh_LA_2025-10 = " %20.6f f678
* f679 = sales_LA_2025-11; expected 1923368.83
quietly summarize value if role == "s_LA_2025-11"
assert r(N) == 1
scalar f679 = r(mean)
display "sales_LA_2025-11 = " %20.6f f679
* f680 = cust_LA_2025-11; expected 2162949.0
quietly summarize value if role == "c_LA_2025-11"
assert r(N) == 1
scalar f680 = r(mean)
display "cust_LA_2025-11 = " %20.6f f680
* f681 = mwh_LA_2025-11; expected 0.8892344803321761
scalar f681 = f679/f680
display "mwh_LA_2025-11 = " %20.6f f681
* f682 = sales_LA_2025-12; expected 2323961.36
quietly summarize value if role == "s_LA_2025-12"
assert r(N) == 1
scalar f682 = r(mean)
display "sales_LA_2025-12 = " %20.6f f682
* f683 = cust_LA_2025-12; expected 2163571.0
quietly summarize value if role == "c_LA_2025-12"
assert r(N) == 1
scalar f683 = r(mean)
display "cust_LA_2025-12 = " %20.6f f683
* f684 = mwh_LA_2025-12; expected 1.074132237860463
scalar f684 = f682/f683
display "mwh_LA_2025-12 = " %20.6f f684
* f685 = sales_MA_2025-01; expected 2010734.43
quietly summarize value if role == "s_MA_2025-01"
assert r(N) == 1
scalar f685 = r(mean)
display "sales_MA_2025-01 = " %20.6f f685
* f686 = cust_MA_2025-01; expected 2923551.0
quietly summarize value if role == "c_MA_2025-01"
assert r(N) == 1
scalar f686 = r(mean)
display "cust_MA_2025-01 = " %20.6f f686
* f687 = mwh_MA_2025-01; expected 0.6877712856728
scalar f687 = f685/f686
display "mwh_MA_2025-01 = " %20.6f f687
* f688 = sales_MA_2025-02; expected 1905020.62
quietly summarize value if role == "s_MA_2025-02"
assert r(N) == 1
scalar f688 = r(mean)
display "sales_MA_2025-02 = " %20.6f f688
* f689 = cust_MA_2025-02; expected 2873364.0
quietly summarize value if role == "c_MA_2025-02"
assert r(N) == 1
scalar f689 = r(mean)
display "cust_MA_2025-02 = " %20.6f f689
* f690 = mwh_MA_2025-02; expected 0.6629931397483925
scalar f690 = f688/f689
display "mwh_MA_2025-02 = " %20.6f f690
* f691 = sales_MA_2025-03; expected 1651947.09
quietly summarize value if role == "s_MA_2025-03"
assert r(N) == 1
scalar f691 = r(mean)
display "sales_MA_2025-03 = " %20.6f f691
* f692 = cust_MA_2025-03; expected 2901370.0
quietly summarize value if role == "c_MA_2025-03"
assert r(N) == 1
scalar f692 = r(mean)
display "cust_MA_2025-03 = " %20.6f f692
* f693 = mwh_MA_2025-03; expected 0.5693679503131279
scalar f693 = f691/f692
display "mwh_MA_2025-03 = " %20.6f f693
* f694 = sales_MA_2025-04; expected 1538525.96
quietly summarize value if role == "s_MA_2025-04"
assert r(N) == 1
scalar f694 = r(mean)
display "sales_MA_2025-04 = " %20.6f f694
* f695 = cust_MA_2025-04; expected 2936303.0
quietly summarize value if role == "c_MA_2025-04"
assert r(N) == 1
scalar f695 = r(mean)
display "cust_MA_2025-04 = " %20.6f f695
* f696 = mwh_MA_2025-04; expected 0.52396702928819
scalar f696 = f694/f695
display "mwh_MA_2025-04 = " %20.6f f696
* f697 = sales_MA_2025-05; expected 1411627.76
quietly summarize value if role == "s_MA_2025-05"
assert r(N) == 1
scalar f697 = r(mean)
display "sales_MA_2025-05 = " %20.6f f697
* f698 = cust_MA_2025-05; expected 2915874.0
quietly summarize value if role == "c_MA_2025-05"
assert r(N) == 1
scalar f698 = r(mean)
display "cust_MA_2025-05 = " %20.6f f698
* f699 = mwh_MA_2025-05; expected 0.48411823007441335
scalar f699 = f697/f698
display "mwh_MA_2025-05 = " %20.6f f699
* f700 = sales_MA_2025-06; expected 1621834.3
quietly summarize value if role == "s_MA_2025-06"
assert r(N) == 1
scalar f700 = r(mean)
display "sales_MA_2025-06 = " %20.6f f700
* f701 = cust_MA_2025-06; expected 2910956.0
quietly summarize value if role == "c_MA_2025-06"
assert r(N) == 1
scalar f701 = r(mean)
display "cust_MA_2025-06 = " %20.6f f701
* f702 = mwh_MA_2025-06; expected 0.5571483388962252
scalar f702 = f700/f701
display "mwh_MA_2025-06 = " %20.6f f702
* f703 = sales_MA_2025-07; expected 2313566.52
quietly summarize value if role == "s_MA_2025-07"
assert r(N) == 1
scalar f703 = r(mean)
display "sales_MA_2025-07 = " %20.6f f703
* f704 = cust_MA_2025-07; expected 2922007.0
quietly summarize value if role == "c_MA_2025-07"
assert r(N) == 1
scalar f704 = r(mean)
display "cust_MA_2025-07 = " %20.6f f704
* f705 = mwh_MA_2025-07; expected 0.791773092946047
scalar f705 = f703/f704
display "mwh_MA_2025-07 = " %20.6f f705
* f706 = sales_MA_2025-08; expected 2076024.86
quietly summarize value if role == "s_MA_2025-08"
assert r(N) == 1
scalar f706 = r(mean)
display "sales_MA_2025-08 = " %20.6f f706
* f707 = cust_MA_2025-08; expected 2922269.0
quietly summarize value if role == "c_MA_2025-08"
assert r(N) == 1
scalar f707 = r(mean)
display "cust_MA_2025-08 = " %20.6f f707
* f708 = mwh_MA_2025-08; expected 0.7104153861263286
scalar f708 = f706/f707
display "mwh_MA_2025-08 = " %20.6f f708
* f709 = sales_MA_2025-09; expected 1589138.22
quietly summarize value if role == "s_MA_2025-09"
assert r(N) == 1
scalar f709 = r(mean)
display "sales_MA_2025-09 = " %20.6f f709
* f710 = cust_MA_2025-09; expected 2934249.0
quietly summarize value if role == "c_MA_2025-09"
assert r(N) == 1
scalar f710 = r(mean)
display "cust_MA_2025-09 = " %20.6f f710
* f711 = mwh_MA_2025-09; expected 0.5415826059751575
scalar f711 = f709/f710
display "mwh_MA_2025-09 = " %20.6f f711
* f712 = sales_MA_2025-10; expected 1458299.42
quietly summarize value if role == "s_MA_2025-10"
assert r(N) == 1
scalar f712 = r(mean)
display "sales_MA_2025-10 = " %20.6f f712
* f713 = cust_MA_2025-10; expected 2973385.0
quietly summarize value if role == "c_MA_2025-10"
assert r(N) == 1
scalar f713 = r(mean)
display "cust_MA_2025-10 = " %20.6f f713
* f714 = mwh_MA_2025-10; expected 0.4904509237787908
scalar f714 = f712/f713
display "mwh_MA_2025-10 = " %20.6f f714
* f715 = sales_MA_2025-11; expected 1338197.39
quietly summarize value if role == "s_MA_2025-11"
assert r(N) == 1
scalar f715 = r(mean)
display "sales_MA_2025-11 = " %20.6f f715
* f716 = cust_MA_2025-11; expected 2766409.0
quietly summarize value if role == "c_MA_2025-11"
assert r(N) == 1
scalar f716 = r(mean)
display "cust_MA_2025-11 = " %20.6f f716
* f717 = mwh_MA_2025-11; expected 0.4837308546928527
scalar f717 = f715/f716
display "mwh_MA_2025-11 = " %20.6f f717
* f718 = sales_MA_2025-12; expected 1946299.43
quietly summarize value if role == "s_MA_2025-12"
assert r(N) == 1
scalar f718 = r(mean)
display "sales_MA_2025-12 = " %20.6f f718
* f719 = cust_MA_2025-12; expected 3050502.0
quietly summarize value if role == "c_MA_2025-12"
assert r(N) == 1
scalar f719 = r(mean)
display "cust_MA_2025-12 = " %20.6f f719
* f720 = mwh_MA_2025-12; expected 0.6380259478603849
scalar f720 = f718/f719
display "mwh_MA_2025-12 = " %20.6f f720
* f721 = sales_MD_2025-01; expected 3388089.09
quietly summarize value if role == "s_MD_2025-01"
assert r(N) == 1
scalar f721 = r(mean)
display "sales_MD_2025-01 = " %20.6f f721
* f722 = cust_MD_2025-01; expected 2462451.0
quietly summarize value if role == "c_MD_2025-01"
assert r(N) == 1
scalar f722 = r(mean)
display "cust_MD_2025-01 = " %20.6f f722
* f723 = mwh_MD_2025-01; expected 1.3759011204689962
scalar f723 = f721/f722
display "mwh_MD_2025-01 = " %20.6f f723
* f724 = sales_MD_2025-02; expected 2664157.13
quietly summarize value if role == "s_MD_2025-02"
assert r(N) == 1
scalar f724 = r(mean)
display "sales_MD_2025-02 = " %20.6f f724
* f725 = cust_MD_2025-02; expected 2464145.0
quietly summarize value if role == "c_MD_2025-02"
assert r(N) == 1
scalar f725 = r(mean)
display "cust_MD_2025-02 = " %20.6f f725
* f726 = mwh_MD_2025-02; expected 1.0811689774749456
scalar f726 = f724/f725
display "mwh_MD_2025-02 = " %20.6f f726
* f727 = sales_MD_2025-03; expected 2096690.22
quietly summarize value if role == "s_MD_2025-03"
assert r(N) == 1
scalar f727 = r(mean)
display "sales_MD_2025-03 = " %20.6f f727
* f728 = cust_MD_2025-03; expected 2467219.0
quietly summarize value if role == "c_MD_2025-03"
assert r(N) == 1
scalar f728 = r(mean)
display "cust_MD_2025-03 = " %20.6f f728
* f729 = mwh_MD_2025-03; expected 0.8498192580391121
scalar f729 = f727/f728
display "mwh_MD_2025-03 = " %20.6f f729
* f730 = sales_MD_2025-04; expected 1740274.05
quietly summarize value if role == "s_MD_2025-04"
assert r(N) == 1
scalar f730 = r(mean)
display "sales_MD_2025-04 = " %20.6f f730
* f731 = cust_MD_2025-04; expected 2468759.0
quietly summarize value if role == "c_MD_2025-04"
assert r(N) == 1
scalar f731 = r(mean)
display "cust_MD_2025-04 = " %20.6f f731
* f732 = mwh_MD_2025-04; expected 0.7049185643475123
scalar f732 = f730/f731
display "mwh_MD_2025-04 = " %20.6f f732
* f733 = sales_MD_2025-05; expected 1720175.9
quietly summarize value if role == "s_MD_2025-05"
assert r(N) == 1
scalar f733 = r(mean)
display "sales_MD_2025-05 = " %20.6f f733
* f734 = cust_MD_2025-05; expected 2466455.0
quietly summarize value if role == "c_MD_2025-05"
assert r(N) == 1
scalar f734 = r(mean)
display "cust_MD_2025-05 = " %20.6f f734
* f735 = mwh_MD_2025-05; expected 0.6974284550093149
scalar f735 = f733/f734
display "mwh_MD_2025-05 = " %20.6f f735
* f736 = sales_MD_2025-06; expected 2341387.41
quietly summarize value if role == "s_MD_2025-06"
assert r(N) == 1
scalar f736 = r(mean)
display "sales_MD_2025-06 = " %20.6f f736
* f737 = cust_MD_2025-06; expected 2468436.0
quietly summarize value if role == "c_MD_2025-06"
assert r(N) == 1
scalar f737 = r(mean)
display "cust_MD_2025-06 = " %20.6f f737
* f738 = mwh_MD_2025-06; expected 0.9485307336305256
scalar f738 = f736/f737
display "mwh_MD_2025-06 = " %20.6f f738
* f739 = sales_MD_2025-07; expected 3092650.83
quietly summarize value if role == "s_MD_2025-07"
assert r(N) == 1
scalar f739 = r(mean)
display "sales_MD_2025-07 = " %20.6f f739
* f740 = cust_MD_2025-07; expected 2472173.0
quietly summarize value if role == "c_MD_2025-07"
assert r(N) == 1
scalar f740 = r(mean)
display "cust_MD_2025-07 = " %20.6f f740
* f741 = mwh_MD_2025-07; expected 1.2509847935399343
scalar f741 = f739/f740
display "mwh_MD_2025-07 = " %20.6f f741
* f742 = sales_MD_2025-08; expected 2359108.72
quietly summarize value if role == "s_MD_2025-08"
assert r(N) == 1
scalar f742 = r(mean)
display "sales_MD_2025-08 = " %20.6f f742
* f743 = cust_MD_2025-08; expected 2472578.0
quietly summarize value if role == "c_MD_2025-08"
assert r(N) == 1
scalar f743 = r(mean)
display "cust_MD_2025-08 = " %20.6f f743
* f744 = mwh_MD_2025-08; expected 0.9541089178986467
scalar f744 = f742/f743
display "mwh_MD_2025-08 = " %20.6f f744
* f745 = sales_MD_2025-09; expected 2046503.17
quietly summarize value if role == "s_MD_2025-09"
assert r(N) == 1
scalar f745 = r(mean)
display "sales_MD_2025-09 = " %20.6f f745
* f746 = cust_MD_2025-09; expected 2476861.0
quietly summarize value if role == "c_MD_2025-09"
assert r(N) == 1
scalar f746 = r(mean)
display "cust_MD_2025-09 = " %20.6f f746
* f747 = mwh_MD_2025-09; expected 0.8262486954253792
scalar f747 = f745/f746
display "mwh_MD_2025-09 = " %20.6f f747
* f748 = sales_MD_2025-10; expected 1628890.69
quietly summarize value if role == "s_MD_2025-10"
assert r(N) == 1
scalar f748 = r(mean)
display "sales_MD_2025-10 = " %20.6f f748
* f749 = cust_MD_2025-10; expected 2477167.0
quietly summarize value if role == "c_MD_2025-10"
assert r(N) == 1
scalar f749 = r(mean)
display "cust_MD_2025-10 = " %20.6f f749
* f750 = mwh_MD_2025-10; expected 0.6575619205326084
scalar f750 = f748/f749
display "mwh_MD_2025-10 = " %20.6f f750
* f751 = sales_MD_2025-11; expected 1945932.01
quietly summarize value if role == "s_MD_2025-11"
assert r(N) == 1
scalar f751 = r(mean)
display "sales_MD_2025-11 = " %20.6f f751
* f752 = cust_MD_2025-11; expected 2478245.0
quietly summarize value if role == "c_MD_2025-11"
assert r(N) == 1
scalar f752 = r(mean)
display "cust_MD_2025-11 = " %20.6f f752
* f753 = mwh_MD_2025-11; expected 0.7852056636853902
scalar f753 = f751/f752
display "mwh_MD_2025-11 = " %20.6f f753
* f754 = sales_MD_2025-12; expected 2984494.79
quietly summarize value if role == "s_MD_2025-12"
assert r(N) == 1
scalar f754 = r(mean)
display "sales_MD_2025-12 = " %20.6f f754
* f755 = cust_MD_2025-12; expected 2480133.0
quietly summarize value if role == "c_MD_2025-12"
assert r(N) == 1
scalar f755 = r(mean)
display "cust_MD_2025-12 = " %20.6f f755
* f756 = mwh_MD_2025-12; expected 1.203360783474112
scalar f756 = f754/f755
display "mwh_MD_2025-12 = " %20.6f f756
* f757 = sales_ME_2025-01; expected 464650.51
quietly summarize value if role == "s_ME_2025-01"
assert r(N) == 1
scalar f757 = r(mean)
display "sales_ME_2025-01 = " %20.6f f757
* f758 = cust_ME_2025-01; expected 755634.0
quietly summarize value if role == "c_ME_2025-01"
assert r(N) == 1
scalar f758 = r(mean)
display "cust_ME_2025-01 = " %20.6f f758
* f759 = mwh_ME_2025-01; expected 0.6149147735543927
scalar f759 = f757/f758
display "mwh_ME_2025-01 = " %20.6f f759
* f760 = sales_ME_2025-02; expected 501981.5
quietly summarize value if role == "s_ME_2025-02"
assert r(N) == 1
scalar f760 = r(mean)
display "sales_ME_2025-02 = " %20.6f f760
* f761 = cust_ME_2025-02; expected 750526.0
quietly summarize value if role == "c_ME_2025-02"
assert r(N) == 1
scalar f761 = r(mean)
display "cust_ME_2025-02 = " %20.6f f761
* f762 = mwh_ME_2025-02; expected 0.6688395871695317
scalar f762 = f760/f761
display "mwh_ME_2025-02 = " %20.6f f762
* f763 = sales_ME_2025-03; expected 462302.72
quietly summarize value if role == "s_ME_2025-03"
assert r(N) == 1
scalar f763 = r(mean)
display "sales_ME_2025-03 = " %20.6f f763
* f764 = cust_ME_2025-03; expected 736855.0
quietly summarize value if role == "c_ME_2025-03"
assert r(N) == 1
scalar f764 = r(mean)
display "cust_ME_2025-03 = " %20.6f f764
* f765 = mwh_ME_2025-03; expected 0.6273998547882554
scalar f765 = f763/f764
display "mwh_ME_2025-03 = " %20.6f f765
* f766 = sales_ME_2025-04; expected 400979.1
quietly summarize value if role == "s_ME_2025-04"
assert r(N) == 1
scalar f766 = r(mean)
display "sales_ME_2025-04 = " %20.6f f766
* f767 = cust_ME_2025-04; expected 755018.0
quietly summarize value if role == "c_ME_2025-04"
assert r(N) == 1
scalar f767 = r(mean)
display "cust_ME_2025-04 = " %20.6f f767
* f768 = mwh_ME_2025-04; expected 0.5310854840546848
scalar f768 = f766/f767
display "mwh_ME_2025-04 = " %20.6f f768
* f769 = sales_ME_2025-05; expected 353738.92
quietly summarize value if role == "s_ME_2025-05"
assert r(N) == 1
scalar f769 = r(mean)
display "sales_ME_2025-05 = " %20.6f f769
* f770 = cust_ME_2025-05; expected 756481.0
quietly summarize value if role == "c_ME_2025-05"
assert r(N) == 1
scalar f770 = r(mean)
display "cust_ME_2025-05 = " %20.6f f770
* f771 = mwh_ME_2025-05; expected 0.46761110986264026
scalar f771 = f769/f770
display "mwh_ME_2025-05 = " %20.6f f771
* f772 = sales_ME_2025-06; expected 332336.8
quietly summarize value if role == "s_ME_2025-06"
assert r(N) == 1
scalar f772 = r(mean)
display "sales_ME_2025-06 = " %20.6f f772
* f773 = cust_ME_2025-06; expected 758506.0
quietly summarize value if role == "c_ME_2025-06"
assert r(N) == 1
scalar f773 = r(mean)
display "cust_ME_2025-06 = " %20.6f f773
* f774 = mwh_ME_2025-06; expected 0.4381465670673666
scalar f774 = f772/f773
display "mwh_ME_2025-06 = " %20.6f f774
* f775 = sales_ME_2025-07; expected 387115.34
quietly summarize value if role == "s_ME_2025-07"
assert r(N) == 1
scalar f775 = r(mean)
display "sales_ME_2025-07 = " %20.6f f775
* f776 = cust_ME_2025-07; expected 759586.0
quietly summarize value if role == "c_ME_2025-07"
assert r(N) == 1
scalar f776 = r(mean)
display "cust_ME_2025-07 = " %20.6f f776
* f777 = mwh_ME_2025-07; expected 0.5096399091083827
scalar f777 = f775/f776
display "mwh_ME_2025-07 = " %20.6f f777
* f778 = sales_ME_2025-08; expected 416087.99
quietly summarize value if role == "s_ME_2025-08"
assert r(N) == 1
scalar f778 = r(mean)
display "sales_ME_2025-08 = " %20.6f f778
* f779 = cust_ME_2025-08; expected 756614.0
quietly summarize value if role == "c_ME_2025-08"
assert r(N) == 1
scalar f779 = r(mean)
display "cust_ME_2025-08 = " %20.6f f779
* f780 = mwh_ME_2025-08; expected 0.5499342993917639
scalar f780 = f778/f779
display "mwh_ME_2025-08 = " %20.6f f780
* f781 = sales_ME_2025-09; expected 356924.11
quietly summarize value if role == "s_ME_2025-09"
assert r(N) == 1
scalar f781 = r(mean)
display "sales_ME_2025-09 = " %20.6f f781
* f782 = cust_ME_2025-09; expected 758916.0
quietly summarize value if role == "c_ME_2025-09"
assert r(N) == 1
scalar f782 = r(mean)
display "cust_ME_2025-09 = " %20.6f f782
* f783 = mwh_ME_2025-09; expected 0.4703077942749922
scalar f783 = f781/f782
display "mwh_ME_2025-09 = " %20.6f f783
* f784 = sales_ME_2025-10; expected 356677.93
quietly summarize value if role == "s_ME_2025-10"
assert r(N) == 1
scalar f784 = r(mean)
display "sales_ME_2025-10 = " %20.6f f784
* f785 = cust_ME_2025-10; expected 760384.0
quietly summarize value if role == "c_ME_2025-10"
assert r(N) == 1
scalar f785 = r(mean)
display "cust_ME_2025-10 = " %20.6f f785
* f786 = mwh_ME_2025-10; expected 0.4690760589386415
scalar f786 = f784/f785
display "mwh_ME_2025-10 = " %20.6f f786
* f787 = sales_ME_2025-11; expected 363109.3
quietly summarize value if role == "s_ME_2025-11"
assert r(N) == 1
scalar f787 = r(mean)
display "sales_ME_2025-11 = " %20.6f f787
* f788 = cust_ME_2025-11; expected 686929.0
quietly summarize value if role == "c_ME_2025-11"
assert r(N) == 1
scalar f788 = r(mean)
display "cust_ME_2025-11 = " %20.6f f788
* f789 = mwh_ME_2025-11; expected 0.5285980064897536
scalar f789 = f787/f788
display "mwh_ME_2025-11 = " %20.6f f789
* f790 = sales_ME_2025-12; expected 398072.8
quietly summarize value if role == "s_ME_2025-12"
assert r(N) == 1
scalar f790 = r(mean)
display "sales_ME_2025-12 = " %20.6f f790
* f791 = cust_ME_2025-12; expected 755313.0
quietly summarize value if role == "c_ME_2025-12"
assert r(N) == 1
scalar f791 = r(mean)
display "cust_ME_2025-12 = " %20.6f f791
* f792 = mwh_ME_2025-12; expected 0.5270302510350013
scalar f792 = f790/f791
display "mwh_ME_2025-12 = " %20.6f f792
* f793 = sales_MI_2025-01; expected 3232898.95
quietly summarize value if role == "s_MI_2025-01"
assert r(N) == 1
scalar f793 = r(mean)
display "sales_MI_2025-01 = " %20.6f f793
* f794 = cust_MI_2025-01; expected 4534937.0
quietly summarize value if role == "c_MI_2025-01"
assert r(N) == 1
scalar f794 = r(mean)
display "cust_MI_2025-01 = " %20.6f f794
* f795 = mwh_MI_2025-01; expected 0.712887290385732
scalar f795 = f793/f794
display "mwh_MI_2025-01 = " %20.6f f795
* f796 = sales_MI_2025-02; expected 2855335.57
quietly summarize value if role == "s_MI_2025-02"
assert r(N) == 1
scalar f796 = r(mean)
display "sales_MI_2025-02 = " %20.6f f796
* f797 = cust_MI_2025-02; expected 4535825.0
quietly summarize value if role == "c_MI_2025-02"
assert r(N) == 1
scalar f797 = r(mean)
display "cust_MI_2025-02 = " %20.6f f797
* f798 = mwh_MI_2025-02; expected 0.6295074369050834
scalar f798 = f796/f797
display "mwh_MI_2025-02 = " %20.6f f798
* f799 = sales_MI_2025-03; expected 2600969.97
quietly summarize value if role == "s_MI_2025-03"
assert r(N) == 1
scalar f799 = r(mean)
display "sales_MI_2025-03 = " %20.6f f799
* f800 = cust_MI_2025-03; expected 4535908.0
quietly summarize value if role == "c_MI_2025-03"
assert r(N) == 1
scalar f800 = r(mean)
display "cust_MI_2025-03 = " %20.6f f800
* f801 = mwh_MI_2025-03; expected 0.5734177082074857
scalar f801 = f799/f800
display "mwh_MI_2025-03 = " %20.6f f801
* f802 = sales_MI_2025-04; expected 2291328.97
quietly summarize value if role == "s_MI_2025-04"
assert r(N) == 1
scalar f802 = r(mean)
display "sales_MI_2025-04 = " %20.6f f802
* f803 = cust_MI_2025-04; expected 4535513.0
quietly summarize value if role == "c_MI_2025-04"
assert r(N) == 1
scalar f803 = r(mean)
display "cust_MI_2025-04 = " %20.6f f803
* f804 = mwh_MI_2025-04; expected 0.5051973106460064
scalar f804 = f802/f803
display "mwh_MI_2025-04 = " %20.6f f804
* f805 = sales_MI_2025-05; expected 2248535.65
quietly summarize value if role == "s_MI_2025-05"
assert r(N) == 1
scalar f805 = r(mean)
display "sales_MI_2025-05 = " %20.6f f805
* f806 = cust_MI_2025-05; expected 4533223.0
quietly summarize value if role == "c_MI_2025-05"
assert r(N) == 1
scalar f806 = r(mean)
display "cust_MI_2025-05 = " %20.6f f806
* f807 = mwh_MI_2025-05; expected 0.4960125831003681
scalar f807 = f805/f806
display "mwh_MI_2025-05 = " %20.6f f807
* f808 = sales_MI_2025-06; expected 3267282.41
quietly summarize value if role == "s_MI_2025-06"
assert r(N) == 1
scalar f808 = r(mean)
display "sales_MI_2025-06 = " %20.6f f808
* f809 = cust_MI_2025-06; expected 4533195.0
quietly summarize value if role == "c_MI_2025-06"
assert r(N) == 1
scalar f809 = r(mean)
display "cust_MI_2025-06 = " %20.6f f809
* f810 = mwh_MI_2025-06; expected 0.7207460543832772
scalar f810 = f808/f809
display "mwh_MI_2025-06 = " %20.6f f810
* f811 = sales_MI_2025-07; expected 4097909.95
quietly summarize value if role == "s_MI_2025-07"
assert r(N) == 1
scalar f811 = r(mean)
display "sales_MI_2025-07 = " %20.6f f811
* f812 = cust_MI_2025-07; expected 4535826.0
quietly summarize value if role == "c_MI_2025-07"
assert r(N) == 1
scalar f812 = r(mean)
display "cust_MI_2025-07 = " %20.6f f812
* f813 = mwh_MI_2025-07; expected 0.903453957448985
scalar f813 = f811/f812
display "mwh_MI_2025-07 = " %20.6f f813
* f814 = sales_MI_2025-08; expected 3419582.33
quietly summarize value if role == "s_MI_2025-08"
assert r(N) == 1
scalar f814 = r(mean)
display "sales_MI_2025-08 = " %20.6f f814
* f815 = cust_MI_2025-08; expected 4538415.0
quietly summarize value if role == "c_MI_2025-08"
assert r(N) == 1
scalar f815 = r(mean)
display "cust_MI_2025-08 = " %20.6f f815
* f816 = mwh_MI_2025-08; expected 0.7534750193624867
scalar f816 = f814/f815
display "mwh_MI_2025-08 = " %20.6f f816
* f817 = sales_MI_2025-09; expected 2494998.54
quietly summarize value if role == "s_MI_2025-09"
assert r(N) == 1
scalar f817 = r(mean)
display "sales_MI_2025-09 = " %20.6f f817
* f818 = cust_MI_2025-09; expected 4541305.0
quietly summarize value if role == "c_MI_2025-09"
assert r(N) == 1
scalar f818 = r(mean)
display "cust_MI_2025-09 = " %20.6f f818
* f819 = mwh_MI_2025-09; expected 0.5494012271802929
scalar f819 = f817/f818
display "mwh_MI_2025-09 = " %20.6f f819
* f820 = sales_MI_2025-10; expected 2361671.81
quietly summarize value if role == "s_MI_2025-10"
assert r(N) == 1
scalar f820 = r(mean)
display "sales_MI_2025-10 = " %20.6f f820
* f821 = cust_MI_2025-10; expected 4545336.0
quietly summarize value if role == "c_MI_2025-10"
assert r(N) == 1
scalar f821 = r(mean)
display "cust_MI_2025-10 = " %20.6f f821
* f822 = mwh_MI_2025-10; expected 0.5195813488815788
scalar f822 = f820/f821
display "mwh_MI_2025-10 = " %20.6f f822
* f823 = sales_MI_2025-11; expected 2526740.77
quietly summarize value if role == "s_MI_2025-11"
assert r(N) == 1
scalar f823 = r(mean)
display "sales_MI_2025-11 = " %20.6f f823
* f824 = cust_MI_2025-11; expected 4543050.0
quietly summarize value if role == "c_MI_2025-11"
assert r(N) == 1
scalar f824 = r(mean)
display "cust_MI_2025-11 = " %20.6f f824
* f825 = mwh_MI_2025-11; expected 0.5561771871319928
scalar f825 = f823/f824
display "mwh_MI_2025-11 = " %20.6f f825
* f826 = sales_MI_2025-12; expected 3177533.09
quietly summarize value if role == "s_MI_2025-12"
assert r(N) == 1
scalar f826 = r(mean)
display "sales_MI_2025-12 = " %20.6f f826
* f827 = cust_MI_2025-12; expected 4550414.0
quietly summarize value if role == "c_MI_2025-12"
assert r(N) == 1
scalar f827 = r(mean)
display "cust_MI_2025-12 = " %20.6f f827
* f828 = mwh_MI_2025-12; expected 0.6982953836727823
scalar f828 = f826/f827
display "mwh_MI_2025-12 = " %20.6f f828
* f829 = sales_MN_2025-01; expected 2370218.96
quietly summarize value if role == "s_MN_2025-01"
assert r(N) == 1
scalar f829 = r(mean)
display "sales_MN_2025-01 = " %20.6f f829
* f830 = cust_MN_2025-01; expected 2594376.0
quietly summarize value if role == "c_MN_2025-01"
assert r(N) == 1
scalar f830 = r(mean)
display "cust_MN_2025-01 = " %20.6f f830
* f831 = mwh_MN_2025-01; expected 0.9135988615374179
scalar f831 = f829/f830
display "mwh_MN_2025-01 = " %20.6f f831
* f832 = sales_MN_2025-02; expected 2131329.37
quietly summarize value if role == "s_MN_2025-02"
assert r(N) == 1
scalar f832 = r(mean)
display "sales_MN_2025-02 = " %20.6f f832
* f833 = cust_MN_2025-02; expected 2594858.0
quietly summarize value if role == "c_MN_2025-02"
assert r(N) == 1
scalar f833 = r(mean)
display "cust_MN_2025-02 = " %20.6f f833
* f834 = mwh_MN_2025-02; expected 0.8213664755450973
scalar f834 = f832/f833
display "mwh_MN_2025-02 = " %20.6f f834
* f835 = sales_MN_2025-03; expected 1886653.7
quietly summarize value if role == "s_MN_2025-03"
assert r(N) == 1
scalar f835 = r(mean)
display "sales_MN_2025-03 = " %20.6f f835
* f836 = cust_MN_2025-03; expected 2597040.0
quietly summarize value if role == "c_MN_2025-03"
assert r(N) == 1
scalar f836 = r(mean)
display "cust_MN_2025-03 = " %20.6f f836
* f837 = mwh_MN_2025-03; expected 0.7264630887471891
scalar f837 = f835/f836
display "mwh_MN_2025-03 = " %20.6f f837
* f838 = sales_MN_2025-04; expected 1586976.64
quietly summarize value if role == "s_MN_2025-04"
assert r(N) == 1
scalar f838 = r(mean)
display "sales_MN_2025-04 = " %20.6f f838
* f839 = cust_MN_2025-04; expected 2598684.0
quietly summarize value if role == "c_MN_2025-04"
assert r(N) == 1
scalar f839 = r(mean)
display "cust_MN_2025-04 = " %20.6f f839
* f840 = mwh_MN_2025-04; expected 0.6106847311947123
scalar f840 = f838/f839
display "mwh_MN_2025-04 = " %20.6f f840
* f841 = sales_MN_2025-05; expected 1608269.84
quietly summarize value if role == "s_MN_2025-05"
assert r(N) == 1
scalar f841 = r(mean)
display "sales_MN_2025-05 = " %20.6f f841
* f842 = cust_MN_2025-05; expected 2600909.0
quietly summarize value if role == "c_MN_2025-05"
assert r(N) == 1
scalar f842 = r(mean)
display "cust_MN_2025-05 = " %20.6f f842
* f843 = mwh_MN_2025-05; expected 0.6183491387049682
scalar f843 = f841/f842
display "mwh_MN_2025-05 = " %20.6f f843
* f844 = sales_MN_2025-06; expected 1821086.67
quietly summarize value if role == "s_MN_2025-06"
assert r(N) == 1
scalar f844 = r(mean)
display "sales_MN_2025-06 = " %20.6f f844
* f845 = cust_MN_2025-06; expected 2602886.0
quietly summarize value if role == "c_MN_2025-06"
assert r(N) == 1
scalar f845 = r(mean)
display "cust_MN_2025-06 = " %20.6f f845
* f846 = mwh_MN_2025-06; expected 0.699641348103605
scalar f846 = f844/f845
display "mwh_MN_2025-06 = " %20.6f f846
* f847 = sales_MN_2025-07; expected 2408032.69
quietly summarize value if role == "s_MN_2025-07"
assert r(N) == 1
scalar f847 = r(mean)
display "sales_MN_2025-07 = " %20.6f f847
* f848 = cust_MN_2025-07; expected 2606961.0
quietly summarize value if role == "c_MN_2025-07"
assert r(N) == 1
scalar f848 = r(mean)
display "cust_MN_2025-07 = " %20.6f f848
* f849 = mwh_MN_2025-07; expected 0.9236934077648266
scalar f849 = f847/f848
display "mwh_MN_2025-07 = " %20.6f f849
* f850 = sales_MN_2025-08; expected 2134848.72
quietly summarize value if role == "s_MN_2025-08"
assert r(N) == 1
scalar f850 = r(mean)
display "sales_MN_2025-08 = " %20.6f f850
* f851 = cust_MN_2025-08; expected 2610140.0
quietly summarize value if role == "c_MN_2025-08"
assert r(N) == 1
scalar f851 = r(mean)
display "cust_MN_2025-08 = " %20.6f f851
* f852 = mwh_MN_2025-08; expected 0.8179058288061177
scalar f852 = f850/f851
display "mwh_MN_2025-08 = " %20.6f f852
* f853 = sales_MN_2025-09; expected 1734306.91
quietly summarize value if role == "s_MN_2025-09"
assert r(N) == 1
scalar f853 = r(mean)
display "sales_MN_2025-09 = " %20.6f f853
* f854 = cust_MN_2025-09; expected 2612753.0
quietly summarize value if role == "c_MN_2025-09"
assert r(N) == 1
scalar f854 = r(mean)
display "cust_MN_2025-09 = " %20.6f f854
* f855 = mwh_MN_2025-09; expected 0.6637852525669284
scalar f855 = f853/f854
display "mwh_MN_2025-09 = " %20.6f f855
* f856 = sales_MN_2025-10; expected 1655459.39
quietly summarize value if role == "s_MN_2025-10"
assert r(N) == 1
scalar f856 = r(mean)
display "sales_MN_2025-10 = " %20.6f f856
* f857 = cust_MN_2025-10; expected 2618406.0
quietly summarize value if role == "c_MN_2025-10"
assert r(N) == 1
scalar f857 = r(mean)
display "cust_MN_2025-10 = " %20.6f f857
* f858 = mwh_MN_2025-10; expected 0.6322393815168464
scalar f858 = f856/f857
display "mwh_MN_2025-10 = " %20.6f f858
* f859 = sales_MN_2025-11; expected 1672358.52
quietly summarize value if role == "s_MN_2025-11"
assert r(N) == 1
scalar f859 = r(mean)
display "sales_MN_2025-11 = " %20.6f f859
* f860 = cust_MN_2025-11; expected 2610648.0
quietly summarize value if role == "c_MN_2025-11"
assert r(N) == 1
scalar f860 = r(mean)
display "cust_MN_2025-11 = " %20.6f f860
* f861 = mwh_MN_2025-11; expected 0.6405913474355792
scalar f861 = f859/f860
display "mwh_MN_2025-11 = " %20.6f f861
* f862 = sales_MN_2025-12; expected 2237234.59
quietly summarize value if role == "s_MN_2025-12"
assert r(N) == 1
scalar f862 = r(mean)
display "sales_MN_2025-12 = " %20.6f f862
* f863 = cust_MN_2025-12; expected 2618948.0
quietly summarize value if role == "c_MN_2025-12"
assert r(N) == 1
scalar f863 = r(mean)
display "cust_MN_2025-12 = " %20.6f f863
* f864 = mwh_MN_2025-12; expected 0.8542493359929253
scalar f864 = f862/f863
display "mwh_MN_2025-12 = " %20.6f f864
* f865 = sales_MO_2025-01; expected 4042408.19
quietly summarize value if role == "s_MO_2025-01"
assert r(N) == 1
scalar f865 = r(mean)
display "sales_MO_2025-01 = " %20.6f f865
* f866 = cust_MO_2025-01; expected 2943821.0
quietly summarize value if role == "c_MO_2025-01"
assert r(N) == 1
scalar f866 = r(mean)
display "cust_MO_2025-01 = " %20.6f f866
* f867 = mwh_MO_2025-01; expected 1.3731840998484621
scalar f867 = f865/f866
display "mwh_MO_2025-01 = " %20.6f f867
* f868 = sales_MO_2025-02; expected 3557932.96
quietly summarize value if role == "s_MO_2025-02"
assert r(N) == 1
scalar f868 = r(mean)
display "sales_MO_2025-02 = " %20.6f f868
* f869 = cust_MO_2025-02; expected 2945288.0
quietly summarize value if role == "c_MO_2025-02"
assert r(N) == 1
scalar f869 = r(mean)
display "cust_MO_2025-02 = " %20.6f f869
* f870 = mwh_MO_2025-02; expected 1.208008507147688
scalar f870 = f868/f869
display "mwh_MO_2025-02 = " %20.6f f870
* f871 = sales_MO_2025-03; expected 2662872.45
quietly summarize value if role == "s_MO_2025-03"
assert r(N) == 1
scalar f871 = r(mean)
display "sales_MO_2025-03 = " %20.6f f871
* f872 = cust_MO_2025-03; expected 2940157.0
quietly summarize value if role == "c_MO_2025-03"
assert r(N) == 1
scalar f872 = r(mean)
display "cust_MO_2025-03 = " %20.6f f872
* f873 = mwh_MO_2025-03; expected 0.9056905634631076
scalar f873 = f871/f872
display "mwh_MO_2025-03 = " %20.6f f873
* f874 = sales_MO_2025-04; expected 2171521.68
quietly summarize value if role == "s_MO_2025-04"
assert r(N) == 1
scalar f874 = r(mean)
display "sales_MO_2025-04 = " %20.6f f874
* f875 = cust_MO_2025-04; expected 2949908.0
quietly summarize value if role == "c_MO_2025-04"
assert r(N) == 1
scalar f875 = r(mean)
display "cust_MO_2025-04 = " %20.6f f875
* f876 = mwh_MO_2025-04; expected 0.7361320014047896
scalar f876 = f874/f875
display "mwh_MO_2025-04 = " %20.6f f876
* f877 = sales_MO_2025-05; expected 2186018.46
quietly summarize value if role == "s_MO_2025-05"
assert r(N) == 1
scalar f877 = r(mean)
display "sales_MO_2025-05 = " %20.6f f877
* f878 = cust_MO_2025-05; expected 2952178.0
quietly summarize value if role == "c_MO_2025-05"
assert r(N) == 1
scalar f878 = r(mean)
display "cust_MO_2025-05 = " %20.6f f878
* f879 = mwh_MO_2025-05; expected 0.7404765092077781
scalar f879 = f877/f878
display "mwh_MO_2025-05 = " %20.6f f879
* f880 = sales_MO_2025-06; expected 3228041.16
quietly summarize value if role == "s_MO_2025-06"
assert r(N) == 1
scalar f880 = r(mean)
display "sales_MO_2025-06 = " %20.6f f880
* f881 = cust_MO_2025-06; expected 2952855.0
quietly summarize value if role == "c_MO_2025-06"
assert r(N) == 1
scalar f881 = r(mean)
display "cust_MO_2025-06 = " %20.6f f881
* f882 = mwh_MO_2025-06; expected 1.0931932519544645
scalar f882 = f880/f881
display "mwh_MO_2025-06 = " %20.6f f882
* f883 = sales_MO_2025-07; expected 4173861.2
quietly summarize value if role == "s_MO_2025-07"
assert r(N) == 1
scalar f883 = r(mean)
display "sales_MO_2025-07 = " %20.6f f883
* f884 = cust_MO_2025-07; expected 2953483.0
quietly summarize value if role == "c_MO_2025-07"
assert r(N) == 1
scalar f884 = r(mean)
display "cust_MO_2025-07 = " %20.6f f884
* f885 = mwh_MO_2025-07; expected 1.4131996696781395
scalar f885 = f883/f884
display "mwh_MO_2025-07 = " %20.6f f885
* f886 = sales_MO_2025-08; expected 3724782.77
quietly summarize value if role == "s_MO_2025-08"
assert r(N) == 1
scalar f886 = r(mean)
display "sales_MO_2025-08 = " %20.6f f886
* f887 = cust_MO_2025-08; expected 2956006.0
quietly summarize value if role == "c_MO_2025-08"
assert r(N) == 1
scalar f887 = r(mean)
display "cust_MO_2025-08 = " %20.6f f887
* f888 = mwh_MO_2025-08; expected 1.2600728043177178
scalar f888 = f886/f887
display "mwh_MO_2025-08 = " %20.6f f888
* f889 = sales_MO_2025-09; expected 2903519.52
quietly summarize value if role == "s_MO_2025-09"
assert r(N) == 1
scalar f889 = r(mean)
display "sales_MO_2025-09 = " %20.6f f889
* f890 = cust_MO_2025-09; expected 2955657.0
quietly summarize value if role == "c_MO_2025-09"
assert r(N) == 1
scalar f890 = r(mean)
display "cust_MO_2025-09 = " %20.6f f890
* f891 = mwh_MO_2025-09; expected 0.9823601047076843
scalar f891 = f889/f890
display "mwh_MO_2025-09 = " %20.6f f891
* f892 = sales_MO_2025-10; expected 2325638.42
quietly summarize value if role == "s_MO_2025-10"
assert r(N) == 1
scalar f892 = r(mean)
display "sales_MO_2025-10 = " %20.6f f892
* f893 = cust_MO_2025-10; expected 2959029.0
quietly summarize value if role == "c_MO_2025-10"
assert r(N) == 1
scalar f893 = r(mean)
display "cust_MO_2025-10 = " %20.6f f893
* f894 = mwh_MO_2025-10; expected 0.7859464777127902
scalar f894 = f892/f893
display "mwh_MO_2025-10 = " %20.6f f894
* f895 = sales_MO_2025-11; expected 2402078.18
quietly summarize value if role == "s_MO_2025-11"
assert r(N) == 1
scalar f895 = r(mean)
display "sales_MO_2025-11 = " %20.6f f895
* f896 = cust_MO_2025-11; expected 2965153.0
quietly summarize value if role == "c_MO_2025-11"
assert r(N) == 1
scalar f896 = r(mean)
display "cust_MO_2025-11 = " %20.6f f896
* f897 = mwh_MO_2025-11; expected 0.8101026085331854
scalar f897 = f895/f896
display "mwh_MO_2025-11 = " %20.6f f897
* f898 = sales_MO_2025-12; expected 3391367.03
quietly summarize value if role == "s_MO_2025-12"
assert r(N) == 1
scalar f898 = r(mean)
display "sales_MO_2025-12 = " %20.6f f898
* f899 = cust_MO_2025-12; expected 2968527.0
quietly summarize value if role == "c_MO_2025-12"
assert r(N) == 1
scalar f899 = r(mean)
display "cust_MO_2025-12 = " %20.6f f899
* f900 = mwh_MO_2025-12; expected 1.142441025464818
scalar f900 = f898/f899
display "mwh_MO_2025-12 = " %20.6f f900
* f901 = sales_MS_2025-01; expected 1897672.09
quietly summarize value if role == "s_MS_2025-01"
assert r(N) == 1
scalar f901 = r(mean)
display "sales_MS_2025-01 = " %20.6f f901
* f902 = cust_MS_2025-01; expected 1339961.0
quietly summarize value if role == "c_MS_2025-01"
assert r(N) == 1
scalar f902 = r(mean)
display "cust_MS_2025-01 = " %20.6f f902
* f903 = mwh_MS_2025-01; expected 1.4162144196734086
scalar f903 = f901/f902
display "mwh_MS_2025-01 = " %20.6f f903
* f904 = sales_MS_2025-02; expected 1633091.92
quietly summarize value if role == "s_MS_2025-02"
assert r(N) == 1
scalar f904 = r(mean)
display "sales_MS_2025-02 = " %20.6f f904
* f905 = cust_MS_2025-02; expected 1338990.0
quietly summarize value if role == "c_MS_2025-02"
assert r(N) == 1
scalar f905 = r(mean)
display "cust_MS_2025-02 = " %20.6f f905
* f906 = mwh_MS_2025-02; expected 1.2196445977938595
scalar f906 = f904/f905
display "mwh_MS_2025-02 = " %20.6f f906
* f907 = sales_MS_2025-03; expected 1286712.69
quietly summarize value if role == "s_MS_2025-03"
assert r(N) == 1
scalar f907 = r(mean)
display "sales_MS_2025-03 = " %20.6f f907
* f908 = cust_MS_2025-03; expected 1342801.0
quietly summarize value if role == "c_MS_2025-03"
assert r(N) == 1
scalar f908 = r(mean)
display "cust_MS_2025-03 = " %20.6f f908
* f909 = mwh_MS_2025-03; expected 0.9582303632481656
scalar f909 = f907/f908
display "mwh_MS_2025-03 = " %20.6f f909
* f910 = sales_MS_2025-04; expected 1155785.4
quietly summarize value if role == "s_MS_2025-04"
assert r(N) == 1
scalar f910 = r(mean)
display "sales_MS_2025-04 = " %20.6f f910
* f911 = cust_MS_2025-04; expected 1343838.0
quietly summarize value if role == "c_MS_2025-04"
assert r(N) == 1
scalar f911 = r(mean)
display "cust_MS_2025-04 = " %20.6f f911
* f912 = mwh_MS_2025-04; expected 0.8600630433132564
scalar f912 = f910/f911
display "mwh_MS_2025-04 = " %20.6f f912
* f913 = sales_MS_2025-05; expected 1339912.67
quietly summarize value if role == "s_MS_2025-05"
assert r(N) == 1
scalar f913 = r(mean)
display "sales_MS_2025-05 = " %20.6f f913
* f914 = cust_MS_2025-05; expected 1345083.0
quietly summarize value if role == "c_MS_2025-05"
assert r(N) == 1
scalar f914 = r(mean)
display "cust_MS_2025-05 = " %20.6f f914
* f915 = mwh_MS_2025-05; expected 0.9961561256814635
scalar f915 = f913/f914
display "mwh_MS_2025-05 = " %20.6f f915
* f916 = sales_MS_2025-06; expected 1734350.61
quietly summarize value if role == "s_MS_2025-06"
assert r(N) == 1
scalar f916 = r(mean)
display "sales_MS_2025-06 = " %20.6f f916
* f917 = cust_MS_2025-06; expected 1347735.0
quietly summarize value if role == "c_MS_2025-06"
assert r(N) == 1
scalar f917 = r(mean)
display "cust_MS_2025-06 = " %20.6f f917
* f918 = mwh_MS_2025-06; expected 1.286863226079311
scalar f918 = f916/f917
display "mwh_MS_2025-06 = " %20.6f f918
* f919 = sales_MS_2025-07; expected 2109452.85
quietly summarize value if role == "s_MS_2025-07"
assert r(N) == 1
scalar f919 = r(mean)
display "sales_MS_2025-07 = " %20.6f f919
* f920 = cust_MS_2025-07; expected 1349807.0
quietly summarize value if role == "c_MS_2025-07"
assert r(N) == 1
scalar f920 = r(mean)
display "cust_MS_2025-07 = " %20.6f f920
* f921 = mwh_MS_2025-07; expected 1.5627810864812526
scalar f921 = f919/f920
display "mwh_MS_2025-07 = " %20.6f f921
* f922 = sales_MS_2025-08; expected 2094269.67
quietly summarize value if role == "s_MS_2025-08"
assert r(N) == 1
scalar f922 = r(mean)
display "sales_MS_2025-08 = " %20.6f f922
* f923 = cust_MS_2025-08; expected 1353274.0
quietly summarize value if role == "c_MS_2025-08"
assert r(N) == 1
scalar f923 = r(mean)
display "cust_MS_2025-08 = " %20.6f f923
* f924 = mwh_MS_2025-08; expected 1.5475577525320074
scalar f924 = f922/f923
display "mwh_MS_2025-08 = " %20.6f f924
* f925 = sales_MS_2025-09; expected 1794141.63
quietly summarize value if role == "s_MS_2025-09"
assert r(N) == 1
scalar f925 = r(mean)
display "sales_MS_2025-09 = " %20.6f f925
* f926 = cust_MS_2025-09; expected 1352893.0
quietly summarize value if role == "c_MS_2025-09"
assert r(N) == 1
scalar f926 = r(mean)
display "cust_MS_2025-09 = " %20.6f f926
* f927 = mwh_MS_2025-09; expected 1.3261519055830726
scalar f927 = f925/f926
display "mwh_MS_2025-09 = " %20.6f f927
* f928 = sales_MS_2025-10; expected 1447991.11
quietly summarize value if role == "s_MS_2025-10"
assert r(N) == 1
scalar f928 = r(mean)
display "sales_MS_2025-10 = " %20.6f f928
* f929 = cust_MS_2025-10; expected 1354313.0
quietly summarize value if role == "c_MS_2025-10"
assert r(N) == 1
scalar f929 = r(mean)
display "cust_MS_2025-10 = " %20.6f f929
* f930 = mwh_MS_2025-10; expected 1.0691702065918294
scalar f930 = f928/f929
display "mwh_MS_2025-10 = " %20.6f f930
* f931 = sales_MS_2025-11; expected 1165250.42
quietly summarize value if role == "s_MS_2025-11"
assert r(N) == 1
scalar f931 = r(mean)
display "sales_MS_2025-11 = " %20.6f f931
* f932 = cust_MS_2025-11; expected 1352665.0
quietly summarize value if role == "c_MS_2025-11"
assert r(N) == 1
scalar f932 = r(mean)
display "cust_MS_2025-11 = " %20.6f f932
* f933 = mwh_MS_2025-11; expected 0.8614478972990356
scalar f933 = f931/f932
display "mwh_MS_2025-11 = " %20.6f f933
* f934 = sales_MS_2025-12; expected 1489195.95
quietly summarize value if role == "s_MS_2025-12"
assert r(N) == 1
scalar f934 = r(mean)
display "sales_MS_2025-12 = " %20.6f f934
* f935 = cust_MS_2025-12; expected 1354031.0
quietly summarize value if role == "c_MS_2025-12"
assert r(N) == 1
scalar f935 = r(mean)
display "cust_MS_2025-12 = " %20.6f f935
* f936 = mwh_MS_2025-12; expected 1.0998241177639212
scalar f936 = f934/f935
display "mwh_MS_2025-12 = " %20.6f f936
* f937 = sales_MT_2025-01; expected 645949.45
quietly summarize value if role == "s_MT_2025-01"
assert r(N) == 1
scalar f937 = r(mean)
display "sales_MT_2025-01 = " %20.6f f937
* f938 = cust_MT_2025-01; expected 562802.0
quietly summarize value if role == "c_MT_2025-01"
assert r(N) == 1
scalar f938 = r(mean)
display "cust_MT_2025-01 = " %20.6f f938
* f939 = mwh_MT_2025-01; expected 1.1477383697996808
scalar f939 = f937/f938
display "mwh_MT_2025-01 = " %20.6f f939
* f940 = sales_MT_2025-02; expected 683074.98
quietly summarize value if role == "s_MT_2025-02"
assert r(N) == 1
scalar f940 = r(mean)
display "sales_MT_2025-02 = " %20.6f f940
* f941 = cust_MT_2025-02; expected 563442.0
quietly summarize value if role == "c_MT_2025-02"
assert r(N) == 1
scalar f941 = r(mean)
display "cust_MT_2025-02 = " %20.6f f941
* f942 = mwh_MT_2025-02; expected 1.2123252792656565
scalar f942 = f940/f941
display "mwh_MT_2025-02 = " %20.6f f942
* f943 = sales_MT_2025-03; expected 563467.83
quietly summarize value if role == "s_MT_2025-03"
assert r(N) == 1
scalar f943 = r(mean)
display "sales_MT_2025-03 = " %20.6f f943
* f944 = cust_MT_2025-03; expected 563806.0
quietly summarize value if role == "c_MT_2025-03"
assert r(N) == 1
scalar f944 = r(mean)
display "cust_MT_2025-03 = " %20.6f f944
* f945 = mwh_MT_2025-03; expected 0.9994002014877457
scalar f945 = f943/f944
display "mwh_MT_2025-03 = " %20.6f f945
* f946 = sales_MT_2025-04; expected 419740.09
quietly summarize value if role == "s_MT_2025-04"
assert r(N) == 1
scalar f946 = r(mean)
display "sales_MT_2025-04 = " %20.6f f946
* f947 = cust_MT_2025-04; expected 564160.0
quietly summarize value if role == "c_MT_2025-04"
assert r(N) == 1
scalar f947 = r(mean)
display "cust_MT_2025-04 = " %20.6f f947
* f948 = mwh_MT_2025-04; expected 0.744008951361316
scalar f948 = f946/f947
display "mwh_MT_2025-04 = " %20.6f f948
* f949 = sales_MT_2025-05; expected 386503.5
quietly summarize value if role == "s_MT_2025-05"
assert r(N) == 1
scalar f949 = r(mean)
display "sales_MT_2025-05 = " %20.6f f949
* f950 = cust_MT_2025-05; expected 564465.0
quietly summarize value if role == "c_MT_2025-05"
assert r(N) == 1
scalar f950 = r(mean)
display "cust_MT_2025-05 = " %20.6f f950
* f951 = mwh_MT_2025-05; expected 0.6847253594111238
scalar f951 = f949/f950
display "mwh_MT_2025-05 = " %20.6f f951
* f952 = sales_MT_2025-06; expected 379720.51
quietly summarize value if role == "s_MT_2025-06"
assert r(N) == 1
scalar f952 = r(mean)
display "sales_MT_2025-06 = " %20.6f f952
* f953 = cust_MT_2025-06; expected 564945.0
quietly summarize value if role == "c_MT_2025-06"
assert r(N) == 1
scalar f953 = r(mean)
display "cust_MT_2025-06 = " %20.6f f953
* f954 = mwh_MT_2025-06; expected 0.6721371283930294
scalar f954 = f952/f953
display "mwh_MT_2025-06 = " %20.6f f954
* f955 = sales_MT_2025-07; expected 466037.72
quietly summarize value if role == "s_MT_2025-07"
assert r(N) == 1
scalar f955 = r(mean)
display "sales_MT_2025-07 = " %20.6f f955
* f956 = cust_MT_2025-07; expected 565993.0
quietly summarize value if role == "c_MT_2025-07"
assert r(N) == 1
scalar f956 = r(mean)
display "cust_MT_2025-07 = " %20.6f f956
* f957 = mwh_MT_2025-07; expected 0.8233983812520649
scalar f957 = f955/f956
display "mwh_MT_2025-07 = " %20.6f f957
* f958 = sales_MT_2025-08; expected 464320.33
quietly summarize value if role == "s_MT_2025-08"
assert r(N) == 1
scalar f958 = r(mean)
display "sales_MT_2025-08 = " %20.6f f958
* f959 = cust_MT_2025-08; expected 566781.0
quietly summarize value if role == "c_MT_2025-08"
assert r(N) == 1
scalar f959 = r(mean)
display "cust_MT_2025-08 = " %20.6f f959
* f960 = mwh_MT_2025-08; expected 0.8192235272530307
scalar f960 = f958/f959
display "mwh_MT_2025-08 = " %20.6f f960
* f961 = sales_MT_2025-09; expected 401538.96
quietly summarize value if role == "s_MT_2025-09"
assert r(N) == 1
scalar f961 = r(mean)
display "sales_MT_2025-09 = " %20.6f f961
* f962 = cust_MT_2025-09; expected 567356.0
quietly summarize value if role == "c_MT_2025-09"
assert r(N) == 1
scalar f962 = r(mean)
display "cust_MT_2025-09 = " %20.6f f962
* f963 = mwh_MT_2025-09; expected 0.7077372231896728
scalar f963 = f961/f962
display "mwh_MT_2025-09 = " %20.6f f963
* f964 = sales_MT_2025-10; expected 376822.22
quietly summarize value if role == "s_MT_2025-10"
assert r(N) == 1
scalar f964 = r(mean)
display "sales_MT_2025-10 = " %20.6f f964
* f965 = cust_MT_2025-10; expected 568547.0
quietly summarize value if role == "c_MT_2025-10"
assert r(N) == 1
scalar f965 = r(mean)
display "cust_MT_2025-10 = " %20.6f f965
* f966 = mwh_MT_2025-10; expected 0.6627811245156513
scalar f966 = f964/f965
display "mwh_MT_2025-10 = " %20.6f f966
* f967 = sales_MT_2025-11; expected 438236.31
quietly summarize value if role == "s_MT_2025-11"
assert r(N) == 1
scalar f967 = r(mean)
display "sales_MT_2025-11 = " %20.6f f967
* f968 = cust_MT_2025-11; expected 568462.0
quietly summarize value if role == "c_MT_2025-11"
assert r(N) == 1
scalar f968 = r(mean)
display "cust_MT_2025-11 = " %20.6f f968
* f969 = mwh_MT_2025-11; expected 0.7709157516245589
scalar f969 = f967/f968
display "mwh_MT_2025-11 = " %20.6f f969
* f970 = sales_MT_2025-12; expected 564713.09
quietly summarize value if role == "s_MT_2025-12"
assert r(N) == 1
scalar f970 = r(mean)
display "sales_MT_2025-12 = " %20.6f f970
* f971 = cust_MT_2025-12; expected 570073.0
quietly summarize value if role == "c_MT_2025-12"
assert r(N) == 1
scalar f971 = r(mean)
display "cust_MT_2025-12 = " %20.6f f971
* f972 = mwh_MT_2025-12; expected 0.9905978532573898
scalar f972 = f970/f971
display "mwh_MT_2025-12 = " %20.6f f972
* f973 = sales_NC_2025-01; expected 7678323.23
quietly summarize value if role == "s_NC_2025-01"
assert r(N) == 1
scalar f973 = r(mean)
display "sales_NC_2025-01 = " %20.6f f973
* f974 = cust_NC_2025-01; expected 5114037.0
quietly summarize value if role == "c_NC_2025-01"
assert r(N) == 1
scalar f974 = r(mean)
display "cust_NC_2025-01 = " %20.6f f974
* f975 = mwh_NC_2025-01; expected 1.5014211336366945
scalar f975 = f973/f974
display "mwh_NC_2025-01 = " %20.6f f975
* f976 = sales_NC_2025-02; expected 5556078.55
quietly summarize value if role == "s_NC_2025-02"
assert r(N) == 1
scalar f976 = r(mean)
display "sales_NC_2025-02 = " %20.6f f976
* f977 = cust_NC_2025-02; expected 5116283.0
quietly summarize value if role == "c_NC_2025-02"
assert r(N) == 1
scalar f977 = r(mean)
display "cust_NC_2025-02 = " %20.6f f977
* f978 = mwh_NC_2025-02; expected 1.0859599732852931
scalar f978 = f976/f977
display "mwh_NC_2025-02 = " %20.6f f978
* f979 = sales_NC_2025-03; expected 4451923.82
quietly summarize value if role == "s_NC_2025-03"
assert r(N) == 1
scalar f979 = r(mean)
display "sales_NC_2025-03 = " %20.6f f979
* f980 = cust_NC_2025-03; expected 5128122.0
quietly summarize value if role == "c_NC_2025-03"
assert r(N) == 1
scalar f980 = r(mean)
display "cust_NC_2025-03 = " %20.6f f980
* f981 = mwh_NC_2025-03; expected 0.8681392174367147
scalar f981 = f979/f980
display "mwh_NC_2025-03 = " %20.6f f981
* f982 = sales_NC_2025-04; expected 3965787.41
quietly summarize value if role == "s_NC_2025-04"
assert r(N) == 1
scalar f982 = r(mean)
display "sales_NC_2025-04 = " %20.6f f982
* f983 = cust_NC_2025-04; expected 5135127.0
quietly summarize value if role == "c_NC_2025-04"
assert r(N) == 1
scalar f983 = r(mean)
display "cust_NC_2025-04 = " %20.6f f983
* f984 = mwh_NC_2025-04; expected 0.7722861401480431
scalar f984 = f982/f983
display "mwh_NC_2025-04 = " %20.6f f984
* f985 = sales_NC_2025-05; expected 4362511.25
quietly summarize value if role == "s_NC_2025-05"
assert r(N) == 1
scalar f985 = r(mean)
display "sales_NC_2025-05 = " %20.6f f985
* f986 = cust_NC_2025-05; expected 5140009.0
quietly summarize value if role == "c_NC_2025-05"
assert r(N) == 1
scalar f986 = r(mean)
display "cust_NC_2025-05 = " %20.6f f986
* f987 = mwh_NC_2025-05; expected 0.8487361111624513
scalar f987 = f985/f986
display "mwh_NC_2025-05 = " %20.6f f987
* f988 = sales_NC_2025-06; expected 5989280.54
quietly summarize value if role == "s_NC_2025-06"
assert r(N) == 1
scalar f988 = r(mean)
display "sales_NC_2025-06 = " %20.6f f988
* f989 = cust_NC_2025-06; expected 5162110.0
quietly summarize value if role == "c_NC_2025-06"
assert r(N) == 1
scalar f989 = r(mean)
display "cust_NC_2025-06 = " %20.6f f989
* f990 = mwh_NC_2025-06; expected 1.1602388441935565
scalar f990 = f988/f989
display "mwh_NC_2025-06 = " %20.6f f990
* f991 = sales_NC_2025-07; expected 7193707.94
quietly summarize value if role == "s_NC_2025-07"
assert r(N) == 1
scalar f991 = r(mean)
display "sales_NC_2025-07 = " %20.6f f991
* f992 = cust_NC_2025-07; expected 5171487.0
quietly summarize value if role == "c_NC_2025-07"
assert r(N) == 1
scalar f992 = r(mean)
display "cust_NC_2025-07 = " %20.6f f992
* f993 = mwh_NC_2025-07; expected 1.3910327803202445
scalar f993 = f991/f992
display "mwh_NC_2025-07 = " %20.6f f993
* f994 = sales_NC_2025-08; expected 5917955.6
quietly summarize value if role == "s_NC_2025-08"
assert r(N) == 1
scalar f994 = r(mean)
display "sales_NC_2025-08 = " %20.6f f994
* f995 = cust_NC_2025-08; expected 5181522.0
quietly summarize value if role == "c_NC_2025-08"
assert r(N) == 1
scalar f995 = r(mean)
display "cust_NC_2025-08 = " %20.6f f995
* f996 = mwh_NC_2025-08; expected 1.1421268885860176
scalar f996 = f994/f995
display "mwh_NC_2025-08 = " %20.6f f996
* f997 = sales_NC_2025-09; expected 4783398.11
quietly summarize value if role == "s_NC_2025-09"
assert r(N) == 1
scalar f997 = r(mean)
display "sales_NC_2025-09 = " %20.6f f997
* f998 = cust_NC_2025-09; expected 5198044.0
quietly summarize value if role == "c_NC_2025-09"
assert r(N) == 1
scalar f998 = r(mean)
display "cust_NC_2025-09 = " %20.6f f998
* f999 = mwh_NC_2025-09; expected 0.9202304001274326
scalar f999 = f997/f998
display "mwh_NC_2025-09 = " %20.6f f999
* f1000 = sales_NC_2025-10; expected 4127024.99
quietly summarize value if role == "s_NC_2025-10"
assert r(N) == 1
scalar f1000 = r(mean)
display "sales_NC_2025-10 = " %20.6f f1000
* f1001 = cust_NC_2025-10; expected 5206771.0
quietly summarize value if role == "c_NC_2025-10"
assert r(N) == 1
scalar f1001 = r(mean)
display "cust_NC_2025-10 = " %20.6f f1001
* f1002 = mwh_NC_2025-10; expected 0.7926265606841554
scalar f1002 = f1000/f1001
display "mwh_NC_2025-10 = " %20.6f f1002
* f1003 = sales_NC_2025-11; expected 4409811.27
quietly summarize value if role == "s_NC_2025-11"
assert r(N) == 1
scalar f1003 = r(mean)
display "sales_NC_2025-11 = " %20.6f f1003
* f1004 = cust_NC_2025-11; expected 5195752.0
quietly summarize value if role == "c_NC_2025-11"
assert r(N) == 1
scalar f1004 = r(mean)
display "cust_NC_2025-11 = " %20.6f f1004
* f1005 = mwh_NC_2025-11; expected 0.8487339792199473
scalar f1005 = f1003/f1004
display "mwh_NC_2025-11 = " %20.6f f1005
* f1006 = sales_NC_2025-12; expected 6248857.32
quietly summarize value if role == "s_NC_2025-12"
assert r(N) == 1
scalar f1006 = r(mean)
display "sales_NC_2025-12 = " %20.6f f1006
* f1007 = cust_NC_2025-12; expected 5205433.0
quietly summarize value if role == "c_NC_2025-12"
assert r(N) == 1
scalar f1007 = r(mean)
display "cust_NC_2025-12 = " %20.6f f1007
* f1008 = mwh_NC_2025-12; expected 1.2004490923233475
scalar f1008 = f1006/f1007
display "mwh_NC_2025-12 = " %20.6f f1008
* f1009 = sales_ND_2025-01; expected 646568.15
quietly summarize value if role == "s_ND_2025-01"
assert r(N) == 1
scalar f1009 = r(mean)
display "sales_ND_2025-01 = " %20.6f f1009
* f1010 = cust_ND_2025-01; expected 399388.0
quietly summarize value if role == "c_ND_2025-01"
assert r(N) == 1
scalar f1010 = r(mean)
display "cust_ND_2025-01 = " %20.6f f1010
* f1011 = mwh_ND_2025-01; expected 1.618897287850411
scalar f1011 = f1009/f1010
display "mwh_ND_2025-01 = " %20.6f f1011
* f1012 = sales_ND_2025-02; expected 598926.63
quietly summarize value if role == "s_ND_2025-02"
assert r(N) == 1
scalar f1012 = r(mean)
display "sales_ND_2025-02 = " %20.6f f1012
* f1013 = cust_ND_2025-02; expected 399335.0
quietly summarize value if role == "c_ND_2025-02"
assert r(N) == 1
scalar f1013 = r(mean)
display "cust_ND_2025-02 = " %20.6f f1013
* f1014 = mwh_ND_2025-02; expected 1.4998100091401956
scalar f1014 = f1012/f1013
display "mwh_ND_2025-02 = " %20.6f f1014
* f1015 = sales_ND_2025-03; expected 459801.82
quietly summarize value if role == "s_ND_2025-03"
assert r(N) == 1
scalar f1015 = r(mean)
display "sales_ND_2025-03 = " %20.6f f1015
* f1016 = cust_ND_2025-03; expected 399384.0
quietly summarize value if role == "c_ND_2025-03"
assert r(N) == 1
scalar f1016 = r(mean)
display "cust_ND_2025-03 = " %20.6f f1016
* f1017 = mwh_ND_2025-03; expected 1.1512775173767602
scalar f1017 = f1015/f1016
display "mwh_ND_2025-03 = " %20.6f f1017
* f1018 = sales_ND_2025-04; expected 354937.94
quietly summarize value if role == "s_ND_2025-04"
assert r(N) == 1
scalar f1018 = r(mean)
display "sales_ND_2025-04 = " %20.6f f1018
* f1019 = cust_ND_2025-04; expected 399778.0
quietly summarize value if role == "c_ND_2025-04"
assert r(N) == 1
scalar f1019 = r(mean)
display "cust_ND_2025-04 = " %20.6f f1019
* f1020 = mwh_ND_2025-04; expected 0.8878375998679267
scalar f1020 = f1018/f1019
display "mwh_ND_2025-04 = " %20.6f f1020
* f1021 = sales_ND_2025-05; expected 317960.73
quietly summarize value if role == "s_ND_2025-05"
assert r(N) == 1
scalar f1021 = r(mean)
display "sales_ND_2025-05 = " %20.6f f1021
* f1022 = cust_ND_2025-05; expected 399776.0
quietly summarize value if role == "c_ND_2025-05"
assert r(N) == 1
scalar f1022 = r(mean)
display "cust_ND_2025-05 = " %20.6f f1022
* f1023 = mwh_ND_2025-05; expected 0.795347219442888
scalar f1023 = f1021/f1022
display "mwh_ND_2025-05 = " %20.6f f1023
* f1024 = sales_ND_2025-06; expected 310022.74
quietly summarize value if role == "s_ND_2025-06"
assert r(N) == 1
scalar f1024 = r(mean)
display "sales_ND_2025-06 = " %20.6f f1024
* f1025 = cust_ND_2025-06; expected 399585.0
quietly summarize value if role == "c_ND_2025-06"
assert r(N) == 1
scalar f1025 = r(mean)
display "cust_ND_2025-06 = " %20.6f f1025
* f1026 = mwh_ND_2025-06; expected 0.7758618066243728
scalar f1026 = f1024/f1025
display "mwh_ND_2025-06 = " %20.6f f1026
* f1027 = sales_ND_2025-07; expected 377512.55
quietly summarize value if role == "s_ND_2025-07"
assert r(N) == 1
scalar f1027 = r(mean)
display "sales_ND_2025-07 = " %20.6f f1027
* f1028 = cust_ND_2025-07; expected 399796.0
quietly summarize value if role == "c_ND_2025-07"
assert r(N) == 1
scalar f1028 = r(mean)
display "cust_ND_2025-07 = " %20.6f f1028
* f1029 = mwh_ND_2025-07; expected 0.9442629491040431
scalar f1029 = f1027/f1028
display "mwh_ND_2025-07 = " %20.6f f1029
* f1030 = sales_ND_2025-08; expected 380187.77
quietly summarize value if role == "s_ND_2025-08"
assert r(N) == 1
scalar f1030 = r(mean)
display "sales_ND_2025-08 = " %20.6f f1030
* f1031 = cust_ND_2025-08; expected 400352.0
quietly summarize value if role == "c_ND_2025-08"
assert r(N) == 1
scalar f1031 = r(mean)
display "cust_ND_2025-08 = " %20.6f f1031
* f1032 = mwh_ND_2025-08; expected 0.9496337473023739
scalar f1032 = f1030/f1031
display "mwh_ND_2025-08 = " %20.6f f1032
* f1033 = sales_ND_2025-09; expected 323865.85
quietly summarize value if role == "s_ND_2025-09"
assert r(N) == 1
scalar f1033 = r(mean)
display "sales_ND_2025-09 = " %20.6f f1033
* f1034 = cust_ND_2025-09; expected 400690.0
quietly summarize value if role == "c_ND_2025-09"
assert r(N) == 1
scalar f1034 = r(mean)
display "cust_ND_2025-09 = " %20.6f f1034
* f1035 = mwh_ND_2025-09; expected 0.8082703586313609
scalar f1035 = f1033/f1034
display "mwh_ND_2025-09 = " %20.6f f1035
* f1036 = sales_ND_2025-10; expected 335375.54
quietly summarize value if role == "s_ND_2025-10"
assert r(N) == 1
scalar f1036 = r(mean)
display "sales_ND_2025-10 = " %20.6f f1036
* f1037 = cust_ND_2025-10; expected 401280.0
quietly summarize value if role == "c_ND_2025-10"
assert r(N) == 1
scalar f1037 = r(mean)
display "cust_ND_2025-10 = " %20.6f f1037
* f1038 = mwh_ND_2025-10; expected 0.835764403907496
scalar f1038 = f1036/f1037
display "mwh_ND_2025-10 = " %20.6f f1038
* f1039 = sales_ND_2025-11; expected 434711.67
quietly summarize value if role == "s_ND_2025-11"
assert r(N) == 1
scalar f1039 = r(mean)
display "sales_ND_2025-11 = " %20.6f f1039
* f1040 = cust_ND_2025-11; expected 401003.0
quietly summarize value if role == "c_ND_2025-11"
assert r(N) == 1
scalar f1040 = r(mean)
display "cust_ND_2025-11 = " %20.6f f1040
* f1041 = mwh_ND_2025-11; expected 1.0840608923125263
scalar f1041 = f1039/f1040
display "mwh_ND_2025-11 = " %20.6f f1041
* f1042 = sales_ND_2025-12; expected 597387.63
quietly summarize value if role == "s_ND_2025-12"
assert r(N) == 1
scalar f1042 = r(mean)
display "sales_ND_2025-12 = " %20.6f f1042
* f1043 = cust_ND_2025-12; expected 401557.0
quietly summarize value if role == "c_ND_2025-12"
assert r(N) == 1
scalar f1043 = r(mean)
display "cust_ND_2025-12 = " %20.6f f1043
* f1044 = mwh_ND_2025-12; expected 1.487678287266814
scalar f1044 = f1042/f1043
display "mwh_ND_2025-12 = " %20.6f f1044
* f1045 = sales_NE_2025-01; expected 1175274.08
quietly summarize value if role == "s_NE_2025-01"
assert r(N) == 1
scalar f1045 = r(mean)
display "sales_NE_2025-01 = " %20.6f f1045
* f1046 = cust_NE_2025-01; expected 911844.0
quietly summarize value if role == "c_NE_2025-01"
assert r(N) == 1
scalar f1046 = r(mean)
display "cust_NE_2025-01 = " %20.6f f1046
* f1047 = mwh_NE_2025-01; expected 1.2888981887252644
scalar f1047 = f1045/f1046
display "mwh_NE_2025-01 = " %20.6f f1047
* f1048 = sales_NE_2025-02; expected 1027194.03
quietly summarize value if role == "s_NE_2025-02"
assert r(N) == 1
scalar f1048 = r(mean)
display "sales_NE_2025-02 = " %20.6f f1048
* f1049 = cust_NE_2025-02; expected 912260.0
quietly summarize value if role == "c_NE_2025-02"
assert r(N) == 1
scalar f1049 = r(mean)
display "cust_NE_2025-02 = " %20.6f f1049
* f1050 = mwh_NE_2025-02; expected 1.1259882380023238
scalar f1050 = f1048/f1049
display "mwh_NE_2025-02 = " %20.6f f1050
* f1051 = sales_NE_2025-03; expected 897350.93
quietly summarize value if role == "s_NE_2025-03"
assert r(N) == 1
scalar f1051 = r(mean)
display "sales_NE_2025-03 = " %20.6f f1051
* f1052 = cust_NE_2025-03; expected 912429.0
quietly summarize value if role == "c_NE_2025-03"
assert r(N) == 1
scalar f1052 = r(mean)
display "cust_NE_2025-03 = " %20.6f f1052
* f1053 = mwh_NE_2025-03; expected 0.9834748018749953
scalar f1053 = f1051/f1052
display "mwh_NE_2025-03 = " %20.6f f1053
* f1054 = sales_NE_2025-04; expected 620859.58
quietly summarize value if role == "s_NE_2025-04"
assert r(N) == 1
scalar f1054 = r(mean)
display "sales_NE_2025-04 = " %20.6f f1054
* f1055 = cust_NE_2025-04; expected 913289.0
quietly summarize value if role == "c_NE_2025-04"
assert r(N) == 1
scalar f1055 = r(mean)
display "cust_NE_2025-04 = " %20.6f f1055
* f1056 = mwh_NE_2025-04; expected 0.6798062606688572
scalar f1056 = f1054/f1055
display "mwh_NE_2025-04 = " %20.6f f1056
* f1057 = sales_NE_2025-05; expected 672427.11
quietly summarize value if role == "s_NE_2025-05"
assert r(N) == 1
scalar f1057 = r(mean)
display "sales_NE_2025-05 = " %20.6f f1057
* f1058 = cust_NE_2025-05; expected 912876.0
quietly summarize value if role == "c_NE_2025-05"
assert r(N) == 1
scalar f1058 = r(mean)
display "cust_NE_2025-05 = " %20.6f f1058
* f1059 = mwh_NE_2025-05; expected 0.7366029011607271
scalar f1059 = f1057/f1058
display "mwh_NE_2025-05 = " %20.6f f1059
* f1060 = sales_NE_2025-06; expected 840091.27
quietly summarize value if role == "s_NE_2025-06"
assert r(N) == 1
scalar f1060 = r(mean)
display "sales_NE_2025-06 = " %20.6f f1060
* f1061 = cust_NE_2025-06; expected 914598.0
quietly summarize value if role == "c_NE_2025-06"
assert r(N) == 1
scalar f1061 = r(mean)
display "cust_NE_2025-06 = " %20.6f f1061
* f1062 = mwh_NE_2025-06; expected 0.9185360890795737
scalar f1062 = f1060/f1061
display "mwh_NE_2025-06 = " %20.6f f1062
* f1063 = sales_NE_2025-07; expected 1177694.95
quietly summarize value if role == "s_NE_2025-07"
assert r(N) == 1
scalar f1063 = r(mean)
display "sales_NE_2025-07 = " %20.6f f1063
* f1064 = cust_NE_2025-07; expected 916201.0
quietly summarize value if role == "c_NE_2025-07"
assert r(N) == 1
scalar f1064 = r(mean)
display "cust_NE_2025-07 = " %20.6f f1064
* f1065 = mwh_NE_2025-07; expected 1.2854111161197161
scalar f1065 = f1063/f1064
display "mwh_NE_2025-07 = " %20.6f f1065
* f1066 = sales_NE_2025-08; expected 1026804.26
quietly summarize value if role == "s_NE_2025-08"
assert r(N) == 1
scalar f1066 = r(mean)
display "sales_NE_2025-08 = " %20.6f f1066
* f1067 = cust_NE_2025-08; expected 916378.0
quietly summarize value if role == "c_NE_2025-08"
assert r(N) == 1
scalar f1067 = r(mean)
display "cust_NE_2025-08 = " %20.6f f1067
* f1068 = mwh_NE_2025-08; expected 1.120502958386168
scalar f1068 = f1066/f1067
display "mwh_NE_2025-08 = " %20.6f f1068
* f1069 = sales_NE_2025-09; expected 823589.69
quietly summarize value if role == "s_NE_2025-09"
assert r(N) == 1
scalar f1069 = r(mean)
display "sales_NE_2025-09 = " %20.6f f1069
* f1070 = cust_NE_2025-09; expected 918465.0
quietly summarize value if role == "c_NE_2025-09"
assert r(N) == 1
scalar f1070 = r(mean)
display "cust_NE_2025-09 = " %20.6f f1070
* f1071 = mwh_NE_2025-09; expected 0.8967023130984849
scalar f1071 = f1069/f1070
display "mwh_NE_2025-09 = " %20.6f f1071
* f1072 = sales_NE_2025-10; expected 708009.39
quietly summarize value if role == "s_NE_2025-10"
assert r(N) == 1
scalar f1072 = r(mean)
display "sales_NE_2025-10 = " %20.6f f1072
* f1073 = cust_NE_2025-10; expected 920841.0
quietly summarize value if role == "c_NE_2025-10"
assert r(N) == 1
scalar f1073 = r(mean)
display "cust_NE_2025-10 = " %20.6f f1073
* f1074 = mwh_NE_2025-10; expected 0.7688725740925958
scalar f1074 = f1072/f1073
display "mwh_NE_2025-10 = " %20.6f f1074
* f1075 = sales_NE_2025-11; expected 693688.87
quietly summarize value if role == "s_NE_2025-11"
assert r(N) == 1
scalar f1075 = r(mean)
display "sales_NE_2025-11 = " %20.6f f1075
* f1076 = cust_NE_2025-11; expected 918204.0
quietly summarize value if role == "c_NE_2025-11"
assert r(N) == 1
scalar f1076 = r(mean)
display "cust_NE_2025-11 = " %20.6f f1076
* f1077 = mwh_NE_2025-11; expected 0.7554844783947794
scalar f1077 = f1075/f1076
display "mwh_NE_2025-11 = " %20.6f f1077
* f1078 = sales_NE_2025-12; expected 1024439.86
quietly summarize value if role == "s_NE_2025-12"
assert r(N) == 1
scalar f1078 = r(mean)
display "sales_NE_2025-12 = " %20.6f f1078
* f1079 = cust_NE_2025-12; expected 921659.0
quietly summarize value if role == "c_NE_2025-12"
assert r(N) == 1
scalar f1079 = r(mean)
display "cust_NE_2025-12 = " %20.6f f1079
* f1080 = mwh_NE_2025-12; expected 1.1115172314272415
scalar f1080 = f1078/f1079
display "mwh_NE_2025-12 = " %20.6f f1080
* f1081 = sales_NH_2025-01; expected 529310.01
quietly summarize value if role == "s_NH_2025-01"
assert r(N) == 1
scalar f1081 = r(mean)
display "sales_NH_2025-01 = " %20.6f f1081
* f1082 = cust_NH_2025-01; expected 655454.0
quietly summarize value if role == "c_NH_2025-01"
assert r(N) == 1
scalar f1082 = r(mean)
display "cust_NH_2025-01 = " %20.6f f1082
* f1083 = mwh_NH_2025-01; expected 0.8075471505246745
scalar f1083 = f1081/f1082
display "mwh_NH_2025-01 = " %20.6f f1083
* f1084 = sales_NH_2025-02; expected 463186.36
quietly summarize value if role == "s_NH_2025-02"
assert r(N) == 1
scalar f1084 = r(mean)
display "sales_NH_2025-02 = " %20.6f f1084
* f1085 = cust_NH_2025-02; expected 656336.0
quietly summarize value if role == "c_NH_2025-02"
assert r(N) == 1
scalar f1085 = r(mean)
display "cust_NH_2025-02 = " %20.6f f1085
* f1086 = mwh_NH_2025-02; expected 0.7057153043563053
scalar f1086 = f1084/f1085
display "mwh_NH_2025-02 = " %20.6f f1086
* f1087 = sales_NH_2025-03; expected 417665.08
quietly summarize value if role == "s_NH_2025-03"
assert r(N) == 1
scalar f1087 = r(mean)
display "sales_NH_2025-03 = " %20.6f f1087
* f1088 = cust_NH_2025-03; expected 656074.0
quietly summarize value if role == "c_NH_2025-03"
assert r(N) == 1
scalar f1088 = r(mean)
display "cust_NH_2025-03 = " %20.6f f1088
* f1089 = mwh_NH_2025-03; expected 0.6366127601459591
scalar f1089 = f1087/f1088
display "mwh_NH_2025-03 = " %20.6f f1089
* f1090 = sales_NH_2025-04; expected 352208.61
quietly summarize value if role == "s_NH_2025-04"
assert r(N) == 1
scalar f1090 = r(mean)
display "sales_NH_2025-04 = " %20.6f f1090
* f1091 = cust_NH_2025-04; expected 655880.0
quietly summarize value if role == "c_NH_2025-04"
assert r(N) == 1
scalar f1091 = r(mean)
display "cust_NH_2025-04 = " %20.6f f1091
* f1092 = mwh_NH_2025-04; expected 0.5370016009026041
scalar f1092 = f1090/f1091
display "mwh_NH_2025-04 = " %20.6f f1092
* f1093 = sales_NH_2025-05; expected 325912.81
quietly summarize value if role == "s_NH_2025-05"
assert r(N) == 1
scalar f1093 = r(mean)
display "sales_NH_2025-05 = " %20.6f f1093
* f1094 = cust_NH_2025-05; expected 656543.0
quietly summarize value if role == "c_NH_2025-05"
assert r(N) == 1
scalar f1094 = r(mean)
display "cust_NH_2025-05 = " %20.6f f1094
* f1095 = mwh_NH_2025-05; expected 0.4964074097203077
scalar f1095 = f1093/f1094
display "mwh_NH_2025-05 = " %20.6f f1095
* f1096 = sales_NH_2025-06; expected 391161.4
quietly summarize value if role == "s_NH_2025-06"
assert r(N) == 1
scalar f1096 = r(mean)
display "sales_NH_2025-06 = " %20.6f f1096
* f1097 = cust_NH_2025-06; expected 657513.0
quietly summarize value if role == "c_NH_2025-06"
assert r(N) == 1
scalar f1097 = r(mean)
display "cust_NH_2025-06 = " %20.6f f1097
* f1098 = mwh_NH_2025-06; expected 0.5949105188794747
scalar f1098 = f1096/f1097
display "mwh_NH_2025-06 = " %20.6f f1098
* f1099 = sales_NH_2025-07; expected 539500.86
quietly summarize value if role == "s_NH_2025-07"
assert r(N) == 1
scalar f1099 = r(mean)
display "sales_NH_2025-07 = " %20.6f f1099
* f1100 = cust_NH_2025-07; expected 658231.0
quietly summarize value if role == "c_NH_2025-07"
assert r(N) == 1
scalar f1100 = r(mean)
display "cust_NH_2025-07 = " %20.6f f1100
* f1101 = mwh_NH_2025-07; expected 0.8196223818082101
scalar f1101 = f1099/f1100
display "mwh_NH_2025-07 = " %20.6f f1101
* f1102 = sales_NH_2025-08; expected 471309.36
quietly summarize value if role == "s_NH_2025-08"
assert r(N) == 1
scalar f1102 = r(mean)
display "sales_NH_2025-08 = " %20.6f f1102
* f1103 = cust_NH_2025-08; expected 659190.0
quietly summarize value if role == "c_NH_2025-08"
assert r(N) == 1
scalar f1103 = r(mean)
display "cust_NH_2025-08 = " %20.6f f1103
* f1104 = mwh_NH_2025-08; expected 0.7149825695171347
scalar f1104 = f1102/f1103
display "mwh_NH_2025-08 = " %20.6f f1104
* f1105 = sales_NH_2025-09; expected 336546.13
quietly summarize value if role == "s_NH_2025-09"
assert r(N) == 1
scalar f1105 = r(mean)
display "sales_NH_2025-09 = " %20.6f f1105
* f1106 = cust_NH_2025-09; expected 661049.0
quietly summarize value if role == "c_NH_2025-09"
assert r(N) == 1
scalar f1106 = r(mean)
display "cust_NH_2025-09 = " %20.6f f1106
* f1107 = mwh_NH_2025-09; expected 0.5091092037050203
scalar f1107 = f1105/f1106
display "mwh_NH_2025-09 = " %20.6f f1107
* f1108 = sales_NH_2025-10; expected 347322.71
quietly summarize value if role == "s_NH_2025-10"
assert r(N) == 1
scalar f1108 = r(mean)
display "sales_NH_2025-10 = " %20.6f f1108
* f1109 = cust_NH_2025-10; expected 659489.0
quietly summarize value if role == "c_NH_2025-10"
assert r(N) == 1
scalar f1109 = r(mean)
display "cust_NH_2025-10 = " %20.6f f1109
* f1110 = mwh_NH_2025-10; expected 0.5266542883960157
scalar f1110 = f1108/f1109
display "mwh_NH_2025-10 = " %20.6f f1110
* f1111 = sales_NH_2025-11; expected 387420.15
quietly summarize value if role == "s_NH_2025-11"
assert r(N) == 1
scalar f1111 = r(mean)
display "sales_NH_2025-11 = " %20.6f f1111
* f1112 = cust_NH_2025-11; expected 670356.0
quietly summarize value if role == "c_NH_2025-11"
assert r(N) == 1
scalar f1112 = r(mean)
display "cust_NH_2025-11 = " %20.6f f1112
* f1113 = mwh_NH_2025-11; expected 0.5779319495909636
scalar f1113 = f1111/f1112
display "mwh_NH_2025-11 = " %20.6f f1113
* f1114 = sales_NH_2025-12; expected 491654.54
quietly summarize value if role == "s_NH_2025-12"
assert r(N) == 1
scalar f1114 = r(mean)
display "sales_NH_2025-12 = " %20.6f f1114
* f1115 = cust_NH_2025-12; expected 651134.0
quietly summarize value if role == "c_NH_2025-12"
assert r(N) == 1
scalar f1115 = r(mean)
display "cust_NH_2025-12 = " %20.6f f1115
* f1116 = mwh_NH_2025-12; expected 0.7550742857844929
scalar f1116 = f1114/f1115
display "mwh_NH_2025-12 = " %20.6f f1116
* f1117 = sales_NJ_2025-01; expected 2742962.71
quietly summarize value if role == "s_NJ_2025-01"
assert r(N) == 1
scalar f1117 = r(mean)
display "sales_NJ_2025-01 = " %20.6f f1117
* f1118 = cust_NJ_2025-01; expected 3746937.0
quietly summarize value if role == "c_NJ_2025-01"
assert r(N) == 1
scalar f1118 = r(mean)
display "cust_NJ_2025-01 = " %20.6f f1118
* f1119 = mwh_NJ_2025-01; expected 0.7320546649169708
scalar f1119 = f1117/f1118
display "mwh_NJ_2025-01 = " %20.6f f1119
* f1120 = sales_NJ_2025-02; expected 2256351.78
quietly summarize value if role == "s_NJ_2025-02"
assert r(N) == 1
scalar f1120 = r(mean)
display "sales_NJ_2025-02 = " %20.6f f1120
* f1121 = cust_NJ_2025-02; expected 3751399.0
quietly summarize value if role == "c_NJ_2025-02"
assert r(N) == 1
scalar f1121 = r(mean)
display "cust_NJ_2025-02 = " %20.6f f1121
* f1122 = mwh_NJ_2025-02; expected 0.60146941980845
scalar f1122 = f1120/f1121
display "mwh_NJ_2025-02 = " %20.6f f1122
* f1123 = sales_NJ_2025-03; expected 2058992.55
quietly summarize value if role == "s_NJ_2025-03"
assert r(N) == 1
scalar f1123 = r(mean)
display "sales_NJ_2025-03 = " %20.6f f1123
* f1124 = cust_NJ_2025-03; expected 3753400.0
quietly summarize value if role == "c_NJ_2025-03"
assert r(N) == 1
scalar f1124 = r(mean)
display "cust_NJ_2025-03 = " %20.6f f1124
* f1125 = mwh_NJ_2025-03; expected 0.5485673123035115
scalar f1125 = f1123/f1124
display "mwh_NJ_2025-03 = " %20.6f f1125
* f1126 = sales_NJ_2025-04; expected 1831395.83
quietly summarize value if role == "s_NJ_2025-04"
assert r(N) == 1
scalar f1126 = r(mean)
display "sales_NJ_2025-04 = " %20.6f f1126
* f1127 = cust_NJ_2025-04; expected 3756796.0
quietly summarize value if role == "c_NJ_2025-04"
assert r(N) == 1
scalar f1127 = r(mean)
display "cust_NJ_2025-04 = " %20.6f f1127
* f1128 = mwh_NJ_2025-04; expected 0.4874887617001296
scalar f1128 = f1126/f1127
display "mwh_NJ_2025-04 = " %20.6f f1128
* f1129 = sales_NJ_2025-05; expected 1941939.44
quietly summarize value if role == "s_NJ_2025-05"
assert r(N) == 1
scalar f1129 = r(mean)
display "sales_NJ_2025-05 = " %20.6f f1129
* f1130 = cust_NJ_2025-05; expected 3757109.0
quietly summarize value if role == "c_NJ_2025-05"
assert r(N) == 1
scalar f1130 = r(mean)
display "cust_NJ_2025-05 = " %20.6f f1130
* f1131 = mwh_NJ_2025-05; expected 0.5168706683782663
scalar f1131 = f1129/f1130
display "mwh_NJ_2025-05 = " %20.6f f1131
* f1132 = sales_NJ_2025-06; expected 3190690.12
quietly summarize value if role == "s_NJ_2025-06"
assert r(N) == 1
scalar f1132 = r(mean)
display "sales_NJ_2025-06 = " %20.6f f1132
* f1133 = cust_NJ_2025-06; expected 3768065.0
quietly summarize value if role == "c_NJ_2025-06"
assert r(N) == 1
scalar f1133 = r(mean)
display "cust_NJ_2025-06 = " %20.6f f1133
* f1134 = mwh_NJ_2025-06; expected 0.8467715180072531
scalar f1134 = f1132/f1133
display "mwh_NJ_2025-06 = " %20.6f f1134
* f1135 = sales_NJ_2025-07; expected 4312585.41
quietly summarize value if role == "s_NJ_2025-07"
assert r(N) == 1
scalar f1135 = r(mean)
display "sales_NJ_2025-07 = " %20.6f f1135
* f1136 = cust_NJ_2025-07; expected 3766232.0
quietly summarize value if role == "c_NJ_2025-07"
assert r(N) == 1
scalar f1136 = r(mean)
display "cust_NJ_2025-07 = " %20.6f f1136
* f1137 = mwh_NJ_2025-07; expected 1.1450663182724803
scalar f1137 = f1135/f1136
display "mwh_NJ_2025-07 = " %20.6f f1137
* f1138 = sales_NJ_2025-08; expected 3193097.51
quietly summarize value if role == "s_NJ_2025-08"
assert r(N) == 1
scalar f1138 = r(mean)
display "sales_NJ_2025-08 = " %20.6f f1138
* f1139 = cust_NJ_2025-08; expected 3773119.0
quietly summarize value if role == "c_NJ_2025-08"
assert r(N) == 1
scalar f1139 = r(mean)
display "cust_NJ_2025-08 = " %20.6f f1139
* f1140 = mwh_NJ_2025-08; expected 0.8462753255330668
scalar f1140 = f1138/f1139
display "mwh_NJ_2025-08 = " %20.6f f1140
* f1141 = sales_NJ_2025-09; expected 2370880.45
quietly summarize value if role == "s_NJ_2025-09"
assert r(N) == 1
scalar f1141 = r(mean)
display "sales_NJ_2025-09 = " %20.6f f1141
* f1142 = cust_NJ_2025-09; expected 3832736.0
quietly summarize value if role == "c_NJ_2025-09"
assert r(N) == 1
scalar f1142 = r(mean)
display "cust_NJ_2025-09 = " %20.6f f1142
* f1143 = mwh_NJ_2025-09; expected 0.6185869441568634
scalar f1143 = f1141/f1142
display "mwh_NJ_2025-09 = " %20.6f f1143
* f1144 = sales_NJ_2025-10; expected 1848658.61
quietly summarize value if role == "s_NJ_2025-10"
assert r(N) == 1
scalar f1144 = r(mean)
display "sales_NJ_2025-10 = " %20.6f f1144
* f1145 = cust_NJ_2025-10; expected 3830427.0
quietly summarize value if role == "c_NJ_2025-10"
assert r(N) == 1
scalar f1145 = r(mean)
display "cust_NJ_2025-10 = " %20.6f f1145
* f1146 = mwh_NJ_2025-10; expected 0.4826246812692162
scalar f1146 = f1144/f1145
display "mwh_NJ_2025-10 = " %20.6f f1146
* f1147 = sales_NJ_2025-11; expected 1966791.62
quietly summarize value if role == "s_NJ_2025-11"
assert r(N) == 1
scalar f1147 = r(mean)
display "sales_NJ_2025-11 = " %20.6f f1147
* f1148 = cust_NJ_2025-11; expected 3811830.0
quietly summarize value if role == "c_NJ_2025-11"
assert r(N) == 1
scalar f1148 = r(mean)
display "cust_NJ_2025-11 = " %20.6f f1148
* f1149 = mwh_NJ_2025-11; expected 0.5159704446420749
scalar f1149 = f1147/f1148
display "mwh_NJ_2025-11 = " %20.6f f1149
* f1150 = sales_NJ_2025-12; expected 2689341.97
quietly summarize value if role == "s_NJ_2025-12"
assert r(N) == 1
scalar f1150 = r(mean)
display "sales_NJ_2025-12 = " %20.6f f1150
* f1151 = cust_NJ_2025-12; expected 3846897.0
quietly summarize value if role == "c_NJ_2025-12"
assert r(N) == 1
scalar f1151 = r(mean)
display "cust_NJ_2025-12 = " %20.6f f1151
* f1152 = mwh_NJ_2025-12; expected 0.6990938332895319
scalar f1152 = f1150/f1151
display "mwh_NJ_2025-12 = " %20.6f f1152
* f1153 = sales_NM_2025-01; expected 678563.97
quietly summarize value if role == "s_NM_2025-01"
assert r(N) == 1
scalar f1153 = r(mean)
display "sales_NM_2025-01 = " %20.6f f1153
* f1154 = cust_NM_2025-01; expected 941965.0
quietly summarize value if role == "c_NM_2025-01"
assert r(N) == 1
scalar f1154 = r(mean)
display "cust_NM_2025-01 = " %20.6f f1154
* f1155 = mwh_NM_2025-01; expected 0.7203706825625156
scalar f1155 = f1153/f1154
display "mwh_NM_2025-01 = " %20.6f f1155
* f1156 = sales_NM_2025-02; expected 542809.15
quietly summarize value if role == "s_NM_2025-02"
assert r(N) == 1
scalar f1156 = r(mean)
display "sales_NM_2025-02 = " %20.6f f1156
* f1157 = cust_NM_2025-02; expected 941862.0
quietly summarize value if role == "c_NM_2025-02"
assert r(N) == 1
scalar f1157 = r(mean)
display "cust_NM_2025-02 = " %20.6f f1157
* f1158 = mwh_NM_2025-02; expected 0.576314948474405
scalar f1158 = f1156/f1157
display "mwh_NM_2025-02 = " %20.6f f1158
* f1159 = sales_NM_2025-03; expected 497471.23
quietly summarize value if role == "s_NM_2025-03"
assert r(N) == 1
scalar f1159 = r(mean)
display "sales_NM_2025-03 = " %20.6f f1159
* f1160 = cust_NM_2025-03; expected 943363.0
quietly summarize value if role == "c_NM_2025-03"
assert r(N) == 1
scalar f1160 = r(mean)
display "cust_NM_2025-03 = " %20.6f f1160
* f1161 = mwh_NM_2025-03; expected 0.5273380766470595
scalar f1161 = f1159/f1160
display "mwh_NM_2025-03 = " %20.6f f1161
* f1162 = sales_NM_2025-04; expected 469664.69
quietly summarize value if role == "s_NM_2025-04"
assert r(N) == 1
scalar f1162 = r(mean)
display "sales_NM_2025-04 = " %20.6f f1162
* f1163 = cust_NM_2025-04; expected 943686.0
quietly summarize value if role == "c_NM_2025-04"
assert r(N) == 1
scalar f1163 = r(mean)
display "cust_NM_2025-04 = " %20.6f f1163
* f1164 = mwh_NM_2025-04; expected 0.4976917004172998
scalar f1164 = f1162/f1163
display "mwh_NM_2025-04 = " %20.6f f1164
* f1165 = sales_NM_2025-05; expected 503681.36
quietly summarize value if role == "s_NM_2025-05"
assert r(N) == 1
scalar f1165 = r(mean)
display "sales_NM_2025-05 = " %20.6f f1165
* f1166 = cust_NM_2025-05; expected 944202.0
quietly summarize value if role == "c_NM_2025-05"
assert r(N) == 1
scalar f1166 = r(mean)
display "cust_NM_2025-05 = " %20.6f f1166
* f1167 = mwh_NM_2025-05; expected 0.5334466141778984
scalar f1167 = f1165/f1166
display "mwh_NM_2025-05 = " %20.6f f1167
* f1168 = sales_NM_2025-06; expected 724290.12
quietly summarize value if role == "s_NM_2025-06"
assert r(N) == 1
scalar f1168 = r(mean)
display "sales_NM_2025-06 = " %20.6f f1168
* f1169 = cust_NM_2025-06; expected 944417.0
quietly summarize value if role == "c_NM_2025-06"
assert r(N) == 1
scalar f1169 = r(mean)
display "cust_NM_2025-06 = " %20.6f f1169
* f1170 = mwh_NM_2025-06; expected 0.766917706902777
scalar f1170 = f1168/f1169
display "mwh_NM_2025-06 = " %20.6f f1170
* f1171 = sales_NM_2025-07; expected 822778.85
quietly summarize value if role == "s_NM_2025-07"
assert r(N) == 1
scalar f1171 = r(mean)
display "sales_NM_2025-07 = " %20.6f f1171
* f1172 = cust_NM_2025-07; expected 945772.0
quietly summarize value if role == "c_NM_2025-07"
assert r(N) == 1
scalar f1172 = r(mean)
display "cust_NM_2025-07 = " %20.6f f1172
* f1173 = mwh_NM_2025-07; expected 0.8699547565375164
scalar f1173 = f1171/f1172
display "mwh_NM_2025-07 = " %20.6f f1173
* f1174 = sales_NM_2025-08; expected 802401.93
quietly summarize value if role == "s_NM_2025-08"
assert r(N) == 1
scalar f1174 = r(mean)
display "sales_NM_2025-08 = " %20.6f f1174
* f1175 = cust_NM_2025-08; expected 945329.0
quietly summarize value if role == "c_NM_2025-08"
assert r(N) == 1
scalar f1175 = r(mean)
display "cust_NM_2025-08 = " %20.6f f1175
* f1176 = mwh_NM_2025-08; expected 0.8488070608222111
scalar f1176 = f1174/f1175
display "mwh_NM_2025-08 = " %20.6f f1176
* f1177 = sales_NM_2025-09; expected 622817.06
quietly summarize value if role == "s_NM_2025-09"
assert r(N) == 1
scalar f1177 = r(mean)
display "sales_NM_2025-09 = " %20.6f f1177
* f1178 = cust_NM_2025-09; expected 949357.0
quietly summarize value if role == "c_NM_2025-09"
assert r(N) == 1
scalar f1178 = r(mean)
display "cust_NM_2025-09 = " %20.6f f1178
* f1179 = mwh_NM_2025-09; expected 0.6560409413950706
scalar f1179 = f1177/f1178
display "mwh_NM_2025-09 = " %20.6f f1179
* f1180 = sales_NM_2025-10; expected 524809.07
quietly summarize value if role == "s_NM_2025-10"
assert r(N) == 1
scalar f1180 = r(mean)
display "sales_NM_2025-10 = " %20.6f f1180
* f1181 = cust_NM_2025-10; expected 952052.0
quietly summarize value if role == "c_NM_2025-10"
assert r(N) == 1
scalar f1181 = r(mean)
display "cust_NM_2025-10 = " %20.6f f1181
* f1182 = mwh_NM_2025-10; expected 0.551239921768979
scalar f1182 = f1180/f1181
display "mwh_NM_2025-10 = " %20.6f f1182
* f1183 = sales_NM_2025-11; expected 470962.82
quietly summarize value if role == "s_NM_2025-11"
assert r(N) == 1
scalar f1183 = r(mean)
display "sales_NM_2025-11 = " %20.6f f1183
* f1184 = cust_NM_2025-11; expected 951876.0
quietly summarize value if role == "c_NM_2025-11"
assert r(N) == 1
scalar f1184 = r(mean)
display "cust_NM_2025-11 = " %20.6f f1184
* f1185 = mwh_NM_2025-11; expected 0.494773289798251
scalar f1185 = f1183/f1184
display "mwh_NM_2025-11 = " %20.6f f1185
* f1186 = sales_NM_2025-12; expected 579113.76
quietly summarize value if role == "s_NM_2025-12"
assert r(N) == 1
scalar f1186 = r(mean)
display "sales_NM_2025-12 = " %20.6f f1186
* f1187 = cust_NM_2025-12; expected 951794.0
quietly summarize value if role == "c_NM_2025-12"
assert r(N) == 1
scalar f1187 = r(mean)
display "cust_NM_2025-12 = " %20.6f f1187
* f1188 = mwh_NM_2025-12; expected 0.6084444323036288
scalar f1188 = f1186/f1187
display "mwh_NM_2025-12 = " %20.6f f1188
* f1189 = sales_NV_2025-01; expected 975084.51
quietly summarize value if role == "s_NV_2025-01"
assert r(N) == 1
scalar f1189 = r(mean)
display "sales_NV_2025-01 = " %20.6f f1189
* f1190 = cust_NV_2025-01; expected 1325864.0
quietly summarize value if role == "c_NV_2025-01"
assert r(N) == 1
scalar f1190 = r(mean)
display "cust_NV_2025-01 = " %20.6f f1190
* f1191 = mwh_NV_2025-01; expected 0.7354332797330646
scalar f1191 = f1189/f1190
display "mwh_NV_2025-01 = " %20.6f f1191
* f1192 = sales_NV_2025-02; expected 765855.8
quietly summarize value if role == "s_NV_2025-02"
assert r(N) == 1
scalar f1192 = r(mean)
display "sales_NV_2025-02 = " %20.6f f1192
* f1193 = cust_NV_2025-02; expected 1324245.0
quietly summarize value if role == "c_NV_2025-02"
assert r(N) == 1
scalar f1193 = r(mean)
display "cust_NV_2025-02 = " %20.6f f1193
* f1194 = mwh_NV_2025-02; expected 0.5783339185724696
scalar f1194 = f1192/f1193
display "mwh_NV_2025-02 = " %20.6f f1194
* f1195 = sales_NV_2025-03; expected 801423.98
quietly summarize value if role == "s_NV_2025-03"
assert r(N) == 1
scalar f1195 = r(mean)
display "sales_NV_2025-03 = " %20.6f f1195
* f1196 = cust_NV_2025-03; expected 1326370.0
quietly summarize value if role == "c_NV_2025-03"
assert r(N) == 1
scalar f1196 = r(mean)
display "cust_NV_2025-03 = " %20.6f f1196
* f1197 = mwh_NV_2025-03; expected 0.6042235424504474
scalar f1197 = f1195/f1196
display "mwh_NV_2025-03 = " %20.6f f1197
* f1198 = sales_NV_2025-04; expected 840654.89
quietly summarize value if role == "s_NV_2025-04"
assert r(N) == 1
scalar f1198 = r(mean)
display "sales_NV_2025-04 = " %20.6f f1198
* f1199 = cust_NV_2025-04; expected 1328327.0
quietly summarize value if role == "c_NV_2025-04"
assert r(N) == 1
scalar f1199 = r(mean)
display "cust_NV_2025-04 = " %20.6f f1199
* f1200 = mwh_NV_2025-04; expected 0.6328674264695365
scalar f1200 = f1198/f1199
display "mwh_NV_2025-04 = " %20.6f f1200
* f1201 = sales_NV_2025-05; expected 1108716.26
quietly summarize value if role == "s_NV_2025-05"
assert r(N) == 1
scalar f1201 = r(mean)
display "sales_NV_2025-05 = " %20.6f f1201
* f1202 = cust_NV_2025-05; expected 1330413.0
quietly summarize value if role == "c_NV_2025-05"
assert r(N) == 1
scalar f1202 = r(mean)
display "cust_NV_2025-05 = " %20.6f f1202
* f1203 = mwh_NV_2025-05; expected 0.8333624671436614
scalar f1203 = f1201/f1202
display "mwh_NV_2025-05 = " %20.6f f1203
* f1204 = sales_NV_2025-06; expected 1639505.35
quietly summarize value if role == "s_NV_2025-06"
assert r(N) == 1
scalar f1204 = r(mean)
display "sales_NV_2025-06 = " %20.6f f1204
* f1205 = cust_NV_2025-06; expected 1335399.0
quietly summarize value if role == "c_NV_2025-06"
assert r(N) == 1
scalar f1205 = r(mean)
display "cust_NV_2025-06 = " %20.6f f1205
* f1206 = mwh_NV_2025-06; expected 1.227726956512623
scalar f1206 = f1204/f1205
display "mwh_NV_2025-06 = " %20.6f f1206
* f1207 = sales_NV_2025-07; expected 1902090.52
quietly summarize value if role == "s_NV_2025-07"
assert r(N) == 1
scalar f1207 = r(mean)
display "sales_NV_2025-07 = " %20.6f f1207
* f1208 = cust_NV_2025-07; expected 1338742.0
quietly summarize value if role == "c_NV_2025-07"
assert r(N) == 1
scalar f1208 = r(mean)
display "cust_NV_2025-07 = " %20.6f f1208
* f1209 = mwh_NV_2025-07; expected 1.4208043969637167
scalar f1209 = f1207/f1208
display "mwh_NV_2025-07 = " %20.6f f1209
* f1210 = sales_NV_2025-08; expected 1945168.43
quietly summarize value if role == "s_NV_2025-08"
assert r(N) == 1
scalar f1210 = r(mean)
display "sales_NV_2025-08 = " %20.6f f1210
* f1211 = cust_NV_2025-08; expected 1335168.0
quietly summarize value if role == "c_NV_2025-08"
assert r(N) == 1
scalar f1211 = r(mean)
display "cust_NV_2025-08 = " %20.6f f1211
* f1212 = mwh_NV_2025-08; expected 1.4568716670860895
scalar f1212 = f1210/f1211
display "mwh_NV_2025-08 = " %20.6f f1212
* f1213 = sales_NV_2025-09; expected 1350525.34
quietly summarize value if role == "s_NV_2025-09"
assert r(N) == 1
scalar f1213 = r(mean)
display "sales_NV_2025-09 = " %20.6f f1213
* f1214 = cust_NV_2025-09; expected 1343645.0
quietly summarize value if role == "c_NV_2025-09"
assert r(N) == 1
scalar f1214 = r(mean)
display "cust_NV_2025-09 = " %20.6f f1214
* f1215 = mwh_NV_2025-09; expected 1.0051206531487111
scalar f1215 = f1213/f1214
display "mwh_NV_2025-09 = " %20.6f f1215
* f1216 = sales_NV_2025-10; expected 898023.33
quietly summarize value if role == "s_NV_2025-10"
assert r(N) == 1
scalar f1216 = r(mean)
display "sales_NV_2025-10 = " %20.6f f1216
* f1217 = cust_NV_2025-10; expected 1343469.0
quietly summarize value if role == "c_NV_2025-10"
assert r(N) == 1
scalar f1217 = r(mean)
display "cust_NV_2025-10 = " %20.6f f1217
* f1218 = mwh_NV_2025-10; expected 0.6684362125214649
scalar f1218 = f1216/f1217
display "mwh_NV_2025-10 = " %20.6f f1218
* f1219 = sales_NV_2025-11; expected 782236.43
quietly summarize value if role == "s_NV_2025-11"
assert r(N) == 1
scalar f1219 = r(mean)
display "sales_NV_2025-11 = " %20.6f f1219
* f1220 = cust_NV_2025-11; expected 1345128.0
quietly summarize value if role == "c_NV_2025-11"
assert r(N) == 1
scalar f1220 = r(mean)
display "cust_NV_2025-11 = " %20.6f f1220
* f1221 = mwh_NV_2025-11; expected 0.5815330808666537
scalar f1221 = f1219/f1220
display "mwh_NV_2025-11 = " %20.6f f1221
* f1222 = sales_NV_2025-12; expected 895924.18
quietly summarize value if role == "s_NV_2025-12"
assert r(N) == 1
scalar f1222 = r(mean)
display "sales_NV_2025-12 = " %20.6f f1222
* f1223 = cust_NV_2025-12; expected 1350168.0
quietly summarize value if role == "c_NV_2025-12"
assert r(N) == 1
scalar f1223 = r(mean)
display "cust_NV_2025-12 = " %20.6f f1223
* f1224 = mwh_NV_2025-12; expected 0.663564963767472
scalar f1224 = f1222/f1223
display "mwh_NV_2025-12 = " %20.6f f1224
* f1225 = sales_NY_2025-01; expected 5052872.44
quietly summarize value if role == "s_NY_2025-01"
assert r(N) == 1
scalar f1225 = r(mean)
display "sales_NY_2025-01 = " %20.6f f1225
* f1226 = cust_NY_2025-01; expected 7455645.0
quietly summarize value if role == "c_NY_2025-01"
assert r(N) == 1
scalar f1226 = r(mean)
display "cust_NY_2025-01 = " %20.6f f1226
* f1227 = mwh_NY_2025-01; expected 0.6777243873601815
scalar f1227 = f1225/f1226
display "mwh_NY_2025-01 = " %20.6f f1227
* f1228 = sales_NY_2025-02; expected 4569605.78
quietly summarize value if role == "s_NY_2025-02"
assert r(N) == 1
scalar f1228 = r(mean)
display "sales_NY_2025-02 = " %20.6f f1228
* f1229 = cust_NY_2025-02; expected 7429392.0
quietly summarize value if role == "c_NY_2025-02"
assert r(N) == 1
scalar f1229 = r(mean)
display "cust_NY_2025-02 = " %20.6f f1229
* f1230 = mwh_NY_2025-02; expected 0.6150712978935557
scalar f1230 = f1228/f1229
display "mwh_NY_2025-02 = " %20.6f f1230
* f1231 = sales_NY_2025-03; expected 4055524.83
quietly summarize value if role == "s_NY_2025-03"
assert r(N) == 1
scalar f1231 = r(mean)
display "sales_NY_2025-03 = " %20.6f f1231
* f1232 = cust_NY_2025-03; expected 7466559.0
quietly summarize value if role == "c_NY_2025-03"
assert r(N) == 1
scalar f1232 = r(mean)
display "cust_NY_2025-03 = " %20.6f f1232
* f1233 = mwh_NY_2025-03; expected 0.5431584790262824
scalar f1233 = f1231/f1232
display "mwh_NY_2025-03 = " %20.6f f1233
* f1234 = sales_NY_2025-04; expected 3491675.91
quietly summarize value if role == "s_NY_2025-04"
assert r(N) == 1
scalar f1234 = r(mean)
display "sales_NY_2025-04 = " %20.6f f1234
* f1235 = cust_NY_2025-04; expected 7458945.0
quietly summarize value if role == "c_NY_2025-04"
assert r(N) == 1
scalar f1235 = r(mean)
display "cust_NY_2025-04 = " %20.6f f1235
* f1236 = mwh_NY_2025-04; expected 0.46811927289985383
scalar f1236 = f1234/f1235
display "mwh_NY_2025-04 = " %20.6f f1236
* f1237 = sales_NY_2025-05; expected 3375908.86
quietly summarize value if role == "s_NY_2025-05"
assert r(N) == 1
scalar f1237 = r(mean)
display "sales_NY_2025-05 = " %20.6f f1237
* f1238 = cust_NY_2025-05; expected 7457703.0
quietly summarize value if role == "c_NY_2025-05"
assert r(N) == 1
scalar f1238 = r(mean)
display "cust_NY_2025-05 = " %20.6f f1238
* f1239 = mwh_NY_2025-05; expected 0.4526740820866693
scalar f1239 = f1237/f1238
display "mwh_NY_2025-05 = " %20.6f f1239
* f1240 = sales_NY_2025-06; expected 4156120.5
quietly summarize value if role == "s_NY_2025-06"
assert r(N) == 1
scalar f1240 = r(mean)
display "sales_NY_2025-06 = " %20.6f f1240
* f1241 = cust_NY_2025-06; expected 7450767.0
quietly summarize value if role == "c_NY_2025-06"
assert r(N) == 1
scalar f1241 = r(mean)
display "cust_NY_2025-06 = " %20.6f f1241
* f1242 = mwh_NY_2025-06; expected 0.5578110951530225
scalar f1242 = f1240/f1241
display "mwh_NY_2025-06 = " %20.6f f1242
* f1243 = sales_NY_2025-07; expected 6241221.87
quietly summarize value if role == "s_NY_2025-07"
assert r(N) == 1
scalar f1243 = r(mean)
display "sales_NY_2025-07 = " %20.6f f1243
* f1244 = cust_NY_2025-07; expected 7457969.0
quietly summarize value if role == "c_NY_2025-07"
assert r(N) == 1
scalar f1244 = r(mean)
display "cust_NY_2025-07 = " %20.6f f1244
* f1245 = mwh_NY_2025-07; expected 0.8368527503935723
scalar f1245 = f1243/f1244
display "mwh_NY_2025-07 = " %20.6f f1245
* f1246 = sales_NY_2025-08; expected 5629879.15
quietly summarize value if role == "s_NY_2025-08"
assert r(N) == 1
scalar f1246 = r(mean)
display "sales_NY_2025-08 = " %20.6f f1246
* f1247 = cust_NY_2025-08; expected 7456696.0
quietly summarize value if role == "c_NY_2025-08"
assert r(N) == 1
scalar f1247 = r(mean)
display "cust_NY_2025-08 = " %20.6f f1247
* f1248 = mwh_NY_2025-08; expected 0.7550098797107996
scalar f1248 = f1246/f1247
display "mwh_NY_2025-08 = " %20.6f f1248
* f1249 = sales_NY_2025-09; expected 4179172.41
quietly summarize value if role == "s_NY_2025-09"
assert r(N) == 1
scalar f1249 = r(mean)
display "sales_NY_2025-09 = " %20.6f f1249
* f1250 = cust_NY_2025-09; expected 7480137.0
quietly summarize value if role == "c_NY_2025-09"
assert r(N) == 1
scalar f1250 = r(mean)
display "cust_NY_2025-09 = " %20.6f f1250
* f1251 = mwh_NY_2025-09; expected 0.5587026561144536
scalar f1251 = f1249/f1250
display "mwh_NY_2025-09 = " %20.6f f1251
* f1252 = sales_NY_2025-10; expected 3616163.74
quietly summarize value if role == "s_NY_2025-10"
assert r(N) == 1
scalar f1252 = r(mean)
display "sales_NY_2025-10 = " %20.6f f1252
* f1253 = cust_NY_2025-10; expected 7479250.0
quietly summarize value if role == "c_NY_2025-10"
assert r(N) == 1
scalar f1253 = r(mean)
display "cust_NY_2025-10 = " %20.6f f1253
* f1254 = mwh_NY_2025-10; expected 0.4834928288264198
scalar f1254 = f1252/f1253
display "mwh_NY_2025-10 = " %20.6f f1254
* f1255 = sales_NY_2025-11; expected 3555295.38
quietly summarize value if role == "s_NY_2025-11"
assert r(N) == 1
scalar f1255 = r(mean)
display "sales_NY_2025-11 = " %20.6f f1255
* f1256 = cust_NY_2025-11; expected 7463346.0
quietly summarize value if role == "c_NY_2025-11"
assert r(N) == 1
scalar f1256 = r(mean)
display "cust_NY_2025-11 = " %20.6f f1256
* f1257 = mwh_NY_2025-11; expected 0.4763674871833625
scalar f1257 = f1255/f1256
display "mwh_NY_2025-11 = " %20.6f f1257
* f1258 = sales_NY_2025-12; expected 4581928.17
quietly summarize value if role == "s_NY_2025-12"
assert r(N) == 1
scalar f1258 = r(mean)
display "sales_NY_2025-12 = " %20.6f f1258
* f1259 = cust_NY_2025-12; expected 7496074.0
quietly summarize value if role == "c_NY_2025-12"
assert r(N) == 1
scalar f1259 = r(mean)
display "cust_NY_2025-12 = " %20.6f f1259
* f1260 = mwh_NY_2025-12; expected 0.6112437217135263
scalar f1260 = f1258/f1259
display "mwh_NY_2025-12 = " %20.6f f1260
* f1261 = sales_OH_2025-01; expected 5889123.37
quietly summarize value if role == "s_OH_2025-01"
assert r(N) == 1
scalar f1261 = r(mean)
display "sales_OH_2025-01 = " %20.6f f1261
* f1262 = cust_OH_2025-01; expected 5143351.0
quietly summarize value if role == "c_OH_2025-01"
assert r(N) == 1
scalar f1262 = r(mean)
display "cust_OH_2025-01 = " %20.6f f1262
* f1263 = mwh_OH_2025-01; expected 1.1449973703914045
scalar f1263 = f1261/f1262
display "mwh_OH_2025-01 = " %20.6f f1263
* f1264 = sales_OH_2025-02; expected 4880726.01
quietly summarize value if role == "s_OH_2025-02"
assert r(N) == 1
scalar f1264 = r(mean)
display "sales_OH_2025-02 = " %20.6f f1264
* f1265 = cust_OH_2025-02; expected 5148638.0
quietly summarize value if role == "c_OH_2025-02"
assert r(N) == 1
scalar f1265 = r(mean)
display "cust_OH_2025-02 = " %20.6f f1265
* f1266 = mwh_OH_2025-02; expected 0.94796449274546
scalar f1266 = f1264/f1265
display "mwh_OH_2025-02 = " %20.6f f1266
* f1267 = sales_OH_2025-03; expected 4044743.6
quietly summarize value if role == "s_OH_2025-03"
assert r(N) == 1
scalar f1267 = r(mean)
display "sales_OH_2025-03 = " %20.6f f1267
* f1268 = cust_OH_2025-03; expected 5138535.0
quietly summarize value if role == "c_OH_2025-03"
assert r(N) == 1
scalar f1268 = r(mean)
display "cust_OH_2025-03 = " %20.6f f1268
* f1269 = mwh_OH_2025-03; expected 0.7871394473327514
scalar f1269 = f1267/f1268
display "mwh_OH_2025-03 = " %20.6f f1269
* f1270 = sales_OH_2025-04; expected 3392161.65
quietly summarize value if role == "s_OH_2025-04"
assert r(N) == 1
scalar f1270 = r(mean)
display "sales_OH_2025-04 = " %20.6f f1270
* f1271 = cust_OH_2025-04; expected 5141055.0
quietly summarize value if role == "c_OH_2025-04"
assert r(N) == 1
scalar f1271 = r(mean)
display "cust_OH_2025-04 = " %20.6f f1271
* f1272 = mwh_OH_2025-04; expected 0.6598181987938273
scalar f1272 = f1270/f1271
display "mwh_OH_2025-04 = " %20.6f f1272
* f1273 = sales_OH_2025-05; expected 3323359.69
quietly summarize value if role == "s_OH_2025-05"
assert r(N) == 1
scalar f1273 = r(mean)
display "sales_OH_2025-05 = " %20.6f f1273
* f1274 = cust_OH_2025-05; expected 5139505.0
quietly summarize value if role == "c_OH_2025-05"
assert r(N) == 1
scalar f1274 = r(mean)
display "cust_OH_2025-05 = " %20.6f f1274
* f1275 = mwh_OH_2025-05; expected 0.6466303058368461
scalar f1275 = f1273/f1274
display "mwh_OH_2025-05 = " %20.6f f1275
* f1276 = sales_OH_2025-06; expected 4729002.62
quietly summarize value if role == "s_OH_2025-06"
assert r(N) == 1
scalar f1276 = r(mean)
display "sales_OH_2025-06 = " %20.6f f1276
* f1277 = cust_OH_2025-06; expected 5140214.0
quietly summarize value if role == "c_OH_2025-06"
assert r(N) == 1
scalar f1277 = r(mean)
display "cust_OH_2025-06 = " %20.6f f1277
* f1278 = mwh_OH_2025-06; expected 0.9200011166850252
scalar f1278 = f1276/f1277
display "mwh_OH_2025-06 = " %20.6f f1278
* f1279 = sales_OH_2025-07; expected 6250117.46
quietly summarize value if role == "s_OH_2025-07"
assert r(N) == 1
scalar f1279 = r(mean)
display "sales_OH_2025-07 = " %20.6f f1279
* f1280 = cust_OH_2025-07; expected 5139827.0
quietly summarize value if role == "c_OH_2025-07"
assert r(N) == 1
scalar f1280 = r(mean)
display "cust_OH_2025-07 = " %20.6f f1280
* f1281 = mwh_OH_2025-07; expected 1.216017087734665
scalar f1281 = f1279/f1280
display "mwh_OH_2025-07 = " %20.6f f1281
* f1282 = sales_OH_2025-08; expected 5222549.53
quietly summarize value if role == "s_OH_2025-08"
assert r(N) == 1
scalar f1282 = r(mean)
display "sales_OH_2025-08 = " %20.6f f1282
* f1283 = cust_OH_2025-08; expected 5153998.0
quietly summarize value if role == "c_OH_2025-08"
assert r(N) == 1
scalar f1283 = r(mean)
display "cust_OH_2025-08 = " %20.6f f1283
* f1284 = mwh_OH_2025-08; expected 1.0133006512614091
scalar f1284 = f1282/f1283
display "mwh_OH_2025-08 = " %20.6f f1284
* f1285 = sales_OH_2025-09; expected 3872628.33
quietly summarize value if role == "s_OH_2025-09"
assert r(N) == 1
scalar f1285 = r(mean)
display "sales_OH_2025-09 = " %20.6f f1285
* f1286 = cust_OH_2025-09; expected 5168469.0
quietly summarize value if role == "c_OH_2025-09"
assert r(N) == 1
scalar f1286 = r(mean)
display "cust_OH_2025-09 = " %20.6f f1286
* f1287 = mwh_OH_2025-09; expected 0.7492795893716302
scalar f1287 = f1285/f1286
display "mwh_OH_2025-09 = " %20.6f f1287
* f1288 = sales_OH_2025-10; expected 3338368.51
quietly summarize value if role == "s_OH_2025-10"
assert r(N) == 1
scalar f1288 = r(mean)
display "sales_OH_2025-10 = " %20.6f f1288
* f1289 = cust_OH_2025-10; expected 5155171.0
quietly summarize value if role == "c_OH_2025-10"
assert r(N) == 1
scalar f1289 = r(mean)
display "cust_OH_2025-10 = " %20.6f f1289
* f1290 = mwh_OH_2025-10; expected 0.647576677863838
scalar f1290 = f1288/f1289
display "mwh_OH_2025-10 = " %20.6f f1290
* f1291 = sales_OH_2025-11; expected 3945476.82
quietly summarize value if role == "s_OH_2025-11"
assert r(N) == 1
scalar f1291 = r(mean)
display "sales_OH_2025-11 = " %20.6f f1291
* f1292 = cust_OH_2025-11; expected 5161361.0
quietly summarize value if role == "c_OH_2025-11"
assert r(N) == 1
scalar f1292 = r(mean)
display "cust_OH_2025-11 = " %20.6f f1292
* f1293 = mwh_OH_2025-11; expected 0.7644256660210359
scalar f1293 = f1291/f1292
display "mwh_OH_2025-11 = " %20.6f f1293
* f1294 = sales_OH_2025-12; expected 5126578.43
quietly summarize value if role == "s_OH_2025-12"
assert r(N) == 1
scalar f1294 = r(mean)
display "sales_OH_2025-12 = " %20.6f f1294
* f1295 = cust_OH_2025-12; expected 5168383.0
quietly summarize value if role == "c_OH_2025-12"
assert r(N) == 1
scalar f1295 = r(mean)
display "cust_OH_2025-12 = " %20.6f f1295
* f1296 = mwh_OH_2025-12; expected 0.9919114798574331
scalar f1296 = f1294/f1295
display "mwh_OH_2025-12 = " %20.6f f1296
* f1297 = sales_OK_2025-01; expected 2552155.99
quietly summarize value if role == "s_OK_2025-01"
assert r(N) == 1
scalar f1297 = r(mean)
display "sales_OK_2025-01 = " %20.6f f1297
* f1298 = cust_OK_2025-01; expected 1884828.0
quietly summarize value if role == "c_OK_2025-01"
assert r(N) == 1
scalar f1298 = r(mean)
display "cust_OK_2025-01 = " %20.6f f1298
* f1299 = mwh_OK_2025-01; expected 1.3540524599592112
scalar f1299 = f1297/f1298
display "mwh_OK_2025-01 = " %20.6f f1299
* f1300 = sales_OK_2025-02; expected 2148657.44
quietly summarize value if role == "s_OK_2025-02"
assert r(N) == 1
scalar f1300 = r(mean)
display "sales_OK_2025-02 = " %20.6f f1300
* f1301 = cust_OK_2025-02; expected 1920183.0
quietly summarize value if role == "c_OK_2025-02"
assert r(N) == 1
scalar f1301 = r(mean)
display "cust_OK_2025-02 = " %20.6f f1301
* f1302 = mwh_OK_2025-02; expected 1.1189857633360987
scalar f1302 = f1300/f1301
display "mwh_OK_2025-02 = " %20.6f f1302
* f1303 = sales_OK_2025-03; expected 1568302.03
quietly summarize value if role == "s_OK_2025-03"
assert r(N) == 1
scalar f1303 = r(mean)
display "sales_OK_2025-03 = " %20.6f f1303
* f1304 = cust_OK_2025-03; expected 1890841.0
quietly summarize value if role == "c_OK_2025-03"
assert r(N) == 1
scalar f1304 = r(mean)
display "cust_OK_2025-03 = " %20.6f f1304
* f1305 = mwh_OK_2025-03; expected 0.829420363742906
scalar f1305 = f1303/f1304
display "mwh_OK_2025-03 = " %20.6f f1305
* f1306 = sales_OK_2025-04; expected 1359558.07
quietly summarize value if role == "s_OK_2025-04"
assert r(N) == 1
scalar f1306 = r(mean)
display "sales_OK_2025-04 = " %20.6f f1306
* f1307 = cust_OK_2025-04; expected 1889105.0
quietly summarize value if role == "c_OK_2025-04"
assert r(N) == 1
scalar f1307 = r(mean)
display "cust_OK_2025-04 = " %20.6f f1307
* f1308 = mwh_OK_2025-04; expected 0.7196836967770452
scalar f1308 = f1306/f1307
display "mwh_OK_2025-04 = " %20.6f f1308
* f1309 = sales_OK_2025-05; expected 1627430.71
quietly summarize value if role == "s_OK_2025-05"
assert r(N) == 1
scalar f1309 = r(mean)
display "sales_OK_2025-05 = " %20.6f f1309
* f1310 = cust_OK_2025-05; expected 1889023.0
quietly summarize value if role == "c_OK_2025-05"
assert r(N) == 1
scalar f1310 = r(mean)
display "cust_OK_2025-05 = " %20.6f f1310
* f1311 = mwh_OK_2025-05; expected 0.8615197962121159
scalar f1311 = f1309/f1310
display "mwh_OK_2025-05 = " %20.6f f1311
* f1312 = sales_OK_2025-06; expected 2281628.26
quietly summarize value if role == "s_OK_2025-06"
assert r(N) == 1
scalar f1312 = r(mean)
display "sales_OK_2025-06 = " %20.6f f1312
* f1313 = cust_OK_2025-06; expected 1892552.0
quietly summarize value if role == "c_OK_2025-06"
assert r(N) == 1
scalar f1313 = r(mean)
display "cust_OK_2025-06 = " %20.6f f1313
* f1314 = mwh_OK_2025-06; expected 1.2055828637733599
scalar f1314 = f1312/f1313
display "mwh_OK_2025-06 = " %20.6f f1314
* f1315 = sales_OK_2025-07; expected 2873095.1
quietly summarize value if role == "s_OK_2025-07"
assert r(N) == 1
scalar f1315 = r(mean)
display "sales_OK_2025-07 = " %20.6f f1315
* f1316 = cust_OK_2025-07; expected 1894042.0
quietly summarize value if role == "c_OK_2025-07"
assert r(N) == 1
scalar f1316 = r(mean)
display "cust_OK_2025-07 = " %20.6f f1316
* f1317 = mwh_OK_2025-07; expected 1.5169120325737233
scalar f1317 = f1315/f1316
display "mwh_OK_2025-07 = " %20.6f f1317
* f1318 = sales_OK_2025-08; expected 2644244.38
quietly summarize value if role == "s_OK_2025-08"
assert r(N) == 1
scalar f1318 = r(mean)
display "sales_OK_2025-08 = " %20.6f f1318
* f1319 = cust_OK_2025-08; expected 1897327.0
quietly summarize value if role == "c_OK_2025-08"
assert r(N) == 1
scalar f1319 = r(mean)
display "cust_OK_2025-08 = " %20.6f f1319
* f1320 = mwh_OK_2025-08; expected 1.3936682395812634
scalar f1320 = f1318/f1319
display "mwh_OK_2025-08 = " %20.6f f1320
* f1321 = sales_OK_2025-09; expected 2065429.41
quietly summarize value if role == "s_OK_2025-09"
assert r(N) == 1
scalar f1321 = r(mean)
display "sales_OK_2025-09 = " %20.6f f1321
* f1322 = cust_OK_2025-09; expected 1901087.0
quietly summarize value if role == "c_OK_2025-09"
assert r(N) == 1
scalar f1322 = r(mean)
display "cust_OK_2025-09 = " %20.6f f1322
* f1323 = mwh_OK_2025-09; expected 1.0864465487376431
scalar f1323 = f1321/f1322
display "mwh_OK_2025-09 = " %20.6f f1323
* f1324 = sales_OK_2025-10; expected 1705793.94
quietly summarize value if role == "s_OK_2025-10"
assert r(N) == 1
scalar f1324 = r(mean)
display "sales_OK_2025-10 = " %20.6f f1324
* f1325 = cust_OK_2025-10; expected 1902219.0
quietly summarize value if role == "c_OK_2025-10"
assert r(N) == 1
scalar f1325 = r(mean)
display "cust_OK_2025-10 = " %20.6f f1325
* f1326 = mwh_OK_2025-10; expected 0.8967389874667427
scalar f1326 = f1324/f1325
display "mwh_OK_2025-10 = " %20.6f f1326
* f1327 = sales_OK_2025-11; expected 1426455.99
quietly summarize value if role == "s_OK_2025-11"
assert r(N) == 1
scalar f1327 = r(mean)
display "sales_OK_2025-11 = " %20.6f f1327
* f1328 = cust_OK_2025-11; expected 1902444.0
quietly summarize value if role == "c_OK_2025-11"
assert r(N) == 1
scalar f1328 = r(mean)
display "cust_OK_2025-11 = " %20.6f f1328
* f1329 = mwh_OK_2025-11; expected 0.7498018285952175
scalar f1329 = f1327/f1328
display "mwh_OK_2025-11 = " %20.6f f1329
* f1330 = sales_OK_2025-12; expected 1976788.71
quietly summarize value if role == "s_OK_2025-12"
assert r(N) == 1
scalar f1330 = r(mean)
display "sales_OK_2025-12 = " %20.6f f1330
* f1331 = cust_OK_2025-12; expected 1905873.0
quietly summarize value if role == "c_OK_2025-12"
assert r(N) == 1
scalar f1331 = r(mean)
display "cust_OK_2025-12 = " %20.6f f1331
* f1332 = mwh_OK_2025-12; expected 1.0372090427851173
scalar f1332 = f1330/f1331
display "mwh_OK_2025-12 = " %20.6f f1332
* f1333 = sales_OR_2025-01; expected 2244853.37
quietly summarize value if role == "s_OR_2025-01"
assert r(N) == 1
scalar f1333 = r(mean)
display "sales_OR_2025-01 = " %20.6f f1333
* f1334 = cust_OR_2025-01; expected 1883661.0
quietly summarize value if role == "c_OR_2025-01"
assert r(N) == 1
scalar f1334 = r(mean)
display "cust_OR_2025-01 = " %20.6f f1334
* f1335 = mwh_OR_2025-01; expected 1.1917501981513658
scalar f1335 = f1333/f1334
display "mwh_OR_2025-01 = " %20.6f f1335
* f1336 = sales_OR_2025-02; expected 2009134.46
quietly summarize value if role == "s_OR_2025-02"
assert r(N) == 1
scalar f1336 = r(mean)
display "sales_OR_2025-02 = " %20.6f f1336
* f1337 = cust_OR_2025-02; expected 1885904.0
quietly summarize value if role == "c_OR_2025-02"
assert r(N) == 1
scalar f1337 = r(mean)
display "cust_OR_2025-02 = " %20.6f f1337
* f1338 = mwh_OR_2025-02; expected 1.0653429124706242
scalar f1338 = f1336/f1337
display "mwh_OR_2025-02 = " %20.6f f1338
* f1339 = sales_OR_2025-03; expected 1729870.51
quietly summarize value if role == "s_OR_2025-03"
assert r(N) == 1
scalar f1339 = r(mean)
display "sales_OR_2025-03 = " %20.6f f1339
* f1340 = cust_OR_2025-03; expected 1886443.0
quietly summarize value if role == "c_OR_2025-03"
assert r(N) == 1
scalar f1340 = r(mean)
display "cust_OR_2025-03 = " %20.6f f1340
* f1341 = mwh_OR_2025-03; expected 0.9170012080937511
scalar f1341 = f1339/f1340
display "mwh_OR_2025-03 = " %20.6f f1341
* f1342 = sales_OR_2025-04; expected 1378168.31
quietly summarize value if role == "s_OR_2025-04"
assert r(N) == 1
scalar f1342 = r(mean)
display "sales_OR_2025-04 = " %20.6f f1342
* f1343 = cust_OR_2025-04; expected 1882456.0
quietly summarize value if role == "c_OR_2025-04"
assert r(N) == 1
scalar f1343 = r(mean)
display "cust_OR_2025-04 = " %20.6f f1343
* f1344 = mwh_OR_2025-04; expected 0.7321118315647218
scalar f1344 = f1342/f1343
display "mwh_OR_2025-04 = " %20.6f f1344
* f1345 = sales_OR_2025-05; expected 1266509.59
quietly summarize value if role == "s_OR_2025-05"
assert r(N) == 1
scalar f1345 = r(mean)
display "sales_OR_2025-05 = " %20.6f f1345
* f1346 = cust_OR_2025-05; expected 1881576.0
quietly summarize value if role == "c_OR_2025-05"
assert r(N) == 1
scalar f1346 = r(mean)
display "cust_OR_2025-05 = " %20.6f f1346
* f1347 = mwh_OR_2025-05; expected 0.6731110462718487
scalar f1347 = f1345/f1346
display "mwh_OR_2025-05 = " %20.6f f1347
* f1348 = sales_OR_2025-06; expected 1364126.54
quietly summarize value if role == "s_OR_2025-06"
assert r(N) == 1
scalar f1348 = r(mean)
display "sales_OR_2025-06 = " %20.6f f1348
* f1349 = cust_OR_2025-06; expected 1880742.0
quietly summarize value if role == "c_OR_2025-06"
assert r(N) == 1
scalar f1349 = r(mean)
display "cust_OR_2025-06 = " %20.6f f1349
* f1350 = mwh_OR_2025-06; expected 0.7253129562693873
scalar f1350 = f1348/f1349
display "mwh_OR_2025-06 = " %20.6f f1350
* f1351 = sales_OR_2025-07; expected 1696320.51
quietly summarize value if role == "s_OR_2025-07"
assert r(N) == 1
scalar f1351 = r(mean)
display "sales_OR_2025-07 = " %20.6f f1351
* f1352 = cust_OR_2025-07; expected 1881327.0
quietly summarize value if role == "c_OR_2025-07"
assert r(N) == 1
scalar f1352 = r(mean)
display "cust_OR_2025-07 = " %20.6f f1352
* f1353 = mwh_OR_2025-07; expected 0.9016617047435135
scalar f1353 = f1351/f1352
display "mwh_OR_2025-07 = " %20.6f f1353
* f1354 = sales_OR_2025-08; expected 1681122.86
quietly summarize value if role == "s_OR_2025-08"
assert r(N) == 1
scalar f1354 = r(mean)
display "sales_OR_2025-08 = " %20.6f f1354
* f1355 = cust_OR_2025-08; expected 1894362.0
quietly summarize value if role == "c_OR_2025-08"
assert r(N) == 1
scalar f1355 = r(mean)
display "cust_OR_2025-08 = " %20.6f f1355
* f1356 = mwh_OR_2025-08; expected 0.8874348514169943
scalar f1356 = f1354/f1355
display "mwh_OR_2025-08 = " %20.6f f1356
* f1357 = sales_OR_2025-09; expected 1344958.86
quietly summarize value if role == "s_OR_2025-09"
assert r(N) == 1
scalar f1357 = r(mean)
display "sales_OR_2025-09 = " %20.6f f1357
* f1358 = cust_OR_2025-09; expected 1896001.0
quietly summarize value if role == "c_OR_2025-09"
assert r(N) == 1
scalar f1358 = r(mean)
display "cust_OR_2025-09 = " %20.6f f1358
* f1359 = mwh_OR_2025-09; expected 0.7093661132035268
scalar f1359 = f1357/f1358
display "mwh_OR_2025-09 = " %20.6f f1359
* f1360 = sales_OR_2025-10; expected 1383688.79
quietly summarize value if role == "s_OR_2025-10"
assert r(N) == 1
scalar f1360 = r(mean)
display "sales_OR_2025-10 = " %20.6f f1360
* f1361 = cust_OR_2025-10; expected 1899817.0
quietly summarize value if role == "c_OR_2025-10"
assert r(N) == 1
scalar f1361 = r(mean)
display "cust_OR_2025-10 = " %20.6f f1361
* f1362 = mwh_OR_2025-10; expected 0.7283274073239686
scalar f1362 = f1360/f1361
display "mwh_OR_2025-10 = " %20.6f f1362
* f1363 = sales_OR_2025-11; expected 1590836.33
quietly summarize value if role == "s_OR_2025-11"
assert r(N) == 1
scalar f1363 = r(mean)
display "sales_OR_2025-11 = " %20.6f f1363
* f1364 = cust_OR_2025-11; expected 1897144.0
quietly summarize value if role == "c_OR_2025-11"
assert r(N) == 1
scalar f1364 = r(mean)
display "cust_OR_2025-11 = " %20.6f f1364
* f1365 = mwh_OR_2025-11; expected 0.8385427410887102
scalar f1365 = f1363/f1364
display "mwh_OR_2025-11 = " %20.6f f1365
* f1366 = sales_OR_2025-12; expected 1940557.86
quietly summarize value if role == "s_OR_2025-12"
assert r(N) == 1
scalar f1366 = r(mean)
display "sales_OR_2025-12 = " %20.6f f1366
* f1367 = cust_OR_2025-12; expected 1902036.0
quietly summarize value if role == "c_OR_2025-12"
assert r(N) == 1
scalar f1367 = r(mean)
display "cust_OR_2025-12 = " %20.6f f1367
* f1368 = mwh_OR_2025-12; expected 1.0202529605117885
scalar f1368 = f1366/f1367
display "mwh_OR_2025-12 = " %20.6f f1368
* f1369 = sales_PA_2025-01; expected 6356698.59
quietly summarize value if role == "s_PA_2025-01"
assert r(N) == 1
scalar f1369 = r(mean)
display "sales_PA_2025-01 = " %20.6f f1369
* f1370 = cust_PA_2025-01; expected 5543833.0
quietly summarize value if role == "c_PA_2025-01"
assert r(N) == 1
scalar f1370 = r(mean)
display "cust_PA_2025-01 = " %20.6f f1370
* f1371 = mwh_PA_2025-01; expected 1.1466251941571832
scalar f1371 = f1369/f1370
display "mwh_PA_2025-01 = " %20.6f f1371
* f1372 = sales_PA_2025-02; expected 5334781.35
quietly summarize value if role == "s_PA_2025-02"
assert r(N) == 1
scalar f1372 = r(mean)
display "sales_PA_2025-02 = " %20.6f f1372
* f1373 = cust_PA_2025-02; expected 5551250.0
quietly summarize value if role == "c_PA_2025-02"
assert r(N) == 1
scalar f1373 = r(mean)
display "cust_PA_2025-02 = " %20.6f f1373
* f1374 = mwh_PA_2025-02; expected 0.9610054222022066
scalar f1374 = f1372/f1373
display "mwh_PA_2025-02 = " %20.6f f1374
* f1375 = sales_PA_2025-03; expected 4528823.22
quietly summarize value if role == "s_PA_2025-03"
assert r(N) == 1
scalar f1375 = r(mean)
display "sales_PA_2025-03 = " %20.6f f1375
* f1376 = cust_PA_2025-03; expected 5552032.0
quietly summarize value if role == "c_PA_2025-03"
assert r(N) == 1
scalar f1376 = r(mean)
display "cust_PA_2025-03 = " %20.6f f1376
* f1377 = mwh_PA_2025-03; expected 0.815705532677045
scalar f1377 = f1375/f1376
display "mwh_PA_2025-03 = " %20.6f f1377
* f1378 = sales_PA_2025-04; expected 3663224.3
quietly summarize value if role == "s_PA_2025-04"
assert r(N) == 1
scalar f1378 = r(mean)
display "sales_PA_2025-04 = " %20.6f f1378
* f1379 = cust_PA_2025-04; expected 5551466.0
quietly summarize value if role == "c_PA_2025-04"
assert r(N) == 1
scalar f1379 = r(mean)
display "cust_PA_2025-04 = " %20.6f f1379
* f1380 = mwh_PA_2025-04; expected 0.6598661146443119
scalar f1380 = f1378/f1379
display "mwh_PA_2025-04 = " %20.6f f1380
* f1381 = sales_PA_2025-05; expected 3379779.59
quietly summarize value if role == "s_PA_2025-05"
assert r(N) == 1
scalar f1381 = r(mean)
display "sales_PA_2025-05 = " %20.6f f1381
* f1382 = cust_PA_2025-05; expected 5547696.0
quietly summarize value if role == "c_PA_2025-05"
assert r(N) == 1
scalar f1382 = r(mean)
display "cust_PA_2025-05 = " %20.6f f1382
* f1383 = mwh_PA_2025-05; expected 0.6092222050379112
scalar f1383 = f1381/f1382
display "mwh_PA_2025-05 = " %20.6f f1383
* f1384 = sales_PA_2025-06; expected 4347747.54
quietly summarize value if role == "s_PA_2025-06"
assert r(N) == 1
scalar f1384 = r(mean)
display "sales_PA_2025-06 = " %20.6f f1384
* f1385 = cust_PA_2025-06; expected 5553249.0
quietly summarize value if role == "c_PA_2025-06"
assert r(N) == 1
scalar f1385 = r(mean)
display "cust_PA_2025-06 = " %20.6f f1385
* f1386 = mwh_PA_2025-06; expected 0.7829196097635817
scalar f1386 = f1384/f1385
display "mwh_PA_2025-06 = " %20.6f f1386
* f1387 = sales_PA_2025-07; expected 6037236.83
quietly summarize value if role == "s_PA_2025-07"
assert r(N) == 1
scalar f1387 = r(mean)
display "sales_PA_2025-07 = " %20.6f f1387
* f1388 = cust_PA_2025-07; expected 5593575.0
quietly summarize value if role == "c_PA_2025-07"
assert r(N) == 1
scalar f1388 = r(mean)
display "cust_PA_2025-07 = " %20.6f f1388
* f1389 = mwh_PA_2025-07; expected 1.079316328108589
scalar f1389 = f1387/f1388
display "mwh_PA_2025-07 = " %20.6f f1389
* f1390 = sales_PA_2025-08; expected 5131392.1
quietly summarize value if role == "s_PA_2025-08"
assert r(N) == 1
scalar f1390 = r(mean)
display "sales_PA_2025-08 = " %20.6f f1390
* f1391 = cust_PA_2025-08; expected 5591309.0
quietly summarize value if role == "c_PA_2025-08"
assert r(N) == 1
scalar f1391 = r(mean)
display "cust_PA_2025-08 = " %20.6f f1391
* f1392 = mwh_PA_2025-08; expected 0.9177443242718296
scalar f1392 = f1390/f1391
display "mwh_PA_2025-08 = " %20.6f f1392
* f1393 = sales_PA_2025-09; expected 3887944.84
quietly summarize value if role == "s_PA_2025-09"
assert r(N) == 1
scalar f1393 = r(mean)
display "sales_PA_2025-09 = " %20.6f f1393
* f1394 = cust_PA_2025-09; expected 5565257.0
quietly summarize value if role == "c_PA_2025-09"
assert r(N) == 1
scalar f1394 = r(mean)
display "cust_PA_2025-09 = " %20.6f f1394
* f1395 = mwh_PA_2025-09; expected 0.6986101162983129
scalar f1395 = f1393/f1394
display "mwh_PA_2025-09 = " %20.6f f1395
* f1396 = sales_PA_2025-10; expected 3654185.47
quietly summarize value if role == "s_PA_2025-10"
assert r(N) == 1
scalar f1396 = r(mean)
display "sales_PA_2025-10 = " %20.6f f1396
* f1397 = cust_PA_2025-10; expected 5642115.0
quietly summarize value if role == "c_PA_2025-10"
assert r(N) == 1
scalar f1397 = r(mean)
display "cust_PA_2025-10 = " %20.6f f1397
* f1398 = mwh_PA_2025-10; expected 0.6476623517953818
scalar f1398 = f1396/f1397
display "mwh_PA_2025-10 = " %20.6f f1398
* f1399 = sales_PA_2025-11; expected 3997982.36
quietly summarize value if role == "s_PA_2025-11"
assert r(N) == 1
scalar f1399 = r(mean)
display "sales_PA_2025-11 = " %20.6f f1399
* f1400 = cust_PA_2025-11; expected 5559523.0
quietly summarize value if role == "c_PA_2025-11"
assert r(N) == 1
scalar f1400 = r(mean)
display "cust_PA_2025-11 = " %20.6f f1400
* f1401 = mwh_PA_2025-11; expected 0.7191232701078851
scalar f1401 = f1399/f1400
display "mwh_PA_2025-11 = " %20.6f f1401
* f1402 = sales_PA_2025-12; expected 5737120.83
quietly summarize value if role == "s_PA_2025-12"
assert r(N) == 1
scalar f1402 = r(mean)
display "sales_PA_2025-12 = " %20.6f f1402
* f1403 = cust_PA_2025-12; expected 5540575.0
quietly summarize value if role == "c_PA_2025-12"
assert r(N) == 1
scalar f1403 = r(mean)
display "cust_PA_2025-12 = " %20.6f f1403
* f1404 = mwh_PA_2025-12; expected 1.0354739047842507
scalar f1404 = f1402/f1403
display "mwh_PA_2025-12 = " %20.6f f1404
* f1405 = sales_RI_2025-01; expected 303530.78
quietly summarize value if role == "s_RI_2025-01"
assert r(N) == 1
scalar f1405 = r(mean)
display "sales_RI_2025-01 = " %20.6f f1405
* f1406 = cust_RI_2025-01; expected 462882.0
quietly summarize value if role == "c_RI_2025-01"
assert r(N) == 1
scalar f1406 = r(mean)
display "cust_RI_2025-01 = " %20.6f f1406
* f1407 = mwh_RI_2025-01; expected 0.6557411608142032
scalar f1407 = f1405/f1406
display "mwh_RI_2025-01 = " %20.6f f1407
* f1408 = sales_RI_2025-02; expected 253135.36
quietly summarize value if role == "s_RI_2025-02"
assert r(N) == 1
scalar f1408 = r(mean)
display "sales_RI_2025-02 = " %20.6f f1408
* f1409 = cust_RI_2025-02; expected 462529.0
quietly summarize value if role == "c_RI_2025-02"
assert r(N) == 1
scalar f1409 = r(mean)
display "cust_RI_2025-02 = " %20.6f f1409
* f1410 = mwh_RI_2025-02; expected 0.5472853810247573
scalar f1410 = f1408/f1409
display "mwh_RI_2025-02 = " %20.6f f1410
* f1411 = sales_RI_2025-03; expected 242363.61
quietly summarize value if role == "s_RI_2025-03"
assert r(N) == 1
scalar f1411 = r(mean)
display "sales_RI_2025-03 = " %20.6f f1411
* f1412 = cust_RI_2025-03; expected 462398.0
quietly summarize value if role == "c_RI_2025-03"
assert r(N) == 1
scalar f1412 = r(mean)
display "cust_RI_2025-03 = " %20.6f f1412
* f1413 = mwh_RI_2025-03; expected 0.5241450222535564
scalar f1413 = f1411/f1412
display "mwh_RI_2025-03 = " %20.6f f1413
* f1414 = sales_RI_2025-04; expected 211235.63
quietly summarize value if role == "s_RI_2025-04"
assert r(N) == 1
scalar f1414 = r(mean)
display "sales_RI_2025-04 = " %20.6f f1414
* f1415 = cust_RI_2025-04; expected 462786.0
quietly summarize value if role == "c_RI_2025-04"
assert r(N) == 1
scalar f1415 = r(mean)
display "cust_RI_2025-04 = " %20.6f f1415
* f1416 = mwh_RI_2025-04; expected 0.4564434317373473
scalar f1416 = f1414/f1415
display "mwh_RI_2025-04 = " %20.6f f1416
* f1417 = sales_RI_2025-05; expected 209475.53
quietly summarize value if role == "s_RI_2025-05"
assert r(N) == 1
scalar f1417 = r(mean)
display "sales_RI_2025-05 = " %20.6f f1417
* f1418 = cust_RI_2025-05; expected 464346.0
quietly summarize value if role == "c_RI_2025-05"
assert r(N) == 1
scalar f1418 = r(mean)
display "cust_RI_2025-05 = " %20.6f f1418
* f1419 = mwh_RI_2025-05; expected 0.4511194884848798
scalar f1419 = f1417/f1418
display "mwh_RI_2025-05 = " %20.6f f1419
* f1420 = sales_RI_2025-06; expected 265591.68
quietly summarize value if role == "s_RI_2025-06"
assert r(N) == 1
scalar f1420 = r(mean)
display "sales_RI_2025-06 = " %20.6f f1420
* f1421 = cust_RI_2025-06; expected 464490.0
quietly summarize value if role == "c_RI_2025-06"
assert r(N) == 1
scalar f1421 = r(mean)
display "cust_RI_2025-06 = " %20.6f f1421
* f1422 = mwh_RI_2025-06; expected 0.5717920299683523
scalar f1422 = f1420/f1421
display "mwh_RI_2025-06 = " %20.6f f1422
* f1423 = sales_RI_2025-07; expected 379338.9
quietly summarize value if role == "s_RI_2025-07"
assert r(N) == 1
scalar f1423 = r(mean)
display "sales_RI_2025-07 = " %20.6f f1423
* f1424 = cust_RI_2025-07; expected 465805.0
quietly summarize value if role == "c_RI_2025-07"
assert r(N) == 1
scalar f1424 = r(mean)
display "cust_RI_2025-07 = " %20.6f f1424
* f1425 = mwh_RI_2025-07; expected 0.8143727525466665
scalar f1425 = f1423/f1424
display "mwh_RI_2025-07 = " %20.6f f1425
* f1426 = sales_RI_2025-08; expected 346923.49
quietly summarize value if role == "s_RI_2025-08"
assert r(N) == 1
scalar f1426 = r(mean)
display "sales_RI_2025-08 = " %20.6f f1426
* f1427 = cust_RI_2025-08; expected 464935.0
quietly summarize value if role == "c_RI_2025-08"
assert r(N) == 1
scalar f1427 = r(mean)
display "cust_RI_2025-08 = " %20.6f f1427
* f1428 = mwh_RI_2025-08; expected 0.7461763257229505
scalar f1428 = f1426/f1427
display "mwh_RI_2025-08 = " %20.6f f1428
* f1429 = sales_RI_2025-09; expected 223670.54
quietly summarize value if role == "s_RI_2025-09"
assert r(N) == 1
scalar f1429 = r(mean)
display "sales_RI_2025-09 = " %20.6f f1429
* f1430 = cust_RI_2025-09; expected 467669.0
quietly summarize value if role == "c_RI_2025-09"
assert r(N) == 1
scalar f1430 = r(mean)
display "cust_RI_2025-09 = " %20.6f f1430
* f1431 = mwh_RI_2025-09; expected 0.4782667655970355
scalar f1431 = f1429/f1430
display "mwh_RI_2025-09 = " %20.6f f1431
* f1432 = sales_RI_2025-10; expected 204801.26
quietly summarize value if role == "s_RI_2025-10"
assert r(N) == 1
scalar f1432 = r(mean)
display "sales_RI_2025-10 = " %20.6f f1432
* f1433 = cust_RI_2025-10; expected 467140.0
quietly summarize value if role == "c_RI_2025-10"
assert r(N) == 1
scalar f1433 = r(mean)
display "cust_RI_2025-10 = " %20.6f f1433
* f1434 = mwh_RI_2025-10; expected 0.43841516461874386
scalar f1434 = f1432/f1433
display "mwh_RI_2025-10 = " %20.6f f1434
* f1435 = sales_RI_2025-11; expected 212107.28
quietly summarize value if role == "s_RI_2025-11"
assert r(N) == 1
scalar f1435 = r(mean)
display "sales_RI_2025-11 = " %20.6f f1435
* f1436 = cust_RI_2025-11; expected 466266.0
quietly summarize value if role == "c_RI_2025-11"
assert r(N) == 1
scalar f1436 = r(mean)
display "cust_RI_2025-11 = " %20.6f f1436
* f1437 = mwh_RI_2025-11; expected 0.45490616943976186
scalar f1437 = f1435/f1436
display "mwh_RI_2025-11 = " %20.6f f1437
* f1438 = sales_RI_2025-12; expected 282003.95
quietly summarize value if role == "s_RI_2025-12"
assert r(N) == 1
scalar f1438 = r(mean)
display "sales_RI_2025-12 = " %20.6f f1438
* f1439 = cust_RI_2025-12; expected 467314.0
quietly summarize value if role == "c_RI_2025-12"
assert r(N) == 1
scalar f1439 = r(mean)
display "cust_RI_2025-12 = " %20.6f f1439
* f1440 = mwh_RI_2025-12; expected 0.6034570973692207
scalar f1440 = f1438/f1439
display "mwh_RI_2025-12 = " %20.6f f1440
* f1441 = sales_SC_2025-01; expected 3803375.74
quietly summarize value if role == "s_SC_2025-01"
assert r(N) == 1
scalar f1441 = r(mean)
display "sales_SC_2025-01 = " %20.6f f1441
* f1442 = cust_SC_2025-01; expected 2603261.0
quietly summarize value if role == "c_SC_2025-01"
assert r(N) == 1
scalar f1442 = r(mean)
display "cust_SC_2025-01 = " %20.6f f1442
* f1443 = mwh_SC_2025-01; expected 1.461004386421492
scalar f1443 = f1441/f1442
display "mwh_SC_2025-01 = " %20.6f f1443
* f1444 = sales_SC_2025-02; expected 2718813.44
quietly summarize value if role == "s_SC_2025-02"
assert r(N) == 1
scalar f1444 = r(mean)
display "sales_SC_2025-02 = " %20.6f f1444
* f1445 = cust_SC_2025-02; expected 2601938.0
quietly summarize value if role == "c_SC_2025-02"
assert r(N) == 1
scalar f1445 = r(mean)
display "cust_SC_2025-02 = " %20.6f f1445
* f1446 = mwh_SC_2025-02; expected 1.044918610666357
scalar f1446 = f1444/f1445
display "mwh_SC_2025-02 = " %20.6f f1446
* f1447 = sales_SC_2025-03; expected 2211311.27
quietly summarize value if role == "s_SC_2025-03"
assert r(N) == 1
scalar f1447 = r(mean)
display "sales_SC_2025-03 = " %20.6f f1447
* f1448 = cust_SC_2025-03; expected 2598451.0
quietly summarize value if role == "c_SC_2025-03"
assert r(N) == 1
scalar f1448 = r(mean)
display "cust_SC_2025-03 = " %20.6f f1448
* f1449 = mwh_SC_2025-03; expected 0.8510113409873805
scalar f1449 = f1447/f1448
display "mwh_SC_2025-03 = " %20.6f f1449
* f1450 = sales_SC_2025-04; expected 2031691.19
quietly summarize value if role == "s_SC_2025-04"
assert r(N) == 1
scalar f1450 = r(mean)
display "sales_SC_2025-04 = " %20.6f f1450
* f1451 = cust_SC_2025-04; expected 2616845.0
quietly summarize value if role == "c_SC_2025-04"
assert r(N) == 1
scalar f1451 = r(mean)
display "cust_SC_2025-04 = " %20.6f f1451
* f1452 = mwh_SC_2025-04; expected 0.7763895798184455
scalar f1452 = f1450/f1451
display "mwh_SC_2025-04 = " %20.6f f1452
* f1453 = sales_SC_2025-05; expected 2397683.55
quietly summarize value if role == "s_SC_2025-05"
assert r(N) == 1
scalar f1453 = r(mean)
display "sales_SC_2025-05 = " %20.6f f1453
* f1454 = cust_SC_2025-05; expected 2637155.0
quietly summarize value if role == "c_SC_2025-05"
assert r(N) == 1
scalar f1454 = r(mean)
display "cust_SC_2025-05 = " %20.6f f1454
* f1455 = mwh_SC_2025-05; expected 0.9091932594026516
scalar f1455 = f1453/f1454
display "mwh_SC_2025-05 = " %20.6f f1455
* f1456 = sales_SC_2025-06; expected 3239081.0
quietly summarize value if role == "s_SC_2025-06"
assert r(N) == 1
scalar f1456 = r(mean)
display "sales_SC_2025-06 = " %20.6f f1456
* f1457 = cust_SC_2025-06; expected 2618639.0
quietly summarize value if role == "c_SC_2025-06"
assert r(N) == 1
scalar f1457 = r(mean)
display "cust_SC_2025-06 = " %20.6f f1457
* f1458 = mwh_SC_2025-06; expected 1.2369330022198555
scalar f1458 = f1456/f1457
display "mwh_SC_2025-06 = " %20.6f f1458
* f1459 = sales_SC_2025-07; expected 3927015.02
quietly summarize value if role == "s_SC_2025-07"
assert r(N) == 1
scalar f1459 = r(mean)
display "sales_SC_2025-07 = " %20.6f f1459
* f1460 = cust_SC_2025-07; expected 2621118.0
quietly summarize value if role == "c_SC_2025-07"
assert r(N) == 1
scalar f1460 = r(mean)
display "cust_SC_2025-07 = " %20.6f f1460
* f1461 = mwh_SC_2025-07; expected 1.4982213772901487
scalar f1461 = f1459/f1460
display "mwh_SC_2025-07 = " %20.6f f1461
* f1462 = sales_SC_2025-08; expected 3298661.06
quietly summarize value if role == "s_SC_2025-08"
assert r(N) == 1
scalar f1462 = r(mean)
display "sales_SC_2025-08 = " %20.6f f1462
* f1463 = cust_SC_2025-08; expected 2654927.0
quietly summarize value if role == "c_SC_2025-08"
assert r(N) == 1
scalar f1463 = r(mean)
display "cust_SC_2025-08 = " %20.6f f1463
* f1464 = mwh_SC_2025-08; expected 1.2424677062683833
scalar f1464 = f1462/f1463
display "mwh_SC_2025-08 = " %20.6f f1464
* f1465 = sales_SC_2025-09; expected 2687136.43
quietly summarize value if role == "s_SC_2025-09"
assert r(N) == 1
scalar f1465 = r(mean)
display "sales_SC_2025-09 = " %20.6f f1465
* f1466 = cust_SC_2025-09; expected 2647023.0
quietly summarize value if role == "c_SC_2025-09"
assert r(N) == 1
scalar f1466 = r(mean)
display "cust_SC_2025-09 = " %20.6f f1466
* f1467 = mwh_SC_2025-09; expected 1.015154167530845
scalar f1467 = f1465/f1466
display "mwh_SC_2025-09 = " %20.6f f1467
* f1468 = sales_SC_2025-10; expected 2183755.8
quietly summarize value if role == "s_SC_2025-10"
assert r(N) == 1
scalar f1468 = r(mean)
display "sales_SC_2025-10 = " %20.6f f1468
* f1469 = cust_SC_2025-10; expected 2649862.0
quietly summarize value if role == "c_SC_2025-10"
assert r(N) == 1
scalar f1469 = r(mean)
display "cust_SC_2025-10 = " %20.6f f1469
* f1470 = mwh_SC_2025-10; expected 0.8241017079379982
scalar f1470 = f1468/f1469
display "mwh_SC_2025-10 = " %20.6f f1470
* f1471 = sales_SC_2025-11; expected 2175712.08
quietly summarize value if role == "s_SC_2025-11"
assert r(N) == 1
scalar f1471 = r(mean)
display "sales_SC_2025-11 = " %20.6f f1471
* f1472 = cust_SC_2025-11; expected 2648271.0
quietly summarize value if role == "c_SC_2025-11"
assert r(N) == 1
scalar f1472 = r(mean)
display "cust_SC_2025-11 = " %20.6f f1472
* f1473 = mwh_SC_2025-11; expected 0.8215594552068123
scalar f1473 = f1471/f1472
display "mwh_SC_2025-11 = " %20.6f f1473
* f1474 = sales_SC_2025-12; expected 2974955.43
quietly summarize value if role == "s_SC_2025-12"
assert r(N) == 1
scalar f1474 = r(mean)
display "sales_SC_2025-12 = " %20.6f f1474
* f1475 = cust_SC_2025-12; expected 2653990.0
quietly summarize value if role == "c_SC_2025-12"
assert r(N) == 1
scalar f1475 = r(mean)
display "cust_SC_2025-12 = " %20.6f f1475
* f1476 = mwh_SC_2025-12; expected 1.1209369402296165
scalar f1476 = f1474/f1475
display "mwh_SC_2025-12 = " %20.6f f1476
* f1477 = sales_SD_2025-01; expected 586596.05
quietly summarize value if role == "s_SD_2025-01"
assert r(N) == 1
scalar f1477 = r(mean)
display "sales_SD_2025-01 = " %20.6f f1477
* f1478 = cust_SD_2025-01; expected 442876.0
quietly summarize value if role == "c_SD_2025-01"
assert r(N) == 1
scalar f1478 = r(mean)
display "cust_SD_2025-01 = " %20.6f f1478
* f1479 = mwh_SD_2025-01; expected 1.3245153270892982
scalar f1479 = f1477/f1478
display "mwh_SD_2025-01 = " %20.6f f1479
* f1480 = sales_SD_2025-02; expected 561232.28
quietly summarize value if role == "s_SD_2025-02"
assert r(N) == 1
scalar f1480 = r(mean)
display "sales_SD_2025-02 = " %20.6f f1480
* f1481 = cust_SD_2025-02; expected 443465.0
quietly summarize value if role == "c_SD_2025-02"
assert r(N) == 1
scalar f1481 = r(mean)
display "cust_SD_2025-02 = " %20.6f f1481
* f1482 = mwh_SD_2025-02; expected 1.2655616114011252
scalar f1482 = f1480/f1481
display "mwh_SD_2025-02 = " %20.6f f1482
* f1483 = sales_SD_2025-03; expected 470152.87
quietly summarize value if role == "s_SD_2025-03"
assert r(N) == 1
scalar f1483 = r(mean)
display "sales_SD_2025-03 = " %20.6f f1483
* f1484 = cust_SD_2025-03; expected 444260.0
quietly summarize value if role == "c_SD_2025-03"
assert r(N) == 1
scalar f1484 = r(mean)
display "cust_SD_2025-03 = " %20.6f f1484
* f1485 = mwh_SD_2025-03; expected 1.058283145005177
scalar f1485 = f1483/f1484
display "mwh_SD_2025-03 = " %20.6f f1485
* f1486 = sales_SD_2025-04; expected 374359.98
quietly summarize value if role == "s_SD_2025-04"
assert r(N) == 1
scalar f1486 = r(mean)
display "sales_SD_2025-04 = " %20.6f f1486
* f1487 = cust_SD_2025-04; expected 444751.0
quietly summarize value if role == "c_SD_2025-04"
assert r(N) == 1
scalar f1487 = r(mean)
display "cust_SD_2025-04 = " %20.6f f1487
* f1488 = mwh_SD_2025-04; expected 0.8417293721655488
scalar f1488 = f1486/f1487
display "mwh_SD_2025-04 = " %20.6f f1488
* f1489 = sales_SD_2025-05; expected 339886.94
quietly summarize value if role == "s_SD_2025-05"
assert r(N) == 1
scalar f1489 = r(mean)
display "sales_SD_2025-05 = " %20.6f f1489
* f1490 = cust_SD_2025-05; expected 445253.0
quietly summarize value if role == "c_SD_2025-05"
assert r(N) == 1
scalar f1490 = r(mean)
display "cust_SD_2025-05 = " %20.6f f1490
* f1491 = mwh_SD_2025-05; expected 0.7633568779996991
scalar f1491 = f1489/f1490
display "mwh_SD_2025-05 = " %20.6f f1491
* f1492 = sales_SD_2025-06; expected 376204.86
quietly summarize value if role == "s_SD_2025-06"
assert r(N) == 1
scalar f1492 = r(mean)
display "sales_SD_2025-06 = " %20.6f f1492
* f1493 = cust_SD_2025-06; expected 445812.0
quietly summarize value if role == "c_SD_2025-06"
assert r(N) == 1
scalar f1493 = r(mean)
display "cust_SD_2025-06 = " %20.6f f1493
* f1494 = mwh_SD_2025-06; expected 0.8438643643508923
scalar f1494 = f1492/f1493
display "mwh_SD_2025-06 = " %20.6f f1494
* f1495 = sales_SD_2025-07; expected 474202.63
quietly summarize value if role == "s_SD_2025-07"
assert r(N) == 1
scalar f1495 = r(mean)
display "sales_SD_2025-07 = " %20.6f f1495
* f1496 = cust_SD_2025-07; expected 446292.0
quietly summarize value if role == "c_SD_2025-07"
assert r(N) == 1
scalar f1496 = r(mean)
display "cust_SD_2025-07 = " %20.6f f1496
* f1497 = mwh_SD_2025-07; expected 1.0625389431134773
scalar f1497 = f1495/f1496
display "mwh_SD_2025-07 = " %20.6f f1497
* f1498 = sales_SD_2025-08; expected 451226.94
quietly summarize value if role == "s_SD_2025-08"
assert r(N) == 1
scalar f1498 = r(mean)
display "sales_SD_2025-08 = " %20.6f f1498
* f1499 = cust_SD_2025-08; expected 446945.0
quietly summarize value if role == "c_SD_2025-08"
assert r(N) == 1
scalar f1499 = r(mean)
display "cust_SD_2025-08 = " %20.6f f1499
* f1500 = mwh_SD_2025-08; expected 1.0095804629204936
scalar f1500 = f1498/f1499
display "mwh_SD_2025-08 = " %20.6f f1500
* f1501 = sales_SD_2025-09; expected 373930.73
quietly summarize value if role == "s_SD_2025-09"
assert r(N) == 1
scalar f1501 = r(mean)
display "sales_SD_2025-09 = " %20.6f f1501
* f1502 = cust_SD_2025-09; expected 447381.0
quietly summarize value if role == "c_SD_2025-09"
assert r(N) == 1
scalar f1502 = r(mean)
display "cust_SD_2025-09 = " %20.6f f1502
* f1503 = mwh_SD_2025-09; expected 0.8358216598380351
scalar f1503 = f1501/f1502
display "mwh_SD_2025-09 = " %20.6f f1503
* f1504 = sales_SD_2025-10; expected 357847.1
quietly summarize value if role == "s_SD_2025-10"
assert r(N) == 1
scalar f1504 = r(mean)
display "sales_SD_2025-10 = " %20.6f f1504
* f1505 = cust_SD_2025-10; expected 448412.0
quietly summarize value if role == "c_SD_2025-10"
assert r(N) == 1
scalar f1505 = r(mean)
display "cust_SD_2025-10 = " %20.6f f1505
* f1506 = mwh_SD_2025-10; expected 0.7980319438373638
scalar f1506 = f1504/f1505
display "mwh_SD_2025-10 = " %20.6f f1506
* f1507 = sales_SD_2025-11; expected 385020.69
quietly summarize value if role == "s_SD_2025-11"
assert r(N) == 1
scalar f1507 = r(mean)
display "sales_SD_2025-11 = " %20.6f f1507
* f1508 = cust_SD_2025-11; expected 447817.0
quietly summarize value if role == "c_SD_2025-11"
assert r(N) == 1
scalar f1508 = r(mean)
display "cust_SD_2025-11 = " %20.6f f1508
* f1509 = mwh_SD_2025-11; expected 0.8597723847017866
scalar f1509 = f1507/f1508
display "mwh_SD_2025-11 = " %20.6f f1509
* f1510 = sales_SD_2025-12; expected 516167.94
quietly summarize value if role == "s_SD_2025-12"
assert r(N) == 1
scalar f1510 = r(mean)
display "sales_SD_2025-12 = " %20.6f f1510
* f1511 = cust_SD_2025-12; expected 448916.0
quietly summarize value if role == "c_SD_2025-12"
assert r(N) == 1
scalar f1511 = r(mean)
display "cust_SD_2025-12 = " %20.6f f1511
* f1512 = mwh_SD_2025-12; expected 1.1498096303094565
scalar f1512 = f1510/f1511
display "mwh_SD_2025-12 = " %20.6f f1512
* f1513 = sales_TN_2025-01; expected 4703182.15
quietly summarize value if role == "s_TN_2025-01"
assert r(N) == 1
scalar f1513 = r(mean)
display "sales_TN_2025-01 = " %20.6f f1513
* f1514 = cust_TN_2025-01; expected 3170987.0
quietly summarize value if role == "c_TN_2025-01"
assert r(N) == 1
scalar f1514 = r(mean)
display "cust_TN_2025-01 = " %20.6f f1514
* f1515 = mwh_TN_2025-01; expected 1.4831918736973695
scalar f1515 = f1513/f1514
display "mwh_TN_2025-01 = " %20.6f f1515
* f1516 = sales_TN_2025-02; expected 4489827.71
quietly summarize value if role == "s_TN_2025-02"
assert r(N) == 1
scalar f1516 = r(mean)
display "sales_TN_2025-02 = " %20.6f f1516
* f1517 = cust_TN_2025-02; expected 3174687.0
quietly summarize value if role == "c_TN_2025-02"
assert r(N) == 1
scalar f1517 = r(mean)
display "cust_TN_2025-02 = " %20.6f f1517
* f1518 = mwh_TN_2025-02; expected 1.4142583851573398
scalar f1518 = f1516/f1517
display "mwh_TN_2025-02 = " %20.6f f1518
* f1519 = sales_TN_2025-03; expected 3571484.46
quietly summarize value if role == "s_TN_2025-03"
assert r(N) == 1
scalar f1519 = r(mean)
display "sales_TN_2025-03 = " %20.6f f1519
* f1520 = cust_TN_2025-03; expected 3177700.0
quietly summarize value if role == "c_TN_2025-03"
assert r(N) == 1
scalar f1520 = r(mean)
display "cust_TN_2025-03 = " %20.6f f1520
* f1521 = mwh_TN_2025-03; expected 1.1239212197501338
scalar f1521 = f1519/f1520
display "mwh_TN_2025-03 = " %20.6f f1521
* f1522 = sales_TN_2025-04; expected 2804917.37
quietly summarize value if role == "s_TN_2025-04"
assert r(N) == 1
scalar f1522 = r(mean)
display "sales_TN_2025-04 = " %20.6f f1522
* f1523 = cust_TN_2025-04; expected 3192159.0
quietly summarize value if role == "c_TN_2025-04"
assert r(N) == 1
scalar f1523 = r(mean)
display "cust_TN_2025-04 = " %20.6f f1523
* f1524 = mwh_TN_2025-04; expected 0.8786897425848775
scalar f1524 = f1522/f1523
display "mwh_TN_2025-04 = " %20.6f f1524
* f1525 = sales_TN_2025-05; expected 2842508.93
quietly summarize value if role == "s_TN_2025-05"
assert r(N) == 1
scalar f1525 = r(mean)
display "sales_TN_2025-05 = " %20.6f f1525
* f1526 = cust_TN_2025-05; expected 3196557.0
quietly summarize value if role == "c_TN_2025-05"
assert r(N) == 1
scalar f1526 = r(mean)
display "cust_TN_2025-05 = " %20.6f f1526
* f1527 = mwh_TN_2025-05; expected 0.8892408081570266
scalar f1527 = f1525/f1526
display "mwh_TN_2025-05 = " %20.6f f1527
* f1528 = sales_TN_2025-06; expected 3521382.96
quietly summarize value if role == "s_TN_2025-06"
assert r(N) == 1
scalar f1528 = r(mean)
display "sales_TN_2025-06 = " %20.6f f1528
* f1529 = cust_TN_2025-06; expected 3203361.0
quietly summarize value if role == "c_TN_2025-06"
assert r(N) == 1
scalar f1529 = r(mean)
display "cust_TN_2025-06 = " %20.6f f1529
* f1530 = mwh_TN_2025-06; expected 1.0992775900062466
scalar f1530 = f1528/f1529
display "mwh_TN_2025-06 = " %20.6f f1530
* f1531 = sales_TN_2025-07; expected 4874018.31
quietly summarize value if role == "s_TN_2025-07"
assert r(N) == 1
scalar f1531 = r(mean)
display "sales_TN_2025-07 = " %20.6f f1531
* f1532 = cust_TN_2025-07; expected 3212519.0
quietly summarize value if role == "c_TN_2025-07"
assert r(N) == 1
scalar f1532 = r(mean)
display "cust_TN_2025-07 = " %20.6f f1532
* f1533 = mwh_TN_2025-07; expected 1.5171951698962713
scalar f1533 = f1531/f1532
display "mwh_TN_2025-07 = " %20.6f f1533
* f1534 = sales_TN_2025-08; expected 4863108.59
quietly summarize value if role == "s_TN_2025-08"
assert r(N) == 1
scalar f1534 = r(mean)
display "sales_TN_2025-08 = " %20.6f f1534
* f1535 = cust_TN_2025-08; expected 3201287.0
quietly summarize value if role == "c_TN_2025-08"
assert r(N) == 1
scalar f1535 = r(mean)
display "cust_TN_2025-08 = " %20.6f f1535
* f1536 = mwh_TN_2025-08; expected 1.5191104671339994
scalar f1536 = f1534/f1535
display "mwh_TN_2025-08 = " %20.6f f1536
* f1537 = sales_TN_2025-09; expected 3802552.63
quietly summarize value if role == "s_TN_2025-09"
assert r(N) == 1
scalar f1537 = r(mean)
display "sales_TN_2025-09 = " %20.6f f1537
* f1538 = cust_TN_2025-09; expected 3214919.0
quietly summarize value if role == "c_TN_2025-09"
assert r(N) == 1
scalar f1538 = r(mean)
display "cust_TN_2025-09 = " %20.6f f1538
* f1539 = mwh_TN_2025-09; expected 1.182783339175886
scalar f1539 = f1537/f1538
display "mwh_TN_2025-09 = " %20.6f f1539
* f1540 = sales_TN_2025-10; expected 3100573.96
quietly summarize value if role == "s_TN_2025-10"
assert r(N) == 1
scalar f1540 = r(mean)
display "sales_TN_2025-10 = " %20.6f f1540
* f1541 = cust_TN_2025-10; expected 3215273.0
quietly summarize value if role == "c_TN_2025-10"
assert r(N) == 1
scalar f1541 = r(mean)
display "cust_TN_2025-10 = " %20.6f f1541
* f1542 = mwh_TN_2025-10; expected 0.9643268114402727
scalar f1542 = f1540/f1541
display "mwh_TN_2025-10 = " %20.6f f1542
* f1543 = sales_TN_2025-11; expected 2803754.15
quietly summarize value if role == "s_TN_2025-11"
assert r(N) == 1
scalar f1543 = r(mean)
display "sales_TN_2025-11 = " %20.6f f1543
* f1544 = cust_TN_2025-11; expected 3215082.0
quietly summarize value if role == "c_TN_2025-11"
assert r(N) == 1
scalar f1544 = r(mean)
display "cust_TN_2025-11 = " %20.6f f1544
* f1545 = mwh_TN_2025-11; expected 0.8720630298076378
scalar f1545 = f1543/f1544
display "mwh_TN_2025-11 = " %20.6f f1545
* f1546 = sales_TN_2025-12; expected 3942796.78
quietly summarize value if role == "s_TN_2025-12"
assert r(N) == 1
scalar f1546 = r(mean)
display "sales_TN_2025-12 = " %20.6f f1546
* f1547 = cust_TN_2025-12; expected 3219321.0
quietly summarize value if role == "c_TN_2025-12"
assert r(N) == 1
scalar f1547 = r(mean)
display "cust_TN_2025-12 = " %20.6f f1547
* f1548 = mwh_TN_2025-12; expected 1.2247293078260912
scalar f1548 = f1546/f1547
display "mwh_TN_2025-12 = " %20.6f f1548
* f1549 = sales_TX_2025-01; expected 15033229.25
quietly summarize value if role == "s_TX_2025-01"
assert r(N) == 1
scalar f1549 = r(mean)
display "sales_TX_2025-01 = " %20.6f f1549
* f1550 = cust_TX_2025-01; expected 12673375.0
quietly summarize value if role == "c_TX_2025-01"
assert r(N) == 1
scalar f1550 = r(mean)
display "cust_TX_2025-01 = " %20.6f f1550
* f1551 = mwh_TX_2025-01; expected 1.1862056673932555
scalar f1551 = f1549/f1550
display "mwh_TX_2025-01 = " %20.6f f1551
* f1552 = sales_TX_2025-02; expected 13172092.34
quietly summarize value if role == "s_TX_2025-02"
assert r(N) == 1
scalar f1552 = r(mean)
display "sales_TX_2025-02 = " %20.6f f1552
* f1553 = cust_TX_2025-02; expected 12630920.0
quietly summarize value if role == "c_TX_2025-02"
assert r(N) == 1
scalar f1553 = r(mean)
display "cust_TX_2025-02 = " %20.6f f1553
* f1554 = mwh_TX_2025-02; expected 1.042845045333198
scalar f1554 = f1552/f1553
display "mwh_TX_2025-02 = " %20.6f f1554
* f1555 = sales_TX_2025-03; expected 10909108.87
quietly summarize value if role == "s_TX_2025-03"
assert r(N) == 1
scalar f1555 = r(mean)
display "sales_TX_2025-03 = " %20.6f f1555
* f1556 = cust_TX_2025-03; expected 12786172.0
quietly summarize value if role == "c_TX_2025-03"
assert r(N) == 1
scalar f1556 = r(mean)
display "cust_TX_2025-03 = " %20.6f f1556
* f1557 = mwh_TX_2025-03; expected 0.8531958486089503
scalar f1557 = f1555/f1556
display "mwh_TX_2025-03 = " %20.6f f1557
* f1558 = sales_TX_2025-04; expected 10529132.09
quietly summarize value if role == "s_TX_2025-04"
assert r(N) == 1
scalar f1558 = r(mean)
display "sales_TX_2025-04 = " %20.6f f1558
* f1559 = cust_TX_2025-04; expected 12745219.0
quietly summarize value if role == "c_TX_2025-04"
assert r(N) == 1
scalar f1559 = r(mean)
display "cust_TX_2025-04 = " %20.6f f1559
* f1560 = mwh_TX_2025-04; expected 0.8261240618933264
scalar f1560 = f1558/f1559
display "mwh_TX_2025-04 = " %20.6f f1560
* f1561 = sales_TX_2025-05; expected 12982915.56
quietly summarize value if role == "s_TX_2025-05"
assert r(N) == 1
scalar f1561 = r(mean)
display "sales_TX_2025-05 = " %20.6f f1561
* f1562 = cust_TX_2025-05; expected 12747124.0
quietly summarize value if role == "c_TX_2025-05"
assert r(N) == 1
scalar f1562 = r(mean)
display "cust_TX_2025-05 = " %20.6f f1562
* f1563 = mwh_TX_2025-05; expected 1.0184976281708722
scalar f1563 = f1561/f1562
display "mwh_TX_2025-05 = " %20.6f f1563
* f1564 = sales_TX_2025-06; expected 16439214.45
quietly summarize value if role == "s_TX_2025-06"
assert r(N) == 1
scalar f1564 = r(mean)
display "sales_TX_2025-06 = " %20.6f f1564
* f1565 = cust_TX_2025-06; expected 12799475.0
quietly summarize value if role == "c_TX_2025-06"
assert r(N) == 1
scalar f1565 = r(mean)
display "cust_TX_2025-06 = " %20.6f f1565
* f1566 = mwh_TX_2025-06; expected 1.2843663079931011
scalar f1566 = f1564/f1565
display "mwh_TX_2025-06 = " %20.6f f1566
* f1567 = sales_TX_2025-07; expected 18983818.43
quietly summarize value if role == "s_TX_2025-07"
assert r(N) == 1
scalar f1567 = r(mean)
display "sales_TX_2025-07 = " %20.6f f1567
* f1568 = cust_TX_2025-07; expected 12832226.0
quietly summarize value if role == "c_TX_2025-07"
assert r(N) == 1
scalar f1568 = r(mean)
display "cust_TX_2025-07 = " %20.6f f1568
* f1569 = mwh_TX_2025-07; expected 1.4793862288585005
scalar f1569 = f1567/f1568
display "mwh_TX_2025-07 = " %20.6f f1569
* f1570 = sales_TX_2025-08; expected 19378368.16
quietly summarize value if role == "s_TX_2025-08"
assert r(N) == 1
scalar f1570 = r(mean)
display "sales_TX_2025-08 = " %20.6f f1570
* f1571 = cust_TX_2025-08; expected 12850422.0
quietly summarize value if role == "c_TX_2025-08"
assert r(N) == 1
scalar f1571 = r(mean)
display "cust_TX_2025-08 = " %20.6f f1571
* f1572 = mwh_TX_2025-08; expected 1.5079946915362001
scalar f1572 = f1570/f1571
display "mwh_TX_2025-08 = " %20.6f f1572
* f1573 = sales_TX_2025-09; expected 16683104.47
quietly summarize value if role == "s_TX_2025-09"
assert r(N) == 1
scalar f1573 = r(mean)
display "sales_TX_2025-09 = " %20.6f f1573
* f1574 = cust_TX_2025-09; expected 12861438.0
quietly summarize value if role == "c_TX_2025-09"
assert r(N) == 1
scalar f1574 = r(mean)
display "cust_TX_2025-09 = " %20.6f f1574
* f1575 = mwh_TX_2025-09; expected 1.2971414603872444
scalar f1575 = f1573/f1574
display "mwh_TX_2025-09 = " %20.6f f1575
* f1576 = sales_TX_2025-10; expected 13957719.36
quietly summarize value if role == "s_TX_2025-10"
assert r(N) == 1
scalar f1576 = r(mean)
display "sales_TX_2025-10 = " %20.6f f1576
* f1577 = cust_TX_2025-10; expected 12920516.0
quietly summarize value if role == "c_TX_2025-10"
assert r(N) == 1
scalar f1577 = r(mean)
display "cust_TX_2025-10 = " %20.6f f1577
* f1578 = mwh_TX_2025-10; expected 1.0802756917757774
scalar f1578 = f1576/f1577
display "mwh_TX_2025-10 = " %20.6f f1578
* f1579 = sales_TX_2025-11; expected 10320767.22
quietly summarize value if role == "s_TX_2025-11"
assert r(N) == 1
scalar f1579 = r(mean)
display "sales_TX_2025-11 = " %20.6f f1579
* f1580 = cust_TX_2025-11; expected 12790947.0
quietly summarize value if role == "c_TX_2025-11"
assert r(N) == 1
scalar f1580 = r(mean)
display "cust_TX_2025-11 = " %20.6f f1580
* f1581 = mwh_TX_2025-11; expected 0.8068806179870811
scalar f1581 = f1579/f1580
display "mwh_TX_2025-11 = " %20.6f f1581
* f1582 = sales_TX_2025-12; expected 12068658.81
quietly summarize value if role == "s_TX_2025-12"
assert r(N) == 1
scalar f1582 = r(mean)
display "sales_TX_2025-12 = " %20.6f f1582
* f1583 = cust_TX_2025-12; expected 12891970.0
quietly summarize value if role == "c_TX_2025-12"
assert r(N) == 1
scalar f1583 = r(mean)
display "cust_TX_2025-12 = " %20.6f f1583
* f1584 = mwh_TX_2025-12; expected 0.9361376740715345
scalar f1584 = f1582/f1583
display "mwh_TX_2025-12 = " %20.6f f1584
* f1585 = sales_UT_2025-01; expected 1012654.21
quietly summarize value if role == "s_UT_2025-01"
assert r(N) == 1
scalar f1585 = r(mean)
display "sales_UT_2025-01 = " %20.6f f1585
* f1586 = cust_UT_2025-01; expected 1295212.0
quietly summarize value if role == "c_UT_2025-01"
assert r(N) == 1
scalar f1586 = r(mean)
display "cust_UT_2025-01 = " %20.6f f1586
* f1587 = mwh_UT_2025-01; expected 0.7818443698792167
scalar f1587 = f1585/f1586
display "mwh_UT_2025-01 = " %20.6f f1587
* f1588 = sales_UT_2025-02; expected 850277.55
quietly summarize value if role == "s_UT_2025-02"
assert r(N) == 1
scalar f1588 = r(mean)
display "sales_UT_2025-02 = " %20.6f f1588
* f1589 = cust_UT_2025-02; expected 1297190.0
quietly summarize value if role == "c_UT_2025-02"
assert r(N) == 1
scalar f1589 = r(mean)
display "cust_UT_2025-02 = " %20.6f f1589
* f1590 = mwh_UT_2025-02; expected 0.6554764914931506
scalar f1590 = f1588/f1589
display "mwh_UT_2025-02 = " %20.6f f1590
* f1591 = sales_UT_2025-03; expected 829168.6
quietly summarize value if role == "s_UT_2025-03"
assert r(N) == 1
scalar f1591 = r(mean)
display "sales_UT_2025-03 = " %20.6f f1591
* f1592 = cust_UT_2025-03; expected 1298680.0
quietly summarize value if role == "c_UT_2025-03"
assert r(N) == 1
scalar f1592 = r(mean)
display "cust_UT_2025-03 = " %20.6f f1592
* f1593 = mwh_UT_2025-03; expected 0.6384702929128038
scalar f1593 = f1591/f1592
display "mwh_UT_2025-03 = " %20.6f f1593
* f1594 = sales_UT_2025-04; expected 756450.16
quietly summarize value if role == "s_UT_2025-04"
assert r(N) == 1
scalar f1594 = r(mean)
display "sales_UT_2025-04 = " %20.6f f1594
* f1595 = cust_UT_2025-04; expected 1300258.0
quietly summarize value if role == "c_UT_2025-04"
assert r(N) == 1
scalar f1595 = r(mean)
display "cust_UT_2025-04 = " %20.6f f1595
* f1596 = mwh_UT_2025-04; expected 0.5817692796352724
scalar f1596 = f1594/f1595
display "mwh_UT_2025-04 = " %20.6f f1596
* f1597 = sales_UT_2025-05; expected 866579.95
quietly summarize value if role == "s_UT_2025-05"
assert r(N) == 1
scalar f1597 = r(mean)
display "sales_UT_2025-05 = " %20.6f f1597
* f1598 = cust_UT_2025-05; expected 1302014.0
quietly summarize value if role == "c_UT_2025-05"
assert r(N) == 1
scalar f1598 = r(mean)
display "cust_UT_2025-05 = " %20.6f f1598
* f1599 = mwh_UT_2025-05; expected 0.6655688418096887
scalar f1599 = f1597/f1598
display "mwh_UT_2025-05 = " %20.6f f1599
* f1600 = sales_UT_2025-06; expected 1204179.86
quietly summarize value if role == "s_UT_2025-06"
assert r(N) == 1
scalar f1600 = r(mean)
display "sales_UT_2025-06 = " %20.6f f1600
* f1601 = cust_UT_2025-06; expected 1303502.0
quietly summarize value if role == "c_UT_2025-06"
assert r(N) == 1
scalar f1601 = r(mean)
display "cust_UT_2025-06 = " %20.6f f1601
* f1602 = mwh_UT_2025-06; expected 0.9238036151843266
scalar f1602 = f1600/f1601
display "mwh_UT_2025-06 = " %20.6f f1602
* f1603 = sales_UT_2025-07; expected 1426081.8
quietly summarize value if role == "s_UT_2025-07"
assert r(N) == 1
scalar f1603 = r(mean)
display "sales_UT_2025-07 = " %20.6f f1603
* f1604 = cust_UT_2025-07; expected 1306250.0
quietly summarize value if role == "c_UT_2025-07"
assert r(N) == 1
scalar f1604 = r(mean)
display "cust_UT_2025-07 = " %20.6f f1604
* f1605 = mwh_UT_2025-07; expected 1.0917372631578948
scalar f1605 = f1603/f1604
display "mwh_UT_2025-07 = " %20.6f f1605
* f1606 = sales_UT_2025-08; expected 1387038.18
quietly summarize value if role == "s_UT_2025-08"
assert r(N) == 1
scalar f1606 = r(mean)
display "sales_UT_2025-08 = " %20.6f f1606
* f1607 = cust_UT_2025-08; expected 1308680.0
quietly summarize value if role == "c_UT_2025-08"
assert r(N) == 1
scalar f1607 = r(mean)
display "cust_UT_2025-08 = " %20.6f f1607
* f1608 = mwh_UT_2025-08; expected 1.0598757373842345
scalar f1608 = f1606/f1607
display "mwh_UT_2025-08 = " %20.6f f1608
* f1609 = sales_UT_2025-09; expected 1046783.92
quietly summarize value if role == "s_UT_2025-09"
assert r(N) == 1
scalar f1609 = r(mean)
display "sales_UT_2025-09 = " %20.6f f1609
* f1610 = cust_UT_2025-09; expected 1310406.0
quietly summarize value if role == "c_UT_2025-09"
assert r(N) == 1
scalar f1610 = r(mean)
display "cust_UT_2025-09 = " %20.6f f1610
* f1611 = mwh_UT_2025-09; expected 0.79882412015818
scalar f1611 = f1609/f1610
display "mwh_UT_2025-09 = " %20.6f f1611
* f1612 = sales_UT_2025-10; expected 813771.6
quietly summarize value if role == "s_UT_2025-10"
assert r(N) == 1
scalar f1612 = r(mean)
display "sales_UT_2025-10 = " %20.6f f1612
* f1613 = cust_UT_2025-10; expected 1312155.0
quietly summarize value if role == "c_UT_2025-10"
assert r(N) == 1
scalar f1613 = r(mean)
display "cust_UT_2025-10 = " %20.6f f1613
* f1614 = mwh_UT_2025-10; expected 0.6201794757479109
scalar f1614 = f1612/f1613
display "mwh_UT_2025-10 = " %20.6f f1614
* f1615 = sales_UT_2025-11; expected 814434.1
quietly summarize value if role == "s_UT_2025-11"
assert r(N) == 1
scalar f1615 = r(mean)
display "sales_UT_2025-11 = " %20.6f f1615
* f1616 = cust_UT_2025-11; expected 1314788.0
quietly summarize value if role == "c_UT_2025-11"
assert r(N) == 1
scalar f1616 = r(mean)
display "cust_UT_2025-11 = " %20.6f f1616
* f1617 = mwh_UT_2025-11; expected 0.619441385227124
scalar f1617 = f1615/f1616
display "mwh_UT_2025-11 = " %20.6f f1617
* f1618 = sales_UT_2025-12; expected 915065.08
quietly summarize value if role == "s_UT_2025-12"
assert r(N) == 1
scalar f1618 = r(mean)
display "sales_UT_2025-12 = " %20.6f f1618
* f1619 = cust_UT_2025-12; expected 1316984.0
quietly summarize value if role == "c_UT_2025-12"
assert r(N) == 1
scalar f1619 = r(mean)
display "cust_UT_2025-12 = " %20.6f f1619
* f1620 = mwh_UT_2025-12; expected 0.694818676612624
scalar f1620 = f1618/f1619
display "mwh_UT_2025-12 = " %20.6f f1620
* f1621 = sales_VA_2025-01; expected 5969325.16
quietly summarize value if role == "s_VA_2025-01"
assert r(N) == 1
scalar f1621 = r(mean)
display "sales_VA_2025-01 = " %20.6f f1621
* f1622 = cust_VA_2025-01; expected 3667462.0
quietly summarize value if role == "c_VA_2025-01"
assert r(N) == 1
scalar f1622 = r(mean)
display "cust_VA_2025-01 = " %20.6f f1622
* f1623 = mwh_VA_2025-01; expected 1.6276447199725588
scalar f1623 = f1621/f1622
display "mwh_VA_2025-01 = " %20.6f f1623
* f1624 = sales_VA_2025-02; expected 4407664.84
quietly summarize value if role == "s_VA_2025-02"
assert r(N) == 1
scalar f1624 = r(mean)
display "sales_VA_2025-02 = " %20.6f f1624
* f1625 = cust_VA_2025-02; expected 3667557.0
quietly summarize value if role == "c_VA_2025-02"
assert r(N) == 1
scalar f1625 = r(mean)
display "cust_VA_2025-02 = " %20.6f f1625
* f1626 = mwh_VA_2025-02; expected 1.2017985923599823
scalar f1626 = f1624/f1625
display "mwh_VA_2025-02 = " %20.6f f1626
* f1627 = sales_VA_2025-03; expected 3450520.24
quietly summarize value if role == "s_VA_2025-03"
assert r(N) == 1
scalar f1627 = r(mean)
display "sales_VA_2025-03 = " %20.6f f1627
* f1628 = cust_VA_2025-03; expected 3670357.0
quietly summarize value if role == "c_VA_2025-03"
assert r(N) == 1
scalar f1628 = r(mean)
display "cust_VA_2025-03 = " %20.6f f1628
* f1629 = mwh_VA_2025-03; expected 0.9401048017944849
scalar f1629 = f1627/f1628
display "mwh_VA_2025-03 = " %20.6f f1629
* f1630 = sales_VA_2025-04; expected 2843651.61
quietly summarize value if role == "s_VA_2025-04"
assert r(N) == 1
scalar f1630 = r(mean)
display "sales_VA_2025-04 = " %20.6f f1630
* f1631 = cust_VA_2025-04; expected 3673815.0
quietly summarize value if role == "c_VA_2025-04"
assert r(N) == 1
scalar f1631 = r(mean)
display "cust_VA_2025-04 = " %20.6f f1631
* f1632 = mwh_VA_2025-04; expected 0.7740323369576312
scalar f1632 = f1630/f1631
display "mwh_VA_2025-04 = " %20.6f f1632
* f1633 = sales_VA_2025-05; expected 2964701.92
quietly summarize value if role == "s_VA_2025-05"
assert r(N) == 1
scalar f1633 = r(mean)
display "sales_VA_2025-05 = " %20.6f f1633
* f1634 = cust_VA_2025-05; expected 3675148.0
quietly summarize value if role == "c_VA_2025-05"
assert r(N) == 1
scalar f1634 = r(mean)
display "cust_VA_2025-05 = " %20.6f f1634
* f1635 = mwh_VA_2025-05; expected 0.8066891238121566
scalar f1635 = f1633/f1634
display "mwh_VA_2025-05 = " %20.6f f1635
* f1636 = sales_VA_2025-06; expected 4216530.61
quietly summarize value if role == "s_VA_2025-06"
assert r(N) == 1
scalar f1636 = r(mean)
display "sales_VA_2025-06 = " %20.6f f1636
* f1637 = cust_VA_2025-06; expected 3681671.0
quietly summarize value if role == "c_VA_2025-06"
assert r(N) == 1
scalar f1637 = r(mean)
display "cust_VA_2025-06 = " %20.6f f1637
* f1638 = mwh_VA_2025-06; expected 1.145276318823708
scalar f1638 = f1636/f1637
display "mwh_VA_2025-06 = " %20.6f f1638
* f1639 = sales_VA_2025-07; expected 5052115.86
quietly summarize value if role == "s_VA_2025-07"
assert r(N) == 1
scalar f1639 = r(mean)
display "sales_VA_2025-07 = " %20.6f f1639
* f1640 = cust_VA_2025-07; expected 3686683.0
quietly summarize value if role == "c_VA_2025-07"
assert r(N) == 1
scalar f1640 = r(mean)
display "cust_VA_2025-07 = " %20.6f f1640
* f1641 = mwh_VA_2025-07; expected 1.3703689359784934
scalar f1641 = f1639/f1640
display "mwh_VA_2025-07 = " %20.6f f1641
* f1642 = sales_VA_2025-08; expected 3941418.58
quietly summarize value if role == "s_VA_2025-08"
assert r(N) == 1
scalar f1642 = r(mean)
display "sales_VA_2025-08 = " %20.6f f1642
* f1643 = cust_VA_2025-08; expected 3691588.0
quietly summarize value if role == "c_VA_2025-08"
assert r(N) == 1
scalar f1643 = r(mean)
display "cust_VA_2025-08 = " %20.6f f1643
* f1644 = mwh_VA_2025-08; expected 1.0676756398601361
scalar f1644 = f1642/f1643
display "mwh_VA_2025-08 = " %20.6f f1644
* f1645 = sales_VA_2025-09; expected 3211113.59
quietly summarize value if role == "s_VA_2025-09"
assert r(N) == 1
scalar f1645 = r(mean)
display "sales_VA_2025-09 = " %20.6f f1645
* f1646 = cust_VA_2025-09; expected 3694870.0
quietly summarize value if role == "c_VA_2025-09"
assert r(N) == 1
scalar f1646 = r(mean)
display "cust_VA_2025-09 = " %20.6f f1646
* f1647 = mwh_VA_2025-09; expected 0.8690734964964938
scalar f1647 = f1645/f1646
display "mwh_VA_2025-09 = " %20.6f f1647
* f1648 = sales_VA_2025-10; expected 2832773.24
quietly summarize value if role == "s_VA_2025-10"
assert r(N) == 1
scalar f1648 = r(mean)
display "sales_VA_2025-10 = " %20.6f f1648
* f1649 = cust_VA_2025-10; expected 3699199.0
quietly summarize value if role == "c_VA_2025-10"
assert r(N) == 1
scalar f1649 = r(mean)
display "cust_VA_2025-10 = " %20.6f f1649
* f1650 = mwh_VA_2025-10; expected 0.7657801702476672
scalar f1650 = f1648/f1649
display "mwh_VA_2025-10 = " %20.6f f1650
* f1651 = sales_VA_2025-11; expected 3289737.36
quietly summarize value if role == "s_VA_2025-11"
assert r(N) == 1
scalar f1651 = r(mean)
display "sales_VA_2025-11 = " %20.6f f1651
* f1652 = cust_VA_2025-11; expected 3700670.0
quietly summarize value if role == "c_VA_2025-11"
assert r(N) == 1
scalar f1652 = r(mean)
display "cust_VA_2025-11 = " %20.6f f1652
* f1653 = mwh_VA_2025-11; expected 0.8889572320687875
scalar f1653 = f1651/f1652
display "mwh_VA_2025-11 = " %20.6f f1653
* f1654 = sales_VA_2025-12; expected 4993161.0
quietly summarize value if role == "s_VA_2025-12"
assert r(N) == 1
scalar f1654 = r(mean)
display "sales_VA_2025-12 = " %20.6f f1654
* f1655 = cust_VA_2025-12; expected 3704962.0
quietly summarize value if role == "c_VA_2025-12"
assert r(N) == 1
scalar f1655 = r(mean)
display "cust_VA_2025-12 = " %20.6f f1655
* f1656 = mwh_VA_2025-12; expected 1.3476956038955326
scalar f1656 = f1654/f1655
display "mwh_VA_2025-12 = " %20.6f f1656
* f1657 = sales_VT_2025-01; expected 240389.35
quietly summarize value if role == "s_VT_2025-01"
assert r(N) == 1
scalar f1657 = r(mean)
display "sales_VT_2025-01 = " %20.6f f1657
* f1658 = cust_VT_2025-01; expected 312564.0
quietly summarize value if role == "c_VT_2025-01"
assert r(N) == 1
scalar f1658 = r(mean)
display "cust_VT_2025-01 = " %20.6f f1658
* f1659 = mwh_VT_2025-01; expected 0.76908841069349
scalar f1659 = f1657/f1658
display "mwh_VT_2025-01 = " %20.6f f1659
* f1660 = sales_VT_2025-02; expected 215985.53
quietly summarize value if role == "s_VT_2025-02"
assert r(N) == 1
scalar f1660 = r(mean)
display "sales_VT_2025-02 = " %20.6f f1660
* f1661 = cust_VT_2025-02; expected 312162.0
quietly summarize value if role == "c_VT_2025-02"
assert r(N) == 1
scalar f1661 = r(mean)
display "cust_VT_2025-02 = " %20.6f f1661
* f1662 = mwh_VT_2025-02; expected 0.691902057265138
scalar f1662 = f1660/f1661
display "mwh_VT_2025-02 = " %20.6f f1662
* f1663 = sales_VT_2025-03; expected 189653.87
quietly summarize value if role == "s_VT_2025-03"
assert r(N) == 1
scalar f1663 = r(mean)
display "sales_VT_2025-03 = " %20.6f f1663
* f1664 = cust_VT_2025-03; expected 312716.0
quietly summarize value if role == "c_VT_2025-03"
assert r(N) == 1
scalar f1664 = r(mean)
display "cust_VT_2025-03 = " %20.6f f1664
* f1665 = mwh_VT_2025-03; expected 0.6064731897312577
scalar f1665 = f1663/f1664
display "mwh_VT_2025-03 = " %20.6f f1665
* f1666 = sales_VT_2025-04; expected 157297.3
quietly summarize value if role == "s_VT_2025-04"
assert r(N) == 1
scalar f1666 = r(mean)
display "sales_VT_2025-04 = " %20.6f f1666
* f1667 = cust_VT_2025-04; expected 313216.0
quietly summarize value if role == "c_VT_2025-04"
assert r(N) == 1
scalar f1667 = r(mean)
display "cust_VT_2025-04 = " %20.6f f1667
* f1668 = mwh_VT_2025-04; expected 0.5022007177155701
scalar f1668 = f1666/f1667
display "mwh_VT_2025-04 = " %20.6f f1668
* f1669 = sales_VT_2025-05; expected 147187.53
quietly summarize value if role == "s_VT_2025-05"
assert r(N) == 1
scalar f1669 = r(mean)
display "sales_VT_2025-05 = " %20.6f f1669
* f1670 = cust_VT_2025-05; expected 313965.0
quietly summarize value if role == "c_VT_2025-05"
assert r(N) == 1
scalar f1670 = r(mean)
display "cust_VT_2025-05 = " %20.6f f1670
* f1671 = mwh_VT_2025-05; expected 0.4688023505804787
scalar f1671 = f1669/f1670
display "mwh_VT_2025-05 = " %20.6f f1671
* f1672 = sales_VT_2025-06; expected 166285.23
quietly summarize value if role == "s_VT_2025-06"
assert r(N) == 1
scalar f1672 = r(mean)
display "sales_VT_2025-06 = " %20.6f f1672
* f1673 = cust_VT_2025-06; expected 314754.0
quietly summarize value if role == "c_VT_2025-06"
assert r(N) == 1
scalar f1673 = r(mean)
display "cust_VT_2025-06 = " %20.6f f1673
* f1674 = mwh_VT_2025-06; expected 0.5283021979069369
scalar f1674 = f1672/f1673
display "mwh_VT_2025-06 = " %20.6f f1674
* f1675 = sales_VT_2025-07; expected 208756.86
quietly summarize value if role == "s_VT_2025-07"
assert r(N) == 1
scalar f1675 = r(mean)
display "sales_VT_2025-07 = " %20.6f f1675
* f1676 = cust_VT_2025-07; expected 314433.0
quietly summarize value if role == "c_VT_2025-07"
assert r(N) == 1
scalar f1676 = r(mean)
display "cust_VT_2025-07 = " %20.6f f1676
* f1677 = mwh_VT_2025-07; expected 0.6639152379044184
scalar f1677 = f1675/f1676
display "mwh_VT_2025-07 = " %20.6f f1677
* f1678 = sales_VT_2025-08; expected 186013.76
quietly summarize value if role == "s_VT_2025-08"
assert r(N) == 1
scalar f1678 = r(mean)
display "sales_VT_2025-08 = " %20.6f f1678
* f1679 = cust_VT_2025-08; expected 314906.0
quietly summarize value if role == "c_VT_2025-08"
assert r(N) == 1
scalar f1679 = r(mean)
display "cust_VT_2025-08 = " %20.6f f1679
* f1680 = mwh_VT_2025-08; expected 0.5906961442462195
scalar f1680 = f1678/f1679
display "mwh_VT_2025-08 = " %20.6f f1680
* f1681 = sales_VT_2025-09; expected 148127.01
quietly summarize value if role == "s_VT_2025-09"
assert r(N) == 1
scalar f1681 = r(mean)
display "sales_VT_2025-09 = " %20.6f f1681
* f1682 = cust_VT_2025-09; expected 314771.0
quietly summarize value if role == "c_VT_2025-09"
assert r(N) == 1
scalar f1682 = r(mean)
display "cust_VT_2025-09 = " %20.6f f1682
* f1683 = mwh_VT_2025-09; expected 0.47058658516826524
scalar f1683 = f1681/f1682
display "mwh_VT_2025-09 = " %20.6f f1683
* f1684 = sales_VT_2025-10; expected 152754.56
quietly summarize value if role == "s_VT_2025-10"
assert r(N) == 1
scalar f1684 = r(mean)
display "sales_VT_2025-10 = " %20.6f f1684
* f1685 = cust_VT_2025-10; expected 314936.0
quietly summarize value if role == "c_VT_2025-10"
assert r(N) == 1
scalar f1685 = r(mean)
display "cust_VT_2025-10 = " %20.6f f1685
* f1686 = mwh_VT_2025-10; expected 0.4850336576320268
scalar f1686 = f1684/f1685
display "mwh_VT_2025-10 = " %20.6f f1686
* f1687 = sales_VT_2025-11; expected 181426.14
quietly summarize value if role == "s_VT_2025-11"
assert r(N) == 1
scalar f1687 = r(mean)
display "sales_VT_2025-11 = " %20.6f f1687
* f1688 = cust_VT_2025-11; expected 314408.0
quietly summarize value if role == "c_VT_2025-11"
assert r(N) == 1
scalar f1688 = r(mean)
display "cust_VT_2025-11 = " %20.6f f1688
* f1689 = mwh_VT_2025-11; expected 0.5770404697081499
scalar f1689 = f1687/f1688
display "mwh_VT_2025-11 = " %20.6f f1689
* f1690 = sales_VT_2025-12; expected 234529.86
quietly summarize value if role == "s_VT_2025-12"
assert r(N) == 1
scalar f1690 = r(mean)
display "sales_VT_2025-12 = " %20.6f f1690
* f1691 = cust_VT_2025-12; expected 314620.0
quietly summarize value if role == "c_VT_2025-12"
assert r(N) == 1
scalar f1691 = r(mean)
display "cust_VT_2025-12 = " %20.6f f1691
* f1692 = mwh_VT_2025-12; expected 0.7454384972347593
scalar f1692 = f1690/f1691
display "mwh_VT_2025-12 = " %20.6f f1692
* f1693 = sales_WA_2025-01; expected 4569069.85
quietly summarize value if role == "s_WA_2025-01"
assert r(N) == 1
scalar f1693 = r(mean)
display "sales_WA_2025-01 = " %20.6f f1693
* f1694 = cust_WA_2025-01; expected 3397061.0
quietly summarize value if role == "c_WA_2025-01"
assert r(N) == 1
scalar f1694 = r(mean)
display "cust_WA_2025-01 = " %20.6f f1694
* f1695 = mwh_WA_2025-01; expected 1.345006713155872
scalar f1695 = f1693/f1694
display "mwh_WA_2025-01 = " %20.6f f1695
* f1696 = sales_WA_2025-02; expected 4243567.87
quietly summarize value if role == "s_WA_2025-02"
assert r(N) == 1
scalar f1696 = r(mean)
display "sales_WA_2025-02 = " %20.6f f1696
* f1697 = cust_WA_2025-02; expected 3395197.0
quietly summarize value if role == "c_WA_2025-02"
assert r(N) == 1
scalar f1697 = r(mean)
display "cust_WA_2025-02 = " %20.6f f1697
* f1698 = mwh_WA_2025-02; expected 1.2498738276453474
scalar f1698 = f1696/f1697
display "mwh_WA_2025-02 = " %20.6f f1698
* f1699 = sales_WA_2025-03; expected 3755003.2
quietly summarize value if role == "s_WA_2025-03"
assert r(N) == 1
scalar f1699 = r(mean)
display "sales_WA_2025-03 = " %20.6f f1699
* f1700 = cust_WA_2025-03; expected 3400470.0
quietly summarize value if role == "c_WA_2025-03"
assert r(N) == 1
scalar f1700 = r(mean)
display "cust_WA_2025-03 = " %20.6f f1700
* f1701 = mwh_WA_2025-03; expected 1.1042600581684296
scalar f1701 = f1699/f1700
display "mwh_WA_2025-03 = " %20.6f f1701
* f1702 = sales_WA_2025-04; expected 2926132.67
quietly summarize value if role == "s_WA_2025-04"
assert r(N) == 1
scalar f1702 = r(mean)
display "sales_WA_2025-04 = " %20.6f f1702
* f1703 = cust_WA_2025-04; expected 3405898.0
quietly summarize value if role == "c_WA_2025-04"
assert r(N) == 1
scalar f1703 = r(mean)
display "cust_WA_2025-04 = " %20.6f f1703
* f1704 = mwh_WA_2025-04; expected 0.8591369060377028
scalar f1704 = f1702/f1703
display "mwh_WA_2025-04 = " %20.6f f1704
* f1705 = sales_WA_2025-05; expected 2555196.1
quietly summarize value if role == "s_WA_2025-05"
assert r(N) == 1
scalar f1705 = r(mean)
display "sales_WA_2025-05 = " %20.6f f1705
* f1706 = cust_WA_2025-05; expected 3400758.0
quietly summarize value if role == "c_WA_2025-05"
assert r(N) == 1
scalar f1706 = r(mean)
display "cust_WA_2025-05 = " %20.6f f1706
* f1707 = mwh_WA_2025-05; expected 0.7513607554551074
scalar f1707 = f1705/f1706
display "mwh_WA_2025-05 = " %20.6f f1707
* f1708 = sales_WA_2025-06; expected 2528488.82
quietly summarize value if role == "s_WA_2025-06"
assert r(N) == 1
scalar f1708 = r(mean)
display "sales_WA_2025-06 = " %20.6f f1708
* f1709 = cust_WA_2025-06; expected 3395341.0
quietly summarize value if role == "c_WA_2025-06"
assert r(N) == 1
scalar f1709 = r(mean)
display "cust_WA_2025-06 = " %20.6f f1709
* f1710 = mwh_WA_2025-06; expected 0.7446936316558483
scalar f1710 = f1708/f1709
display "mwh_WA_2025-06 = " %20.6f f1710
* f1711 = sales_WA_2025-07; expected 2952470.15
quietly summarize value if role == "s_WA_2025-07"
assert r(N) == 1
scalar f1711 = r(mean)
display "sales_WA_2025-07 = " %20.6f f1711
* f1712 = cust_WA_2025-07; expected 3413302.0
quietly summarize value if role == "c_WA_2025-07"
assert r(N) == 1
scalar f1712 = r(mean)
display "cust_WA_2025-07 = " %20.6f f1712
* f1713 = mwh_WA_2025-07; expected 0.8649894295904669
scalar f1713 = f1711/f1712
display "mwh_WA_2025-07 = " %20.6f f1713
* f1714 = sales_WA_2025-08; expected 2861124.38
quietly summarize value if role == "s_WA_2025-08"
assert r(N) == 1
scalar f1714 = r(mean)
display "sales_WA_2025-08 = " %20.6f f1714
* f1715 = cust_WA_2025-08; expected 3409299.0
quietly summarize value if role == "c_WA_2025-08"
assert r(N) == 1
scalar f1715 = r(mean)
display "cust_WA_2025-08 = " %20.6f f1715
* f1716 = mwh_WA_2025-08; expected 0.8392119259707054
scalar f1716 = f1714/f1715
display "mwh_WA_2025-08 = " %20.6f f1716
* f1717 = sales_WA_2025-09; expected 2523905.6
quietly summarize value if role == "s_WA_2025-09"
assert r(N) == 1
scalar f1717 = r(mean)
display "sales_WA_2025-09 = " %20.6f f1717
* f1718 = cust_WA_2025-09; expected 3413647.0
quietly summarize value if role == "c_WA_2025-09"
assert r(N) == 1
scalar f1718 = r(mean)
display "cust_WA_2025-09 = " %20.6f f1718
* f1719 = mwh_WA_2025-09; expected 0.7393575258367371
scalar f1719 = f1717/f1718
display "mwh_WA_2025-09 = " %20.6f f1719
* f1720 = sales_WA_2025-10; expected 2672412.91
quietly summarize value if role == "s_WA_2025-10"
assert r(N) == 1
scalar f1720 = r(mean)
display "sales_WA_2025-10 = " %20.6f f1720
* f1721 = cust_WA_2025-10; expected 3435812.0
quietly summarize value if role == "c_WA_2025-10"
assert r(N) == 1
scalar f1721 = r(mean)
display "cust_WA_2025-10 = " %20.6f f1721
* f1722 = mwh_WA_2025-10; expected 0.7778111578864036
scalar f1722 = f1720/f1721
display "mwh_WA_2025-10 = " %20.6f f1722
* f1723 = sales_WA_2025-11; expected 3013720.43
quietly summarize value if role == "s_WA_2025-11"
assert r(N) == 1
scalar f1723 = r(mean)
display "sales_WA_2025-11 = " %20.6f f1723
* f1724 = cust_WA_2025-11; expected 3394036.0
quietly summarize value if role == "c_WA_2025-11"
assert r(N) == 1
scalar f1724 = r(mean)
display "cust_WA_2025-11 = " %20.6f f1724
* f1725 = mwh_WA_2025-11; expected 0.8879459233785382
scalar f1725 = f1723/f1724
display "mwh_WA_2025-11 = " %20.6f f1725
* f1726 = sales_WA_2025-12; expected 4022712.01
quietly summarize value if role == "s_WA_2025-12"
assert r(N) == 1
scalar f1726 = r(mean)
display "sales_WA_2025-12 = " %20.6f f1726
* f1727 = cust_WA_2025-12; expected 3431826.0
quietly summarize value if role == "c_WA_2025-12"
assert r(N) == 1
scalar f1727 = r(mean)
display "cust_WA_2025-12 = " %20.6f f1727
* f1728 = mwh_WA_2025-12; expected 1.1721783126533805
scalar f1728 = f1726/f1727
display "mwh_WA_2025-12 = " %20.6f f1728
* f1729 = sales_WI_2025-01; expected 2256590.64
quietly summarize value if role == "s_WI_2025-01"
assert r(N) == 1
scalar f1729 = r(mean)
display "sales_WI_2025-01 = " %20.6f f1729
* f1730 = cust_WI_2025-01; expected 2868457.0
quietly summarize value if role == "c_WI_2025-01"
assert r(N) == 1
scalar f1730 = r(mean)
display "cust_WI_2025-01 = " %20.6f f1730
* f1731 = mwh_WI_2025-01; expected 0.786691465132648
scalar f1731 = f1729/f1730
display "mwh_WI_2025-01 = " %20.6f f1731
* f1732 = sales_WI_2025-02; expected 1984307.73
quietly summarize value if role == "s_WI_2025-02"
assert r(N) == 1
scalar f1732 = r(mean)
display "sales_WI_2025-02 = " %20.6f f1732
* f1733 = cust_WI_2025-02; expected 2861027.0
quietly summarize value if role == "c_WI_2025-02"
assert r(N) == 1
scalar f1733 = r(mean)
display "cust_WI_2025-02 = " %20.6f f1733
* f1734 = mwh_WI_2025-02; expected 0.6935648387799206
scalar f1734 = f1732/f1733
display "mwh_WI_2025-02 = " %20.6f f1734
* f1735 = sales_WI_2025-03; expected 1804094.9
quietly summarize value if role == "s_WI_2025-03"
assert r(N) == 1
scalar f1735 = r(mean)
display "sales_WI_2025-03 = " %20.6f f1735
* f1736 = cust_WI_2025-03; expected 2855958.0
quietly summarize value if role == "c_WI_2025-03"
assert r(N) == 1
scalar f1736 = r(mean)
display "cust_WI_2025-03 = " %20.6f f1736
* f1737 = mwh_WI_2025-03; expected 0.6316951789907275
scalar f1737 = f1735/f1736
display "mwh_WI_2025-03 = " %20.6f f1737
* f1738 = sales_WI_2025-04; expected 1568390.84
quietly summarize value if role == "s_WI_2025-04"
assert r(N) == 1
scalar f1738 = r(mean)
display "sales_WI_2025-04 = " %20.6f f1738
* f1739 = cust_WI_2025-04; expected 2864127.0
quietly summarize value if role == "c_WI_2025-04"
assert r(N) == 1
scalar f1739 = r(mean)
display "cust_WI_2025-04 = " %20.6f f1739
* f1740 = mwh_WI_2025-04; expected 0.5475982175371413
scalar f1740 = f1738/f1739
display "mwh_WI_2025-04 = " %20.6f f1740
* f1741 = sales_WI_2025-05; expected 1521735.72
quietly summarize value if role == "s_WI_2025-05"
assert r(N) == 1
scalar f1741 = r(mean)
display "sales_WI_2025-05 = " %20.6f f1741
* f1742 = cust_WI_2025-05; expected 2862831.0
quietly summarize value if role == "c_WI_2025-05"
assert r(N) == 1
scalar f1742 = r(mean)
display "cust_WI_2025-05 = " %20.6f f1742
* f1743 = mwh_WI_2025-05; expected 0.5315492671415113
scalar f1743 = f1741/f1742
display "mwh_WI_2025-05 = " %20.6f f1743
* f1744 = sales_WI_2025-06; expected 1964538.67
quietly summarize value if role == "s_WI_2025-06"
assert r(N) == 1
scalar f1744 = r(mean)
display "sales_WI_2025-06 = " %20.6f f1744
* f1745 = cust_WI_2025-06; expected 2863821.0
quietly summarize value if role == "c_WI_2025-06"
assert r(N) == 1
scalar f1745 = r(mean)
display "cust_WI_2025-06 = " %20.6f f1745
* f1746 = mwh_WI_2025-06; expected 0.6859851471163875
scalar f1746 = f1744/f1745
display "mwh_WI_2025-06 = " %20.6f f1746
* f1747 = sales_WI_2025-07; expected 2451041.06
quietly summarize value if role == "s_WI_2025-07"
assert r(N) == 1
scalar f1747 = r(mean)
display "sales_WI_2025-07 = " %20.6f f1747
* f1748 = cust_WI_2025-07; expected 2869430.0
quietly summarize value if role == "c_WI_2025-07"
assert r(N) == 1
scalar f1748 = r(mean)
display "cust_WI_2025-07 = " %20.6f f1748
* f1749 = mwh_WI_2025-07; expected 0.8541909229359141
scalar f1749 = f1747/f1748
display "mwh_WI_2025-07 = " %20.6f f1749
* f1750 = sales_WI_2025-08; expected 2178591.39
quietly summarize value if role == "s_WI_2025-08"
assert r(N) == 1
scalar f1750 = r(mean)
display "sales_WI_2025-08 = " %20.6f f1750
* f1751 = cust_WI_2025-08; expected 2852487.0
quietly summarize value if role == "c_WI_2025-08"
assert r(N) == 1
scalar f1751 = r(mean)
display "cust_WI_2025-08 = " %20.6f f1751
* f1752 = mwh_WI_2025-08; expected 0.7637515578510963
scalar f1752 = f1750/f1751
display "mwh_WI_2025-08 = " %20.6f f1752
* f1753 = sales_WI_2025-09; expected 1735666.3
quietly summarize value if role == "s_WI_2025-09"
assert r(N) == 1
scalar f1753 = r(mean)
display "sales_WI_2025-09 = " %20.6f f1753
* f1754 = cust_WI_2025-09; expected 2875746.0
quietly summarize value if role == "c_WI_2025-09"
assert r(N) == 1
scalar f1754 = r(mean)
display "cust_WI_2025-09 = " %20.6f f1754
* f1755 = mwh_WI_2025-09; expected 0.6035534084025501
scalar f1755 = f1753/f1754
display "mwh_WI_2025-09 = " %20.6f f1755
* f1756 = sales_WI_2025-10; expected 1621834.53
quietly summarize value if role == "s_WI_2025-10"
assert r(N) == 1
scalar f1756 = r(mean)
display "sales_WI_2025-10 = " %20.6f f1756
* f1757 = cust_WI_2025-10; expected 2878329.0
quietly summarize value if role == "c_WI_2025-10"
assert r(N) == 1
scalar f1757 = r(mean)
display "cust_WI_2025-10 = " %20.6f f1757
* f1758 = mwh_WI_2025-10; expected 0.5634639160429541
scalar f1758 = f1756/f1757
display "mwh_WI_2025-10 = " %20.6f f1758
* f1759 = sales_WI_2025-11; expected 1669573.6
quietly summarize value if role == "s_WI_2025-11"
assert r(N) == 1
scalar f1759 = r(mean)
display "sales_WI_2025-11 = " %20.6f f1759
* f1760 = cust_WI_2025-11; expected 2867058.0
quietly summarize value if role == "c_WI_2025-11"
assert r(N) == 1
scalar f1760 = r(mean)
display "cust_WI_2025-11 = " %20.6f f1760
* f1761 = mwh_WI_2025-11; expected 0.5823299005461348
scalar f1761 = f1759/f1760
display "mwh_WI_2025-11 = " %20.6f f1761
* f1762 = sales_WI_2025-12; expected 2198320.62
quietly summarize value if role == "s_WI_2025-12"
assert r(N) == 1
scalar f1762 = r(mean)
display "sales_WI_2025-12 = " %20.6f f1762
* f1763 = cust_WI_2025-12; expected 2891560.0
quietly summarize value if role == "c_WI_2025-12"
assert r(N) == 1
scalar f1763 = r(mean)
display "cust_WI_2025-12 = " %20.6f f1763
* f1764 = mwh_WI_2025-12; expected 0.7602541949674224
scalar f1764 = f1762/f1763
display "mwh_WI_2025-12 = " %20.6f f1764
* f1765 = sales_WV_2025-01; expected 1512201.52
quietly summarize value if role == "s_WV_2025-01"
assert r(N) == 1
scalar f1765 = r(mean)
display "sales_WV_2025-01 = " %20.6f f1765
* f1766 = cust_WV_2025-01; expected 868044.0
quietly summarize value if role == "c_WV_2025-01"
assert r(N) == 1
scalar f1766 = r(mean)
display "cust_WV_2025-01 = " %20.6f f1766
* f1767 = mwh_WV_2025-01; expected 1.7420793416001954
scalar f1767 = f1765/f1766
display "mwh_WV_2025-01 = " %20.6f f1767
* f1768 = sales_WV_2025-02; expected 1144316.83
quietly summarize value if role == "s_WV_2025-02"
assert r(N) == 1
scalar f1768 = r(mean)
display "sales_WV_2025-02 = " %20.6f f1768
* f1769 = cust_WV_2025-02; expected 867805.0
quietly summarize value if role == "c_WV_2025-02"
assert r(N) == 1
scalar f1769 = r(mean)
display "cust_WV_2025-02 = " %20.6f f1769
* f1770 = mwh_WV_2025-02; expected 1.3186335985618889
scalar f1770 = f1768/f1769
display "mwh_WV_2025-02 = " %20.6f f1770
* f1771 = sales_WV_2025-03; expected 905369.76
quietly summarize value if role == "s_WV_2025-03"
assert r(N) == 1
scalar f1771 = r(mean)
display "sales_WV_2025-03 = " %20.6f f1771
* f1772 = cust_WV_2025-03; expected 867366.0
quietly summarize value if role == "c_WV_2025-03"
assert r(N) == 1
scalar f1772 = r(mean)
display "cust_WV_2025-03 = " %20.6f f1772
* f1773 = mwh_WV_2025-03; expected 1.0438151368626394
scalar f1773 = f1771/f1772
display "mwh_WV_2025-03 = " %20.6f f1773
* f1774 = sales_WV_2025-04; expected 685375.14
quietly summarize value if role == "s_WV_2025-04"
assert r(N) == 1
scalar f1774 = r(mean)
display "sales_WV_2025-04 = " %20.6f f1774
* f1775 = cust_WV_2025-04; expected 866486.0
quietly summarize value if role == "c_WV_2025-04"
assert r(N) == 1
scalar f1775 = r(mean)
display "cust_WV_2025-04 = " %20.6f f1775
* f1776 = mwh_WV_2025-04; expected 0.7909823586301452
scalar f1776 = f1774/f1775
display "mwh_WV_2025-04 = " %20.6f f1776
* f1777 = sales_WV_2025-05; expected 613393.79
quietly summarize value if role == "s_WV_2025-05"
assert r(N) == 1
scalar f1777 = r(mean)
display "sales_WV_2025-05 = " %20.6f f1777
* f1778 = cust_WV_2025-05; expected 865150.0
quietly summarize value if role == "c_WV_2025-05"
assert r(N) == 1
scalar f1778 = r(mean)
display "cust_WV_2025-05 = " %20.6f f1778
* f1779 = mwh_WV_2025-05; expected 0.7090028203201757
scalar f1779 = f1777/f1778
display "mwh_WV_2025-05 = " %20.6f f1779
* f1780 = sales_WV_2025-06; expected 834036.49
quietly summarize value if role == "s_WV_2025-06"
assert r(N) == 1
scalar f1780 = r(mean)
display "sales_WV_2025-06 = " %20.6f f1780
* f1781 = cust_WV_2025-06; expected 865330.0
quietly summarize value if role == "c_WV_2025-06"
assert r(N) == 1
scalar f1781 = r(mean)
display "cust_WV_2025-06 = " %20.6f f1781
* f1782 = mwh_WV_2025-06; expected 0.9638363283371661
scalar f1782 = f1780/f1781
display "mwh_WV_2025-06 = " %20.6f f1782
* f1783 = sales_WV_2025-07; expected 1114678.98
quietly summarize value if role == "s_WV_2025-07"
assert r(N) == 1
scalar f1783 = r(mean)
display "sales_WV_2025-07 = " %20.6f f1783
* f1784 = cust_WV_2025-07; expected 865686.0
quietly summarize value if role == "c_WV_2025-07"
assert r(N) == 1
scalar f1784 = r(mean)
display "cust_WV_2025-07 = " %20.6f f1784
* f1785 = mwh_WV_2025-07; expected 1.2876250511155314
scalar f1785 = f1783/f1784
display "mwh_WV_2025-07 = " %20.6f f1785
* f1786 = sales_WV_2025-08; expected 903474.26
quietly summarize value if role == "s_WV_2025-08"
assert r(N) == 1
scalar f1786 = r(mean)
display "sales_WV_2025-08 = " %20.6f f1786
* f1787 = cust_WV_2025-08; expected 866050.0
quietly summarize value if role == "c_WV_2025-08"
assert r(N) == 1
scalar f1787 = r(mean)
display "cust_WV_2025-08 = " %20.6f f1787
* f1788 = mwh_WV_2025-08; expected 1.0432125858784136
scalar f1788 = f1786/f1787
display "mwh_WV_2025-08 = " %20.6f f1788
* f1789 = sales_WV_2025-09; expected 656367.95
quietly summarize value if role == "s_WV_2025-09"
assert r(N) == 1
scalar f1789 = r(mean)
display "sales_WV_2025-09 = " %20.6f f1789
* f1790 = cust_WV_2025-09; expected 866276.0
quietly summarize value if role == "c_WV_2025-09"
assert r(N) == 1
scalar f1790 = r(mean)
display "cust_WV_2025-09 = " %20.6f f1790
* f1791 = mwh_WV_2025-09; expected 0.7576891775831259
scalar f1791 = f1789/f1790
display "mwh_WV_2025-09 = " %20.6f f1791
* f1792 = sales_WV_2025-10; expected 668148.93
quietly summarize value if role == "s_WV_2025-10"
assert r(N) == 1
scalar f1792 = r(mean)
display "sales_WV_2025-10 = " %20.6f f1792
* f1793 = cust_WV_2025-10; expected 866852.0
quietly summarize value if role == "c_WV_2025-10"
assert r(N) == 1
scalar f1793 = r(mean)
display "cust_WV_2025-10 = " %20.6f f1793
* f1794 = mwh_WV_2025-10; expected 0.7707762455413382
scalar f1794 = f1792/f1793
display "mwh_WV_2025-10 = " %20.6f f1794
* f1795 = sales_WV_2025-11; expected 848551.27
quietly summarize value if role == "s_WV_2025-11"
assert r(N) == 1
scalar f1795 = r(mean)
display "sales_WV_2025-11 = " %20.6f f1795
* f1796 = cust_WV_2025-11; expected 867751.0
quietly summarize value if role == "c_WV_2025-11"
assert r(N) == 1
scalar f1796 = r(mean)
display "cust_WV_2025-11 = " %20.6f f1796
* f1797 = mwh_WV_2025-11; expected 0.977874148229158
scalar f1797 = f1795/f1796
display "mwh_WV_2025-11 = " %20.6f f1797
* f1798 = sales_WV_2025-12; expected 1275796.09
quietly summarize value if role == "s_WV_2025-12"
assert r(N) == 1
scalar f1798 = r(mean)
display "sales_WV_2025-12 = " %20.6f f1798
* f1799 = cust_WV_2025-12; expected 869004.0
quietly summarize value if role == "c_WV_2025-12"
assert r(N) == 1
scalar f1799 = r(mean)
display "cust_WV_2025-12 = " %20.6f f1799
* f1800 = mwh_WV_2025-12; expected 1.468113023645461
scalar f1800 = f1798/f1799
display "mwh_WV_2025-12 = " %20.6f f1800
* f1801 = sales_WY_2025-01; expected 359277.94
quietly summarize value if role == "s_WY_2025-01"
assert r(N) == 1
scalar f1801 = r(mean)
display "sales_WY_2025-01 = " %20.6f f1801
* f1802 = cust_WY_2025-01; expected 291533.0
quietly summarize value if role == "c_WY_2025-01"
assert r(N) == 1
scalar f1802 = r(mean)
display "cust_WY_2025-01 = " %20.6f f1802
* f1803 = mwh_WY_2025-01; expected 1.2323748597928879
scalar f1803 = f1801/f1802
display "mwh_WY_2025-01 = " %20.6f f1803
* f1804 = sales_WY_2025-02; expected 324132.44
quietly summarize value if role == "s_WY_2025-02"
assert r(N) == 1
scalar f1804 = r(mean)
display "sales_WY_2025-02 = " %20.6f f1804
* f1805 = cust_WY_2025-02; expected 291620.0
quietly summarize value if role == "c_WY_2025-02"
assert r(N) == 1
scalar f1805 = r(mean)
display "cust_WY_2025-02 = " %20.6f f1805
* f1806 = mwh_WY_2025-02; expected 1.11148906110692
scalar f1806 = f1804/f1805
display "mwh_WY_2025-02 = " %20.6f f1806
* f1807 = sales_WY_2025-03; expected 270803.21
quietly summarize value if role == "s_WY_2025-03"
assert r(N) == 1
scalar f1807 = r(mean)
display "sales_WY_2025-03 = " %20.6f f1807
* f1808 = cust_WY_2025-03; expected 291833.0
quietly summarize value if role == "c_WY_2025-03"
assert r(N) == 1
scalar f1808 = r(mean)
display "cust_WY_2025-03 = " %20.6f f1808
* f1809 = mwh_WY_2025-03; expected 0.9279389582398153
scalar f1809 = f1807/f1808
display "mwh_WY_2025-03 = " %20.6f f1809
* f1810 = sales_WY_2025-04; expected 230377.75
quietly summarize value if role == "s_WY_2025-04"
assert r(N) == 1
scalar f1810 = r(mean)
display "sales_WY_2025-04 = " %20.6f f1810
* f1811 = cust_WY_2025-04; expected 292070.0
quietly summarize value if role == "c_WY_2025-04"
assert r(N) == 1
scalar f1811 = r(mean)
display "cust_WY_2025-04 = " %20.6f f1811
* f1812 = mwh_WY_2025-04; expected 0.7887758071695141
scalar f1812 = f1810/f1811
display "mwh_WY_2025-04 = " %20.6f f1812
* f1813 = sales_WY_2025-05; expected 202040.82
quietly summarize value if role == "s_WY_2025-05"
assert r(N) == 1
scalar f1813 = r(mean)
display "sales_WY_2025-05 = " %20.6f f1813
* f1814 = cust_WY_2025-05; expected 292200.0
quietly summarize value if role == "c_WY_2025-05"
assert r(N) == 1
scalar f1814 = r(mean)
display "cust_WY_2025-05 = " %20.6f f1814
* f1815 = mwh_WY_2025-05; expected 0.691447022587269
scalar f1815 = f1813/f1814
display "mwh_WY_2025-05 = " %20.6f f1815
* f1816 = sales_WY_2025-06; expected 199623.22
quietly summarize value if role == "s_WY_2025-06"
assert r(N) == 1
scalar f1816 = r(mean)
display "sales_WY_2025-06 = " %20.6f f1816
* f1817 = cust_WY_2025-06; expected 292179.0
quietly summarize value if role == "c_WY_2025-06"
assert r(N) == 1
scalar f1817 = r(mean)
display "cust_WY_2025-06 = " %20.6f f1817
* f1818 = mwh_WY_2025-06; expected 0.6832223397300969
scalar f1818 = f1816/f1817
display "mwh_WY_2025-06 = " %20.6f f1818
* f1819 = sales_WY_2025-07; expected 237014.18
quietly summarize value if role == "s_WY_2025-07"
assert r(N) == 1
scalar f1819 = r(mean)
display "sales_WY_2025-07 = " %20.6f f1819
* f1820 = cust_WY_2025-07; expected 292605.0
quietly summarize value if role == "c_WY_2025-07"
assert r(N) == 1
scalar f1820 = r(mean)
display "cust_WY_2025-07 = " %20.6f f1820
* f1821 = mwh_WY_2025-07; expected 0.8100141145913432
scalar f1821 = f1819/f1820
display "mwh_WY_2025-07 = " %20.6f f1821
* f1822 = sales_WY_2025-08; expected 220089.82
quietly summarize value if role == "s_WY_2025-08"
assert r(N) == 1
scalar f1822 = r(mean)
display "sales_WY_2025-08 = " %20.6f f1822
* f1823 = cust_WY_2025-08; expected 292628.0
quietly summarize value if role == "c_WY_2025-08"
assert r(N) == 1
scalar f1823 = r(mean)
display "cust_WY_2025-08 = " %20.6f f1823
* f1824 = mwh_WY_2025-08; expected 0.7521146985250899
scalar f1824 = f1822/f1823
display "mwh_WY_2025-08 = " %20.6f f1824
* f1825 = sales_WY_2025-09; expected 182824.41
quietly summarize value if role == "s_WY_2025-09"
assert r(N) == 1
scalar f1825 = r(mean)
display "sales_WY_2025-09 = " %20.6f f1825
* f1826 = cust_WY_2025-09; expected 293081.0
quietly summarize value if role == "c_WY_2025-09"
assert r(N) == 1
scalar f1826 = r(mean)
display "cust_WY_2025-09 = " %20.6f f1826
* f1827 = mwh_WY_2025-09; expected 0.6238016452789502
scalar f1827 = f1825/f1826
display "mwh_WY_2025-09 = " %20.6f f1827
* f1828 = sales_WY_2025-10; expected 192763.28
quietly summarize value if role == "s_WY_2025-10"
assert r(N) == 1
scalar f1828 = r(mean)
display "sales_WY_2025-10 = " %20.6f f1828
* f1829 = cust_WY_2025-10; expected 293478.0
quietly summarize value if role == "c_WY_2025-10"
assert r(N) == 1
scalar f1829 = r(mean)
display "cust_WY_2025-10 = " %20.6f f1829
* f1830 = mwh_WY_2025-10; expected 0.6568236119913589
scalar f1830 = f1828/f1829
display "mwh_WY_2025-10 = " %20.6f f1830
* f1831 = sales_WY_2025-11; expected 226679.19
quietly summarize value if role == "s_WY_2025-11"
assert r(N) == 1
scalar f1831 = r(mean)
display "sales_WY_2025-11 = " %20.6f f1831
* f1832 = cust_WY_2025-11; expected 293436.0
quietly summarize value if role == "c_WY_2025-11"
assert r(N) == 1
scalar f1832 = r(mean)
display "cust_WY_2025-11 = " %20.6f f1832
* f1833 = mwh_WY_2025-11; expected 0.7724995910522227
scalar f1833 = f1831/f1832
display "mwh_WY_2025-11 = " %20.6f f1833
* f1834 = sales_WY_2025-12; expected 285124.73
quietly summarize value if role == "s_WY_2025-12"
assert r(N) == 1
scalar f1834 = r(mean)
display "sales_WY_2025-12 = " %20.6f f1834
* f1835 = cust_WY_2025-12; expected 294131.0
quietly summarize value if role == "c_WY_2025-12"
assert r(N) == 1
scalar f1835 = r(mean)
display "cust_WY_2025-12 = " %20.6f f1835
* f1836 = mwh_WY_2025-12; expected 0.9693800721447245
scalar f1836 = f1834/f1835
display "mwh_WY_2025-12 = " %20.6f f1836
* f1837 = sales_US_2025-01; expected 152572719.07
quietly summarize value if role == "s_US_2025-01"
assert r(N) == 1
scalar f1837 = r(mean)
display "sales_US_2025-01 = " %20.6f f1837
* f1838 = cust_US_2025-01; expected 144155681.0
quietly summarize value if role == "c_US_2025-01"
assert r(N) == 1
scalar f1838 = r(mean)
display "cust_US_2025-01 = " %20.6f f1838
* f1839 = mwh_US_2025-01; expected 1.058388528371629
scalar f1839 = f1837/f1838
display "mwh_US_2025-01 = " %20.6f f1839
* f1840 = sales_US_2025-02; expected 127739130.63
quietly summarize value if role == "s_US_2025-02"
assert r(N) == 1
scalar f1840 = r(mean)
display "sales_US_2025-02 = " %20.6f f1840
* f1841 = cust_US_2025-02; expected 143388959.0
quietly summarize value if role == "c_US_2025-02"
assert r(N) == 1
scalar f1841 = r(mean)
display "cust_US_2025-02 = " %20.6f f1841
* f1842 = mwh_US_2025-02; expected 0.8908575075853643
scalar f1842 = f1840/f1841
display "mwh_US_2025-02 = " %20.6f f1842
* f1843 = sales_US_2025-03; expected 109366793.08
quietly summarize value if role == "s_US_2025-03"
assert r(N) == 1
scalar f1843 = r(mean)
display "sales_US_2025-03 = " %20.6f f1843
* f1844 = cust_US_2025-03; expected 144154376.0
quietly summarize value if role == "c_US_2025-03"
assert r(N) == 1
scalar f1844 = r(mean)
display "cust_US_2025-03 = " %20.6f f1844
* f1845 = mwh_US_2025-03; expected 0.7586782733532834
scalar f1845 = f1843/f1844
display "mwh_US_2025-03 = " %20.6f f1845
* f1846 = sales_US_2025-04; expected 97750707.01
quietly summarize value if role == "s_US_2025-04"
assert r(N) == 1
scalar f1846 = r(mean)
display "sales_US_2025-04 = " %20.6f f1846
* f1847 = cust_US_2025-04; expected 144508406.0
quietly summarize value if role == "c_US_2025-04"
assert r(N) == 1
scalar f1847 = r(mean)
display "cust_US_2025-04 = " %20.6f f1847
* f1848 = mwh_US_2025-04; expected 0.6764361307120086
scalar f1848 = f1846/f1847
display "mwh_US_2025-04 = " %20.6f f1848
* f1849 = sales_US_2025-05; expected 105340693.31
quietly summarize value if role == "s_US_2025-05"
assert r(N) == 1
scalar f1849 = r(mean)
display "sales_US_2025-05 = " %20.6f f1849
* f1850 = cust_US_2025-05; expected 144335376.0
quietly summarize value if role == "c_US_2025-05"
assert r(N) == 1
scalar f1850 = r(mean)
display "cust_US_2025-05 = " %20.6f f1850
* f1851 = mwh_US_2025-05; expected 0.7298328118118458
scalar f1851 = f1849/f1850
display "mwh_US_2025-05 = " %20.6f f1851
* f1852 = sales_US_2025-06; expected 136083821.11
quietly summarize value if role == "s_US_2025-06"
assert r(N) == 1
scalar f1852 = r(mean)
display "sales_US_2025-06 = " %20.6f f1852
* f1853 = cust_US_2025-06; expected 144324652.0
quietly summarize value if role == "c_US_2025-06"
assert r(N) == 1
scalar f1853 = r(mean)
display "cust_US_2025-06 = " %20.6f f1853
* f1854 = mwh_US_2025-06; expected 0.9429007395770476
scalar f1854 = f1852/f1853
display "mwh_US_2025-06 = " %20.6f f1854
* f1855 = sales_US_2025-07; expected 168524834.54
quietly summarize value if role == "s_US_2025-07"
assert r(N) == 1
scalar f1855 = r(mean)
display "sales_US_2025-07 = " %20.6f f1855
* f1856 = cust_US_2025-07; expected 145008963.0
quietly summarize value if role == "c_US_2025-07"
assert r(N) == 1
scalar f1856 = r(mean)
display "cust_US_2025-07 = " %20.6f f1856
* f1857 = mwh_US_2025-07; expected 1.1621684001698571
scalar f1857 = f1855/f1856
display "mwh_US_2025-07 = " %20.6f f1857
* f1858 = sales_US_2025-08; expected 155417636.67
quietly summarize value if role == "s_US_2025-08"
assert r(N) == 1
scalar f1858 = r(mean)
display "sales_US_2025-08 = " %20.6f f1858
* f1859 = cust_US_2025-08; expected 144959597.0
quietly summarize value if role == "c_US_2025-08"
assert r(N) == 1
scalar f1859 = r(mean)
display "cust_US_2025-08 = " %20.6f f1859
* f1860 = mwh_US_2025-08; expected 1.072144513964122
scalar f1860 = f1858/f1859
display "mwh_US_2025-08 = " %20.6f f1860
* f1861 = sales_US_2025-09; expected 126878471.73
quietly summarize value if role == "s_US_2025-09"
assert r(N) == 1
scalar f1861 = r(mean)
display "sales_US_2025-09 = " %20.6f f1861
* f1862 = cust_US_2025-09; expected 145593076.0
quietly summarize value if role == "c_US_2025-09"
assert r(N) == 1
scalar f1862 = r(mean)
display "cust_US_2025-09 = " %20.6f f1862
* f1863 = mwh_US_2025-09; expected 0.8714595172781431
scalar f1863 = f1861/f1862
display "mwh_US_2025-09 = " %20.6f f1863
* f1864 = sales_US_2025-10; expected 107376388.09
quietly summarize value if role == "s_US_2025-10"
assert r(N) == 1
scalar f1864 = r(mean)
display "sales_US_2025-10 = " %20.6f f1864
* f1865 = cust_US_2025-10; expected 146117297.0
quietly summarize value if role == "c_US_2025-10"
assert r(N) == 1
scalar f1865 = r(mean)
display "cust_US_2025-10 = " %20.6f f1865
* f1866 = mwh_US_2025-10; expected 0.7348643199305829
scalar f1866 = f1864/f1865
display "mwh_US_2025-10 = " %20.6f f1866
* f1867 = sales_US_2025-11; expected 101311097.36
quietly summarize value if role == "s_US_2025-11"
assert r(N) == 1
scalar f1867 = r(mean)
display "sales_US_2025-11 = " %20.6f f1867
* f1868 = cust_US_2025-11; expected 144618739.0
quietly summarize value if role == "c_US_2025-11"
assert r(N) == 1
scalar f1868 = r(mean)
display "cust_US_2025-11 = " %20.6f f1868
* f1869 = mwh_US_2025-11; expected 0.7005392113120278
scalar f1869 = f1867/f1868
display "mwh_US_2025-11 = " %20.6f f1869
* f1870 = sales_US_2025-12; expected 130788676.5
quietly summarize value if role == "s_US_2025-12"
assert r(N) == 1
scalar f1870 = r(mean)
display "sales_US_2025-12 = " %20.6f f1870
* f1871 = cust_US_2025-12; expected 146445222.0
quietly summarize value if role == "c_US_2025-12"
assert r(N) == 1
scalar f1871 = r(mean)
display "cust_US_2025-12 = " %20.6f f1871
* f1872 = mwh_US_2025-12; expected 0.8930894071777911
scalar f1872 = f1870/f1871
display "mwh_US_2025-12 = " %20.6f f1872
* f1873 = sales_AK_2026-01; expected 251783.36
quietly summarize value if role == "s_AK_2026-01"
assert r(N) == 1
scalar f1873 = r(mean)
display "sales_AK_2026-01 = " %20.6f f1873
* f1874 = cust_AK_2026-01; expected 304177.0
quietly summarize value if role == "c_AK_2026-01"
assert r(N) == 1
scalar f1874 = r(mean)
display "cust_AK_2026-01 = " %20.6f f1874
* f1875 = mwh_AK_2026-01; expected 0.8277527886723848
scalar f1875 = f1873/f1874
display "mwh_AK_2026-01 = " %20.6f f1875
* f1876 = sales_AK_2026-02; expected 197689.81
quietly summarize value if role == "s_AK_2026-02"
assert r(N) == 1
scalar f1876 = r(mean)
display "sales_AK_2026-02 = " %20.6f f1876
* f1877 = cust_AK_2026-02; expected 304082.0
quietly summarize value if role == "c_AK_2026-02"
assert r(N) == 1
scalar f1877 = r(mean)
display "cust_AK_2026-02 = " %20.6f f1877
* f1878 = mwh_AK_2026-02; expected 0.6501200662979065
scalar f1878 = f1876/f1877
display "mwh_AK_2026-02 = " %20.6f f1878
* f1879 = sales_AK_2026-03; expected 216787.8
quietly summarize value if role == "s_AK_2026-03"
assert r(N) == 1
scalar f1879 = r(mean)
display "sales_AK_2026-03 = " %20.6f f1879
* f1880 = cust_AK_2026-03; expected 304447.0
quietly summarize value if role == "c_AK_2026-03"
assert r(N) == 1
scalar f1880 = r(mean)
display "cust_AK_2026-03 = " %20.6f f1880
* f1881 = mwh_AK_2026-03; expected 0.7120707380923444
scalar f1881 = f1879/f1880
display "mwh_AK_2026-03 = " %20.6f f1881
* f1882 = sales_AK_2026-04; expected 180411.0
quietly summarize value if role == "s_AK_2026-04"
assert r(N) == 1
scalar f1882 = r(mean)
display "sales_AK_2026-04 = " %20.6f f1882
* f1883 = cust_AK_2026-04; expected 304522.0
quietly summarize value if role == "c_AK_2026-04"
assert r(N) == 1
scalar f1883 = r(mean)
display "cust_AK_2026-04 = " %20.6f f1883
* f1884 = mwh_AK_2026-04; expected 0.5924399550771373
scalar f1884 = f1882/f1883
display "mwh_AK_2026-04 = " %20.6f f1884
* f1885 = sales_AK_2026-05; expected 154274.09
quietly summarize value if role == "s_AK_2026-05"
assert r(N) == 1
scalar f1885 = r(mean)
display "sales_AK_2026-05 = " %20.6f f1885
* f1886 = cust_AK_2026-05; expected 304506.0
quietly summarize value if role == "c_AK_2026-05"
assert r(N) == 1
scalar f1886 = r(mean)
display "cust_AK_2026-05 = " %20.6f f1886
* f1887 = mwh_AK_2026-05; expected 0.506637274799183
scalar f1887 = f1885/f1886
display "mwh_AK_2026-05 = " %20.6f f1887
* f1888 = sales_AK_2026-06; expected 139789.34
quietly summarize value if role == "s_AK_2026-06"
assert r(N) == 1
scalar f1888 = r(mean)
display "sales_AK_2026-06 = " %20.6f f1888
* f1889 = cust_AK_2026-06; expected 305408.0
quietly summarize value if role == "c_AK_2026-06"
assert r(N) == 1
scalar f1889 = r(mean)
display "cust_AK_2026-06 = " %20.6f f1889
* f1890 = mwh_AK_2026-06; expected 0.4577134194258173
scalar f1890 = f1888/f1889
display "mwh_AK_2026-06 = " %20.6f f1890
* f1891 = sales_AK_2026-07; expected 149811.14
quietly summarize value if role == "s_AK_2026-07"
assert r(N) == 1
scalar f1891 = r(mean)
display "sales_AK_2026-07 = " %20.6f f1891
* f1892 = cust_AK_2026-07; expected 305661.0
quietly summarize value if role == "c_AK_2026-07"
assert r(N) == 1
scalar f1892 = r(mean)
display "cust_AK_2026-07 = " %20.6f f1892
* f1893 = mwh_AK_2026-07; expected 0.490121867035703
scalar f1893 = f1891/f1892
display "mwh_AK_2026-07 = " %20.6f f1893
* f1894 = sales_AK_2026-08; expected 144807.54
quietly summarize value if role == "s_AK_2026-08"
assert r(N) == 1
scalar f1894 = r(mean)
display "sales_AK_2026-08 = " %20.6f f1894
* f1895 = cust_AK_2026-08; expected 305905.0
quietly summarize value if role == "c_AK_2026-08"
assert r(N) == 1
scalar f1895 = r(mean)
display "cust_AK_2026-08 = " %20.6f f1895
* f1896 = mwh_AK_2026-08; expected 0.4733742174858208
scalar f1896 = f1894/f1895
display "mwh_AK_2026-08 = " %20.6f f1896
* f1897 = sales_AK_2026-09; expected 145005.61
quietly summarize value if role == "s_AK_2026-09"
assert r(N) == 1
scalar f1897 = r(mean)
display "sales_AK_2026-09 = " %20.6f f1897
* f1898 = cust_AK_2026-09; expected 306282.0
quietly summarize value if role == "c_AK_2026-09"
assert r(N) == 1
scalar f1898 = r(mean)
display "cust_AK_2026-09 = " %20.6f f1898
* f1899 = mwh_AK_2026-09; expected 0.4734382366577206
scalar f1899 = f1897/f1898
display "mwh_AK_2026-09 = " %20.6f f1899
* f1900 = sales_AL_2026-01; expected 3297811.17
quietly summarize value if role == "s_AL_2026-01"
assert r(N) == 1
scalar f1900 = r(mean)
display "sales_AL_2026-01 = " %20.6f f1900
* f1901 = cust_AL_2026-01; expected 2442400.0
quietly summarize value if role == "c_AL_2026-01"
assert r(N) == 1
scalar f1901 = r(mean)
display "cust_AL_2026-01 = " %20.6f f1901
* f1902 = mwh_AL_2026-01; expected 1.350233856043236
scalar f1902 = f1900/f1901
display "mwh_AL_2026-01 = " %20.6f f1902
* f1903 = sales_AL_2026-02; expected 2843188.22
quietly summarize value if role == "s_AL_2026-02"
assert r(N) == 1
scalar f1903 = r(mean)
display "sales_AL_2026-02 = " %20.6f f1903
* f1904 = cust_AL_2026-02; expected 2442669.0
quietly summarize value if role == "c_AL_2026-02"
assert r(N) == 1
scalar f1904 = r(mean)
display "cust_AL_2026-02 = " %20.6f f1904
* f1905 = mwh_AL_2026-02; expected 1.163967864659518
scalar f1905 = f1903/f1904
display "mwh_AL_2026-02 = " %20.6f f1905
* f1906 = sales_AL_2026-03; expected 2149323.61
quietly summarize value if role == "s_AL_2026-03"
assert r(N) == 1
scalar f1906 = r(mean)
display "sales_AL_2026-03 = " %20.6f f1906
* f1907 = cust_AL_2026-03; expected 2445539.0
quietly summarize value if role == "c_AL_2026-03"
assert r(N) == 1
scalar f1907 = r(mean)
display "cust_AL_2026-03 = " %20.6f f1907
* f1908 = mwh_AL_2026-03; expected 0.8788752131943101
scalar f1908 = f1906/f1907
display "mwh_AL_2026-03 = " %20.6f f1908
* f1909 = sales_AL_2026-04; expected 2061103.66
quietly summarize value if role == "s_AL_2026-04"
assert r(N) == 1
scalar f1909 = r(mean)
display "sales_AL_2026-04 = " %20.6f f1909
* f1910 = cust_AL_2026-04; expected 2446991.0
quietly summarize value if role == "c_AL_2026-04"
assert r(N) == 1
scalar f1910 = r(mean)
display "cust_AL_2026-04 = " %20.6f f1910
* f1911 = mwh_AL_2026-04; expected 0.8423012834947083
scalar f1911 = f1909/f1910
display "mwh_AL_2026-04 = " %20.6f f1911
* f1912 = sales_AL_2026-05; expected 2341596.97
quietly summarize value if role == "s_AL_2026-05"
assert r(N) == 1
scalar f1912 = r(mean)
display "sales_AL_2026-05 = " %20.6f f1912
* f1913 = cust_AL_2026-05; expected 2449797.0
quietly summarize value if role == "c_AL_2026-05"
assert r(N) == 1
scalar f1913 = r(mean)
display "cust_AL_2026-05 = " %20.6f f1913
* f1914 = mwh_AL_2026-05; expected 0.955833062902763
scalar f1914 = f1912/f1913
display "mwh_AL_2026-05 = " %20.6f f1914
* f1915 = sales_AL_2026-06; expected 3019973.03
quietly summarize value if role == "s_AL_2026-06"
assert r(N) == 1
scalar f1915 = r(mean)
display "sales_AL_2026-06 = " %20.6f f1915
* f1916 = cust_AL_2026-06; expected 2452755.0
quietly summarize value if role == "c_AL_2026-06"
assert r(N) == 1
scalar f1916 = r(mean)
display "cust_AL_2026-06 = " %20.6f f1916
* f1917 = mwh_AL_2026-06; expected 1.2312575165477186
scalar f1917 = f1915/f1916
display "mwh_AL_2026-06 = " %20.6f f1917
* f1918 = sales_AL_2026-07; expected 3724741.73
quietly summarize value if role == "s_AL_2026-07"
assert r(N) == 1
scalar f1918 = r(mean)
display "sales_AL_2026-07 = " %20.6f f1918
* f1919 = cust_AL_2026-07; expected 2455894.0
quietly summarize value if role == "c_AL_2026-07"
assert r(N) == 1
scalar f1919 = r(mean)
display "cust_AL_2026-07 = " %20.6f f1919
* f1920 = mwh_AL_2026-07; expected 1.5166541104787097
scalar f1920 = f1918/f1919
display "mwh_AL_2026-07 = " %20.6f f1920
* f1921 = sales_AL_2026-08; expected 3822764.3
quietly summarize value if role == "s_AL_2026-08"
assert r(N) == 1
scalar f1921 = r(mean)
display "sales_AL_2026-08 = " %20.6f f1921
* f1922 = cust_AL_2026-08; expected 2458202.0
quietly summarize value if role == "c_AL_2026-08"
assert r(N) == 1
scalar f1922 = r(mean)
display "cust_AL_2026-08 = " %20.6f f1922
* f1923 = mwh_AL_2026-08; expected 1.5551058456546696
scalar f1923 = f1921/f1922
display "mwh_AL_2026-08 = " %20.6f f1923
* f1924 = sales_AL_2026-09; expected 3464771.46
quietly summarize value if role == "s_AL_2026-09"
assert r(N) == 1
scalar f1924 = r(mean)
display "sales_AL_2026-09 = " %20.6f f1924
* f1925 = cust_AL_2026-09; expected 2449833.0
quietly summarize value if role == "c_AL_2026-09"
assert r(N) == 1
scalar f1925 = r(mean)
display "cust_AL_2026-09 = " %20.6f f1925
* f1926 = mwh_AL_2026-09; expected 1.4142888351981544
scalar f1926 = f1924/f1925
display "mwh_AL_2026-09 = " %20.6f f1926
* f1927 = sales_AR_2026-01; expected 1851906.88
quietly summarize value if role == "s_AR_2026-01"
assert r(N) == 1
scalar f1927 = r(mean)
display "sales_AR_2026-01 = " %20.6f f1927
* f1928 = cust_AR_2026-01; expected 1501332.0
quietly summarize value if role == "c_AR_2026-01"
assert r(N) == 1
scalar f1928 = r(mean)
display "cust_AR_2026-01 = " %20.6f f1928
* f1929 = mwh_AR_2026-01; expected 1.2335092304700093
scalar f1929 = f1927/f1928
display "mwh_AR_2026-01 = " %20.6f f1929
* f1930 = sales_AR_2026-02; expected 1837576.02
quietly summarize value if role == "s_AR_2026-02"
assert r(N) == 1
scalar f1930 = r(mean)
display "sales_AR_2026-02 = " %20.6f f1930
* f1931 = cust_AR_2026-02; expected 1497378.0
quietly summarize value if role == "c_AR_2026-02"
assert r(N) == 1
scalar f1931 = r(mean)
display "cust_AR_2026-02 = " %20.6f f1931
* f1932 = mwh_AR_2026-02; expected 1.2271958182903715
scalar f1932 = f1930/f1931
display "mwh_AR_2026-02 = " %20.6f f1932
* f1933 = sales_AR_2026-03; expected 1226713.75
quietly summarize value if role == "s_AR_2026-03"
assert r(N) == 1
scalar f1933 = r(mean)
display "sales_AR_2026-03 = " %20.6f f1933
* f1934 = cust_AR_2026-03; expected 1508565.0
quietly summarize value if role == "c_AR_2026-03"
assert r(N) == 1
scalar f1934 = r(mean)
display "cust_AR_2026-03 = " %20.6f f1934
* f1935 = mwh_AR_2026-03; expected 0.8131659888702177
scalar f1935 = f1933/f1934
display "mwh_AR_2026-03 = " %20.6f f1935
* f1936 = sales_AR_2026-04; expected 1125706.51
quietly summarize value if role == "s_AR_2026-04"
assert r(N) == 1
scalar f1936 = r(mean)
display "sales_AR_2026-04 = " %20.6f f1936
* f1937 = cust_AR_2026-04; expected 1504777.0
quietly summarize value if role == "c_AR_2026-04"
assert r(N) == 1
scalar f1937 = r(mean)
display "cust_AR_2026-04 = " %20.6f f1937
* f1938 = mwh_AR_2026-04; expected 0.7480885938580932
scalar f1938 = f1936/f1937
display "mwh_AR_2026-04 = " %20.6f f1938
* f1939 = sales_AR_2026-05; expected 1198643.87
quietly summarize value if role == "s_AR_2026-05"
assert r(N) == 1
scalar f1939 = r(mean)
display "sales_AR_2026-05 = " %20.6f f1939
* f1940 = cust_AR_2026-05; expected 1505935.0
quietly summarize value if role == "c_AR_2026-05"
assert r(N) == 1
scalar f1940 = r(mean)
display "cust_AR_2026-05 = " %20.6f f1940
* f1941 = mwh_AR_2026-05; expected 0.795946617881914
scalar f1941 = f1939/f1940
display "mwh_AR_2026-05 = " %20.6f f1941
* f1942 = sales_AR_2026-06; expected 1639985.72
quietly summarize value if role == "s_AR_2026-06"
assert r(N) == 1
scalar f1942 = r(mean)
display "sales_AR_2026-06 = " %20.6f f1942
* f1943 = cust_AR_2026-06; expected 1508612.0
quietly summarize value if role == "c_AR_2026-06"
assert r(N) == 1
scalar f1943 = r(mean)
display "cust_AR_2026-06 = " %20.6f f1943
* f1944 = mwh_AR_2026-06; expected 1.0870825102809736
scalar f1944 = f1942/f1943
display "mwh_AR_2026-06 = " %20.6f f1944
* f1945 = sales_AR_2026-07; expected 2123832.67
quietly summarize value if role == "s_AR_2026-07"
assert r(N) == 1
scalar f1945 = r(mean)
display "sales_AR_2026-07 = " %20.6f f1945
* f1946 = cust_AR_2026-07; expected 1510599.0
quietly summarize value if role == "c_AR_2026-07"
assert r(N) == 1
scalar f1946 = r(mean)
display "cust_AR_2026-07 = " %20.6f f1946
* f1947 = mwh_AR_2026-07; expected 1.405953975873147
scalar f1947 = f1945/f1946
display "mwh_AR_2026-07 = " %20.6f f1947
* f1948 = sales_AR_2026-08; expected 2283734.51
quietly summarize value if role == "s_AR_2026-08"
assert r(N) == 1
scalar f1948 = r(mean)
display "sales_AR_2026-08 = " %20.6f f1948
* f1949 = cust_AR_2026-08; expected 1512161.0
quietly summarize value if role == "c_AR_2026-08"
assert r(N) == 1
scalar f1949 = r(mean)
display "cust_AR_2026-08 = " %20.6f f1949
* f1950 = mwh_AR_2026-08; expected 1.5102456087678493
scalar f1950 = f1948/f1949
display "mwh_AR_2026-08 = " %20.6f f1950
* f1951 = sales_AR_2026-09; expected 2220923.69
quietly summarize value if role == "s_AR_2026-09"
assert r(N) == 1
scalar f1951 = r(mean)
display "sales_AR_2026-09 = " %20.6f f1951
* f1952 = cust_AR_2026-09; expected 1506573.0
quietly summarize value if role == "c_AR_2026-09"
assert r(N) == 1
scalar f1952 = r(mean)
display "cust_AR_2026-09 = " %20.6f f1952
* f1953 = mwh_AR_2026-09; expected 1.4741560415592208
scalar f1953 = f1951/f1952
display "mwh_AR_2026-09 = " %20.6f f1953
* f1954 = sales_AZ_2026-01; expected 2415370.73
quietly summarize value if role == "s_AZ_2026-01"
assert r(N) == 1
scalar f1954 = r(mean)
display "sales_AZ_2026-01 = " %20.6f f1954
* f1955 = cust_AZ_2026-01; expected 3199506.0
quietly summarize value if role == "c_AZ_2026-01"
assert r(N) == 1
scalar f1955 = r(mean)
display "cust_AZ_2026-01 = " %20.6f f1955
* f1956 = mwh_AZ_2026-01; expected 0.7549198938836182
scalar f1956 = f1954/f1955
display "mwh_AZ_2026-01 = " %20.6f f1956
* f1957 = sales_AZ_2026-02; expected 2035024.47
quietly summarize value if role == "s_AZ_2026-02"
assert r(N) == 1
scalar f1957 = r(mean)
display "sales_AZ_2026-02 = " %20.6f f1957
* f1958 = cust_AZ_2026-02; expected 3200483.0
quietly summarize value if role == "c_AZ_2026-02"
assert r(N) == 1
scalar f1958 = r(mean)
display "cust_AZ_2026-02 = " %20.6f f1958
* f1959 = mwh_AZ_2026-02; expected 0.6358491733903914
scalar f1959 = f1957/f1958
display "mwh_AZ_2026-02 = " %20.6f f1959
* f1960 = sales_AZ_2026-03; expected 2752464.02
quietly summarize value if role == "s_AZ_2026-03"
assert r(N) == 1
scalar f1960 = r(mean)
display "sales_AZ_2026-03 = " %20.6f f1960
* f1961 = cust_AZ_2026-03; expected 3203208.0
quietly summarize value if role == "c_AZ_2026-03"
assert r(N) == 1
scalar f1961 = r(mean)
display "cust_AZ_2026-03 = " %20.6f f1961
* f1962 = mwh_AZ_2026-03; expected 0.8592835744665972
scalar f1962 = f1960/f1961
display "mwh_AZ_2026-03 = " %20.6f f1962
* f1963 = sales_AZ_2026-04; expected 2642359.55
quietly summarize value if role == "s_AZ_2026-04"
assert r(N) == 1
scalar f1963 = r(mean)
display "sales_AZ_2026-04 = " %20.6f f1963
* f1964 = cust_AZ_2026-04; expected 3204997.0
quietly summarize value if role == "c_AZ_2026-04"
assert r(N) == 1
scalar f1964 = r(mean)
display "cust_AZ_2026-04 = " %20.6f f1964
* f1965 = mwh_AZ_2026-04; expected 0.8244499292823051
scalar f1965 = f1963/f1964
display "mwh_AZ_2026-04 = " %20.6f f1965
* f1966 = sales_AZ_2026-05; expected 3379712.6
quietly summarize value if role == "s_AZ_2026-05"
assert r(N) == 1
scalar f1966 = r(mean)
display "sales_AZ_2026-05 = " %20.6f f1966
* f1967 = cust_AZ_2026-05; expected 3204322.0
quietly summarize value if role == "c_AZ_2026-05"
assert r(N) == 1
scalar f1967 = r(mean)
display "cust_AZ_2026-05 = " %20.6f f1967
* f1968 = mwh_AZ_2026-05; expected 1.0547356351827313
scalar f1968 = f1966/f1967
display "mwh_AZ_2026-05 = " %20.6f f1968
* f1969 = sales_AZ_2026-06; expected 4633130.46
quietly summarize value if role == "s_AZ_2026-06"
assert r(N) == 1
scalar f1969 = r(mean)
display "sales_AZ_2026-06 = " %20.6f f1969
* f1970 = cust_AZ_2026-06; expected 3206133.0
quietly summarize value if role == "c_AZ_2026-06"
assert r(N) == 1
scalar f1970 = r(mean)
display "cust_AZ_2026-06 = " %20.6f f1970
* f1971 = mwh_AZ_2026-06; expected 1.445083675568044
scalar f1971 = f1969/f1970
display "mwh_AZ_2026-06 = " %20.6f f1971
* f1972 = sales_AZ_2026-07; expected 5491759.96
quietly summarize value if role == "s_AZ_2026-07"
assert r(N) == 1
scalar f1972 = r(mean)
display "sales_AZ_2026-07 = " %20.6f f1972
* f1973 = cust_AZ_2026-07; expected 3210050.0
quietly summarize value if role == "c_AZ_2026-07"
assert r(N) == 1
scalar f1973 = r(mean)
display "cust_AZ_2026-07 = " %20.6f f1973
* f1974 = mwh_AZ_2026-07; expected 1.7108019999688477
scalar f1974 = f1972/f1973
display "mwh_AZ_2026-07 = " %20.6f f1974
* f1975 = sales_AZ_2026-08; expected 5751670.36
quietly summarize value if role == "s_AZ_2026-08"
assert r(N) == 1
scalar f1975 = r(mean)
display "sales_AZ_2026-08 = " %20.6f f1975
* f1976 = cust_AZ_2026-08; expected 3215242.0
quietly summarize value if role == "c_AZ_2026-08"
assert r(N) == 1
scalar f1976 = r(mean)
display "cust_AZ_2026-08 = " %20.6f f1976
* f1977 = mwh_AZ_2026-08; expected 1.7888763458551489
scalar f1977 = f1975/f1976
display "mwh_AZ_2026-08 = " %20.6f f1977
* f1978 = sales_AZ_2026-09; expected 4404216.94
quietly summarize value if role == "s_AZ_2026-09"
assert r(N) == 1
scalar f1978 = r(mean)
display "sales_AZ_2026-09 = " %20.6f f1978
* f1979 = cust_AZ_2026-09; expected 3216256.0
quietly summarize value if role == "c_AZ_2026-09"
assert r(N) == 1
scalar f1979 = r(mean)
display "cust_AZ_2026-09 = " %20.6f f1979
* f1980 = mwh_AZ_2026-09; expected 1.3693614376467547
scalar f1980 = f1978/f1979
display "mwh_AZ_2026-09 = " %20.6f f1980
* f1981 = sales_CA_2026-01; expected 8500852.46
quietly summarize value if role == "s_CA_2026-01"
assert r(N) == 1
scalar f1981 = r(mean)
display "sales_CA_2026-01 = " %20.6f f1981
* f1982 = cust_CA_2026-01; expected 14081526.0
quietly summarize value if role == "c_CA_2026-01"
assert r(N) == 1
scalar f1982 = r(mean)
display "cust_CA_2026-01 = " %20.6f f1982
* f1983 = mwh_CA_2026-01; expected 0.6036882977029621
scalar f1983 = f1981/f1982
display "mwh_CA_2026-01 = " %20.6f f1983
* f1984 = sales_CA_2026-02; expected 5814162.72
quietly summarize value if role == "s_CA_2026-02"
assert r(N) == 1
scalar f1984 = r(mean)
display "sales_CA_2026-02 = " %20.6f f1984
* f1985 = cust_CA_2026-02; expected 13834615.0
quietly summarize value if role == "c_CA_2026-02"
assert r(N) == 1
scalar f1985 = r(mean)
display "cust_CA_2026-02 = " %20.6f f1985
* f1986 = mwh_CA_2026-02; expected 0.4202619819922708
scalar f1986 = f1984/f1985
display "mwh_CA_2026-02 = " %20.6f f1986
* f1987 = sales_CA_2026-03; expected 6741282.42
quietly summarize value if role == "s_CA_2026-03"
assert r(N) == 1
scalar f1987 = r(mean)
display "sales_CA_2026-03 = " %20.6f f1987
* f1988 = cust_CA_2026-03; expected 14581714.0
quietly summarize value if role == "c_CA_2026-03"
assert r(N) == 1
scalar f1988 = r(mean)
display "cust_CA_2026-03 = " %20.6f f1988
* f1989 = mwh_CA_2026-03; expected 0.4623107009230876
scalar f1989 = f1987/f1988
display "mwh_CA_2026-03 = " %20.6f f1989
* f1990 = sales_CA_2026-04; expected 5553796.05
quietly summarize value if role == "s_CA_2026-04"
assert r(N) == 1
scalar f1990 = r(mean)
display "sales_CA_2026-04 = " %20.6f f1990
* f1991 = cust_CA_2026-04; expected 14166911.0
quietly summarize value if role == "c_CA_2026-04"
assert r(N) == 1
scalar f1991 = r(mean)
display "cust_CA_2026-04 = " %20.6f f1991
* f1992 = mwh_CA_2026-04; expected 0.39202590105916524
scalar f1992 = f1990/f1991
display "mwh_CA_2026-04 = " %20.6f f1992
* f1993 = sales_CA_2026-05; expected 5763733.68
quietly summarize value if role == "s_CA_2026-05"
assert r(N) == 1
scalar f1993 = r(mean)
display "sales_CA_2026-05 = " %20.6f f1993
* f1994 = cust_CA_2026-05; expected 14141112.0
quietly summarize value if role == "c_CA_2026-05"
assert r(N) == 1
scalar f1994 = r(mean)
display "cust_CA_2026-05 = " %20.6f f1994
* f1995 = mwh_CA_2026-05; expected 0.4075870186163577
scalar f1995 = f1993/f1994
display "mwh_CA_2026-05 = " %20.6f f1995
* f1996 = sales_CA_2026-06; expected 6916536.49
quietly summarize value if role == "s_CA_2026-06"
assert r(N) == 1
scalar f1996 = r(mean)
display "sales_CA_2026-06 = " %20.6f f1996
* f1997 = cust_CA_2026-06; expected 14587012.0
quietly summarize value if role == "c_CA_2026-06"
assert r(N) == 1
scalar f1997 = r(mean)
display "cust_CA_2026-06 = " %20.6f f1997
* f1998 = mwh_CA_2026-06; expected 0.47415718105942467
scalar f1998 = f1996/f1997
display "mwh_CA_2026-06 = " %20.6f f1998
* f1999 = sales_CA_2026-07; expected 8479788.24
quietly summarize value if role == "s_CA_2026-07"
assert r(N) == 1
scalar f1999 = r(mean)
display "sales_CA_2026-07 = " %20.6f f1999
* f2000 = cust_CA_2026-07; expected 14863374.0
quietly summarize value if role == "c_CA_2026-07"
assert r(N) == 1
scalar f2000 = r(mean)
display "cust_CA_2026-07 = " %20.6f f2000
* f2001 = mwh_CA_2026-07; expected 0.5705157012129278
scalar f2001 = f1999/f2000
display "mwh_CA_2026-07 = " %20.6f f2001
* f2002 = sales_CA_2026-08; expected 11160409.14
quietly summarize value if role == "s_CA_2026-08"
assert r(N) == 1
scalar f2002 = r(mean)
display "sales_CA_2026-08 = " %20.6f f2002
* f2003 = cust_CA_2026-08; expected 14138808.0
quietly summarize value if role == "c_CA_2026-08"
assert r(N) == 1
scalar f2003 = r(mean)
display "cust_CA_2026-08 = " %20.6f f2003
* f2004 = mwh_CA_2026-08; expected 0.7893458302849858
scalar f2004 = f2002/f2003
display "mwh_CA_2026-08 = " %20.6f f2004
* f2005 = sales_CA_2026-09; expected 9041182.0
quietly summarize value if role == "s_CA_2026-09"
assert r(N) == 1
scalar f2005 = r(mean)
display "sales_CA_2026-09 = " %20.6f f2005
* f2006 = cust_CA_2026-09; expected 14339251.0
quietly summarize value if role == "c_CA_2026-09"
assert r(N) == 1
scalar f2006 = r(mean)
display "cust_CA_2026-09 = " %20.6f f2006
* f2007 = mwh_CA_2026-09; expected 0.6305198228275661
scalar f2007 = f2005/f2006
display "mwh_CA_2026-09 = " %20.6f f2007
* f2008 = sales_CO_2026-01; expected 1734511.78
quietly summarize value if role == "s_CO_2026-01"
assert r(N) == 1
scalar f2008 = r(mean)
display "sales_CO_2026-01 = " %20.6f f2008
* f2009 = cust_CO_2026-01; expected 2533471.0
quietly summarize value if role == "c_CO_2026-01"
assert r(N) == 1
scalar f2009 = r(mean)
display "cust_CO_2026-01 = " %20.6f f2009
* f2010 = mwh_CO_2026-01; expected 0.684638497934257
scalar f2010 = f2008/f2009
display "mwh_CO_2026-01 = " %20.6f f2010
* f2011 = sales_CO_2026-02; expected 1452808.2
quietly summarize value if role == "s_CO_2026-02"
assert r(N) == 1
scalar f2011 = r(mean)
display "sales_CO_2026-02 = " %20.6f f2011
* f2012 = cust_CO_2026-02; expected 2535012.0
quietly summarize value if role == "c_CO_2026-02"
assert r(N) == 1
scalar f2012 = r(mean)
display "cust_CO_2026-02 = " %20.6f f2012
* f2013 = mwh_CO_2026-02; expected 0.5730971687707987
scalar f2013 = f2011/f2012
display "mwh_CO_2026-02 = " %20.6f f2013
* f2014 = sales_CO_2026-03; expected 1500609.52
quietly summarize value if role == "s_CO_2026-03"
assert r(N) == 1
scalar f2014 = r(mean)
display "sales_CO_2026-03 = " %20.6f f2014
* f2015 = cust_CO_2026-03; expected 2536540.0
quietly summarize value if role == "c_CO_2026-03"
assert r(N) == 1
scalar f2015 = r(mean)
display "cust_CO_2026-03 = " %20.6f f2015
* f2016 = mwh_CO_2026-03; expected 0.5915970258698857
scalar f2016 = f2014/f2015
display "mwh_CO_2026-03 = " %20.6f f2016
* f2017 = sales_CO_2026-04; expected 1385740.36
quietly summarize value if role == "s_CO_2026-04"
assert r(N) == 1
scalar f2017 = r(mean)
display "sales_CO_2026-04 = " %20.6f f2017
* f2018 = cust_CO_2026-04; expected 2538803.0
quietly summarize value if role == "c_CO_2026-04"
assert r(N) == 1
scalar f2018 = r(mean)
display "cust_CO_2026-04 = " %20.6f f2018
* f2019 = mwh_CO_2026-04; expected 0.5458242959378888
scalar f2019 = f2017/f2018
display "mwh_CO_2026-04 = " %20.6f f2019
* f2020 = sales_CO_2026-06; expected 1910583.51
quietly summarize value if role == "s_CO_2026-06"
assert r(N) == 1
scalar f2020 = r(mean)
display "sales_CO_2026-06 = " %20.6f f2020
* f2021 = cust_CO_2026-06; expected 2542400.0
quietly summarize value if role == "c_CO_2026-06"
assert r(N) == 1
scalar f2021 = r(mean)
display "cust_CO_2026-06 = " %20.6f f2021
* f2022 = mwh_CO_2026-06; expected 0.7514881647262429
scalar f2022 = f2020/f2021
display "mwh_CO_2026-06 = " %20.6f f2022
* f2023 = sales_CO_2026-07; expected 2605553.63
quietly summarize value if role == "s_CO_2026-07"
assert r(N) == 1
scalar f2023 = r(mean)
display "sales_CO_2026-07 = " %20.6f f2023
* f2024 = cust_CO_2026-07; expected 2545494.0
quietly summarize value if role == "c_CO_2026-07"
assert r(N) == 1
scalar f2024 = r(mean)
display "cust_CO_2026-07 = " %20.6f f2024
* f2025 = mwh_CO_2026-07; expected 1.0235944889282786
scalar f2025 = f2023/f2024
display "mwh_CO_2026-07 = " %20.6f f2025
* f2026 = sales_CO_2026-08; expected 2478123.76
quietly summarize value if role == "s_CO_2026-08"
assert r(N) == 1
scalar f2026 = r(mean)
display "sales_CO_2026-08 = " %20.6f f2026
* f2027 = cust_CO_2026-08; expected 2547437.0
quietly summarize value if role == "c_CO_2026-08"
assert r(N) == 1
scalar f2027 = r(mean)
display "cust_CO_2026-08 = " %20.6f f2027
* f2028 = mwh_CO_2026-08; expected 0.9727909895318313
scalar f2028 = f2026/f2027
display "mwh_CO_2026-08 = " %20.6f f2028
* f2029 = sales_CO_2026-09; expected 1857778.3
quietly summarize value if role == "s_CO_2026-09"
assert r(N) == 1
scalar f2029 = r(mean)
display "sales_CO_2026-09 = " %20.6f f2029
* f2030 = cust_CO_2026-09; expected 2539738.0
quietly summarize value if role == "c_CO_2026-09"
assert r(N) == 1
scalar f2030 = r(mean)
display "cust_CO_2026-09 = " %20.6f f2030
* f2031 = mwh_CO_2026-09; expected 0.7314842318380873
scalar f2031 = f2029/f2030
display "mwh_CO_2026-09 = " %20.6f f2031
* f2032 = sales_CT_2026-01; expected 1390593.57
quietly summarize value if role == "s_CT_2026-01"
assert r(N) == 1
scalar f2032 = r(mean)
display "sales_CT_2026-01 = " %20.6f f2032
* f2033 = cust_CT_2026-01; expected 1604279.0
quietly summarize value if role == "c_CT_2026-01"
assert r(N) == 1
scalar f2033 = r(mean)
display "cust_CT_2026-01 = " %20.6f f2033
* f2034 = mwh_CT_2026-01; expected 0.866802825443704
scalar f2034 = f2032/f2033
display "mwh_CT_2026-01 = " %20.6f f2034
* f2035 = sales_CT_2026-02; expected 1268727.24
quietly summarize value if role == "s_CT_2026-02"
assert r(N) == 1
scalar f2035 = r(mean)
display "sales_CT_2026-02 = " %20.6f f2035
* f2036 = cust_CT_2026-02; expected 1606322.0
quietly summarize value if role == "c_CT_2026-02"
assert r(N) == 1
scalar f2036 = r(mean)
display "cust_CT_2026-02 = " %20.6f f2036
* f2037 = mwh_CT_2026-02; expected 0.7898336946141558
scalar f2037 = f2035/f2036
display "mwh_CT_2026-02 = " %20.6f f2037
* f2038 = sales_CT_2026-03; expected 1065901.48
quietly summarize value if role == "s_CT_2026-03"
assert r(N) == 1
scalar f2038 = r(mean)
display "sales_CT_2026-03 = " %20.6f f2038
* f2039 = cust_CT_2026-03; expected 1606320.0
quietly summarize value if role == "c_CT_2026-03"
assert r(N) == 1
scalar f2039 = r(mean)
display "cust_CT_2026-03 = " %20.6f f2039
* f2040 = mwh_CT_2026-03; expected 0.6635673340305792
scalar f2040 = f2038/f2039
display "mwh_CT_2026-03 = " %20.6f f2040
* f2041 = sales_CT_2026-04; expected 860609.83
quietly summarize value if role == "s_CT_2026-04"
assert r(N) == 1
scalar f2041 = r(mean)
display "sales_CT_2026-04 = " %20.6f f2041
* f2042 = cust_CT_2026-04; expected 1607800.0
quietly summarize value if role == "c_CT_2026-04"
assert r(N) == 1
scalar f2042 = r(mean)
display "cust_CT_2026-04 = " %20.6f f2042
* f2043 = mwh_CT_2026-04; expected 0.5352716942405772
scalar f2043 = f2041/f2042
display "mwh_CT_2026-04 = " %20.6f f2043
* f2044 = sales_CT_2026-05; expected 859915.22
quietly summarize value if role == "s_CT_2026-05"
assert r(N) == 1
scalar f2044 = r(mean)
display "sales_CT_2026-05 = " %20.6f f2044
* f2045 = cust_CT_2026-05; expected 1611753.0
quietly summarize value if role == "c_CT_2026-05"
assert r(N) == 1
scalar f2045 = r(mean)
display "cust_CT_2026-05 = " %20.6f f2045
* f2046 = mwh_CT_2026-05; expected 0.5335279164983716
scalar f2046 = f2044/f2045
display "mwh_CT_2026-05 = " %20.6f f2046
* f2047 = sales_CT_2026-06; expected 1155135.07
quietly summarize value if role == "s_CT_2026-06"
assert r(N) == 1
scalar f2047 = r(mean)
display "sales_CT_2026-06 = " %20.6f f2047
* f2048 = cust_CT_2026-06; expected 1612192.0
quietly summarize value if role == "c_CT_2026-06"
assert r(N) == 1
scalar f2048 = r(mean)
display "cust_CT_2026-06 = " %20.6f f2048
* f2049 = mwh_CT_2026-06; expected 0.7164996911037892
scalar f2049 = f2047/f2048
display "mwh_CT_2026-06 = " %20.6f f2049
* f2050 = sales_CT_2026-07; expected 1480574.13
quietly summarize value if role == "s_CT_2026-07"
assert r(N) == 1
scalar f2050 = r(mean)
display "sales_CT_2026-07 = " %20.6f f2050
* f2051 = cust_CT_2026-07; expected 1612706.0
quietly summarize value if role == "c_CT_2026-07"
assert r(N) == 1
scalar f2051 = r(mean)
display "cust_CT_2026-07 = " %20.6f f2051
* f2052 = mwh_CT_2026-07; expected 0.918068221982184
scalar f2052 = f2050/f2051
display "mwh_CT_2026-07 = " %20.6f f2052
* f2053 = sales_CT_2026-08; expected 1345122.54
quietly summarize value if role == "s_CT_2026-08"
assert r(N) == 1
scalar f2053 = r(mean)
display "sales_CT_2026-08 = " %20.6f f2053
* f2054 = cust_CT_2026-08; expected 1613280.0
quietly summarize value if role == "c_CT_2026-08"
assert r(N) == 1
scalar f2054 = r(mean)
display "cust_CT_2026-08 = " %20.6f f2054
* f2055 = mwh_CT_2026-08; expected 0.8337812035108599
scalar f2055 = f2053/f2054
display "mwh_CT_2026-08 = " %20.6f f2055
* f2056 = sales_CT_2026-09; expected 955503.52
quietly summarize value if role == "s_CT_2026-09"
assert r(N) == 1
scalar f2056 = r(mean)
display "sales_CT_2026-09 = " %20.6f f2056
* f2057 = cust_CT_2026-09; expected 1595746.0
quietly summarize value if role == "c_CT_2026-09"
assert r(N) == 1
scalar f2057 = r(mean)
display "cust_CT_2026-09 = " %20.6f f2057
* f2058 = mwh_CT_2026-09; expected 0.5987817108737857
scalar f2058 = f2056/f2057
display "mwh_CT_2026-09 = " %20.6f f2058
* f2059 = sales_DC_2026-01; expected 258655.08
quietly summarize value if role == "s_DC_2026-01"
assert r(N) == 1
scalar f2059 = r(mean)
display "sales_DC_2026-01 = " %20.6f f2059
* f2060 = cust_DC_2026-01; expected 326288.0
quietly summarize value if role == "c_DC_2026-01"
assert r(N) == 1
scalar f2060 = r(mean)
display "cust_DC_2026-01 = " %20.6f f2060
* f2061 = mwh_DC_2026-01; expected 0.7927201735889766
scalar f2061 = f2059/f2060
display "mwh_DC_2026-01 = " %20.6f f2061
* f2062 = sales_DC_2026-02; expected 232057.73
quietly summarize value if role == "s_DC_2026-02"
assert r(N) == 1
scalar f2062 = r(mean)
display "sales_DC_2026-02 = " %20.6f f2062
* f2063 = cust_DC_2026-02; expected 326608.0
quietly summarize value if role == "c_DC_2026-02"
assert r(N) == 1
scalar f2063 = r(mean)
display "cust_DC_2026-02 = " %20.6f f2063
* f2064 = mwh_DC_2026-02; expected 0.7105084076323912
scalar f2064 = f2062/f2063
display "mwh_DC_2026-02 = " %20.6f f2064
* f2065 = sales_DC_2026-03; expected 217548.01
quietly summarize value if role == "s_DC_2026-03"
assert r(N) == 1
scalar f2065 = r(mean)
display "sales_DC_2026-03 = " %20.6f f2065
* f2066 = cust_DC_2026-03; expected 326704.0
quietly summarize value if role == "c_DC_2026-03"
assert r(N) == 1
scalar f2066 = r(mean)
display "cust_DC_2026-03 = " %20.6f f2066
* f2067 = mwh_DC_2026-03; expected 0.6658871945247075
scalar f2067 = f2065/f2066
display "mwh_DC_2026-03 = " %20.6f f2067
* f2068 = sales_DC_2026-04; expected 152733.49
quietly summarize value if role == "s_DC_2026-04"
assert r(N) == 1
scalar f2068 = r(mean)
display "sales_DC_2026-04 = " %20.6f f2068
* f2069 = cust_DC_2026-04; expected 326974.0
quietly summarize value if role == "c_DC_2026-04"
assert r(N) == 1
scalar f2069 = r(mean)
display "cust_DC_2026-04 = " %20.6f f2069
* f2070 = mwh_DC_2026-04; expected 0.46711203337268403
scalar f2070 = f2068/f2069
display "mwh_DC_2026-04 = " %20.6f f2070
* f2071 = sales_DC_2026-05; expected 163979.88
quietly summarize value if role == "s_DC_2026-05"
assert r(N) == 1
scalar f2071 = r(mean)
display "sales_DC_2026-05 = " %20.6f f2071
* f2072 = cust_DC_2026-05; expected 326670.0
quietly summarize value if role == "c_DC_2026-05"
assert r(N) == 1
scalar f2072 = r(mean)
display "cust_DC_2026-05 = " %20.6f f2072
* f2073 = mwh_DC_2026-05; expected 0.5019741023050786
scalar f2073 = f2071/f2072
display "mwh_DC_2026-05 = " %20.6f f2073
* f2074 = sales_DC_2026-06; expected 194189.85
quietly summarize value if role == "s_DC_2026-06"
assert r(N) == 1
scalar f2074 = r(mean)
display "sales_DC_2026-06 = " %20.6f f2074
* f2075 = cust_DC_2026-06; expected 326739.0
quietly summarize value if role == "c_DC_2026-06"
assert r(N) == 1
scalar f2075 = r(mean)
display "cust_DC_2026-06 = " %20.6f f2075
* f2076 = mwh_DC_2026-06; expected 0.5943271234838816
scalar f2076 = f2074/f2075
display "mwh_DC_2026-06 = " %20.6f f2076
* f2077 = sales_DC_2026-07; expected 270473.86
quietly summarize value if role == "s_DC_2026-07"
assert r(N) == 1
scalar f2077 = r(mean)
display "sales_DC_2026-07 = " %20.6f f2077
* f2078 = cust_DC_2026-07; expected 326896.0
quietly summarize value if role == "c_DC_2026-07"
assert r(N) == 1
scalar f2078 = r(mean)
display "cust_DC_2026-07 = " %20.6f f2078
* f2079 = mwh_DC_2026-07; expected 0.8274003352748274
scalar f2079 = f2077/f2078
display "mwh_DC_2026-07 = " %20.6f f2079
* f2080 = sales_DC_2026-08; expected 258604.59
quietly summarize value if role == "s_DC_2026-08"
assert r(N) == 1
scalar f2080 = r(mean)
display "sales_DC_2026-08 = " %20.6f f2080
* f2081 = cust_DC_2026-08; expected 326954.0
quietly summarize value if role == "c_DC_2026-08"
assert r(N) == 1
scalar f2081 = r(mean)
display "cust_DC_2026-08 = " %20.6f f2081
* f2082 = mwh_DC_2026-08; expected 0.7909509900475296
scalar f2082 = f2080/f2081
display "mwh_DC_2026-08 = " %20.6f f2082
* f2083 = sales_DC_2026-09; expected 209206.47
quietly summarize value if role == "s_DC_2026-09"
assert r(N) == 1
scalar f2083 = r(mean)
display "sales_DC_2026-09 = " %20.6f f2083
* f2084 = cust_DC_2026-09; expected 327166.0
quietly summarize value if role == "c_DC_2026-09"
assert r(N) == 1
scalar f2084 = r(mean)
display "cust_DC_2026-09 = " %20.6f f2084
* f2085 = mwh_DC_2026-09; expected 0.6394505235874144
scalar f2085 = f2083/f2084
display "mwh_DC_2026-09 = " %20.6f f2085
* f2086 = sales_DE_2026-01; expected 560633.24
quietly summarize value if role == "s_DE_2026-01"
assert r(N) == 1
scalar f2086 = r(mean)
display "sales_DE_2026-01 = " %20.6f f2086
* f2087 = cust_DE_2026-01; expected 480414.0
quietly summarize value if role == "c_DE_2026-01"
assert r(N) == 1
scalar f2087 = r(mean)
display "cust_DE_2026-01 = " %20.6f f2087
* f2088 = mwh_DE_2026-01; expected 1.1669793969368087
scalar f2088 = f2086/f2087
display "mwh_DE_2026-01 = " %20.6f f2088
* f2089 = sales_DE_2026-02; expected 580407.94
quietly summarize value if role == "s_DE_2026-02"
assert r(N) == 1
scalar f2089 = r(mean)
display "sales_DE_2026-02 = " %20.6f f2089
* f2090 = cust_DE_2026-02; expected 480738.0
quietly summarize value if role == "c_DE_2026-02"
assert r(N) == 1
scalar f2090 = r(mean)
display "cust_DE_2026-02 = " %20.6f f2090
* f2091 = mwh_DE_2026-02; expected 1.2073269431582274
scalar f2091 = f2089/f2090
display "mwh_DE_2026-02 = " %20.6f f2091
* f2092 = sales_DE_2026-03; expected 467528.39
quietly summarize value if role == "s_DE_2026-03"
assert r(N) == 1
scalar f2092 = r(mean)
display "sales_DE_2026-03 = " %20.6f f2092
* f2093 = cust_DE_2026-03; expected 481311.0
quietly summarize value if role == "c_DE_2026-03"
assert r(N) == 1
scalar f2093 = r(mean)
display "cust_DE_2026-03 = " %20.6f f2093
* f2094 = mwh_DE_2026-03; expected 0.9713644400398079
scalar f2094 = f2092/f2093
display "mwh_DE_2026-03 = " %20.6f f2094
* f2095 = sales_DE_2026-04; expected 339604.67
quietly summarize value if role == "s_DE_2026-04"
assert r(N) == 1
scalar f2095 = r(mean)
display "sales_DE_2026-04 = " %20.6f f2095
* f2096 = cust_DE_2026-04; expected 481331.0
quietly summarize value if role == "c_DE_2026-04"
assert r(N) == 1
scalar f2096 = r(mean)
display "cust_DE_2026-04 = " %20.6f f2096
* f2097 = mwh_DE_2026-04; expected 0.7055532886932278
scalar f2097 = f2095/f2096
display "mwh_DE_2026-04 = " %20.6f f2097
* f2098 = sales_DE_2026-05; expected 337956.48
quietly summarize value if role == "s_DE_2026-05"
assert r(N) == 1
scalar f2098 = r(mean)
display "sales_DE_2026-05 = " %20.6f f2098
* f2099 = cust_DE_2026-05; expected 481756.0
quietly summarize value if role == "c_DE_2026-05"
assert r(N) == 1
scalar f2099 = r(mean)
display "cust_DE_2026-05 = " %20.6f f2099
* f2100 = mwh_DE_2026-05; expected 0.7015096438861166
scalar f2100 = f2098/f2099
display "mwh_DE_2026-05 = " %20.6f f2100
* f2101 = sales_DE_2026-06; expected 428944.18
quietly summarize value if role == "s_DE_2026-06"
assert r(N) == 1
scalar f2101 = r(mean)
display "sales_DE_2026-06 = " %20.6f f2101
* f2102 = cust_DE_2026-06; expected 482578.0
quietly summarize value if role == "c_DE_2026-06"
assert r(N) == 1
scalar f2102 = r(mean)
display "cust_DE_2026-06 = " %20.6f f2102
* f2103 = mwh_DE_2026-06; expected 0.8888597905416327
scalar f2103 = f2101/f2102
display "mwh_DE_2026-06 = " %20.6f f2103
* f2104 = sales_DE_2026-07; expected 516457.68
quietly summarize value if role == "s_DE_2026-07"
assert r(N) == 1
scalar f2104 = r(mean)
display "sales_DE_2026-07 = " %20.6f f2104
* f2105 = cust_DE_2026-07; expected 482534.0
quietly summarize value if role == "c_DE_2026-07"
assert r(N) == 1
scalar f2105 = r(mean)
display "cust_DE_2026-07 = " %20.6f f2105
* f2106 = mwh_DE_2026-07; expected 1.0703031910704737
scalar f2106 = f2104/f2105
display "mwh_DE_2026-07 = " %20.6f f2106
* f2107 = sales_DE_2026-08; expected 541950.46
quietly summarize value if role == "s_DE_2026-08"
assert r(N) == 1
scalar f2107 = r(mean)
display "sales_DE_2026-08 = " %20.6f f2107
* f2108 = cust_DE_2026-08; expected 483449.0
quietly summarize value if role == "c_DE_2026-08"
assert r(N) == 1
scalar f2108 = r(mean)
display "cust_DE_2026-08 = " %20.6f f2108
* f2109 = mwh_DE_2026-08; expected 1.1210085448516802
scalar f2109 = f2107/f2108
display "mwh_DE_2026-08 = " %20.6f f2109
* f2110 = sales_DE_2026-09; expected 491775.93
quietly summarize value if role == "s_DE_2026-09"
assert r(N) == 1
scalar f2110 = r(mean)
display "sales_DE_2026-09 = " %20.6f f2110
* f2111 = cust_DE_2026-09; expected 484634.0
quietly summarize value if role == "c_DE_2026-09"
assert r(N) == 1
scalar f2111 = r(mean)
display "cust_DE_2026-09 = " %20.6f f2111
* f2112 = mwh_DE_2026-09; expected 1.0147367497946904
scalar f2112 = f2110/f2111
display "mwh_DE_2026-09 = " %20.6f f2112
* f2113 = sales_FL_2026-01; expected 10419629.13
quietly summarize value if role == "s_FL_2026-01"
assert r(N) == 1
scalar f2113 = r(mean)
display "sales_FL_2026-01 = " %20.6f f2113
* f2114 = cust_FL_2026-01; expected 10717745.0
quietly summarize value if role == "c_FL_2026-01"
assert r(N) == 1
scalar f2114 = r(mean)
display "cust_FL_2026-01 = " %20.6f f2114
* f2115 = mwh_FL_2026-01; expected 0.9721848327236747
scalar f2115 = f2113/f2114
display "mwh_FL_2026-01 = " %20.6f f2115
* f2116 = sales_FL_2026-02; expected 10616214.23
quietly summarize value if role == "s_FL_2026-02"
assert r(N) == 1
scalar f2116 = r(mean)
display "sales_FL_2026-02 = " %20.6f f2116
* f2117 = cust_FL_2026-02; expected 10727464.0
quietly summarize value if role == "c_FL_2026-02"
assert r(N) == 1
scalar f2117 = r(mean)
display "cust_FL_2026-02 = " %20.6f f2117
* f2118 = mwh_FL_2026-02; expected 0.9896294436411066
scalar f2118 = f2116/f2117
display "mwh_FL_2026-02 = " %20.6f f2118
* f2119 = sales_FL_2026-03; expected 9676204.67
quietly summarize value if role == "s_FL_2026-03"
assert r(N) == 1
scalar f2119 = r(mean)
display "sales_FL_2026-03 = " %20.6f f2119
* f2120 = cust_FL_2026-03; expected 10749172.0
quietly summarize value if role == "c_FL_2026-03"
assert r(N) == 1
scalar f2120 = r(mean)
display "cust_FL_2026-03 = " %20.6f f2120
* f2121 = mwh_FL_2026-03; expected 0.900181397227619
scalar f2121 = f2119/f2120
display "mwh_FL_2026-03 = " %20.6f f2121
* f2122 = sales_FL_2026-04; expected 9876590.88
quietly summarize value if role == "s_FL_2026-04"
assert r(N) == 1
scalar f2122 = r(mean)
display "sales_FL_2026-04 = " %20.6f f2122
* f2123 = cust_FL_2026-04; expected 10757477.0
quietly summarize value if role == "c_FL_2026-04"
assert r(N) == 1
scalar f2123 = r(mean)
display "cust_FL_2026-04 = " %20.6f f2123
* f2124 = mwh_FL_2026-04; expected 0.9181140596442828
scalar f2124 = f2122/f2123
display "mwh_FL_2026-04 = " %20.6f f2124
* f2125 = sales_FL_2026-05; expected 11998371.8
quietly summarize value if role == "s_FL_2026-05"
assert r(N) == 1
scalar f2125 = r(mean)
display "sales_FL_2026-05 = " %20.6f f2125
* f2126 = cust_FL_2026-05; expected 10770427.0
quietly summarize value if role == "c_FL_2026-05"
assert r(N) == 1
scalar f2126 = r(mean)
display "cust_FL_2026-05 = " %20.6f f2126
* f2127 = mwh_FL_2026-05; expected 1.1140107815595426
scalar f2127 = f2125/f2126
display "mwh_FL_2026-05 = " %20.6f f2127
* f2128 = sales_FL_2026-06; expected 13941779.83
quietly summarize value if role == "s_FL_2026-06"
assert r(N) == 1
scalar f2128 = r(mean)
display "sales_FL_2026-06 = " %20.6f f2128
* f2129 = cust_FL_2026-06; expected 10785248.0
quietly summarize value if role == "c_FL_2026-06"
assert r(N) == 1
scalar f2129 = r(mean)
display "cust_FL_2026-06 = " %20.6f f2129
* f2130 = mwh_FL_2026-06; expected 1.2926712329656211
scalar f2130 = f2128/f2129
display "mwh_FL_2026-06 = " %20.6f f2130
* f2131 = sales_FL_2026-07; expected 15947793.28
quietly summarize value if role == "s_FL_2026-07"
assert r(N) == 1
scalar f2131 = r(mean)
display "sales_FL_2026-07 = " %20.6f f2131
* f2132 = cust_FL_2026-07; expected 10798346.0
quietly summarize value if role == "c_FL_2026-07"
assert r(N) == 1
scalar f2132 = r(mean)
display "cust_FL_2026-07 = " %20.6f f2132
* f2133 = mwh_FL_2026-07; expected 1.4768737063991095
scalar f2133 = f2131/f2132
display "mwh_FL_2026-07 = " %20.6f f2133
* f2134 = sales_FL_2026-08; expected 15668546.35
quietly summarize value if role == "s_FL_2026-08"
assert r(N) == 1
scalar f2134 = r(mean)
display "sales_FL_2026-08 = " %20.6f f2134
* f2135 = cust_FL_2026-08; expected 10811324.0
quietly summarize value if role == "c_FL_2026-08"
assert r(N) == 1
scalar f2135 = r(mean)
display "cust_FL_2026-08 = " %20.6f f2135
* f2136 = mwh_FL_2026-08; expected 1.4492717404454811
scalar f2136 = f2134/f2135
display "mwh_FL_2026-08 = " %20.6f f2136
* f2137 = sales_FL_2026-09; expected 14071158.91
quietly summarize value if role == "s_FL_2026-09"
assert r(N) == 1
scalar f2137 = r(mean)
display "sales_FL_2026-09 = " %20.6f f2137
* f2138 = cust_FL_2026-09; expected 10801109.0
quietly summarize value if role == "c_FL_2026-09"
assert r(N) == 1
scalar f2138 = r(mean)
display "cust_FL_2026-09 = " %20.6f f2138
* f2139 = mwh_FL_2026-09; expected 1.302751310999639
scalar f2139 = f2137/f2138
display "mwh_FL_2026-09 = " %20.6f f2139
* f2140 = sales_GA_2026-01; expected 6097553.71
quietly summarize value if role == "s_GA_2026-01"
assert r(N) == 1
scalar f2140 = r(mean)
display "sales_GA_2026-01 = " %20.6f f2140
* f2141 = cust_GA_2026-01; expected 4886479.0
quietly summarize value if role == "c_GA_2026-01"
assert r(N) == 1
scalar f2141 = r(mean)
display "cust_GA_2026-01 = " %20.6f f2141
* f2142 = mwh_GA_2026-01; expected 1.2478419962512886
scalar f2142 = f2140/f2141
display "mwh_GA_2026-01 = " %20.6f f2142
* f2143 = sales_GA_2026-02; expected 5271586.36
quietly summarize value if role == "s_GA_2026-02"
assert r(N) == 1
scalar f2143 = r(mean)
display "sales_GA_2026-02 = " %20.6f f2143
* f2144 = cust_GA_2026-02; expected 4885622.0
quietly summarize value if role == "c_GA_2026-02"
assert r(N) == 1
scalar f2144 = r(mean)
display "cust_GA_2026-02 = " %20.6f f2144
* f2145 = mwh_GA_2026-02; expected 1.0790000454394548
scalar f2145 = f2143/f2144
display "mwh_GA_2026-02 = " %20.6f f2145
* f2146 = sales_GA_2026-03; expected 4135392.01
quietly summarize value if role == "s_GA_2026-03"
assert r(N) == 1
scalar f2146 = r(mean)
display "sales_GA_2026-03 = " %20.6f f2146
* f2147 = cust_GA_2026-03; expected 4898908.0
quietly summarize value if role == "c_GA_2026-03"
assert r(N) == 1
scalar f2147 = r(mean)
display "cust_GA_2026-03 = " %20.6f f2147
* f2148 = mwh_GA_2026-03; expected 0.8441456769549458
scalar f2148 = f2146/f2147
display "mwh_GA_2026-03 = " %20.6f f2148
* f2149 = sales_GA_2026-04; expected 3961006.28
quietly summarize value if role == "s_GA_2026-04"
assert r(N) == 1
scalar f2149 = r(mean)
display "sales_GA_2026-04 = " %20.6f f2149
* f2150 = cust_GA_2026-04; expected 4901014.0
quietly summarize value if role == "c_GA_2026-04"
assert r(N) == 1
scalar f2150 = r(mean)
display "cust_GA_2026-04 = " %20.6f f2150
* f2151 = mwh_GA_2026-04; expected 0.8082013803674096
scalar f2151 = f2149/f2150
display "mwh_GA_2026-04 = " %20.6f f2151
* f2152 = sales_GA_2026-05; expected 4623278.69
quietly summarize value if role == "s_GA_2026-05"
assert r(N) == 1
scalar f2152 = r(mean)
display "sales_GA_2026-05 = " %20.6f f2152
* f2153 = cust_GA_2026-05; expected 4906704.0
quietly summarize value if role == "c_GA_2026-05"
assert r(N) == 1
scalar f2153 = r(mean)
display "cust_GA_2026-05 = " %20.6f f2153
* f2154 = mwh_GA_2026-05; expected 0.9422371290381487
scalar f2154 = f2152/f2153
display "mwh_GA_2026-05 = " %20.6f f2154
* f2155 = sales_GA_2026-06; expected 5902343.88
quietly summarize value if role == "s_GA_2026-06"
assert r(N) == 1
scalar f2155 = r(mean)
display "sales_GA_2026-06 = " %20.6f f2155
* f2156 = cust_GA_2026-06; expected 4914055.0
quietly summarize value if role == "c_GA_2026-06"
assert r(N) == 1
scalar f2156 = r(mean)
display "cust_GA_2026-06 = " %20.6f f2156
* f2157 = mwh_GA_2026-06; expected 1.2011147372180409
scalar f2157 = f2155/f2156
display "mwh_GA_2026-06 = " %20.6f f2157
* f2158 = sales_GA_2026-07; expected 7270119.97
quietly summarize value if role == "s_GA_2026-07"
assert r(N) == 1
scalar f2158 = r(mean)
display "sales_GA_2026-07 = " %20.6f f2158
* f2159 = cust_GA_2026-07; expected 4920057.0
quietly summarize value if role == "c_GA_2026-07"
assert r(N) == 1
scalar f2159 = r(mean)
display "cust_GA_2026-07 = " %20.6f f2159
* f2160 = mwh_GA_2026-07; expected 1.4776495414585644
scalar f2160 = f2158/f2159
display "mwh_GA_2026-07 = " %20.6f f2160
* f2161 = sales_GA_2026-08; expected 7249293.31
quietly summarize value if role == "s_GA_2026-08"
assert r(N) == 1
scalar f2161 = r(mean)
display "sales_GA_2026-08 = " %20.6f f2161
* f2162 = cust_GA_2026-08; expected 4927816.0
quietly summarize value if role == "c_GA_2026-08"
assert r(N) == 1
scalar f2162 = r(mean)
display "cust_GA_2026-08 = " %20.6f f2162
* f2163 = mwh_GA_2026-08; expected 1.4710965892395331
scalar f2163 = f2161/f2162
display "mwh_GA_2026-08 = " %20.6f f2163
* f2164 = sales_GA_2026-09; expected 6343272.01
quietly summarize value if role == "s_GA_2026-09"
assert r(N) == 1
scalar f2164 = r(mean)
display "sales_GA_2026-09 = " %20.6f f2164
* f2165 = cust_GA_2026-09; expected 4921011.0
quietly summarize value if role == "c_GA_2026-09"
assert r(N) == 1
scalar f2165 = r(mean)
display "cust_GA_2026-09 = " %20.6f f2165
* f2166 = mwh_GA_2026-09; expected 1.289018051371964
scalar f2166 = f2164/f2165
display "mwh_GA_2026-09 = " %20.6f f2166
* f2167 = sales_HI_2026-01; expected 251721.21
quietly summarize value if role == "s_HI_2026-01"
assert r(N) == 1
scalar f2167 = r(mean)
display "sales_HI_2026-01 = " %20.6f f2167
* f2168 = cust_HI_2026-01; expected 450550.0
quietly summarize value if role == "c_HI_2026-01"
assert r(N) == 1
scalar f2168 = r(mean)
display "cust_HI_2026-01 = " %20.6f f2168
* f2169 = mwh_HI_2026-01; expected 0.5586976140272999
scalar f2169 = f2167/f2168
display "mwh_HI_2026-01 = " %20.6f f2169
* f2170 = sales_HI_2026-02; expected 190370.26
quietly summarize value if role == "s_HI_2026-02"
assert r(N) == 1
scalar f2170 = r(mean)
display "sales_HI_2026-02 = " %20.6f f2170
* f2171 = cust_HI_2026-02; expected 450774.0
quietly summarize value if role == "c_HI_2026-02"
assert r(N) == 1
scalar f2171 = r(mean)
display "cust_HI_2026-02 = " %20.6f f2171
* f2172 = mwh_HI_2026-02; expected 0.4223186341714473
scalar f2172 = f2170/f2171
display "mwh_HI_2026-02 = " %20.6f f2172
* f2173 = sales_HI_2026-03; expected 218674.34
quietly summarize value if role == "s_HI_2026-03"
assert r(N) == 1
scalar f2173 = r(mean)
display "sales_HI_2026-03 = " %20.6f f2173
* f2174 = cust_HI_2026-03; expected 451105.0
quietly summarize value if role == "c_HI_2026-03"
assert r(N) == 1
scalar f2174 = r(mean)
display "cust_HI_2026-03 = " %20.6f f2174
* f2175 = mwh_HI_2026-03; expected 0.484752640737744
scalar f2175 = f2173/f2174
display "mwh_HI_2026-03 = " %20.6f f2175
* f2176 = sales_HI_2026-04; expected 214998.77
quietly summarize value if role == "s_HI_2026-04"
assert r(N) == 1
scalar f2176 = r(mean)
display "sales_HI_2026-04 = " %20.6f f2176
* f2177 = cust_HI_2026-04; expected 451117.0
quietly summarize value if role == "c_HI_2026-04"
assert r(N) == 1
scalar f2177 = r(mean)
display "cust_HI_2026-04 = " %20.6f f2177
* f2178 = mwh_HI_2026-04; expected 0.4765920370990231
scalar f2178 = f2176/f2177
display "mwh_HI_2026-04 = " %20.6f f2178
* f2179 = sales_HI_2026-05; expected 216524.29
quietly summarize value if role == "s_HI_2026-05"
assert r(N) == 1
scalar f2179 = r(mean)
display "sales_HI_2026-05 = " %20.6f f2179
* f2180 = cust_HI_2026-05; expected 451210.0
quietly summarize value if role == "c_HI_2026-05"
assert r(N) == 1
scalar f2180 = r(mean)
display "cust_HI_2026-05 = " %20.6f f2180
* f2181 = mwh_HI_2026-05; expected 0.4798747589814056
scalar f2181 = f2179/f2180
display "mwh_HI_2026-05 = " %20.6f f2181
* f2182 = sales_HI_2026-06; expected 217768.97
quietly summarize value if role == "s_HI_2026-06"
assert r(N) == 1
scalar f2182 = r(mean)
display "sales_HI_2026-06 = " %20.6f f2182
* f2183 = cust_HI_2026-06; expected 451525.0
quietly summarize value if role == "c_HI_2026-06"
assert r(N) == 1
scalar f2183 = r(mean)
display "cust_HI_2026-06 = " %20.6f f2183
* f2184 = mwh_HI_2026-06; expected 0.48229659487293064
scalar f2184 = f2182/f2183
display "mwh_HI_2026-06 = " %20.6f f2184
* f2185 = sales_HI_2026-07; expected 246649.21
quietly summarize value if role == "s_HI_2026-07"
assert r(N) == 1
scalar f2185 = r(mean)
display "sales_HI_2026-07 = " %20.6f f2185
* f2186 = cust_HI_2026-07; expected 451588.0
quietly summarize value if role == "c_HI_2026-07"
assert r(N) == 1
scalar f2186 = r(mean)
display "cust_HI_2026-07 = " %20.6f f2186
* f2187 = mwh_HI_2026-07; expected 0.5461819401755582
scalar f2187 = f2185/f2186
display "mwh_HI_2026-07 = " %20.6f f2187
* f2188 = sales_HI_2026-08; expected 257565.21
quietly summarize value if role == "s_HI_2026-08"
assert r(N) == 1
scalar f2188 = r(mean)
display "sales_HI_2026-08 = " %20.6f f2188
* f2189 = cust_HI_2026-08; expected 451694.0
quietly summarize value if role == "c_HI_2026-08"
assert r(N) == 1
scalar f2189 = r(mean)
display "cust_HI_2026-08 = " %20.6f f2189
* f2190 = mwh_HI_2026-08; expected 0.5702205696777022
scalar f2190 = f2188/f2189
display "mwh_HI_2026-08 = " %20.6f f2190
* f2191 = sales_HI_2026-09; expected 249624.16
quietly summarize value if role == "s_HI_2026-09"
assert r(N) == 1
scalar f2191 = r(mean)
display "sales_HI_2026-09 = " %20.6f f2191
* f2192 = cust_HI_2026-09; expected 451110.0
quietly summarize value if role == "c_HI_2026-09"
assert r(N) == 1
scalar f2192 = r(mean)
display "cust_HI_2026-09 = " %20.6f f2192
* f2193 = mwh_HI_2026-09; expected 0.5533554122054488
scalar f2193 = f2191/f2192
display "mwh_HI_2026-09 = " %20.6f f2193
* f2194 = sales_IA_2026-01; expected 1599483.42
quietly summarize value if role == "s_IA_2026-01"
assert r(N) == 1
scalar f2194 = r(mean)
display "sales_IA_2026-01 = " %20.6f f2194
* f2195 = cust_IA_2026-01; expected 1482097.0
quietly summarize value if role == "c_IA_2026-01"
assert r(N) == 1
scalar f2195 = r(mean)
display "cust_IA_2026-01 = " %20.6f f2195
* f2196 = mwh_IA_2026-01; expected 1.0792029266640442
scalar f2196 = f2194/f2195
display "mwh_IA_2026-01 = " %20.6f f2196
* f2197 = sales_IA_2026-02; expected 1292976.62
quietly summarize value if role == "s_IA_2026-02"
assert r(N) == 1
scalar f2197 = r(mean)
display "sales_IA_2026-02 = " %20.6f f2197
* f2198 = cust_IA_2026-02; expected 1483501.0
quietly summarize value if role == "c_IA_2026-02"
assert r(N) == 1
scalar f2198 = r(mean)
display "cust_IA_2026-02 = " %20.6f f2198
* f2199 = mwh_IA_2026-02; expected 0.871571114545929
scalar f2199 = f2197/f2198
display "mwh_IA_2026-02 = " %20.6f f2199
* f2200 = sales_IA_2026-03; expected 1199856.73
quietly summarize value if role == "s_IA_2026-03"
assert r(N) == 1
scalar f2200 = r(mean)
display "sales_IA_2026-03 = " %20.6f f2200
* f2201 = cust_IA_2026-03; expected 1484788.0
quietly summarize value if role == "c_IA_2026-03"
assert r(N) == 1
scalar f2201 = r(mean)
display "cust_IA_2026-03 = " %20.6f f2201
* f2202 = mwh_IA_2026-03; expected 0.8080996950406388
scalar f2202 = f2200/f2201
display "mwh_IA_2026-03 = " %20.6f f2202
* f2203 = sales_IA_2026-04; expected 988163.64
quietly summarize value if role == "s_IA_2026-04"
assert r(N) == 1
scalar f2203 = r(mean)
display "sales_IA_2026-04 = " %20.6f f2203
* f2204 = cust_IA_2026-04; expected 1484799.0
quietly summarize value if role == "c_IA_2026-04"
assert r(N) == 1
scalar f2204 = r(mean)
display "cust_IA_2026-04 = " %20.6f f2204
* f2205 = mwh_IA_2026-04; expected 0.6655201411100088
scalar f2205 = f2203/f2204
display "mwh_IA_2026-04 = " %20.6f f2205
* f2206 = sales_IA_2026-05; expected 1029695.35
quietly summarize value if role == "s_IA_2026-05"
assert r(N) == 1
scalar f2206 = r(mean)
display "sales_IA_2026-05 = " %20.6f f2206
* f2207 = cust_IA_2026-05; expected 1483725.0
quietly summarize value if role == "c_IA_2026-05"
assert r(N) == 1
scalar f2207 = r(mean)
display "cust_IA_2026-05 = " %20.6f f2207
* f2208 = mwh_IA_2026-05; expected 0.6939933950024432
scalar f2208 = f2206/f2207
display "mwh_IA_2026-05 = " %20.6f f2208
* f2209 = sales_IA_2026-06; expected 1271793.81
quietly summarize value if role == "s_IA_2026-06"
assert r(N) == 1
scalar f2209 = r(mean)
display "sales_IA_2026-06 = " %20.6f f2209
* f2210 = cust_IA_2026-06; expected 1485058.0
quietly summarize value if role == "c_IA_2026-06"
assert r(N) == 1
scalar f2210 = r(mean)
display "cust_IA_2026-06 = " %20.6f f2210
* f2211 = mwh_IA_2026-06; expected 0.8563933597206305
scalar f2211 = f2209/f2210
display "mwh_IA_2026-06 = " %20.6f f2211
* f2212 = sales_IA_2026-07; expected 1797308.26
quietly summarize value if role == "s_IA_2026-07"
assert r(N) == 1
scalar f2212 = r(mean)
display "sales_IA_2026-07 = " %20.6f f2212
* f2213 = cust_IA_2026-07; expected 1487134.0
quietly summarize value if role == "c_IA_2026-07"
assert r(N) == 1
scalar f2213 = r(mean)
display "cust_IA_2026-07 = " %20.6f f2213
* f2214 = mwh_IA_2026-07; expected 1.2085718301108037
scalar f2214 = f2212/f2213
display "mwh_IA_2026-07 = " %20.6f f2214
* f2215 = sales_IA_2026-08; expected 1296860.19
quietly summarize value if role == "s_IA_2026-08"
assert r(N) == 1
scalar f2215 = r(mean)
display "sales_IA_2026-08 = " %20.6f f2215
* f2216 = cust_IA_2026-08; expected 1487439.0
quietly summarize value if role == "c_IA_2026-08"
assert r(N) == 1
scalar f2216 = r(mean)
display "cust_IA_2026-08 = " %20.6f f2216
* f2217 = mwh_IA_2026-08; expected 0.8718745373759865
scalar f2217 = f2215/f2216
display "mwh_IA_2026-08 = " %20.6f f2217
* f2218 = sales_IA_2026-09; expected 1265925.67
quietly summarize value if role == "s_IA_2026-09"
assert r(N) == 1
scalar f2218 = r(mean)
display "sales_IA_2026-09 = " %20.6f f2218
* f2219 = cust_IA_2026-09; expected 1487336.0
quietly summarize value if role == "c_IA_2026-09"
assert r(N) == 1
scalar f2219 = r(mean)
display "cust_IA_2026-09 = " %20.6f f2219
* f2220 = mwh_IA_2026-09; expected 0.851136306792816
scalar f2220 = f2218/f2219
display "mwh_IA_2026-09 = " %20.6f f2220
* f2221 = sales_ID_2026-01; expected 1062983.34
quietly summarize value if role == "s_ID_2026-01"
assert r(N) == 1
scalar f2221 = r(mean)
display "sales_ID_2026-01 = " %20.6f f2221
* f2222 = cust_ID_2026-01; expected 898297.0
quietly summarize value if role == "c_ID_2026-01"
assert r(N) == 1
scalar f2222 = r(mean)
display "cust_ID_2026-01 = " %20.6f f2222
* f2223 = mwh_ID_2026-01; expected 1.183331726589313
scalar f2223 = f2221/f2222
display "mwh_ID_2026-01 = " %20.6f f2223
* f2224 = sales_ID_2026-02; expected 849816.84
quietly summarize value if role == "s_ID_2026-02"
assert r(N) == 1
scalar f2224 = r(mean)
display "sales_ID_2026-02 = " %20.6f f2224
* f2225 = cust_ID_2026-02; expected 899884.0
quietly summarize value if role == "c_ID_2026-02"
assert r(N) == 1
scalar f2225 = r(mean)
display "cust_ID_2026-02 = " %20.6f f2225
* f2226 = mwh_ID_2026-02; expected 0.9443626511861528
scalar f2226 = f2224/f2225
display "mwh_ID_2026-02 = " %20.6f f2226
* f2227 = sales_ID_2026-03; expected 781082.1
quietly summarize value if role == "s_ID_2026-03"
assert r(N) == 1
scalar f2227 = r(mean)
display "sales_ID_2026-03 = " %20.6f f2227
* f2228 = cust_ID_2026-03; expected 902268.0
quietly summarize value if role == "c_ID_2026-03"
assert r(N) == 1
scalar f2228 = r(mean)
display "cust_ID_2026-03 = " %20.6f f2228
* f2229 = mwh_ID_2026-03; expected 0.8656874675816941
scalar f2229 = f2227/f2228
display "mwh_ID_2026-03 = " %20.6f f2229
* f2230 = sales_ID_2026-04; expected 688854.06
quietly summarize value if role == "s_ID_2026-04"
assert r(N) == 1
scalar f2230 = r(mean)
display "sales_ID_2026-04 = " %20.6f f2230
* f2231 = cust_ID_2026-04; expected 903318.0
quietly summarize value if role == "c_ID_2026-04"
assert r(N) == 1
scalar f2231 = r(mean)
display "cust_ID_2026-04 = " %20.6f f2231
* f2232 = mwh_ID_2026-04; expected 0.762582014307254
scalar f2232 = f2230/f2231
display "mwh_ID_2026-04 = " %20.6f f2232
* f2233 = sales_ID_2026-05; expected 675070.92
quietly summarize value if role == "s_ID_2026-05"
assert r(N) == 1
scalar f2233 = r(mean)
display "sales_ID_2026-05 = " %20.6f f2233
* f2234 = cust_ID_2026-05; expected 904531.0
quietly summarize value if role == "c_ID_2026-05"
assert r(N) == 1
scalar f2234 = r(mean)
display "cust_ID_2026-05 = " %20.6f f2234
* f2235 = mwh_ID_2026-05; expected 0.7463214859413332
scalar f2235 = f2233/f2234
display "mwh_ID_2026-05 = " %20.6f f2235
* f2236 = sales_ID_2026-06; expected 719589.72
quietly summarize value if role == "s_ID_2026-06"
assert r(N) == 1
scalar f2236 = r(mean)
display "sales_ID_2026-06 = " %20.6f f2236
* f2237 = cust_ID_2026-06; expected 906583.0
quietly summarize value if role == "c_ID_2026-06"
assert r(N) == 1
scalar f2237 = r(mean)
display "cust_ID_2026-06 = " %20.6f f2237
* f2238 = mwh_ID_2026-06; expected 0.793738378063564
scalar f2238 = f2236/f2237
display "mwh_ID_2026-06 = " %20.6f f2238
* f2239 = sales_ID_2026-07; expected 1009775.94
quietly summarize value if role == "s_ID_2026-07"
assert r(N) == 1
scalar f2239 = r(mean)
display "sales_ID_2026-07 = " %20.6f f2239
* f2240 = cust_ID_2026-07; expected 908465.0
quietly summarize value if role == "c_ID_2026-07"
assert r(N) == 1
scalar f2240 = r(mean)
display "cust_ID_2026-07 = " %20.6f f2240
* f2241 = mwh_ID_2026-07; expected 1.1115188147039237
scalar f2241 = f2239/f2240
display "mwh_ID_2026-07 = " %20.6f f2241
* f2242 = sales_ID_2026-08; expected 933444.26
quietly summarize value if role == "s_ID_2026-08"
assert r(N) == 1
scalar f2242 = r(mean)
display "sales_ID_2026-08 = " %20.6f f2242
* f2243 = cust_ID_2026-08; expected 910205.0
quietly summarize value if role == "c_ID_2026-08"
assert r(N) == 1
scalar f2243 = r(mean)
display "cust_ID_2026-08 = " %20.6f f2243
* f2244 = mwh_ID_2026-08; expected 1.0255318966606424
scalar f2244 = f2242/f2243
display "mwh_ID_2026-08 = " %20.6f f2244
* f2245 = sales_ID_2026-09; expected 652540.04
quietly summarize value if role == "s_ID_2026-09"
assert r(N) == 1
scalar f2245 = r(mean)
display "sales_ID_2026-09 = " %20.6f f2245
* f2246 = cust_ID_2026-09; expected 911631.0
quietly summarize value if role == "c_ID_2026-09"
assert r(N) == 1
scalar f2246 = r(mean)
display "cust_ID_2026-09 = " %20.6f f2246
* f2247 = mwh_ID_2026-09; expected 0.7157940438620451
scalar f2247 = f2245/f2246
display "mwh_ID_2026-09 = " %20.6f f2247
* f2248 = sales_IL_2026-01; expected 4398370.69
quietly summarize value if role == "s_IL_2026-01"
assert r(N) == 1
scalar f2248 = r(mean)
display "sales_IL_2026-01 = " %20.6f f2248
* f2249 = cust_IL_2026-01; expected 5414712.0
quietly summarize value if role == "c_IL_2026-01"
assert r(N) == 1
scalar f2249 = r(mean)
display "cust_IL_2026-01 = " %20.6f f2249
* f2250 = mwh_IL_2026-01; expected 0.8123000244519007
scalar f2250 = f2248/f2249
display "mwh_IL_2026-01 = " %20.6f f2250
* f2251 = sales_IL_2026-02; expected 3896010.94
quietly summarize value if role == "s_IL_2026-02"
assert r(N) == 1
scalar f2251 = r(mean)
display "sales_IL_2026-02 = " %20.6f f2251
* f2252 = cust_IL_2026-02; expected 5415308.0
quietly summarize value if role == "c_IL_2026-02"
assert r(N) == 1
scalar f2252 = r(mean)
display "cust_IL_2026-02 = " %20.6f f2252
* f2253 = mwh_IL_2026-02; expected 0.7194440168500111
scalar f2253 = f2251/f2252
display "mwh_IL_2026-02 = " %20.6f f2253
* f2254 = sales_IL_2026-03; expected 3319339.28
quietly summarize value if role == "s_IL_2026-03"
assert r(N) == 1
scalar f2254 = r(mean)
display "sales_IL_2026-03 = " %20.6f f2254
* f2255 = cust_IL_2026-03; expected 5419727.0
quietly summarize value if role == "c_IL_2026-03"
assert r(N) == 1
scalar f2255 = r(mean)
display "cust_IL_2026-03 = " %20.6f f2255
* f2256 = mwh_IL_2026-03; expected 0.6124550701539025
scalar f2256 = f2254/f2255
display "mwh_IL_2026-03 = " %20.6f f2256
* f2257 = sales_IL_2026-04; expected 2913364.83
quietly summarize value if role == "s_IL_2026-04"
assert r(N) == 1
scalar f2257 = r(mean)
display "sales_IL_2026-04 = " %20.6f f2257
* f2258 = cust_IL_2026-04; expected 5419122.0
quietly summarize value if role == "c_IL_2026-04"
assert r(N) == 1
scalar f2258 = r(mean)
display "cust_IL_2026-04 = " %20.6f f2258
* f2259 = mwh_IL_2026-04; expected 0.5376082749198118
scalar f2259 = f2257/f2258
display "mwh_IL_2026-04 = " %20.6f f2259
* f2260 = sales_IL_2026-05; expected 2782396.68
quietly summarize value if role == "s_IL_2026-05"
assert r(N) == 1
scalar f2260 = r(mean)
display "sales_IL_2026-05 = " %20.6f f2260
* f2261 = cust_IL_2026-05; expected 5410276.0
quietly summarize value if role == "c_IL_2026-05"
assert r(N) == 1
scalar f2261 = r(mean)
display "cust_IL_2026-05 = " %20.6f f2261
* f2262 = mwh_IL_2026-05; expected 0.514279988673406
scalar f2262 = f2260/f2261
display "mwh_IL_2026-05 = " %20.6f f2262
* f2263 = sales_IL_2026-06; expected 3891782.95
quietly summarize value if role == "s_IL_2026-06"
assert r(N) == 1
scalar f2263 = r(mean)
display "sales_IL_2026-06 = " %20.6f f2263
* f2264 = cust_IL_2026-06; expected 5417992.0
quietly summarize value if role == "c_IL_2026-06"
assert r(N) == 1
scalar f2264 = r(mean)
display "cust_IL_2026-06 = " %20.6f f2264
* f2265 = mwh_IL_2026-06; expected 0.7183072529453717
scalar f2265 = f2263/f2264
display "mwh_IL_2026-06 = " %20.6f f2265
* f2266 = sales_IL_2026-07; expected 5444224.05
quietly summarize value if role == "s_IL_2026-07"
assert r(N) == 1
scalar f2266 = r(mean)
display "sales_IL_2026-07 = " %20.6f f2266
* f2267 = cust_IL_2026-07; expected 5418916.0
quietly summarize value if role == "c_IL_2026-07"
assert r(N) == 1
scalar f2267 = r(mean)
display "cust_IL_2026-07 = " %20.6f f2267
* f2268 = mwh_IL_2026-07; expected 1.0046703159820156
scalar f2268 = f2266/f2267
display "mwh_IL_2026-07 = " %20.6f f2268
* f2269 = sales_IL_2026-08; expected 4800781.98
quietly summarize value if role == "s_IL_2026-08"
assert r(N) == 1
scalar f2269 = r(mean)
display "sales_IL_2026-08 = " %20.6f f2269
* f2270 = cust_IL_2026-08; expected 5416953.0
quietly summarize value if role == "c_IL_2026-08"
assert r(N) == 1
scalar f2270 = r(mean)
display "cust_IL_2026-08 = " %20.6f f2270
* f2271 = mwh_IL_2026-08; expected 0.8862513630817916
scalar f2271 = f2269/f2270
display "mwh_IL_2026-08 = " %20.6f f2271
* f2272 = sales_IL_2026-09; expected 4781712.08
quietly summarize value if role == "s_IL_2026-09"
assert r(N) == 1
scalar f2272 = r(mean)
display "sales_IL_2026-09 = " %20.6f f2272
* f2273 = cust_IL_2026-09; expected 5419615.0
quietly summarize value if role == "c_IL_2026-09"
assert r(N) == 1
scalar f2273 = r(mean)
display "cust_IL_2026-09 = " %20.6f f2273
* f2274 = mwh_IL_2026-09; expected 0.88229737352192
scalar f2274 = f2272/f2273
display "mwh_IL_2026-09 = " %20.6f f2274
* f2275 = sales_IN_2026-01; expected 3592844.07
quietly summarize value if role == "s_IN_2026-01"
assert r(N) == 1
scalar f2275 = r(mean)
display "sales_IN_2026-01 = " %20.6f f2275
* f2276 = cust_IN_2026-01; expected 3027627.0
quietly summarize value if role == "c_IN_2026-01"
assert r(N) == 1
scalar f2276 = r(mean)
display "cust_IN_2026-01 = " %20.6f f2276
* f2277 = mwh_IN_2026-01; expected 1.1866864940760535
scalar f2277 = f2275/f2276
display "mwh_IN_2026-01 = " %20.6f f2277
* f2278 = sales_IN_2026-02; expected 3301595.41
quietly summarize value if role == "s_IN_2026-02"
assert r(N) == 1
scalar f2278 = r(mean)
display "sales_IN_2026-02 = " %20.6f f2278
* f2279 = cust_IN_2026-02; expected 3030849.0
quietly summarize value if role == "c_IN_2026-02"
assert r(N) == 1
scalar f2279 = r(mean)
display "cust_IN_2026-02 = " %20.6f f2279
* f2280 = mwh_IN_2026-02; expected 1.089330220674141
scalar f2280 = f2278/f2279
display "mwh_IN_2026-02 = " %20.6f f2280
* f2281 = sales_IN_2026-03; expected 2443467.66
quietly summarize value if role == "s_IN_2026-03"
assert r(N) == 1
scalar f2281 = r(mean)
display "sales_IN_2026-03 = " %20.6f f2281
* f2282 = cust_IN_2026-03; expected 3032243.0
quietly summarize value if role == "c_IN_2026-03"
assert r(N) == 1
scalar f2282 = r(mean)
display "cust_IN_2026-03 = " %20.6f f2282
* f2283 = mwh_IN_2026-03; expected 0.8058284444881232
scalar f2283 = f2281/f2282
display "mwh_IN_2026-03 = " %20.6f f2283
* f2284 = sales_IN_2026-04; expected 2087217.43
quietly summarize value if role == "s_IN_2026-04"
assert r(N) == 1
scalar f2284 = r(mean)
display "sales_IN_2026-04 = " %20.6f f2284
* f2285 = cust_IN_2026-04; expected 3032876.0
quietly summarize value if role == "c_IN_2026-04"
assert r(N) == 1
scalar f2285 = r(mean)
display "cust_IN_2026-04 = " %20.6f f2285
* f2286 = mwh_IN_2026-04; expected 0.6881974172369724
scalar f2286 = f2284/f2285
display "mwh_IN_2026-04 = " %20.6f f2286
* f2287 = sales_IN_2026-05; expected 2164451.72
quietly summarize value if role == "s_IN_2026-05"
assert r(N) == 1
scalar f2287 = r(mean)
display "sales_IN_2026-05 = " %20.6f f2287
* f2288 = cust_IN_2026-05; expected 3034346.0
quietly summarize value if role == "c_IN_2026-05"
assert r(N) == 1
scalar f2288 = r(mean)
display "cust_IN_2026-05 = " %20.6f f2288
* f2289 = mwh_IN_2026-05; expected 0.7133173738261886
scalar f2289 = f2287/f2288
display "mwh_IN_2026-05 = " %20.6f f2289
* f2290 = sales_IN_2026-06; expected 2845863.34
quietly summarize value if role == "s_IN_2026-06"
assert r(N) == 1
scalar f2290 = r(mean)
display "sales_IN_2026-06 = " %20.6f f2290
* f2291 = cust_IN_2026-06; expected 3037666.0
quietly summarize value if role == "c_IN_2026-06"
assert r(N) == 1
scalar f2291 = r(mean)
display "cust_IN_2026-06 = " %20.6f f2291
* f2292 = mwh_IN_2026-06; expected 0.9368585420516936
scalar f2292 = f2290/f2291
display "mwh_IN_2026-06 = " %20.6f f2292
* f2293 = sales_IN_2026-07; expected 3724056.32
quietly summarize value if role == "s_IN_2026-07"
assert r(N) == 1
scalar f2293 = r(mean)
display "sales_IN_2026-07 = " %20.6f f2293
* f2294 = cust_IN_2026-07; expected 3039627.0
quietly summarize value if role == "c_IN_2026-07"
assert r(N) == 1
scalar f2294 = r(mean)
display "cust_IN_2026-07 = " %20.6f f2294
* f2295 = mwh_IN_2026-07; expected 1.2251688513097165
scalar f2295 = f2293/f2294
display "mwh_IN_2026-07 = " %20.6f f2295
* f2296 = sales_IN_2026-08; expected 3374739.85
quietly summarize value if role == "s_IN_2026-08"
assert r(N) == 1
scalar f2296 = r(mean)
display "sales_IN_2026-08 = " %20.6f f2296
* f2297 = cust_IN_2026-08; expected 3039552.0
quietly summarize value if role == "c_IN_2026-08"
assert r(N) == 1
scalar f2297 = r(mean)
display "cust_IN_2026-08 = " %20.6f f2297
* f2298 = mwh_IN_2026-08; expected 1.1102754122976017
scalar f2298 = f2296/f2297
display "mwh_IN_2026-08 = " %20.6f f2298
* f2299 = sales_IN_2026-09; expected 3134159.13
quietly summarize value if role == "s_IN_2026-09"
assert r(N) == 1
scalar f2299 = r(mean)
display "sales_IN_2026-09 = " %20.6f f2299
* f2300 = cust_IN_2026-09; expected 3046696.0
quietly summarize value if role == "c_IN_2026-09"
assert r(N) == 1
scalar f2300 = r(mean)
display "cust_IN_2026-09 = " %20.6f f2300
* f2301 = mwh_IN_2026-09; expected 1.0287075343257088
scalar f2301 = f2299/f2300
display "mwh_IN_2026-09 = " %20.6f f2301
* f2302 = sales_KS_2026-01; expected 1358093.08
quietly summarize value if role == "s_KS_2026-01"
assert r(N) == 1
scalar f2302 = r(mean)
display "sales_KS_2026-01 = " %20.6f f2302
* f2303 = cust_KS_2026-01; expected 1352112.0
quietly summarize value if role == "c_KS_2026-01"
assert r(N) == 1
scalar f2303 = r(mean)
display "cust_KS_2026-01 = " %20.6f f2303
* f2304 = mwh_KS_2026-01; expected 1.004423509295088
scalar f2304 = f2302/f2303
display "mwh_KS_2026-01 = " %20.6f f2304
* f2305 = sales_KS_2026-02; expected 996558.27
quietly summarize value if role == "s_KS_2026-02"
assert r(N) == 1
scalar f2305 = r(mean)
display "sales_KS_2026-02 = " %20.6f f2305
* f2306 = cust_KS_2026-02; expected 1353463.0
quietly summarize value if role == "c_KS_2026-02"
assert r(N) == 1
scalar f2306 = r(mean)
display "cust_KS_2026-02 = " %20.6f f2306
* f2307 = mwh_KS_2026-02; expected 0.7363025586957309
scalar f2307 = f2305/f2306
display "mwh_KS_2026-02 = " %20.6f f2307
* f2308 = sales_KS_2026-03; expected 939062.76
quietly summarize value if role == "s_KS_2026-03"
assert r(N) == 1
scalar f2308 = r(mean)
display "sales_KS_2026-03 = " %20.6f f2308
* f2309 = cust_KS_2026-03; expected 1356229.0
quietly summarize value if role == "c_KS_2026-03"
assert r(N) == 1
scalar f2309 = r(mean)
display "cust_KS_2026-03 = " %20.6f f2309
* f2310 = mwh_KS_2026-03; expected 0.6924072262132722
scalar f2310 = f2308/f2309
display "mwh_KS_2026-03 = " %20.6f f2310
* f2311 = sales_KS_2026-04; expected 859407.73
quietly summarize value if role == "s_KS_2026-04"
assert r(N) == 1
scalar f2311 = r(mean)
display "sales_KS_2026-04 = " %20.6f f2311
* f2312 = cust_KS_2026-04; expected 1355296.0
quietly summarize value if role == "c_KS_2026-04"
assert r(N) == 1
scalar f2312 = r(mean)
display "cust_KS_2026-04 = " %20.6f f2312
* f2313 = mwh_KS_2026-04; expected 0.6341107256274644
scalar f2313 = f2311/f2312
display "mwh_KS_2026-04 = " %20.6f f2313
* f2314 = sales_KS_2026-05; expected 1039160.42
quietly summarize value if role == "s_KS_2026-05"
assert r(N) == 1
scalar f2314 = r(mean)
display "sales_KS_2026-05 = " %20.6f f2314
* f2315 = cust_KS_2026-05; expected 1360260.0
quietly summarize value if role == "c_KS_2026-05"
assert r(N) == 1
scalar f2315 = r(mean)
display "cust_KS_2026-05 = " %20.6f f2315
* f2316 = mwh_KS_2026-05; expected 0.7639424962874745
scalar f2316 = f2314/f2315
display "mwh_KS_2026-05 = " %20.6f f2316
* f2317 = sales_KS_2026-06; expected 1413802.65
quietly summarize value if role == "s_KS_2026-06"
assert r(N) == 1
scalar f2317 = r(mean)
display "sales_KS_2026-06 = " %20.6f f2317
* f2318 = cust_KS_2026-06; expected 1357813.0
quietly summarize value if role == "c_KS_2026-06"
assert r(N) == 1
scalar f2318 = r(mean)
display "cust_KS_2026-06 = " %20.6f f2318
* f2319 = mwh_KS_2026-06; expected 1.0412351700860132
scalar f2319 = f2317/f2318
display "mwh_KS_2026-06 = " %20.6f f2319
* f2320 = sales_KS_2026-07; expected 1856085.3
quietly summarize value if role == "s_KS_2026-07"
assert r(N) == 1
scalar f2320 = r(mean)
display "sales_KS_2026-07 = " %20.6f f2320
* f2321 = cust_KS_2026-07; expected 1360505.0
quietly summarize value if role == "c_KS_2026-07"
assert r(N) == 1
scalar f2321 = r(mean)
display "cust_KS_2026-07 = " %20.6f f2321
* f2322 = mwh_KS_2026-07; expected 1.3642620203527367
scalar f2322 = f2320/f2321
display "mwh_KS_2026-07 = " %20.6f f2322
* f2323 = sales_KS_2026-08; expected 1794373.17
quietly summarize value if role == "s_KS_2026-08"
assert r(N) == 1
scalar f2323 = r(mean)
display "sales_KS_2026-08 = " %20.6f f2323
* f2324 = cust_KS_2026-08; expected 1363110.0
quietly summarize value if role == "c_KS_2026-08"
assert r(N) == 1
scalar f2324 = r(mean)
display "cust_KS_2026-08 = " %20.6f f2324
* f2325 = mwh_KS_2026-08; expected 1.3163817813676078
scalar f2325 = f2323/f2324
display "mwh_KS_2026-08 = " %20.6f f2325
* f2326 = sales_KS_2026-09; expected 1571313.83
quietly summarize value if role == "s_KS_2026-09"
assert r(N) == 1
scalar f2326 = r(mean)
display "sales_KS_2026-09 = " %20.6f f2326
* f2327 = cust_KS_2026-09; expected 1359510.0
quietly summarize value if role == "c_KS_2026-09"
assert r(N) == 1
scalar f2327 = r(mean)
display "cust_KS_2026-09 = " %20.6f f2327
* f2328 = mwh_KS_2026-09; expected 1.1557942420430891
scalar f2328 = f2326/f2327
display "mwh_KS_2026-09 = " %20.6f f2328
* f2329 = sales_KY_2026-01; expected 2968018.11
quietly summarize value if role == "s_KY_2026-01"
assert r(N) == 1
scalar f2329 = r(mean)
display "sales_KY_2026-01 = " %20.6f f2329
* f2330 = cust_KY_2026-01; expected 2026719.0
quietly summarize value if role == "c_KY_2026-01"
assert r(N) == 1
scalar f2330 = r(mean)
display "cust_KY_2026-01 = " %20.6f f2330
* f2331 = mwh_KY_2026-01; expected 1.4644448046325118
scalar f2331 = f2329/f2330
display "mwh_KY_2026-01 = " %20.6f f2331
* f2332 = sales_KY_2026-02; expected 2733643.42
quietly summarize value if role == "s_KY_2026-02"
assert r(N) == 1
scalar f2332 = r(mean)
display "sales_KY_2026-02 = " %20.6f f2332
* f2333 = cust_KY_2026-02; expected 2026755.0
quietly summarize value if role == "c_KY_2026-02"
assert r(N) == 1
scalar f2333 = r(mean)
display "cust_KY_2026-02 = " %20.6f f2333
* f2334 = mwh_KY_2026-02; expected 1.3487784265981828
scalar f2334 = f2332/f2333
display "mwh_KY_2026-02 = " %20.6f f2334
* f2335 = sales_KY_2026-03; expected 1904232.19
quietly summarize value if role == "s_KY_2026-03"
assert r(N) == 1
scalar f2335 = r(mean)
display "sales_KY_2026-03 = " %20.6f f2335
* f2336 = cust_KY_2026-03; expected 2026595.0
quietly summarize value if role == "c_KY_2026-03"
assert r(N) == 1
scalar f2336 = r(mean)
display "cust_KY_2026-03 = " %20.6f f2336
* f2337 = mwh_KY_2026-03; expected 0.9396214783910944
scalar f2337 = f2335/f2336
display "mwh_KY_2026-03 = " %20.6f f2337
* f2338 = sales_KY_2026-04; expected 1644880.98
quietly summarize value if role == "s_KY_2026-04"
assert r(N) == 1
scalar f2338 = r(mean)
display "sales_KY_2026-04 = " %20.6f f2338
* f2339 = cust_KY_2026-04; expected 2027681.0
quietly summarize value if role == "c_KY_2026-04"
assert r(N) == 1
scalar f2339 = r(mean)
display "cust_KY_2026-04 = " %20.6f f2339
* f2340 = mwh_KY_2026-04; expected 0.8112128978867977
scalar f2340 = f2338/f2339
display "mwh_KY_2026-04 = " %20.6f f2340
* f2341 = sales_KY_2026-05; expected 1733106.91
quietly summarize value if role == "s_KY_2026-05"
assert r(N) == 1
scalar f2341 = r(mean)
display "sales_KY_2026-05 = " %20.6f f2341
* f2342 = cust_KY_2026-05; expected 2029420.0
quietly summarize value if role == "c_KY_2026-05"
assert r(N) == 1
scalar f2342 = r(mean)
display "cust_KY_2026-05 = " %20.6f f2342
* f2343 = mwh_KY_2026-05; expected 0.8539912438036483
scalar f2343 = f2341/f2342
display "mwh_KY_2026-05 = " %20.6f f2343
* f2344 = sales_KY_2026-06; expected 2280425.59
quietly summarize value if role == "s_KY_2026-06"
assert r(N) == 1
scalar f2344 = r(mean)
display "sales_KY_2026-06 = " %20.6f f2344
* f2345 = cust_KY_2026-06; expected 2029866.0
quietly summarize value if role == "c_KY_2026-06"
assert r(N) == 1
scalar f2345 = r(mean)
display "cust_KY_2026-06 = " %20.6f f2345
* f2346 = mwh_KY_2026-06; expected 1.1234365174844052
scalar f2346 = f2344/f2345
display "mwh_KY_2026-06 = " %20.6f f2346
* f2347 = sales_KY_2026-07; expected 2832842.99
quietly summarize value if role == "s_KY_2026-07"
assert r(N) == 1
scalar f2347 = r(mean)
display "sales_KY_2026-07 = " %20.6f f2347
* f2348 = cust_KY_2026-07; expected 2031476.0
quietly summarize value if role == "c_KY_2026-07"
assert r(N) == 1
scalar f2348 = r(mean)
display "cust_KY_2026-07 = " %20.6f f2348
* f2349 = mwh_KY_2026-07; expected 1.394475243615972
scalar f2349 = f2347/f2348
display "mwh_KY_2026-07 = " %20.6f f2349
* f2350 = sales_KY_2026-08; expected 2771884.82
quietly summarize value if role == "s_KY_2026-08"
assert r(N) == 1
scalar f2350 = r(mean)
display "sales_KY_2026-08 = " %20.6f f2350
* f2351 = cust_KY_2026-08; expected 2032293.0
quietly summarize value if role == "c_KY_2026-08"
assert r(N) == 1
scalar f2351 = r(mean)
display "cust_KY_2026-08 = " %20.6f f2351
* f2352 = mwh_KY_2026-08; expected 1.3639198776948007
scalar f2352 = f2350/f2351
display "mwh_KY_2026-08 = " %20.6f f2352
* f2353 = sales_KY_2026-09; expected 2570220.74
quietly summarize value if role == "s_KY_2026-09"
assert r(N) == 1
scalar f2353 = r(mean)
display "sales_KY_2026-09 = " %20.6f f2353
* f2354 = cust_KY_2026-09; expected 2036045.0
quietly summarize value if role == "c_KY_2026-09"
assert r(N) == 1
scalar f2354 = r(mean)
display "cust_KY_2026-09 = " %20.6f f2354
* f2355 = mwh_KY_2026-09; expected 1.262359495983635
scalar f2355 = f2353/f2354
display "mwh_KY_2026-09 = " %20.6f f2355
* f2356 = sales_LA_2026-01; expected 2634579.93
quietly summarize value if role == "s_LA_2026-01"
assert r(N) == 1
scalar f2356 = r(mean)
display "sales_LA_2026-01 = " %20.6f f2356
* f2357 = cust_LA_2026-01; expected 2166622.0
quietly summarize value if role == "c_LA_2026-01"
assert r(N) == 1
scalar f2357 = r(mean)
display "cust_LA_2026-01 = " %20.6f f2357
* f2358 = mwh_LA_2026-01; expected 1.2159850356915052
scalar f2358 = f2356/f2357
display "mwh_LA_2026-01 = " %20.6f f2358
* f2359 = sales_LA_2026-02; expected 2512679.22
quietly summarize value if role == "s_LA_2026-02"
assert r(N) == 1
scalar f2359 = r(mean)
display "sales_LA_2026-02 = " %20.6f f2359
* f2360 = cust_LA_2026-02; expected 2159451.0
quietly summarize value if role == "c_LA_2026-02"
assert r(N) == 1
scalar f2360 = r(mean)
display "cust_LA_2026-02 = " %20.6f f2360
* f2361 = mwh_LA_2026-02; expected 1.1635731581777036
scalar f2361 = f2359/f2360
display "mwh_LA_2026-02 = " %20.6f f2361
* f2362 = sales_LA_2026-03; expected 1949550.54
quietly summarize value if role == "s_LA_2026-03"
assert r(N) == 1
scalar f2362 = r(mean)
display "sales_LA_2026-03 = " %20.6f f2362
* f2363 = cust_LA_2026-03; expected 2187505.0
quietly summarize value if role == "c_LA_2026-03"
assert r(N) == 1
scalar f2363 = r(mean)
display "cust_LA_2026-03 = " %20.6f f2363
* f2364 = mwh_LA_2026-03; expected 0.8912210669232756
scalar f2364 = f2362/f2363
display "mwh_LA_2026-03 = " %20.6f f2364
* f2365 = sales_LA_2026-04; expected 1945216.69
quietly summarize value if role == "s_LA_2026-04"
assert r(N) == 1
scalar f2365 = r(mean)
display "sales_LA_2026-04 = " %20.6f f2365
* f2366 = cust_LA_2026-04; expected 2174150.0
quietly summarize value if role == "c_LA_2026-04"
assert r(N) == 1
scalar f2366 = r(mean)
display "cust_LA_2026-04 = " %20.6f f2366
* f2367 = mwh_LA_2026-04; expected 0.8947021548651197
scalar f2367 = f2365/f2366
display "mwh_LA_2026-04 = " %20.6f f2367
* f2368 = sales_LA_2026-05; expected 2218375.64
quietly summarize value if role == "s_LA_2026-05"
assert r(N) == 1
scalar f2368 = r(mean)
display "sales_LA_2026-05 = " %20.6f f2368
* f2369 = cust_LA_2026-05; expected 2180687.0
quietly summarize value if role == "c_LA_2026-05"
assert r(N) == 1
scalar f2369 = r(mean)
display "cust_LA_2026-05 = " %20.6f f2369
* f2370 = mwh_LA_2026-05; expected 1.0172829204741443
scalar f2370 = f2368/f2369
display "mwh_LA_2026-05 = " %20.6f f2370
* f2371 = sales_LA_2026-06; expected 2977280.53
quietly summarize value if role == "s_LA_2026-06"
assert r(N) == 1
scalar f2371 = r(mean)
display "sales_LA_2026-06 = " %20.6f f2371
* f2372 = cust_LA_2026-06; expected 2180414.0
quietly summarize value if role == "c_LA_2026-06"
assert r(N) == 1
scalar f2372 = r(mean)
display "cust_LA_2026-06 = " %20.6f f2372
* f2373 = mwh_LA_2026-06; expected 1.3654657005504458
scalar f2373 = f2371/f2372
display "mwh_LA_2026-06 = " %20.6f f2373
* f2374 = sales_LA_2026-07; expected 3642773.51
quietly summarize value if role == "s_LA_2026-07"
assert r(N) == 1
scalar f2374 = r(mean)
display "sales_LA_2026-07 = " %20.6f f2374
* f2375 = cust_LA_2026-07; expected 2182469.0
quietly summarize value if role == "c_LA_2026-07"
assert r(N) == 1
scalar f2375 = r(mean)
display "cust_LA_2026-07 = " %20.6f f2375
* f2376 = mwh_LA_2026-07; expected 1.6691066448137406
scalar f2376 = f2374/f2375
display "mwh_LA_2026-07 = " %20.6f f2376
* f2377 = sales_LA_2026-08; expected 3848856.65
quietly summarize value if role == "s_LA_2026-08"
assert r(N) == 1
scalar f2377 = r(mean)
display "sales_LA_2026-08 = " %20.6f f2377
* f2378 = cust_LA_2026-08; expected 2183490.0
quietly summarize value if role == "c_LA_2026-08"
assert r(N) == 1
scalar f2378 = r(mean)
display "cust_LA_2026-08 = " %20.6f f2378
* f2379 = mwh_LA_2026-08; expected 1.762708622434726
scalar f2379 = f2377/f2378
display "mwh_LA_2026-08 = " %20.6f f2379
* f2380 = sales_LA_2026-09; expected 3627024.29
quietly summarize value if role == "s_LA_2026-09"
assert r(N) == 1
scalar f2380 = r(mean)
display "sales_LA_2026-09 = " %20.6f f2380
* f2381 = cust_LA_2026-09; expected 2176421.0
quietly summarize value if role == "c_LA_2026-09"
assert r(N) == 1
scalar f2381 = r(mean)
display "cust_LA_2026-09 = " %20.6f f2381
* f2382 = mwh_LA_2026-09; expected 1.6665085891010976
scalar f2382 = f2380/f2381
display "mwh_LA_2026-09 = " %20.6f f2382
* f2383 = sales_MA_2026-01; expected 2093543.78
quietly summarize value if role == "s_MA_2026-01"
assert r(N) == 1
scalar f2383 = r(mean)
display "sales_MA_2026-01 = " %20.6f f2383
* f2384 = cust_MA_2026-01; expected 2920503.0
quietly summarize value if role == "c_MA_2026-01"
assert r(N) == 1
scalar f2384 = r(mean)
display "cust_MA_2026-01 = " %20.6f f2384
* f2385 = mwh_MA_2026-01; expected 0.7168435642764277
scalar f2385 = f2383/f2384
display "mwh_MA_2026-01 = " %20.6f f2385
* f2386 = sales_MA_2026-02; expected 1988210.16
quietly summarize value if role == "s_MA_2026-02"
assert r(N) == 1
scalar f2386 = r(mean)
display "sales_MA_2026-02 = " %20.6f f2386
* f2387 = cust_MA_2026-02; expected 2819559.0
quietly summarize value if role == "c_MA_2026-02"
assert r(N) == 1
scalar f2387 = r(mean)
display "cust_MA_2026-02 = " %20.6f f2387
* f2388 = mwh_MA_2026-02; expected 0.7051493371835809
scalar f2388 = f2386/f2387
display "mwh_MA_2026-02 = " %20.6f f2388
* f2389 = sales_MA_2026-03; expected 1803657.31
quietly summarize value if role == "s_MA_2026-03"
assert r(N) == 1
scalar f2389 = r(mean)
display "sales_MA_2026-03 = " %20.6f f2389
* f2390 = cust_MA_2026-03; expected 3034439.0
quietly summarize value if role == "c_MA_2026-03"
assert r(N) == 1
scalar f2390 = r(mean)
display "cust_MA_2026-03 = " %20.6f f2390
* f2391 = mwh_MA_2026-03; expected 0.5943956395234836
scalar f2391 = f2389/f2390
display "mwh_MA_2026-03 = " %20.6f f2391
* f2392 = sales_MA_2026-04; expected 1426427.66
quietly summarize value if role == "s_MA_2026-04"
assert r(N) == 1
scalar f2392 = r(mean)
display "sales_MA_2026-04 = " %20.6f f2392
* f2393 = cust_MA_2026-04; expected 2908024.0
quietly summarize value if role == "c_MA_2026-04"
assert r(N) == 1
scalar f2393 = r(mean)
display "cust_MA_2026-04 = " %20.6f f2393
* f2394 = mwh_MA_2026-04; expected 0.49051440428277066
scalar f2394 = f2392/f2393
display "mwh_MA_2026-04 = " %20.6f f2394
* f2395 = sales_MA_2026-05; expected 1358940.53
quietly summarize value if role == "s_MA_2026-05"
assert r(N) == 1
scalar f2395 = r(mean)
display "sales_MA_2026-05 = " %20.6f f2395
* f2396 = cust_MA_2026-05; expected 2867016.0
quietly summarize value if role == "c_MA_2026-05"
assert r(N) == 1
scalar f2396 = r(mean)
display "cust_MA_2026-05 = " %20.6f f2396
* f2397 = mwh_MA_2026-05; expected 0.4739912612974605
scalar f2397 = f2395/f2396
display "mwh_MA_2026-05 = " %20.6f f2397
* f2398 = sales_MA_2026-06; expected 1731091.43
quietly summarize value if role == "s_MA_2026-06"
assert r(N) == 1
scalar f2398 = r(mean)
display "sales_MA_2026-06 = " %20.6f f2398
* f2399 = cust_MA_2026-06; expected 3005341.0
quietly summarize value if role == "c_MA_2026-06"
assert r(N) == 1
scalar f2399 = r(mean)
display "cust_MA_2026-06 = " %20.6f f2399
* f2400 = mwh_MA_2026-06; expected 0.5760049957725263
scalar f2400 = f2398/f2399
display "mwh_MA_2026-06 = " %20.6f f2400
* f2401 = sales_MA_2026-07; expected 2259440.72
quietly summarize value if role == "s_MA_2026-07"
assert r(N) == 1
scalar f2401 = r(mean)
display "sales_MA_2026-07 = " %20.6f f2401
* f2402 = cust_MA_2026-07; expected 3063535.0
quietly summarize value if role == "c_MA_2026-07"
assert r(N) == 1
scalar f2402 = r(mean)
display "cust_MA_2026-07 = " %20.6f f2402
* f2403 = mwh_MA_2026-07; expected 0.7375273075058716
scalar f2403 = f2401/f2402
display "mwh_MA_2026-07 = " %20.6f f2403
* f2404 = sales_MA_2026-08; expected 2260204.63
quietly summarize value if role == "s_MA_2026-08"
assert r(N) == 1
scalar f2404 = r(mean)
display "sales_MA_2026-08 = " %20.6f f2404
* f2405 = cust_MA_2026-08; expected 2921850.0
quietly summarize value if role == "c_MA_2026-08"
assert r(N) == 1
scalar f2405 = r(mean)
display "cust_MA_2026-08 = " %20.6f f2405
* f2406 = mwh_MA_2026-08; expected 0.7735525882574396
scalar f2406 = f2404/f2405
display "mwh_MA_2026-08 = " %20.6f f2406
* f2407 = sales_MA_2026-09; expected 1815839.06
quietly summarize value if role == "s_MA_2026-09"
assert r(N) == 1
scalar f2407 = r(mean)
display "sales_MA_2026-09 = " %20.6f f2407
* f2408 = cust_MA_2026-09; expected 2914008.0
quietly summarize value if role == "c_MA_2026-09"
assert r(N) == 1
scalar f2408 = r(mean)
display "cust_MA_2026-09 = " %20.6f f2408
* f2409 = mwh_MA_2026-09; expected 0.6231414121031926
scalar f2409 = f2407/f2408
display "mwh_MA_2026-09 = " %20.6f f2409
* f2410 = sales_MD_2026-01; expected 3259488.63
quietly summarize value if role == "s_MD_2026-01"
assert r(N) == 1
scalar f2410 = r(mean)
display "sales_MD_2026-01 = " %20.6f f2410
* f2411 = cust_MD_2026-01; expected 2475164.0
quietly summarize value if role == "c_MD_2026-01"
assert r(N) == 1
scalar f2411 = r(mean)
display "cust_MD_2026-01 = " %20.6f f2411
* f2412 = mwh_MD_2026-01; expected 1.3168778432459425
scalar f2412 = f2410/f2411
display "mwh_MD_2026-01 = " %20.6f f2412
* f2413 = sales_MD_2026-02; expected 2895962.25
quietly summarize value if role == "s_MD_2026-02"
assert r(N) == 1
scalar f2413 = r(mean)
display "sales_MD_2026-02 = " %20.6f f2413
* f2414 = cust_MD_2026-02; expected 2477429.0
quietly summarize value if role == "c_MD_2026-02"
assert r(N) == 1
scalar f2414 = r(mean)
display "cust_MD_2026-02 = " %20.6f f2414
* f2415 = mwh_MD_2026-02; expected 1.1689385447574885
scalar f2415 = f2413/f2414
display "mwh_MD_2026-02 = " %20.6f f2415
* f2416 = sales_MD_2026-03; expected 2156632.31
quietly summarize value if role == "s_MD_2026-03"
assert r(N) == 1
scalar f2416 = r(mean)
display "sales_MD_2026-03 = " %20.6f f2416
* f2417 = cust_MD_2026-03; expected 2479225.0
quietly summarize value if role == "c_MD_2026-03"
assert r(N) == 1
scalar f2417 = r(mean)
display "cust_MD_2026-03 = " %20.6f f2417
* f2418 = mwh_MD_2026-03; expected 0.8698816404319899
scalar f2418 = f2416/f2417
display "mwh_MD_2026-03 = " %20.6f f2418
* f2419 = sales_MD_2026-04; expected 1760637.49
quietly summarize value if role == "s_MD_2026-04"
assert r(N) == 1
scalar f2419 = r(mean)
display "sales_MD_2026-04 = " %20.6f f2419
* f2420 = cust_MD_2026-04; expected 2480709.0
quietly summarize value if role == "c_MD_2026-04"
assert r(N) == 1
scalar f2420 = r(mean)
display "cust_MD_2026-04 = " %20.6f f2420
* f2421 = mwh_MD_2026-04; expected 0.7097315686765356
scalar f2421 = f2419/f2420
display "mwh_MD_2026-04 = " %20.6f f2421
* f2422 = sales_MD_2026-05; expected 1804785.5
quietly summarize value if role == "s_MD_2026-05"
assert r(N) == 1
scalar f2422 = r(mean)
display "sales_MD_2026-05 = " %20.6f f2422
* f2423 = cust_MD_2026-05; expected 2483008.0
quietly summarize value if role == "c_MD_2026-05"
assert r(N) == 1
scalar f2423 = r(mean)
display "cust_MD_2026-05 = " %20.6f f2423
* f2424 = mwh_MD_2026-05; expected 0.7268544845606619
scalar f2424 = f2422/f2423
display "mwh_MD_2026-05 = " %20.6f f2424
* f2425 = sales_MD_2026-06; expected 2289303.62
quietly summarize value if role == "s_MD_2026-06"
assert r(N) == 1
scalar f2425 = r(mean)
display "sales_MD_2026-06 = " %20.6f f2425
* f2426 = cust_MD_2026-06; expected 2485146.0
quietly summarize value if role == "c_MD_2026-06"
assert r(N) == 1
scalar f2426 = r(mean)
display "cust_MD_2026-06 = " %20.6f f2426
* f2427 = mwh_MD_2026-06; expected 0.9211948191373868
scalar f2427 = f2425/f2426
display "mwh_MD_2026-06 = " %20.6f f2427
* f2428 = sales_MD_2026-07; expected 2944011.31
quietly summarize value if role == "s_MD_2026-07"
assert r(N) == 1
scalar f2428 = r(mean)
display "sales_MD_2026-07 = " %20.6f f2428
* f2429 = cust_MD_2026-07; expected 2487329.0
quietly summarize value if role == "c_MD_2026-07"
assert r(N) == 1
scalar f2429 = r(mean)
display "cust_MD_2026-07 = " %20.6f f2429
* f2430 = mwh_MD_2026-07; expected 1.183603499979295
scalar f2430 = f2428/f2429
display "mwh_MD_2026-07 = " %20.6f f2430
* f2431 = sales_MD_2026-08; expected 2713785.68
quietly summarize value if role == "s_MD_2026-08"
assert r(N) == 1
scalar f2431 = r(mean)
display "sales_MD_2026-08 = " %20.6f f2431
* f2432 = cust_MD_2026-08; expected 2487119.0
quietly summarize value if role == "c_MD_2026-08"
assert r(N) == 1
scalar f2432 = r(mean)
display "cust_MD_2026-08 = " %20.6f f2432
* f2433 = mwh_MD_2026-08; expected 1.0911362423752142
scalar f2433 = f2431/f2432
display "mwh_MD_2026-08 = " %20.6f f2433
* f2434 = sales_MD_2026-09; expected 2182069.58
quietly summarize value if role == "s_MD_2026-09"
assert r(N) == 1
scalar f2434 = r(mean)
display "sales_MD_2026-09 = " %20.6f f2434
* f2435 = cust_MD_2026-09; expected 2482510.0
quietly summarize value if role == "c_MD_2026-09"
assert r(N) == 1
scalar f2435 = r(mean)
display "cust_MD_2026-09 = " %20.6f f2435
* f2436 = mwh_MD_2026-09; expected 0.878977156184668
scalar f2436 = f2434/f2435
display "mwh_MD_2026-09 = " %20.6f f2436
* f2437 = sales_ME_2026-01; expected 447588.13
quietly summarize value if role == "s_ME_2026-01"
assert r(N) == 1
scalar f2437 = r(mean)
display "sales_ME_2026-01 = " %20.6f f2437
* f2438 = cust_ME_2026-01; expected 758680.0
quietly summarize value if role == "c_ME_2026-01"
assert r(N) == 1
scalar f2438 = r(mean)
display "cust_ME_2026-01 = " %20.6f f2438
* f2439 = mwh_ME_2026-01; expected 0.5899564111351294
scalar f2439 = f2437/f2438
display "mwh_ME_2026-01 = " %20.6f f2439
* f2440 = sales_ME_2026-02; expected 466766.84
quietly summarize value if role == "s_ME_2026-02"
assert r(N) == 1
scalar f2440 = r(mean)
display "sales_ME_2026-02 = " %20.6f f2440
* f2441 = cust_ME_2026-02; expected 735438.0
quietly summarize value if role == "c_ME_2026-02"
assert r(N) == 1
scalar f2441 = r(mean)
display "cust_ME_2026-02 = " %20.6f f2441
* f2442 = mwh_ME_2026-02; expected 0.6346787084703266
scalar f2442 = f2440/f2441
display "mwh_ME_2026-02 = " %20.6f f2442
* f2443 = sales_ME_2026-03; expected 509116.11
quietly summarize value if role == "s_ME_2026-03"
assert r(N) == 1
scalar f2443 = r(mean)
display "sales_ME_2026-03 = " %20.6f f2443
* f2444 = cust_ME_2026-03; expected 761192.0
quietly summarize value if role == "c_ME_2026-03"
assert r(N) == 1
scalar f2444 = r(mean)
display "cust_ME_2026-03 = " %20.6f f2444
* f2445 = mwh_ME_2026-03; expected 0.6688405947513899
scalar f2445 = f2443/f2444
display "mwh_ME_2026-03 = " %20.6f f2445
* f2446 = sales_ME_2026-04; expected 431848.84
quietly summarize value if role == "s_ME_2026-04"
assert r(N) == 1
scalar f2446 = r(mean)
display "sales_ME_2026-04 = " %20.6f f2446
* f2447 = cust_ME_2026-04; expected 758061.0
quietly summarize value if role == "c_ME_2026-04"
assert r(N) == 1
scalar f2447 = r(mean)
display "cust_ME_2026-04 = " %20.6f f2447
* f2448 = mwh_ME_2026-04; expected 0.569675580197372
scalar f2448 = f2446/f2447
display "mwh_ME_2026-04 = " %20.6f f2448
* f2449 = sales_ME_2026-05; expected 372572.54
quietly summarize value if role == "s_ME_2026-05"
assert r(N) == 1
scalar f2449 = r(mean)
display "sales_ME_2026-05 = " %20.6f f2449
* f2450 = cust_ME_2026-05; expected 739364.0
quietly summarize value if role == "c_ME_2026-05"
assert r(N) == 1
scalar f2450 = r(mean)
display "cust_ME_2026-05 = " %20.6f f2450
* f2451 = mwh_ME_2026-05; expected 0.503909495187756
scalar f2451 = f2449/f2450
display "mwh_ME_2026-05 = " %20.6f f2451
* f2452 = sales_ME_2026-06; expected 339391.96
quietly summarize value if role == "s_ME_2026-06"
assert r(N) == 1
scalar f2452 = r(mean)
display "sales_ME_2026-06 = " %20.6f f2452
* f2453 = cust_ME_2026-06; expected 764115.0
quietly summarize value if role == "c_ME_2026-06"
assert r(N) == 1
scalar f2453 = r(mean)
display "cust_ME_2026-06 = " %20.6f f2453
* f2454 = mwh_ME_2026-06; expected 0.4441634570712524
scalar f2454 = f2452/f2453
display "mwh_ME_2026-06 = " %20.6f f2454
* f2455 = sales_ME_2026-07; expected 336146.02
quietly summarize value if role == "s_ME_2026-07"
assert r(N) == 1
scalar f2455 = r(mean)
display "sales_ME_2026-07 = " %20.6f f2455
* f2456 = cust_ME_2026-07; expected 762934.0
quietly summarize value if role == "c_ME_2026-07"
assert r(N) == 1
scalar f2456 = r(mean)
display "cust_ME_2026-07 = " %20.6f f2456
* f2457 = mwh_ME_2026-07; expected 0.44059646050641343
scalar f2457 = f2455/f2456
display "mwh_ME_2026-07 = " %20.6f f2457
* f2458 = sales_ME_2026-08; expected 373537.82
quietly summarize value if role == "s_ME_2026-08"
assert r(N) == 1
scalar f2458 = r(mean)
display "sales_ME_2026-08 = " %20.6f f2458
* f2459 = cust_ME_2026-08; expected 763389.0
quietly summarize value if role == "c_ME_2026-08"
assert r(N) == 1
scalar f2459 = r(mean)
display "cust_ME_2026-08 = " %20.6f f2459
* f2460 = mwh_ME_2026-08; expected 0.4893151722123321
scalar f2460 = f2458/f2459
display "mwh_ME_2026-08 = " %20.6f f2460
* f2461 = sales_ME_2026-09; expected 347234.74
quietly summarize value if role == "s_ME_2026-09"
assert r(N) == 1
scalar f2461 = r(mean)
display "sales_ME_2026-09 = " %20.6f f2461
* f2462 = cust_ME_2026-09; expected 761490.0
quietly summarize value if role == "c_ME_2026-09"
assert r(N) == 1
scalar f2462 = r(mean)
display "cust_ME_2026-09 = " %20.6f f2462
* f2463 = mwh_ME_2026-09; expected 0.45599382789005766
scalar f2463 = f2461/f2462
display "mwh_ME_2026-09 = " %20.6f f2463
* f2464 = sales_MI_2026-01; expected 3263718.47
quietly summarize value if role == "s_MI_2026-01"
assert r(N) == 1
scalar f2464 = r(mean)
display "sales_MI_2026-01 = " %20.6f f2464
* f2465 = cust_MI_2026-01; expected 4557178.0
quietly summarize value if role == "c_MI_2026-01"
assert r(N) == 1
scalar f2465 = r(mean)
display "cust_MI_2026-01 = " %20.6f f2465
* f2466 = mwh_MI_2026-01; expected 0.7161709439482066
scalar f2466 = f2464/f2465
display "mwh_MI_2026-01 = " %20.6f f2466
* f2467 = sales_MI_2026-02; expected 2734111.85
quietly summarize value if role == "s_MI_2026-02"
assert r(N) == 1
scalar f2467 = r(mean)
display "sales_MI_2026-02 = " %20.6f f2467
* f2468 = cust_MI_2026-02; expected 4558276.0
quietly summarize value if role == "c_MI_2026-02"
assert r(N) == 1
scalar f2468 = r(mean)
display "cust_MI_2026-02 = " %20.6f f2468
* f2469 = mwh_MI_2026-02; expected 0.5998127033115151
scalar f2469 = f2467/f2468
display "mwh_MI_2026-02 = " %20.6f f2469
* f2470 = sales_MI_2026-03; expected 2628079.76
quietly summarize value if role == "s_MI_2026-03"
assert r(N) == 1
scalar f2470 = r(mean)
display "sales_MI_2026-03 = " %20.6f f2470
* f2471 = cust_MI_2026-03; expected 4558588.0
quietly summarize value if role == "c_MI_2026-03"
assert r(N) == 1
scalar f2471 = r(mean)
display "cust_MI_2026-03 = " %20.6f f2471
* f2472 = mwh_MI_2026-03; expected 0.5765117970740062
scalar f2472 = f2470/f2471
display "mwh_MI_2026-03 = " %20.6f f2472
* f2473 = sales_MI_2026-04; expected 2308298.25
quietly summarize value if role == "s_MI_2026-04"
assert r(N) == 1
scalar f2473 = r(mean)
display "sales_MI_2026-04 = " %20.6f f2473
* f2474 = cust_MI_2026-04; expected 4557351.0
quietly summarize value if role == "c_MI_2026-04"
assert r(N) == 1
scalar f2474 = r(mean)
display "cust_MI_2026-04 = " %20.6f f2474
* f2475 = mwh_MI_2026-04; expected 0.50649999308809
scalar f2475 = f2473/f2474
display "mwh_MI_2026-04 = " %20.6f f2475
* f2476 = sales_MI_2026-05; expected 2387875.8
quietly summarize value if role == "s_MI_2026-05"
assert r(N) == 1
scalar f2476 = r(mean)
display "sales_MI_2026-05 = " %20.6f f2476
* f2477 = cust_MI_2026-05; expected 4557023.0
quietly summarize value if role == "c_MI_2026-05"
assert r(N) == 1
scalar f2477 = r(mean)
display "cust_MI_2026-05 = " %20.6f f2477
* f2478 = mwh_MI_2026-05; expected 0.5239990669347071
scalar f2478 = f2476/f2477
display "mwh_MI_2026-05 = " %20.6f f2478
* f2479 = sales_MI_2026-06; expected 2985945.05
quietly summarize value if role == "s_MI_2026-06"
assert r(N) == 1
scalar f2479 = r(mean)
display "sales_MI_2026-06 = " %20.6f f2479
* f2480 = cust_MI_2026-06; expected 4553905.0
quietly summarize value if role == "c_MI_2026-06"
assert r(N) == 1
scalar f2480 = r(mean)
display "cust_MI_2026-06 = " %20.6f f2480
* f2481 = mwh_MI_2026-06; expected 0.6556889197293312
scalar f2481 = f2479/f2480
display "mwh_MI_2026-06 = " %20.6f f2481
* f2482 = sales_MI_2026-07; expected 4169246.19
quietly summarize value if role == "s_MI_2026-07"
assert r(N) == 1
scalar f2482 = r(mean)
display "sales_MI_2026-07 = " %20.6f f2482
* f2483 = cust_MI_2026-07; expected 4562876.0
quietly summarize value if role == "c_MI_2026-07"
assert r(N) == 1
scalar f2483 = r(mean)
display "cust_MI_2026-07 = " %20.6f f2483
* f2484 = mwh_MI_2026-07; expected 0.9137320825724827
scalar f2484 = f2482/f2483
display "mwh_MI_2026-07 = " %20.6f f2484
* f2485 = sales_MI_2026-08; expected 3418636.07
quietly summarize value if role == "s_MI_2026-08"
assert r(N) == 1
scalar f2485 = r(mean)
display "sales_MI_2026-08 = " %20.6f f2485
* f2486 = cust_MI_2026-08; expected 4559955.0
quietly summarize value if role == "c_MI_2026-08"
assert r(N) == 1
scalar f2486 = r(mean)
display "cust_MI_2026-08 = " %20.6f f2486
* f2487 = mwh_MI_2026-08; expected 0.7497082909809417
scalar f2487 = f2485/f2486
display "mwh_MI_2026-08 = " %20.6f f2487
* f2488 = sales_MI_2026-09; expected 2672912.77
quietly summarize value if role == "s_MI_2026-09"
assert r(N) == 1
scalar f2488 = r(mean)
display "sales_MI_2026-09 = " %20.6f f2488
* f2489 = cust_MI_2026-09; expected 4565215.0
quietly summarize value if role == "c_MI_2026-09"
assert r(N) == 1
scalar f2489 = r(mean)
display "cust_MI_2026-09 = " %20.6f f2489
* f2490 = mwh_MI_2026-09; expected 0.5854954848785873
scalar f2490 = f2488/f2489
display "mwh_MI_2026-09 = " %20.6f f2490
* f2491 = sales_MN_2026-01; expected 2342305.63
quietly summarize value if role == "s_MN_2026-01"
assert r(N) == 1
scalar f2491 = r(mean)
display "sales_MN_2026-01 = " %20.6f f2491
* f2492 = cust_MN_2026-01; expected 2629302.0
quietly summarize value if role == "c_MN_2026-01"
assert r(N) == 1
scalar f2492 = r(mean)
display "cust_MN_2026-01 = " %20.6f f2492
* f2493 = mwh_MN_2026-01; expected 0.8908469358027339
scalar f2493 = f2491/f2492
display "mwh_MN_2026-01 = " %20.6f f2493
* f2494 = sales_MN_2026-02; expected 1983031.08
quietly summarize value if role == "s_MN_2026-02"
assert r(N) == 1
scalar f2494 = r(mean)
display "sales_MN_2026-02 = " %20.6f f2494
* f2495 = cust_MN_2026-02; expected 2631929.0
quietly summarize value if role == "c_MN_2026-02"
assert r(N) == 1
scalar f2495 = r(mean)
display "cust_MN_2026-02 = " %20.6f f2495
* f2496 = mwh_MN_2026-02; expected 0.7534515862699944
scalar f2496 = f2494/f2495
display "mwh_MN_2026-02 = " %20.6f f2496
* f2497 = sales_MN_2026-03; expected 1899924.59
quietly summarize value if role == "s_MN_2026-03"
assert r(N) == 1
scalar f2497 = r(mean)
display "sales_MN_2026-03 = " %20.6f f2497
* f2498 = cust_MN_2026-03; expected 2635372.0
quietly summarize value if role == "c_MN_2026-03"
assert r(N) == 1
scalar f2498 = r(mean)
display "cust_MN_2026-03 = " %20.6f f2498
* f2499 = mwh_MN_2026-03; expected 0.7209322213334588
scalar f2499 = f2497/f2498
display "mwh_MN_2026-03 = " %20.6f f2499
* f2500 = sales_MN_2026-04; expected 1659025.64
quietly summarize value if role == "s_MN_2026-04"
assert r(N) == 1
scalar f2500 = r(mean)
display "sales_MN_2026-04 = " %20.6f f2500
* f2501 = cust_MN_2026-04; expected 2635845.0
quietly summarize value if role == "c_MN_2026-04"
assert r(N) == 1
scalar f2501 = r(mean)
display "cust_MN_2026-04 = " %20.6f f2501
* f2502 = mwh_MN_2026-04; expected 0.6294094076093245
scalar f2502 = f2500/f2501
display "mwh_MN_2026-04 = " %20.6f f2502
* f2503 = sales_MN_2026-05; expected 1651094.29
quietly summarize value if role == "s_MN_2026-05"
assert r(N) == 1
scalar f2503 = r(mean)
display "sales_MN_2026-05 = " %20.6f f2503
* f2504 = cust_MN_2026-05; expected 2637062.0
quietly summarize value if role == "c_MN_2026-05"
assert r(N) == 1
scalar f2504 = r(mean)
display "cust_MN_2026-05 = " %20.6f f2504
* f2505 = mwh_MN_2026-05; expected 0.6261112897611054
scalar f2505 = f2503/f2504
display "mwh_MN_2026-05 = " %20.6f f2505
* f2506 = sales_MN_2026-06; expected 1877605.01
quietly summarize value if role == "s_MN_2026-06"
assert r(N) == 1
scalar f2506 = r(mean)
display "sales_MN_2026-06 = " %20.6f f2506
* f2507 = cust_MN_2026-06; expected 2642455.0
quietly summarize value if role == "c_MN_2026-06"
assert r(N) == 1
scalar f2507 = r(mean)
display "cust_MN_2026-06 = " %20.6f f2507
* f2508 = mwh_MN_2026-06; expected 0.7105532582390239
scalar f2508 = f2506/f2507
display "mwh_MN_2026-06 = " %20.6f f2508
* f2509 = sales_MN_2026-07; expected 2568650.63
quietly summarize value if role == "s_MN_2026-07"
assert r(N) == 1
scalar f2509 = r(mean)
display "sales_MN_2026-07 = " %20.6f f2509
* f2510 = cust_MN_2026-07; expected 2644987.0
quietly summarize value if role == "c_MN_2026-07"
assert r(N) == 1
scalar f2510 = r(mean)
display "cust_MN_2026-07 = " %20.6f f2510
* f2511 = mwh_MN_2026-07; expected 0.9711392267712469
scalar f2511 = f2509/f2510
display "mwh_MN_2026-07 = " %20.6f f2511
* f2512 = sales_MN_2026-08; expected 2235273.12
quietly summarize value if role == "s_MN_2026-08"
assert r(N) == 1
scalar f2512 = r(mean)
display "sales_MN_2026-08 = " %20.6f f2512
* f2513 = cust_MN_2026-08; expected 2647049.0
quietly summarize value if role == "c_MN_2026-08"
assert r(N) == 1
scalar f2513 = r(mean)
display "cust_MN_2026-08 = " %20.6f f2513
* f2514 = mwh_MN_2026-08; expected 0.8444396458093523
scalar f2514 = f2512/f2513
display "mwh_MN_2026-08 = " %20.6f f2514
* f2515 = sales_MN_2026-09; expected 1824872.32
quietly summarize value if role == "s_MN_2026-09"
assert r(N) == 1
scalar f2515 = r(mean)
display "sales_MN_2026-09 = " %20.6f f2515
* f2516 = cust_MN_2026-09; expected 2645647.0
quietly summarize value if role == "c_MN_2026-09"
assert r(N) == 1
scalar f2516 = r(mean)
display "cust_MN_2026-09 = " %20.6f f2516
* f2517 = mwh_MN_2026-09; expected 0.6897640992921581
scalar f2517 = f2515/f2516
display "mwh_MN_2026-09 = " %20.6f f2517
* f2518 = sales_MO_2026-01; expected 3910970.13
quietly summarize value if role == "s_MO_2026-01"
assert r(N) == 1
scalar f2518 = r(mean)
display "sales_MO_2026-01 = " %20.6f f2518
* f2519 = cust_MO_2026-01; expected 2908140.0
quietly summarize value if role == "c_MO_2026-01"
assert r(N) == 1
scalar f2519 = r(mean)
display "cust_MO_2026-01 = " %20.6f f2519
* f2520 = mwh_MO_2026-01; expected 1.3448355753161814
scalar f2520 = f2518/f2519
display "mwh_MO_2026-01 = " %20.6f f2520
* f2521 = sales_MO_2026-02; expected 3187811.93
quietly summarize value if role == "s_MO_2026-02"
assert r(N) == 1
scalar f2521 = r(mean)
display "sales_MO_2026-02 = " %20.6f f2521
* f2522 = cust_MO_2026-02; expected 2906840.0
quietly summarize value if role == "c_MO_2026-02"
assert r(N) == 1
scalar f2522 = r(mean)
display "cust_MO_2026-02 = " %20.6f f2522
* f2523 = mwh_MO_2026-02; expected 1.0966588907542212
scalar f2523 = f2521/f2522
display "mwh_MO_2026-02 = " %20.6f f2523
* f2524 = sales_MO_2026-03; expected 2580544.93
quietly summarize value if role == "s_MO_2026-03"
assert r(N) == 1
scalar f2524 = r(mean)
display "sales_MO_2026-03 = " %20.6f f2524
* f2525 = cust_MO_2026-03; expected 2900173.0
quietly summarize value if role == "c_MO_2026-03"
assert r(N) == 1
scalar f2525 = r(mean)
display "cust_MO_2026-03 = " %20.6f f2525
* f2526 = mwh_MO_2026-03; expected 0.8897899987345583
scalar f2526 = f2524/f2525
display "mwh_MO_2026-03 = " %20.6f f2526
* f2527 = sales_MO_2026-04; expected 2165461.24
quietly summarize value if role == "s_MO_2026-04"
assert r(N) == 1
scalar f2527 = r(mean)
display "sales_MO_2026-04 = " %20.6f f2527
* f2528 = cust_MO_2026-04; expected 2902230.0
quietly summarize value if role == "c_MO_2026-04"
assert r(N) == 1
scalar f2528 = r(mean)
display "cust_MO_2026-04 = " %20.6f f2528
* f2529 = mwh_MO_2026-04; expected 0.7461370187752178
scalar f2529 = f2527/f2528
display "mwh_MO_2026-04 = " %20.6f f2529
* f2530 = sales_MO_2026-05; expected 2373425.91
quietly summarize value if role == "s_MO_2026-05"
assert r(N) == 1
scalar f2530 = r(mean)
display "sales_MO_2026-05 = " %20.6f f2530
* f2531 = cust_MO_2026-05; expected 2914498.0
quietly summarize value if role == "c_MO_2026-05"
assert r(N) == 1
scalar f2531 = r(mean)
display "cust_MO_2026-05 = " %20.6f f2531
* f2532 = mwh_MO_2026-05; expected 0.8143515315502018
scalar f2532 = f2530/f2531
display "mwh_MO_2026-05 = " %20.6f f2532
* f2533 = sales_MO_2026-06; expected 3224706.89
quietly summarize value if role == "s_MO_2026-06"
assert r(N) == 1
scalar f2533 = r(mean)
display "sales_MO_2026-06 = " %20.6f f2533
* f2534 = cust_MO_2026-06; expected 2911663.0
quietly summarize value if role == "c_MO_2026-06"
assert r(N) == 1
scalar f2534 = r(mean)
display "cust_MO_2026-06 = " %20.6f f2534
* f2535 = mwh_MO_2026-06; expected 1.1075137782085358
scalar f2535 = f2533/f2534
display "mwh_MO_2026-06 = " %20.6f f2535
* f2536 = sales_MO_2026-07; expected 4092996.47
quietly summarize value if role == "s_MO_2026-07"
assert r(N) == 1
scalar f2536 = r(mean)
display "sales_MO_2026-07 = " %20.6f f2536
* f2537 = cust_MO_2026-07; expected 2914018.0
quietly summarize value if role == "c_MO_2026-07"
assert r(N) == 1
scalar f2537 = r(mean)
display "cust_MO_2026-07 = " %20.6f f2537
* f2538 = mwh_MO_2026-07; expected 1.404588602403966
scalar f2538 = f2536/f2537
display "mwh_MO_2026-07 = " %20.6f f2538
* f2539 = sales_MO_2026-08; expected 3932146.55
quietly summarize value if role == "s_MO_2026-08"
assert r(N) == 1
scalar f2539 = r(mean)
display "sales_MO_2026-08 = " %20.6f f2539
* f2540 = cust_MO_2026-08; expected 2918171.0
quietly summarize value if role == "c_MO_2026-08"
assert r(N) == 1
scalar f2540 = r(mean)
display "cust_MO_2026-08 = " %20.6f f2540
* f2541 = mwh_MO_2026-08; expected 1.34746954513632
scalar f2541 = f2539/f2540
display "mwh_MO_2026-08 = " %20.6f f2541
* f2542 = sales_MO_2026-09; expected 3636590.4
quietly summarize value if role == "s_MO_2026-09"
assert r(N) == 1
scalar f2542 = r(mean)
display "sales_MO_2026-09 = " %20.6f f2542
* f2543 = cust_MO_2026-09; expected 2914252.0
quietly summarize value if role == "c_MO_2026-09"
assert r(N) == 1
scalar f2543 = r(mean)
display "cust_MO_2026-09 = " %20.6f f2543
* f2544 = mwh_MO_2026-09; expected 1.2478640831335108
scalar f2544 = f2542/f2543
display "mwh_MO_2026-09 = " %20.6f f2544
* f2545 = sales_MS_2026-01; expected 1713620.68
quietly summarize value if role == "s_MS_2026-01"
assert r(N) == 1
scalar f2545 = r(mean)
display "sales_MS_2026-01 = " %20.6f f2545
* f2546 = cust_MS_2026-01; expected 1351837.0
quietly summarize value if role == "c_MS_2026-01"
assert r(N) == 1
scalar f2546 = r(mean)
display "cust_MS_2026-01 = " %20.6f f2546
* f2547 = mwh_MS_2026-01; expected 1.2676237445786733
scalar f2547 = f2545/f2546
display "mwh_MS_2026-01 = " %20.6f f2547
* f2548 = sales_MS_2026-02; expected 1677563.8
quietly summarize value if role == "s_MS_2026-02"
assert r(N) == 1
scalar f2548 = r(mean)
display "sales_MS_2026-02 = " %20.6f f2548
* f2549 = cust_MS_2026-02; expected 1350722.0
quietly summarize value if role == "c_MS_2026-02"
assert r(N) == 1
scalar f2549 = r(mean)
display "cust_MS_2026-02 = " %20.6f f2549
* f2550 = mwh_MS_2026-02; expected 1.241975624888023
scalar f2550 = f2548/f2549
display "mwh_MS_2026-02 = " %20.6f f2550
* f2551 = sales_MS_2026-03; expected 1188138.62
quietly summarize value if role == "s_MS_2026-03"
assert r(N) == 1
scalar f2551 = r(mean)
display "sales_MS_2026-03 = " %20.6f f2551
* f2552 = cust_MS_2026-03; expected 1359775.0
quietly summarize value if role == "c_MS_2026-03"
assert r(N) == 1
scalar f2552 = r(mean)
display "cust_MS_2026-03 = " %20.6f f2552
* f2553 = mwh_MS_2026-03; expected 0.8737758967476238
scalar f2553 = f2551/f2552
display "mwh_MS_2026-03 = " %20.6f f2553
* f2554 = sales_MS_2026-04; expected 1157684.83
quietly summarize value if role == "s_MS_2026-04"
assert r(N) == 1
scalar f2554 = r(mean)
display "sales_MS_2026-04 = " %20.6f f2554
* f2555 = cust_MS_2026-04; expected 1356384.0
quietly summarize value if role == "c_MS_2026-04"
assert r(N) == 1
scalar f2555 = r(mean)
display "cust_MS_2026-04 = " %20.6f f2555
* f2556 = mwh_MS_2026-04; expected 0.8535081732016893
scalar f2556 = f2554/f2555
display "mwh_MS_2026-04 = " %20.6f f2556
* f2557 = sales_MS_2026-05; expected 1276873.85
quietly summarize value if role == "s_MS_2026-05"
assert r(N) == 1
scalar f2557 = r(mean)
display "sales_MS_2026-05 = " %20.6f f2557
* f2558 = cust_MS_2026-05; expected 1359707.0
quietly summarize value if role == "c_MS_2026-05"
assert r(N) == 1
scalar f2558 = r(mean)
display "cust_MS_2026-05 = " %20.6f f2558
* f2559 = mwh_MS_2026-05; expected 0.939080147414112
scalar f2559 = f2557/f2558
display "mwh_MS_2026-05 = " %20.6f f2559
* f2560 = sales_MS_2026-06; expected 1753496.85
quietly summarize value if role == "s_MS_2026-06"
assert r(N) == 1
scalar f2560 = r(mean)
display "sales_MS_2026-06 = " %20.6f f2560
* f2561 = cust_MS_2026-06; expected 1365443.0
quietly summarize value if role == "c_MS_2026-06"
assert r(N) == 1
scalar f2561 = r(mean)
display "cust_MS_2026-06 = " %20.6f f2561
* f2562 = mwh_MS_2026-06; expected 1.28419630112718
scalar f2562 = f2560/f2561
display "mwh_MS_2026-06 = " %20.6f f2562
* f2563 = sales_MS_2026-07; expected 2137571.7
quietly summarize value if role == "s_MS_2026-07"
assert r(N) == 1
scalar f2563 = r(mean)
display "sales_MS_2026-07 = " %20.6f f2563
* f2564 = cust_MS_2026-07; expected 1362130.0
quietly summarize value if role == "c_MS_2026-07"
assert r(N) == 1
scalar f2564 = r(mean)
display "cust_MS_2026-07 = " %20.6f f2564
* f2565 = mwh_MS_2026-07; expected 1.5692861180650894
scalar f2565 = f2563/f2564
display "mwh_MS_2026-07 = " %20.6f f2565
* f2566 = sales_MS_2026-08; expected 2257818.41
quietly summarize value if role == "s_MS_2026-08"
assert r(N) == 1
scalar f2566 = r(mean)
display "sales_MS_2026-08 = " %20.6f f2566
* f2567 = cust_MS_2026-08; expected 1364303.0
quietly summarize value if role == "c_MS_2026-08"
assert r(N) == 1
scalar f2567 = r(mean)
display "cust_MS_2026-08 = " %20.6f f2567
* f2568 = mwh_MS_2026-08; expected 1.6549244632607274
scalar f2568 = f2566/f2567
display "mwh_MS_2026-08 = " %20.6f f2568
* f2569 = sales_MS_2026-09; expected 2160786.78
quietly summarize value if role == "s_MS_2026-09"
assert r(N) == 1
scalar f2569 = r(mean)
display "sales_MS_2026-09 = " %20.6f f2569
* f2570 = cust_MS_2026-09; expected 1356523.0
quietly summarize value if role == "c_MS_2026-09"
assert r(N) == 1
scalar f2570 = r(mean)
display "cust_MS_2026-09 = " %20.6f f2570
* f2571 = mwh_MS_2026-09; expected 1.5928862098173049
scalar f2571 = f2569/f2570
display "mwh_MS_2026-09 = " %20.6f f2571
* f2572 = sales_MT_2026-01; expected 628050.85
quietly summarize value if role == "s_MT_2026-01"
assert r(N) == 1
scalar f2572 = r(mean)
display "sales_MT_2026-01 = " %20.6f f2572
* f2573 = cust_MT_2026-01; expected 571062.0
quietly summarize value if role == "c_MT_2026-01"
assert r(N) == 1
scalar f2573 = r(mean)
display "cust_MT_2026-01 = " %20.6f f2573
* f2574 = mwh_MT_2026-01; expected 1.0997945056753908
scalar f2574 = f2572/f2573
display "mwh_MT_2026-01 = " %20.6f f2574
* f2575 = sales_MT_2026-02; expected 557023.84
quietly summarize value if role == "s_MT_2026-02"
assert r(N) == 1
scalar f2575 = r(mean)
display "sales_MT_2026-02 = " %20.6f f2575
* f2576 = cust_MT_2026-02; expected 571648.0
quietly summarize value if role == "c_MT_2026-02"
assert r(N) == 1
scalar f2576 = r(mean)
display "cust_MT_2026-02 = " %20.6f f2576
* f2577 = mwh_MT_2026-02; expected 0.9744175436632333
scalar f2577 = f2575/f2576
display "mwh_MT_2026-02 = " %20.6f f2577
* f2578 = sales_MT_2026-03; expected 501405.3
quietly summarize value if role == "s_MT_2026-03"
assert r(N) == 1
scalar f2578 = r(mean)
display "sales_MT_2026-03 = " %20.6f f2578
* f2579 = cust_MT_2026-03; expected 572203.0
quietly summarize value if role == "c_MT_2026-03"
assert r(N) == 1
scalar f2579 = r(mean)
display "cust_MT_2026-03 = " %20.6f f2579
* f2580 = mwh_MT_2026-03; expected 0.8762717077680473
scalar f2580 = f2578/f2579
display "mwh_MT_2026-03 = " %20.6f f2580
* f2581 = sales_MT_2026-04; expected 449058.75
quietly summarize value if role == "s_MT_2026-04"
assert r(N) == 1
scalar f2581 = r(mean)
display "sales_MT_2026-04 = " %20.6f f2581
* f2582 = cust_MT_2026-04; expected 572439.0
quietly summarize value if role == "c_MT_2026-04"
assert r(N) == 1
scalar f2582 = r(mean)
display "cust_MT_2026-04 = " %20.6f f2582
* f2583 = mwh_MT_2026-04; expected 0.7844656810594666
scalar f2583 = f2581/f2582
display "mwh_MT_2026-04 = " %20.6f f2583
* f2584 = sales_MT_2026-05; expected 396692.98
quietly summarize value if role == "s_MT_2026-05"
assert r(N) == 1
scalar f2584 = r(mean)
display "sales_MT_2026-05 = " %20.6f f2584
* f2585 = cust_MT_2026-05; expected 572400.0
quietly summarize value if role == "c_MT_2026-05"
assert r(N) == 1
scalar f2585 = r(mean)
display "cust_MT_2026-05 = " %20.6f f2585
* f2586 = mwh_MT_2026-05; expected 0.6930345562543675
scalar f2586 = f2584/f2585
display "mwh_MT_2026-05 = " %20.6f f2586
* f2587 = sales_MT_2026-06; expected 388084.01
quietly summarize value if role == "s_MT_2026-06"
assert r(N) == 1
scalar f2587 = r(mean)
display "sales_MT_2026-06 = " %20.6f f2587
* f2588 = cust_MT_2026-06; expected 573405.0
quietly summarize value if role == "c_MT_2026-06"
assert r(N) == 1
scalar f2588 = r(mean)
display "cust_MT_2026-06 = " %20.6f f2588
* f2589 = mwh_MT_2026-06; expected 0.6768061143519851
scalar f2589 = f2587/f2588
display "mwh_MT_2026-06 = " %20.6f f2589
* f2590 = sales_MT_2026-07; expected 510485.39
quietly summarize value if role == "s_MT_2026-07"
assert r(N) == 1
scalar f2590 = r(mean)
display "sales_MT_2026-07 = " %20.6f f2590
* f2591 = cust_MT_2026-07; expected 574002.0
quietly summarize value if role == "c_MT_2026-07"
assert r(N) == 1
scalar f2591 = r(mean)
display "cust_MT_2026-07 = " %20.6f f2591
* f2592 = mwh_MT_2026-07; expected 0.8893442705774545
scalar f2592 = f2590/f2591
display "mwh_MT_2026-07 = " %20.6f f2592
* f2593 = sales_MT_2026-08; expected 450510.84
quietly summarize value if role == "s_MT_2026-08"
assert r(N) == 1
scalar f2593 = r(mean)
display "sales_MT_2026-08 = " %20.6f f2593
* f2594 = cust_MT_2026-08; expected 574569.0
quietly summarize value if role == "c_MT_2026-08"
assert r(N) == 1
scalar f2594 = r(mean)
display "cust_MT_2026-08 = " %20.6f f2594
* f2595 = mwh_MT_2026-08; expected 0.7840848357638509
scalar f2595 = f2593/f2594
display "mwh_MT_2026-08 = " %20.6f f2595
* f2596 = sales_MT_2026-09; expected 393208.17
quietly summarize value if role == "s_MT_2026-09"
assert r(N) == 1
scalar f2596 = r(mean)
display "sales_MT_2026-09 = " %20.6f f2596
* f2597 = cust_MT_2026-09; expected 575790.0
quietly summarize value if role == "c_MT_2026-09"
assert r(N) == 1
scalar f2597 = r(mean)
display "cust_MT_2026-09 = " %20.6f f2597
* f2598 = mwh_MT_2026-09; expected 0.6829020476215286
scalar f2598 = f2596/f2597
display "mwh_MT_2026-09 = " %20.6f f2598
* f2599 = sales_NC_2026-01; expected 7034595.18
quietly summarize value if role == "s_NC_2026-01"
assert r(N) == 1
scalar f2599 = r(mean)
display "sales_NC_2026-01 = " %20.6f f2599
* f2600 = cust_NC_2026-01; expected 5207018.0
quietly summarize value if role == "c_NC_2026-01"
assert r(N) == 1
scalar f2600 = r(mean)
display "cust_NC_2026-01 = " %20.6f f2600
* f2601 = mwh_NC_2026-01; expected 1.350983457326247
scalar f2601 = f2599/f2600
display "mwh_NC_2026-01 = " %20.6f f2601
* f2602 = sales_NC_2026-02; expected 6171758.3
quietly summarize value if role == "s_NC_2026-02"
assert r(N) == 1
scalar f2602 = r(mean)
display "sales_NC_2026-02 = " %20.6f f2602
* f2603 = cust_NC_2026-02; expected 5209075.0
quietly summarize value if role == "c_NC_2026-02"
assert r(N) == 1
scalar f2603 = r(mean)
display "cust_NC_2026-02 = " %20.6f f2603
* f2604 = mwh_NC_2026-02; expected 1.1848088768159413
scalar f2604 = f2602/f2603
display "mwh_NC_2026-02 = " %20.6f f2604
* f2605 = sales_NC_2026-03; expected 4364380.06
quietly summarize value if role == "s_NC_2026-03"
assert r(N) == 1
scalar f2605 = r(mean)
display "sales_NC_2026-03 = " %20.6f f2605
* f2606 = cust_NC_2026-03; expected 5224796.0
quietly summarize value if role == "c_NC_2026-03"
assert r(N) == 1
scalar f2606 = r(mean)
display "cust_NC_2026-03 = " %20.6f f2606
* f2607 = mwh_NC_2026-03; expected 0.835320663237378
scalar f2607 = f2605/f2606
display "mwh_NC_2026-03 = " %20.6f f2607
* f2608 = sales_NC_2026-04; expected 3951408.26
quietly summarize value if role == "s_NC_2026-04"
assert r(N) == 1
scalar f2608 = r(mean)
display "sales_NC_2026-04 = " %20.6f f2608
* f2609 = cust_NC_2026-04; expected 5229187.0
quietly summarize value if role == "c_NC_2026-04"
assert r(N) == 1
scalar f2609 = r(mean)
display "cust_NC_2026-04 = " %20.6f f2609
* f2610 = mwh_NC_2026-04; expected 0.7556448564566537
scalar f2610 = f2608/f2609
display "mwh_NC_2026-04 = " %20.6f f2610
* f2611 = sales_NC_2026-05; expected 4522218.95
quietly summarize value if role == "s_NC_2026-05"
assert r(N) == 1
scalar f2611 = r(mean)
display "sales_NC_2026-05 = " %20.6f f2611
* f2612 = cust_NC_2026-05; expected 5234180.0
quietly summarize value if role == "c_NC_2026-05"
assert r(N) == 1
scalar f2612 = r(mean)
display "cust_NC_2026-05 = " %20.6f f2612
* f2613 = mwh_NC_2026-05; expected 0.863978493288347
scalar f2613 = f2611/f2612
display "mwh_NC_2026-05 = " %20.6f f2613
* f2614 = sales_NC_2026-06; expected 5903846.31
quietly summarize value if role == "s_NC_2026-06"
assert r(N) == 1
scalar f2614 = r(mean)
display "sales_NC_2026-06 = " %20.6f f2614
* f2615 = cust_NC_2026-06; expected 5246940.0
quietly summarize value if role == "c_NC_2026-06"
assert r(N) == 1
scalar f2615 = r(mean)
display "cust_NC_2026-06 = " %20.6f f2615
* f2616 = mwh_NC_2026-06; expected 1.1251979839677984
scalar f2616 = f2614/f2615
display "mwh_NC_2026-06 = " %20.6f f2616
* f2617 = sales_NC_2026-07; expected 7028836.77
quietly summarize value if role == "s_NC_2026-07"
assert r(N) == 1
scalar f2617 = r(mean)
display "sales_NC_2026-07 = " %20.6f f2617
* f2618 = cust_NC_2026-07; expected 5254392.0
quietly summarize value if role == "c_NC_2026-07"
assert r(N) == 1
scalar f2618 = r(mean)
display "cust_NC_2026-07 = " %20.6f f2618
* f2619 = mwh_NC_2026-07; expected 1.3377069640026857
scalar f2619 = f2617/f2618
display "mwh_NC_2026-07 = " %20.6f f2619
* f2620 = sales_NC_2026-08; expected 6894446.13
quietly summarize value if role == "s_NC_2026-08"
assert r(N) == 1
scalar f2620 = r(mean)
display "sales_NC_2026-08 = " %20.6f f2620
* f2621 = cust_NC_2026-08; expected 5262847.0
quietly summarize value if role == "c_NC_2026-08"
assert r(N) == 1
scalar f2621 = r(mean)
display "cust_NC_2026-08 = " %20.6f f2621
* f2622 = mwh_NC_2026-08; expected 1.3100221477082652
scalar f2622 = f2620/f2621
display "mwh_NC_2026-08 = " %20.6f f2622
* f2623 = sales_NC_2026-09; expected 5958297.82
quietly summarize value if role == "s_NC_2026-09"
assert r(N) == 1
scalar f2623 = r(mean)
display "sales_NC_2026-09 = " %20.6f f2623
* f2624 = cust_NC_2026-09; expected 5258005.0
quietly summarize value if role == "c_NC_2026-09"
assert r(N) == 1
scalar f2624 = r(mean)
display "cust_NC_2026-09 = " %20.6f f2624
* f2625 = mwh_NC_2026-09; expected 1.1331860315842226
scalar f2625 = f2623/f2624
display "mwh_NC_2026-09 = " %20.6f f2625
* f2626 = sales_ND_2026-01; expected 632775.24
quietly summarize value if role == "s_ND_2026-01"
assert r(N) == 1
scalar f2626 = r(mean)
display "sales_ND_2026-01 = " %20.6f f2626
* f2627 = cust_ND_2026-01; expected 400981.0
quietly summarize value if role == "c_ND_2026-01"
assert r(N) == 1
scalar f2627 = r(mean)
display "cust_ND_2026-01 = " %20.6f f2627
* f2628 = mwh_ND_2026-01; expected 1.5780678885034454
scalar f2628 = f2626/f2627
display "mwh_ND_2026-01 = " %20.6f f2628
* f2629 = sales_ND_2026-02; expected 498834.34
quietly summarize value if role == "s_ND_2026-02"
assert r(N) == 1
scalar f2629 = r(mean)
display "sales_ND_2026-02 = " %20.6f f2629
* f2630 = cust_ND_2026-02; expected 401118.0
quietly summarize value if role == "c_ND_2026-02"
assert r(N) == 1
scalar f2630 = r(mean)
display "cust_ND_2026-02 = " %20.6f f2630
* f2631 = mwh_ND_2026-02; expected 1.243609960161349
scalar f2631 = f2629/f2630
display "mwh_ND_2026-02 = " %20.6f f2631
* f2632 = sales_ND_2026-03; expected 473943.95
quietly summarize value if role == "s_ND_2026-03"
assert r(N) == 1
scalar f2632 = r(mean)
display "sales_ND_2026-03 = " %20.6f f2632
* f2633 = cust_ND_2026-03; expected 401375.0
quietly summarize value if role == "c_ND_2026-03"
assert r(N) == 1
scalar f2633 = r(mean)
display "cust_ND_2026-03 = " %20.6f f2633
* f2634 = mwh_ND_2026-03; expected 1.1808008720024914
scalar f2634 = f2632/f2633
display "mwh_ND_2026-03 = " %20.6f f2634
* f2635 = sales_ND_2026-04; expected 389835.97
quietly summarize value if role == "s_ND_2026-04"
assert r(N) == 1
scalar f2635 = r(mean)
display "sales_ND_2026-04 = " %20.6f f2635
* f2636 = cust_ND_2026-04; expected 401635.0
quietly summarize value if role == "c_ND_2026-04"
assert r(N) == 1
scalar f2636 = r(mean)
display "cust_ND_2026-04 = " %20.6f f2636
* f2637 = mwh_ND_2026-04; expected 0.970622505508733
scalar f2637 = f2635/f2636
display "mwh_ND_2026-04 = " %20.6f f2637
* f2638 = sales_ND_2026-05; expected 345679.77
quietly summarize value if role == "s_ND_2026-05"
assert r(N) == 1
scalar f2638 = r(mean)
display "sales_ND_2026-05 = " %20.6f f2638
* f2639 = cust_ND_2026-05; expected 401700.0
quietly summarize value if role == "c_ND_2026-05"
assert r(N) == 1
scalar f2639 = r(mean)
display "cust_ND_2026-05 = " %20.6f f2639
* f2640 = mwh_ND_2026-05; expected 0.8605421209858104
scalar f2640 = f2638/f2639
display "mwh_ND_2026-05 = " %20.6f f2640
* f2641 = sales_ND_2026-06; expected 323734.13
quietly summarize value if role == "s_ND_2026-06"
assert r(N) == 1
scalar f2641 = r(mean)
display "sales_ND_2026-06 = " %20.6f f2641
* f2642 = cust_ND_2026-06; expected 402079.0
quietly summarize value if role == "c_ND_2026-06"
assert r(N) == 1
scalar f2642 = r(mean)
display "cust_ND_2026-06 = " %20.6f f2642
* f2643 = mwh_ND_2026-06; expected 0.8051505549904372
scalar f2643 = f2641/f2642
display "mwh_ND_2026-06 = " %20.6f f2643
* f2644 = sales_ND_2026-07; expected 433265.59
quietly summarize value if role == "s_ND_2026-07"
assert r(N) == 1
scalar f2644 = r(mean)
display "sales_ND_2026-07 = " %20.6f f2644
* f2645 = cust_ND_2026-07; expected 402166.0
quietly summarize value if role == "c_ND_2026-07"
assert r(N) == 1
scalar f2645 = r(mean)
display "cust_ND_2026-07 = " %20.6f f2645
* f2646 = mwh_ND_2026-07; expected 1.077330231794831
scalar f2646 = f2644/f2645
display "mwh_ND_2026-07 = " %20.6f f2646
* f2647 = sales_ND_2026-08; expected 393981.9
quietly summarize value if role == "s_ND_2026-08"
assert r(N) == 1
scalar f2647 = r(mean)
display "sales_ND_2026-08 = " %20.6f f2647
* f2648 = cust_ND_2026-08; expected 402484.0
quietly summarize value if role == "c_ND_2026-08"
assert r(N) == 1
scalar f2648 = r(mean)
display "cust_ND_2026-08 = " %20.6f f2648
* f2649 = mwh_ND_2026-08; expected 0.9788759304717704
scalar f2649 = f2647/f2648
display "mwh_ND_2026-08 = " %20.6f f2649
* f2650 = sales_ND_2026-09; expected 324060.89
quietly summarize value if role == "s_ND_2026-09"
assert r(N) == 1
scalar f2650 = r(mean)
display "sales_ND_2026-09 = " %20.6f f2650
* f2651 = cust_ND_2026-09; expected 402470.0
quietly summarize value if role == "c_ND_2026-09"
assert r(N) == 1
scalar f2651 = r(mean)
display "cust_ND_2026-09 = " %20.6f f2651
* f2652 = mwh_ND_2026-09; expected 0.8051802370363009
scalar f2652 = f2650/f2651
display "mwh_ND_2026-09 = " %20.6f f2652
* f2653 = sales_NE_2026-01; expected 1068642.04
quietly summarize value if role == "s_NE_2026-01"
assert r(N) == 1
scalar f2653 = r(mean)
display "sales_NE_2026-01 = " %20.6f f2653
* f2654 = cust_NE_2026-01; expected 926853.0
quietly summarize value if role == "c_NE_2026-01"
assert r(N) == 1
scalar f2654 = r(mean)
display "cust_NE_2026-01 = " %20.6f f2654
* f2655 = mwh_NE_2026-01; expected 1.1529789945115354
scalar f2655 = f2653/f2654
display "mwh_NE_2026-01 = " %20.6f f2655
* f2656 = sales_NE_2026-02; expected 940604.98
quietly summarize value if role == "s_NE_2026-02"
assert r(N) == 1
scalar f2656 = r(mean)
display "sales_NE_2026-02 = " %20.6f f2656
* f2657 = cust_NE_2026-02; expected 928108.0
quietly summarize value if role == "c_NE_2026-02"
assert r(N) == 1
scalar f2657 = r(mean)
display "cust_NE_2026-02 = " %20.6f f2657
* f2658 = mwh_NE_2026-02; expected 1.0134650062277235
scalar f2658 = f2656/f2657
display "mwh_NE_2026-02 = " %20.6f f2658
* f2659 = sales_NE_2026-03; expected 819548.36
quietly summarize value if role == "s_NE_2026-03"
assert r(N) == 1
scalar f2659 = r(mean)
display "sales_NE_2026-03 = " %20.6f f2659
* f2660 = cust_NE_2026-03; expected 929995.0
quietly summarize value if role == "c_NE_2026-03"
assert r(N) == 1
scalar f2660 = r(mean)
display "cust_NE_2026-03 = " %20.6f f2660
* f2661 = mwh_NE_2026-03; expected 0.8812395335458793
scalar f2661 = f2659/f2660
display "mwh_NE_2026-03 = " %20.6f f2661
* f2662 = sales_NE_2026-04; expected 690745.21
quietly summarize value if role == "s_NE_2026-04"
assert r(N) == 1
scalar f2662 = r(mean)
display "sales_NE_2026-04 = " %20.6f f2662
* f2663 = cust_NE_2026-04; expected 930466.0
quietly summarize value if role == "c_NE_2026-04"
assert r(N) == 1
scalar f2663 = r(mean)
display "cust_NE_2026-04 = " %20.6f f2663
* f2664 = mwh_NE_2026-04; expected 0.7423648043023603
scalar f2664 = f2662/f2663
display "mwh_NE_2026-04 = " %20.6f f2664
* f2665 = sales_NE_2026-05; expected 734976.08
quietly summarize value if role == "s_NE_2026-05"
assert r(N) == 1
scalar f2665 = r(mean)
display "sales_NE_2026-05 = " %20.6f f2665
* f2666 = cust_NE_2026-05; expected 930055.0
quietly summarize value if role == "c_NE_2026-05"
assert r(N) == 1
scalar f2666 = r(mean)
display "cust_NE_2026-05 = " %20.6f f2666
* f2667 = mwh_NE_2026-05; expected 0.7902501249926079
scalar f2667 = f2665/f2666
display "mwh_NE_2026-05 = " %20.6f f2667
* f2668 = sales_NE_2026-06; expected 909478.87
quietly summarize value if role == "s_NE_2026-06"
assert r(N) == 1
scalar f2668 = r(mean)
display "sales_NE_2026-06 = " %20.6f f2668
* f2669 = cust_NE_2026-06; expected 933203.0
quietly summarize value if role == "c_NE_2026-06"
assert r(N) == 1
scalar f2669 = r(mean)
display "cust_NE_2026-06 = " %20.6f f2669
* f2670 = mwh_NE_2026-06; expected 0.9745777392485879
scalar f2670 = f2668/f2669
display "mwh_NE_2026-06 = " %20.6f f2670
* f2671 = sales_NE_2026-07; expected 1168955.51
quietly summarize value if role == "s_NE_2026-07"
assert r(N) == 1
scalar f2671 = r(mean)
display "sales_NE_2026-07 = " %20.6f f2671
* f2672 = cust_NE_2026-07; expected 935423.0
quietly summarize value if role == "c_NE_2026-07"
assert r(N) == 1
scalar f2672 = r(mean)
display "cust_NE_2026-07 = " %20.6f f2672
* f2673 = mwh_NE_2026-07; expected 1.2496544451013072
scalar f2673 = f2671/f2672
display "mwh_NE_2026-07 = " %20.6f f2673
* f2674 = sales_NE_2026-08; expected 1070977.31
quietly summarize value if role == "s_NE_2026-08"
assert r(N) == 1
scalar f2674 = r(mean)
display "sales_NE_2026-08 = " %20.6f f2674
* f2675 = cust_NE_2026-08; expected 935806.0
quietly summarize value if role == "c_NE_2026-08"
assert r(N) == 1
scalar f2675 = r(mean)
display "cust_NE_2026-08 = " %20.6f f2675
* f2676 = mwh_NE_2026-08; expected 1.1444437308587465
scalar f2676 = f2674/f2675
display "mwh_NE_2026-08 = " %20.6f f2676
* f2677 = sales_NE_2026-09; expected 908041.29
quietly summarize value if role == "s_NE_2026-09"
assert r(N) == 1
scalar f2677 = r(mean)
display "sales_NE_2026-09 = " %20.6f f2677
* f2678 = cust_NE_2026-09; expected 936787.0
quietly summarize value if role == "c_NE_2026-09"
assert r(N) == 1
scalar f2678 = r(mean)
display "cust_NE_2026-09 = " %20.6f f2678
* f2679 = mwh_NE_2026-09; expected 0.9693145720425241
scalar f2679 = f2677/f2678
display "mwh_NE_2026-09 = " %20.6f f2679
* f2680 = sales_NH_2026-01; expected 536068.88
quietly summarize value if role == "s_NH_2026-01"
assert r(N) == 1
scalar f2680 = r(mean)
display "sales_NH_2026-01 = " %20.6f f2680
* f2681 = cust_NH_2026-01; expected 661073.0
quietly summarize value if role == "c_NH_2026-01"
assert r(N) == 1
scalar f2681 = r(mean)
display "cust_NH_2026-01 = " %20.6f f2681
* f2682 = mwh_NH_2026-01; expected 0.8109072371735043
scalar f2682 = f2680/f2681
display "mwh_NH_2026-01 = " %20.6f f2682
* f2683 = sales_NH_2026-02; expected 486922.73
quietly summarize value if role == "s_NH_2026-02"
assert r(N) == 1
scalar f2683 = r(mean)
display "sales_NH_2026-02 = " %20.6f f2683
* f2684 = cust_NH_2026-02; expected 661465.0
quietly summarize value if role == "c_NH_2026-02"
assert r(N) == 1
scalar f2684 = r(mean)
display "cust_NH_2026-02 = " %20.6f f2684
* f2685 = mwh_NH_2026-02; expected 0.736127731626012
scalar f2685 = f2683/f2684
display "mwh_NH_2026-02 = " %20.6f f2685
* f2686 = sales_NH_2026-03; expected 421461.38
quietly summarize value if role == "s_NH_2026-03"
assert r(N) == 1
scalar f2686 = r(mean)
display "sales_NH_2026-03 = " %20.6f f2686
* f2687 = cust_NH_2026-03; expected 664499.0
quietly summarize value if role == "c_NH_2026-03"
assert r(N) == 1
scalar f2687 = r(mean)
display "cust_NH_2026-03 = " %20.6f f2687
* f2688 = mwh_NH_2026-03; expected 0.6342543480125629
scalar f2688 = f2686/f2687
display "mwh_NH_2026-03 = " %20.6f f2688
* f2689 = sales_NH_2026-04; expected 361636.55
quietly summarize value if role == "s_NH_2026-04"
assert r(N) == 1
scalar f2689 = r(mean)
display "sales_NH_2026-04 = " %20.6f f2689
* f2690 = cust_NH_2026-04; expected 663659.0
quietly summarize value if role == "c_NH_2026-04"
assert r(N) == 1
scalar f2690 = r(mean)
display "cust_NH_2026-04 = " %20.6f f2690
* f2691 = mwh_NH_2026-04; expected 0.5449132009058869
scalar f2691 = f2689/f2690
display "mwh_NH_2026-04 = " %20.6f f2691
* f2692 = sales_NH_2026-05; expected 330990.16
quietly summarize value if role == "s_NH_2026-05"
assert r(N) == 1
scalar f2692 = r(mean)
display "sales_NH_2026-05 = " %20.6f f2692
* f2693 = cust_NH_2026-05; expected 664531.0
quietly summarize value if role == "c_NH_2026-05"
assert r(N) == 1
scalar f2693 = r(mean)
display "cust_NH_2026-05 = " %20.6f f2693
* f2694 = mwh_NH_2026-05; expected 0.49808084197727415
scalar f2694 = f2692/f2693
display "mwh_NH_2026-05 = " %20.6f f2694
* f2695 = sales_NH_2026-06; expected 407109.41
quietly summarize value if role == "s_NH_2026-06"
assert r(N) == 1
scalar f2695 = r(mean)
display "sales_NH_2026-06 = " %20.6f f2695
* f2696 = cust_NH_2026-06; expected 662704.0
quietly summarize value if role == "c_NH_2026-06"
assert r(N) == 1
scalar f2696 = r(mean)
display "cust_NH_2026-06 = " %20.6f f2696
* f2697 = mwh_NH_2026-06; expected 0.6143156069678166
scalar f2697 = f2695/f2696
display "mwh_NH_2026-06 = " %20.6f f2697
* f2698 = sales_NH_2026-07; expected 516210.43
quietly summarize value if role == "s_NH_2026-07"
assert r(N) == 1
scalar f2698 = r(mean)
display "sales_NH_2026-07 = " %20.6f f2698
* f2699 = cust_NH_2026-07; expected 663377.0
quietly summarize value if role == "c_NH_2026-07"
assert r(N) == 1
scalar f2699 = r(mean)
display "cust_NH_2026-07 = " %20.6f f2699
* f2700 = mwh_NH_2026-07; expected 0.7781554530832392
scalar f2700 = f2698/f2699
display "mwh_NH_2026-07 = " %20.6f f2700
* f2701 = sales_NH_2026-08; expected 484994.44
quietly summarize value if role == "s_NH_2026-08"
assert r(N) == 1
scalar f2701 = r(mean)
display "sales_NH_2026-08 = " %20.6f f2701
* f2702 = cust_NH_2026-08; expected 664129.0
quietly summarize value if role == "c_NH_2026-08"
assert r(N) == 1
scalar f2702 = r(mean)
display "cust_NH_2026-08 = " %20.6f f2702
* f2703 = mwh_NH_2026-08; expected 0.730271438229621
scalar f2703 = f2701/f2702
display "mwh_NH_2026-08 = " %20.6f f2703
* f2704 = sales_NH_2026-09; expected 372372.68
quietly summarize value if role == "s_NH_2026-09"
assert r(N) == 1
scalar f2704 = r(mean)
display "sales_NH_2026-09 = " %20.6f f2704
* f2705 = cust_NH_2026-09; expected 664702.0
quietly summarize value if role == "c_NH_2026-09"
assert r(N) == 1
scalar f2705 = r(mean)
display "cust_NH_2026-09 = " %20.6f f2705
* f2706 = mwh_NH_2026-09; expected 0.5602099587484316
scalar f2706 = f2704/f2705
display "mwh_NH_2026-09 = " %20.6f f2706
* f2707 = sales_NJ_2026-01; expected 2869833.77
quietly summarize value if role == "s_NJ_2026-01"
assert r(N) == 1
scalar f2707 = r(mean)
display "sales_NJ_2026-01 = " %20.6f f2707
* f2708 = cust_NJ_2026-01; expected 3810942.0
quietly summarize value if role == "c_NJ_2026-01"
assert r(N) == 1
scalar f2708 = r(mean)
display "cust_NJ_2026-01 = " %20.6f f2708
* f2709 = mwh_NJ_2026-01; expected 0.7530510225555781
scalar f2709 = f2707/f2708
display "mwh_NJ_2026-01 = " %20.6f f2709
* f2710 = sales_NJ_2026-02; expected 2414825.81
quietly summarize value if role == "s_NJ_2026-02"
assert r(N) == 1
scalar f2710 = r(mean)
display "sales_NJ_2026-02 = " %20.6f f2710
* f2711 = cust_NJ_2026-02; expected 3806163.0
quietly summarize value if role == "c_NJ_2026-02"
assert r(N) == 1
scalar f2711 = r(mean)
display "cust_NJ_2026-02 = " %20.6f f2711
* f2712 = mwh_NJ_2026-02; expected 0.634451496165561
scalar f2712 = f2710/f2711
display "mwh_NJ_2026-02 = " %20.6f f2712
* f2713 = sales_NJ_2026-03; expected 2091777.89
quietly summarize value if role == "s_NJ_2026-03"
assert r(N) == 1
scalar f2713 = r(mean)
display "sales_NJ_2026-03 = " %20.6f f2713
* f2714 = cust_NJ_2026-03; expected 3818229.0
quietly summarize value if role == "c_NJ_2026-03"
assert r(N) == 1
scalar f2714 = r(mean)
display "cust_NJ_2026-03 = " %20.6f f2714
* f2715 = mwh_NJ_2026-03; expected 0.5478398205031704
scalar f2715 = f2713/f2714
display "mwh_NJ_2026-03 = " %20.6f f2715
* f2716 = sales_NJ_2026-04; expected 1790018.12
quietly summarize value if role == "s_NJ_2026-04"
assert r(N) == 1
scalar f2716 = r(mean)
display "sales_NJ_2026-04 = " %20.6f f2716
* f2717 = cust_NJ_2026-04; expected 3814748.0
quietly summarize value if role == "c_NJ_2026-04"
assert r(N) == 1
scalar f2717 = r(mean)
display "cust_NJ_2026-04 = " %20.6f f2717
* f2718 = mwh_NJ_2026-04; expected 0.4692362693420378
scalar f2718 = f2716/f2717
display "mwh_NJ_2026-04 = " %20.6f f2718
* f2719 = sales_NJ_2026-05; expected 2083348.79
quietly summarize value if role == "s_NJ_2026-05"
assert r(N) == 1
scalar f2719 = r(mean)
display "sales_NJ_2026-05 = " %20.6f f2719
* f2720 = cust_NJ_2026-05; expected 3813215.0
quietly summarize value if role == "c_NJ_2026-05"
assert r(N) == 1
scalar f2720 = r(mean)
display "cust_NJ_2026-05 = " %20.6f f2720
* f2721 = mwh_NJ_2026-05; expected 0.5463496786832109
scalar f2721 = f2719/f2720
display "mwh_NJ_2026-05 = " %20.6f f2721
* f2722 = sales_NJ_2026-06; expected 3180974.7
quietly summarize value if role == "s_NJ_2026-06"
assert r(N) == 1
scalar f2722 = r(mean)
display "sales_NJ_2026-06 = " %20.6f f2722
* f2723 = cust_NJ_2026-06; expected 3828101.0
quietly summarize value if role == "c_NJ_2026-06"
assert r(N) == 1
scalar f2723 = r(mean)
display "cust_NJ_2026-06 = " %20.6f f2723
* f2724 = mwh_NJ_2026-06; expected 0.8309537026321929
scalar f2724 = f2722/f2723
display "mwh_NJ_2026-06 = " %20.6f f2724
* f2725 = sales_NJ_2026-07; expected 3963493.74
quietly summarize value if role == "s_NJ_2026-07"
assert r(N) == 1
scalar f2725 = r(mean)
display "sales_NJ_2026-07 = " %20.6f f2725
* f2726 = cust_NJ_2026-07; expected 3825360.0
quietly summarize value if role == "c_NJ_2026-07"
assert r(N) == 1
scalar f2726 = r(mean)
display "cust_NJ_2026-07 = " %20.6f f2726
* f2727 = mwh_NJ_2026-07; expected 1.0361099974904324
scalar f2727 = f2725/f2726
display "mwh_NJ_2026-07 = " %20.6f f2727
* f2728 = sales_NJ_2026-08; expected 3639317.67
quietly summarize value if role == "s_NJ_2026-08"
assert r(N) == 1
scalar f2728 = r(mean)
display "sales_NJ_2026-08 = " %20.6f f2728
* f2729 = cust_NJ_2026-08; expected 3790542.0
quietly summarize value if role == "c_NJ_2026-08"
assert r(N) == 1
scalar f2729 = r(mean)
display "cust_NJ_2026-08 = " %20.6f f2729
* f2730 = mwh_NJ_2026-08; expected 0.9601048266976068
scalar f2730 = f2728/f2729
display "mwh_NJ_2026-08 = " %20.6f f2730
* f2731 = sales_NJ_2026-09; expected 2453503.19
quietly summarize value if role == "s_NJ_2026-09"
assert r(N) == 1
scalar f2731 = r(mean)
display "sales_NJ_2026-09 = " %20.6f f2731
* f2732 = cust_NJ_2026-09; expected 3800608.0
quietly summarize value if role == "c_NJ_2026-09"
assert r(N) == 1
scalar f2732 = r(mean)
display "cust_NJ_2026-09 = " %20.6f f2732
* f2733 = mwh_NJ_2026-09; expected 0.645555445339272
scalar f2733 = f2731/f2732
display "mwh_NJ_2026-09 = " %20.6f f2733
* f2734 = sales_NM_2026-01; expected 624719.9
quietly summarize value if role == "s_NM_2026-01"
assert r(N) == 1
scalar f2734 = r(mean)
display "sales_NM_2026-01 = " %20.6f f2734
* f2735 = cust_NM_2026-01; expected 928911.0
quietly summarize value if role == "c_NM_2026-01"
assert r(N) == 1
scalar f2735 = r(mean)
display "cust_NM_2026-01 = " %20.6f f2735
* f2736 = mwh_NM_2026-01; expected 0.67252933811743
scalar f2736 = f2734/f2735
display "mwh_NM_2026-01 = " %20.6f f2736
* f2737 = sales_NM_2026-02; expected 508583.68
quietly summarize value if role == "s_NM_2026-02"
assert r(N) == 1
scalar f2737 = r(mean)
display "sales_NM_2026-02 = " %20.6f f2737
* f2738 = cust_NM_2026-02; expected 927858.0
quietly summarize value if role == "c_NM_2026-02"
assert r(N) == 1
scalar f2738 = r(mean)
display "cust_NM_2026-02 = " %20.6f f2738
* f2739 = mwh_NM_2026-02; expected 0.54812663144576
scalar f2739 = f2737/f2738
display "mwh_NM_2026-02 = " %20.6f f2739
* f2740 = sales_NM_2026-07; expected 877507.13
quietly summarize value if role == "s_NM_2026-07"
assert r(N) == 1
scalar f2740 = r(mean)
display "sales_NM_2026-07 = " %20.6f f2740
* f2741 = cust_NM_2026-07; expected 931598.0
quietly summarize value if role == "c_NM_2026-07"
assert r(N) == 1
scalar f2741 = r(mean)
display "cust_NM_2026-07 = " %20.6f f2741
* f2742 = mwh_NM_2026-07; expected 0.9419375417293725
scalar f2742 = f2740/f2741
display "mwh_NM_2026-07 = " %20.6f f2742
* f2743 = sales_NM_2026-08; expected 915821.24
quietly summarize value if role == "s_NM_2026-08"
assert r(N) == 1
scalar f2743 = r(mean)
display "sales_NM_2026-08 = " %20.6f f2743
* f2744 = cust_NM_2026-08; expected 931691.0
quietly summarize value if role == "c_NM_2026-08"
assert r(N) == 1
scalar f2744 = r(mean)
display "cust_NM_2026-08 = " %20.6f f2744
* f2745 = mwh_NM_2026-08; expected 0.982966713212857
scalar f2745 = f2743/f2744
display "mwh_NM_2026-08 = " %20.6f f2745
* f2746 = sales_NM_2026-09; expected 709605.06
quietly summarize value if role == "s_NM_2026-09"
assert r(N) == 1
scalar f2746 = r(mean)
display "sales_NM_2026-09 = " %20.6f f2746
* f2747 = cust_NM_2026-09; expected 929896.0
quietly summarize value if role == "c_NM_2026-09"
assert r(N) == 1
scalar f2747 = r(mean)
display "cust_NM_2026-09 = " %20.6f f2747
* f2748 = mwh_NM_2026-09; expected 0.7631015296334215
scalar f2748 = f2746/f2747
display "mwh_NM_2026-09 = " %20.6f f2748
* f2749 = sales_NV_2026-01; expected 933081.42
quietly summarize value if role == "s_NV_2026-01"
assert r(N) == 1
scalar f2749 = r(mean)
display "sales_NV_2026-01 = " %20.6f f2749
* f2750 = cust_NV_2026-01; expected 1347276.0
quietly summarize value if role == "c_NV_2026-01"
assert r(N) == 1
scalar f2750 = r(mean)
display "cust_NV_2026-01 = " %20.6f f2750
* f2751 = mwh_NV_2026-01; expected 0.6925688723023345
scalar f2751 = f2749/f2750
display "mwh_NV_2026-01 = " %20.6f f2751
* f2752 = sales_NV_2026-02; expected 771894.63
quietly summarize value if role == "s_NV_2026-02"
assert r(N) == 1
scalar f2752 = r(mean)
display "sales_NV_2026-02 = " %20.6f f2752
* f2753 = cust_NV_2026-02; expected 1345279.0
quietly summarize value if role == "c_NV_2026-02"
assert r(N) == 1
scalar f2753 = r(mean)
display "cust_NV_2026-02 = " %20.6f f2753
* f2754 = mwh_NV_2026-02; expected 0.5737803310688713
scalar f2754 = f2752/f2753
display "mwh_NV_2026-02 = " %20.6f f2754
* f2755 = sales_NV_2026-03; expected 908388.76
quietly summarize value if role == "s_NV_2026-03"
assert r(N) == 1
scalar f2755 = r(mean)
display "sales_NV_2026-03 = " %20.6f f2755
* f2756 = cust_NV_2026-03; expected 1348238.0
quietly summarize value if role == "c_NV_2026-03"
assert r(N) == 1
scalar f2756 = r(mean)
display "cust_NV_2026-03 = " %20.6f f2756
* f2757 = mwh_NV_2026-03; expected 0.6737599444608444
scalar f2757 = f2755/f2756
display "mwh_NV_2026-03 = " %20.6f f2757
* f2758 = sales_NV_2026-04; expected 837142.94
quietly summarize value if role == "s_NV_2026-04"
assert r(N) == 1
scalar f2758 = r(mean)
display "sales_NV_2026-04 = " %20.6f f2758
* f2759 = cust_NV_2026-04; expected 1348735.0
quietly summarize value if role == "c_NV_2026-04"
assert r(N) == 1
scalar f2759 = r(mean)
display "cust_NV_2026-04 = " %20.6f f2759
* f2760 = mwh_NV_2026-04; expected 0.6206874886467689
scalar f2760 = f2758/f2759
display "mwh_NV_2026-04 = " %20.6f f2760
* f2761 = sales_NV_2026-05; expected 1185871.71
quietly summarize value if role == "s_NV_2026-05"
assert r(N) == 1
scalar f2761 = r(mean)
display "sales_NV_2026-05 = " %20.6f f2761
* f2762 = cust_NV_2026-05; expected 1350225.0
quietly summarize value if role == "c_NV_2026-05"
assert r(N) == 1
scalar f2762 = r(mean)
display "cust_NV_2026-05 = " %20.6f f2762
* f2763 = mwh_NV_2026-05; expected 0.8782771093706604
scalar f2763 = f2761/f2762
display "mwh_NV_2026-05 = " %20.6f f2763
* f2764 = sales_NV_2026-06; expected 1732997.14
quietly summarize value if role == "s_NV_2026-06"
assert r(N) == 1
scalar f2764 = r(mean)
display "sales_NV_2026-06 = " %20.6f f2764
* f2765 = cust_NV_2026-06; expected 1352936.0
quietly summarize value if role == "c_NV_2026-06"
assert r(N) == 1
scalar f2765 = r(mean)
display "cust_NV_2026-06 = " %20.6f f2765
* f2766 = mwh_NV_2026-06; expected 1.2809158304605686
scalar f2766 = f2764/f2765
display "mwh_NV_2026-06 = " %20.6f f2766
* f2767 = sales_NV_2026-07; expected 2198419.63
quietly summarize value if role == "s_NV_2026-07"
assert r(N) == 1
scalar f2767 = r(mean)
display "sales_NV_2026-07 = " %20.6f f2767
* f2768 = cust_NV_2026-07; expected 1355718.0
quietly summarize value if role == "c_NV_2026-07"
assert r(N) == 1
scalar f2768 = r(mean)
display "cust_NV_2026-07 = " %20.6f f2768
* f2769 = mwh_NV_2026-07; expected 1.6215906479076032
scalar f2769 = f2767/f2768
display "mwh_NV_2026-07 = " %20.6f f2769
* f2770 = sales_NV_2026-08; expected 2210332.33
quietly summarize value if role == "s_NV_2026-08"
assert r(N) == 1
scalar f2770 = r(mean)
display "sales_NV_2026-08 = " %20.6f f2770
* f2771 = cust_NV_2026-08; expected 1355333.0
quietly summarize value if role == "c_NV_2026-08"
assert r(N) == 1
scalar f2771 = r(mean)
display "cust_NV_2026-08 = " %20.6f f2771
* f2772 = mwh_NV_2026-08; expected 1.630840782302209
scalar f2772 = f2770/f2771
display "mwh_NV_2026-08 = " %20.6f f2772
* f2773 = sales_NV_2026-09; expected 1452161.92
quietly summarize value if role == "s_NV_2026-09"
assert r(N) == 1
scalar f2773 = r(mean)
display "sales_NV_2026-09 = " %20.6f f2773
* f2774 = cust_NV_2026-09; expected 1353003.0
quietly summarize value if role == "c_NV_2026-09"
assert r(N) == 1
scalar f2774 = r(mean)
display "cust_NV_2026-09 = " %20.6f f2774
* f2775 = mwh_NV_2026-09; expected 1.073288026707997
scalar f2775 = f2773/f2774
display "mwh_NV_2026-09 = " %20.6f f2775
* f2776 = sales_NY_2026-01; expected 5033949.6
quietly summarize value if role == "s_NY_2026-01"
assert r(N) == 1
scalar f2776 = r(mean)
display "sales_NY_2026-01 = " %20.6f f2776
* f2777 = cust_NY_2026-01; expected 7474195.0
quietly summarize value if role == "c_NY_2026-01"
assert r(N) == 1
scalar f2777 = r(mean)
display "cust_NY_2026-01 = " %20.6f f2777
* f2778 = mwh_NY_2026-01; expected 0.6735106054899557
scalar f2778 = f2776/f2777
display "mwh_NY_2026-01 = " %20.6f f2778
* f2779 = sales_NY_2026-02; expected 4931629.18
quietly summarize value if role == "s_NY_2026-02"
assert r(N) == 1
scalar f2779 = r(mean)
display "sales_NY_2026-02 = " %20.6f f2779
* f2780 = cust_NY_2026-02; expected 7464595.0
quietly summarize value if role == "c_NY_2026-02"
assert r(N) == 1
scalar f2780 = r(mean)
display "cust_NY_2026-02 = " %20.6f f2780
* f2781 = mwh_NY_2026-02; expected 0.6606693571452972
scalar f2781 = f2779/f2780
display "mwh_NY_2026-02 = " %20.6f f2781
* f2782 = sales_NY_2026-03; expected 4079349.63
quietly summarize value if role == "s_NY_2026-03"
assert r(N) == 1
scalar f2782 = r(mean)
display "sales_NY_2026-03 = " %20.6f f2782
* f2783 = cust_NY_2026-03; expected 7502382.0
quietly summarize value if role == "c_NY_2026-03"
assert r(N) == 1
scalar f2783 = r(mean)
display "cust_NY_2026-03 = " %20.6f f2783
* f2784 = mwh_NY_2026-03; expected 0.5437405919879846
scalar f2784 = f2782/f2783
display "mwh_NY_2026-03 = " %20.6f f2784
* f2785 = sales_NY_2026-04; expected 3581733.61
quietly summarize value if role == "s_NY_2026-04"
assert r(N) == 1
scalar f2785 = r(mean)
display "sales_NY_2026-04 = " %20.6f f2785
* f2786 = cust_NY_2026-04; expected 7482148.0
quietly summarize value if role == "c_NY_2026-04"
assert r(N) == 1
scalar f2786 = r(mean)
display "cust_NY_2026-04 = " %20.6f f2786
* f2787 = mwh_NY_2026-04; expected 0.47870392432761283
scalar f2787 = f2785/f2786
display "mwh_NY_2026-04 = " %20.6f f2787
* f2788 = sales_NY_2026-05; expected 3347238.31
quietly summarize value if role == "s_NY_2026-05"
assert r(N) == 1
scalar f2788 = r(mean)
display "sales_NY_2026-05 = " %20.6f f2788
* f2789 = cust_NY_2026-05; expected 7477735.0
quietly summarize value if role == "c_NY_2026-05"
assert r(N) == 1
scalar f2789 = r(mean)
display "cust_NY_2026-05 = " %20.6f f2789
* f2790 = mwh_NY_2026-05; expected 0.4476272975707216
scalar f2790 = f2788/f2789
display "mwh_NY_2026-05 = " %20.6f f2790
* f2791 = sales_NY_2026-06; expected 4317311.51
quietly summarize value if role == "s_NY_2026-06"
assert r(N) == 1
scalar f2791 = r(mean)
display "sales_NY_2026-06 = " %20.6f f2791
* f2792 = cust_NY_2026-06; expected 7522799.0
quietly summarize value if role == "c_NY_2026-06"
assert r(N) == 1
scalar f2792 = r(mean)
display "cust_NY_2026-06 = " %20.6f f2792
* f2793 = mwh_NY_2026-06; expected 0.5738969644144419
scalar f2793 = f2791/f2792
display "mwh_NY_2026-06 = " %20.6f f2793
* f2794 = sales_NY_2026-07; expected 5893708.13
quietly summarize value if role == "s_NY_2026-07"
assert r(N) == 1
scalar f2794 = r(mean)
display "sales_NY_2026-07 = " %20.6f f2794
* f2795 = cust_NY_2026-07; expected 7521353.0
quietly summarize value if role == "c_NY_2026-07"
assert r(N) == 1
scalar f2795 = r(mean)
display "cust_NY_2026-07 = " %20.6f f2795
* f2796 = mwh_NY_2026-07; expected 0.7835967983420005
scalar f2796 = f2794/f2795
display "mwh_NY_2026-07 = " %20.6f f2796
* f2797 = sales_NY_2026-08; expected 5574692.91
quietly summarize value if role == "s_NY_2026-08"
assert r(N) == 1
scalar f2797 = r(mean)
display "sales_NY_2026-08 = " %20.6f f2797
* f2798 = cust_NY_2026-08; expected 7517781.0
quietly summarize value if role == "c_NY_2026-08"
assert r(N) == 1
scalar f2798 = r(mean)
display "cust_NY_2026-08 = " %20.6f f2798
* f2799 = mwh_NY_2026-08; expected 0.7415343583432399
scalar f2799 = f2797/f2798
display "mwh_NY_2026-08 = " %20.6f f2799
* f2800 = sales_NY_2026-09; expected 4607381.8
quietly summarize value if role == "s_NY_2026-09"
assert r(N) == 1
scalar f2800 = r(mean)
display "sales_NY_2026-09 = " %20.6f f2800
* f2801 = cust_NY_2026-09; expected 7529146.0
quietly summarize value if role == "c_NY_2026-09"
assert r(N) == 1
scalar f2801 = r(mean)
display "cust_NY_2026-09 = " %20.6f f2801
* f2802 = mwh_NY_2026-09; expected 0.6119394948643577
scalar f2802 = f2800/f2801
display "mwh_NY_2026-09 = " %20.6f f2802
* f2803 = sales_OH_2026-01; expected 5685544.47
quietly summarize value if role == "s_OH_2026-01"
assert r(N) == 1
scalar f2803 = r(mean)
display "sales_OH_2026-01 = " %20.6f f2803
* f2804 = cust_OH_2026-01; expected 5121195.0
quietly summarize value if role == "c_OH_2026-01"
assert r(N) == 1
scalar f2804 = r(mean)
display "cust_OH_2026-01 = " %20.6f f2804
* f2805 = mwh_OH_2026-01; expected 1.1101987856349933
scalar f2805 = f2803/f2804
display "mwh_OH_2026-01 = " %20.6f f2805
* f2806 = sales_OH_2026-02; expected 5023775.05
quietly summarize value if role == "s_OH_2026-02"
assert r(N) == 1
scalar f2806 = r(mean)
display "sales_OH_2026-02 = " %20.6f f2806
* f2807 = cust_OH_2026-02; expected 5124579.0
quietly summarize value if role == "c_OH_2026-02"
assert r(N) == 1
scalar f2807 = r(mean)
display "cust_OH_2026-02 = " %20.6f f2807
* f2808 = mwh_OH_2026-02; expected 0.9803293207110281
scalar f2808 = f2806/f2807
display "mwh_OH_2026-02 = " %20.6f f2808
* f2809 = sales_OH_2026-03; expected 3921239.23
quietly summarize value if role == "s_OH_2026-03"
assert r(N) == 1
scalar f2809 = r(mean)
display "sales_OH_2026-03 = " %20.6f f2809
* f2810 = cust_OH_2026-03; expected 5128045.0
quietly summarize value if role == "c_OH_2026-03"
assert r(N) == 1
scalar f2810 = r(mean)
display "cust_OH_2026-03 = " %20.6f f2810
* f2811 = mwh_OH_2026-03; expected 0.7646655265310659
scalar f2811 = f2809/f2810
display "mwh_OH_2026-03 = " %20.6f f2811
* f2812 = sales_OH_2026-04; expected 3293868.12
quietly summarize value if role == "s_OH_2026-04"
assert r(N) == 1
scalar f2812 = r(mean)
display "sales_OH_2026-04 = " %20.6f f2812
* f2813 = cust_OH_2026-04; expected 5127041.0
quietly summarize value if role == "c_OH_2026-04"
assert r(N) == 1
scalar f2813 = r(mean)
display "cust_OH_2026-04 = " %20.6f f2813
* f2814 = mwh_OH_2026-04; expected 0.642450122790124
scalar f2814 = f2812/f2813
display "mwh_OH_2026-04 = " %20.6f f2814
* f2815 = sales_OH_2026-05; expected 3458161.79
quietly summarize value if role == "s_OH_2026-05"
assert r(N) == 1
scalar f2815 = r(mean)
display "sales_OH_2026-05 = " %20.6f f2815
* f2816 = cust_OH_2026-05; expected 5122275.0
quietly summarize value if role == "c_OH_2026-05"
assert r(N) == 1
scalar f2816 = r(mean)
display "cust_OH_2026-05 = " %20.6f f2816
* f2817 = mwh_OH_2026-05; expected 0.675122243534367
scalar f2817 = f2815/f2816
display "mwh_OH_2026-05 = " %20.6f f2817
* f2818 = sales_OH_2026-06; expected 4458307.72
quietly summarize value if role == "s_OH_2026-06"
assert r(N) == 1
scalar f2818 = r(mean)
display "sales_OH_2026-06 = " %20.6f f2818
* f2819 = cust_OH_2026-06; expected 5128392.0
quietly summarize value if role == "c_OH_2026-06"
assert r(N) == 1
scalar f2819 = r(mean)
display "cust_OH_2026-06 = " %20.6f f2819
* f2820 = mwh_OH_2026-06; expected 0.8693383267113746
scalar f2820 = f2818/f2819
display "mwh_OH_2026-06 = " %20.6f f2820
* f2821 = sales_OH_2026-07; expected 5902525.92
quietly summarize value if role == "s_OH_2026-07"
assert r(N) == 1
scalar f2821 = r(mean)
display "sales_OH_2026-07 = " %20.6f f2821
* f2822 = cust_OH_2026-07; expected 5129666.0
quietly summarize value if role == "c_OH_2026-07"
assert r(N) == 1
scalar f2822 = r(mean)
display "cust_OH_2026-07 = " %20.6f f2822
* f2823 = mwh_OH_2026-07; expected 1.1506647645285288
scalar f2823 = f2821/f2822
display "mwh_OH_2026-07 = " %20.6f f2823
* f2824 = sales_OH_2026-08; expected 5272135.3
quietly summarize value if role == "s_OH_2026-08"
assert r(N) == 1
scalar f2824 = r(mean)
display "sales_OH_2026-08 = " %20.6f f2824
* f2825 = cust_OH_2026-08; expected 5122483.0
quietly summarize value if role == "c_OH_2026-08"
assert r(N) == 1
scalar f2825 = r(mean)
display "cust_OH_2026-08 = " %20.6f f2825
* f2826 = mwh_OH_2026-08; expected 1.0292147968085008
scalar f2826 = f2824/f2825
display "mwh_OH_2026-08 = " %20.6f f2826
* f2827 = sales_OH_2026-09; expected 4537793.97
quietly summarize value if role == "s_OH_2026-09"
assert r(N) == 1
scalar f2827 = r(mean)
display "sales_OH_2026-09 = " %20.6f f2827
* f2828 = cust_OH_2026-09; expected 5134981.0
quietly summarize value if role == "c_OH_2026-09"
assert r(N) == 1
scalar f2828 = r(mean)
display "cust_OH_2026-09 = " %20.6f f2828
* f2829 = mwh_OH_2026-09; expected 0.8837021928610835
scalar f2829 = f2827/f2828
display "mwh_OH_2026-09 = " %20.6f f2829
* f2830 = sales_OK_2026-01; expected 2306410.71
quietly summarize value if role == "s_OK_2026-01"
assert r(N) == 1
scalar f2830 = r(mean)
display "sales_OK_2026-01 = " %20.6f f2830
* f2831 = cust_OK_2026-01; expected 1914750.0
quietly summarize value if role == "c_OK_2026-01"
assert r(N) == 1
scalar f2831 = r(mean)
display "cust_OK_2026-01 = " %20.6f f2831
* f2832 = mwh_OK_2026-01; expected 1.204549267528398
scalar f2832 = f2830/f2831
display "mwh_OK_2026-01 = " %20.6f f2832
* f2833 = sales_OK_2026-02; expected 1778337.35
quietly summarize value if role == "s_OK_2026-02"
assert r(N) == 1
scalar f2833 = r(mean)
display "sales_OK_2026-02 = " %20.6f f2833
* f2834 = cust_OK_2026-02; expected 1916584.0
quietly summarize value if role == "c_OK_2026-02"
assert r(N) == 1
scalar f2834 = r(mean)
display "cust_OK_2026-02 = " %20.6f f2834
* f2835 = mwh_OK_2026-02; expected 0.9278682019676675
scalar f2835 = f2833/f2834
display "mwh_OK_2026-02 = " %20.6f f2835
* f2836 = sales_OK_2026-03; expected 1535659.34
quietly summarize value if role == "s_OK_2026-03"
assert r(N) == 1
scalar f2836 = r(mean)
display "sales_OK_2026-03 = " %20.6f f2836
* f2837 = cust_OK_2026-03; expected 1918662.0
quietly summarize value if role == "c_OK_2026-03"
assert r(N) == 1
scalar f2837 = r(mean)
display "cust_OK_2026-03 = " %20.6f f2837
* f2838 = mwh_OK_2026-03; expected 0.8003803379646859
scalar f2838 = f2836/f2837
display "mwh_OK_2026-03 = " %20.6f f2838
* f2839 = sales_OK_2026-04; expected 1455868.06
quietly summarize value if role == "s_OK_2026-04"
assert r(N) == 1
scalar f2839 = r(mean)
display "sales_OK_2026-04 = " %20.6f f2839
* f2840 = cust_OK_2026-04; expected 1918918.0
quietly summarize value if role == "c_OK_2026-04"
assert r(N) == 1
scalar f2840 = r(mean)
display "cust_OK_2026-04 = " %20.6f f2840
* f2841 = mwh_OK_2026-04; expected 0.7586921692328698
scalar f2841 = f2839/f2840
display "mwh_OK_2026-04 = " %20.6f f2841
* f2842 = sales_OK_2026-05; expected 1720987.65
quietly summarize value if role == "s_OK_2026-05"
assert r(N) == 1
scalar f2842 = r(mean)
display "sales_OK_2026-05 = " %20.6f f2842
* f2843 = cust_OK_2026-05; expected 1920857.0
quietly summarize value if role == "c_OK_2026-05"
assert r(N) == 1
scalar f2843 = r(mean)
display "cust_OK_2026-05 = " %20.6f f2843
* f2844 = mwh_OK_2026-05; expected 0.8959478243304941
scalar f2844 = f2842/f2843
display "mwh_OK_2026-05 = " %20.6f f2844
* f2845 = sales_OK_2026-06; expected 2396823.53
quietly summarize value if role == "s_OK_2026-06"
assert r(N) == 1
scalar f2845 = r(mean)
display "sales_OK_2026-06 = " %20.6f f2845
* f2846 = cust_OK_2026-06; expected 1923212.0
quietly summarize value if role == "c_OK_2026-06"
assert r(N) == 1
scalar f2846 = r(mean)
display "cust_OK_2026-06 = " %20.6f f2846
* f2847 = mwh_OK_2026-06; expected 1.246260698248555
scalar f2847 = f2845/f2846
display "mwh_OK_2026-06 = " %20.6f f2847
* f2848 = sales_OK_2026-07; expected 3076610.2
quietly summarize value if role == "s_OK_2026-07"
assert r(N) == 1
scalar f2848 = r(mean)
display "sales_OK_2026-07 = " %20.6f f2848
* f2849 = cust_OK_2026-07; expected 1924766.0
quietly summarize value if role == "c_OK_2026-07"
assert r(N) == 1
scalar f2849 = r(mean)
display "cust_OK_2026-07 = " %20.6f f2849
* f2850 = mwh_OK_2026-07; expected 1.5984333680042146
scalar f2850 = f2848/f2849
display "mwh_OK_2026-07 = " %20.6f f2850
* f2851 = sales_OK_2026-08; expected 3267980.94
quietly summarize value if role == "s_OK_2026-08"
assert r(N) == 1
scalar f2851 = r(mean)
display "sales_OK_2026-08 = " %20.6f f2851
* f2852 = cust_OK_2026-08; expected 1927120.0
quietly summarize value if role == "c_OK_2026-08"
assert r(N) == 1
scalar f2852 = r(mean)
display "cust_OK_2026-08 = " %20.6f f2852
* f2853 = mwh_OK_2026-08; expected 1.6957848706878658
scalar f2853 = f2851/f2852
display "mwh_OK_2026-08 = " %20.6f f2853
* f2854 = sales_OK_2026-09; expected 2833124.86
quietly summarize value if role == "s_OK_2026-09"
assert r(N) == 1
scalar f2854 = r(mean)
display "sales_OK_2026-09 = " %20.6f f2854
* f2855 = cust_OK_2026-09; expected 1926976.0
quietly summarize value if role == "c_OK_2026-09"
assert r(N) == 1
scalar f2855 = r(mean)
display "cust_OK_2026-09 = " %20.6f f2855
* f2856 = mwh_OK_2026-09; expected 1.470243978129463
scalar f2856 = f2854/f2855
display "mwh_OK_2026-09 = " %20.6f f2856
* f2857 = sales_OR_2026-01; expected 2165869.76
quietly summarize value if role == "s_OR_2026-01"
assert r(N) == 1
scalar f2857 = r(mean)
display "sales_OR_2026-01 = " %20.6f f2857
* f2858 = cust_OR_2026-01; expected 1901943.0
quietly summarize value if role == "c_OR_2026-01"
assert r(N) == 1
scalar f2858 = r(mean)
display "cust_OR_2026-01 = " %20.6f f2858
* f2859 = mwh_OR_2026-01; expected 1.1387669136246459
scalar f2859 = f2857/f2858
display "mwh_OR_2026-01 = " %20.6f f2859
* f2860 = sales_OR_2026-02; expected 1802801.9
quietly summarize value if role == "s_OR_2026-02"
assert r(N) == 1
scalar f2860 = r(mean)
display "sales_OR_2026-02 = " %20.6f f2860
* f2861 = cust_OR_2026-02; expected 1903416.0
quietly summarize value if role == "c_OR_2026-02"
assert r(N) == 1
scalar f2861 = r(mean)
display "cust_OR_2026-02 = " %20.6f f2861
* f2862 = mwh_OR_2026-02; expected 0.9471402467983877
scalar f2862 = f2860/f2861
display "mwh_OR_2026-02 = " %20.6f f2862
* f2863 = sales_OR_2026-03; expected 1665067.79
quietly summarize value if role == "s_OR_2026-03"
assert r(N) == 1
scalar f2863 = r(mean)
display "sales_OR_2026-03 = " %20.6f f2863
* f2864 = cust_OR_2026-03; expected 1905268.0
quietly summarize value if role == "c_OR_2026-03"
assert r(N) == 1
scalar f2864 = r(mean)
display "cust_OR_2026-03 = " %20.6f f2864
* f2865 = mwh_OR_2026-03; expected 0.8739283869775801
scalar f2865 = f2863/f2864
display "mwh_OR_2026-03 = " %20.6f f2865
* f2866 = sales_OR_2026-04; expected 1416949.92
quietly summarize value if role == "s_OR_2026-04"
assert r(N) == 1
scalar f2866 = r(mean)
display "sales_OR_2026-04 = " %20.6f f2866
* f2867 = cust_OR_2026-04; expected 1902338.0
quietly summarize value if role == "c_OR_2026-04"
assert r(N) == 1
scalar f2867 = r(mean)
display "cust_OR_2026-04 = " %20.6f f2867
* f2868 = mwh_OR_2026-04; expected 0.7448465624931006
scalar f2868 = f2866/f2867
display "mwh_OR_2026-04 = " %20.6f f2868
* f2869 = sales_OR_2026-05; expected 1289052.85
quietly summarize value if role == "s_OR_2026-05"
assert r(N) == 1
scalar f2869 = r(mean)
display "sales_OR_2026-05 = " %20.6f f2869
* f2870 = cust_OR_2026-05; expected 1901974.0
quietly summarize value if role == "c_OR_2026-05"
assert r(N) == 1
scalar f2870 = r(mean)
display "cust_OR_2026-05 = " %20.6f f2870
* f2871 = mwh_OR_2026-05; expected 0.6777447273201421
scalar f2871 = f2869/f2870
display "mwh_OR_2026-05 = " %20.6f f2871
* f2872 = sales_OR_2026-06; expected 1398543.37
quietly summarize value if role == "s_OR_2026-06"
assert r(N) == 1
scalar f2872 = r(mean)
display "sales_OR_2026-06 = " %20.6f f2872
* f2873 = cust_OR_2026-06; expected 1903466.0
quietly summarize value if role == "c_OR_2026-06"
assert r(N) == 1
scalar f2873 = r(mean)
display "cust_OR_2026-06 = " %20.6f f2873
* f2874 = mwh_OR_2026-06; expected 0.7347351463067899
scalar f2874 = f2872/f2873
display "mwh_OR_2026-06 = " %20.6f f2874
* f2875 = sales_OR_2026-07; expected 1636342.83
quietly summarize value if role == "s_OR_2026-07"
assert r(N) == 1
scalar f2875 = r(mean)
display "sales_OR_2026-07 = " %20.6f f2875
* f2876 = cust_OR_2026-07; expected 1905034.0
quietly summarize value if role == "c_OR_2026-07"
assert r(N) == 1
scalar f2876 = r(mean)
display "cust_OR_2026-07 = " %20.6f f2876
* f2877 = mwh_OR_2026-07; expected 0.8589572837020232
scalar f2877 = f2875/f2876
display "mwh_OR_2026-07 = " %20.6f f2877
* f2878 = sales_OR_2026-08; expected 1613581.7
quietly summarize value if role == "s_OR_2026-08"
assert r(N) == 1
scalar f2878 = r(mean)
display "sales_OR_2026-08 = " %20.6f f2878
* f2879 = cust_OR_2026-08; expected 1905639.0
quietly summarize value if role == "c_OR_2026-08"
assert r(N) == 1
scalar f2879 = r(mean)
display "cust_OR_2026-08 = " %20.6f f2879
* f2880 = mwh_OR_2026-08; expected 0.8467404896730177
scalar f2880 = f2878/f2879
display "mwh_OR_2026-08 = " %20.6f f2880
* f2881 = sales_OR_2026-09; expected 1225299.17
quietly summarize value if role == "s_OR_2026-09"
assert r(N) == 1
scalar f2881 = r(mean)
display "sales_OR_2026-09 = " %20.6f f2881
* f2882 = cust_OR_2026-09; expected 1905947.0
quietly summarize value if role == "c_OR_2026-09"
assert r(N) == 1
scalar f2882 = r(mean)
display "cust_OR_2026-09 = " %20.6f f2882
* f2883 = mwh_OR_2026-09; expected 0.6428820790924407
scalar f2883 = f2881/f2882
display "mwh_OR_2026-09 = " %20.6f f2883
* f2884 = sales_PA_2026-01; expected 6282941.62
quietly summarize value if role == "s_PA_2026-01"
assert r(N) == 1
scalar f2884 = r(mean)
display "sales_PA_2026-01 = " %20.6f f2884
* f2885 = cust_PA_2026-01; expected 5563270.0
quietly summarize value if role == "c_PA_2026-01"
assert r(N) == 1
scalar f2885 = r(mean)
display "cust_PA_2026-01 = " %20.6f f2885
* f2886 = mwh_PA_2026-01; expected 1.1293612605535952
scalar f2886 = f2884/f2885
display "mwh_PA_2026-01 = " %20.6f f2886
* f2887 = sales_PA_2026-02; expected 5730858.29
quietly summarize value if role == "s_PA_2026-02"
assert r(N) == 1
scalar f2887 = r(mean)
display "sales_PA_2026-02 = " %20.6f f2887
* f2888 = cust_PA_2026-02; expected 5566068.0
quietly summarize value if role == "c_PA_2026-02"
assert r(N) == 1
scalar f2888 = r(mean)
display "cust_PA_2026-02 = " %20.6f f2888
* f2889 = mwh_PA_2026-02; expected 1.029606230107142
scalar f2889 = f2887/f2888
display "mwh_PA_2026-02 = " %20.6f f2889
* f2890 = sales_PA_2026-03; expected 4484332.23
quietly summarize value if role == "s_PA_2026-03"
assert r(N) == 1
scalar f2890 = r(mean)
display "sales_PA_2026-03 = " %20.6f f2890
* f2891 = cust_PA_2026-03; expected 5570378.0
quietly summarize value if role == "c_PA_2026-03"
assert r(N) == 1
scalar f2891 = r(mean)
display "cust_PA_2026-03 = " %20.6f f2891
* f2892 = mwh_PA_2026-03; expected 0.8050319439722045
scalar f2892 = f2890/f2891
display "mwh_PA_2026-03 = " %20.6f f2892
* f2893 = sales_PA_2026-04; expected 3537712.03
quietly summarize value if role == "s_PA_2026-04"
assert r(N) == 1
scalar f2893 = r(mean)
display "sales_PA_2026-04 = " %20.6f f2893
* f2894 = cust_PA_2026-04; expected 5570597.0
quietly summarize value if role == "c_PA_2026-04"
assert r(N) == 1
scalar f2894 = r(mean)
display "cust_PA_2026-04 = " %20.6f f2894
* f2895 = mwh_PA_2026-04; expected 0.6350687421832883
scalar f2895 = f2893/f2894
display "mwh_PA_2026-04 = " %20.6f f2895
* f2896 = sales_PA_2026-05; expected 3471235.31
quietly summarize value if role == "s_PA_2026-05"
assert r(N) == 1
scalar f2896 = r(mean)
display "sales_PA_2026-05 = " %20.6f f2896
* f2897 = cust_PA_2026-05; expected 5566571.0
quietly summarize value if role == "c_PA_2026-05"
assert r(N) == 1
scalar f2897 = r(mean)
display "cust_PA_2026-05 = " %20.6f f2897
* f2898 = mwh_PA_2026-05; expected 0.6235859221053679
scalar f2898 = f2896/f2897
display "mwh_PA_2026-05 = " %20.6f f2898
* f2899 = sales_PA_2026-06; expected 4333412.72
quietly summarize value if role == "s_PA_2026-06"
assert r(N) == 1
scalar f2899 = r(mean)
display "sales_PA_2026-06 = " %20.6f f2899
* f2900 = cust_PA_2026-06; expected 5522017.0
quietly summarize value if role == "c_PA_2026-06"
assert r(N) == 1
scalar f2900 = r(mean)
display "cust_PA_2026-06 = " %20.6f f2900
* f2901 = mwh_PA_2026-06; expected 0.7847517890654809
scalar f2901 = f2899/f2900
display "mwh_PA_2026-06 = " %20.6f f2901
* f2902 = sales_PA_2026-07; expected 5677653.18
quietly summarize value if role == "s_PA_2026-07"
assert r(N) == 1
scalar f2902 = r(mean)
display "sales_PA_2026-07 = " %20.6f f2902
* f2903 = cust_PA_2026-07; expected 5567538.0
quietly summarize value if role == "c_PA_2026-07"
assert r(N) == 1
scalar f2903 = r(mean)
display "cust_PA_2026-07 = " %20.6f f2903
* f2904 = mwh_PA_2026-07; expected 1.0197780742583167
scalar f2904 = f2902/f2903
display "mwh_PA_2026-07 = " %20.6f f2904
* f2905 = sales_PA_2026-08; expected 5091656.04
quietly summarize value if role == "s_PA_2026-08"
assert r(N) == 1
scalar f2905 = r(mean)
display "sales_PA_2026-08 = " %20.6f f2905
* f2906 = cust_PA_2026-08; expected 5589846.0
quietly summarize value if role == "c_PA_2026-08"
assert r(N) == 1
scalar f2906 = r(mean)
display "cust_PA_2026-08 = " %20.6f f2906
* f2907 = mwh_PA_2026-08; expected 0.9108759060625283
scalar f2907 = f2905/f2906
display "mwh_PA_2026-08 = " %20.6f f2907
* f2908 = sales_PA_2026-09; expected 4372668.58
quietly summarize value if role == "s_PA_2026-09"
assert r(N) == 1
scalar f2908 = r(mean)
display "sales_PA_2026-09 = " %20.6f f2908
* f2909 = cust_PA_2026-09; expected 5545970.0
quietly summarize value if role == "c_PA_2026-09"
assert r(N) == 1
scalar f2909 = r(mean)
display "cust_PA_2026-09 = " %20.6f f2909
* f2910 = mwh_PA_2026-09; expected 0.7884407200183197
scalar f2910 = f2908/f2909
display "mwh_PA_2026-09 = " %20.6f f2910
* f2911 = sales_RI_2026-01; expected 295762.58
quietly summarize value if role == "s_RI_2026-01"
assert r(N) == 1
scalar f2911 = r(mean)
display "sales_RI_2026-01 = " %20.6f f2911
* f2912 = cust_RI_2026-01; expected 467257.0
quietly summarize value if role == "c_RI_2026-01"
assert r(N) == 1
scalar f2912 = r(mean)
display "cust_RI_2026-01 = " %20.6f f2912
* f2913 = mwh_RI_2026-01; expected 0.6329762421964786
scalar f2913 = f2911/f2912
display "mwh_RI_2026-01 = " %20.6f f2913
* f2914 = sales_RI_2026-02; expected 271667.4
quietly summarize value if role == "s_RI_2026-02"
assert r(N) == 1
scalar f2914 = r(mean)
display "sales_RI_2026-02 = " %20.6f f2914
* f2915 = cust_RI_2026-02; expected 467482.0
quietly summarize value if role == "c_RI_2026-02"
assert r(N) == 1
scalar f2915 = r(mean)
display "cust_RI_2026-02 = " %20.6f f2915
* f2916 = mwh_RI_2026-02; expected 0.5811291129925859
scalar f2916 = f2914/f2915
display "mwh_RI_2026-02 = " %20.6f f2916
* f2917 = sales_RI_2026-03; expected 245482.39
quietly summarize value if role == "s_RI_2026-03"
assert r(N) == 1
scalar f2917 = r(mean)
display "sales_RI_2026-03 = " %20.6f f2917
* f2918 = cust_RI_2026-03; expected 468893.0
quietly summarize value if role == "c_RI_2026-03"
assert r(N) == 1
scalar f2918 = r(mean)
display "cust_RI_2026-03 = " %20.6f f2918
* f2919 = mwh_RI_2026-03; expected 0.5235360519350897
scalar f2919 = f2917/f2918
display "mwh_RI_2026-03 = " %20.6f f2919
* f2920 = sales_RI_2026-04; expected 240736.58
quietly summarize value if role == "s_RI_2026-04"
assert r(N) == 1
scalar f2920 = r(mean)
display "sales_RI_2026-04 = " %20.6f f2920
* f2921 = cust_RI_2026-04; expected 469141.0
quietly summarize value if role == "c_RI_2026-04"
assert r(N) == 1
scalar f2921 = r(mean)
display "cust_RI_2026-04 = " %20.6f f2921
* f2922 = mwh_RI_2026-04; expected 0.5131433407014095
scalar f2922 = f2920/f2921
display "mwh_RI_2026-04 = " %20.6f f2922
* f2923 = sales_RI_2026-05; expected 237105.38
quietly summarize value if role == "s_RI_2026-05"
assert r(N) == 1
scalar f2923 = r(mean)
display "sales_RI_2026-05 = " %20.6f f2923
* f2924 = cust_RI_2026-05; expected 471353.0
quietly summarize value if role == "c_RI_2026-05"
assert r(N) == 1
scalar f2924 = r(mean)
display "cust_RI_2026-05 = " %20.6f f2924
* f2925 = mwh_RI_2026-05; expected 0.5030314435253409
scalar f2925 = f2923/f2924
display "mwh_RI_2026-05 = " %20.6f f2925
* f2926 = sales_RI_2026-06; expected 229235.49
quietly summarize value if role == "s_RI_2026-06"
assert r(N) == 1
scalar f2926 = r(mean)
display "sales_RI_2026-06 = " %20.6f f2926
* f2927 = cust_RI_2026-06; expected 473111.0
quietly summarize value if role == "c_RI_2026-06"
assert r(N) == 1
scalar f2927 = r(mean)
display "cust_RI_2026-06 = " %20.6f f2927
* f2928 = mwh_RI_2026-06; expected 0.4845279226228094
scalar f2928 = f2926/f2927
display "mwh_RI_2026-06 = " %20.6f f2928
* f2929 = sales_RI_2026-07; expected 361626.06
quietly summarize value if role == "s_RI_2026-07"
assert r(N) == 1
scalar f2929 = r(mean)
display "sales_RI_2026-07 = " %20.6f f2929
* f2930 = cust_RI_2026-07; expected 471815.0
quietly summarize value if role == "c_RI_2026-07"
assert r(N) == 1
scalar f2930 = r(mean)
display "cust_RI_2026-07 = " %20.6f f2930
* f2931 = mwh_RI_2026-07; expected 0.7664573190763329
scalar f2931 = f2929/f2930
display "mwh_RI_2026-07 = " %20.6f f2931
* f2932 = sales_RI_2026-08; expected 372538.62
quietly summarize value if role == "s_RI_2026-08"
assert r(N) == 1
scalar f2932 = r(mean)
display "sales_RI_2026-08 = " %20.6f f2932
* f2933 = cust_RI_2026-08; expected 596290.0
quietly summarize value if role == "c_RI_2026-08"
assert r(N) == 1
scalar f2933 = r(mean)
display "cust_RI_2026-08 = " %20.6f f2933
* f2934 = mwh_RI_2026-08; expected 0.6247608043066293
scalar f2934 = f2932/f2933
display "mwh_RI_2026-08 = " %20.6f f2934
* f2935 = sales_RI_2026-09; expected 246464.15
quietly summarize value if role == "s_RI_2026-09"
assert r(N) == 1
scalar f2935 = r(mean)
display "sales_RI_2026-09 = " %20.6f f2935
* f2936 = cust_RI_2026-09; expected 470560.0
quietly summarize value if role == "c_RI_2026-09"
assert r(N) == 1
scalar f2936 = r(mean)
display "cust_RI_2026-09 = " %20.6f f2936
* f2937 = mwh_RI_2026-09; expected 0.5237677448146889
scalar f2937 = f2935/f2936
display "mwh_RI_2026-09 = " %20.6f f2937
* f2938 = sales_SC_2026-01; expected 3399391.92
quietly summarize value if role == "s_SC_2026-01"
assert r(N) == 1
scalar f2938 = r(mean)
display "sales_SC_2026-01 = " %20.6f f2938
* f2939 = cust_SC_2026-01; expected 2650982.0
quietly summarize value if role == "c_SC_2026-01"
assert r(N) == 1
scalar f2939 = r(mean)
display "cust_SC_2026-01 = " %20.6f f2939
* f2940 = mwh_SC_2026-01; expected 1.282314221673327
scalar f2940 = f2938/f2939
display "mwh_SC_2026-01 = " %20.6f f2940
* f2941 = sales_SC_2026-02; expected 2998323.76
quietly summarize value if role == "s_SC_2026-02"
assert r(N) == 1
scalar f2941 = r(mean)
display "sales_SC_2026-02 = " %20.6f f2941
* f2942 = cust_SC_2026-02; expected 2644681.0
quietly summarize value if role == "c_SC_2026-02"
assert r(N) == 1
scalar f2942 = r(mean)
display "cust_SC_2026-02 = " %20.6f f2942
* f2943 = mwh_SC_2026-02; expected 1.1337184938372529
scalar f2943 = f2941/f2942
display "mwh_SC_2026-02 = " %20.6f f2943
* f2944 = sales_SC_2026-03; expected 2172005.73
quietly summarize value if role == "s_SC_2026-03"
assert r(N) == 1
scalar f2944 = r(mean)
display "sales_SC_2026-03 = " %20.6f f2944
* f2945 = cust_SC_2026-03; expected 2646919.0
quietly summarize value if role == "c_SC_2026-03"
assert r(N) == 1
scalar f2945 = r(mean)
display "cust_SC_2026-03 = " %20.6f f2945
* f2946 = mwh_SC_2026-03; expected 0.8205788427979851
scalar f2946 = f2944/f2945
display "mwh_SC_2026-03 = " %20.6f f2946
* f2947 = sales_SC_2026-04; expected 2049768.84
quietly summarize value if role == "s_SC_2026-04"
assert r(N) == 1
scalar f2947 = r(mean)
display "sales_SC_2026-04 = " %20.6f f2947
* f2948 = cust_SC_2026-04; expected 2663591.0
quietly summarize value if role == "c_SC_2026-04"
assert r(N) == 1
scalar f2948 = r(mean)
display "cust_SC_2026-04 = " %20.6f f2948
* f2949 = mwh_SC_2026-04; expected 0.7695508957644023
scalar f2949 = f2947/f2948
display "mwh_SC_2026-04 = " %20.6f f2949
* f2950 = sales_SC_2026-05; expected 2433298.32
quietly summarize value if role == "s_SC_2026-05"
assert r(N) == 1
scalar f2950 = r(mean)
display "sales_SC_2026-05 = " %20.6f f2950
* f2951 = cust_SC_2026-05; expected 2659204.0
quietly summarize value if role == "c_SC_2026-05"
assert r(N) == 1
scalar f2951 = r(mean)
display "cust_SC_2026-05 = " %20.6f f2951
* f2952 = mwh_SC_2026-05; expected 0.9150476307947791
scalar f2952 = f2950/f2951
display "mwh_SC_2026-05 = " %20.6f f2952
* f2953 = sales_SC_2026-06; expected 3185363.74
quietly summarize value if role == "s_SC_2026-06"
assert r(N) == 1
scalar f2953 = r(mean)
display "sales_SC_2026-06 = " %20.6f f2953
* f2954 = cust_SC_2026-06; expected 2664970.0
quietly summarize value if role == "c_SC_2026-06"
assert r(N) == 1
scalar f2954 = r(mean)
display "cust_SC_2026-06 = " %20.6f f2954
* f2955 = mwh_SC_2026-06; expected 1.195271894242712
scalar f2955 = f2953/f2954
display "mwh_SC_2026-06 = " %20.6f f2955
* f2956 = sales_SC_2026-07; expected 4003733.7
quietly summarize value if role == "s_SC_2026-07"
assert r(N) == 1
scalar f2956 = r(mean)
display "sales_SC_2026-07 = " %20.6f f2956
* f2957 = cust_SC_2026-07; expected 2670390.0
quietly summarize value if role == "c_SC_2026-07"
assert r(N) == 1
scalar f2957 = r(mean)
display "cust_SC_2026-07 = " %20.6f f2957
* f2958 = mwh_SC_2026-07; expected 1.4993067304775707
scalar f2958 = f2956/f2957
display "mwh_SC_2026-07 = " %20.6f f2958
* f2959 = sales_SC_2026-08; expected 3839106.81
quietly summarize value if role == "s_SC_2026-08"
assert r(N) == 1
scalar f2959 = r(mean)
display "sales_SC_2026-08 = " %20.6f f2959
* f2960 = cust_SC_2026-08; expected 2673519.0
quietly summarize value if role == "c_SC_2026-08"
assert r(N) == 1
scalar f2960 = r(mean)
display "cust_SC_2026-08 = " %20.6f f2960
* f2961 = mwh_SC_2026-08; expected 1.4359751361407942
scalar f2961 = f2959/f2960
display "mwh_SC_2026-08 = " %20.6f f2961
* f2962 = sales_SC_2026-09; expected 3294603.07
quietly summarize value if role == "s_SC_2026-09"
assert r(N) == 1
scalar f2962 = r(mean)
display "sales_SC_2026-09 = " %20.6f f2962
* f2963 = cust_SC_2026-09; expected 2670925.0
quietly summarize value if role == "c_SC_2026-09"
assert r(N) == 1
scalar f2963 = r(mean)
display "cust_SC_2026-09 = " %20.6f f2963
* f2964 = mwh_SC_2026-09; expected 1.2335063957243277
scalar f2964 = f2962/f2963
display "mwh_SC_2026-09 = " %20.6f f2964
* f2965 = sales_SD_2026-01; expected 566738.45
quietly summarize value if role == "s_SD_2026-01"
assert r(N) == 1
scalar f2965 = r(mean)
display "sales_SD_2026-01 = " %20.6f f2965
* f2966 = cust_SD_2026-01; expected 446662.0
quietly summarize value if role == "c_SD_2026-01"
assert r(N) == 1
scalar f2966 = r(mean)
display "cust_SD_2026-01 = " %20.6f f2966
* f2967 = mwh_SD_2026-01; expected 1.2688306818130934
scalar f2967 = f2965/f2966
display "mwh_SD_2026-01 = " %20.6f f2967
* f2968 = sales_SD_2026-02; expected 497799.48
quietly summarize value if role == "s_SD_2026-02"
assert r(N) == 1
scalar f2968 = r(mean)
display "sales_SD_2026-02 = " %20.6f f2968
* f2969 = cust_SD_2026-02; expected 447164.0
quietly summarize value if role == "c_SD_2026-02"
assert r(N) == 1
scalar f2969 = r(mean)
display "cust_SD_2026-02 = " %20.6f f2969
* f2970 = mwh_SD_2026-02; expected 1.1132369332057142
scalar f2970 = f2968/f2969
display "mwh_SD_2026-02 = " %20.6f f2970
* f2971 = sales_SD_2026-03; expected 450303.5
quietly summarize value if role == "s_SD_2026-03"
assert r(N) == 1
scalar f2971 = r(mean)
display "sales_SD_2026-03 = " %20.6f f2971
* f2972 = cust_SD_2026-03; expected 447761.0
quietly summarize value if role == "c_SD_2026-03"
assert r(N) == 1
scalar f2972 = r(mean)
display "cust_SD_2026-03 = " %20.6f f2972
* f2973 = mwh_SD_2026-03; expected 1.005678252460576
scalar f2973 = f2971/f2972
display "mwh_SD_2026-03 = " %20.6f f2973
* f2974 = sales_SD_2026-04; expected 396866.29
quietly summarize value if role == "s_SD_2026-04"
assert r(N) == 1
scalar f2974 = r(mean)
display "sales_SD_2026-04 = " %20.6f f2974
* f2975 = cust_SD_2026-04; expected 448216.0
quietly summarize value if role == "c_SD_2026-04"
assert r(N) == 1
scalar f2975 = r(mean)
display "cust_SD_2026-04 = " %20.6f f2975
* f2976 = mwh_SD_2026-04; expected 0.8854353481357202
scalar f2976 = f2974/f2975
display "mwh_SD_2026-04 = " %20.6f f2976
* f2977 = sales_SD_2026-05; expected 361363.97
quietly summarize value if role == "s_SD_2026-05"
assert r(N) == 1
scalar f2977 = r(mean)
display "sales_SD_2026-05 = " %20.6f f2977
* f2978 = cust_SD_2026-05; expected 448859.0
quietly summarize value if role == "c_SD_2026-05"
assert r(N) == 1
scalar f2978 = r(mean)
display "cust_SD_2026-05 = " %20.6f f2978
* f2979 = mwh_SD_2026-05; expected 0.8050723501144011
scalar f2979 = f2977/f2978
display "mwh_SD_2026-05 = " %20.6f f2979
* f2980 = sales_SD_2026-06; expected 389707.08
quietly summarize value if role == "s_SD_2026-06"
assert r(N) == 1
scalar f2980 = r(mean)
display "sales_SD_2026-06 = " %20.6f f2980
* f2981 = cust_SD_2026-06; expected 449162.0
quietly summarize value if role == "c_SD_2026-06"
assert r(N) == 1
scalar f2981 = r(mean)
display "cust_SD_2026-06 = " %20.6f f2981
* f2982 = mwh_SD_2026-06; expected 0.8676314559112303
scalar f2982 = f2980/f2981
display "mwh_SD_2026-06 = " %20.6f f2982
* f2983 = sales_SD_2026-07; expected 515321.43
quietly summarize value if role == "s_SD_2026-07"
assert r(N) == 1
scalar f2983 = r(mean)
display "sales_SD_2026-07 = " %20.6f f2983
* f2984 = cust_SD_2026-07; expected 449777.0
quietly summarize value if role == "c_SD_2026-07"
assert r(N) == 1
scalar f2984 = r(mean)
display "cust_SD_2026-07 = " %20.6f f2984
* f2985 = mwh_SD_2026-07; expected 1.1457265044677696
scalar f2985 = f2983/f2984
display "mwh_SD_2026-07 = " %20.6f f2985
* f2986 = sales_SD_2026-08; expected 475914.37
quietly summarize value if role == "s_SD_2026-08"
assert r(N) == 1
scalar f2986 = r(mean)
display "sales_SD_2026-08 = " %20.6f f2986
* f2987 = cust_SD_2026-08; expected 450304.0
quietly summarize value if role == "c_SD_2026-08"
assert r(N) == 1
scalar f2987 = r(mean)
display "cust_SD_2026-08 = " %20.6f f2987
* f2988 = mwh_SD_2026-08; expected 1.0568735121162591
scalar f2988 = f2986/f2987
display "mwh_SD_2026-08 = " %20.6f f2988
* f2989 = sales_SD_2026-09; expected 402681.18
quietly summarize value if role == "s_SD_2026-09"
assert r(N) == 1
scalar f2989 = r(mean)
display "sales_SD_2026-09 = " %20.6f f2989
* f2990 = cust_SD_2026-09; expected 450511.0
quietly summarize value if role == "c_SD_2026-09"
assert r(N) == 1
scalar f2990 = r(mean)
display "cust_SD_2026-09 = " %20.6f f2990
* f2991 = mwh_SD_2026-09; expected 0.8938320706930575
scalar f2991 = f2989/f2990
display "mwh_SD_2026-09 = " %20.6f f2991
* f2992 = sales_TN_2026-01; expected 4274763.62
quietly summarize value if role == "s_TN_2026-01"
assert r(N) == 1
scalar f2992 = r(mean)
display "sales_TN_2026-01 = " %20.6f f2992
* f2993 = cust_TN_2026-01; expected 3121216.0
quietly summarize value if role == "c_TN_2026-01"
assert r(N) == 1
scalar f2993 = r(mean)
display "cust_TN_2026-01 = " %20.6f f2993
* f2994 = mwh_TN_2026-01; expected 1.3695827587709406
scalar f2994 = f2992/f2993
display "mwh_TN_2026-01 = " %20.6f f2994
* f2995 = sales_TN_2026-02; expected 5032879.76
quietly summarize value if role == "s_TN_2026-02"
assert r(N) == 1
scalar f2995 = r(mean)
display "sales_TN_2026-02 = " %20.6f f2995
* f2996 = cust_TN_2026-02; expected 3141100.0
quietly summarize value if role == "c_TN_2026-02"
assert r(N) == 1
scalar f2996 = r(mean)
display "cust_TN_2026-02 = " %20.6f f2996
* f2997 = mwh_TN_2026-02; expected 1.6022666454426793
scalar f2997 = f2995/f2996
display "mwh_TN_2026-02 = " %20.6f f2997
* f2998 = sales_TN_2026-03; expected 3100054.96
quietly summarize value if role == "s_TN_2026-03"
assert r(N) == 1
scalar f2998 = r(mean)
display "sales_TN_2026-03 = " %20.6f f2998
* f2999 = cust_TN_2026-03; expected 3140004.0
quietly summarize value if role == "c_TN_2026-03"
assert r(N) == 1
scalar f2999 = r(mean)
display "cust_TN_2026-03 = " %20.6f f2999
* f3000 = mwh_TN_2026-03; expected 0.9872773920033223
scalar f3000 = f2998/f2999
display "mwh_TN_2026-03 = " %20.6f f3000
* f3001 = sales_TN_2026-04; expected 2883146.67
quietly summarize value if role == "s_TN_2026-04"
assert r(N) == 1
scalar f3001 = r(mean)
display "sales_TN_2026-04 = " %20.6f f3001
* f3002 = cust_TN_2026-04; expected 3143230.0
quietly summarize value if role == "c_TN_2026-04"
assert r(N) == 1
scalar f3002 = r(mean)
display "cust_TN_2026-04 = " %20.6f f3002
* f3003 = mwh_TN_2026-04; expected 0.9172560296255762
scalar f3003 = f3001/f3002
display "mwh_TN_2026-04 = " %20.6f f3003
* f3004 = sales_TN_2026-05; expected 2819956.64
quietly summarize value if role == "s_TN_2026-05"
assert r(N) == 1
scalar f3004 = r(mean)
display "sales_TN_2026-05 = " %20.6f f3004
* f3005 = cust_TN_2026-05; expected 3147828.0
quietly summarize value if role == "c_TN_2026-05"
assert r(N) == 1
scalar f3005 = r(mean)
display "cust_TN_2026-05 = " %20.6f f3005
* f3006 = mwh_TN_2026-05; expected 0.8958420345711392
scalar f3006 = f3004/f3005
display "mwh_TN_2026-05 = " %20.6f f3006
* f3007 = sales_TN_2026-06; expected 3773460.23
quietly summarize value if role == "s_TN_2026-06"
assert r(N) == 1
scalar f3007 = r(mean)
display "sales_TN_2026-06 = " %20.6f f3007
* f3008 = cust_TN_2026-06; expected 3156051.0
quietly summarize value if role == "c_TN_2026-06"
assert r(N) == 1
scalar f3008 = r(mean)
display "cust_TN_2026-06 = " %20.6f f3008
* f3009 = mwh_TN_2026-06; expected 1.1956271397388698
scalar f3009 = f3007/f3008
display "mwh_TN_2026-06 = " %20.6f f3009
* f3010 = sales_TN_2026-07; expected 4719745.96
quietly summarize value if role == "s_TN_2026-07"
assert r(N) == 1
scalar f3010 = r(mean)
display "sales_TN_2026-07 = " %20.6f f3010
* f3011 = cust_TN_2026-07; expected 3159769.0
quietly summarize value if role == "c_TN_2026-07"
assert r(N) == 1
scalar f3011 = r(mean)
display "cust_TN_2026-07 = " %20.6f f3011
* f3012 = mwh_TN_2026-07; expected 1.4936996850086193
scalar f3012 = f3010/f3011
display "mwh_TN_2026-07 = " %20.6f f3012
* f3013 = sales_TN_2026-08; expected 4840084.79
quietly summarize value if role == "s_TN_2026-08"
assert r(N) == 1
scalar f3013 = r(mean)
display "sales_TN_2026-08 = " %20.6f f3013
* f3014 = cust_TN_2026-08; expected 3159497.0
quietly summarize value if role == "c_TN_2026-08"
assert r(N) == 1
scalar f3014 = r(mean)
display "cust_TN_2026-08 = " %20.6f f3014
* f3015 = mwh_TN_2026-08; expected 1.5319162480610047
scalar f3015 = f3013/f3014
display "mwh_TN_2026-08 = " %20.6f f3015
* f3016 = sales_TN_2026-09; expected 4863143.95
quietly summarize value if role == "s_TN_2026-09"
assert r(N) == 1
scalar f3016 = r(mean)
display "sales_TN_2026-09 = " %20.6f f3016
* f3017 = cust_TN_2026-09; expected 3159676.0
quietly summarize value if role == "c_TN_2026-09"
assert r(N) == 1
scalar f3017 = r(mean)
display "cust_TN_2026-09 = " %20.6f f3017
* f3018 = mwh_TN_2026-09; expected 1.5391274136968474
scalar f3018 = f3016/f3017
display "mwh_TN_2026-09 = " %20.6f f3018
* f3019 = sales_TX_2026-01; expected 13959803.28
quietly summarize value if role == "s_TX_2026-01"
assert r(N) == 1
scalar f3019 = r(mean)
display "sales_TX_2026-01 = " %20.6f f3019
* f3020 = cust_TX_2026-01; expected 12847326.0
quietly summarize value if role == "c_TX_2026-01"
assert r(N) == 1
scalar f3020 = r(mean)
display "cust_TX_2026-01 = " %20.6f f3020
* f3021 = mwh_TX_2026-01; expected 1.0865921266417617
scalar f3021 = f3019/f3020
display "mwh_TX_2026-01 = " %20.6f f3021
* f3022 = sales_TX_2026-02; expected 11794349.44
quietly summarize value if role == "s_TX_2026-02"
assert r(N) == 1
scalar f3022 = r(mean)
display "sales_TX_2026-02 = " %20.6f f3022
* f3023 = cust_TX_2026-02; expected 12790569.0
quietly summarize value if role == "c_TX_2026-02"
assert r(N) == 1
scalar f3023 = r(mean)
display "cust_TX_2026-02 = " %20.6f f3023
* f3024 = mwh_TX_2026-02; expected 0.9221129599472861
scalar f3024 = f3022/f3023
display "mwh_TX_2026-02 = " %20.6f f3024
* f3025 = sales_TX_2026-03; expected 10559254.81
quietly summarize value if role == "s_TX_2026-03"
assert r(N) == 1
scalar f3025 = r(mean)
display "sales_TX_2026-03 = " %20.6f f3025
* f3026 = cust_TX_2026-03; expected 12856460.0
quietly summarize value if role == "c_TX_2026-03"
assert r(N) == 1
scalar f3026 = r(mean)
display "cust_TX_2026-03 = " %20.6f f3026
* f3027 = mwh_TX_2026-03; expected 0.8213189952755269
scalar f3027 = f3025/f3026
display "mwh_TX_2026-03 = " %20.6f f3027
* f3028 = sales_TX_2026-04; expected 10918543.39
quietly summarize value if role == "s_TX_2026-04"
assert r(N) == 1
scalar f3028 = r(mean)
display "sales_TX_2026-04 = " %20.6f f3028
* f3029 = cust_TX_2026-04; expected 12852695.0
quietly summarize value if role == "c_TX_2026-04"
assert r(N) == 1
scalar f3029 = r(mean)
display "cust_TX_2026-04 = " %20.6f f3029
* f3030 = mwh_TX_2026-04; expected 0.8495139260676458
scalar f3030 = f3028/f3029
display "mwh_TX_2026-04 = " %20.6f f3030
* f3031 = sales_TX_2026-05; expected 12808674.78
quietly summarize value if role == "s_TX_2026-05"
assert r(N) == 1
scalar f3031 = r(mean)
display "sales_TX_2026-05 = " %20.6f f3031
* f3032 = cust_TX_2026-05; expected 12873994.0
quietly summarize value if role == "c_TX_2026-05"
assert r(N) == 1
scalar f3032 = r(mean)
display "cust_TX_2026-05 = " %20.6f f3032
* f3033 = mwh_TX_2026-05; expected 0.9949262660833925
scalar f3033 = f3031/f3032
display "mwh_TX_2026-05 = " %20.6f f3033
* f3034 = sales_TX_2026-06; expected 16958455.87
quietly summarize value if role == "s_TX_2026-06"
assert r(N) == 1
scalar f3034 = r(mean)
display "sales_TX_2026-06 = " %20.6f f3034
* f3035 = cust_TX_2026-06; expected 12936492.0
quietly summarize value if role == "c_TX_2026-06"
assert r(N) == 1
scalar f3035 = r(mean)
display "cust_TX_2026-06 = " %20.6f f3035
* f3036 = mwh_TX_2026-06; expected 1.3109006576125892
scalar f3036 = f3034/f3035
display "mwh_TX_2026-06 = " %20.6f f3036
* f3037 = sales_TX_2026-07; expected 20488706.25
quietly summarize value if role == "s_TX_2026-07"
assert r(N) == 1
scalar f3037 = r(mean)
display "sales_TX_2026-07 = " %20.6f f3037
* f3038 = cust_TX_2026-07; expected 12944056.0
quietly summarize value if role == "c_TX_2026-07"
assert r(N) == 1
scalar f3038 = r(mean)
display "cust_TX_2026-07 = " %20.6f f3038
* f3039 = mwh_TX_2026-07; expected 1.5828660081507682
scalar f3039 = f3037/f3038
display "mwh_TX_2026-07 = " %20.6f f3039
* f3040 = sales_TX_2026-08; expected 21667807.99
quietly summarize value if role == "s_TX_2026-08"
assert r(N) == 1
scalar f3040 = r(mean)
display "sales_TX_2026-08 = " %20.6f f3040
* f3041 = cust_TX_2026-08; expected 12977001.0
quietly summarize value if role == "c_TX_2026-08"
assert r(N) == 1
scalar f3041 = r(mean)
display "cust_TX_2026-08 = " %20.6f f3041
* f3042 = mwh_TX_2026-08; expected 1.6697084318634172
scalar f3042 = f3040/f3041
display "mwh_TX_2026-08 = " %20.6f f3042
* f3043 = sales_TX_2026-09; expected 19809203.38
quietly summarize value if role == "s_TX_2026-09"
assert r(N) == 1
scalar f3043 = r(mean)
display "sales_TX_2026-09 = " %20.6f f3043
* f3044 = cust_TX_2026-09; expected 12950697.0
quietly summarize value if role == "c_TX_2026-09"
assert r(N) == 1
scalar f3044 = r(mean)
display "cust_TX_2026-09 = " %20.6f f3044
* f3045 = mwh_TX_2026-09; expected 1.5295858886977278
scalar f3045 = f3043/f3044
display "mwh_TX_2026-09 = " %20.6f f3045
* f3046 = sales_UT_2026-01; expected 957652.17
quietly summarize value if role == "s_UT_2026-01"
assert r(N) == 1
scalar f3046 = r(mean)
display "sales_UT_2026-01 = " %20.6f f3046
* f3047 = cust_UT_2026-01; expected 1275269.0
quietly summarize value if role == "c_UT_2026-01"
assert r(N) == 1
scalar f3047 = r(mean)
display "cust_UT_2026-01 = " %20.6f f3047
* f3048 = mwh_UT_2026-01; expected 0.7509413072849729
scalar f3048 = f3046/f3047
display "mwh_UT_2026-01 = " %20.6f f3048
* f3049 = sales_UT_2026-02; expected 800129.04
quietly summarize value if role == "s_UT_2026-02"
assert r(N) == 1
scalar f3049 = r(mean)
display "sales_UT_2026-02 = " %20.6f f3049
* f3050 = cust_UT_2026-02; expected 1277425.0
quietly summarize value if role == "c_UT_2026-02"
assert r(N) == 1
scalar f3050 = r(mean)
display "cust_UT_2026-02 = " %20.6f f3050
* f3051 = mwh_UT_2026-02; expected 0.6263608744153277
scalar f3051 = f3049/f3050
display "mwh_UT_2026-02 = " %20.6f f3051
* f3052 = sales_UT_2026-03; expected 805883.63
quietly summarize value if role == "s_UT_2026-03"
assert r(N) == 1
scalar f3052 = r(mean)
display "sales_UT_2026-03 = " %20.6f f3052
* f3053 = cust_UT_2026-03; expected 1279110.0
quietly summarize value if role == "c_UT_2026-03"
assert r(N) == 1
scalar f3053 = r(mean)
display "cust_UT_2026-03 = " %20.6f f3053
* f3054 = mwh_UT_2026-03; expected 0.6300346569098827
scalar f3054 = f3052/f3053
display "mwh_UT_2026-03 = " %20.6f f3054
* f3055 = sales_UT_2026-04; expected 761945.16
quietly summarize value if role == "s_UT_2026-04"
assert r(N) == 1
scalar f3055 = r(mean)
display "sales_UT_2026-04 = " %20.6f f3055
* f3056 = cust_UT_2026-04; expected 1285503.0
quietly summarize value if role == "c_UT_2026-04"
assert r(N) == 1
scalar f3056 = r(mean)
display "cust_UT_2026-04 = " %20.6f f3056
* f3057 = mwh_UT_2026-04; expected 0.5927214172195631
scalar f3057 = f3055/f3056
display "mwh_UT_2026-04 = " %20.6f f3057
* f3058 = sales_UT_2026-05; expected 863541.62
quietly summarize value if role == "s_UT_2026-05"
assert r(N) == 1
scalar f3058 = r(mean)
display "sales_UT_2026-05 = " %20.6f f3058
* f3059 = cust_UT_2026-05; expected 1281310.0
quietly summarize value if role == "c_UT_2026-05"
assert r(N) == 1
scalar f3059 = r(mean)
display "cust_UT_2026-05 = " %20.6f f3059
* f3060 = mwh_UT_2026-05; expected 0.6739521427289259
scalar f3060 = f3058/f3059
display "mwh_UT_2026-05 = " %20.6f f3060
* f3061 = sales_UT_2026-06; expected 1153453.4
quietly summarize value if role == "s_UT_2026-06"
assert r(N) == 1
scalar f3061 = r(mean)
display "sales_UT_2026-06 = " %20.6f f3061
* f3062 = cust_UT_2026-06; expected 1282276.0
quietly summarize value if role == "c_UT_2026-06"
assert r(N) == 1
scalar f3062 = r(mean)
display "cust_UT_2026-06 = " %20.6f f3062
* f3063 = mwh_UT_2026-06; expected 0.8995359813331918
scalar f3063 = f3061/f3062
display "mwh_UT_2026-06 = " %20.6f f3063
* f3064 = sales_UT_2026-07; expected 1658262.63
quietly summarize value if role == "s_UT_2026-07"
assert r(N) == 1
scalar f3064 = r(mean)
display "sales_UT_2026-07 = " %20.6f f3064
* f3065 = cust_UT_2026-07; expected 1283692.0
quietly summarize value if role == "c_UT_2026-07"
assert r(N) == 1
scalar f3065 = r(mean)
display "cust_UT_2026-07 = " %20.6f f3065
* f3066 = mwh_UT_2026-07; expected 1.291791668094839
scalar f3066 = f3064/f3065
display "mwh_UT_2026-07 = " %20.6f f3066
* f3067 = sales_UT_2026-08; expected 1581839.24
quietly summarize value if role == "s_UT_2026-08"
assert r(N) == 1
scalar f3067 = r(mean)
display "sales_UT_2026-08 = " %20.6f f3067
* f3068 = cust_UT_2026-08; expected 1285592.0
quietly summarize value if role == "c_UT_2026-08"
assert r(N) == 1
scalar f3068 = r(mean)
display "cust_UT_2026-08 = " %20.6f f3068
* f3069 = mwh_UT_2026-08; expected 1.2304364370655698
scalar f3069 = f3067/f3068
display "mwh_UT_2026-08 = " %20.6f f3069
* f3070 = sales_UT_2026-09; expected 1146772.13
quietly summarize value if role == "s_UT_2026-09"
assert r(N) == 1
scalar f3070 = r(mean)
display "sales_UT_2026-09 = " %20.6f f3070
* f3071 = cust_UT_2026-09; expected 1291002.0
quietly summarize value if role == "c_UT_2026-09"
assert r(N) == 1
scalar f3071 = r(mean)
display "cust_UT_2026-09 = " %20.6f f3071
* f3072 = mwh_UT_2026-09; expected 0.8882806765597574
scalar f3072 = f3070/f3071
display "mwh_UT_2026-09 = " %20.6f f3072
* f3073 = sales_VA_2026-01; expected 5599599.34
quietly summarize value if role == "s_VA_2026-01"
assert r(N) == 1
scalar f3073 = r(mean)
display "sales_VA_2026-01 = " %20.6f f3073
* f3074 = cust_VA_2026-01; expected 3710267.0
quietly summarize value if role == "c_VA_2026-01"
assert r(N) == 1
scalar f3074 = r(mean)
display "cust_VA_2026-01 = " %20.6f f3074
* f3075 = mwh_VA_2026-01; expected 1.509217352821239
scalar f3075 = f3073/f3074
display "mwh_VA_2026-01 = " %20.6f f3075
* f3076 = sales_VA_2026-02; expected 4867218.14
quietly summarize value if role == "s_VA_2026-02"
assert r(N) == 1
scalar f3076 = r(mean)
display "sales_VA_2026-02 = " %20.6f f3076
* f3077 = cust_VA_2026-02; expected 3711670.0
quietly summarize value if role == "c_VA_2026-02"
assert r(N) == 1
scalar f3077 = r(mean)
display "cust_VA_2026-02 = " %20.6f f3077
* f3078 = mwh_VA_2026-02; expected 1.3113283616269764
scalar f3078 = f3076/f3077
display "mwh_VA_2026-02 = " %20.6f f3078
* f3079 = sales_VA_2026-03; expected 3361054.41
quietly summarize value if role == "s_VA_2026-03"
assert r(N) == 1
scalar f3079 = r(mean)
display "sales_VA_2026-03 = " %20.6f f3079
* f3080 = cust_VA_2026-03; expected 3714714.0
quietly summarize value if role == "c_VA_2026-03"
assert r(N) == 1
scalar f3080 = r(mean)
display "cust_VA_2026-03 = " %20.6f f3080
* f3081 = mwh_VA_2026-03; expected 0.9047949344148702
scalar f3081 = f3079/f3080
display "mwh_VA_2026-03 = " %20.6f f3081
* f3082 = sales_VA_2026-04; expected 2778821.55
quietly summarize value if role == "s_VA_2026-04"
assert r(N) == 1
scalar f3082 = r(mean)
display "sales_VA_2026-04 = " %20.6f f3082
* f3083 = cust_VA_2026-04; expected 3715962.0
quietly summarize value if role == "c_VA_2026-04"
assert r(N) == 1
scalar f3083 = r(mean)
display "cust_VA_2026-04 = " %20.6f f3083
* f3084 = mwh_VA_2026-04; expected 0.7478067725127436
scalar f3084 = f3082/f3083
display "mwh_VA_2026-04 = " %20.6f f3084
* f3085 = sales_VA_2026-05; expected 3080019.83
quietly summarize value if role == "s_VA_2026-05"
assert r(N) == 1
scalar f3085 = r(mean)
display "sales_VA_2026-05 = " %20.6f f3085
* f3086 = cust_VA_2026-05; expected 3717653.0
quietly summarize value if role == "c_VA_2026-05"
assert r(N) == 1
scalar f3086 = r(mean)
display "cust_VA_2026-05 = " %20.6f f3086
* f3087 = mwh_VA_2026-05; expected 0.8284850226742517
scalar f3087 = f3085/f3086
display "mwh_VA_2026-05 = " %20.6f f3087
* f3088 = sales_VA_2026-06; expected 4002477.31
quietly summarize value if role == "s_VA_2026-06"
assert r(N) == 1
scalar f3088 = r(mean)
display "sales_VA_2026-06 = " %20.6f f3088
* f3089 = cust_VA_2026-06; expected 3721460.0
quietly summarize value if role == "c_VA_2026-06"
assert r(N) == 1
scalar f3089 = r(mean)
display "cust_VA_2026-06 = " %20.6f f3089
* f3090 = mwh_VA_2026-06; expected 1.075512650948821
scalar f3090 = f3088/f3089
display "mwh_VA_2026-06 = " %20.6f f3090
* f3091 = sales_VA_2026-07; expected 4841453.65
quietly summarize value if role == "s_VA_2026-07"
assert r(N) == 1
scalar f3091 = r(mean)
display "sales_VA_2026-07 = " %20.6f f3091
* f3092 = cust_VA_2026-07; expected 3725797.0
quietly summarize value if role == "c_VA_2026-07"
assert r(N) == 1
scalar f3092 = r(mean)
display "cust_VA_2026-07 = " %20.6f f3092
* f3093 = mwh_VA_2026-07; expected 1.299441072608089
scalar f3093 = f3091/f3092
display "mwh_VA_2026-07 = " %20.6f f3093
* f3094 = sales_VA_2026-08; expected 4645163.79
quietly summarize value if role == "s_VA_2026-08"
assert r(N) == 1
scalar f3094 = r(mean)
display "sales_VA_2026-08 = " %20.6f f3094
* f3095 = cust_VA_2026-08; expected 3728677.0
quietly summarize value if role == "c_VA_2026-08"
assert r(N) == 1
scalar f3095 = r(mean)
display "cust_VA_2026-08 = " %20.6f f3095
* f3096 = mwh_VA_2026-08; expected 1.2457940953319369
scalar f3096 = f3094/f3095
display "mwh_VA_2026-08 = " %20.6f f3096
* f3097 = sales_VA_2026-09; expected 3812109.46
quietly summarize value if role == "s_VA_2026-09"
assert r(N) == 1
scalar f3097 = r(mean)
display "sales_VA_2026-09 = " %20.6f f3097
* f3098 = cust_VA_2026-09; expected 3725592.0
quietly summarize value if role == "c_VA_2026-09"
assert r(N) == 1
scalar f3098 = r(mean)
display "cust_VA_2026-09 = " %20.6f f3098
* f3099 = mwh_VA_2026-09; expected 1.0232224730995771
scalar f3099 = f3097/f3098
display "mwh_VA_2026-09 = " %20.6f f3099
* f3100 = sales_VT_2026-01; expected 246627.52
quietly summarize value if role == "s_VT_2026-01"
assert r(N) == 1
scalar f3100 = r(mean)
display "sales_VT_2026-01 = " %20.6f f3100
* f3101 = cust_VT_2026-01; expected 312241.0
quietly summarize value if role == "c_VT_2026-01"
assert r(N) == 1
scalar f3101 = r(mean)
display "cust_VT_2026-01 = " %20.6f f3101
* f3102 = mwh_VT_2026-01; expected 0.7898627022075896
scalar f3102 = f3100/f3101
display "mwh_VT_2026-01 = " %20.6f f3102
* f3103 = sales_VT_2026-02; expected 219932.73
quietly summarize value if role == "s_VT_2026-02"
assert r(N) == 1
scalar f3103 = r(mean)
display "sales_VT_2026-02 = " %20.6f f3103
* f3104 = cust_VT_2026-02; expected 312122.0
quietly summarize value if role == "c_VT_2026-02"
assert r(N) == 1
scalar f3104 = r(mean)
display "cust_VT_2026-02 = " %20.6f f3104
* f3105 = mwh_VT_2026-02; expected 0.7046370649938165
scalar f3105 = f3103/f3104
display "mwh_VT_2026-02 = " %20.6f f3105
* f3106 = sales_VT_2026-03; expected 193432.64
quietly summarize value if role == "s_VT_2026-03"
assert r(N) == 1
scalar f3106 = r(mean)
display "sales_VT_2026-03 = " %20.6f f3106
* f3107 = cust_VT_2026-03; expected 312425.0
quietly summarize value if role == "c_VT_2026-03"
assert r(N) == 1
scalar f3107 = r(mean)
display "cust_VT_2026-03 = " %20.6f f3107
* f3108 = mwh_VT_2026-03; expected 0.6191330399295831
scalar f3108 = f3106/f3107
display "mwh_VT_2026-03 = " %20.6f f3108
* f3109 = sales_VT_2026-04; expected 153168.69
quietly summarize value if role == "s_VT_2026-04"
assert r(N) == 1
scalar f3109 = r(mean)
display "sales_VT_2026-04 = " %20.6f f3109
* f3110 = cust_VT_2026-04; expected 313116.0
quietly summarize value if role == "c_VT_2026-04"
assert r(N) == 1
scalar f3110 = r(mean)
display "cust_VT_2026-04 = " %20.6f f3110
* f3111 = mwh_VT_2026-04; expected 0.48917554516537004
scalar f3111 = f3109/f3110
display "mwh_VT_2026-04 = " %20.6f f3111
* f3112 = sales_VT_2026-05; expected 151174.46
quietly summarize value if role == "s_VT_2026-05"
assert r(N) == 1
scalar f3112 = r(mean)
display "sales_VT_2026-05 = " %20.6f f3112
* f3113 = cust_VT_2026-05; expected 313825.0
quietly summarize value if role == "c_VT_2026-05"
assert r(N) == 1
scalar f3113 = r(mean)
display "cust_VT_2026-05 = " %20.6f f3113
* f3114 = mwh_VT_2026-05; expected 0.4817157970206325
scalar f3114 = f3112/f3113
display "mwh_VT_2026-05 = " %20.6f f3114
* f3115 = sales_VT_2026-06; expected 160597.5
quietly summarize value if role == "s_VT_2026-06"
assert r(N) == 1
scalar f3115 = r(mean)
display "sales_VT_2026-06 = " %20.6f f3115
* f3116 = cust_VT_2026-06; expected 315178.0
quietly summarize value if role == "c_VT_2026-06"
assert r(N) == 1
scalar f3116 = r(mean)
display "cust_VT_2026-06 = " %20.6f f3116
* f3117 = mwh_VT_2026-06; expected 0.5095453997423678
scalar f3117 = f3115/f3116
display "mwh_VT_2026-06 = " %20.6f f3117
* f3118 = sales_VT_2026-07; expected 194017.84
quietly summarize value if role == "s_VT_2026-07"
assert r(N) == 1
scalar f3118 = r(mean)
display "sales_VT_2026-07 = " %20.6f f3118
* f3119 = cust_VT_2026-07; expected 314497.0
quietly summarize value if role == "c_VT_2026-07"
assert r(N) == 1
scalar f3119 = r(mean)
display "cust_VT_2026-07 = " %20.6f f3119
* f3120 = mwh_VT_2026-07; expected 0.6169147559436179
scalar f3120 = f3118/f3119
display "mwh_VT_2026-07 = " %20.6f f3120
* f3121 = sales_VT_2026-08; expected 187367.22
quietly summarize value if role == "s_VT_2026-08"
assert r(N) == 1
scalar f3121 = r(mean)
display "sales_VT_2026-08 = " %20.6f f3121
* f3122 = cust_VT_2026-08; expected 314483.0
quietly summarize value if role == "c_VT_2026-08"
assert r(N) == 1
scalar f3122 = r(mean)
display "cust_VT_2026-08 = " %20.6f f3122
* f3123 = mwh_VT_2026-08; expected 0.5957944308595378
scalar f3123 = f3121/f3122
display "mwh_VT_2026-08 = " %20.6f f3123
* f3124 = sales_VT_2026-09; expected 154996.09
quietly summarize value if role == "s_VT_2026-09"
assert r(N) == 1
scalar f3124 = r(mean)
display "sales_VT_2026-09 = " %20.6f f3124
* f3125 = cust_VT_2026-09; expected 314416.0
quietly summarize value if role == "c_VT_2026-09"
assert r(N) == 1
scalar f3125 = r(mean)
display "cust_VT_2026-09 = " %20.6f f3125
* f3126 = mwh_VT_2026-09; expected 0.4929650208640782
scalar f3126 = f3124/f3125
display "mwh_VT_2026-09 = " %20.6f f3126
* f3127 = sales_WA_2026-01; expected 4336157.67
quietly summarize value if role == "s_WA_2026-01"
assert r(N) == 1
scalar f3127 = r(mean)
display "sales_WA_2026-01 = " %20.6f f3127
* f3128 = cust_WA_2026-01; expected 3415723.0
quietly summarize value if role == "c_WA_2026-01"
assert r(N) == 1
scalar f3128 = r(mean)
display "cust_WA_2026-01 = " %20.6f f3128
* f3129 = mwh_WA_2026-01; expected 1.2694699394535212
scalar f3129 = f3127/f3128
display "mwh_WA_2026-01 = " %20.6f f3129
* f3130 = sales_WA_2026-02; expected 3727264.94
quietly summarize value if role == "s_WA_2026-02"
assert r(N) == 1
scalar f3130 = r(mean)
display "sales_WA_2026-02 = " %20.6f f3130
* f3131 = cust_WA_2026-02; expected 3424466.0
quietly summarize value if role == "c_WA_2026-02"
assert r(N) == 1
scalar f3131 = r(mean)
display "cust_WA_2026-02 = " %20.6f f3131
* f3132 = mwh_WA_2026-02; expected 1.0884222357588016
scalar f3132 = f3130/f3131
display "mwh_WA_2026-02 = " %20.6f f3132
* f3133 = sales_WA_2026-03; expected 3752755.06
quietly summarize value if role == "s_WA_2026-03"
assert r(N) == 1
scalar f3133 = r(mean)
display "sales_WA_2026-03 = " %20.6f f3133
* f3134 = cust_WA_2026-03; expected 3435981.0
quietly summarize value if role == "c_WA_2026-03"
assert r(N) == 1
scalar f3134 = r(mean)
display "cust_WA_2026-03 = " %20.6f f3134
* f3135 = mwh_WA_2026-03; expected 1.0921931931521158
scalar f3135 = f3133/f3134
display "mwh_WA_2026-03 = " %20.6f f3135
* f3136 = sales_WA_2026-04; expected 3130115.46
quietly summarize value if role == "s_WA_2026-04"
assert r(N) == 1
scalar f3136 = r(mean)
display "sales_WA_2026-04 = " %20.6f f3136
* f3137 = cust_WA_2026-04; expected 3437944.0
quietly summarize value if role == "c_WA_2026-04"
assert r(N) == 1
scalar f3137 = r(mean)
display "cust_WA_2026-04 = " %20.6f f3137
* f3138 = mwh_WA_2026-04; expected 0.9104614443981636
scalar f3138 = f3136/f3137
display "mwh_WA_2026-04 = " %20.6f f3138
* f3139 = sales_WA_2026-05; expected 2588472.85
quietly summarize value if role == "s_WA_2026-05"
assert r(N) == 1
scalar f3139 = r(mean)
display "sales_WA_2026-05 = " %20.6f f3139
* f3140 = cust_WA_2026-05; expected 3424166.0
quietly summarize value if role == "c_WA_2026-05"
assert r(N) == 1
scalar f3140 = r(mean)
display "cust_WA_2026-05 = " %20.6f f3140
* f3141 = mwh_WA_2026-05; expected 0.7559425711253485
scalar f3141 = f3139/f3140
display "mwh_WA_2026-05 = " %20.6f f3141
* f3142 = sales_WA_2026-06; expected 2616440.47
quietly summarize value if role == "s_WA_2026-06"
assert r(N) == 1
scalar f3142 = r(mean)
display "sales_WA_2026-06 = " %20.6f f3142
* f3143 = cust_WA_2026-06; expected 3434989.0
quietly summarize value if role == "c_WA_2026-06"
assert r(N) == 1
scalar f3143 = r(mean)
display "cust_WA_2026-06 = " %20.6f f3143
* f3144 = mwh_WA_2026-06; expected 0.7617027216098801
scalar f3144 = f3142/f3143
display "mwh_WA_2026-06 = " %20.6f f3144
* f3145 = sales_WA_2026-07; expected 2947432.37
quietly summarize value if role == "s_WA_2026-07"
assert r(N) == 1
scalar f3145 = r(mean)
display "sales_WA_2026-07 = " %20.6f f3145
* f3146 = cust_WA_2026-07; expected 3444957.0
quietly summarize value if role == "c_WA_2026-07"
assert r(N) == 1
scalar f3146 = r(mean)
display "cust_WA_2026-07 = " %20.6f f3146
* f3147 = mwh_WA_2026-07; expected 0.8555788562818056
scalar f3147 = f3145/f3146
display "mwh_WA_2026-07 = " %20.6f f3147
* f3148 = sales_WA_2026-08; expected 2818039.02
quietly summarize value if role == "s_WA_2026-08"
assert r(N) == 1
scalar f3148 = r(mean)
display "sales_WA_2026-08 = " %20.6f f3148
* f3149 = cust_WA_2026-08; expected 3440034.0
quietly summarize value if role == "c_WA_2026-08"
assert r(N) == 1
scalar f3149 = r(mean)
display "cust_WA_2026-08 = " %20.6f f3149
* f3150 = mwh_WA_2026-08; expected 0.8191892928965238
scalar f3150 = f3148/f3149
display "mwh_WA_2026-08 = " %20.6f f3150
* f3151 = sales_WA_2026-09; expected 2455383.48
quietly summarize value if role == "s_WA_2026-09"
assert r(N) == 1
scalar f3151 = r(mean)
display "sales_WA_2026-09 = " %20.6f f3151
* f3152 = cust_WA_2026-09; expected 3442883.0
quietly summarize value if role == "c_WA_2026-09"
assert r(N) == 1
scalar f3152 = r(mean)
display "cust_WA_2026-09 = " %20.6f f3152
* f3153 = mwh_WA_2026-09; expected 0.7131765674290994
scalar f3153 = f3151/f3152
display "mwh_WA_2026-09 = " %20.6f f3153
* f3154 = sales_WI_2026-01; expected 2276639.91
quietly summarize value if role == "s_WI_2026-01"
assert r(N) == 1
scalar f3154 = r(mean)
display "sales_WI_2026-01 = " %20.6f f3154
* f3155 = cust_WI_2026-01; expected 2899638.0
quietly summarize value if role == "c_WI_2026-01"
assert r(N) == 1
scalar f3155 = r(mean)
display "cust_WI_2026-01 = " %20.6f f3155
* f3156 = mwh_WI_2026-01; expected 0.7851462527391351
scalar f3156 = f3154/f3155
display "mwh_WI_2026-01 = " %20.6f f3156
* f3157 = sales_WI_2026-02; expected 1844317.99
quietly summarize value if role == "s_WI_2026-02"
assert r(N) == 1
scalar f3157 = r(mean)
display "sales_WI_2026-02 = " %20.6f f3157
* f3158 = cust_WI_2026-02; expected 2882154.0
quietly summarize value if role == "c_WI_2026-02"
assert r(N) == 1
scalar f3158 = r(mean)
display "cust_WI_2026-02 = " %20.6f f3158
* f3159 = mwh_WI_2026-02; expected 0.6399095919232629
scalar f3159 = f3157/f3158
display "mwh_WI_2026-02 = " %20.6f f3159
* f3160 = sales_WI_2026-03; expected 1807929.0
quietly summarize value if role == "s_WI_2026-03"
assert r(N) == 1
scalar f3160 = r(mean)
display "sales_WI_2026-03 = " %20.6f f3160
* f3161 = cust_WI_2026-03; expected 2885718.0
quietly summarize value if role == "c_WI_2026-03"
assert r(N) == 1
scalar f3161 = r(mean)
display "cust_WI_2026-03 = " %20.6f f3161
* f3162 = mwh_WI_2026-03; expected 0.6265092431069148
scalar f3162 = f3160/f3161
display "mwh_WI_2026-03 = " %20.6f f3162
* f3163 = sales_WI_2026-04; expected 1602552.39
quietly summarize value if role == "s_WI_2026-04"
assert r(N) == 1
scalar f3163 = r(mean)
display "sales_WI_2026-04 = " %20.6f f3163
* f3164 = cust_WI_2026-04; expected 2900584.0
quietly summarize value if role == "c_WI_2026-04"
assert r(N) == 1
scalar f3164 = r(mean)
display "cust_WI_2026-04 = " %20.6f f3164
* f3165 = mwh_WI_2026-04; expected 0.5524930117521161
scalar f3165 = f3163/f3164
display "mwh_WI_2026-04 = " %20.6f f3165
* f3166 = sales_WI_2026-05; expected 1596617.14
quietly summarize value if role == "s_WI_2026-05"
assert r(N) == 1
scalar f3166 = r(mean)
display "sales_WI_2026-05 = " %20.6f f3166
* f3167 = cust_WI_2026-05; expected 2887195.0
quietly summarize value if role == "c_WI_2026-05"
assert r(N) == 1
scalar f3167 = r(mean)
display "cust_WI_2026-05 = " %20.6f f3167
* f3168 = mwh_WI_2026-05; expected 0.5529994129250015
scalar f3168 = f3166/f3167
display "mwh_WI_2026-05 = " %20.6f f3168
* f3169 = sales_WI_2026-06; expected 1863118.74
quietly summarize value if role == "s_WI_2026-06"
assert r(N) == 1
scalar f3169 = r(mean)
display "sales_WI_2026-06 = " %20.6f f3169
* f3170 = cust_WI_2026-06; expected 2893711.0
quietly summarize value if role == "c_WI_2026-06"
assert r(N) == 1
scalar f3170 = r(mean)
display "cust_WI_2026-06 = " %20.6f f3170
* f3171 = mwh_WI_2026-06; expected 0.643851006544883
scalar f3171 = f3169/f3170
display "mwh_WI_2026-06 = " %20.6f f3171
* f3172 = sales_WI_2026-07; expected 2630249.76
quietly summarize value if role == "s_WI_2026-07"
assert r(N) == 1
scalar f3172 = r(mean)
display "sales_WI_2026-07 = " %20.6f f3172
* f3173 = cust_WI_2026-07; expected 2904252.0
quietly summarize value if role == "c_WI_2026-07"
assert r(N) == 1
scalar f3173 = r(mean)
display "cust_WI_2026-07 = " %20.6f f3173
* f3174 = mwh_WI_2026-07; expected 0.9056547985505389
scalar f3174 = f3172/f3173
display "mwh_WI_2026-07 = " %20.6f f3174
* f3175 = sales_WI_2026-08; expected 2207920.72
quietly summarize value if role == "s_WI_2026-08"
assert r(N) == 1
scalar f3175 = r(mean)
display "sales_WI_2026-08 = " %20.6f f3175
* f3176 = cust_WI_2026-08; expected 2901598.0
quietly summarize value if role == "c_WI_2026-08"
assert r(N) == 1
scalar f3176 = r(mean)
display "cust_WI_2026-08 = " %20.6f f3176
* f3177 = mwh_WI_2026-08; expected 0.7609326722723134
scalar f3177 = f3175/f3176
display "mwh_WI_2026-08 = " %20.6f f3177
* f3178 = sales_WI_2026-09; expected 1831741.52
quietly summarize value if role == "s_WI_2026-09"
assert r(N) == 1
scalar f3178 = r(mean)
display "sales_WI_2026-09 = " %20.6f f3178
* f3179 = cust_WI_2026-09; expected 2900890.0
quietly summarize value if role == "c_WI_2026-09"
assert r(N) == 1
scalar f3179 = r(mean)
display "cust_WI_2026-09 = " %20.6f f3179
* f3180 = mwh_WI_2026-09; expected 0.6314412197635898
scalar f3180 = f3178/f3179
display "mwh_WI_2026-09 = " %20.6f f3180
* f3181 = sales_WV_2026-01; expected 1410962.13
quietly summarize value if role == "s_WV_2026-01"
assert r(N) == 1
scalar f3181 = r(mean)
display "sales_WV_2026-01 = " %20.6f f3181
* f3182 = cust_WV_2026-01; expected 869634.0
quietly summarize value if role == "c_WV_2026-01"
assert r(N) == 1
scalar f3182 = r(mean)
display "cust_WV_2026-01 = " %20.6f f3182
* f3183 = mwh_WV_2026-01; expected 1.6224781114813818
scalar f3183 = f3181/f3182
display "mwh_WV_2026-01 = " %20.6f f3183
* f3184 = sales_WV_2026-02; expected 1235983.9
quietly summarize value if role == "s_WV_2026-02"
assert r(N) == 1
scalar f3184 = r(mean)
display "sales_WV_2026-02 = " %20.6f f3184
* f3185 = cust_WV_2026-02; expected 869823.0
quietly summarize value if role == "c_WV_2026-02"
assert r(N) == 1
scalar f3185 = r(mean)
display "cust_WV_2026-02 = " %20.6f f3185
* f3186 = mwh_WV_2026-02; expected 1.4209602413364557
scalar f3186 = f3184/f3185
display "mwh_WV_2026-02 = " %20.6f f3186
* f3187 = sales_WV_2026-03; expected 904009.27
quietly summarize value if role == "s_WV_2026-03"
assert r(N) == 1
scalar f3187 = r(mean)
display "sales_WV_2026-03 = " %20.6f f3187
* f3188 = cust_WV_2026-03; expected 868556.0
quietly summarize value if role == "c_WV_2026-03"
assert r(N) == 1
scalar f3188 = r(mean)
display "cust_WV_2026-03 = " %20.6f f3188
* f3189 = mwh_WV_2026-03; expected 1.0408186346073254
scalar f3189 = f3187/f3188
display "mwh_WV_2026-03 = " %20.6f f3189
* f3190 = sales_WV_2026-04; expected 582765.13
quietly summarize value if role == "s_WV_2026-04"
assert r(N) == 1
scalar f3190 = r(mean)
display "sales_WV_2026-04 = " %20.6f f3190
* f3191 = cust_WV_2026-04; expected 867860.0
quietly summarize value if role == "c_WV_2026-04"
assert r(N) == 1
scalar f3191 = r(mean)
display "cust_WV_2026-04 = " %20.6f f3191
* f3192 = mwh_WV_2026-04; expected 0.6714967045375982
scalar f3192 = f3190/f3191
display "mwh_WV_2026-04 = " %20.6f f3192
* f3193 = sales_WV_2026-05; expected 643014.71
quietly summarize value if role == "s_WV_2026-05"
assert r(N) == 1
scalar f3193 = r(mean)
display "sales_WV_2026-05 = " %20.6f f3193
* f3194 = cust_WV_2026-05; expected 866822.0
quietly summarize value if role == "c_WV_2026-05"
assert r(N) == 1
scalar f3194 = r(mean)
display "cust_WV_2026-05 = " %20.6f f3194
* f3195 = mwh_WV_2026-05; expected 0.7418070953436806
scalar f3195 = f3193/f3194
display "mwh_WV_2026-05 = " %20.6f f3195
* f3196 = sales_WV_2026-06; expected 837806.18
quietly summarize value if role == "s_WV_2026-06"
assert r(N) == 1
scalar f3196 = r(mean)
display "sales_WV_2026-06 = " %20.6f f3196
* f3197 = cust_WV_2026-06; expected 867418.0
quietly summarize value if role == "c_WV_2026-06"
assert r(N) == 1
scalar f3197 = r(mean)
display "cust_WV_2026-06 = " %20.6f f3197
* f3198 = mwh_WV_2026-06; expected 0.965862110308986
scalar f3198 = f3196/f3197
display "mwh_WV_2026-06 = " %20.6f f3198
* f3199 = sales_WV_2026-07; expected 1002963.56
quietly summarize value if role == "s_WV_2026-07"
assert r(N) == 1
scalar f3199 = r(mean)
display "sales_WV_2026-07 = " %20.6f f3199
* f3200 = cust_WV_2026-07; expected 868071.0
quietly summarize value if role == "c_WV_2026-07"
assert r(N) == 1
scalar f3200 = r(mean)
display "cust_WV_2026-07 = " %20.6f f3200
* f3201 = mwh_WV_2026-07; expected 1.155393464359482
scalar f3201 = f3199/f3200
display "mwh_WV_2026-07 = " %20.6f f3201
* f3202 = sales_WV_2026-08; expected 928499.69
quietly summarize value if role == "s_WV_2026-08"
assert r(N) == 1
scalar f3202 = r(mean)
display "sales_WV_2026-08 = " %20.6f f3202
* f3203 = cust_WV_2026-08; expected 868208.0
quietly summarize value if role == "c_WV_2026-08"
assert r(N) == 1
scalar f3203 = r(mean)
display "cust_WV_2026-08 = " %20.6f f3203
* f3204 = mwh_WV_2026-08; expected 1.069443831432099
scalar f3204 = f3202/f3203
display "mwh_WV_2026-08 = " %20.6f f3204
* f3205 = sales_WV_2026-09; expected 808951.56
quietly summarize value if role == "s_WV_2026-09"
assert r(N) == 1
scalar f3205 = r(mean)
display "sales_WV_2026-09 = " %20.6f f3205
* f3206 = cust_WV_2026-09; expected 868543.0
quietly summarize value if role == "c_WV_2026-09"
assert r(N) == 1
scalar f3206 = r(mean)
display "cust_WV_2026-09 = " %20.6f f3206
* f3207 = mwh_WV_2026-09; expected 0.9313891885606125
scalar f3207 = f3205/f3206
display "mwh_WV_2026-09 = " %20.6f f3207
* f3208 = sales_WY_2026-01; expected 324664.52
quietly summarize value if role == "s_WY_2026-01"
assert r(N) == 1
scalar f3208 = r(mean)
display "sales_WY_2026-01 = " %20.6f f3208
* f3209 = cust_WY_2026-01; expected 291640.0
quietly summarize value if role == "c_WY_2026-01"
assert r(N) == 1
scalar f3209 = r(mean)
display "cust_WY_2026-01 = " %20.6f f3209
* f3210 = mwh_WY_2026-01; expected 1.1132372788369223
scalar f3210 = f3208/f3209
display "mwh_WY_2026-01 = " %20.6f f3210
* f3211 = sales_WY_2026-02; expected 277092.0
quietly summarize value if role == "s_WY_2026-02"
assert r(N) == 1
scalar f3211 = r(mean)
display "sales_WY_2026-02 = " %20.6f f3211
* f3212 = cust_WY_2026-02; expected 291774.0
quietly summarize value if role == "c_WY_2026-02"
assert r(N) == 1
scalar f3212 = r(mean)
display "cust_WY_2026-02 = " %20.6f f3212
* f3213 = mwh_WY_2026-02; expected 0.9496802319603529
scalar f3213 = f3211/f3212
display "mwh_WY_2026-02 = " %20.6f f3213
* f3214 = sales_WY_2026-03; expected 251058.29
quietly summarize value if role == "s_WY_2026-03"
assert r(N) == 1
scalar f3214 = r(mean)
display "sales_WY_2026-03 = " %20.6f f3214
* f3215 = cust_WY_2026-03; expected 292110.0
quietly summarize value if role == "c_WY_2026-03"
assert r(N) == 1
scalar f3215 = r(mean)
display "cust_WY_2026-03 = " %20.6f f3215
* f3216 = mwh_WY_2026-03; expected 0.8594648933620896
scalar f3216 = f3214/f3215
display "mwh_WY_2026-03 = " %20.6f f3216
* f3217 = sales_WY_2026-04; expected 212316.05
quietly summarize value if role == "s_WY_2026-04"
assert r(N) == 1
scalar f3217 = r(mean)
display "sales_WY_2026-04 = " %20.6f f3217
* f3218 = cust_WY_2026-04; expected 291795.0
quietly summarize value if role == "c_WY_2026-04"
assert r(N) == 1
scalar f3218 = r(mean)
display "cust_WY_2026-04 = " %20.6f f3218
* f3219 = mwh_WY_2026-04; expected 0.7276205897976319
scalar f3219 = f3217/f3218
display "mwh_WY_2026-04 = " %20.6f f3219
* f3220 = sales_WY_2026-05; expected 207145.65
quietly summarize value if role == "s_WY_2026-05"
assert r(N) == 1
scalar f3220 = r(mean)
display "sales_WY_2026-05 = " %20.6f f3220
* f3221 = cust_WY_2026-05; expected 292132.0
quietly summarize value if role == "c_WY_2026-05"
assert r(N) == 1
scalar f3221 = r(mean)
display "cust_WY_2026-05 = " %20.6f f3221
* f3222 = mwh_WY_2026-05; expected 0.7090823668752482
scalar f3222 = f3220/f3221
display "mwh_WY_2026-05 = " %20.6f f3222
* f3223 = sales_WY_2026-06; expected 202590.69
quietly summarize value if role == "s_WY_2026-06"
assert r(N) == 1
scalar f3223 = r(mean)
display "sales_WY_2026-06 = " %20.6f f3223
* f3224 = cust_WY_2026-06; expected 292276.0
quietly summarize value if role == "c_WY_2026-06"
assert r(N) == 1
scalar f3224 = r(mean)
display "cust_WY_2026-06 = " %20.6f f3224
* f3225 = mwh_WY_2026-06; expected 0.693148565054948
scalar f3225 = f3223/f3224
display "mwh_WY_2026-06 = " %20.6f f3225
* f3226 = sales_WY_2026-07; expected 266449.58
quietly summarize value if role == "s_WY_2026-07"
assert r(N) == 1
scalar f3226 = r(mean)
display "sales_WY_2026-07 = " %20.6f f3226
* f3227 = cust_WY_2026-07; expected 292534.0
quietly summarize value if role == "c_WY_2026-07"
assert r(N) == 1
scalar f3227 = r(mean)
display "cust_WY_2026-07 = " %20.6f f3227
* f3228 = mwh_WY_2026-07; expected 0.9108328604538276
scalar f3228 = f3226/f3227
display "mwh_WY_2026-07 = " %20.6f f3228
* f3229 = sales_WY_2026-08; expected 240433.94
quietly summarize value if role == "s_WY_2026-08"
assert r(N) == 1
scalar f3229 = r(mean)
display "sales_WY_2026-08 = " %20.6f f3229
* f3230 = cust_WY_2026-08; expected 292715.0
quietly summarize value if role == "c_WY_2026-08"
assert r(N) == 1
scalar f3230 = r(mean)
display "cust_WY_2026-08 = " %20.6f f3230
* f3231 = mwh_WY_2026-08; expected 0.8213926173923441
scalar f3231 = f3229/f3230
display "mwh_WY_2026-08 = " %20.6f f3231
* f3232 = sales_WY_2026-09; expected 200920.95
quietly summarize value if role == "s_WY_2026-09"
assert r(N) == 1
scalar f3232 = r(mean)
display "sales_WY_2026-09 = " %20.6f f3232
* f3233 = cust_WY_2026-09; expected 293038.0
quietly summarize value if role == "c_WY_2026-09"
assert r(N) == 1
scalar f3233 = r(mean)
display "cust_WY_2026-09 = " %20.6f f3233
* f3234 = mwh_WY_2026-09; expected 0.6856481070714379
scalar f3234 = f3232/f3233
display "mwh_WY_2026-09 = " %20.6f f3234
* f3235 = sales_US_2026-01; expected 145127876.9
quietly summarize value if role == "s_US_2026-01"
assert r(N) == 1
scalar f3235 = r(mean)
display "sales_US_2026-01 = " %20.6f f3235
* f3236 = cust_US_2026-01; expected 144634481.0
quietly summarize value if role == "c_US_2026-01"
assert r(N) == 1
scalar f3236 = r(mean)
display "cust_US_2026-01 = " %20.6f f3236
* f3237 = mwh_US_2026-01; expected 1.003411329695303
scalar f3237 = f3235/f3236
display "mwh_US_2026-01 = " %20.6f f3237
* f3238 = sales_US_2026-02; expected 128041360.44
quietly summarize value if role == "s_US_2026-02"
assert r(N) == 1
scalar f3238 = r(mean)
display "sales_US_2026-02 = " %20.6f f3238
* f3239 = cust_US_2026-02; expected 144227557.0
quietly summarize value if role == "c_US_2026-02"
assert r(N) == 1
scalar f3239 = r(mean)
display "cust_US_2026-02 = " %20.6f f3239
* f3240 = mwh_US_2026-02; expected 0.8877732043953293
scalar f3240 = f3238/f3239
display "mwh_US_2026-02 = " %20.6f f3240
* f3241 = sales_US_2026-03; expected 109012109.52
quietly summarize value if role == "s_US_2026-03"
assert r(N) == 1
scalar f3241 = r(mean)
display "sales_US_2026-03 = " %20.6f f3241
* f3242 = cust_US_2026-03; expected 145493481.0
quietly summarize value if role == "c_US_2026-03"
assert r(N) == 1
scalar f3242 = r(mean)
display "cust_US_2026-03 = " %20.6f f3242
* f3243 = mwh_US_2026-03; expected 0.7492576902466166
scalar f3243 = f3241/f3242
display "mwh_US_2026-03 = " %20.6f f3243
* f3244 = sales_US_2026-04; expected 98310462.9
quietly summarize value if role == "s_US_2026-04"
assert r(N) == 1
scalar f3244 = r(mean)
display "sales_US_2026-04 = " %20.6f f3244
* f3245 = cust_US_2026-04; expected 144971624.0
quietly summarize value if role == "c_US_2026-04"
assert r(N) == 1
scalar f3245 = r(mean)
display "cust_US_2026-04 = " %20.6f f3245
* f3246 = mwh_US_2026-04; expected 0.6781359012712723
scalar f3246 = f3244/f3245
display "mwh_US_2026-04 = " %20.6f f3246
* f3247 = sales_US_2026-05; expected 106645823.11
quietly summarize value if role == "s_US_2026-05"
assert r(N) == 1
scalar f3247 = r(mean)
display "sales_US_2026-05 = " %20.6f f3247
* f3248 = cust_US_2026-05; expected 144921429.0
quietly summarize value if role == "c_US_2026-05"
assert r(N) == 1
scalar f3248 = r(mean)
display "cust_US_2026-05 = " %20.6f f3248
* f3249 = mwh_US_2026-05; expected 0.7358871896715841
scalar f3249 = f3247/f3248
display "mwh_US_2026-05 = " %20.6f f3249
* f3250 = sales_US_2026-06; expected 135574291.1
quietly summarize value if role == "s_US_2026-06"
assert r(N) == 1
scalar f3250 = r(mean)
display "sales_US_2026-06 = " %20.6f f3250
* f3251 = cust_US_2026-06; expected 145734720.0
quietly summarize value if role == "c_US_2026-06"
assert r(N) == 1
scalar f3251 = r(mean)
display "cust_US_2026-06 = " %20.6f f3251
* f3252 = mwh_US_2026-06; expected 0.9302813433888644
scalar f3252 = f3250/f3251
display "mwh_US_2026-06 = " %20.6f f3252
* f3253 = sales_US_2026-07; expected 169636662.14
quietly summarize value if role == "s_US_2026-07"
assert r(N) == 1
scalar f3253 = r(mean)
display "sales_US_2026-07 = " %20.6f f3253
* f3254 = cust_US_2026-07; expected 146229600.0
quietly summarize value if role == "c_US_2026-07"
assert r(N) == 1
scalar f3254 = r(mean)
display "cust_US_2026-07 = " %20.6f f3254
* f3255 = mwh_US_2026-07; expected 1.1600706159354877
scalar f3255 = f3253/f3254
display "mwh_US_2026-07 = " %20.6f f3255
* f3256 = sales_US_2026-08; expected 167660080.17
quietly summarize value if role == "s_US_2026-08"
assert r(N) == 1
scalar f3256 = r(mean)
display "sales_US_2026-08 = " %20.6f f3256
* f3257 = cust_US_2026-08; expected 145555338.0
quietly summarize value if role == "c_US_2026-08"
assert r(N) == 1
scalar f3257 = r(mean)
display "cust_US_2026-08 = " %20.6f f3257
* f3258 = mwh_US_2026-08; expected 1.1518648678484054
scalar f3258 = f3256/f3257
display "mwh_US_2026-08 = " %20.6f f3258
* f3259 = sales_US_2026-09; expected 144872110.72
quietly summarize value if role == "s_US_2026-09"
assert r(N) == 1
scalar f3259 = r(mean)
display "sales_US_2026-09 = " %20.6f f3259
* f3260 = cust_US_2026-09; expected 145518622.0
quietly summarize value if role == "c_US_2026-09"
assert r(N) == 1
scalar f3260 = r(mean)
display "cust_US_2026-09 = " %20.6f f3260
* f3261 = mwh_US_2026-09; expected 0.9955571921234933
scalar f3261 = f3259/f3260
display "mwh_US_2026-09 = " %20.6f f3261
