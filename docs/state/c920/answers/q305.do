* Reprint the figures of question q305 of chain 920 from q305.csv (Stata; not run here).
* On last winter's coldest days, how much of New England's power came from burning oil?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q305.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_2024-01; expected 9235035.35
quietly summarize value if role == "ALL_2024-01"
scalar f1 = r(sum)
display "all_2024-01 = " %20.6f f1
* f2 = pet_2024-01; expected 54772.03
quietly summarize value if role == "PET_2024-01"
scalar f2 = r(sum)
display "pet_2024-01 = " %20.6f f2
* f3 = pet_share_2024-01; expected 0.5930895543350573
scalar f3 = f2/f1*100
display "pet_share_2024-01 = " %20.6f f3
* f4 = ng_2024-01; expected 5157882.61
quietly summarize value if role == "NG_2024-01"
scalar f4 = r(sum)
display "ng_2024-01 = " %20.6f f4
* f5 = ng_share_2024-01; expected 55.85124923208876
scalar f5 = f4/f1*100
display "ng_share_2024-01 = " %20.6f f5
* f6 = all_2024-02; expected 8066859.38
quietly summarize value if role == "ALL_2024-02"
scalar f6 = r(sum)
display "all_2024-02 = " %20.6f f6
* f7 = pet_2024-02; expected -983.6800000000002
quietly summarize value if role == "PET_2024-02"
scalar f7 = r(sum)
display "pet_2024-02 = " %20.6f f7
* f8 = pet_share_2024-02; expected -0.012194088847498917
scalar f8 = f7/f6*100
display "pet_share_2024-02 = " %20.6f f8
* f9 = ng_2024-02; expected 3936676.08
quietly summarize value if role == "NG_2024-02"
scalar f9 = r(sum)
display "ng_2024-02 = " %20.6f f9
* f10 = ng_share_2024-02; expected 48.80060373632049
scalar f10 = f9/f6*100
display "ng_share_2024-02 = " %20.6f f10
* f11 = all_2024-03; expected 9187336.66
quietly summarize value if role == "ALL_2024-03"
scalar f11 = r(sum)
display "all_2024-03 = " %20.6f f11
* f12 = pet_2024-03; expected -112.2300000000002
quietly summarize value if role == "PET_2024-03"
scalar f12 = r(sum)
display "pet_2024-03 = " %20.6f f12
* f13 = pet_share_2024-03; expected -0.0012215727381432455
scalar f13 = f12/f11*100
display "pet_share_2024-03 = " %20.6f f13
* f14 = ng_2024-03; expected 4605809.18
quietly summarize value if role == "NG_2024-03"
scalar f14 = r(sum)
display "ng_2024-03 = " %20.6f f14
* f15 = ng_share_2024-03; expected 50.13214765550998
scalar f15 = f14/f11*100
display "ng_share_2024-03 = " %20.6f f15
* f16 = all_2024-04; expected 8057679.32
quietly summarize value if role == "ALL_2024-04"
scalar f16 = r(sum)
display "all_2024-04 = " %20.6f f16
* f17 = pet_2024-04; expected 2934.76
quietly summarize value if role == "PET_2024-04"
scalar f17 = r(sum)
display "pet_2024-04 = " %20.6f f17
* f18 = pet_share_2024-04; expected 0.036421901188294005
scalar f18 = f17/f16*100
display "pet_share_2024-04 = " %20.6f f18
* f19 = ng_2024-04; expected 3619550.14
quietly summarize value if role == "NG_2024-04"
scalar f19 = r(sum)
display "ng_2024-04 = " %20.6f f19
* f20 = ng_share_2024-04; expected 44.92050373630406
scalar f20 = f19/f16*100
display "ng_share_2024-04 = " %20.6f f20
* f21 = all_2024-05; expected 8304122.76
quietly summarize value if role == "ALL_2024-05"
scalar f21 = r(sum)
display "all_2024-05 = " %20.6f f21
* f22 = pet_2024-05; expected 340.72999999999985
quietly summarize value if role == "PET_2024-05"
scalar f22 = r(sum)
display "pet_2024-05 = " %20.6f f22
* f23 = pet_share_2024-05; expected 0.004103142617800123
scalar f23 = f22/f21*100
display "pet_share_2024-05 = " %20.6f f23
* f24 = ng_2024-05; expected 4073848.51
quietly summarize value if role == "NG_2024-05"
scalar f24 = r(sum)
display "ng_2024-05 = " %20.6f f24
* f25 = ng_share_2024-05; expected 49.058144101906315
scalar f25 = f24/f21*100
display "ng_share_2024-05 = " %20.6f f25
* f26 = all_2024-06; expected 9494953.3
quietly summarize value if role == "ALL_2024-06"
scalar f26 = r(sum)
display "all_2024-06 = " %20.6f f26
* f27 = pet_2024-06; expected 35337.72
quietly summarize value if role == "PET_2024-06"
scalar f27 = r(sum)
display "pet_2024-06 = " %20.6f f27
* f28 = pet_share_2024-06; expected 0.37217371042783326
scalar f28 = f27/f26*100
display "pet_share_2024-06 = " %20.6f f28
* f29 = ng_2024-06; expected 5411758.42
quietly summarize value if role == "NG_2024-06"
scalar f29 = r(sum)
display "ng_2024-06 = " %20.6f f29
* f30 = ng_share_2024-06; expected 56.996156263348865
scalar f30 = f29/f26*100
display "ng_share_2024-06 = " %20.6f f30
* f31 = all_2024-07; expected 11397950.28
quietly summarize value if role == "ALL_2024-07"
scalar f31 = r(sum)
display "all_2024-07 = " %20.6f f31
* f32 = pet_2024-07; expected 32922.53
quietly summarize value if role == "PET_2024-07"
scalar f32 = r(sum)
display "pet_2024-07 = " %20.6f f32
* f33 = pet_share_2024-07; expected 0.2888460573281251
scalar f33 = f32/f31*100
display "pet_share_2024-07 = " %20.6f f33
* f34 = ng_2024-07; expected 7125241.5
quietly summarize value if role == "NG_2024-07"
scalar f34 = r(sum)
display "ng_2024-07 = " %20.6f f34
* f35 = ng_share_2024-07; expected 62.513358322879085
scalar f35 = f34/f31*100
display "ng_share_2024-07 = " %20.6f f35
* f36 = all_2024-08; expected 10717763.79
quietly summarize value if role == "ALL_2024-08"
scalar f36 = r(sum)
display "all_2024-08 = " %20.6f f36
* f37 = pet_2024-08; expected 16288.2
quietly summarize value if role == "PET_2024-08"
scalar f37 = r(sum)
display "pet_2024-08 = " %20.6f f37
* f38 = pet_share_2024-08; expected 0.15197386618277023
scalar f38 = f37/f36*100
display "pet_share_2024-08 = " %20.6f f38
* f39 = ng_2024-08; expected 6547345.47
quietly summarize value if role == "NG_2024-08"
scalar f39 = r(sum)
display "ng_2024-08 = " %20.6f f39
* f40 = ng_share_2024-08; expected 61.08872707298209
scalar f40 = f39/f36*100
display "ng_share_2024-08 = " %20.6f f40
* f41 = all_2024-09; expected 8843668.1
quietly summarize value if role == "ALL_2024-09"
scalar f41 = r(sum)
display "all_2024-09 = " %20.6f f41
* f42 = pet_2024-09; expected 30.379999999999953
quietly summarize value if role == "PET_2024-09"
scalar f42 = r(sum)
display "pet_2024-09 = " %20.6f f42
* f43 = pet_share_2024-09; expected 0.0003435226159154475
scalar f43 = f42/f41*100
display "pet_share_2024-09 = " %20.6f f43
* f44 = ng_2024-09; expected 5481270.47
quietly summarize value if role == "NG_2024-09"
scalar f44 = r(sum)
display "ng_2024-09 = " %20.6f f44
* f45 = ng_share_2024-09; expected 61.979604028785296
scalar f45 = f44/f41*100
display "ng_share_2024-09 = " %20.6f f45
* f46 = all_2024-10; expected 8434367.03
quietly summarize value if role == "ALL_2024-10"
scalar f46 = r(sum)
display "all_2024-10 = " %20.6f f46
* f47 = pet_2024-10; expected 4252.05
quietly summarize value if role == "PET_2024-10"
scalar f47 = r(sum)
display "pet_2024-10 = " %20.6f f47
* f48 = pet_share_2024-10; expected 0.05041338591118912
scalar f48 = f47/f46*100
display "pet_share_2024-10 = " %20.6f f48
* f49 = ng_2024-10; expected 5951794.8100000005
quietly summarize value if role == "NG_2024-10"
scalar f49 = r(sum)
display "ng_2024-10 = " %20.6f f49
* f50 = ng_share_2024-10; expected 70.56599254965077
scalar f50 = f49/f46*100
display "ng_share_2024-10 = " %20.6f f50
* f51 = all_2024-11; expected 8613619.26
quietly summarize value if role == "ALL_2024-11"
scalar f51 = r(sum)
display "all_2024-11 = " %20.6f f51
* f52 = pet_2024-11; expected 9160.12
quietly summarize value if role == "PET_2024-11"
scalar f52 = r(sum)
display "pet_2024-11 = " %20.6f f52
* f53 = pet_share_2024-11; expected 0.10634461221820943
scalar f53 = f52/f51*100
display "pet_share_2024-11 = " %20.6f f53
* f54 = ng_2024-11; expected 5285570.79
quietly summarize value if role == "NG_2024-11"
scalar f54 = r(sum)
display "ng_2024-11 = " %20.6f f54
* f55 = ng_share_2024-11; expected 61.36294895857749
scalar f55 = f54/f51*100
display "ng_share_2024-11 = " %20.6f f55
* f56 = all_2024-12; expected 8956521.16
quietly summarize value if role == "ALL_2024-12"
scalar f56 = r(sum)
display "all_2024-12 = " %20.6f f56
* f57 = pet_2024-12; expected 159978.13999999998
quietly summarize value if role == "PET_2024-12"
scalar f57 = r(sum)
display "pet_2024-12 = " %20.6f f57
* f58 = pet_share_2024-12; expected 1.7861638145228251
scalar f58 = f57/f56*100
display "pet_share_2024-12 = " %20.6f f58
* f59 = ng_2024-12; expected 4654610.86
quietly summarize value if role == "NG_2024-12"
scalar f59 = r(sum)
display "ng_2024-12 = " %20.6f f59
* f60 = ng_share_2024-12; expected 51.96895956420652
scalar f60 = f59/f56*100
display "ng_share_2024-12 = " %20.6f f60
* f61 = all_2025-01; expected 9220737.03
quietly summarize value if role == "ALL_2025-01"
scalar f61 = r(sum)
display "all_2025-01 = " %20.6f f61
* f62 = pet_2025-01; expected 476074.51
quietly summarize value if role == "PET_2025-01"
scalar f62 = r(sum)
display "pet_2025-01 = " %20.6f f62
* f63 = pet_share_2025-01; expected 5.163085211638445
scalar f63 = f62/f61*100
display "pet_share_2025-01 = " %20.6f f63
* f64 = ng_2025-01; expected 4286888.09
quietly summarize value if role == "NG_2025-01"
scalar f64 = r(sum)
display "ng_2025-01 = " %20.6f f64
* f65 = ng_share_2025-01; expected 46.491815958447305
scalar f65 = f64/f61*100
display "ng_share_2025-01 = " %20.6f f65
* f66 = all_2025-02; expected 8035495.260000001
quietly summarize value if role == "ALL_2025-02"
scalar f66 = r(sum)
display "all_2025-02 = " %20.6f f66
* f67 = pet_2025-02; expected 107119.08
quietly summarize value if role == "PET_2025-02"
scalar f67 = r(sum)
display "pet_2025-02 = " %20.6f f67
* f68 = pet_share_2025-02; expected 1.3330737749697832
scalar f68 = f67/f66*100
display "pet_share_2025-02 = " %20.6f f68
* f69 = ng_2025-02; expected 4140214.01
quietly summarize value if role == "NG_2025-02"
scalar f69 = r(sum)
display "ng_2025-02 = " %20.6f f69
* f70 = ng_share_2025-02; expected 51.52406760302164
scalar f70 = f69/f66*100
display "ng_share_2025-02 = " %20.6f f70
* f71 = all_2025-03; expected 8980235.94
quietly summarize value if role == "ALL_2025-03"
scalar f71 = r(sum)
display "all_2025-03 = " %20.6f f71
* f72 = pet_2025-03; expected 5063.36
quietly summarize value if role == "PET_2025-03"
scalar f72 = r(sum)
display "pet_2025-03 = " %20.6f f72
* f73 = pet_share_2025-03; expected 0.056383373820354216
scalar f73 = f72/f71*100
display "pet_share_2025-03 = " %20.6f f73
* f74 = ng_2025-03; expected 4358438.17
quietly summarize value if role == "NG_2025-03"
scalar f74 = r(sum)
display "ng_2025-03 = " %20.6f f74
* f75 = ng_share_2025-03; expected 48.5336710429459
scalar f75 = f74/f71*100
display "ng_share_2025-03 = " %20.6f f75
* f76 = all_2025-04; expected 7912150.79
quietly summarize value if role == "ALL_2025-04"
scalar f76 = r(sum)
display "all_2025-04 = " %20.6f f76
* f77 = pet_2025-04; expected 4048.4500000000003
quietly summarize value if role == "PET_2025-04"
scalar f77 = r(sum)
display "pet_2025-04 = " %20.6f f77
* f78 = pet_share_2025-04; expected 0.051167503090521864
scalar f78 = f77/f76*100
display "pet_share_2025-04 = " %20.6f f78
* f79 = ng_2025-04; expected 4019919.53
quietly summarize value if role == "NG_2025-04"
scalar f79 = r(sum)
display "ng_2025-04 = " %20.6f f79
* f80 = ng_share_2025-04; expected 50.806912515882416
scalar f80 = f79/f76*100
display "ng_share_2025-04 = " %20.6f f80
* f81 = all_2025-05; expected 7977565.34
quietly summarize value if role == "ALL_2025-05"
scalar f81 = r(sum)
display "all_2025-05 = " %20.6f f81
* f82 = pet_2025-05; expected 4475.93
quietly summarize value if role == "PET_2025-05"
scalar f82 = r(sum)
display "pet_2025-05 = " %20.6f f82
* f83 = pet_share_2025-05; expected 0.0561064661865872
scalar f83 = f82/f81*100
display "pet_share_2025-05 = " %20.6f f83
* f84 = ng_2025-05; expected 3976473.04
quietly summarize value if role == "NG_2025-05"
scalar f84 = r(sum)
display "ng_2025-05 = " %20.6f f84
* f85 = ng_share_2025-05; expected 49.84569690782376
scalar f85 = f84/f81*100
display "ng_share_2025-05 = " %20.6f f85
* f86 = all_2025-06; expected 9934967.459999999
quietly summarize value if role == "ALL_2025-06"
scalar f86 = r(sum)
display "all_2025-06 = " %20.6f f86
* f87 = pet_2025-06; expected 61892.79
quietly summarize value if role == "PET_2025-06"
scalar f87 = r(sum)
display "pet_2025-06 = " %20.6f f87
* f88 = pet_share_2025-06; expected 0.6229792925763645
scalar f88 = f87/f86*100
display "pet_share_2025-06 = " %20.6f f88
* f89 = ng_2025-06; expected 5487536.7299999995
quietly summarize value if role == "NG_2025-06"
scalar f89 = r(sum)
display "ng_2025-06 = " %20.6f f89
* f90 = ng_share_2025-06; expected 55.23457174966933
scalar f90 = f89/f86*100
display "ng_share_2025-06 = " %20.6f f90
* f91 = all_2025-07; expected 11991837.26
quietly summarize value if role == "ALL_2025-07"
scalar f91 = r(sum)
display "all_2025-07 = " %20.6f f91
* f92 = pet_2025-07; expected 82161.0
quietly summarize value if role == "PET_2025-07"
scalar f92 = r(sum)
display "pet_2025-07 = " %20.6f f92
* f93 = pet_share_2025-07; expected 0.6851410523561424
scalar f93 = f92/f91*100
display "pet_share_2025-07 = " %20.6f f93
* f94 = ng_2025-07; expected 7640238.4
quietly summarize value if role == "NG_2025-07"
scalar f94 = r(sum)
display "ng_2025-07 = " %20.6f f94
* f95 = ng_share_2025-07; expected 63.71199203548898
scalar f95 = f94/f91*100
display "ng_share_2025-07 = " %20.6f f95
* f96 = all_2025-08; expected 10480275.2
quietly summarize value if role == "ALL_2025-08"
scalar f96 = r(sum)
display "all_2025-08 = " %20.6f f96
* f97 = pet_2025-08; expected 59268.68
quietly summarize value if role == "PET_2025-08"
scalar f97 = r(sum)
display "pet_2025-08 = " %20.6f f97
* f98 = pet_share_2025-08; expected 0.5655259892411986
scalar f98 = f97/f96*100
display "pet_share_2025-08 = " %20.6f f98
* f99 = ng_2025-08; expected 6521386.68
quietly summarize value if role == "NG_2025-08"
scalar f99 = r(sum)
display "ng_2025-08 = " %20.6f f99
* f100 = ng_share_2025-08; expected 62.225338128525486
scalar f100 = f99/f96*100
display "ng_share_2025-08 = " %20.6f f100
* f101 = all_2025-09; expected 8959886.16
quietly summarize value if role == "ALL_2025-09"
scalar f101 = r(sum)
display "all_2025-09 = " %20.6f f101
* f102 = pet_2025-09; expected 4924.57
quietly summarize value if role == "PET_2025-09"
scalar f102 = r(sum)
display "pet_2025-09 = " %20.6f f102
* f103 = pet_share_2025-09; expected 0.05496241706713827
scalar f103 = f102/f101*100
display "pet_share_2025-09 = " %20.6f f103
* f104 = ng_2025-09; expected 5232276.58
quietly summarize value if role == "NG_2025-09"
scalar f104 = r(sum)
display "ng_2025-09 = " %20.6f f104
* f105 = ng_share_2025-09; expected 58.39668592396491
scalar f105 = f104/f101*100
display "ng_share_2025-09 = " %20.6f f105
* f106 = all_2025-10; expected 8877583.93
quietly summarize value if role == "ALL_2025-10"
scalar f106 = r(sum)
display "all_2025-10 = " %20.6f f106
* f107 = pet_2025-10; expected 10177.82
quietly summarize value if role == "PET_2025-10"
scalar f107 = r(sum)
display "pet_2025-10 = " %20.6f f107
* f108 = pet_share_2025-10; expected 0.11464628304561689
scalar f108 = f107/f106*100
display "pet_share_2025-10 = " %20.6f f108
* f109 = ng_2025-10; expected 5334384.07
quietly summarize value if role == "NG_2025-10"
scalar f109 = r(sum)
display "ng_2025-10 = " %20.6f f109
* f110 = ng_share_2025-10; expected 60.08824148621707
scalar f110 = f109/f106*100
display "ng_share_2025-10 = " %20.6f f110
* f111 = all_2025-11; expected 9377778.43
quietly summarize value if role == "ALL_2025-11"
scalar f111 = r(sum)
display "all_2025-11 = " %20.6f f111
* f112 = pet_2025-11; expected 15597.68
quietly summarize value if role == "PET_2025-11"
scalar f112 = r(sum)
display "pet_2025-11 = " %20.6f f112
* f113 = pet_share_2025-11; expected 0.16632595999604996
scalar f113 = f112/f111*100
display "pet_share_2025-11 = " %20.6f f113
* f114 = ng_2025-11; expected 5394511.96
quietly summarize value if role == "NG_2025-11"
scalar f114 = r(sum)
display "ng_2025-11 = " %20.6f f114
* f115 = ng_share_2025-11; expected 57.52441263426182
scalar f115 = f114/f111*100
display "ng_share_2025-11 = " %20.6f f115
* f116 = all_2025-12; expected 10280662.36
quietly summarize value if role == "ALL_2025-12"
scalar f116 = r(sum)
display "all_2025-12 = " %20.6f f116
* f117 = pet_2025-12; expected 353019.95
quietly summarize value if role == "PET_2025-12"
scalar f117 = r(sum)
display "pet_2025-12 = " %20.6f f117
* f118 = pet_share_2025-12; expected 3.4338249583366345
scalar f118 = f117/f116*100
display "pet_share_2025-12 = " %20.6f f118
* f119 = ng_2025-12; expected 5800961.21
quietly summarize value if role == "NG_2025-12"
scalar f119 = r(sum)
display "ng_2025-12 = " %20.6f f119
* f120 = ng_share_2025-12; expected 56.42594812344368
scalar f120 = f119/f116*100
display "ng_share_2025-12 = " %20.6f f120
* f121 = all_2026-01; expected 10512577.56
quietly summarize value if role == "ALL_2026-01"
scalar f121 = r(sum)
display "all_2026-01 = " %20.6f f121
* f122 = pet_2026-01; expected 1154290.15
quietly summarize value if role == "PET_2026-01"
scalar f122 = r(sum)
display "pet_2026-01 = " %20.6f f122
* f123 = pet_share_2026-01; expected 10.980086885561107
scalar f123 = f122/f121*100
display "pet_share_2026-01 = " %20.6f f123
* f124 = ng_2026-01; expected 5001694.29
quietly summarize value if role == "NG_2026-01"
scalar f124 = r(sum)
display "ng_2026-01 = " %20.6f f124
* f125 = ng_share_2026-01; expected 47.57819156579902
scalar f125 = f124/f121*100
display "ng_share_2026-01 = " %20.6f f125
* f126 = all_2026-02; expected 9076949.05
quietly summarize value if role == "ALL_2026-02"
scalar f126 = r(sum)
display "all_2026-02 = " %20.6f f126
* f127 = pet_2026-02; expected 817869.89
quietly summarize value if role == "PET_2026-02"
scalar f127 = r(sum)
display "pet_2026-02 = " %20.6f f127
* f128 = pet_share_2026-02; expected 9.010405208785434
scalar f128 = f127/f126*100
display "pet_share_2026-02 = " %20.6f f128
* f129 = ng_2026-02; expected 4327684.32
quietly summarize value if role == "NG_2026-02"
scalar f129 = r(sum)
display "ng_2026-02 = " %20.6f f129
* f130 = ng_share_2026-02; expected 47.677741674665455
scalar f130 = f129/f126*100
display "ng_share_2026-02 = " %20.6f f130
* f131 = all_2026-03; expected 8941075.81
quietly summarize value if role == "ALL_2026-03"
scalar f131 = r(sum)
display "all_2026-03 = " %20.6f f131
* f132 = pet_2026-03; expected 8003.299999999999
quietly summarize value if role == "PET_2026-03"
scalar f132 = r(sum)
display "pet_2026-03 = " %20.6f f132
* f133 = pet_share_2026-03; expected 0.08951159983509858
scalar f133 = f132/f131*100
display "pet_share_2026-03 = " %20.6f f133
* f134 = ng_2026-03; expected 4385573.99
quietly summarize value if role == "NG_2026-03"
scalar f134 = r(sum)
display "ng_2026-03 = " %20.6f f134
* f135 = ng_share_2026-03; expected 49.04973498932898
scalar f135 = f134/f131*100
display "ng_share_2026-03 = " %20.6f f135
* f136 = all_2026-04; expected 7241477.55
quietly summarize value if role == "ALL_2026-04"
scalar f136 = r(sum)
display "all_2026-04 = " %20.6f f136
* f137 = pet_2026-04; expected 2864.9900000000002
quietly summarize value if role == "PET_2026-04"
scalar f137 = r(sum)
display "pet_2026-04 = " %20.6f f137
* f138 = pet_share_2026-04; expected 0.03956361088214656
scalar f138 = f137/f136*100
display "pet_share_2026-04 = " %20.6f f138
* f139 = ng_2026-04; expected 4178887.18
quietly summarize value if role == "NG_2026-04"
scalar f139 = r(sum)
display "ng_2026-04 = " %20.6f f139
* f140 = ng_share_2026-04; expected 57.707659122688305
scalar f140 = f139/f136*100
display "ng_share_2026-04 = " %20.6f f140
* f141 = all_2026-05; expected 7382895.03
quietly summarize value if role == "ALL_2026-05"
scalar f141 = r(sum)
display "all_2026-05 = " %20.6f f141
* f142 = pet_2026-05; expected 6266.58
quietly summarize value if role == "PET_2026-05"
scalar f142 = r(sum)
display "pet_2026-05 = " %20.6f f142
* f143 = pet_share_2026-05; expected 0.08487971147545897
scalar f143 = f142/f141*100
display "pet_share_2026-05 = " %20.6f f143
* f144 = ng_2026-05; expected 3375868.09
quietly summarize value if role == "NG_2026-05"
scalar f144 = r(sum)
display "ng_2026-05 = " %20.6f f144
* f145 = ng_share_2026-05; expected 45.72553281988082
scalar f145 = f144/f141*100
display "ng_share_2026-05 = " %20.6f f145
* f146 = all_2026-06; expected 8875277.040000001
quietly summarize value if role == "ALL_2026-06"
scalar f146 = r(sum)
display "all_2026-06 = " %20.6f f146
* f147 = pet_2026-06; expected 22951.14
quietly summarize value if role == "PET_2026-06"
scalar f147 = r(sum)
display "pet_2026-06 = " %20.6f f147
* f148 = pet_share_2026-06; expected 0.25859632208168226
scalar f148 = f147/f146*100
display "pet_share_2026-06 = " %20.6f f148
* f149 = ng_2026-06; expected 4730911.94
quietly summarize value if role == "NG_2026-06"
scalar f149 = r(sum)
display "ng_2026-06 = " %20.6f f149
* f150 = ng_share_2026-06; expected 53.30438609046507
scalar f150 = f149/f146*100
display "ng_share_2026-06 = " %20.6f f150
* f151 = all_2026-07; expected 10517128.44
quietly summarize value if role == "ALL_2026-07"
scalar f151 = r(sum)
display "all_2026-07 = " %20.6f f151
* f152 = pet_2026-07; expected 6991.1
quietly summarize value if role == "PET_2026-07"
scalar f152 = r(sum)
display "pet_2026-07 = " %20.6f f152
* f153 = pet_share_2026-07; expected 0.06647346792315109
scalar f153 = f152/f151*100
display "pet_share_2026-07 = " %20.6f f153
* f154 = ng_2026-07; expected 6039064.87
quietly summarize value if role == "NG_2026-07"
scalar f154 = r(sum)
display "ng_2026-07 = " %20.6f f154
* f155 = ng_share_2026-07; expected 57.42123341416566
scalar f155 = f154/f151*100
display "ng_share_2026-07 = " %20.6f f155
* f156 = all_2026-08; expected 10645839.74
quietly summarize value if role == "ALL_2026-08"
scalar f156 = r(sum)
display "all_2026-08 = " %20.6f f156
* f157 = pet_2026-08; expected 21207.53
quietly summarize value if role == "PET_2026-08"
scalar f157 = r(sum)
display "pet_2026-08 = " %20.6f f157
* f158 = pet_share_2026-08; expected 0.1992095552623827
scalar f158 = f157/f156*100
display "pet_share_2026-08 = " %20.6f f158
* f159 = ng_2026-08; expected 6269991.78
quietly summarize value if role == "NG_2026-08"
scalar f159 = r(sum)
display "ng_2026-08 = " %20.6f f159
* f160 = ng_share_2026-08; expected 58.89616914334651
scalar f160 = f159/f156*100
display "ng_share_2026-08 = " %20.6f f160
* f161 = all_2026-09; expected 9106155.26
quietly summarize value if role == "ALL_2026-09"
scalar f161 = r(sum)
display "all_2026-09 = " %20.6f f161
* f162 = ng_2026-09; expected 4600648.14
quietly summarize value if role == "NG_2026-09"
scalar f162 = r(sum)
display "ng_2026-09 = " %20.6f f162
* f163 = ng_share_2026-09; expected 50.52239950496956
scalar f163 = f162/f161*100
display "ng_share_2026-09 = " %20.6f f163
