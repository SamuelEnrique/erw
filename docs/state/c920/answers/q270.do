* Reprint the figures of question q270 of chain 920 from q270.csv (Stata; not run here).
* In how many states does a home spend more on natural gas than on electricity over a year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q270.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ng_AK_1990; expected 53700000.0
quietly summarize value if role == "ng_AK_1990"
assert r(N) == 1
scalar f1 = r(mean)
display "ng_AK_1990 = " %20.6f f1
* f2 = el_AK_1990; expected 168000000.0
quietly summarize value if role == "el_AK_1990"
assert r(N) == 1
scalar f2 = r(mean)
display "el_AK_1990 = " %20.6f f2
* f3 = ng_over_el_AK_1990; expected 0.3196428571428571
scalar f3 = f1/f2
display "ng_over_el_AK_1990 = " %20.6f f3
* f4 = ng_AL_1990; expected 298300000.0
quietly summarize value if role == "ng_AL_1990"
assert r(N) == 1
scalar f4 = r(mean)
display "ng_AL_1990 = " %20.6f f4
* f5 = el_AL_1990; expected 1366100000.0
quietly summarize value if role == "el_AL_1990"
assert r(N) == 1
scalar f5 = r(mean)
display "el_AL_1990 = " %20.6f f5
* f6 = ng_over_el_AL_1990; expected 0.21835883171070933
scalar f6 = f4/f5
display "ng_over_el_AL_1990 = " %20.6f f6
* f7 = ng_AR_1990; expected 199900000.0
quietly summarize value if role == "ng_AR_1990"
assert r(N) == 1
scalar f7 = r(mean)
display "ng_AR_1990 = " %20.6f f7
* f8 = el_AR_1990; expected 851700000.0
quietly summarize value if role == "el_AR_1990"
assert r(N) == 1
scalar f8 = r(mean)
display "el_AR_1990 = " %20.6f f8
* f9 = ng_over_el_AR_1990; expected 0.23470705647528473
scalar f9 = f7/f8
display "ng_over_el_AR_1990 = " %20.6f f9
* f10 = ng_AZ_1990; expected 207800000.0
quietly summarize value if role == "ng_AZ_1990"
assert r(N) == 1
scalar f10 = r(mean)
display "ng_AZ_1990 = " %20.6f f10
* f11 = el_AZ_1990; expected 1390100000.0
quietly summarize value if role == "el_AZ_1990"
assert r(N) == 1
scalar f11 = r(mean)
display "el_AZ_1990 = " %20.6f f11
* f12 = ng_over_el_AZ_1990; expected 0.14948564851449536
scalar f12 = f10/f11
display "ng_over_el_AZ_1990 = " %20.6f f12
* f13 = ng_CA_1990; expected 2971300000.0
quietly summarize value if role == "ng_CA_1990"
assert r(N) == 1
scalar f13 = r(mean)
display "ng_CA_1990 = " %20.6f f13
* f14 = el_CA_1990; expected 6646500000.0
quietly summarize value if role == "el_CA_1990"
assert r(N) == 1
scalar f14 = r(mean)
display "el_CA_1990 = " %20.6f f14
* f15 = ng_over_el_CA_1990; expected 0.44704731813736553
scalar f15 = f13/f14
display "ng_over_el_CA_1990 = " %20.6f f15
* f16 = ng_CO_1990; expected 420300000.0
quietly summarize value if role == "ng_CO_1990"
assert r(N) == 1
scalar f16 = r(mean)
display "ng_CO_1990 = " %20.6f f16
* f17 = el_CO_1990; expected 687100000.0
quietly summarize value if role == "el_CO_1990"
assert r(N) == 1
scalar f17 = r(mean)
display "el_CO_1990 = " %20.6f f17
* f18 = ng_over_el_CO_1990; expected 0.6117013535147723
scalar f18 = f16/f17
display "ng_over_el_CO_1990 = " %20.6f f18
* f19 = ng_CT_1990; expected 321100000.0
quietly summarize value if role == "ng_CT_1990"
assert r(N) == 1
scalar f19 = r(mean)
display "ng_CT_1990 = " %20.6f f19
* f20 = el_CT_1990; expected 1038500000.0
quietly summarize value if role == "el_CT_1990"
assert r(N) == 1
scalar f20 = r(mean)
display "el_CT_1990 = " %20.6f f20
* f21 = ng_over_el_CT_1990; expected 0.30919595570534425
scalar f21 = f19/f20
display "ng_over_el_CT_1990 = " %20.6f f21
* f22 = ng_DC_1990; expected 108700000.0
quietly summarize value if role == "ng_DC_1990"
assert r(N) == 1
scalar f22 = r(mean)
display "ng_DC_1990 = " %20.6f f22
* f23 = el_DC_1990; expected 90300000.0
quietly summarize value if role == "el_DC_1990"
assert r(N) == 1
scalar f23 = r(mean)
display "el_DC_1990 = " %20.6f f23
* f24 = ng_over_el_DC_1990; expected 1.203765227021041
scalar f24 = f22/f23
display "ng_over_el_DC_1990 = " %20.6f f24
* f25 = ng_DE_1990; expected 44500000.0
quietly summarize value if role == "ng_DE_1990"
assert r(N) == 1
scalar f25 = r(mean)
display "ng_DE_1990 = " %20.6f f25
* f26 = el_DE_1990; expected 222500000.0
quietly summarize value if role == "el_DE_1990"
assert r(N) == 1
scalar f26 = r(mean)
display "el_DE_1990 = " %20.6f f26
* f27 = ng_over_el_DE_1990; expected 0.2
scalar f27 = f25/f26
display "ng_over_el_DE_1990 = " %20.6f f27
* f28 = ng_FL_1990; expected 109900000.0
quietly summarize value if role == "ng_FL_1990"
assert r(N) == 1
scalar f28 = r(mean)
display "ng_FL_1990 = " %20.6f f28
* f29 = el_FL_1990; expected 5527200000.0
quietly summarize value if role == "el_FL_1990"
assert r(N) == 1
scalar f29 = r(mean)
display "el_FL_1990 = " %20.6f f29
* f30 = ng_over_el_FL_1990; expected 0.019883485309017224
scalar f30 = f28/f29
display "ng_over_el_FL_1990 = " %20.6f f30
* f31 = ng_GA_1990; expected 615100000.0
quietly summarize value if role == "ng_GA_1990"
assert r(N) == 1
scalar f31 = r(mean)
display "ng_GA_1990 = " %20.6f f31
* f32 = el_GA_1990; expected 2233300000.0
quietly summarize value if role == "el_GA_1990"
assert r(N) == 1
scalar f32 = r(mean)
display "el_GA_1990 = " %20.6f f32
* f33 = ng_over_el_GA_1990; expected 0.2754220212241974
scalar f33 = f31/f32
display "ng_over_el_GA_1990 = " %20.6f f33
* f34 = ng_HI_1990; expected 9300000.0
quietly summarize value if role == "ng_HI_1990"
assert r(N) == 1
scalar f34 = r(mean)
display "ng_HI_1990 = " %20.6f f34
* f35 = el_HI_1990; expected 238400000.0
quietly summarize value if role == "el_HI_1990"
assert r(N) == 1
scalar f35 = r(mean)
display "el_HI_1990 = " %20.6f f35
* f36 = ng_over_el_HI_1990; expected 0.03901006711409396
scalar f36 = f34/f35
display "ng_over_el_HI_1990 = " %20.6f f36
* f37 = ng_IA_1990; expected 356300000.0
quietly summarize value if role == "ng_IA_1990"
assert r(N) == 1
scalar f37 = r(mean)
display "ng_IA_1990 = " %20.6f f37
* f38 = el_IA_1990; expected 821200000.0
quietly summarize value if role == "el_IA_1990"
assert r(N) == 1
scalar f38 = r(mean)
display "el_IA_1990 = " %20.6f f38
* f39 = ng_over_el_IA_1990; expected 0.4338772528007793
scalar f39 = f37/f38
display "ng_over_el_IA_1990 = " %20.6f f39
* f40 = ng_ID_1990; expected 43200000.0
quietly summarize value if role == "ng_ID_1990"
assert r(N) == 1
scalar f40 = r(mean)
display "ng_ID_1990 = " %20.6f f40
* f41 = el_ID_1990; expected 274100000.0
quietly summarize value if role == "el_ID_1990"
assert r(N) == 1
scalar f41 = r(mean)
display "el_ID_1990 = " %20.6f f41
* f42 = ng_over_el_ID_1990; expected 0.1576067128785115
scalar f42 = f40/f41
display "ng_over_el_ID_1990 = " %20.6f f42
* f43 = ng_IL_1990; expected 2238200000.0
quietly summarize value if role == "ng_IL_1990"
assert r(N) == 1
scalar f43 = r(mean)
display "ng_IL_1990 = " %20.6f f43
* f44 = el_IL_1990; expected 3260400000.0
quietly summarize value if role == "el_IL_1990"
assert r(N) == 1
scalar f44 = r(mean)
display "el_IL_1990 = " %20.6f f44
* f45 = ng_over_el_IL_1990; expected 0.6864801864801865
scalar f45 = f43/f44
display "ng_over_el_IL_1990 = " %20.6f f45
* f46 = ng_IN_1990; expected 756400000.0
quietly summarize value if role == "ng_IN_1990"
assert r(N) == 1
scalar f46 = r(mean)
display "ng_IN_1990 = " %20.6f f46
* f47 = el_IN_1990; expected 1519300000.0
quietly summarize value if role == "el_IN_1990"
assert r(N) == 1
scalar f47 = r(mean)
display "el_IN_1990 = " %20.6f f47
* f48 = ng_over_el_IN_1990; expected 0.49786085697360627
scalar f48 = f46/f47
display "ng_over_el_IN_1990 = " %20.6f f48
* f49 = ng_KS_1990; expected 319600000.0
quietly summarize value if role == "ng_KS_1990"
assert r(N) == 1
scalar f49 = r(mean)
display "ng_KS_1990 = " %20.6f f49
* f50 = el_KS_1990; expected 745000000.0
quietly summarize value if role == "el_KS_1990"
assert r(N) == 1
scalar f50 = r(mean)
display "el_KS_1990 = " %20.6f f50
* f51 = ng_over_el_KS_1990; expected 0.42899328859060404
scalar f51 = f49/f50
display "ng_over_el_KS_1990 = " %20.6f f51
* f52 = ng_KY_1990; expected 276100000.0
quietly summarize value if role == "ng_KY_1990"
assert r(N) == 1
scalar f52 = r(mean)
display "ng_KY_1990 = " %20.6f f52
* f53 = el_KY_1990; expected 957500000.0
quietly summarize value if role == "el_KY_1990"
assert r(N) == 1
scalar f53 = r(mean)
display "el_KY_1990 = " %20.6f f53
* f54 = ng_over_el_KY_1990; expected 0.288355091383812
scalar f54 = f52/f53
display "ng_over_el_KY_1990 = " %20.6f f54
* f55 = ng_LA_1990; expected 325200000.0
quietly summarize value if role == "ng_LA_1990"
assert r(N) == 1
scalar f55 = r(mean)
display "ng_LA_1990 = " %20.6f f55
* f56 = el_LA_1990; expected 1587500000.0
quietly summarize value if role == "el_LA_1990"
assert r(N) == 1
scalar f56 = r(mean)
display "el_LA_1990 = " %20.6f f56
* f57 = ng_over_el_LA_1990; expected 0.2048503937007874
scalar f57 = f55/f56
display "ng_over_el_LA_1990 = " %20.6f f57
* f58 = ng_MA_1990; expected 834700000.0
quietly summarize value if role == "ng_MA_1990"
assert r(N) == 1
scalar f58 = r(mean)
display "ng_MA_1990 = " %20.6f f58
* f59 = el_MA_1990; expected 1504900000.0
quietly summarize value if role == "el_MA_1990"
assert r(N) == 1
scalar f59 = r(mean)
display "el_MA_1990 = " %20.6f f59
* f60 = ng_over_el_MA_1990; expected 0.5546547943384943
scalar f60 = f58/f59
display "ng_over_el_MA_1990 = " %20.6f f60
* f61 = ng_MD_1990; expected 428500000.0
quietly summarize value if role == "ng_MD_1990"
assert r(N) == 1
scalar f61 = r(mean)
display "ng_MD_1990 = " %20.6f f61
* f62 = el_MD_1990; expected 1379800000.0
quietly summarize value if role == "el_MD_1990"
assert r(N) == 1
scalar f62 = r(mean)
display "el_MD_1990 = " %20.6f f62
* f63 = ng_over_el_MD_1990; expected 0.3105522539498478
scalar f63 = f61/f62
display "ng_over_el_MD_1990 = " %20.6f f63
* f64 = ng_ME_1990; expected 4900000.0
quietly summarize value if role == "ng_ME_1990"
assert r(N) == 1
scalar f64 = r(mean)
display "ng_ME_1990 = " %20.6f f64
* f65 = el_ME_1990; expected 365500000.0
quietly summarize value if role == "el_ME_1990"
assert r(N) == 1
scalar f65 = r(mean)
display "el_ME_1990 = " %20.6f f65
* f66 = ng_over_el_ME_1990; expected 0.013406292749658003
scalar f66 = f64/f65
display "ng_over_el_ME_1990 = " %20.6f f66
* f67 = ng_MI_1990; expected 1644200000.0
quietly summarize value if role == "ng_MI_1990"
assert r(N) == 1
scalar f67 = r(mean)
display "ng_MI_1990 = " %20.6f f67
* f68 = el_MI_1990; expected 1982500000.0
quietly summarize value if role == "el_MI_1990"
assert r(N) == 1
scalar f68 = r(mean)
display "el_MI_1990 = " %20.6f f68
* f69 = ng_over_el_MI_1990; expected 0.8293568726355611
scalar f69 = f67/f68
display "ng_over_el_MI_1990 = " %20.6f f69
* f70 = ng_MN_1990; expected 495300000.0
quietly summarize value if role == "ng_MN_1990"
assert r(N) == 1
scalar f70 = r(mean)
display "ng_MN_1990 = " %20.6f f70
* f71 = el_MN_1990; expected 1010600000.0
quietly summarize value if role == "el_MN_1990"
assert r(N) == 1
scalar f71 = r(mean)
display "el_MN_1990 = " %20.6f f71
* f72 = ng_over_el_MN_1990; expected 0.4901048881852365
scalar f72 = f70/f71
display "ng_over_el_MN_1990 = " %20.6f f72
* f73 = ng_MO_1990; expected 603900000.0
quietly summarize value if role == "ng_MO_1990"
assert r(N) == 1
scalar f73 = r(mean)
display "ng_MO_1990 = " %20.6f f73
* f74 = el_MO_1990; expected 1592700000.0
quietly summarize value if role == "el_MO_1990"
assert r(N) == 1
scalar f74 = r(mean)
display "el_MO_1990 = " %20.6f f74
* f75 = ng_over_el_MO_1990; expected 0.3791674514974572
scalar f75 = f73/f74
display "ng_over_el_MO_1990 = " %20.6f f75
* f76 = ng_MS_1990; expected 133600000.0
quietly summarize value if role == "ng_MS_1990"
assert r(N) == 1
scalar f76 = r(mean)
display "ng_MS_1990 = " %20.6f f76
* f77 = el_MS_1990; expected 845100000.0
quietly summarize value if role == "el_MS_1990"
assert r(N) == 1
scalar f77 = r(mean)
display "el_MS_1990 = " %20.6f f77
* f78 = ng_over_el_MS_1990; expected 0.15808780026032423
scalar f78 = f76/f77
display "ng_over_el_MS_1990 = " %20.6f f78
* f79 = ng_MT_1990; expected 77400000.0
quietly summarize value if role == "ng_MT_1990"
assert r(N) == 1
scalar f79 = r(mean)
display "ng_MT_1990 = " %20.6f f79
* f80 = el_MT_1990; expected 183000000.0
quietly summarize value if role == "el_MT_1990"
assert r(N) == 1
scalar f80 = r(mean)
display "el_MT_1990 = " %20.6f f80
* f81 = ng_over_el_MT_1990; expected 0.42295081967213116
scalar f81 = f79/f80
display "ng_over_el_MT_1990 = " %20.6f f81
* f82 = ng_NC_1990; expected 215900000.0
quietly summarize value if role == "ng_NC_1990"
assert r(N) == 1
scalar f82 = r(mean)
display "ng_NC_1990 = " %20.6f f82
* f83 = el_NC_1990; expected 2599400000.0
quietly summarize value if role == "el_NC_1990"
assert r(N) == 1
scalar f83 = r(mean)
display "el_NC_1990 = " %20.6f f83
* f84 = ng_over_el_NC_1990; expected 0.08305762868354236
scalar f84 = f82/f83
display "ng_over_el_NC_1990 = " %20.6f f84
* f85 = ng_ND_1990; expected 43200000.0
quietly summarize value if role == "ng_ND_1990"
assert r(N) == 1
scalar f85 = r(mean)
display "ng_ND_1990 = " %20.6f f85
* f86 = el_ND_1990; expected 184800000.0
quietly summarize value if role == "el_ND_1990"
assert r(N) == 1
scalar f86 = r(mean)
display "el_ND_1990 = " %20.6f f86
* f87 = ng_over_el_ND_1990; expected 0.23376623376623376
scalar f87 = f85/f86
display "ng_over_el_ND_1990 = " %20.6f f87
* f88 = ng_NE_1990; expected 190900000.0
quietly summarize value if role == "ng_NE_1990"
assert r(N) == 1
scalar f88 = r(mean)
display "ng_NE_1990 = " %20.6f f88
* f89 = el_NE_1990; expected 423400000.0
quietly summarize value if role == "el_NE_1990"
assert r(N) == 1
scalar f89 = r(mean)
display "el_NE_1990 = " %20.6f f89
* f90 = ng_over_el_NE_1990; expected 0.4508738781294284
scalar f90 = f88/f89
display "ng_over_el_NE_1990 = " %20.6f f90
* f91 = ng_NH_1990; expected 43700000.0
quietly summarize value if role == "ng_NH_1990"
assert r(N) == 1
scalar f91 = r(mean)
display "ng_NH_1990 = " %20.6f f91
* f92 = el_NH_1990; expected 356100000.0
quietly summarize value if role == "el_NH_1990"
assert r(N) == 1
scalar f92 = r(mean)
display "el_NH_1990 = " %20.6f f92
* f93 = ng_over_el_NH_1990; expected 0.12271833754563324
scalar f93 = f91/f92
display "ng_over_el_NH_1990 = " %20.6f f93
* f94 = ng_NJ_1990; expected 1132100000.0
quietly summarize value if role == "ng_NJ_1990"
assert r(N) == 1
scalar f94 = r(mean)
display "ng_NJ_1990 = " %20.6f f94
* f95 = el_NJ_1990; expected 2123400000.0
quietly summarize value if role == "el_NJ_1990"
assert r(N) == 1
scalar f95 = r(mean)
display "el_NJ_1990 = " %20.6f f95
* f96 = ng_over_el_NJ_1990; expected 0.5331543750588679
scalar f96 = f94/f95
display "ng_over_el_NJ_1990 = " %20.6f f96
* f97 = ng_NM_1990; expected 159500000.0
quietly summarize value if role == "ng_NM_1990"
assert r(N) == 1
scalar f97 = r(mean)
display "ng_NM_1990 = " %20.6f f97
* f98 = el_NM_1990; expected 318700000.0
quietly summarize value if role == "el_NM_1990"
assert r(N) == 1
scalar f98 = r(mean)
display "el_NM_1990 = " %20.6f f98
* f99 = ng_over_el_NM_1990; expected 0.5004706620646376
scalar f99 = f97/f98
display "ng_over_el_NM_1990 = " %20.6f f99
* f100 = ng_NV_1990; expected 97000000.0
quietly summarize value if role == "ng_NV_1990"
assert r(N) == 1
scalar f100 = r(mean)
display "ng_NV_1990 = " %20.6f f100
* f101 = el_NV_1990; expected 315900000.0
quietly summarize value if role == "el_NV_1990"
assert r(N) == 1
scalar f101 = r(mean)
display "el_NV_1990 = " %20.6f f101
* f102 = ng_over_el_NV_1990; expected 0.30705919594808484
scalar f102 = f100/f101
display "ng_over_el_NV_1990 = " %20.6f f102
* f103 = ng_NY_1990; expected 2501400000.0
quietly summarize value if role == "ng_NY_1990"
assert r(N) == 1
scalar f103 = r(mean)
display "ng_NY_1990 = " %20.6f f103
* f104 = el_NY_1990; expected 4414200000.0
quietly summarize value if role == "el_NY_1990"
assert r(N) == 1
scalar f104 = r(mean)
display "el_NY_1990 = " %20.6f f104
* f105 = ng_over_el_NY_1990; expected 0.5666711974989805
scalar f105 = f103/f104
display "ng_over_el_NY_1990 = " %20.6f f105
* f106 = ng_OH_1990; expected 1632300000.0
quietly summarize value if role == "ng_OH_1990"
assert r(N) == 1
scalar f106 = r(mean)
display "ng_OH_1990 = " %20.6f f106
* f107 = el_OH_1990; expected 3049000000.0
quietly summarize value if role == "el_OH_1990"
assert r(N) == 1
scalar f107 = r(mean)
display "el_OH_1990 = " %20.6f f107
* f108 = ng_over_el_OH_1990; expected 0.5353558543784848
scalar f108 = f106/f107
display "ng_over_el_OH_1990 = " %20.6f f108
* f109 = ng_OK_1990; expected 315000000.0
quietly summarize value if role == "ng_OK_1990"
assert r(N) == 1
scalar f109 = r(mean)
display "ng_OK_1990 = " %20.6f f109
* f110 = el_OK_1990; expected 1124500000.0
quietly summarize value if role == "el_OK_1990"
assert r(N) == 1
scalar f110 = r(mean)
display "el_OK_1990 = " %20.6f f110
* f111 = ng_over_el_OK_1990; expected 0.28012449977767895
scalar f111 = f109/f110
display "ng_over_el_OK_1990 = " %20.6f f111
* f112 = ng_OR_1990; expected 146500000.0
quietly summarize value if role == "ng_OR_1990"
assert r(N) == 1
scalar f112 = r(mean)
display "ng_OR_1990 = " %20.6f f112
* f113 = el_OR_1990; expected 727300000.0
quietly summarize value if role == "el_OR_1990"
assert r(N) == 1
scalar f113 = r(mean)
display "el_OR_1990 = " %20.6f f113
* f114 = ng_over_el_OR_1990; expected 0.20142994637701087
scalar f114 = f112/f113
display "ng_over_el_OR_1990 = " %20.6f f114
* f115 = ng_PA_1990; expected 1586700000.0
quietly summarize value if role == "ng_PA_1990"
assert r(N) == 1
scalar f115 = r(mean)
display "ng_PA_1990 = " %20.6f f115
* f116 = el_PA_1990; expected 3519400000.0
quietly summarize value if role == "el_PA_1990"
assert r(N) == 1
scalar f116 = r(mean)
display "el_PA_1990 = " %20.6f f116
* f117 = ng_over_el_PA_1990; expected 0.45084389384554185
scalar f117 = f115/f116
display "ng_over_el_PA_1990 = " %20.6f f117
* f118 = ng_RI_1990; expected 127900000.0
quietly summarize value if role == "ng_RI_1990"
assert r(N) == 1
scalar f118 = r(mean)
display "ng_RI_1990 = " %20.6f f118
* f119 = el_RI_1990; expected 233800000.0
quietly summarize value if role == "el_RI_1990"
assert r(N) == 1
scalar f119 = r(mean)
display "el_RI_1990 = " %20.6f f119
* f120 = ng_over_el_RI_1990; expected 0.5470487596236099
scalar f120 = f118/f119
display "ng_over_el_RI_1990 = " %20.6f f120
* f121 = ng_SC_1990; expected 131800000.0
quietly summarize value if role == "ng_SC_1990"
assert r(N) == 1
scalar f121 = r(mean)
display "ng_SC_1990 = " %20.6f f121
* f122 = el_SC_1990; expected 1305100000.0
quietly summarize value if role == "el_SC_1990"
assert r(N) == 1
scalar f122 = r(mean)
display "el_SC_1990 = " %20.6f f122
* f123 = ng_over_el_SC_1990; expected 0.10098843000536357
scalar f123 = f121/f122
display "ng_over_el_SC_1990 = " %20.6f f123
* f124 = ng_SD_1990; expected 52500000.0
quietly summarize value if role == "ng_SD_1990"
assert r(N) == 1
scalar f124 = r(mean)
display "ng_SD_1990 = " %20.6f f124
* f125 = el_SD_1990; expected 199200000.0
quietly summarize value if role == "el_SD_1990"
assert r(N) == 1
scalar f125 = r(mean)
display "el_SD_1990 = " %20.6f f125
* f126 = ng_over_el_SD_1990; expected 0.2635542168674699
scalar f126 = f124/f125
display "ng_over_el_SD_1990 = " %20.6f f126
* f127 = ng_TN_1990; expected 236800000.0
quietly summarize value if role == "ng_TN_1990"
assert r(N) == 1
scalar f127 = r(mean)
display "ng_TN_1990 = " %20.6f f127
* f128 = el_TN_1990; expected 1636600000.0
quietly summarize value if role == "el_TN_1990"
assert r(N) == 1
scalar f128 = r(mean)
display "el_TN_1990 = " %20.6f f128
* f129 = ng_over_el_TN_1990; expected 0.14469021141390687
scalar f129 = f127/f128
display "ng_over_el_TN_1990 = " %20.6f f129
* f130 = ng_TX_1990; expected 1216500000.0
quietly summarize value if role == "ng_TX_1990"
assert r(N) == 1
scalar f130 = r(mean)
display "ng_TX_1990 = " %20.6f f130
* f131 = el_TX_1990; expected 5947400000.0
quietly summarize value if role == "el_TX_1990"
assert r(N) == 1
scalar f131 = r(mean)
display "el_TX_1990 = " %20.6f f131
* f132 = ng_over_el_TX_1990; expected 0.20454316171772538
scalar f132 = f130/f131
display "ng_over_el_TX_1990 = " %20.6f f132
* f133 = ng_UT_1990; expected 229400000.0
quietly summarize value if role == "ng_UT_1990"
assert r(N) == 1
scalar f133 = r(mean)
display "ng_UT_1990 = " %20.6f f133
* f134 = el_UT_1990; expected 302900000.0
quietly summarize value if role == "el_UT_1990"
assert r(N) == 1
scalar f134 = r(mean)
display "el_UT_1990 = " %20.6f f134
* f135 = ng_over_el_UT_1990; expected 0.7573456586332122
scalar f135 = f133/f134
display "ng_over_el_UT_1990 = " %20.6f f135
* f136 = ng_VA_1990; expected 347100000.0
quietly summarize value if role == "ng_VA_1990"
assert r(N) == 1
scalar f136 = r(mean)
display "ng_VA_1990 = " %20.6f f136
* f137 = el_VA_1990; expected 2038600000.0
quietly summarize value if role == "el_VA_1990"
assert r(N) == 1
scalar f137 = r(mean)
display "el_VA_1990 = " %20.6f f137
* f138 = ng_over_el_VA_1990; expected 0.1702639066025704
scalar f138 = f136/f137
display "ng_over_el_VA_1990 = " %20.6f f138
* f139 = ng_VT_1990; expected 12400000.0
quietly summarize value if role == "ng_VT_1990"
assert r(N) == 1
scalar f139 = r(mean)
display "ng_VT_1990 = " %20.6f f139
* f140 = el_VT_1990; expected 167600000.0
quietly summarize value if role == "el_VT_1990"
assert r(N) == 1
scalar f140 = r(mean)
display "el_VT_1990 = " %20.6f f140
* f141 = ng_over_el_VT_1990; expected 0.07398568019093078
scalar f141 = f139/f140
display "ng_over_el_VT_1990 = " %20.6f f141
* f142 = ng_WA_1990; expected 202500000.0
quietly summarize value if role == "ng_WA_1990"
assert r(N) == 1
scalar f142 = r(mean)
display "ng_WA_1990 = " %20.6f f142
* f143 = el_WA_1990; expected 1265900000.0
quietly summarize value if role == "el_WA_1990"
assert r(N) == 1
scalar f143 = r(mean)
display "el_WA_1990 = " %20.6f f143
* f144 = ng_over_el_WA_1990; expected 0.15996524212023067
scalar f144 = f142/f143
display "ng_over_el_WA_1990 = " %20.6f f144
* f145 = ng_WI_1990; expected 654300000.0
quietly summarize value if role == "ng_WI_1990"
assert r(N) == 1
scalar f145 = r(mean)
display "ng_WI_1990 = " %20.6f f145
* f146 = el_WI_1990; expected 1087200000.0
quietly summarize value if role == "el_WI_1990"
assert r(N) == 1
scalar f146 = r(mean)
display "el_WI_1990 = " %20.6f f146
* f147 = ng_over_el_WI_1990; expected 0.6018211920529801
scalar f147 = f145/f146
display "ng_over_el_WI_1990 = " %20.6f f147
* f148 = ng_WV_1990; expected 210500000.0
quietly summarize value if role == "ng_WV_1990"
assert r(N) == 1
scalar f148 = r(mean)
display "ng_WV_1990 = " %20.6f f148
* f149 = el_WV_1990; expected 446800000.0
quietly summarize value if role == "el_WV_1990"
assert r(N) == 1
scalar f149 = r(mean)
display "el_WV_1990 = " %20.6f f149
* f150 = ng_over_el_WV_1990; expected 0.47112802148612354
scalar f150 = f148/f149
display "ng_over_el_WV_1990 = " %20.6f f150
* f151 = ng_WY_1990; expected 55500000.0
quietly summarize value if role == "ng_WY_1990"
assert r(N) == 1
scalar f151 = r(mean)
display "ng_WY_1990 = " %20.6f f151
* f152 = el_WY_1990; expected 102700000.0
quietly summarize value if role == "el_WY_1990"
assert r(N) == 1
scalar f152 = r(mean)
display "el_WY_1990 = " %20.6f f152
* f153 = ng_over_el_WY_1990; expected 0.5404089581304771
scalar f153 = f151/f152
display "ng_over_el_WY_1990 = " %20.6f f153
* f154 = ng_US_1990; expected 25439100000.0
quietly summarize value if role == "ng_US_1990"
assert r(N) == 1
scalar f154 = r(mean)
display "ng_US_1990 = " %20.6f f154
* f155 = el_US_1990; expected 72378400000.0
quietly summarize value if role == "el_US_1990"
assert r(N) == 1
scalar f155 = r(mean)
display "el_US_1990 = " %20.6f f155
* f156 = ng_over_el_US_1990; expected 0.3514736440706067
scalar f156 = f154/f155
display "ng_over_el_US_1990 = " %20.6f f156
* f157 = ng_AK_1991; expected 56600000.0
quietly summarize value if role == "ng_AK_1991"
assert r(N) == 1
scalar f157 = r(mean)
display "ng_AK_1991 = " %20.6f f157
* f158 = el_AK_1991; expected 171100000.0
quietly summarize value if role == "el_AK_1991"
assert r(N) == 1
scalar f158 = r(mean)
display "el_AK_1991 = " %20.6f f158
* f159 = ng_over_el_AK_1991; expected 0.3308007013442431
scalar f159 = f157/f158
display "ng_over_el_AK_1991 = " %20.6f f159
* f160 = ng_AL_1991; expected 325200000.0
quietly summarize value if role == "ng_AL_1991"
assert r(N) == 1
scalar f160 = r(mean)
display "ng_AL_1991 = " %20.6f f160
* f161 = el_AL_1991; expected 1424700000.0
quietly summarize value if role == "el_AL_1991"
assert r(N) == 1
scalar f161 = r(mean)
display "el_AL_1991 = " %20.6f f161
* f162 = ng_over_el_AL_1991; expected 0.22825858075384292
scalar f162 = f160/f161
display "ng_over_el_AL_1991 = " %20.6f f162
* f163 = ng_AR_1991; expected 202200000.0
quietly summarize value if role == "ng_AR_1991"
assert r(N) == 1
scalar f163 = r(mean)
display "ng_AR_1991 = " %20.6f f163
* f164 = el_AR_1991; expected 891600000.0
quietly summarize value if role == "el_AR_1991"
assert r(N) == 1
scalar f164 = r(mean)
display "el_AR_1991 = " %20.6f f164
* f165 = ng_over_el_AR_1991; expected 0.22678331090174966
scalar f165 = f163/f164
display "ng_over_el_AR_1991 = " %20.6f f165
* f166 = ng_AZ_1991; expected 219100000.0
quietly summarize value if role == "ng_AZ_1991"
assert r(N) == 1
scalar f166 = r(mean)
display "ng_AZ_1991 = " %20.6f f166
* f167 = el_AZ_1991; expected 1430300000.0
quietly summarize value if role == "el_AZ_1991"
assert r(N) == 1
scalar f167 = r(mean)
display "el_AZ_1991 = " %20.6f f167
* f168 = ng_over_el_AZ_1991; expected 0.15318464657764105
scalar f168 = f166/f167
display "ng_over_el_AZ_1991 = " %20.6f f168
* f169 = ng_CA_1991; expected 3190000000.0
quietly summarize value if role == "ng_CA_1991"
assert r(N) == 1
scalar f169 = r(mean)
display "ng_CA_1991 = " %20.6f f169
* f170 = el_CA_1991; expected 7120400000.0
quietly summarize value if role == "el_CA_1991"
assert r(N) == 1
scalar f170 = r(mean)
display "el_CA_1991 = " %20.6f f170
* f171 = ng_over_el_CA_1991; expected 0.44800853884613223
scalar f171 = f169/f170
display "ng_over_el_CA_1991 = " %20.6f f171
* f172 = ng_CO_1991; expected 447200000.0
quietly summarize value if role == "ng_CO_1991"
assert r(N) == 1
scalar f172 = r(mean)
display "ng_CO_1991 = " %20.6f f172
* f173 = el_CO_1991; expected 713800000.0
quietly summarize value if role == "el_CO_1991"
assert r(N) == 1
scalar f173 = r(mean)
display "el_CO_1991 = " %20.6f f173
* f174 = ng_over_el_CO_1991; expected 0.6265060240963856
scalar f174 = f172/f173
display "ng_over_el_CO_1991 = " %20.6f f174
* f175 = ng_CT_1991; expected 325100000.0
quietly summarize value if role == "ng_CT_1991"
assert r(N) == 1
scalar f175 = r(mean)
display "ng_CT_1991 = " %20.6f f175
* f176 = el_CT_1991; expected 1097400000.0
quietly summarize value if role == "el_CT_1991"
assert r(N) == 1
scalar f176 = r(mean)
display "el_CT_1991 = " %20.6f f176
* f177 = ng_over_el_CT_1991; expected 0.29624567158738835
scalar f177 = f175/f176
display "ng_over_el_CT_1991 = " %20.6f f177
* f178 = ng_DC_1991; expected 108100000.0
quietly summarize value if role == "ng_DC_1991"
assert r(N) == 1
scalar f178 = r(mean)
display "ng_DC_1991 = " %20.6f f178
* f179 = el_DC_1991; expected 104000000.0
quietly summarize value if role == "el_DC_1991"
assert r(N) == 1
scalar f179 = r(mean)
display "el_DC_1991 = " %20.6f f179
* f180 = ng_over_el_DC_1991; expected 1.039423076923077
scalar f180 = f178/f179
display "ng_over_el_DC_1991 = " %20.6f f180
* f181 = ng_DE_1991; expected 42100000.0
quietly summarize value if role == "ng_DE_1991"
assert r(N) == 1
scalar f181 = r(mean)
display "ng_DE_1991 = " %20.6f f181
* f182 = el_DE_1991; expected 243300000.0
quietly summarize value if role == "el_DE_1991"
assert r(N) == 1
scalar f182 = r(mean)
display "el_DE_1991 = " %20.6f f182
* f183 = ng_over_el_DE_1991; expected 0.1730374023838882
scalar f183 = f181/f182
display "ng_over_el_DE_1991 = " %20.6f f183
* f184 = ng_FL_1991; expected 115900000.0
quietly summarize value if role == "ng_FL_1991"
assert r(N) == 1
scalar f184 = r(mean)
display "ng_FL_1991 = " %20.6f f184
* f185 = el_FL_1991; expected 5759400000.0
quietly summarize value if role == "el_FL_1991"
assert r(N) == 1
scalar f185 = r(mean)
display "el_FL_1991 = " %20.6f f185
* f186 = ng_over_el_FL_1991; expected 0.020123623988609923
scalar f186 = f184/f185
display "ng_over_el_FL_1991 = " %20.6f f186
* f187 = ng_GA_1991; expected 647400000.0
quietly summarize value if role == "ng_GA_1991"
assert r(N) == 1
scalar f187 = r(mean)
display "ng_GA_1991 = " %20.6f f187
* f188 = el_GA_1991; expected 2264000000.0
quietly summarize value if role == "el_GA_1991"
assert r(N) == 1
scalar f188 = r(mean)
display "el_GA_1991 = " %20.6f f188
* f189 = ng_over_el_GA_1991; expected 0.2859540636042403
scalar f189 = f187/f188
display "ng_over_el_GA_1991 = " %20.6f f189
* f190 = ng_HI_1991; expected 12500000.0
quietly summarize value if role == "ng_HI_1991"
assert r(N) == 1
scalar f190 = r(mean)
display "ng_HI_1991 = " %20.6f f190
* f191 = el_HI_1991; expected 252000000.0
quietly summarize value if role == "el_HI_1991"
assert r(N) == 1
scalar f191 = r(mean)
display "el_HI_1991 = " %20.6f f191
* f192 = ng_over_el_HI_1991; expected 0.0496031746031746
scalar f192 = f190/f191
display "ng_over_el_HI_1991 = " %20.6f f192
* f193 = ng_IA_1991; expected 379300000.0
quietly summarize value if role == "ng_IA_1991"
assert r(N) == 1
scalar f193 = r(mean)
display "ng_IA_1991 = " %20.6f f193
* f194 = el_IA_1991; expected 866400000.0
quietly summarize value if role == "el_IA_1991"
assert r(N) == 1
scalar f194 = r(mean)
display "el_IA_1991 = " %20.6f f194
* f195 = ng_over_el_IA_1991; expected 0.4377885503231764
scalar f195 = f193/f194
display "ng_over_el_IA_1991 = " %20.6f f195
* f196 = ng_ID_1991; expected 53100000.0
quietly summarize value if role == "ng_ID_1991"
assert r(N) == 1
scalar f196 = r(mean)
display "ng_ID_1991 = " %20.6f f196
* f197 = el_ID_1991; expected 291600000.0
quietly summarize value if role == "el_ID_1991"
assert r(N) == 1
scalar f197 = r(mean)
display "el_ID_1991 = " %20.6f f197
* f198 = ng_over_el_ID_1991; expected 0.18209876543209877
scalar f198 = f196/f197
display "ng_over_el_ID_1991 = " %20.6f f198
* f199 = ng_IL_1991; expected 2310600000.0
quietly summarize value if role == "ng_IL_1991"
assert r(N) == 1
scalar f199 = r(mean)
display "ng_IL_1991 = " %20.6f f199
* f200 = el_IL_1991; expected 3549100000.0
quietly summarize value if role == "el_IL_1991"
assert r(N) == 1
scalar f200 = r(mean)
display "el_IL_1991 = " %20.6f f200
* f201 = ng_over_el_IL_1991; expected 0.6510382913978192
scalar f201 = f199/f200
display "ng_over_el_IL_1991 = " %20.6f f201
* f202 = ng_IN_1991; expected 798900000.0
quietly summarize value if role == "ng_IN_1991"
assert r(N) == 1
scalar f202 = r(mean)
display "ng_IN_1991 = " %20.6f f202
* f203 = el_IN_1991; expected 1630500000.0
quietly summarize value if role == "el_IN_1991"
assert r(N) == 1
scalar f203 = r(mean)
display "el_IN_1991 = " %20.6f f203
* f204 = ng_over_el_IN_1991; expected 0.48997240110395585
scalar f204 = f202/f203
display "ng_over_el_IN_1991 = " %20.6f f204
* f205 = ng_KS_1991; expected 327700000.0
quietly summarize value if role == "ng_KS_1991"
assert r(N) == 1
scalar f205 = r(mean)
display "ng_KS_1991 = " %20.6f f205
* f206 = el_KS_1991; expected 777400000.0
quietly summarize value if role == "el_KS_1991"
assert r(N) == 1
scalar f206 = r(mean)
display "el_KS_1991 = " %20.6f f206
* f207 = ng_over_el_KS_1991; expected 0.4215333161821456
scalar f207 = f205/f206
display "ng_over_el_KS_1991 = " %20.6f f207
* f208 = ng_KY_1991; expected 289700000.0
quietly summarize value if role == "ng_KY_1991"
assert r(N) == 1
scalar f208 = r(mean)
display "ng_KY_1991 = " %20.6f f208
* f209 = el_KY_1991; expected 1059500000.0
quietly summarize value if role == "el_KY_1991"
assert r(N) == 1
scalar f209 = r(mean)
display "el_KY_1991 = " %20.6f f209
* f210 = ng_over_el_KY_1991; expected 0.2734308636149127
scalar f210 = f208/f209
display "ng_over_el_KY_1991 = " %20.6f f210
* f211 = ng_LA_1991; expected 315000000.0
quietly summarize value if role == "ng_LA_1991"
assert r(N) == 1
scalar f211 = r(mean)
display "ng_LA_1991 = " %20.6f f211
* f212 = el_LA_1991; expected 1596000000.0
quietly summarize value if role == "el_LA_1991"
assert r(N) == 1
scalar f212 = r(mean)
display "el_LA_1991 = " %20.6f f212
* f213 = ng_over_el_LA_1991; expected 0.19736842105263158
scalar f213 = f211/f212
display "ng_over_el_LA_1991 = " %20.6f f213
* f214 = ng_MA_1991; expected 835400000.0
quietly summarize value if role == "ng_MA_1991"
assert r(N) == 1
scalar f214 = r(mean)
display "ng_MA_1991 = " %20.6f f214
* f215 = el_MA_1991; expected 1599200000.0
quietly summarize value if role == "el_MA_1991"
assert r(N) == 1
scalar f215 = r(mean)
display "el_MA_1991 = " %20.6f f215
* f216 = ng_over_el_MA_1991; expected 0.5223861930965483
scalar f216 = f214/f215
display "ng_over_el_MA_1991 = " %20.6f f216
* f217 = ng_MD_1991; expected 426500000.0
quietly summarize value if role == "ng_MD_1991"
assert r(N) == 1
scalar f217 = r(mean)
display "ng_MD_1991 = " %20.6f f217
* f218 = el_MD_1991; expected 1602600000.0
quietly summarize value if role == "el_MD_1991"
assert r(N) == 1
scalar f218 = r(mean)
display "el_MD_1991 = " %20.6f f218
* f219 = ng_over_el_MD_1991; expected 0.2661300386871334
scalar f219 = f217/f218
display "ng_over_el_MD_1991 = " %20.6f f219
* f220 = ng_ME_1991; expected 5000000.0
quietly summarize value if role == "ng_ME_1991"
assert r(N) == 1
scalar f220 = r(mean)
display "ng_ME_1991 = " %20.6f f220
* f221 = el_ME_1991; expected 399100000.0
quietly summarize value if role == "el_ME_1991"
assert r(N) == 1
scalar f221 = r(mean)
display "el_ME_1991 = " %20.6f f221
* f222 = ng_over_el_ME_1991; expected 0.012528188423953895
scalar f222 = f220/f221
display "ng_over_el_ME_1991 = " %20.6f f222
* f223 = ng_MI_1991; expected 1710000000.0
quietly summarize value if role == "ng_MI_1991"
assert r(N) == 1
scalar f223 = r(mean)
display "ng_MI_1991 = " %20.6f f223
* f224 = el_MI_1991; expected 2157900000.0
quietly summarize value if role == "el_MI_1991"
assert r(N) == 1
scalar f224 = r(mean)
display "el_MI_1991 = " %20.6f f224
* f225 = ng_over_el_MI_1991; expected 0.7924370916168497
scalar f225 = f223/f224
display "ng_over_el_MI_1991 = " %20.6f f225
* f226 = ng_MN_1991; expected 529400000.0
quietly summarize value if role == "ng_MN_1991"
assert r(N) == 1
scalar f226 = r(mean)
display "ng_MN_1991 = " %20.6f f226
* f227 = el_MN_1991; expected 1082900000.0
quietly summarize value if role == "el_MN_1991"
assert r(N) == 1
scalar f227 = r(mean)
display "el_MN_1991 = " %20.6f f227
* f228 = ng_over_el_MN_1991; expected 0.48887247206574935
scalar f228 = f226/f227
display "ng_over_el_MN_1991 = " %20.6f f228
* f229 = ng_MO_1991; expected 620200000.0
quietly summarize value if role == "ng_MO_1991"
assert r(N) == 1
scalar f229 = r(mean)
display "ng_MO_1991 = " %20.6f f229
* f230 = el_MO_1991; expected 1727700000.0
quietly summarize value if role == "el_MO_1991"
assert r(N) == 1
scalar f230 = r(mean)
display "el_MO_1991 = " %20.6f f230
* f231 = ng_over_el_MO_1991; expected 0.358974358974359
scalar f231 = f229/f230
display "ng_over_el_MO_1991 = " %20.6f f231
* f232 = ng_MS_1991; expected 134300000.0
quietly summarize value if role == "ng_MS_1991"
assert r(N) == 1
scalar f232 = r(mean)
display "ng_MS_1991 = " %20.6f f232
* f233 = el_MS_1991; expected 861000000.0
quietly summarize value if role == "el_MS_1991"
assert r(N) == 1
scalar f233 = r(mean)
display "el_MS_1991 = " %20.6f f233
* f234 = ng_over_el_MS_1991; expected 0.15598141695702672
scalar f234 = f232/f233
display "ng_over_el_MS_1991 = " %20.6f f234
* f235 = ng_MT_1991; expected 83200000.0
quietly summarize value if role == "ng_MT_1991"
assert r(N) == 1
scalar f235 = r(mean)
display "ng_MT_1991 = " %20.6f f235
* f236 = el_MT_1991; expected 199200000.0
quietly summarize value if role == "el_MT_1991"
assert r(N) == 1
scalar f236 = r(mean)
display "el_MT_1991 = " %20.6f f236
* f237 = ng_over_el_MT_1991; expected 0.41767068273092367
scalar f237 = f235/f236
display "ng_over_el_MT_1991 = " %20.6f f237
* f238 = ng_NC_1991; expected 236900000.0
quietly summarize value if role == "ng_NC_1991"
assert r(N) == 1
scalar f238 = r(mean)
display "ng_NC_1991 = " %20.6f f238
* f239 = el_NC_1991; expected 2732700000.0
quietly summarize value if role == "el_NC_1991"
assert r(N) == 1
scalar f239 = r(mean)
display "el_NC_1991 = " %20.6f f239
* f240 = ng_over_el_NC_1991; expected 0.08669081860431076
scalar f240 = f238/f239
display "ng_over_el_NC_1991 = " %20.6f f240
* f241 = ng_ND_1991; expected 49900000.0
quietly summarize value if role == "ng_ND_1991"
assert r(N) == 1
scalar f241 = r(mean)
display "ng_ND_1991 = " %20.6f f241
* f242 = el_ND_1991; expected 192400000.0
quietly summarize value if role == "el_ND_1991"
assert r(N) == 1
scalar f242 = r(mean)
display "el_ND_1991 = " %20.6f f242
* f243 = ng_over_el_ND_1991; expected 0.25935550935550933
scalar f243 = f241/f242
display "ng_over_el_ND_1991 = " %20.6f f243
* f244 = ng_NE_1991; expected 207500000.0
quietly summarize value if role == "ng_NE_1991"
assert r(N) == 1
scalar f244 = r(mean)
display "ng_NE_1991 = " %20.6f f244
* f245 = el_NE_1991; expected 435000000.0
quietly summarize value if role == "el_NE_1991"
assert r(N) == 1
scalar f245 = r(mean)
display "el_NE_1991 = " %20.6f f245
* f246 = ng_over_el_NE_1991; expected 0.47701149425287354
scalar f246 = f244/f245
display "ng_over_el_NE_1991 = " %20.6f f246
* f247 = ng_NH_1991; expected 40000000.0
quietly summarize value if role == "ng_NH_1991"
assert r(N) == 1
scalar f247 = r(mean)
display "ng_NH_1991 = " %20.6f f247
* f248 = el_NH_1991; expected 348400000.0
quietly summarize value if role == "el_NH_1991"
assert r(N) == 1
scalar f248 = r(mean)
display "el_NH_1991 = " %20.6f f248
* f249 = ng_over_el_NH_1991; expected 0.1148105625717566
scalar f249 = f247/f248
display "ng_over_el_NH_1991 = " %20.6f f249
* f250 = ng_NJ_1991; expected 1189500000.0
quietly summarize value if role == "ng_NJ_1991"
assert r(N) == 1
scalar f250 = r(mean)
display "ng_NJ_1991 = " %20.6f f250
* f251 = el_NJ_1991; expected 2329100000.0
quietly summarize value if role == "el_NJ_1991"
assert r(N) == 1
scalar f251 = r(mean)
display "el_NJ_1991 = " %20.6f f251
* f252 = ng_over_el_NJ_1991; expected 0.5107122923017474
scalar f252 = f250/f251
display "ng_over_el_NJ_1991 = " %20.6f f252
* f253 = ng_NM_1991; expected 160800000.0
quietly summarize value if role == "ng_NM_1991"
assert r(N) == 1
scalar f253 = r(mean)
display "ng_NM_1991 = " %20.6f f253
* f254 = el_NM_1991; expected 333000000.0
quietly summarize value if role == "el_NM_1991"
assert r(N) == 1
scalar f254 = r(mean)
display "el_NM_1991 = " %20.6f f254
* f255 = ng_over_el_NM_1991; expected 0.4828828828828829
scalar f255 = f253/f254
display "ng_over_el_NM_1991 = " %20.6f f255
* f256 = ng_NV_1991; expected 107300000.0
quietly summarize value if role == "ng_NV_1991"
assert r(N) == 1
scalar f256 = r(mean)
display "ng_NV_1991 = " %20.6f f256
* f257 = el_NV_1991; expected 340700000.0
quietly summarize value if role == "el_NV_1991"
assert r(N) == 1
scalar f257 = r(mean)
display "el_NV_1991 = " %20.6f f257
* f258 = ng_over_el_NV_1991; expected 0.3149398297622542
scalar f258 = f256/f257
display "ng_over_el_NV_1991 = " %20.6f f258
* f259 = ng_NY_1991; expected 2489500000.0
quietly summarize value if role == "ng_NY_1991"
assert r(N) == 1
scalar f259 = r(mean)
display "ng_NY_1991 = " %20.6f f259
* f260 = el_NY_1991; expected 4689900000.0
quietly summarize value if role == "el_NY_1991"
assert r(N) == 1
scalar f260 = r(mean)
display "el_NY_1991 = " %20.6f f260
* f261 = ng_over_el_NY_1991; expected 0.5308215526983517
scalar f261 = f259/f260
display "ng_over_el_NY_1991 = " %20.6f f261
* f262 = ng_OH_1991; expected 1698400000.0
quietly summarize value if role == "ng_OH_1991"
assert r(N) == 1
scalar f262 = r(mean)
display "ng_OH_1991 = " %20.6f f262
* f263 = el_OH_1991; expected 3339500000.0
quietly summarize value if role == "el_OH_1991"
assert r(N) == 1
scalar f263 = r(mean)
display "el_OH_1991 = " %20.6f f263
* f264 = ng_over_el_OH_1991; expected 0.5085791286120677
scalar f264 = f262/f263
display "ng_over_el_OH_1991 = " %20.6f f264
* f265 = ng_OK_1991; expected 326600000.0
quietly summarize value if role == "ng_OK_1991"
assert r(N) == 1
scalar f265 = r(mean)
display "ng_OK_1991 = " %20.6f f265
* f266 = el_OK_1991; expected 1077700000.0
quietly summarize value if role == "el_OK_1991"
assert r(N) == 1
scalar f266 = r(mean)
display "el_OK_1991 = " %20.6f f266
* f267 = ng_over_el_OK_1991; expected 0.3030527976245708
scalar f267 = f265/f266
display "ng_over_el_OK_1991 = " %20.6f f267
* f268 = ng_OR_1991; expected 161500000.0
quietly summarize value if role == "ng_OR_1991"
assert r(N) == 1
scalar f268 = r(mean)
display "ng_OR_1991 = " %20.6f f268
* f269 = el_OR_1991; expected 767600000.0
quietly summarize value if role == "el_OR_1991"
assert r(N) == 1
scalar f269 = r(mean)
display "el_OR_1991 = " %20.6f f269
* f270 = ng_over_el_OR_1991; expected 0.2103960396039604
scalar f270 = f268/f269
display "ng_over_el_OR_1991 = " %20.6f f270
* f271 = ng_PA_1991; expected 1641300000.0
quietly summarize value if role == "ng_PA_1991"
assert r(N) == 1
scalar f271 = r(mean)
display "ng_PA_1991 = " %20.6f f271
* f272 = el_PA_1991; expected 3794800000.0
quietly summarize value if role == "el_PA_1991"
assert r(N) == 1
scalar f272 = r(mean)
display "el_PA_1991 = " %20.6f f272
* f273 = ng_over_el_PA_1991; expected 0.43251291240645096
scalar f273 = f271/f272
display "ng_over_el_PA_1991 = " %20.6f f273
* f274 = ng_RI_1991; expected 132600000.0
quietly summarize value if role == "ng_RI_1991"
assert r(N) == 1
scalar f274 = r(mean)
display "ng_RI_1991 = " %20.6f f274
* f275 = el_RI_1991; expected 260400000.0
quietly summarize value if role == "el_RI_1991"
assert r(N) == 1
scalar f275 = r(mean)
display "el_RI_1991 = " %20.6f f275
* f276 = ng_over_el_RI_1991; expected 0.5092165898617511
scalar f276 = f274/f275
display "ng_over_el_RI_1991 = " %20.6f f276
* f277 = ng_SC_1991; expected 136900000.0
quietly summarize value if role == "ng_SC_1991"
assert r(N) == 1
scalar f277 = r(mean)
display "ng_SC_1991 = " %20.6f f277
* f278 = el_SC_1991; expected 1350500000.0
quietly summarize value if role == "el_SC_1991"
assert r(N) == 1
scalar f278 = r(mean)
display "el_SC_1991 = " %20.6f f278
* f279 = ng_over_el_SC_1991; expected 0.10136986301369863
scalar f279 = f277/f278
display "ng_over_el_SC_1991 = " %20.6f f279
* f280 = ng_SD_1991; expected 55400000.0
quietly summarize value if role == "ng_SD_1991"
assert r(N) == 1
scalar f280 = r(mean)
display "ng_SD_1991 = " %20.6f f280
* f281 = el_SD_1991; expected 210000000.0
quietly summarize value if role == "el_SD_1991"
assert r(N) == 1
scalar f281 = r(mean)
display "el_SD_1991 = " %20.6f f281
* f282 = ng_over_el_SD_1991; expected 0.2638095238095238
scalar f282 = f280/f281
display "ng_over_el_SD_1991 = " %20.6f f282
* f283 = ng_TN_1991; expected 256400000.0
quietly summarize value if role == "ng_TN_1991"
assert r(N) == 1
scalar f283 = r(mean)
display "ng_TN_1991 = " %20.6f f283
* f284 = el_TN_1991; expected 1671400000.0
quietly summarize value if role == "el_TN_1991"
assert r(N) == 1
scalar f284 = r(mean)
display "el_TN_1991 = " %20.6f f284
* f285 = ng_over_el_TN_1991; expected 0.15340433169797774
scalar f285 = f283/f284
display "ng_over_el_TN_1991 = " %20.6f f285
* f286 = ng_TX_1991; expected 1269400000.0
quietly summarize value if role == "ng_TX_1991"
assert r(N) == 1
scalar f286 = r(mean)
display "ng_TX_1991 = " %20.6f f286
* f287 = el_TX_1991; expected 6361300000.0
quietly summarize value if role == "el_TX_1991"
assert r(N) == 1
scalar f287 = r(mean)
display "el_TX_1991 = " %20.6f f287
* f288 = ng_over_el_TX_1991; expected 0.19955040636347918
scalar f288 = f286/f287
display "ng_over_el_TX_1991 = " %20.6f f288
* f289 = ng_UT_1991; expected 274900000.0
quietly summarize value if role == "ng_UT_1991"
assert r(N) == 1
scalar f289 = r(mean)
display "ng_UT_1991 = " %20.6f f289
* f290 = el_UT_1991; expected 317500000.0
quietly summarize value if role == "el_UT_1991"
assert r(N) == 1
scalar f290 = r(mean)
display "el_UT_1991 = " %20.6f f290
* f291 = ng_over_el_UT_1991; expected 0.8658267716535433
scalar f291 = f289/f290
display "ng_over_el_UT_1991 = " %20.6f f291
* f292 = ng_VA_1991; expected 368300000.0
quietly summarize value if role == "ng_VA_1991"
assert r(N) == 1
scalar f292 = r(mean)
display "ng_VA_1991 = " %20.6f f292
* f293 = el_VA_1991; expected 2173200000.0
quietly summarize value if role == "el_VA_1991"
assert r(N) == 1
scalar f293 = r(mean)
display "el_VA_1991 = " %20.6f f293
* f294 = ng_over_el_VA_1991; expected 0.16947358733664641
scalar f294 = f292/f293
display "ng_over_el_VA_1991 = " %20.6f f294
* f295 = ng_VT_1991; expected 13700000.0
quietly summarize value if role == "ng_VT_1991"
assert r(N) == 1
scalar f295 = r(mean)
display "ng_VT_1991 = " %20.6f f295
* f296 = el_VT_1991; expected 169900000.0
quietly summarize value if role == "el_VT_1991"
assert r(N) == 1
scalar f296 = r(mean)
display "el_VT_1991 = " %20.6f f296
* f297 = ng_over_el_VT_1991; expected 0.08063566804002355
scalar f297 = f295/f296
display "ng_over_el_VT_1991 = " %20.6f f297
* f298 = ng_WA_1991; expected 216500000.0
quietly summarize value if role == "ng_WA_1991"
assert r(N) == 1
scalar f298 = r(mean)
display "ng_WA_1991 = " %20.6f f298
* f299 = el_WA_1991; expected 1303900000.0
quietly summarize value if role == "el_WA_1991"
assert r(N) == 1
scalar f299 = r(mean)
display "el_WA_1991 = " %20.6f f299
* f300 = ng_over_el_WA_1991; expected 0.1660403405169108
scalar f300 = f298/f299
display "ng_over_el_WA_1991 = " %20.6f f300
* f301 = ng_WI_1991; expected 696300000.0
quietly summarize value if role == "ng_WI_1991"
assert r(N) == 1
scalar f301 = r(mean)
display "ng_WI_1991 = " %20.6f f301
* f302 = el_WI_1991; expected 1168300000.0
quietly summarize value if role == "el_WI_1991"
assert r(N) == 1
scalar f302 = r(mean)
display "el_WI_1991 = " %20.6f f302
* f303 = ng_over_el_WI_1991; expected 0.5959941795771634
scalar f303 = f301/f302
display "ng_over_el_WI_1991 = " %20.6f f303
* f304 = ng_WV_1991; expected 211900000.0
quietly summarize value if role == "ng_WV_1991"
assert r(N) == 1
scalar f304 = r(mean)
display "ng_WV_1991 = " %20.6f f304
* f305 = el_WV_1991; expected 479400000.0
quietly summarize value if role == "el_WV_1991"
assert r(N) == 1
scalar f305 = r(mean)
display "el_WV_1991 = " %20.6f f305
* f306 = ng_over_el_WV_1991; expected 0.44201084689194825
scalar f306 = f304/f305
display "ng_over_el_WV_1991 = " %20.6f f306
* f307 = ng_WY_1991; expected 56900000.0
quietly summarize value if role == "ng_WY_1991"
assert r(N) == 1
scalar f307 = r(mean)
display "ng_WY_1991 = " %20.6f f307
* f308 = el_WY_1991; expected 109200000.0
quietly summarize value if role == "el_WY_1991"
assert r(N) == 1
scalar f308 = r(mean)
display "el_WY_1991 = " %20.6f f308
* f309 = ng_over_el_WY_1991; expected 0.5210622710622711
scalar f309 = f307/f308
display "ng_over_el_WY_1991 = " %20.6f f309
* f310 = ng_US_1991; expected 26507900000.0
quietly summarize value if role == "ng_US_1991"
assert r(N) == 1
scalar f310 = r(mean)
display "ng_US_1991 = " %20.6f f310
* f311 = el_US_1991; expected 76828000000.0
quietly summarize value if role == "el_US_1991"
assert r(N) == 1
scalar f311 = r(mean)
display "el_US_1991 = " %20.6f f311
* f312 = ng_over_el_US_1991; expected 0.3450291560368616
scalar f312 = f310/f311
display "ng_over_el_US_1991 = " %20.6f f312
* f313 = ng_AK_1992; expected 54400000.0
quietly summarize value if role == "ng_AK_1992"
assert r(N) == 1
scalar f313 = r(mean)
display "ng_AK_1992 = " %20.6f f313
* f314 = el_AK_1992; expected 177500000.0
quietly summarize value if role == "el_AK_1992"
assert r(N) == 1
scalar f314 = r(mean)
display "el_AK_1992 = " %20.6f f314
* f315 = ng_over_el_AK_1992; expected 0.3064788732394366
scalar f315 = f313/f314
display "ng_over_el_AK_1992 = " %20.6f f315
* f316 = ng_AL_1992; expected 334600000.0
quietly summarize value if role == "ng_AL_1992"
assert r(N) == 1
scalar f316 = r(mean)
display "ng_AL_1992 = " %20.6f f316
* f317 = el_AL_1992; expected 1413400000.0
quietly summarize value if role == "el_AL_1992"
assert r(N) == 1
scalar f317 = r(mean)
display "el_AL_1992 = " %20.6f f317
* f318 = ng_over_el_AL_1992; expected 0.23673411631526814
scalar f318 = f316/f317
display "ng_over_el_AL_1992 = " %20.6f f318
* f319 = ng_AR_1992; expected 201200000.0
quietly summarize value if role == "ng_AR_1992"
assert r(N) == 1
scalar f319 = r(mean)
display "ng_AR_1992 = " %20.6f f319
* f320 = el_AR_1992; expected 864600000.0
quietly summarize value if role == "el_AR_1992"
assert r(N) == 1
scalar f320 = r(mean)
display "el_AR_1992 = " %20.6f f320
* f321 = ng_over_el_AR_1992; expected 0.23270876705991209
scalar f321 = f319/f320
display "ng_over_el_AR_1992 = " %20.6f f321
* f322 = ng_AZ_1992; expected 205500000.0
quietly summarize value if role == "ng_AZ_1992"
assert r(N) == 1
scalar f322 = r(mean)
display "ng_AZ_1992 = " %20.6f f322
* f323 = el_AZ_1992; expected 1555100000.0
quietly summarize value if role == "el_AZ_1992"
assert r(N) == 1
scalar f323 = r(mean)
display "el_AZ_1992 = " %20.6f f323
* f324 = ng_over_el_AZ_1992; expected 0.13214584271107968
scalar f324 = f322/f323
display "ng_over_el_AZ_1992 = " %20.6f f324
* f325 = ng_CA_1992; expected 2861900000.0
quietly summarize value if role == "ng_CA_1992"
assert r(N) == 1
scalar f325 = r(mean)
display "ng_CA_1992 = " %20.6f f325
* f326 = el_CA_1992; expected 7543700000.0
quietly summarize value if role == "el_CA_1992"
assert r(N) == 1
scalar f326 = r(mean)
display "el_CA_1992 = " %20.6f f326
* f327 = ng_over_el_CA_1992; expected 0.37937616819332687
scalar f327 = f325/f326
display "ng_over_el_CA_1992 = " %20.6f f327
* f328 = ng_CO_1992; expected 431700000.0
quietly summarize value if role == "ng_CO_1992"
assert r(N) == 1
scalar f328 = r(mean)
display "ng_CO_1992 = " %20.6f f328
* f329 = el_CO_1992; expected 735800000.0
quietly summarize value if role == "el_CO_1992"
assert r(N) == 1
scalar f329 = r(mean)
display "el_CO_1992 = " %20.6f f329
* f330 = ng_over_el_CO_1992; expected 0.5867083446588747
scalar f330 = f328/f329
display "ng_over_el_CO_1992 = " %20.6f f330
* f331 = ng_CT_1992; expected 379800000.0
quietly summarize value if role == "ng_CT_1992"
assert r(N) == 1
scalar f331 = r(mean)
display "ng_CT_1992 = " %20.6f f331
* f332 = el_CT_1992; expected 1162300000.0
quietly summarize value if role == "el_CT_1992"
assert r(N) == 1
scalar f332 = r(mean)
display "el_CT_1992 = " %20.6f f332
* f333 = ng_over_el_CT_1992; expected 0.32676589520777766
scalar f333 = f331/f332
display "ng_over_el_CT_1992 = " %20.6f f333
* f334 = ng_DC_1992; expected 126200000.0
quietly summarize value if role == "ng_DC_1992"
assert r(N) == 1
scalar f334 = r(mean)
display "ng_DC_1992 = " %20.6f f334
* f335 = el_DC_1992; expected 98400000.0
quietly summarize value if role == "el_DC_1992"
assert r(N) == 1
scalar f335 = r(mean)
display "el_DC_1992 = " %20.6f f335
* f336 = ng_over_el_DC_1992; expected 1.282520325203252
scalar f336 = f334/f335
display "ng_over_el_DC_1992 = " %20.6f f336
* f337 = ng_DE_1992; expected 50300000.0
quietly summarize value if role == "ng_DE_1992"
assert r(N) == 1
scalar f337 = r(mean)
display "ng_DE_1992 = " %20.6f f337
* f338 = el_DE_1992; expected 241300000.0
quietly summarize value if role == "el_DE_1992"
assert r(N) == 1
scalar f338 = r(mean)
display "el_DE_1992 = " %20.6f f338
* f339 = ng_over_el_DE_1992; expected 0.20845420638209697
scalar f339 = f337/f338
display "ng_over_el_DE_1992 = " %20.6f f339
* f340 = ng_FL_1992; expected 130500000.0
quietly summarize value if role == "ng_FL_1992"
assert r(N) == 1
scalar f340 = r(mean)
display "ng_FL_1992 = " %20.6f f340
* f341 = el_FL_1992; expected 5671200000.0
quietly summarize value if role == "el_FL_1992"
assert r(N) == 1
scalar f341 = r(mean)
display "el_FL_1992 = " %20.6f f341
* f342 = ng_over_el_FL_1992; expected 0.023011002962336012
scalar f342 = f340/f341
display "ng_over_el_FL_1992 = " %20.6f f342
* f343 = ng_GA_1992; expected 697200000.0
quietly summarize value if role == "ng_GA_1992"
assert r(N) == 1
scalar f343 = r(mean)
display "ng_GA_1992 = " %20.6f f343
* f344 = el_GA_1992; expected 2360600000.0
quietly summarize value if role == "el_GA_1992"
assert r(N) == 1
scalar f344 = r(mean)
display "el_GA_1992 = " %20.6f f344
* f345 = ng_over_el_GA_1992; expected 0.29534864017622636
scalar f345 = f343/f344
display "ng_over_el_GA_1992 = " %20.6f f345
* f346 = ng_HI_1992; expected 9900000.0
quietly summarize value if role == "ng_HI_1992"
assert r(N) == 1
scalar f346 = r(mean)
display "ng_HI_1992 = " %20.6f f346
* f347 = el_HI_1992; expected 265800000.0
quietly summarize value if role == "el_HI_1992"
assert r(N) == 1
scalar f347 = r(mean)
display "el_HI_1992 = " %20.6f f347
* f348 = ng_over_el_HI_1992; expected 0.03724604966139955
scalar f348 = f346/f347
display "ng_over_el_HI_1992 = " %20.6f f348
* f349 = ng_IA_1992; expected 391700000.0
quietly summarize value if role == "ng_IA_1992"
assert r(N) == 1
scalar f349 = r(mean)
display "ng_IA_1992 = " %20.6f f349
* f350 = el_IA_1992; expected 825300000.0
quietly summarize value if role == "el_IA_1992"
assert r(N) == 1
scalar f350 = r(mean)
display "el_IA_1992 = " %20.6f f350
* f351 = ng_over_el_IA_1992; expected 0.4746152914091845
scalar f351 = f349/f350
display "ng_over_el_IA_1992 = " %20.6f f351
* f352 = ng_ID_1992; expected 50500000.0
quietly summarize value if role == "ng_ID_1992"
assert r(N) == 1
scalar f352 = r(mean)
display "ng_ID_1992 = " %20.6f f352
* f353 = el_ID_1992; expected 282700000.0
quietly summarize value if role == "el_ID_1992"
assert r(N) == 1
scalar f353 = r(mean)
display "el_ID_1992 = " %20.6f f353
* f354 = ng_over_el_ID_1992; expected 0.17863459497700743
scalar f354 = f352/f353
display "ng_over_el_ID_1992 = " %20.6f f354
* f355 = ng_IL_1992; expected 2420100000.0
quietly summarize value if role == "ng_IL_1992"
assert r(N) == 1
scalar f355 = r(mean)
display "ng_IL_1992 = " %20.6f f355
* f356 = el_IL_1992; expected 3331900000.0
quietly summarize value if role == "el_IL_1992"
assert r(N) == 1
scalar f356 = r(mean)
display "el_IL_1992 = " %20.6f f356
* f357 = ng_over_el_IL_1992; expected 0.7263423272006962
scalar f357 = f355/f356
display "ng_over_el_IL_1992 = " %20.6f f357
* f358 = ng_IN_1992; expected 828800000.0
quietly summarize value if role == "ng_IN_1992"
assert r(N) == 1
scalar f358 = r(mean)
display "ng_IN_1992 = " %20.6f f358
* f359 = el_IN_1992; expected 1567000000.0
quietly summarize value if role == "el_IN_1992"
assert r(N) == 1
scalar f359 = r(mean)
display "el_IN_1992 = " %20.6f f359
* f360 = ng_over_el_IN_1992; expected 0.5289087428206765
scalar f360 = f358/f359
display "ng_over_el_IN_1992 = " %20.6f f360
* f361 = ng_KS_1992; expected 336200000.0
quietly summarize value if role == "ng_KS_1992"
assert r(N) == 1
scalar f361 = r(mean)
display "ng_KS_1992 = " %20.6f f361
* f362 = el_KS_1992; expected 700700000.0
quietly summarize value if role == "el_KS_1992"
assert r(N) == 1
scalar f362 = r(mean)
display "el_KS_1992 = " %20.6f f362
* f363 = ng_over_el_KS_1992; expected 0.47980590837733694
scalar f363 = f361/f362
display "ng_over_el_KS_1992 = " %20.6f f363
* f364 = ng_KY_1992; expected 310000000.0
quietly summarize value if role == "ng_KY_1992"
assert r(N) == 1
scalar f364 = r(mean)
display "ng_KY_1992 = " %20.6f f364
* f365 = el_KY_1992; expected 1013400000.0
quietly summarize value if role == "el_KY_1992"
assert r(N) == 1
scalar f365 = r(mean)
display "el_KY_1992 = " %20.6f f365
* f366 = ng_over_el_KY_1992; expected 0.3059009275705546
scalar f366 = f364/f365
display "ng_over_el_KY_1992 = " %20.6f f366
* f367 = ng_LA_1992; expected 309300000.0
quietly summarize value if role == "ng_LA_1992"
assert r(N) == 1
scalar f367 = r(mean)
display "ng_LA_1992 = " %20.6f f367
* f368 = el_LA_1992; expected 1592400000.0
quietly summarize value if role == "el_LA_1992"
assert r(N) == 1
scalar f368 = r(mean)
display "el_LA_1992 = " %20.6f f368
* f369 = ng_over_el_LA_1992; expected 0.19423511680482292
scalar f369 = f367/f368
display "ng_over_el_LA_1992 = " %20.6f f369
* f370 = ng_MA_1992; expected 948100000.0
quietly summarize value if role == "ng_MA_1992"
assert r(N) == 1
scalar f370 = r(mean)
display "ng_MA_1992 = " %20.6f f370
* f371 = el_MA_1992; expected 1651900000.0
quietly summarize value if role == "el_MA_1992"
assert r(N) == 1
scalar f371 = r(mean)
display "el_MA_1992 = " %20.6f f371
* f372 = ng_over_el_MA_1992; expected 0.573945154065016
scalar f372 = f370/f371
display "ng_over_el_MA_1992 = " %20.6f f372
* f373 = ng_MD_1992; expected 483300000.0
quietly summarize value if role == "ng_MD_1992"
assert r(N) == 1
scalar f373 = r(mean)
display "ng_MD_1992 = " %20.6f f373
* f374 = el_MD_1992; expected 1575500000.0
quietly summarize value if role == "el_MD_1992"
assert r(N) == 1
scalar f374 = r(mean)
display "el_MD_1992 = " %20.6f f374
* f375 = ng_over_el_MD_1992; expected 0.306759758806728
scalar f375 = f373/f374
display "ng_over_el_MD_1992 = " %20.6f f375
* f376 = ng_ME_1992; expected 6100000.0
quietly summarize value if role == "ng_ME_1992"
assert r(N) == 1
scalar f376 = r(mean)
display "ng_ME_1992 = " %20.6f f376
* f377 = el_ME_1992; expected 435500000.0
quietly summarize value if role == "el_ME_1992"
assert r(N) == 1
scalar f377 = r(mean)
display "el_ME_1992 = " %20.6f f377
* f378 = ng_over_el_ME_1992; expected 0.014006888633754305
scalar f378 = f376/f377
display "ng_over_el_ME_1992 = " %20.6f f378
* f379 = ng_MI_1992; expected 1811200000.0
quietly summarize value if role == "ng_MI_1992"
assert r(N) == 1
scalar f379 = r(mean)
display "ng_MI_1992 = " %20.6f f379
* f380 = el_MI_1992; expected 2081700000.0
quietly summarize value if role == "el_MI_1992"
assert r(N) == 1
scalar f380 = r(mean)
display "el_MI_1992 = " %20.6f f380
* f381 = ng_over_el_MI_1992; expected 0.8700581255704473
scalar f381 = f379/f380
display "ng_over_el_MI_1992 = " %20.6f f381
* f382 = ng_MN_1992; expected 551300000.0
quietly summarize value if role == "ng_MN_1992"
assert r(N) == 1
scalar f382 = r(mean)
display "ng_MN_1992 = " %20.6f f382
* f383 = el_MN_1992; expected 1040700000.0
quietly summarize value if role == "el_MN_1992"
assert r(N) == 1
scalar f383 = r(mean)
display "el_MN_1992 = " %20.6f f383
* f384 = ng_over_el_MN_1992; expected 0.5297395983472662
scalar f384 = f382/f383
display "ng_over_el_MN_1992 = " %20.6f f384
* f385 = ng_MO_1992; expected 595600000.0
quietly summarize value if role == "ng_MO_1992"
assert r(N) == 1
scalar f385 = r(mean)
display "ng_MO_1992 = " %20.6f f385
* f386 = el_MO_1992; expected 1583500000.0
quietly summarize value if role == "el_MO_1992"
assert r(N) == 1
scalar f386 = r(mean)
display "el_MO_1992 = " %20.6f f386
* f387 = ng_over_el_MO_1992; expected 0.37612882854436375
scalar f387 = f385/f386
display "ng_over_el_MO_1992 = " %20.6f f387
* f388 = ng_MS_1992; expected 131200000.0
quietly summarize value if role == "ng_MS_1992"
assert r(N) == 1
scalar f388 = r(mean)
display "ng_MS_1992 = " %20.6f f388
* f389 = el_MS_1992; expected 870900000.0
quietly summarize value if role == "el_MS_1992"
assert r(N) == 1
scalar f389 = r(mean)
display "el_MS_1992 = " %20.6f f389
* f390 = ng_over_el_MS_1992; expected 0.1506487541623608
scalar f390 = f388/f389
display "ng_over_el_MS_1992 = " %20.6f f390
* f391 = ng_MT_1992; expected 80100000.0
quietly summarize value if role == "ng_MT_1992"
assert r(N) == 1
scalar f391 = r(mean)
display "ng_MT_1992 = " %20.6f f391
* f392 = el_MT_1992; expected 191800000.0
quietly summarize value if role == "el_MT_1992"
assert r(N) == 1
scalar f392 = r(mean)
display "el_MT_1992 = " %20.6f f392
* f393 = ng_over_el_MT_1992; expected 0.4176225234619395
scalar f393 = f391/f392
display "ng_over_el_MT_1992 = " %20.6f f393
* f394 = ng_NC_1992; expected 281000000.0
quietly summarize value if role == "ng_NC_1992"
assert r(N) == 1
scalar f394 = r(mean)
display "ng_NC_1992 = " %20.6f f394
* f395 = el_NC_1992; expected 2819900000.0
quietly summarize value if role == "el_NC_1992"
assert r(N) == 1
scalar f395 = r(mean)
display "el_NC_1992 = " %20.6f f395
* f396 = ng_over_el_NC_1992; expected 0.09964892372069932
scalar f396 = f394/f395
display "ng_over_el_NC_1992 = " %20.6f f396
* f397 = ng_ND_1992; expected 48400000.0
quietly summarize value if role == "ng_ND_1992"
assert r(N) == 1
scalar f397 = r(mean)
display "ng_ND_1992 = " %20.6f f397
* f398 = el_ND_1992; expected 191100000.0
quietly summarize value if role == "el_ND_1992"
assert r(N) == 1
scalar f398 = r(mean)
display "el_ND_1992 = " %20.6f f398
* f399 = ng_over_el_ND_1992; expected 0.2532705389848247
scalar f399 = f397/f398
display "ng_over_el_ND_1992 = " %20.6f f399
* f400 = ng_NE_1992; expected 199500000.0
quietly summarize value if role == "ng_NE_1992"
assert r(N) == 1
scalar f400 = r(mean)
display "ng_NE_1992 = " %20.6f f400
* f401 = el_NE_1992; expected 411400000.0
quietly summarize value if role == "el_NE_1992"
assert r(N) == 1
scalar f401 = r(mean)
display "el_NE_1992 = " %20.6f f401
* f402 = ng_over_el_NE_1992; expected 0.4849295089936801
scalar f402 = f400/f401
display "ng_over_el_NE_1992 = " %20.6f f402
* f403 = ng_NH_1992; expected 48700000.0
quietly summarize value if role == "ng_NH_1992"
assert r(N) == 1
scalar f403 = r(mean)
display "ng_NH_1992 = " %20.6f f403
* f404 = el_NH_1992; expected 389400000.0
quietly summarize value if role == "el_NH_1992"
assert r(N) == 1
scalar f404 = r(mean)
display "el_NH_1992 = " %20.6f f404
* f405 = ng_over_el_NH_1992; expected 0.1250642013353878
scalar f405 = f403/f404
display "ng_over_el_NH_1992 = " %20.6f f405
* f406 = ng_NJ_1992; expected 1377100000.0
quietly summarize value if role == "ng_NJ_1992"
assert r(N) == 1
scalar f406 = r(mean)
display "ng_NJ_1992 = " %20.6f f406
* f407 = el_NJ_1992; expected 2232800000.0
quietly summarize value if role == "el_NJ_1992"
assert r(N) == 1
scalar f407 = r(mean)
display "el_NJ_1992 = " %20.6f f407
* f408 = ng_over_el_NJ_1992; expected 0.6167592260838409
scalar f408 = f406/f407
display "ng_over_el_NJ_1992 = " %20.6f f408
* f409 = ng_NM_1992; expected 149200000.0
quietly summarize value if role == "ng_NM_1992"
assert r(N) == 1
scalar f409 = r(mean)
display "ng_NM_1992 = " %20.6f f409
* f410 = el_NM_1992; expected 343600000.0
quietly summarize value if role == "el_NM_1992"
assert r(N) == 1
scalar f410 = r(mean)
display "el_NM_1992 = " %20.6f f410
* f411 = ng_over_el_NM_1992; expected 0.4342258440046566
scalar f411 = f409/f410
display "ng_over_el_NM_1992 = " %20.6f f411
* f412 = ng_NV_1992; expected 101700000.0
quietly summarize value if role == "ng_NV_1992"
assert r(N) == 1
scalar f412 = r(mean)
display "ng_NV_1992 = " %20.6f f412
* f413 = el_NV_1992; expected 375300000.0
quietly summarize value if role == "el_NV_1992"
assert r(N) == 1
scalar f413 = r(mean)
display "el_NV_1992 = " %20.6f f413
* f414 = ng_over_el_NV_1992; expected 0.2709832134292566
scalar f414 = f412/f413
display "ng_over_el_NV_1992 = " %20.6f f414
* f415 = ng_NY_1992; expected 2870800000.0
quietly summarize value if role == "ng_NY_1992"
assert r(N) == 1
scalar f415 = r(mean)
display "ng_NY_1992 = " %20.6f f415
* f416 = el_NY_1992; expected 4812900000.0
quietly summarize value if role == "el_NY_1992"
assert r(N) == 1
scalar f416 = r(mean)
display "el_NY_1992 = " %20.6f f416
* f417 = ng_over_el_NY_1992; expected 0.596480292547113
scalar f417 = f415/f416
display "ng_over_el_NY_1992 = " %20.6f f417
* f418 = ng_OH_1992; expected 1772600000.0
quietly summarize value if role == "ng_OH_1992"
assert r(N) == 1
scalar f418 = r(mean)
display "ng_OH_1992 = " %20.6f f418
* f419 = el_OH_1992; expected 3224500000.0
quietly summarize value if role == "el_OH_1992"
assert r(N) == 1
scalar f419 = r(mean)
display "el_OH_1992 = " %20.6f f419
* f420 = ng_over_el_OH_1992; expected 0.5497286400992402
scalar f420 = f418/f419
display "ng_over_el_OH_1992 = " %20.6f f420
* f421 = ng_OK_1992; expected 326100000.0
quietly summarize value if role == "ng_OK_1992"
assert r(N) == 1
scalar f421 = r(mean)
display "ng_OK_1992 = " %20.6f f421
* f422 = el_OK_1992; expected 1022200000.0
quietly summarize value if role == "el_OK_1992"
assert r(N) == 1
scalar f422 = r(mean)
display "el_OK_1992 = " %20.6f f422
* f423 = ng_over_el_OK_1992; expected 0.31901780473488556
scalar f423 = f421/f422
display "ng_over_el_OK_1992 = " %20.6f f423
* f424 = ng_OR_1992; expected 142600000.0
quietly summarize value if role == "ng_OR_1992"
assert r(N) == 1
scalar f424 = r(mean)
display "ng_OR_1992 = " %20.6f f424
* f425 = el_OR_1992; expected 749700000.0
quietly summarize value if role == "el_OR_1992"
assert r(N) == 1
scalar f425 = r(mean)
display "el_OR_1992 = " %20.6f f425
* f426 = ng_over_el_OR_1992; expected 0.1902094171001734
scalar f426 = f424/f425
display "ng_over_el_OR_1992 = " %20.6f f426
* f427 = ng_PA_1992; expected 1759600000.0
quietly summarize value if role == "ng_PA_1992"
assert r(N) == 1
scalar f427 = r(mean)
display "ng_PA_1992 = " %20.6f f427
* f428 = el_PA_1992; expected 3793300000.0
quietly summarize value if role == "el_PA_1992"
assert r(N) == 1
scalar f428 = r(mean)
display "el_PA_1992 = " %20.6f f428
* f429 = ng_over_el_PA_1992; expected 0.46387050852819445
scalar f429 = f427/f428
display "ng_over_el_PA_1992 = " %20.6f f429
* f430 = ng_RI_1992; expected 153600000.0
quietly summarize value if role == "ng_RI_1992"
assert r(N) == 1
scalar f430 = r(mean)
display "ng_RI_1992 = " %20.6f f430
* f431 = el_RI_1992; expected 264100000.0
quietly summarize value if role == "el_RI_1992"
assert r(N) == 1
scalar f431 = r(mean)
display "el_RI_1992 = " %20.6f f431
* f432 = ng_over_el_RI_1992; expected 0.581597879591064
scalar f432 = f430/f431
display "ng_over_el_RI_1992 = " %20.6f f432
* f433 = ng_SC_1992; expected 157400000.0
quietly summarize value if role == "ng_SC_1992"
assert r(N) == 1
scalar f433 = r(mean)
display "ng_SC_1992 = " %20.6f f433
* f434 = el_SC_1992; expected 1361400000.0
quietly summarize value if role == "el_SC_1992"
assert r(N) == 1
scalar f434 = r(mean)
display "el_SC_1992 = " %20.6f f434
* f435 = ng_over_el_SC_1992; expected 0.1156162773615396
scalar f435 = f433/f434
display "ng_over_el_SC_1992 = " %20.6f f435
* f436 = ng_SD_1992; expected 55500000.0
quietly summarize value if role == "ng_SD_1992"
assert r(N) == 1
scalar f436 = r(mean)
display "ng_SD_1992 = " %20.6f f436
* f437 = el_SD_1992; expected 201700000.0
quietly summarize value if role == "el_SD_1992"
assert r(N) == 1
scalar f437 = r(mean)
display "el_SD_1992 = " %20.6f f437
* f438 = ng_over_el_SD_1992; expected 0.2751611303916708
scalar f438 = f436/f437
display "ng_over_el_SD_1992 = " %20.6f f438
* f439 = ng_TN_1992; expected 287100000.0
quietly summarize value if role == "ng_TN_1992"
assert r(N) == 1
scalar f439 = r(mean)
display "ng_TN_1992 = " %20.6f f439
* f440 = el_TN_1992; expected 1681800000.0
quietly summarize value if role == "el_TN_1992"
assert r(N) == 1
scalar f440 = r(mean)
display "el_TN_1992 = " %20.6f f440
* f441 = ng_over_el_TN_1992; expected 0.17070995362112024
scalar f441 = f439/f440
display "ng_over_el_TN_1992 = " %20.6f f441
* f442 = ng_TX_1992; expected 1239800000.0
quietly summarize value if role == "ng_TX_1992"
assert r(N) == 1
scalar f442 = r(mean)
display "ng_TX_1992 = " %20.6f f442
* f443 = el_TX_1992; expected 6342700000.0
quietly summarize value if role == "el_TX_1992"
assert r(N) == 1
scalar f443 = r(mean)
display "el_TX_1992 = " %20.6f f443
* f444 = ng_over_el_TX_1992; expected 0.19546880665962446
scalar f444 = f442/f443
display "ng_over_el_TX_1992 = " %20.6f f444
* f445 = ng_UT_1992; expected 243000000.0
quietly summarize value if role == "ng_UT_1992"
assert r(N) == 1
scalar f445 = r(mean)
display "ng_UT_1992 = " %20.6f f445
* f446 = el_UT_1992; expected 314000000.0
quietly summarize value if role == "el_UT_1992"
assert r(N) == 1
scalar f446 = r(mean)
display "el_UT_1992 = " %20.6f f446
* f447 = ng_over_el_UT_1992; expected 0.7738853503184714
scalar f447 = f445/f446
display "ng_over_el_UT_1992 = " %20.6f f447
* f448 = ng_VA_1992; expected 417500000.0
quietly summarize value if role == "ng_VA_1992"
assert r(N) == 1
scalar f448 = r(mean)
display "ng_VA_1992 = " %20.6f f448
* f449 = el_VA_1992; expected 2273300000.0
quietly summarize value if role == "el_VA_1992"
assert r(N) == 1
scalar f449 = r(mean)
display "el_VA_1992 = " %20.6f f449
* f450 = ng_over_el_VA_1992; expected 0.1836537192627458
scalar f450 = f448/f449
display "ng_over_el_VA_1992 = " %20.6f f450
* f451 = ng_VT_1992; expected 16900000.0
quietly summarize value if role == "ng_VT_1992"
assert r(N) == 1
scalar f451 = r(mean)
display "ng_VT_1992 = " %20.6f f451
* f452 = el_VT_1992; expected 184200000.0
quietly summarize value if role == "el_VT_1992"
assert r(N) == 1
scalar f452 = r(mean)
display "el_VT_1992 = " %20.6f f452
* f453 = ng_over_el_VT_1992; expected 0.09174809989142237
scalar f453 = f451/f452
display "ng_over_el_VT_1992 = " %20.6f f453
* f454 = ng_WA_1992; expected 215200000.0
quietly summarize value if role == "ng_WA_1992"
assert r(N) == 1
scalar f454 = r(mean)
display "ng_WA_1992 = " %20.6f f454
* f455 = el_WA_1992; expected 1267700000.0
quietly summarize value if role == "el_WA_1992"
assert r(N) == 1
scalar f455 = r(mean)
display "el_WA_1992 = " %20.6f f455
* f456 = ng_over_el_WA_1992; expected 0.16975625147905657
scalar f456 = f454/f455
display "ng_over_el_WA_1992 = " %20.6f f456
* f457 = ng_WI_1992; expected 724800000.0
quietly summarize value if role == "ng_WI_1992"
assert r(N) == 1
scalar f457 = r(mean)
display "ng_WI_1992 = " %20.6f f457
* f458 = el_WI_1992; expected 1147600000.0
quietly summarize value if role == "el_WI_1992"
assert r(N) == 1
scalar f458 = r(mean)
display "el_WI_1992 = " %20.6f f458
* f459 = ng_over_el_WI_1992; expected 0.631578947368421
scalar f459 = f457/f458
display "ng_over_el_WI_1992 = " %20.6f f459
* f460 = ng_WV_1992; expected 222700000.0
quietly summarize value if role == "ng_WV_1992"
assert r(N) == 1
scalar f460 = r(mean)
display "ng_WV_1992 = " %20.6f f460
* f461 = el_WV_1992; expected 502000000.0
quietly summarize value if role == "el_WV_1992"
assert r(N) == 1
scalar f461 = r(mean)
display "el_WV_1992 = " %20.6f f461
* f462 = ng_over_el_WV_1992; expected 0.44362549800796813
scalar f462 = f460/f461
display "ng_over_el_WV_1992 = " %20.6f f462
* f463 = ng_WY_1992; expected 51400000.0
quietly summarize value if role == "ng_WY_1992"
assert r(N) == 1
scalar f463 = r(mean)
display "ng_WY_1992 = " %20.6f f463
* f464 = el_WY_1992; expected 107200000.0
quietly summarize value if role == "el_WY_1992"
assert r(N) == 1
scalar f464 = r(mean)
display "el_WY_1992 = " %20.6f f464
* f465 = ng_over_el_WY_1992; expected 0.47947761194029853
scalar f465 = f463/f464
display "ng_over_el_WY_1992 = " %20.6f f465
* f466 = ng_US_1992; expected 27598700000.0
quietly summarize value if role == "ng_US_1992"
assert r(N) == 1
scalar f466 = r(mean)
display "ng_US_1992 = " %20.6f f466
* f467 = el_US_1992; expected 76848400000.0
quietly summarize value if role == "el_US_1992"
assert r(N) == 1
scalar f467 = r(mean)
display "el_US_1992 = " %20.6f f467
* f468 = ng_over_el_US_1992; expected 0.3591317450981413
scalar f468 = f466/f467
display "ng_over_el_US_1992 = " %20.6f f468
* f469 = ng_AK_1993; expected 54900000.0
quietly summarize value if role == "ng_AK_1993"
assert r(N) == 1
scalar f469 = r(mean)
display "ng_AK_1993 = " %20.6f f469
* f470 = el_AK_1993; expected 181600000.0
quietly summarize value if role == "el_AK_1993"
assert r(N) == 1
scalar f470 = r(mean)
display "el_AK_1993 = " %20.6f f470
* f471 = ng_over_el_AK_1993; expected 0.30231277533039647
scalar f471 = f469/f470
display "ng_over_el_AK_1993 = " %20.6f f471
* f472 = ng_AL_1993; expected 364600000.0
quietly summarize value if role == "ng_AL_1993"
assert r(N) == 1
scalar f472 = r(mean)
display "ng_AL_1993 = " %20.6f f472
* f473 = el_AL_1993; expected 1544200000.0
quietly summarize value if role == "el_AL_1993"
assert r(N) == 1
scalar f473 = r(mean)
display "el_AL_1993 = " %20.6f f473
* f474 = ng_over_el_AL_1993; expected 0.23610931226525061
scalar f474 = f472/f473
display "ng_over_el_AL_1993 = " %20.6f f474
* f475 = ng_AR_1993; expected 244900000.0
quietly summarize value if role == "ng_AR_1993"
assert r(N) == 1
scalar f475 = r(mean)
display "ng_AR_1993 = " %20.6f f475
* f476 = el_AR_1993; expected 972800000.0
quietly summarize value if role == "el_AR_1993"
assert r(N) == 1
scalar f476 = r(mean)
display "el_AR_1993 = " %20.6f f476
* f477 = ng_over_el_AR_1993; expected 0.25174753289473684
scalar f477 = f475/f476
display "ng_over_el_AR_1993 = " %20.6f f477
* f478 = ng_AZ_1993; expected 202800000.0
quietly summarize value if role == "ng_AZ_1993"
assert r(N) == 1
scalar f478 = r(mean)
display "ng_AZ_1993 = " %20.6f f478
* f479 = el_AZ_1993; expected 1611400000.0
quietly summarize value if role == "el_AZ_1993"
assert r(N) == 1
scalar f479 = r(mean)
display "el_AZ_1993 = " %20.6f f479
* f480 = ng_over_el_AZ_1993; expected 0.12585329527119274
scalar f480 = f478/f479
display "ng_over_el_AZ_1993 = " %20.6f f480
* f481 = ng_CA_1993; expected 3123000000.0
quietly summarize value if role == "ng_CA_1993"
assert r(N) == 1
scalar f481 = r(mean)
display "ng_CA_1993 = " %20.6f f481
* f482 = el_CA_1993; expected 7613100000.0
quietly summarize value if role == "el_CA_1993"
assert r(N) == 1
scalar f482 = r(mean)
display "el_CA_1993 = " %20.6f f482
* f483 = ng_over_el_CA_1993; expected 0.41021397328289394
scalar f483 = f481/f482
display "ng_over_el_CA_1993 = " %20.6f f483
* f484 = ng_CO_1993; expected 480400000.0
quietly summarize value if role == "ng_CO_1993"
assert r(N) == 1
scalar f484 = r(mean)
display "ng_CO_1993 = " %20.6f f484
* f485 = el_CO_1993; expected 771500000.0
quietly summarize value if role == "el_CO_1993"
assert r(N) == 1
scalar f485 = r(mean)
display "el_CO_1993 = " %20.6f f485
* f486 = ng_over_el_CO_1993; expected 0.6226830848995464
scalar f486 = f484/f485
display "ng_over_el_CO_1993 = " %20.6f f486
* f487 = ng_CT_1993; expected 398100000.0
quietly summarize value if role == "ng_CT_1993"
assert r(N) == 1
scalar f487 = r(mean)
display "ng_CT_1993 = " %20.6f f487
* f488 = el_CT_1993; expected 1207400000.0
quietly summarize value if role == "el_CT_1993"
assert r(N) == 1
scalar f488 = r(mean)
display "el_CT_1993 = " %20.6f f488
* f489 = ng_over_el_CT_1993; expected 0.32971674672850754
scalar f489 = f487/f488
display "ng_over_el_CT_1993 = " %20.6f f489
* f490 = ng_DC_1993; expected 138300000.0
quietly summarize value if role == "ng_DC_1993"
assert r(N) == 1
scalar f490 = r(mean)
display "ng_DC_1993 = " %20.6f f490
* f491 = el_DC_1993; expected 117300000.0
quietly summarize value if role == "el_DC_1993"
assert r(N) == 1
scalar f491 = r(mean)
display "el_DC_1993 = " %20.6f f491
* f492 = ng_over_el_DC_1993; expected 1.1790281329923273
scalar f492 = f490/f491
display "ng_over_el_DC_1993 = " %20.6f f492
* f493 = ng_DE_1993; expected 55600000.0
quietly summarize value if role == "ng_DE_1993"
assert r(N) == 1
scalar f493 = r(mean)
display "ng_DE_1993 = " %20.6f f493
* f494 = el_DE_1993; expected 274400000.0
quietly summarize value if role == "el_DE_1993"
assert r(N) == 1
scalar f494 = r(mean)
display "el_DE_1993 = " %20.6f f494
* f495 = ng_over_el_DE_1993; expected 0.20262390670553937
scalar f495 = f493/f494
display "ng_over_el_DE_1993 = " %20.6f f495
* f496 = ng_FL_1993; expected 139700000.0
quietly summarize value if role == "ng_FL_1993"
assert r(N) == 1
scalar f496 = r(mean)
display "ng_FL_1993 = " %20.6f f496
* f497 = el_FL_1993; expected 6137000000.0
quietly summarize value if role == "el_FL_1993"
assert r(N) == 1
scalar f497 = r(mean)
display "el_FL_1993 = " %20.6f f497
* f498 = ng_over_el_FL_1993; expected 0.022763565259898973
scalar f498 = f496/f497
display "ng_over_el_FL_1993 = " %20.6f f498
* f499 = ng_GA_1993; expected 786500000.0
quietly summarize value if role == "ng_GA_1993"
assert r(N) == 1
scalar f499 = r(mean)
display "ng_GA_1993 = " %20.6f f499
* f500 = el_GA_1993; expected 2639600000.0
quietly summarize value if role == "el_GA_1993"
assert r(N) == 1
scalar f500 = r(mean)
display "el_GA_1993 = " %20.6f f500
* f501 = ng_over_el_GA_1993; expected 0.29796181239581754
scalar f501 = f499/f500
display "ng_over_el_GA_1993 = " %20.6f f501
* f502 = ng_HI_1993; expected 9800000.0
quietly summarize value if role == "ng_HI_1993"
assert r(N) == 1
scalar f502 = r(mean)
display "ng_HI_1993 = " %20.6f f502
* f503 = el_HI_1993; expected 303200000.0
quietly summarize value if role == "el_HI_1993"
assert r(N) == 1
scalar f503 = r(mean)
display "el_HI_1993 = " %20.6f f503
* f504 = ng_over_el_HI_1993; expected 0.032321899736147755
scalar f504 = f502/f503
display "ng_over_el_HI_1993 = " %20.6f f504
* f505 = ng_IA_1993; expected 456700000.0
quietly summarize value if role == "ng_IA_1993"
assert r(N) == 1
scalar f505 = r(mean)
display "ng_IA_1993 = " %20.6f f505
* f506 = el_IA_1993; expected 890100000.0
quietly summarize value if role == "el_IA_1993"
assert r(N) == 1
scalar f506 = r(mean)
display "el_IA_1993 = " %20.6f f506
* f507 = ng_over_el_IA_1993; expected 0.5130884170317942
scalar f507 = f505/f506
display "ng_over_el_IA_1993 = " %20.6f f507
* f508 = ng_ID_1993; expected 67600000.0
quietly summarize value if role == "ng_ID_1993"
assert r(N) == 1
scalar f508 = r(mean)
display "ng_ID_1993 = " %20.6f f508
* f509 = el_ID_1993; expected 311900000.0
quietly summarize value if role == "el_ID_1993"
assert r(N) == 1
scalar f509 = r(mean)
display "el_ID_1993 = " %20.6f f509
* f510 = ng_over_el_ID_1993; expected 0.21673613337608208
scalar f510 = f508/f509
display "ng_over_el_ID_1993 = " %20.6f f510
* f511 = ng_IL_1993; expected 2734600000.0
quietly summarize value if role == "ng_IL_1993"
assert r(N) == 1
scalar f511 = r(mean)
display "ng_IL_1993 = " %20.6f f511
* f512 = el_IL_1993; expected 3621700000.0
quietly summarize value if role == "el_IL_1993"
assert r(N) == 1
scalar f512 = r(mean)
display "el_IL_1993 = " %20.6f f512
* f513 = ng_over_el_IL_1993; expected 0.7550597785570312
scalar f513 = f511/f512
display "ng_over_el_IL_1993 = " %20.6f f513
* f514 = ng_IN_1993; expected 943700000.0
quietly summarize value if role == "ng_IN_1993"
assert r(N) == 1
scalar f514 = r(mean)
display "ng_IN_1993 = " %20.6f f514
* f515 = el_IN_1993; expected 1666400000.0
quietly summarize value if role == "el_IN_1993"
assert r(N) == 1
scalar f515 = r(mean)
display "el_IN_1993 = " %20.6f f515
* f516 = ng_over_el_IN_1993; expected 0.5663106096975516
scalar f516 = f514/f515
display "ng_over_el_IN_1993 = " %20.6f f516
* f517 = ng_KS_1993; expected 417100000.0
quietly summarize value if role == "ng_KS_1993"
assert r(N) == 1
scalar f517 = r(mean)
display "ng_KS_1993 = " %20.6f f517
* f518 = el_KS_1993; expected 785300000.0
quietly summarize value if role == "el_KS_1993"
assert r(N) == 1
scalar f518 = r(mean)
display "el_KS_1993 = " %20.6f f518
* f519 = ng_over_el_KS_1993; expected 0.5311345982427098
scalar f519 = f517/f518
display "ng_over_el_KS_1993 = " %20.6f f519
* f520 = ng_KY_1993; expected 351100000.0
quietly summarize value if role == "ng_KY_1993"
assert r(N) == 1
scalar f520 = r(mean)
display "ng_KY_1993 = " %20.6f f520
* f521 = el_KY_1993; expected 1096000000.0
quietly summarize value if role == "el_KY_1993"
assert r(N) == 1
scalar f521 = r(mean)
display "el_KY_1993 = " %20.6f f521
* f522 = ng_over_el_KY_1993; expected 0.32034671532846715
scalar f522 = f520/f521
display "ng_over_el_KY_1993 = " %20.6f f522
* f523 = ng_LA_1993; expected 345000000.0
quietly summarize value if role == "ng_LA_1993"
assert r(N) == 1
scalar f523 = r(mean)
display "ng_LA_1993 = " %20.6f f523
* f524 = el_LA_1993; expected 1740700000.0
quietly summarize value if role == "el_LA_1993"
assert r(N) == 1
scalar f524 = r(mean)
display "el_LA_1993 = " %20.6f f524
* f525 = ng_over_el_LA_1993; expected 0.19819612799448497
scalar f525 = f523/f524
display "ng_over_el_LA_1993 = " %20.6f f525
* f526 = ng_MA_1993; expected 1009600000.0
quietly summarize value if role == "ng_MA_1993"
assert r(N) == 1
scalar f526 = r(mean)
display "ng_MA_1993 = " %20.6f f526
* f527 = el_MA_1993; expected 1737100000.0
quietly summarize value if role == "el_MA_1993"
assert r(N) == 1
scalar f527 = r(mean)
display "el_MA_1993 = " %20.6f f527
* f528 = ng_over_el_MA_1993; expected 0.5811985493063151
scalar f528 = f526/f527
display "ng_over_el_MA_1993 = " %20.6f f528
* f529 = ng_MD_1993; expected 544500000.0
quietly summarize value if role == "ng_MD_1993"
assert r(N) == 1
scalar f529 = r(mean)
display "ng_MD_1993 = " %20.6f f529
* f530 = el_MD_1993; expected 1769800000.0
quietly summarize value if role == "el_MD_1993"
assert r(N) == 1
scalar f530 = r(mean)
display "el_MD_1993 = " %20.6f f530
* f531 = ng_over_el_MD_1993; expected 0.30766188269861
scalar f531 = f529/f530
display "ng_over_el_MD_1993 = " %20.6f f531
* f532 = ng_ME_1993; expected 6700000.0
quietly summarize value if role == "ng_ME_1993"
assert r(N) == 1
scalar f532 = r(mean)
display "ng_ME_1993 = " %20.6f f532
* f533 = el_ME_1993; expected 442700000.0
quietly summarize value if role == "el_ME_1993"
assert r(N) == 1
scalar f533 = r(mean)
display "el_ME_1993 = " %20.6f f533
* f534 = ng_over_el_ME_1993; expected 0.015134402529929975
scalar f534 = f532/f533
display "ng_over_el_ME_1993 = " %20.6f f534
* f535 = ng_MI_1993; expected 1862300000.0
quietly summarize value if role == "ng_MI_1993"
assert r(N) == 1
scalar f535 = r(mean)
display "ng_MI_1993 = " %20.6f f535
* f536 = el_MI_1993; expected 2184500000.0
quietly summarize value if role == "el_MI_1993"
assert r(N) == 1
scalar f536 = r(mean)
display "el_MI_1993 = " %20.6f f536
* f537 = ng_over_el_MI_1993; expected 0.8525062943465324
scalar f537 = f535/f536
display "ng_over_el_MI_1993 = " %20.6f f537
* f538 = ng_MN_1993; expected 655400000.0
quietly summarize value if role == "ng_MN_1993"
assert r(N) == 1
scalar f538 = r(mean)
display "ng_MN_1993 = " %20.6f f538
* f539 = el_MN_1993; expected 1105300000.0
quietly summarize value if role == "el_MN_1993"
assert r(N) == 1
scalar f539 = r(mean)
display "el_MN_1993 = " %20.6f f539
* f540 = ng_over_el_MN_1993; expected 0.5929611870080521
scalar f540 = f538/f539
display "ng_over_el_MN_1993 = " %20.6f f540
* f541 = ng_MO_1993; expected 720100000.0
quietly summarize value if role == "ng_MO_1993"
assert r(N) == 1
scalar f541 = r(mean)
display "ng_MO_1993 = " %20.6f f541
* f542 = el_MO_1993; expected 1756700000.0
quietly summarize value if role == "el_MO_1993"
assert r(N) == 1
scalar f542 = r(mean)
display "el_MO_1993 = " %20.6f f542
* f543 = ng_over_el_MO_1993; expected 0.40991632037342746
scalar f543 = f541/f542
display "ng_over_el_MO_1993 = " %20.6f f543
* f544 = ng_MS_1993; expected 148300000.0
quietly summarize value if role == "ng_MS_1993"
assert r(N) == 1
scalar f544 = r(mean)
display "ng_MS_1993 = " %20.6f f544
* f545 = el_MS_1993; expected 940400000.0
quietly summarize value if role == "el_MS_1993"
assert r(N) == 1
scalar f545 = r(mean)
display "el_MS_1993 = " %20.6f f545
* f546 = ng_over_el_MS_1993; expected 0.15769885155253083
scalar f546 = f544/f545
display "ng_over_el_MS_1993 = " %20.6f f546
* f547 = ng_MT_1993; expected 100200000.0
quietly summarize value if role == "ng_MT_1993"
assert r(N) == 1
scalar f547 = r(mean)
display "ng_MT_1993 = " %20.6f f547
* f548 = el_MT_1993; expected 207700000.0
quietly summarize value if role == "el_MT_1993"
assert r(N) == 1
scalar f548 = r(mean)
display "el_MT_1993 = " %20.6f f548
* f549 = ng_over_el_MT_1993; expected 0.4824265767934521
scalar f549 = f547/f548
display "ng_over_el_MT_1993 = " %20.6f f549
* f550 = ng_NC_1993; expected 329300000.0
quietly summarize value if role == "ng_NC_1993"
assert r(N) == 1
scalar f550 = r(mean)
display "ng_NC_1993 = " %20.6f f550
* f551 = el_NC_1993; expected 3086200000.0
quietly summarize value if role == "el_NC_1993"
assert r(N) == 1
scalar f551 = r(mean)
display "el_NC_1993 = " %20.6f f551
* f552 = ng_over_el_NC_1993; expected 0.10670079709675329
scalar f552 = f550/f551
display "ng_over_el_NC_1993 = " %20.6f f552
* f553 = ng_ND_1993; expected 56000000.0
quietly summarize value if role == "ng_ND_1993"
assert r(N) == 1
scalar f553 = r(mean)
display "ng_ND_1993 = " %20.6f f553
* f554 = el_ND_1993; expected 202500000.0
quietly summarize value if role == "el_ND_1993"
assert r(N) == 1
scalar f554 = r(mean)
display "el_ND_1993 = " %20.6f f554
* f555 = ng_over_el_ND_1993; expected 0.2765432098765432
scalar f555 = f553/f554
display "ng_over_el_ND_1993 = " %20.6f f555
* f556 = ng_NE_1993; expected 239500000.0
quietly summarize value if role == "ng_NE_1993"
assert r(N) == 1
scalar f556 = r(mean)
display "ng_NE_1993 = " %20.6f f556
* f557 = el_NE_1993; expected 451600000.0
quietly summarize value if role == "el_NE_1993"
assert r(N) == 1
scalar f557 = r(mean)
display "el_NE_1993 = " %20.6f f557
* f558 = ng_over_el_NE_1993; expected 0.5303365810451727
scalar f558 = f556/f557
display "ng_over_el_NE_1993 = " %20.6f f558
* f559 = ng_NH_1993; expected 49700000.0
quietly summarize value if role == "ng_NH_1993"
assert r(N) == 1
scalar f559 = r(mean)
display "ng_NH_1993 = " %20.6f f559
* f560 = el_NH_1993; expected 421000000.0
quietly summarize value if role == "el_NH_1993"
assert r(N) == 1
scalar f560 = r(mean)
display "el_NH_1993 = " %20.6f f560
* f561 = ng_over_el_NH_1993; expected 0.11805225653206651
scalar f561 = f559/f560
display "ng_over_el_NH_1993 = " %20.6f f561
* f562 = ng_NJ_1993; expected 1367400000.0
quietly summarize value if role == "ng_NJ_1993"
assert r(N) == 1
scalar f562 = r(mean)
display "ng_NJ_1993 = " %20.6f f562
* f563 = el_NJ_1993; expected 2514300000.0
quietly summarize value if role == "el_NJ_1993"
assert r(N) == 1
scalar f563 = r(mean)
display "el_NJ_1993 = " %20.6f f563
* f564 = ng_over_el_NJ_1993; expected 0.5438491826750984
scalar f564 = f562/f563
display "ng_over_el_NJ_1993 = " %20.6f f564
* f565 = ng_NM_1993; expected 173800000.0
quietly summarize value if role == "ng_NM_1993"
assert r(N) == 1
scalar f565 = r(mean)
display "ng_NM_1993 = " %20.6f f565
* f566 = el_NM_1993; expected 356500000.0
quietly summarize value if role == "el_NM_1993"
assert r(N) == 1
scalar f566 = r(mean)
display "el_NM_1993 = " %20.6f f566
* f567 = ng_over_el_NM_1993; expected 0.4875175315568022
scalar f567 = f565/f566
display "ng_over_el_NM_1993 = " %20.6f f567
* f568 = ng_NV_1993; expected 117600000.0
quietly summarize value if role == "ng_NV_1993"
assert r(N) == 1
scalar f568 = r(mean)
display "ng_NV_1993 = " %20.6f f568
* f569 = el_NV_1993; expected 408800000.0
quietly summarize value if role == "el_NV_1993"
assert r(N) == 1
scalar f569 = r(mean)
display "el_NV_1993 = " %20.6f f569
* f570 = ng_over_el_NV_1993; expected 0.2876712328767123
scalar f570 = f568/f569
display "ng_over_el_NV_1993 = " %20.6f f570
* f571 = ng_NY_1993; expected 3129400000.0
quietly summarize value if role == "ng_NY_1993"
assert r(N) == 1
scalar f571 = r(mean)
display "ng_NY_1993 = " %20.6f f571
* f572 = el_NY_1993; expected 5255700000.0
quietly summarize value if role == "el_NY_1993"
assert r(N) == 1
scalar f572 = r(mean)
display "el_NY_1993 = " %20.6f f572
* f573 = ng_over_el_NY_1993; expected 0.5954297239187929
scalar f573 = f571/f572
display "ng_over_el_NY_1993 = " %20.6f f573
* f574 = ng_OH_1993; expected 2022700000.0
quietly summarize value if role == "ng_OH_1993"
assert r(N) == 1
scalar f574 = r(mean)
display "ng_OH_1993 = " %20.6f f574
* f575 = el_OH_1993; expected 3507600000.0
quietly summarize value if role == "el_OH_1993"
assert r(N) == 1
scalar f575 = r(mean)
display "el_OH_1993 = " %20.6f f575
* f576 = ng_over_el_OH_1993; expected 0.5766621051431178
scalar f576 = f574/f575
display "ng_over_el_OH_1993 = " %20.6f f576
* f577 = ng_OK_1993; expected 386900000.0
quietly summarize value if role == "ng_OK_1993"
assert r(N) == 1
scalar f577 = r(mean)
display "ng_OK_1993 = " %20.6f f577
* f578 = el_OK_1993; expected 1135900000.0
quietly summarize value if role == "el_OK_1993"
assert r(N) == 1
scalar f578 = r(mean)
display "el_OK_1993 = " %20.6f f578
* f579 = ng_over_el_OK_1993; expected 0.3406109692754644
scalar f579 = f577/f578
display "ng_over_el_OK_1993 = " %20.6f f579
* f580 = ng_OR_1993; expected 191200000.0
quietly summarize value if role == "ng_OR_1993"
assert r(N) == 1
scalar f580 = r(mean)
display "ng_OR_1993 = " %20.6f f580
* f581 = el_OR_1993; expected 838100000.0
quietly summarize value if role == "el_OR_1993"
assert r(N) == 1
scalar f581 = r(mean)
display "el_OR_1993 = " %20.6f f581
* f582 = ng_over_el_OR_1993; expected 0.2281350674143897
scalar f582 = f580/f581
display "ng_over_el_OR_1993 = " %20.6f f582
* f583 = ng_PA_1993; expected 1839900000.0
quietly summarize value if role == "ng_PA_1993"
assert r(N) == 1
scalar f583 = r(mean)
display "ng_PA_1993 = " %20.6f f583
* f584 = el_PA_1993; expected 3959200000.0
quietly summarize value if role == "el_PA_1993"
assert r(N) == 1
scalar f584 = r(mean)
display "el_PA_1993 = " %20.6f f584
* f585 = ng_over_el_PA_1993; expected 0.4647150939583754
scalar f585 = f583/f584
display "ng_over_el_PA_1993 = " %20.6f f585
* f586 = ng_RI_1993; expected 161000000.0
quietly summarize value if role == "ng_RI_1993"
assert r(N) == 1
scalar f586 = r(mean)
display "ng_RI_1993 = " %20.6f f586
* f587 = el_RI_1993; expected 274600000.0
quietly summarize value if role == "el_RI_1993"
assert r(N) == 1
scalar f587 = r(mean)
display "el_RI_1993 = " %20.6f f587
* f588 = ng_over_el_RI_1993; expected 0.5863073561544064
scalar f588 = f586/f587
display "ng_over_el_RI_1993 = " %20.6f f588
* f589 = ng_SC_1993; expected 173800000.0
quietly summarize value if role == "ng_SC_1993"
assert r(N) == 1
scalar f589 = r(mean)
display "ng_SC_1993 = " %20.6f f589
* f590 = el_SC_1993; expected 1516500000.0
quietly summarize value if role == "el_SC_1993"
assert r(N) == 1
scalar f590 = r(mean)
display "el_SC_1993 = " %20.6f f590
* f591 = ng_over_el_SC_1993; expected 0.11460600065941312
scalar f591 = f589/f590
display "ng_over_el_SC_1993 = " %20.6f f591
* f592 = ng_SD_1993; expected 65900000.0
quietly summarize value if role == "ng_SD_1993"
assert r(N) == 1
scalar f592 = r(mean)
display "ng_SD_1993 = " %20.6f f592
* f593 = el_SD_1993; expected 218900000.0
quietly summarize value if role == "el_SD_1993"
assert r(N) == 1
scalar f593 = r(mean)
display "el_SD_1993 = " %20.6f f593
* f594 = ng_over_el_SD_1993; expected 0.30105070808588397
scalar f594 = f592/f593
display "ng_over_el_SD_1993 = " %20.6f f594
* f595 = ng_TN_1993; expected 335500000.0
quietly summarize value if role == "ng_TN_1993"
assert r(N) == 1
scalar f595 = r(mean)
display "ng_TN_1993 = " %20.6f f595
* f596 = el_TN_1993; expected 1738200000.0
quietly summarize value if role == "el_TN_1993"
assert r(N) == 1
scalar f596 = r(mean)
display "el_TN_1993 = " %20.6f f596
* f597 = ng_over_el_TN_1993; expected 0.19301576343343688
scalar f597 = f595/f596
display "ng_over_el_TN_1993 = " %20.6f f597
* f598 = ng_TX_1993; expected 1368800000.0
quietly summarize value if role == "ng_TX_1993"
assert r(N) == 1
scalar f598 = r(mean)
display "ng_TX_1993 = " %20.6f f598
* f599 = el_TX_1993; expected 7017300000.0
quietly summarize value if role == "el_TX_1993"
assert r(N) == 1
scalar f599 = r(mean)
display "el_TX_1993 = " %20.6f f599
* f600 = ng_over_el_TX_1993; expected 0.19506077836204808
scalar f600 = f598/f599
display "ng_over_el_TX_1993 = " %20.6f f600
* f601 = ng_UT_1993; expected 265800000.0
quietly summarize value if role == "ng_UT_1993"
assert r(N) == 1
scalar f601 = r(mean)
display "ng_UT_1993 = " %20.6f f601
* f602 = el_UT_1993; expected 323700000.0
quietly summarize value if role == "el_UT_1993"
assert r(N) == 1
scalar f602 = r(mean)
display "el_UT_1993 = " %20.6f f602
* f603 = ng_over_el_UT_1993; expected 0.8211306765523633
scalar f603 = f601/f602
display "ng_over_el_UT_1993 = " %20.6f f603
* f604 = ng_VA_1993; expected 491700000.0
quietly summarize value if role == "ng_VA_1993"
assert r(N) == 1
scalar f604 = r(mean)
display "ng_VA_1993 = " %20.6f f604
* f605 = el_VA_1993; expected 2458700000.0
quietly summarize value if role == "el_VA_1993"
assert r(N) == 1
scalar f605 = r(mean)
display "el_VA_1993 = " %20.6f f605
* f606 = ng_over_el_VA_1993; expected 0.19998373124008623
scalar f606 = f604/f605
display "ng_over_el_VA_1993 = " %20.6f f606
* f607 = ng_VT_1993; expected 15700000.0
quietly summarize value if role == "ng_VT_1993"
assert r(N) == 1
scalar f607 = r(mean)
display "ng_VT_1993 = " %20.6f f607
* f608 = el_VT_1993; expected 194000000.0
quietly summarize value if role == "el_VT_1993"
assert r(N) == 1
scalar f608 = r(mean)
display "el_VT_1993 = " %20.6f f608
* f609 = ng_over_el_VT_1993; expected 0.0809278350515464
scalar f609 = f607/f608
display "ng_over_el_VT_1993 = " %20.6f f609
* f610 = ng_WA_1993; expected 278300000.0
quietly summarize value if role == "ng_WA_1993"
assert r(N) == 1
scalar f610 = r(mean)
display "ng_WA_1993 = " %20.6f f610
* f611 = el_WA_1993; expected 1422200000.0
quietly summarize value if role == "el_WA_1993"
assert r(N) == 1
scalar f611 = r(mean)
display "el_WA_1993 = " %20.6f f611
* f612 = ng_over_el_WA_1993; expected 0.1956827450428913
scalar f612 = f610/f611
display "ng_over_el_WA_1993 = " %20.6f f612
* f613 = ng_WI_1993; expected 824700000.0
quietly summarize value if role == "ng_WI_1993"
assert r(N) == 1
scalar f613 = r(mean)
display "ng_WI_1993 = " %20.6f f613
* f614 = el_WI_1993; expected 1221900000.0
quietly summarize value if role == "el_WI_1993"
assert r(N) == 1
scalar f614 = r(mean)
display "el_WI_1993 = " %20.6f f614
* f615 = ng_over_el_WI_1993; expected 0.6749324821998527
scalar f615 = f613/f614
display "ng_over_el_WI_1993 = " %20.6f f615
* f616 = ng_WV_1993; expected 227000000.0
quietly summarize value if role == "ng_WV_1993"
assert r(N) == 1
scalar f616 = r(mean)
display "ng_WV_1993 = " %20.6f f616
* f617 = el_WV_1993; expected 547000000.0
quietly summarize value if role == "el_WV_1993"
assert r(N) == 1
scalar f617 = r(mean)
display "el_WV_1993 = " %20.6f f617
* f618 = ng_over_el_WV_1993; expected 0.4149908592321755
scalar f618 = f616/f617
display "ng_over_el_WV_1993 = " %20.6f f618
* f619 = ng_WY_1993; expected 60400000.0
quietly summarize value if role == "ng_WY_1993"
assert r(N) == 1
scalar f619 = r(mean)
display "ng_WY_1993 = " %20.6f f619
* f620 = el_WY_1993; expected 113600000.0
quietly summarize value if role == "el_WY_1993"
assert r(N) == 1
scalar f620 = r(mean)
display "el_WY_1993 = " %20.6f f620
* f621 = ng_over_el_WY_1993; expected 0.5316901408450704
scalar f621 = f619/f620
display "ng_over_el_WY_1993 = " %20.6f f621
* f622 = ng_US_1993; expected 30533300000.0
quietly summarize value if role == "ng_US_1993"
assert r(N) == 1
scalar f622 = r(mean)
display "ng_US_1993 = " %20.6f f622
* f623 = el_US_1993; expected 82813800000.0
quietly summarize value if role == "el_US_1993"
assert r(N) == 1
scalar f623 = r(mean)
display "el_US_1993 = " %20.6f f623
* f624 = ng_over_el_US_1993; expected 0.3686982121337265
scalar f624 = f622/f623
display "ng_over_el_US_1993 = " %20.6f f624
* f625 = ng_AK_1994; expected 53600000.0
quietly summarize value if role == "ng_AK_1994"
assert r(N) == 1
scalar f625 = r(mean)
display "ng_AK_1994 = " %20.6f f625
* f626 = el_AK_1994; expected 191100000.0
quietly summarize value if role == "el_AK_1994"
assert r(N) == 1
scalar f626 = r(mean)
display "el_AK_1994 = " %20.6f f626
* f627 = ng_over_el_AK_1994; expected 0.2804814233385662
scalar f627 = f625/f626
display "ng_over_el_AK_1994 = " %20.6f f627
* f628 = ng_AL_1994; expected 368500000.0
quietly summarize value if role == "ng_AL_1994"
assert r(N) == 1
scalar f628 = r(mean)
display "ng_AL_1994 = " %20.6f f628
* f629 = el_AL_1994; expected 1549900000.0
quietly summarize value if role == "el_AL_1994"
assert r(N) == 1
scalar f629 = r(mean)
display "el_AL_1994 = " %20.6f f629
* f630 = ng_over_el_AL_1994; expected 0.23775727466288146
scalar f630 = f628/f629
display "ng_over_el_AL_1994 = " %20.6f f630
* f631 = ng_AR_1994; expected 237200000.0
quietly summarize value if role == "ng_AR_1994"
assert r(N) == 1
scalar f631 = r(mean)
display "ng_AR_1994 = " %20.6f f631
* f632 = el_AR_1994; expected 939900000.0
quietly summarize value if role == "el_AR_1994"
assert r(N) == 1
scalar f632 = r(mean)
display "el_AR_1994 = " %20.6f f632
* f633 = ng_over_el_AR_1994; expected 0.2523672731141611
scalar f633 = f631/f632
display "ng_over_el_AR_1994 = " %20.6f f633
* f634 = ng_AZ_1994; expected 223700000.0
quietly summarize value if role == "ng_AZ_1994"
assert r(N) == 1
scalar f634 = r(mean)
display "ng_AZ_1994 = " %20.6f f634
* f635 = el_AZ_1994; expected 1693500000.0
quietly summarize value if role == "el_AZ_1994"
assert r(N) == 1
scalar f635 = r(mean)
display "el_AZ_1994 = " %20.6f f635
* f636 = ng_over_el_AZ_1994; expected 0.13209329790374963
scalar f636 = f634/f635
display "ng_over_el_AZ_1994 = " %20.6f f636
* f637 = ng_CA_1994; expected 3326300000.0
quietly summarize value if role == "ng_CA_1994"
assert r(N) == 1
scalar f637 = r(mean)
display "ng_CA_1994 = " %20.6f f637
* f638 = el_CA_1994; expected 7868900000.0
quietly summarize value if role == "el_CA_1994"
assert r(N) == 1
scalar f638 = r(mean)
display "el_CA_1994 = " %20.6f f638
* f639 = ng_over_el_CA_1994; expected 0.422714737765126
scalar f639 = f637/f638
display "ng_over_el_CA_1994 = " %20.6f f639
* f640 = ng_CO_1994; expected 489600000.0
quietly summarize value if role == "ng_CO_1994"
assert r(N) == 1
scalar f640 = r(mean)
display "ng_CO_1994 = " %20.6f f640
* f641 = el_CO_1994; expected 804600000.0
quietly summarize value if role == "el_CO_1994"
assert r(N) == 1
scalar f641 = r(mean)
display "el_CO_1994 = " %20.6f f641
* f642 = ng_over_el_CO_1994; expected 0.6085011185682326
scalar f642 = f640/f641
display "ng_over_el_CO_1994 = " %20.6f f642
* f643 = ng_CT_1994; expected 421700000.0
quietly summarize value if role == "ng_CT_1994"
assert r(N) == 1
scalar f643 = r(mean)
display "ng_CT_1994 = " %20.6f f643
* f644 = el_CT_1994; expected 1250300000.0
quietly summarize value if role == "el_CT_1994"
assert r(N) == 1
scalar f644 = r(mean)
display "el_CT_1994 = " %20.6f f644
* f645 = ng_over_el_CT_1994; expected 0.33727905302727346
scalar f645 = f643/f644
display "ng_over_el_CT_1994 = " %20.6f f645
* f646 = ng_DC_1994; expected 131500000.0
quietly summarize value if role == "ng_DC_1994"
assert r(N) == 1
scalar f646 = r(mean)
display "ng_DC_1994 = " %20.6f f646
* f647 = el_DC_1994; expected 117300000.0
quietly summarize value if role == "el_DC_1994"
assert r(N) == 1
scalar f647 = r(mean)
display "el_DC_1994 = " %20.6f f647
* f648 = ng_over_el_DC_1994; expected 1.1210571184995737
scalar f648 = f646/f647
display "ng_over_el_DC_1994 = " %20.6f f648
* f649 = ng_DE_1994; expected 63600000.0
quietly summarize value if role == "ng_DE_1994"
assert r(N) == 1
scalar f649 = r(mean)
display "ng_DE_1994 = " %20.6f f649
* f650 = el_DE_1994; expected 276800000.0
quietly summarize value if role == "el_DE_1994"
assert r(N) == 1
scalar f650 = r(mean)
display "el_DE_1994 = " %20.6f f650
* f651 = ng_over_el_DE_1994; expected 0.22976878612716764
scalar f651 = f649/f650
display "ng_over_el_DE_1994 = " %20.6f f651
* f652 = ng_FL_1994; expected 138300000.0
quietly summarize value if role == "ng_FL_1994"
assert r(N) == 1
scalar f652 = r(mean)
display "ng_FL_1994 = " %20.6f f652
* f653 = el_FL_1994; expected 6270500000.0
quietly summarize value if role == "el_FL_1994"
assert r(N) == 1
scalar f653 = r(mean)
display "el_FL_1994 = " %20.6f f653
* f654 = ng_over_el_FL_1994; expected 0.02205565744358504
scalar f654 = f652/f653
display "ng_over_el_FL_1994 = " %20.6f f654
* f655 = ng_GA_1994; expected 772000000.0
quietly summarize value if role == "ng_GA_1994"
assert r(N) == 1
scalar f655 = r(mean)
display "ng_GA_1994 = " %20.6f f655
* f656 = el_GA_1994; expected 2527000000.0
quietly summarize value if role == "el_GA_1994"
assert r(N) == 1
scalar f656 = r(mean)
display "el_GA_1994 = " %20.6f f656
* f657 = ng_over_el_GA_1994; expected 0.30550059358923626
scalar f657 = f655/f656
display "ng_over_el_GA_1994 = " %20.6f f657
* f658 = ng_HI_1994; expected 9700000.0
quietly summarize value if role == "ng_HI_1994"
assert r(N) == 1
scalar f658 = r(mean)
display "ng_HI_1994 = " %20.6f f658
* f659 = el_HI_1994; expected 318400000.0
quietly summarize value if role == "el_HI_1994"
assert r(N) == 1
scalar f659 = r(mean)
display "el_HI_1994 = " %20.6f f659
* f660 = ng_over_el_HI_1994; expected 0.030464824120603015
scalar f660 = f658/f659
display "ng_over_el_HI_1994 = " %20.6f f660
* f661 = ng_IA_1994; expected 422600000.0
quietly summarize value if role == "ng_IA_1994"
assert r(N) == 1
scalar f661 = r(mean)
display "ng_IA_1994 = " %20.6f f661
* f662 = el_IA_1994; expected 895100000.0
quietly summarize value if role == "el_IA_1994"
assert r(N) == 1
scalar f662 = r(mean)
display "el_IA_1994 = " %20.6f f662
* f663 = ng_over_el_IA_1994; expected 0.4721260194391688
scalar f663 = f661/f662
display "ng_over_el_IA_1994 = " %20.6f f663
* f664 = ng_ID_1994; expected 65000000.0
quietly summarize value if role == "ng_ID_1994"
assert r(N) == 1
scalar f664 = r(mean)
display "ng_ID_1994 = " %20.6f f664
* f665 = el_ID_1994; expected 316800000.0
quietly summarize value if role == "el_ID_1994"
assert r(N) == 1
scalar f665 = r(mean)
display "el_ID_1994 = " %20.6f f665
* f666 = ng_over_el_ID_1994; expected 0.20517676767676768
scalar f666 = f664/f665
display "ng_over_el_ID_1994 = " %20.6f f666
* f667 = ng_IL_1994; expected 2607700000.0
quietly summarize value if role == "ng_IL_1994"
assert r(N) == 1
scalar f667 = r(mean)
display "ng_IL_1994 = " %20.6f f667
* f668 = el_IL_1994; expected 3564300000.0
quietly summarize value if role == "el_IL_1994"
assert r(N) == 1
scalar f668 = r(mean)
display "el_IL_1994 = " %20.6f f668
* f669 = ng_over_el_IL_1994; expected 0.7316163061470695
scalar f669 = f667/f668
display "ng_over_el_IL_1994 = " %20.6f f669
* f670 = ng_IN_1994; expected 981800000.0
quietly summarize value if role == "ng_IN_1994"
assert r(N) == 1
scalar f670 = r(mean)
display "ng_IN_1994 = " %20.6f f670
* f671 = el_IN_1994; expected 1697300000.0
quietly summarize value if role == "el_IN_1994"
assert r(N) == 1
scalar f671 = r(mean)
display "el_IN_1994 = " %20.6f f671
* f672 = ng_over_el_IN_1994; expected 0.5784481234902492
scalar f672 = f670/f671
display "ng_over_el_IN_1994 = " %20.6f f672
* f673 = ng_KS_1994; expected 379200000.0
quietly summarize value if role == "ng_KS_1994"
assert r(N) == 1
scalar f673 = r(mean)
display "ng_KS_1994 = " %20.6f f673
* f674 = el_KS_1994; expected 799100000.0
quietly summarize value if role == "el_KS_1994"
assert r(N) == 1
scalar f674 = r(mean)
display "el_KS_1994 = " %20.6f f674
* f675 = ng_over_el_KS_1994; expected 0.47453385058190467
scalar f675 = f673/f674
display "ng_over_el_KS_1994 = " %20.6f f675
* f676 = ng_KY_1994; expected 341400000.0
quietly summarize value if role == "ng_KY_1994"
assert r(N) == 1
scalar f676 = r(mean)
display "ng_KY_1994 = " %20.6f f676
* f677 = el_KY_1994; expected 1125000000.0
quietly summarize value if role == "el_KY_1994"
assert r(N) == 1
scalar f677 = r(mean)
display "el_KY_1994 = " %20.6f f677
* f678 = ng_over_el_KY_1994; expected 0.30346666666666666
scalar f678 = f676/f677
display "ng_over_el_KY_1994 = " %20.6f f678
* f679 = ng_LA_1994; expected 330600000.0
quietly summarize value if role == "ng_LA_1994"
assert r(N) == 1
scalar f679 = r(mean)
display "ng_LA_1994 = " %20.6f f679
* f680 = el_LA_1994; expected 1722700000.0
quietly summarize value if role == "el_LA_1994"
assert r(N) == 1
scalar f680 = r(mean)
display "el_LA_1994 = " %20.6f f680
* f681 = ng_over_el_LA_1994; expected 0.19190805131479655
scalar f681 = f679/f680
display "ng_over_el_LA_1994 = " %20.6f f681
* f682 = ng_MA_1994; expected 1069800000.0
quietly summarize value if role == "ng_MA_1994"
assert r(N) == 1
scalar f682 = r(mean)
display "ng_MA_1994 = " %20.6f f682
* f683 = el_MA_1994; expected 1779100000.0
quietly summarize value if role == "el_MA_1994"
assert r(N) == 1
scalar f683 = r(mean)
display "el_MA_1994 = " %20.6f f683
* f684 = ng_over_el_MA_1994; expected 0.6013152717666236
scalar f684 = f682/f683
display "ng_over_el_MA_1994 = " %20.6f f684
* f685 = ng_MD_1994; expected 533100000.0
quietly summarize value if role == "ng_MD_1994"
assert r(N) == 1
scalar f685 = r(mean)
display "ng_MD_1994 = " %20.6f f685
* f686 = el_MD_1994; expected 1817400000.0
quietly summarize value if role == "el_MD_1994"
assert r(N) == 1
scalar f686 = r(mean)
display "el_MD_1994 = " %20.6f f686
* f687 = ng_over_el_MD_1994; expected 0.2933311323869264
scalar f687 = f685/f686
display "ng_over_el_MD_1994 = " %20.6f f687
* f688 = ng_ME_1994; expected 7000000.0
quietly summarize value if role == "ng_ME_1994"
assert r(N) == 1
scalar f688 = r(mean)
display "ng_ME_1994 = " %20.6f f688
* f689 = el_ME_1994; expected 454700000.0
quietly summarize value if role == "el_ME_1994"
assert r(N) == 1
scalar f689 = r(mean)
display "el_ME_1994 = " %20.6f f689
* f690 = ng_over_el_ME_1994; expected 0.015394765779634924
scalar f690 = f688/f689
display "ng_over_el_ME_1994 = " %20.6f f690
* f691 = ng_MI_1994; expected 1816700000.0
quietly summarize value if role == "ng_MI_1994"
assert r(N) == 1
scalar f691 = r(mean)
display "ng_MI_1994 = " %20.6f f691
* f692 = el_MI_1994; expected 2249200000.0
quietly summarize value if role == "el_MI_1994"
assert r(N) == 1
scalar f692 = r(mean)
display "el_MI_1994 = " %20.6f f692
* f693 = ng_over_el_MI_1994; expected 0.8077094077894362
scalar f693 = f691/f692
display "ng_over_el_MI_1994 = " %20.6f f693
* f694 = ng_MN_1994; expected 633700000.0
quietly summarize value if role == "ng_MN_1994"
assert r(N) == 1
scalar f694 = r(mean)
display "ng_MN_1994 = " %20.6f f694
* f695 = el_MN_1994; expected 1146100000.0
quietly summarize value if role == "el_MN_1994"
assert r(N) == 1
scalar f695 = r(mean)
display "el_MN_1994 = " %20.6f f695
* f696 = ng_over_el_MN_1994; expected 0.5529185934909694
scalar f696 = f694/f695
display "ng_over_el_MN_1994 = " %20.6f f696
* f697 = ng_MO_1994; expected 665400000.0
quietly summarize value if role == "ng_MO_1994"
assert r(N) == 1
scalar f697 = r(mean)
display "ng_MO_1994 = " %20.6f f697
* f698 = el_MO_1994; expected 1754400000.0
quietly summarize value if role == "el_MO_1994"
assert r(N) == 1
scalar f698 = r(mean)
display "el_MO_1994 = " %20.6f f698
* f699 = ng_over_el_MO_1994; expected 0.3792749658002736
scalar f699 = f697/f698
display "ng_over_el_MO_1994 = " %20.6f f699
* f700 = ng_MS_1994; expected 147800000.0
quietly summarize value if role == "ng_MS_1994"
assert r(N) == 1
scalar f700 = r(mean)
display "ng_MS_1994 = " %20.6f f700
* f701 = el_MS_1994; expected 963600000.0
quietly summarize value if role == "el_MS_1994"
assert r(N) == 1
scalar f701 = r(mean)
display "el_MS_1994 = " %20.6f f701
* f702 = ng_over_el_MS_1994; expected 0.15338314653383148
scalar f702 = f700/f701
display "ng_over_el_MS_1994 = " %20.6f f702
* f703 = ng_MT_1994; expected 97800000.0
quietly summarize value if role == "ng_MT_1994"
assert r(N) == 1
scalar f703 = r(mean)
display "ng_MT_1994 = " %20.6f f703
* f704 = el_MT_1994; expected 212600000.0
quietly summarize value if role == "el_MT_1994"
assert r(N) == 1
scalar f704 = r(mean)
display "el_MT_1994 = " %20.6f f704
* f705 = ng_over_el_MT_1994; expected 0.46001881467544686
scalar f705 = f703/f704
display "ng_over_el_MT_1994 = " %20.6f f705
* f706 = ng_NC_1994; expected 346200000.0
quietly summarize value if role == "ng_NC_1994"
assert r(N) == 1
scalar f706 = r(mean)
display "ng_NC_1994 = " %20.6f f706
* f707 = el_NC_1994; expected 3041000000.0
quietly summarize value if role == "el_NC_1994"
assert r(N) == 1
scalar f707 = r(mean)
display "el_NC_1994 = " %20.6f f707
* f708 = ng_over_el_NC_1994; expected 0.11384413022032226
scalar f708 = f706/f707
display "ng_over_el_NC_1994 = " %20.6f f708
* f709 = ng_ND_1994; expected 55300000.0
quietly summarize value if role == "ng_ND_1994"
assert r(N) == 1
scalar f709 = r(mean)
display "ng_ND_1994 = " %20.6f f709
* f710 = el_ND_1994; expected 206600000.0
quietly summarize value if role == "el_ND_1994"
assert r(N) == 1
scalar f710 = r(mean)
display "el_ND_1994 = " %20.6f f710
* f711 = ng_over_el_ND_1994; expected 0.2676669893514037
scalar f711 = f709/f710
display "ng_over_el_ND_1994 = " %20.6f f711
* f712 = ng_NE_1994; expected 222600000.0
quietly summarize value if role == "ng_NE_1994"
assert r(N) == 1
scalar f712 = r(mean)
display "ng_NE_1994 = " %20.6f f712
* f713 = el_NE_1994; expected 465400000.0
quietly summarize value if role == "el_NE_1994"
assert r(N) == 1
scalar f713 = r(mean)
display "el_NE_1994 = " %20.6f f713
* f714 = ng_over_el_NE_1994; expected 0.4782982380747744
scalar f714 = f712/f713
display "ng_over_el_NE_1994 = " %20.6f f714
* f715 = ng_NH_1994; expected 52300000.0
quietly summarize value if role == "ng_NH_1994"
assert r(N) == 1
scalar f715 = r(mean)
display "ng_NH_1994 = " %20.6f f715
* f716 = el_NH_1994; expected 442700000.0
quietly summarize value if role == "el_NH_1994"
assert r(N) == 1
scalar f716 = r(mean)
display "el_NH_1994 = " %20.6f f716
* f717 = ng_over_el_NH_1994; expected 0.11813869437542354
scalar f717 = f715/f716
display "ng_over_el_NH_1994 = " %20.6f f717
* f718 = ng_NJ_1994; expected 1542200000.0
quietly summarize value if role == "ng_NJ_1994"
assert r(N) == 1
scalar f718 = r(mean)
display "ng_NJ_1994 = " %20.6f f718
* f719 = el_NJ_1994; expected 2555900000.0
quietly summarize value if role == "el_NJ_1994"
assert r(N) == 1
scalar f719 = r(mean)
display "el_NJ_1994 = " %20.6f f719
* f720 = ng_over_el_NJ_1994; expected 0.6033882389764857
scalar f720 = f718/f719
display "ng_over_el_NJ_1994 = " %20.6f f720
* f721 = ng_NM_1994; expected 173200000.0
quietly summarize value if role == "ng_NM_1994"
assert r(N) == 1
scalar f721 = r(mean)
display "ng_NM_1994 = " %20.6f f721
* f722 = el_NM_1994; expected 372700000.0
quietly summarize value if role == "el_NM_1994"
assert r(N) == 1
scalar f722 = r(mean)
display "el_NM_1994 = " %20.6f f722
* f723 = ng_over_el_NM_1994; expected 0.46471693050711027
scalar f723 = f721/f722
display "ng_over_el_NM_1994 = " %20.6f f723
* f724 = ng_NV_1994; expected 141700000.0
quietly summarize value if role == "ng_NV_1994"
assert r(N) == 1
scalar f724 = r(mean)
display "ng_NV_1994 = " %20.6f f724
* f725 = el_NV_1994; expected 489800000.0
quietly summarize value if role == "el_NV_1994"
assert r(N) == 1
scalar f725 = r(mean)
display "el_NV_1994 = " %20.6f f725
* f726 = ng_over_el_NV_1994; expected 0.2893017558187015
scalar f726 = f724/f725
display "ng_over_el_NV_1994 = " %20.6f f726
* f727 = ng_NY_1994; expected 3370800000.0
quietly summarize value if role == "ng_NY_1994"
assert r(N) == 1
scalar f727 = r(mean)
display "ng_NY_1994 = " %20.6f f727
* f728 = el_NY_1994; expected 5434600000.0
quietly summarize value if role == "el_NY_1994"
assert r(N) == 1
scalar f728 = r(mean)
display "el_NY_1994 = " %20.6f f728
* f729 = ng_over_el_NY_1994; expected 0.6202480403341553
scalar f729 = f727/f728
display "ng_over_el_NY_1994 = " %20.6f f729
* f730 = ng_OH_1994; expected 2019800000.0
quietly summarize value if role == "ng_OH_1994"
assert r(N) == 1
scalar f730 = r(mean)
display "ng_OH_1994 = " %20.6f f730
* f731 = el_OH_1994; expected 3576400000.0
quietly summarize value if role == "el_OH_1994"
assert r(N) == 1
scalar f731 = r(mean)
display "el_OH_1994 = " %20.6f f731
* f732 = ng_over_el_OH_1994; expected 0.5647578570629683
scalar f732 = f730/f731
display "ng_over_el_OH_1994 = " %20.6f f732
* f733 = ng_OK_1994; expected 380300000.0
quietly summarize value if role == "ng_OK_1994"
assert r(N) == 1
scalar f733 = r(mean)
display "ng_OK_1994 = " %20.6f f733
* f734 = el_OK_1994; expected 1133600000.0
quietly summarize value if role == "el_OK_1994"
assert r(N) == 1
scalar f734 = r(mean)
display "el_OK_1994 = " %20.6f f734
* f735 = ng_over_el_OK_1994; expected 0.33547988708539167
scalar f735 = f733/f734
display "ng_over_el_OK_1994 = " %20.6f f735
* f736 = ng_OR_1994; expected 201600000.0
quietly summarize value if role == "ng_OR_1994"
assert r(N) == 1
scalar f736 = r(mean)
display "ng_OR_1994 = " %20.6f f736
* f737 = el_OR_1994; expected 876900000.0
quietly summarize value if role == "el_OR_1994"
assert r(N) == 1
scalar f737 = r(mean)
display "el_OR_1994 = " %20.6f f737
* f738 = ng_over_el_OR_1994; expected 0.22990078686281218
scalar f738 = f736/f737
display "ng_over_el_OR_1994 = " %20.6f f738
* f739 = ng_PA_1994; expected 1997200000.0
quietly summarize value if role == "ng_PA_1994"
assert r(N) == 1
scalar f739 = r(mean)
display "ng_PA_1994 = " %20.6f f739
* f740 = el_PA_1994; expected 4035400000.0
quietly summarize value if role == "el_PA_1994"
assert r(N) == 1
scalar f740 = r(mean)
display "el_PA_1994 = " %20.6f f740
* f741 = ng_over_el_PA_1994; expected 0.49491995836843933
scalar f741 = f739/f740
display "ng_over_el_PA_1994 = " %20.6f f741
* f742 = ng_RI_1994; expected 158500000.0
quietly summarize value if role == "ng_RI_1994"
assert r(N) == 1
scalar f742 = r(mean)
display "ng_RI_1994 = " %20.6f f742
* f743 = el_RI_1994; expected 276600000.0
quietly summarize value if role == "el_RI_1994"
assert r(N) == 1
scalar f743 = r(mean)
display "el_RI_1994 = " %20.6f f743
* f744 = ng_over_el_RI_1994; expected 0.5730296456977585
scalar f744 = f742/f743
display "ng_over_el_RI_1994 = " %20.6f f744
* f745 = ng_SC_1994; expected 179800000.0
quietly summarize value if role == "ng_SC_1994"
assert r(N) == 1
scalar f745 = r(mean)
display "ng_SC_1994 = " %20.6f f745
* f746 = el_SC_1994; expected 1491700000.0
quietly summarize value if role == "el_SC_1994"
assert r(N) == 1
scalar f746 = r(mean)
display "el_SC_1994 = " %20.6f f746
* f747 = ng_over_el_SC_1994; expected 0.12053361936046122
scalar f747 = f745/f746
display "ng_over_el_SC_1994 = " %20.6f f747
* f748 = ng_SD_1994; expected 63600000.0
quietly summarize value if role == "ng_SD_1994"
assert r(N) == 1
scalar f748 = r(mean)
display "ng_SD_1994 = " %20.6f f748
* f749 = el_SD_1994; expected 222100000.0
quietly summarize value if role == "el_SD_1994"
assert r(N) == 1
scalar f749 = r(mean)
display "el_SD_1994 = " %20.6f f749
* f750 = ng_over_el_SD_1994; expected 0.28635749662314275
scalar f750 = f748/f749
display "ng_over_el_SD_1994 = " %20.6f f750
* f751 = ng_TN_1994; expected 351600000.0
quietly summarize value if role == "ng_TN_1994"
assert r(N) == 1
scalar f751 = r(mean)
display "ng_TN_1994 = " %20.6f f751
* f752 = el_TN_1994; expected 1927900000.0
quietly summarize value if role == "el_TN_1994"
assert r(N) == 1
scalar f752 = r(mean)
display "el_TN_1994 = " %20.6f f752
* f753 = ng_over_el_TN_1994; expected 0.18237460449193424
scalar f753 = f751/f752
display "ng_over_el_TN_1994 = " %20.6f f753
* f754 = ng_TX_1994; expected 1278000000.0
quietly summarize value if role == "ng_TX_1994"
assert r(N) == 1
scalar f754 = r(mean)
display "ng_TX_1994 = " %20.6f f754
* f755 = el_TX_1994; expected 7254700000.0
quietly summarize value if role == "el_TX_1994"
assert r(N) == 1
scalar f755 = r(mean)
display "el_TX_1994 = " %20.6f f755
* f756 = ng_over_el_TX_1994; expected 0.17616166071650102
scalar f756 = f754/f755
display "ng_over_el_TX_1994 = " %20.6f f756
* f757 = ng_UT_1994; expected 242700000.0
quietly summarize value if role == "ng_UT_1994"
assert r(N) == 1
scalar f757 = r(mean)
display "ng_UT_1994 = " %20.6f f757
* f758 = el_UT_1994; expected 346300000.0
quietly summarize value if role == "el_UT_1994"
assert r(N) == 1
scalar f758 = r(mean)
display "el_UT_1994 = " %20.6f f758
* f759 = ng_over_el_UT_1994; expected 0.7008374241986717
scalar f759 = f757/f758
display "ng_over_el_UT_1994 = " %20.6f f759
* f760 = ng_VA_1994; expected 497600000.0
quietly summarize value if role == "ng_VA_1994"
assert r(N) == 1
scalar f760 = r(mean)
display "ng_VA_1994 = " %20.6f f760
* f761 = el_VA_1994; expected 2507200000.0
quietly summarize value if role == "el_VA_1994"
assert r(N) == 1
scalar f761 = r(mean)
display "el_VA_1994 = " %20.6f f761
* f762 = ng_over_el_VA_1994; expected 0.198468410976388
scalar f762 = f760/f761
display "ng_over_el_VA_1994 = " %20.6f f762
* f763 = ng_VT_1994; expected 16900000.0
quietly summarize value if role == "ng_VT_1994"
assert r(N) == 1
scalar f763 = r(mean)
display "ng_VT_1994 = " %20.6f f763
* f764 = el_VT_1994; expected 200000000.0
quietly summarize value if role == "el_VT_1994"
assert r(N) == 1
scalar f764 = r(mean)
display "el_VT_1994 = " %20.6f f764
* f765 = ng_over_el_VT_1994; expected 0.0845
scalar f765 = f763/f764
display "ng_over_el_VT_1994 = " %20.6f f765
* f766 = ng_WA_1994; expected 302800000.0
quietly summarize value if role == "ng_WA_1994"
assert r(N) == 1
scalar f766 = r(mean)
display "ng_WA_1994 = " %20.6f f766
* f767 = el_WA_1994; expected 1475500000.0
quietly summarize value if role == "el_WA_1994"
assert r(N) == 1
scalar f767 = r(mean)
display "el_WA_1994 = " %20.6f f767
* f768 = ng_over_el_WA_1994; expected 0.2052185699762792
scalar f768 = f766/f767
display "ng_over_el_WA_1994 = " %20.6f f768
* f769 = ng_WI_1994; expected 804700000.0
quietly summarize value if role == "ng_WI_1994"
assert r(N) == 1
scalar f769 = r(mean)
display "ng_WI_1994 = " %20.6f f769
* f770 = el_WI_1994; expected 1249900000.0
quietly summarize value if role == "el_WI_1994"
assert r(N) == 1
scalar f770 = r(mean)
display "el_WI_1994 = " %20.6f f770
* f771 = ng_over_el_WI_1994; expected 0.6438115049203936
scalar f771 = f769/f770
display "ng_over_el_WI_1994 = " %20.6f f771
* f772 = ng_WV_1994; expected 234400000.0
quietly summarize value if role == "ng_WV_1994"
assert r(N) == 1
scalar f772 = r(mean)
display "ng_WV_1994 = " %20.6f f772
* f773 = el_WV_1994; expected 551300000.0
quietly summarize value if role == "el_WV_1994"
assert r(N) == 1
scalar f773 = r(mean)
display "el_WV_1994 = " %20.6f f773
* f774 = ng_over_el_WV_1994; expected 0.4251768547070561
scalar f774 = f772/f773
display "ng_over_el_WV_1994 = " %20.6f f774
* f775 = ng_WY_1994; expected 59000000.0
quietly summarize value if role == "ng_WY_1994"
assert r(N) == 1
scalar f775 = r(mean)
display "ng_WY_1994 = " %20.6f f775
* f776 = el_WY_1994; expected 112600000.0
quietly summarize value if role == "el_WY_1994"
assert r(N) == 1
scalar f776 = r(mean)
display "el_WY_1994 = " %20.6f f776
* f777 = ng_over_el_WY_1994; expected 0.5239786856127886
scalar f777 = f775/f776
display "ng_over_el_WY_1994 = " %20.6f f777
* f778 = ng_US_1994; expected 31028300000.0
quietly summarize value if role == "ng_US_1994"
assert r(N) == 1
scalar f778 = r(mean)
display "ng_US_1994 = " %20.6f f778
* f779 = el_US_1994; expected 84552300000.0
quietly summarize value if role == "el_US_1994"
assert r(N) == 1
scalar f779 = r(mean)
display "el_US_1994 = " %20.6f f779
* f780 = ng_over_el_US_1994; expected 0.3669716849807752
scalar f780 = f778/f779
display "ng_over_el_US_1994 = " %20.6f f780
* f781 = ng_AK_1995; expected 55300000.0
quietly summarize value if role == "ng_AK_1995"
assert r(N) == 1
scalar f781 = r(mean)
display "ng_AK_1995 = " %20.6f f781
* f782 = el_AK_1995; expected 192500000.0
quietly summarize value if role == "el_AK_1995"
assert r(N) == 1
scalar f782 = r(mean)
display "el_AK_1995 = " %20.6f f782
* f783 = ng_over_el_AK_1995; expected 0.2872727272727273
scalar f783 = f781/f782
display "ng_over_el_AK_1995 = " %20.6f f783
* f784 = ng_AL_1995; expected 340100000.0
quietly summarize value if role == "ng_AL_1995"
assert r(N) == 1
scalar f784 = r(mean)
display "ng_AL_1995 = " %20.6f f784
* f785 = el_AL_1995; expected 1630900000.0
quietly summarize value if role == "el_AL_1995"
assert r(N) == 1
scalar f785 = r(mean)
display "el_AL_1995 = " %20.6f f785
* f786 = ng_over_el_AL_1995; expected 0.2085351646330247
scalar f786 = f784/f785
display "ng_over_el_AL_1995 = " %20.6f f786
* f787 = ng_AR_1995; expected 225300000.0
quietly summarize value if role == "ng_AR_1995"
assert r(N) == 1
scalar f787 = r(mean)
display "ng_AR_1995 = " %20.6f f787
* f788 = el_AR_1995; expected 991400000.0
quietly summarize value if role == "el_AR_1995"
assert r(N) == 1
scalar f788 = r(mean)
display "el_AR_1995 = " %20.6f f788
* f789 = ng_over_el_AR_1995; expected 0.22725438773451684
scalar f789 = f787/f788
display "ng_over_el_AR_1995 = " %20.6f f789
* f790 = ng_AZ_1995; expected 210400000.0
quietly summarize value if role == "ng_AZ_1995"
assert r(N) == 1
scalar f790 = r(mean)
display "ng_AZ_1995 = " %20.6f f790
* f791 = el_AZ_1995; expected 1639500000.0
quietly summarize value if role == "el_AZ_1995"
assert r(N) == 1
scalar f791 = r(mean)
display "el_AZ_1995 = " %20.6f f791
* f792 = ng_over_el_AZ_1995; expected 0.12833180847819456
scalar f792 = f790/f791
display "ng_over_el_AZ_1995 = " %20.6f f792
* f793 = ng_CA_1995; expected 3067400000.0
quietly summarize value if role == "ng_CA_1995"
assert r(N) == 1
scalar f793 = r(mean)
display "ng_CA_1995 = " %20.6f f793
* f794 = el_CA_1995; expected 7983300000.0
quietly summarize value if role == "el_CA_1995"
assert r(N) == 1
scalar f794 = r(mean)
display "el_CA_1995 = " %20.6f f794
* f795 = ng_over_el_CA_1995; expected 0.3842270740170105
scalar f795 = f793/f794
display "ng_over_el_CA_1995 = " %20.6f f795
* f796 = ng_CO_1995; expected 500300000.0
quietly summarize value if role == "ng_CO_1995"
assert r(N) == 1
scalar f796 = r(mean)
display "ng_CO_1995 = " %20.6f f796
* f797 = el_CO_1995; expected 839000000.0
quietly summarize value if role == "el_CO_1995"
assert r(N) == 1
scalar f797 = r(mean)
display "el_CO_1995 = " %20.6f f797
* f798 = ng_over_el_CO_1995; expected 0.5963051251489869
scalar f798 = f796/f797
display "ng_over_el_CO_1995 = " %20.6f f798
* f799 = ng_CT_1995; expected 408100000.0
quietly summarize value if role == "ng_CT_1995"
assert r(N) == 1
scalar f799 = r(mean)
display "ng_CT_1995 = " %20.6f f799
* f800 = el_CT_1995; expected 1286200000.0
quietly summarize value if role == "el_CT_1995"
assert r(N) == 1
scalar f800 = r(mean)
display "el_CT_1995 = " %20.6f f800
* f801 = ng_over_el_CT_1995; expected 0.31729124552946664
scalar f801 = f799/f800
display "ng_over_el_CT_1995 = " %20.6f f801
* f802 = ng_DC_1995; expected 126000000.0
quietly summarize value if role == "ng_DC_1995"
assert r(N) == 1
scalar f802 = r(mean)
display "ng_DC_1995 = " %20.6f f802
* f803 = el_DC_1995; expected 122600000.0
quietly summarize value if role == "el_DC_1995"
assert r(N) == 1
scalar f803 = r(mean)
display "el_DC_1995 = " %20.6f f803
* f804 = ng_over_el_DC_1995; expected 1.0277324632952691
scalar f804 = f802/f803
display "ng_over_el_DC_1995 = " %20.6f f804
* f805 = ng_DE_1995; expected 56100000.0
quietly summarize value if role == "ng_DE_1995"
assert r(N) == 1
scalar f805 = r(mean)
display "ng_DE_1995 = " %20.6f f805
* f806 = el_DE_1995; expected 287800000.0
quietly summarize value if role == "el_DE_1995"
assert r(N) == 1
scalar f806 = r(mean)
display "el_DE_1995 = " %20.6f f806
* f807 = ng_over_el_DE_1995; expected 0.19492703266157055
scalar f807 = f805/f806
display "ng_over_el_DE_1995 = " %20.6f f807
* f808 = ng_FL_1995; expected 143200000.0
quietly summarize value if role == "ng_FL_1995"
assert r(N) == 1
scalar f808 = r(mean)
display "ng_FL_1995 = " %20.6f f808
* f809 = el_FL_1995; expected 6711300000.0
quietly summarize value if role == "el_FL_1995"
assert r(N) == 1
scalar f809 = r(mean)
display "el_FL_1995 = " %20.6f f809
* f810 = ng_over_el_FL_1995; expected 0.021337147795509066
scalar f810 = f808/f809
display "ng_over_el_FL_1995 = " %20.6f f810
* f811 = ng_GA_1995; expected 708500000.0
quietly summarize value if role == "ng_GA_1995"
assert r(N) == 1
scalar f811 = r(mean)
display "ng_GA_1995 = " %20.6f f811
* f812 = el_GA_1995; expected 2811100000.0
quietly summarize value if role == "el_GA_1995"
assert r(N) == 1
scalar f812 = r(mean)
display "el_GA_1995 = " %20.6f f812
* f813 = ng_over_el_GA_1995; expected 0.25203656931450324
scalar f813 = f811/f812
display "ng_over_el_GA_1995 = " %20.6f f813
* f814 = ng_HI_1995; expected 10100000.0
quietly summarize value if role == "ng_HI_1995"
assert r(N) == 1
scalar f814 = r(mean)
display "ng_HI_1995 = " %20.6f f814
* f815 = el_HI_1995; expected 347300000.0
quietly summarize value if role == "el_HI_1995"
assert r(N) == 1
scalar f815 = r(mean)
display "el_HI_1995 = " %20.6f f815
* f816 = ng_over_el_HI_1995; expected 0.029081485747192628
scalar f816 = f814/f815
display "ng_over_el_HI_1995 = " %20.6f f816
* f817 = ng_IA_1995; expected 418800000.0
quietly summarize value if role == "ng_IA_1995"
assert r(N) == 1
scalar f817 = r(mean)
display "ng_IA_1995 = " %20.6f f817
* f818 = el_IA_1995; expected 958700000.0
quietly summarize value if role == "el_IA_1995"
assert r(N) == 1
scalar f818 = r(mean)
display "el_IA_1995 = " %20.6f f818
* f819 = ng_over_el_IA_1995; expected 0.4368415562741212
scalar f819 = f817/f818
display "ng_over_el_IA_1995 = " %20.6f f819
* f820 = ng_ID_1995; expected 72600000.0
quietly summarize value if role == "ng_ID_1995"
assert r(N) == 1
scalar f820 = r(mean)
display "ng_ID_1995 = " %20.6f f820
* f821 = el_ID_1995; expected 329900000.0
quietly summarize value if role == "el_ID_1995"
assert r(N) == 1
scalar f821 = r(mean)
display "el_ID_1995 = " %20.6f f821
* f822 = ng_over_el_ID_1995; expected 0.22006668687481054
scalar f822 = f820/f821
display "ng_over_el_ID_1995 = " %20.6f f822
* f823 = ng_IL_1995; expected 2335200000.0
quietly summarize value if role == "ng_IL_1995"
assert r(N) == 1
scalar f823 = r(mean)
display "ng_IL_1995 = " %20.6f f823
* f824 = el_IL_1995; expected 3981800000.0
quietly summarize value if role == "el_IL_1995"
assert r(N) == 1
scalar f824 = r(mean)
display "el_IL_1995 = " %20.6f f824
* f825 = ng_over_el_IL_1995; expected 0.5864684313627003
scalar f825 = f823/f824
display "ng_over_el_IL_1995 = " %20.6f f825
* f826 = ng_IN_1995; expected 864400000.0
quietly summarize value if role == "ng_IN_1995"
assert r(N) == 1
scalar f826 = r(mean)
display "ng_IN_1995 = " %20.6f f826
* f827 = el_IN_1995; expected 1790100000.0
quietly summarize value if role == "el_IN_1995"
assert r(N) == 1
scalar f827 = r(mean)
display "el_IN_1995 = " %20.6f f827
* f828 = ng_over_el_IN_1995; expected 0.4828780515055025
scalar f828 = f826/f827
display "ng_over_el_IN_1995 = " %20.6f f828
* f829 = ng_KS_1995; expected 372100000.0
quietly summarize value if role == "ng_KS_1995"
assert r(N) == 1
scalar f829 = r(mean)
display "ng_KS_1995 = " %20.6f f829
* f830 = el_KS_1995; expected 820400000.0
quietly summarize value if role == "el_KS_1995"
assert r(N) == 1
scalar f830 = r(mean)
display "el_KS_1995 = " %20.6f f830
* f831 = ng_over_el_KS_1995; expected 0.45355923939541687
scalar f831 = f829/f830
display "ng_over_el_KS_1995 = " %20.6f f831
* f832 = ng_KY_1995; expected 334100000.0
quietly summarize value if role == "ng_KY_1995"
assert r(N) == 1
scalar f832 = r(mean)
display "ng_KY_1995 = " %20.6f f832
* f833 = el_KY_1995; expected 1155100000.0
quietly summarize value if role == "el_KY_1995"
assert r(N) == 1
scalar f833 = r(mean)
display "el_KY_1995 = " %20.6f f833
* f834 = ng_over_el_KY_1995; expected 0.2892390269240758
scalar f834 = f832/f833
display "ng_over_el_KY_1995 = " %20.6f f834
* f835 = ng_LA_1995; expected 315900000.0
quietly summarize value if role == "ng_LA_1995"
assert r(N) == 1
scalar f835 = r(mean)
display "ng_LA_1995 = " %20.6f f835
* f836 = el_LA_1995; expected 1744500000.0
quietly summarize value if role == "el_LA_1995"
assert r(N) == 1
scalar f836 = r(mean)
display "el_LA_1995 = " %20.6f f836
* f837 = ng_over_el_LA_1995; expected 0.18108340498710232
scalar f837 = f835/f836
display "ng_over_el_LA_1995 = " %20.6f f837
* f838 = ng_MA_1995; expected 956700000.0
quietly summarize value if role == "ng_MA_1995"
assert r(N) == 1
scalar f838 = r(mean)
display "ng_MA_1995 = " %20.6f f838
* f839 = el_MA_1995; expected 1800200000.0
quietly summarize value if role == "el_MA_1995"
assert r(N) == 1
scalar f839 = r(mean)
display "el_MA_1995 = " %20.6f f839
* f840 = ng_over_el_MA_1995; expected 0.5314409510054439
scalar f840 = f838/f839
display "ng_over_el_MA_1995 = " %20.6f f840
* f841 = ng_MD_1995; expected 506500000.0
quietly summarize value if role == "ng_MD_1995"
assert r(N) == 1
scalar f841 = r(mean)
display "ng_MD_1995 = " %20.6f f841
* f842 = el_MD_1995; expected 1874700000.0
quietly summarize value if role == "el_MD_1995"
assert r(N) == 1
scalar f842 = r(mean)
display "el_MD_1995 = " %20.6f f842
* f843 = ng_over_el_MD_1995; expected 0.27017656158318665
scalar f843 = f841/f842
display "ng_over_el_MD_1995 = " %20.6f f843
* f844 = ng_ME_1995; expected 6700000.0
quietly summarize value if role == "ng_ME_1995"
assert r(N) == 1
scalar f844 = r(mean)
display "ng_ME_1995 = " %20.6f f844
* f845 = el_ME_1995; expected 453800000.0
quietly summarize value if role == "el_ME_1995"
assert r(N) == 1
scalar f845 = r(mean)
display "el_ME_1995 = " %20.6f f845
* f846 = ng_over_el_ME_1995; expected 0.014764213309828118
scalar f846 = f844/f845
display "ng_over_el_ME_1995 = " %20.6f f846
* f847 = ng_MI_1995; expected 1792200000.0
quietly summarize value if role == "ng_MI_1995"
assert r(N) == 1
scalar f847 = r(mean)
display "ng_MI_1995 = " %20.6f f847
* f848 = el_MI_1995; expected 2387300000.0
quietly summarize value if role == "el_MI_1995"
assert r(N) == 1
scalar f848 = r(mean)
display "el_MI_1995 = " %20.6f f848
* f849 = ng_over_el_MI_1995; expected 0.7507225736187325
scalar f849 = f847/f848
display "ng_over_el_MI_1995 = " %20.6f f849
* f850 = ng_MN_1995; expected 618100000.0
quietly summarize value if role == "ng_MN_1995"
assert r(N) == 1
scalar f850 = r(mean)
display "ng_MN_1995 = " %20.6f f850
* f851 = el_MN_1995; expected 1216600000.0
quietly summarize value if role == "el_MN_1995"
assert r(N) == 1
scalar f851 = r(mean)
display "el_MN_1995 = " %20.6f f851
* f852 = ng_over_el_MN_1995; expected 0.5080552359033371
scalar f852 = f850/f851
display "ng_over_el_MN_1995 = " %20.6f f852
* f853 = ng_MO_1995; expected 645900000.0
quietly summarize value if role == "ng_MO_1995"
assert r(N) == 1
scalar f853 = r(mean)
display "ng_MO_1995 = " %20.6f f853
* f854 = el_MO_1995; expected 1842900000.0
quietly summarize value if role == "el_MO_1995"
assert r(N) == 1
scalar f854 = r(mean)
display "el_MO_1995 = " %20.6f f854
* f855 = ng_over_el_MO_1995; expected 0.35048022139020024
scalar f855 = f853/f854
display "ng_over_el_MO_1995 = " %20.6f f855
* f856 = ng_MS_1995; expected 142500000.0
quietly summarize value if role == "ng_MS_1995"
assert r(N) == 1
scalar f856 = r(mean)
display "ng_MS_1995 = " %20.6f f856
* f857 = el_MS_1995; expected 991300000.0
quietly summarize value if role == "el_MS_1995"
assert r(N) == 1
scalar f857 = r(mean)
display "el_MS_1995 = " %20.6f f857
* f858 = ng_over_el_MS_1995; expected 0.14375063048522144
scalar f858 = f856/f857
display "ng_over_el_MS_1995 = " %20.6f f858
* f859 = ng_MT_1995; expected 101100000.0
quietly summarize value if role == "ng_MT_1995"
assert r(N) == 1
scalar f859 = r(mean)
display "ng_MT_1995 = " %20.6f f859
* f860 = el_MT_1995; expected 221600000.0
quietly summarize value if role == "el_MT_1995"
assert r(N) == 1
scalar f860 = r(mean)
display "el_MT_1995 = " %20.6f f860
* f861 = ng_over_el_MT_1995; expected 0.4562274368231047
scalar f861 = f859/f860
display "ng_over_el_MT_1995 = " %20.6f f861
* f862 = ng_NC_1995; expected 341900000.0
quietly summarize value if role == "ng_NC_1995"
assert r(N) == 1
scalar f862 = r(mean)
display "ng_NC_1995 = " %20.6f f862
* f863 = el_NC_1995; expected 3207300000.0
quietly summarize value if role == "el_NC_1995"
assert r(N) == 1
scalar f863 = r(mean)
display "el_NC_1995 = " %20.6f f863
* f864 = ng_over_el_NC_1995; expected 0.10660056745549217
scalar f864 = f862/f863
display "ng_over_el_NC_1995 = " %20.6f f864
* f865 = ng_ND_1995; expected 52300000.0
quietly summarize value if role == "ng_ND_1995"
assert r(N) == 1
scalar f865 = r(mean)
display "ng_ND_1995 = " %20.6f f865
* f866 = el_ND_1995; expected 210700000.0
quietly summarize value if role == "el_ND_1995"
assert r(N) == 1
scalar f866 = r(mean)
display "el_ND_1995 = " %20.6f f866
* f867 = ng_over_el_ND_1995; expected 0.24822021831988608
scalar f867 = f865/f866
display "ng_over_el_ND_1995 = " %20.6f f867
* f868 = ng_NE_1995; expected 217800000.0
quietly summarize value if role == "ng_NE_1995"
assert r(N) == 1
scalar f868 = r(mean)
display "ng_NE_1995 = " %20.6f f868
* f869 = el_NE_1995; expected 484100000.0
quietly summarize value if role == "el_NE_1995"
assert r(N) == 1
scalar f869 = r(mean)
display "el_NE_1995 = " %20.6f f869
* f870 = ng_over_el_NE_1995; expected 0.44990704399917375
scalar f870 = f868/f869
display "ng_over_el_NE_1995 = " %20.6f f870
* f871 = ng_NH_1995; expected 46600000.0
quietly summarize value if role == "ng_NH_1995"
assert r(N) == 1
scalar f871 = r(mean)
display "ng_NH_1995 = " %20.6f f871
* f872 = el_NH_1995; expected 454200000.0
quietly summarize value if role == "el_NH_1995"
assert r(N) == 1
scalar f872 = r(mean)
display "el_NH_1995 = " %20.6f f872
* f873 = ng_over_el_NH_1995; expected 0.10259797446059005
scalar f873 = f871/f872
display "ng_over_el_NH_1995 = " %20.6f f873
* f874 = ng_NJ_1995; expected 1412700000.0
quietly summarize value if role == "ng_NJ_1995"
assert r(N) == 1
scalar f874 = r(mean)
display "ng_NJ_1995 = " %20.6f f874
* f875 = el_NJ_1995; expected 2692100000.0
quietly summarize value if role == "el_NJ_1995"
assert r(N) == 1
scalar f875 = r(mean)
display "el_NJ_1995 = " %20.6f f875
* f876 = ng_over_el_NJ_1995; expected 0.524757624159578
scalar f876 = f874/f875
display "ng_over_el_NJ_1995 = " %20.6f f876
* f877 = ng_NM_1995; expected 145100000.0
quietly summarize value if role == "ng_NM_1995"
assert r(N) == 1
scalar f877 = r(mean)
display "ng_NM_1995 = " %20.6f f877
* f878 = el_NM_1995; expected 368100000.0
quietly summarize value if role == "el_NM_1995"
assert r(N) == 1
scalar f878 = r(mean)
display "el_NM_1995 = " %20.6f f878
* f879 = ng_over_el_NM_1995; expected 0.39418636240152133
scalar f879 = f877/f878
display "ng_over_el_NM_1995 = " %20.6f f879
* f880 = ng_NV_1995; expected 139800000.0
quietly summarize value if role == "ng_NV_1995"
assert r(N) == 1
scalar f880 = r(mean)
display "ng_NV_1995 = " %20.6f f880
* f881 = el_NV_1995; expected 473300000.0
quietly summarize value if role == "el_NV_1995"
assert r(N) == 1
scalar f881 = r(mean)
display "el_NV_1995 = " %20.6f f881
* f882 = ng_over_el_NV_1995; expected 0.29537291358546375
scalar f882 = f880/f881
display "ng_over_el_NV_1995 = " %20.6f f882
* f883 = ng_NY_1995; expected 3158300000.0
quietly summarize value if role == "ng_NY_1995"
assert r(N) == 1
scalar f883 = r(mean)
display "ng_NY_1995 = " %20.6f f883
* f884 = el_NY_1995; expected 5543700000.0
quietly summarize value if role == "el_NY_1995"
assert r(N) == 1
scalar f884 = r(mean)
display "el_NY_1995 = " %20.6f f884
* f885 = ng_over_el_NY_1995; expected 0.5697097606291827
scalar f885 = f883/f884
display "ng_over_el_NY_1995 = " %20.6f f885
* f886 = ng_OH_1995; expected 1954100000.0
quietly summarize value if role == "ng_OH_1995"
assert r(N) == 1
scalar f886 = r(mean)
display "ng_OH_1995 = " %20.6f f886
* f887 = el_OH_1995; expected 3784400000.0
quietly summarize value if role == "el_OH_1995"
assert r(N) == 1
scalar f887 = r(mean)
display "el_OH_1995 = " %20.6f f887
* f888 = ng_over_el_OH_1995; expected 0.5163566219215727
scalar f888 = f886/f887
display "ng_over_el_OH_1995 = " %20.6f f888
* f889 = ng_OK_1995; expected 382300000.0
quietly summarize value if role == "ng_OK_1995"
assert r(N) == 1
scalar f889 = r(mean)
display "ng_OK_1995 = " %20.6f f889
* f890 = el_OK_1995; expected 1113000000.0
quietly summarize value if role == "el_OK_1995"
assert r(N) == 1
scalar f890 = r(mean)
display "el_OK_1995 = " %20.6f f890
* f891 = ng_over_el_OK_1995; expected 0.3434860736747529
scalar f891 = f889/f890
display "ng_over_el_OK_1995 = " %20.6f f891
* f892 = ng_OR_1995; expected 189300000.0
quietly summarize value if role == "ng_OR_1995"
assert r(N) == 1
scalar f892 = r(mean)
display "ng_OR_1995 = " %20.6f f892
* f893 = el_OR_1995; expected 895100000.0
quietly summarize value if role == "el_OR_1995"
assert r(N) == 1
scalar f893 = r(mean)
display "el_OR_1995 = " %20.6f f893
* f894 = ng_over_el_OR_1995; expected 0.21148475030722824
scalar f894 = f892/f893
display "ng_over_el_OR_1995 = " %20.6f f894
* f895 = ng_PA_1995; expected 1877100000.0
quietly summarize value if role == "ng_PA_1995"
assert r(N) == 1
scalar f895 = r(mean)
display "ng_PA_1995 = " %20.6f f895
* f896 = el_PA_1995; expected 4160600000.0
quietly summarize value if role == "el_PA_1995"
assert r(N) == 1
scalar f896 = r(mean)
display "el_PA_1995 = " %20.6f f896
* f897 = ng_over_el_PA_1995; expected 0.45116089025621303
scalar f897 = f895/f896
display "ng_over_el_PA_1995 = " %20.6f f897
* f898 = ng_RI_1995; expected 139000000.0
quietly summarize value if role == "ng_RI_1995"
assert r(N) == 1
scalar f898 = r(mean)
display "ng_RI_1995 = " %20.6f f898
* f899 = el_RI_1995; expected 283500000.0
quietly summarize value if role == "el_RI_1995"
assert r(N) == 1
scalar f899 = r(mean)
display "el_RI_1995 = " %20.6f f899
* f900 = ng_over_el_RI_1995; expected 0.49029982363315694
scalar f900 = f898/f899
display "ng_over_el_RI_1995 = " %20.6f f900
* f901 = ng_SC_1995; expected 189600000.0
quietly summarize value if role == "ng_SC_1995"
assert r(N) == 1
scalar f901 = r(mean)
display "ng_SC_1995 = " %20.6f f901
* f902 = el_SC_1995; expected 1610500000.0
quietly summarize value if role == "el_SC_1995"
assert r(N) == 1
scalar f902 = r(mean)
display "el_SC_1995 = " %20.6f f902
* f903 = ng_over_el_SC_1995; expected 0.11772741384663148
scalar f903 = f901/f902
display "ng_over_el_SC_1995 = " %20.6f f903
* f904 = ng_SD_1995; expected 63700000.0
quietly summarize value if role == "ng_SD_1995"
assert r(N) == 1
scalar f904 = r(mean)
display "ng_SD_1995 = " %20.6f f904
* f905 = el_SD_1995; expected 231400000.0
quietly summarize value if role == "el_SD_1995"
assert r(N) == 1
scalar f905 = r(mean)
display "el_SD_1995 = " %20.6f f905
* f906 = ng_over_el_SD_1995; expected 0.2752808988764045
scalar f906 = f904/f905
display "ng_over_el_SD_1995 = " %20.6f f906
* f907 = ng_TN_1995; expected 346000000.0
quietly summarize value if role == "ng_TN_1995"
assert r(N) == 1
scalar f907 = r(mean)
display "ng_TN_1995 = " %20.6f f907
* f908 = el_TN_1995; expected 1831500000.0
quietly summarize value if role == "el_TN_1995"
assert r(N) == 1
scalar f908 = r(mean)
display "el_TN_1995 = " %20.6f f908
* f909 = ng_over_el_TN_1995; expected 0.18891618891618892
scalar f909 = f907/f908
display "ng_over_el_TN_1995 = " %20.6f f909
* f910 = ng_TX_1995; expected 1221600000.0
quietly summarize value if role == "ng_TX_1995"
assert r(N) == 1
scalar f910 = r(mean)
display "ng_TX_1995 = " %20.6f f910
* f911 = el_TX_1995; expected 7161900000.0
quietly summarize value if role == "el_TX_1995"
assert r(N) == 1
scalar f911 = r(mean)
display "el_TX_1995 = " %20.6f f911
* f912 = ng_over_el_TX_1995; expected 0.170569262346584
scalar f912 = f910/f911
display "ng_over_el_TX_1995 = " %20.6f f912
* f913 = ng_UT_1995; expected 232100000.0
quietly summarize value if role == "ng_UT_1995"
assert r(N) == 1
scalar f913 = r(mean)
display "ng_UT_1995 = " %20.6f f913
* f914 = el_UT_1995; expected 349900000.0
quietly summarize value if role == "el_UT_1995"
assert r(N) == 1
scalar f914 = r(mean)
display "el_UT_1995 = " %20.6f f914
* f915 = ng_over_el_UT_1995; expected 0.6633323806801943
scalar f915 = f913/f914
display "ng_over_el_UT_1995 = " %20.6f f915
* f916 = ng_VA_1995; expected 493400000.0
quietly summarize value if role == "ng_VA_1995"
assert r(N) == 1
scalar f916 = r(mean)
display "ng_VA_1995 = " %20.6f f916
* f917 = el_VA_1995; expected 2625800000.0
quietly summarize value if role == "el_VA_1995"
assert r(N) == 1
scalar f917 = r(mean)
display "el_VA_1995 = " %20.6f f917
* f918 = ng_over_el_VA_1995; expected 0.1879046385863356
scalar f918 = f916/f917
display "ng_over_el_VA_1995 = " %20.6f f918
* f919 = ng_VT_1995; expected 15700000.0
quietly summarize value if role == "ng_VT_1995"
assert r(N) == 1
scalar f919 = r(mean)
display "ng_VT_1995 = " %20.6f f919
* f920 = el_VT_1995; expected 207500000.0
quietly summarize value if role == "el_VT_1995"
assert r(N) == 1
scalar f920 = r(mean)
display "el_VT_1995 = " %20.6f f920
* f921 = ng_over_el_VT_1995; expected 0.07566265060240963
scalar f921 = f919/f920
display "ng_over_el_VT_1995 = " %20.6f f921
* f922 = ng_WA_1995; expected 310900000.0
quietly summarize value if role == "ng_WA_1995"
assert r(N) == 1
scalar f922 = r(mean)
display "ng_WA_1995 = " %20.6f f922
* f923 = el_WA_1995; expected 1497000000.0
quietly summarize value if role == "el_WA_1995"
assert r(N) == 1
scalar f923 = r(mean)
display "el_WA_1995 = " %20.6f f923
* f924 = ng_over_el_WA_1995; expected 0.2076820307281229
scalar f924 = f922/f923
display "ng_over_el_WA_1995 = " %20.6f f924
* f925 = ng_WI_1995; expected 791300000.0
quietly summarize value if role == "ng_WI_1995"
assert r(N) == 1
scalar f925 = r(mean)
display "ng_WI_1995 = " %20.6f f925
* f926 = el_WI_1995; expected 1298100000.0
quietly summarize value if role == "el_WI_1995"
assert r(N) == 1
scalar f926 = r(mean)
display "el_WI_1995 = " %20.6f f926
* f927 = ng_over_el_WI_1995; expected 0.609583237038749
scalar f927 = f925/f926
display "ng_over_el_WI_1995 = " %20.6f f927
* f928 = ng_WV_1995; expected 249300000.0
quietly summarize value if role == "ng_WV_1995"
assert r(N) == 1
scalar f928 = r(mean)
display "ng_WV_1995 = " %20.6f f928
* f929 = el_WV_1995; expected 595800000.0
quietly summarize value if role == "el_WV_1995"
assert r(N) == 1
scalar f929 = r(mean)
display "el_WV_1995 = " %20.6f f929
* f930 = ng_over_el_WV_1995; expected 0.41842900302114805
scalar f930 = f928/f929
display "ng_over_el_WV_1995 = " %20.6f f930
* f931 = ng_WY_1995; expected 58700000.0
quietly summarize value if role == "ng_WY_1995"
assert r(N) == 1
scalar f931 = r(mean)
display "ng_WY_1995 = " %20.6f f931
* f932 = el_WY_1995; expected 118200000.0
quietly summarize value if role == "el_WY_1995"
assert r(N) == 1
scalar f932 = r(mean)
display "el_WY_1995 = " %20.6f f932
* f933 = ng_over_el_WY_1995; expected 0.4966159052453469
scalar f933 = f931/f932
display "ng_over_el_WY_1995 = " %20.6f f933
* f934 = ng_US_1995; expected 29361900000.0
quietly summarize value if role == "ng_US_1995"
assert r(N) == 1
scalar f934 = r(mean)
display "ng_US_1995 = " %20.6f f934
* f935 = el_US_1995; expected 87609600000.0
quietly summarize value if role == "el_US_1995"
assert r(N) == 1
scalar f935 = r(mean)
display "el_US_1995 = " %20.6f f935
* f936 = ng_over_el_US_1995; expected 0.335144778654394
scalar f936 = f934/f935
display "ng_over_el_US_1995 = " %20.6f f936
* f937 = ng_AK_1996; expected 55300000.0
quietly summarize value if role == "ng_AK_1996"
assert r(N) == 1
scalar f937 = r(mean)
display "ng_AK_1996 = " %20.6f f937
* f938 = el_AK_1996; expected 200700000.0
quietly summarize value if role == "el_AK_1996"
assert r(N) == 1
scalar f938 = r(mean)
display "el_AK_1996 = " %20.6f f938
* f939 = ng_over_el_AK_1996; expected 0.27553562531141007
scalar f939 = f937/f938
display "ng_over_el_AK_1996 = " %20.6f f939
* f940 = ng_AL_1996; expected 408100000.0
quietly summarize value if role == "ng_AL_1996"
assert r(N) == 1
scalar f940 = r(mean)
display "ng_AL_1996 = " %20.6f f940
* f941 = el_AL_1996; expected 1700400000.0
quietly summarize value if role == "el_AL_1996"
assert r(N) == 1
scalar f941 = r(mean)
display "el_AL_1996 = " %20.6f f941
* f942 = ng_over_el_AL_1996; expected 0.24000235238767348
scalar f942 = f940/f941
display "ng_over_el_AL_1996 = " %20.6f f942
* f943 = ng_AR_1996; expected 274100000.0
quietly summarize value if role == "ng_AR_1996"
assert r(N) == 1
scalar f943 = r(mean)
display "ng_AR_1996 = " %20.6f f943
* f944 = el_AR_1996; expected 1005300000.0
quietly summarize value if role == "el_AR_1996"
assert r(N) == 1
scalar f944 = r(mean)
display "el_AR_1996 = " %20.6f f944
* f945 = ng_over_el_AR_1996; expected 0.27265492887695214
scalar f945 = f943/f944
display "ng_over_el_AR_1996 = " %20.6f f945
* f946 = ng_AZ_1996; expected 208400000.0
quietly summarize value if role == "ng_AZ_1996"
assert r(N) == 1
scalar f946 = r(mean)
display "ng_AZ_1996 = " %20.6f f946
* f947 = el_AZ_1996; expected 1766600000.0
quietly summarize value if role == "el_AZ_1996"
assert r(N) == 1
scalar f947 = r(mean)
display "el_AZ_1996 = " %20.6f f947
* f948 = ng_over_el_AZ_1996; expected 0.1179667157251217
scalar f948 = f946/f947
display "ng_over_el_AZ_1996 = " %20.6f f948
* f949 = ng_CA_1996; expected 3048600000.0
quietly summarize value if role == "ng_CA_1996"
assert r(N) == 1
scalar f949 = r(mean)
display "ng_CA_1996 = " %20.6f f949
* f950 = el_CA_1996; expected 8088000000.0
quietly summarize value if role == "el_CA_1996"
assert r(N) == 1
scalar f950 = r(mean)
display "el_CA_1996 = " %20.6f f950
* f951 = ng_over_el_CA_1996; expected 0.37692878338278935
scalar f951 = f949/f950
display "ng_over_el_CA_1996 = " %20.6f f951
* f952 = ng_CO_1996; expected 487300000.0
quietly summarize value if role == "ng_CO_1996"
assert r(N) == 1
scalar f952 = r(mean)
display "ng_CO_1996 = " %20.6f f952
* f953 = el_CO_1996; expected 889200000.0
quietly summarize value if role == "el_CO_1996"
assert r(N) == 1
scalar f953 = r(mean)
display "el_CO_1996 = " %20.6f f953
* f954 = ng_over_el_CO_1996; expected 0.5480206927575348
scalar f954 = f952/f953
display "ng_over_el_CO_1996 = " %20.6f f954
* f955 = ng_CT_1996; expected 441100000.0
quietly summarize value if role == "ng_CT_1996"
assert r(N) == 1
scalar f955 = r(mean)
display "ng_CT_1996 = " %20.6f f955
* f956 = el_CT_1996; expected 1318600000.0
quietly summarize value if role == "el_CT_1996"
assert r(N) == 1
scalar f956 = r(mean)
display "el_CT_1996 = " %20.6f f956
* f957 = ng_over_el_CT_1996; expected 0.334521462156833
scalar f957 = f955/f956
display "ng_over_el_CT_1996 = " %20.6f f957
* f958 = ng_DC_1996; expected 158800000.0
quietly summarize value if role == "ng_DC_1996"
assert r(N) == 1
scalar f958 = r(mean)
display "ng_DC_1996 = " %20.6f f958
* f959 = el_DC_1996; expected 125400000.0
quietly summarize value if role == "el_DC_1996"
assert r(N) == 1
scalar f959 = r(mean)
display "el_DC_1996 = " %20.6f f959
* f960 = ng_over_el_DC_1996; expected 1.266347687400319
scalar f960 = f958/f959
display "ng_over_el_DC_1996 = " %20.6f f960
* f961 = ng_DE_1996; expected 69700000.0
quietly summarize value if role == "ng_DE_1996"
assert r(N) == 1
scalar f961 = r(mean)
display "ng_DE_1996 = " %20.6f f961
* f962 = el_DE_1996; expected 293400000.0
quietly summarize value if role == "el_DE_1996"
assert r(N) == 1
scalar f962 = r(mean)
display "el_DE_1996 = " %20.6f f962
* f963 = ng_over_el_DE_1996; expected 0.23755964553510567
scalar f963 = f961/f962
display "ng_over_el_DE_1996 = " %20.6f f963
* f964 = ng_FL_1996; expected 174900000.0
quietly summarize value if role == "ng_FL_1996"
assert r(N) == 1
scalar f964 = r(mean)
display "ng_FL_1996 = " %20.6f f964
* f965 = el_FL_1996; expected 7059900000.0
quietly summarize value if role == "el_FL_1996"
assert r(N) == 1
scalar f965 = r(mean)
display "el_FL_1996 = " %20.6f f965
* f966 = ng_over_el_FL_1996; expected 0.02477372200739387
scalar f966 = f964/f965
display "ng_over_el_FL_1996 = " %20.6f f966
* f967 = ng_GA_1996; expected 849400000.0
quietly summarize value if role == "ng_GA_1996"
assert r(N) == 1
scalar f967 = r(mean)
display "ng_GA_1996 = " %20.6f f967
* f968 = el_GA_1996; expected 2891700000.0
quietly summarize value if role == "el_GA_1996"
assert r(N) == 1
scalar f968 = r(mean)
display "el_GA_1996 = " %20.6f f968
* f969 = ng_over_el_GA_1996; expected 0.293737247985614
scalar f969 = f967/f968
display "ng_over_el_GA_1996 = " %20.6f f969
* f970 = ng_HI_1996; expected 10700000.0
quietly summarize value if role == "ng_HI_1996"
assert r(N) == 1
scalar f970 = r(mean)
display "ng_HI_1996 = " %20.6f f970
* f971 = el_HI_1996; expected 381500000.0
quietly summarize value if role == "el_HI_1996"
assert r(N) == 1
scalar f971 = r(mean)
display "el_HI_1996 = " %20.6f f971
* f972 = ng_over_el_HI_1996; expected 0.02804718217562254
scalar f972 = f970/f971
display "ng_over_el_HI_1996 = " %20.6f f972
* f973 = ng_IA_1996; expected 483900000.0
quietly summarize value if role == "ng_IA_1996"
assert r(N) == 1
scalar f973 = r(mean)
display "ng_IA_1996 = " %20.6f f973
* f974 = el_IA_1996; expected 941900000.0
quietly summarize value if role == "el_IA_1996"
assert r(N) == 1
scalar f974 = r(mean)
display "el_IA_1996 = " %20.6f f974
* f975 = ng_over_el_IA_1996; expected 0.5137488056056906
scalar f975 = f973/f974
display "ng_over_el_IA_1996 = " %20.6f f975
* f976 = ng_ID_1996; expected 77600000.0
quietly summarize value if role == "ng_ID_1996"
assert r(N) == 1
scalar f976 = r(mean)
display "ng_ID_1996 = " %20.6f f976
* f977 = el_ID_1996; expected 343800000.0
quietly summarize value if role == "el_ID_1996"
assert r(N) == 1
scalar f977 = r(mean)
display "el_ID_1996 = " %20.6f f977
* f978 = ng_over_el_ID_1996; expected 0.2257126236183828
scalar f978 = f976/f977
display "ng_over_el_ID_1996 = " %20.6f f978
* f979 = ng_IL_1996; expected 2842400000.0
quietly summarize value if role == "ng_IL_1996"
assert r(N) == 1
scalar f979 = r(mean)
display "ng_IL_1996 = " %20.6f f979
* f980 = el_IL_1996; expected 3883500000.0
quietly summarize value if role == "el_IL_1996"
assert r(N) == 1
scalar f980 = r(mean)
display "el_IL_1996 = " %20.6f f980
* f981 = ng_over_el_IL_1996; expected 0.7319170851036436
scalar f981 = f979/f980
display "ng_over_el_IL_1996 = " %20.6f f981
* f982 = ng_IN_1996; expected 996900000.0
quietly summarize value if role == "ng_IN_1996"
assert r(N) == 1
scalar f982 = r(mean)
display "ng_IN_1996 = " %20.6f f982
* f983 = el_IN_1996; expected 1819300000.0
quietly summarize value if role == "el_IN_1996"
assert r(N) == 1
scalar f983 = r(mean)
display "el_IN_1996 = " %20.6f f983
* f984 = ng_over_el_IN_1996; expected 0.5479580058264167
scalar f984 = f982/f983
display "ng_over_el_IN_1996 = " %20.6f f984
* f985 = ng_KS_1996; expected 477100000.0
quietly summarize value if role == "ng_KS_1996"
assert r(N) == 1
scalar f985 = r(mean)
display "ng_KS_1996 = " %20.6f f985
* f986 = el_KS_1996; expected 838600000.0
quietly summarize value if role == "el_KS_1996"
assert r(N) == 1
scalar f986 = r(mean)
display "el_KS_1996 = " %20.6f f986
* f987 = ng_over_el_KS_1996; expected 0.5689243978058669
scalar f987 = f985/f986
display "ng_over_el_KS_1996 = " %20.6f f987
* f988 = ng_KY_1996; expected 389100000.0
quietly summarize value if role == "ng_KY_1996"
assert r(N) == 1
scalar f988 = r(mean)
display "ng_KY_1996 = " %20.6f f988
* f989 = el_KY_1996; expected 1185000000.0
quietly summarize value if role == "el_KY_1996"
assert r(N) == 1
scalar f989 = r(mean)
display "el_KY_1996 = " %20.6f f989
* f990 = ng_over_el_KY_1996; expected 0.3283544303797468
scalar f990 = f988/f989
display "ng_over_el_KY_1996 = " %20.6f f990
* f991 = ng_LA_1996; expected 382700000.0
quietly summarize value if role == "ng_LA_1996"
assert r(N) == 1
scalar f991 = r(mean)
display "ng_LA_1996 = " %20.6f f991
* f992 = el_LA_1996; expected 1835600000.0
quietly summarize value if role == "el_LA_1996"
assert r(N) == 1
scalar f992 = r(mean)
display "el_LA_1996 = " %20.6f f992
* f993 = ng_over_el_LA_1996; expected 0.20848768794944433
scalar f993 = f991/f992
display "ng_over_el_LA_1996 = " %20.6f f993
* f994 = ng_MA_1996; expected 1015300000.0
quietly summarize value if role == "ng_MA_1996"
assert r(N) == 1
scalar f994 = r(mean)
display "ng_MA_1996 = " %20.6f f994
* f995 = el_MA_1996; expected 1828600000.0
quietly summarize value if role == "el_MA_1996"
assert r(N) == 1
scalar f995 = r(mean)
display "el_MA_1996 = " %20.6f f995
* f996 = ng_over_el_MA_1996; expected 0.5552335119763754
scalar f996 = f994/f995
display "ng_over_el_MA_1996 = " %20.6f f996
* f997 = ng_MD_1996; expected 650300000.0
quietly summarize value if role == "ng_MD_1996"
assert r(N) == 1
scalar f997 = r(mean)
display "ng_MD_1996 = " %20.6f f997
* f998 = el_MD_1996; expected 1898500000.0
quietly summarize value if role == "el_MD_1996"
assert r(N) == 1
scalar f998 = r(mean)
display "el_MD_1996 = " %20.6f f998
* f999 = ng_over_el_MD_1996; expected 0.34253357914142746
scalar f999 = f997/f998
display "ng_over_el_MD_1996 = " %20.6f f999
* f1000 = ng_ME_1996; expected 7600000.0
quietly summarize value if role == "ng_ME_1996"
assert r(N) == 1
scalar f1000 = r(mean)
display "ng_ME_1996 = " %20.6f f1000
* f1001 = el_ME_1996; expected 462900000.0
quietly summarize value if role == "el_ME_1996"
assert r(N) == 1
scalar f1001 = r(mean)
display "el_ME_1996 = " %20.6f f1001
* f1002 = ng_over_el_ME_1996; expected 0.016418232879671635
scalar f1002 = f1000/f1001
display "ng_over_el_ME_1996 = " %20.6f f1002
* f1003 = ng_MI_1996; expected 1981200000.0
quietly summarize value if role == "ng_MI_1996"
assert r(N) == 1
scalar f1003 = r(mean)
display "ng_MI_1996 = " %20.6f f1003
* f1004 = el_MI_1996; expected 2448300000.0
quietly summarize value if role == "el_MI_1996"
assert r(N) == 1
scalar f1004 = r(mean)
display "el_MI_1996 = " %20.6f f1004
* f1005 = ng_over_el_MI_1996; expected 0.8092145570395785
scalar f1005 = f1003/f1004
display "ng_over_el_MI_1996 = " %20.6f f1005
* f1006 = ng_MN_1996; expected 777500000.0
quietly summarize value if role == "ng_MN_1996"
assert r(N) == 1
scalar f1006 = r(mean)
display "ng_MN_1996 = " %20.6f f1006
* f1007 = el_MN_1996; expected 1223100000.0
quietly summarize value if role == "el_MN_1996"
assert r(N) == 1
scalar f1007 = r(mean)
display "el_MN_1996 = " %20.6f f1007
* f1008 = ng_over_el_MN_1996; expected 0.6356798299403156
scalar f1008 = f1006/f1007
display "ng_over_el_MN_1996 = " %20.6f f1008
* f1009 = ng_MO_1996; expected 818700000.0
quietly summarize value if role == "ng_MO_1996"
assert r(N) == 1
scalar f1009 = r(mean)
display "ng_MO_1996 = " %20.6f f1009
* f1010 = el_MO_1996; expected 1872800000.0
quietly summarize value if role == "el_MO_1996"
assert r(N) == 1
scalar f1010 = r(mean)
display "el_MO_1996 = " %20.6f f1010
* f1011 = ng_over_el_MO_1996; expected 0.43715292609995726
scalar f1011 = f1009/f1010
display "ng_over_el_MO_1996 = " %20.6f f1011
* f1012 = ng_MS_1996; expected 172600000.0
quietly summarize value if role == "ng_MS_1996"
assert r(N) == 1
scalar f1012 = r(mean)
display "ng_MS_1996 = " %20.6f f1012
* f1013 = el_MS_1996; expected 1054200000.0
quietly summarize value if role == "el_MS_1996"
assert r(N) == 1
scalar f1013 = r(mean)
display "el_MS_1996 = " %20.6f f1013
* f1014 = ng_over_el_MS_1996; expected 0.16372604818819958
scalar f1014 = f1012/f1013
display "ng_over_el_MS_1996 = " %20.6f f1014
* f1015 = ng_MT_1996; expected 107700000.0
quietly summarize value if role == "ng_MT_1996"
assert r(N) == 1
scalar f1015 = r(mean)
display "ng_MT_1996 = " %20.6f f1015
* f1016 = el_MT_1996; expected 243300000.0
quietly summarize value if role == "el_MT_1996"
assert r(N) == 1
scalar f1016 = r(mean)
display "el_MT_1996 = " %20.6f f1016
* f1017 = ng_over_el_MT_1996; expected 0.44266337854500615
scalar f1017 = f1015/f1016
display "ng_over_el_MT_1996 = " %20.6f f1017
* f1018 = ng_NC_1996; expected 446400000.0
quietly summarize value if role == "ng_NC_1996"
assert r(N) == 1
scalar f1018 = r(mean)
display "ng_NC_1996 = " %20.6f f1018
* f1019 = el_NC_1996; expected 3348300000.0
quietly summarize value if role == "el_NC_1996"
assert r(N) == 1
scalar f1019 = r(mean)
display "el_NC_1996 = " %20.6f f1019
* f1020 = ng_over_el_NC_1996; expected 0.13332138697249352
scalar f1020 = f1018/f1019
display "ng_over_el_NC_1996 = " %20.6f f1020
* f1021 = ng_ND_1996; expected 57200000.0
quietly summarize value if role == "ng_ND_1996"
assert r(N) == 1
scalar f1021 = r(mean)
display "ng_ND_1996 = " %20.6f f1021
* f1022 = el_ND_1996; expected 223000000.0
quietly summarize value if role == "el_ND_1996"
assert r(N) == 1
scalar f1022 = r(mean)
display "el_ND_1996 = " %20.6f f1022
* f1023 = ng_over_el_ND_1996; expected 0.25650224215246636
scalar f1023 = f1021/f1022
display "ng_over_el_ND_1996 = " %20.6f f1023
* f1024 = ng_NE_1996; expected 238800000.0
quietly summarize value if role == "ng_NE_1996"
assert r(N) == 1
scalar f1024 = r(mean)
display "ng_NE_1996 = " %20.6f f1024
* f1025 = el_NE_1996; expected 487000000.0
quietly summarize value if role == "el_NE_1996"
assert r(N) == 1
scalar f1025 = r(mean)
display "el_NE_1996 = " %20.6f f1025
* f1026 = ng_over_el_NE_1996; expected 0.4903490759753593
scalar f1026 = f1024/f1025
display "ng_over_el_NE_1996 = " %20.6f f1026
* f1027 = ng_NH_1996; expected 51900000.0
quietly summarize value if role == "ng_NH_1996"
assert r(N) == 1
scalar f1027 = r(mean)
display "ng_NH_1996 = " %20.6f f1027
* f1028 = el_NH_1996; expected 460900000.0
quietly summarize value if role == "el_NH_1996"
assert r(N) == 1
scalar f1028 = r(mean)
display "el_NH_1996 = " %20.6f f1028
* f1029 = ng_over_el_NH_1996; expected 0.1126057713169885
scalar f1029 = f1027/f1028
display "ng_over_el_NH_1996 = " %20.6f f1029
* f1030 = ng_NJ_1996; expected 1593100000.0
quietly summarize value if role == "ng_NJ_1996"
assert r(N) == 1
scalar f1030 = r(mean)
display "ng_NJ_1996 = " %20.6f f1030
* f1031 = el_NJ_1996; expected 2714000000.0
quietly summarize value if role == "el_NJ_1996"
assert r(N) == 1
scalar f1031 = r(mean)
display "el_NJ_1996 = " %20.6f f1031
* f1032 = ng_over_el_NJ_1996; expected 0.5869933677229182
scalar f1032 = f1030/f1031
display "ng_over_el_NJ_1996 = " %20.6f f1032
* f1033 = ng_NM_1996; expected 150500000.0
quietly summarize value if role == "ng_NM_1996"
assert r(N) == 1
scalar f1033 = r(mean)
display "ng_NM_1996 = " %20.6f f1033
* f1034 = el_NM_1996; expected 386400000.0
quietly summarize value if role == "el_NM_1996"
assert r(N) == 1
scalar f1034 = r(mean)
display "el_NM_1996 = " %20.6f f1034
* f1035 = ng_over_el_NM_1996; expected 0.3894927536231884
scalar f1035 = f1033/f1034
display "ng_over_el_NM_1996 = " %20.6f f1035
* f1036 = ng_NV_1996; expected 139900000.0
quietly summarize value if role == "ng_NV_1996"
assert r(N) == 1
scalar f1036 = r(mean)
display "ng_NV_1996 = " %20.6f f1036
* f1037 = el_NV_1996; expected 519300000.0
quietly summarize value if role == "el_NV_1996"
assert r(N) == 1
scalar f1037 = r(mean)
display "el_NV_1996 = " %20.6f f1037
* f1038 = ng_over_el_NV_1996; expected 0.26940111688811863
scalar f1038 = f1036/f1037
display "ng_over_el_NV_1996 = " %20.6f f1038
* f1039 = ng_NY_1996; expected 3590700000.0
quietly summarize value if role == "ng_NY_1996"
assert r(N) == 1
scalar f1039 = r(mean)
display "ng_NY_1996 = " %20.6f f1039
* f1040 = el_NY_1996; expected 5654400000.0
quietly summarize value if role == "el_NY_1996"
assert r(N) == 1
scalar f1040 = r(mean)
display "el_NY_1996 = " %20.6f f1040
* f1041 = ng_over_el_NY_1996; expected 0.6350275891341256
scalar f1041 = f1039/f1040
display "ng_over_el_NY_1996 = " %20.6f f1041
* f1042 = ng_OH_1996; expected 2212600000.0
quietly summarize value if role == "ng_OH_1996"
assert r(N) == 1
scalar f1042 = r(mean)
display "ng_OH_1996 = " %20.6f f1042
* f1043 = el_OH_1996; expected 3831200000.0
quietly summarize value if role == "el_OH_1996"
assert r(N) == 1
scalar f1043 = r(mean)
display "el_OH_1996 = " %20.6f f1043
* f1044 = ng_over_el_OH_1996; expected 0.5775214032157027
scalar f1044 = f1042/f1043
display "ng_over_el_OH_1996 = " %20.6f f1044
* f1045 = ng_OK_1996; expected 432100000.0
quietly summarize value if role == "ng_OK_1996"
assert r(N) == 1
scalar f1045 = r(mean)
display "ng_OK_1996 = " %20.6f f1045
* f1046 = el_OK_1996; expected 1160200000.0
quietly summarize value if role == "el_OK_1996"
assert r(N) == 1
scalar f1046 = r(mean)
display "el_OK_1996 = " %20.6f f1046
* f1047 = ng_over_el_OK_1996; expected 0.3724357869332874
scalar f1047 = f1045/f1046
display "ng_over_el_OK_1996 = " %20.6f f1047
* f1048 = ng_OR_1996; expected 209700000.0
quietly summarize value if role == "ng_OR_1996"
assert r(N) == 1
scalar f1048 = r(mean)
display "ng_OR_1996 = " %20.6f f1048
* f1049 = el_OR_1996; expected 984300000.0
quietly summarize value if role == "el_OR_1996"
assert r(N) == 1
scalar f1049 = r(mean)
display "el_OR_1996 = " %20.6f f1049
* f1050 = ng_over_el_OR_1996; expected 0.21304480341359341
scalar f1050 = f1048/f1049
display "ng_over_el_OR_1996 = " %20.6f f1050
* f1051 = ng_PA_1996; expected 2055300000.0
quietly summarize value if role == "ng_PA_1996"
assert r(N) == 1
scalar f1051 = r(mean)
display "ng_PA_1996 = " %20.6f f1051
* f1052 = el_PA_1996; expected 4247800000.0
quietly summarize value if role == "el_PA_1996"
assert r(N) == 1
scalar f1052 = r(mean)
display "el_PA_1996 = " %20.6f f1052
* f1053 = ng_over_el_PA_1996; expected 0.48385046376948065
scalar f1053 = f1051/f1052
display "ng_over_el_PA_1996 = " %20.6f f1053
* f1054 = ng_RI_1996; expected 160000000.0
quietly summarize value if role == "ng_RI_1996"
assert r(N) == 1
scalar f1054 = r(mean)
display "ng_RI_1996 = " %20.6f f1054
* f1055 = el_RI_1996; expected 292800000.0
quietly summarize value if role == "el_RI_1996"
assert r(N) == 1
scalar f1055 = r(mean)
display "el_RI_1996 = " %20.6f f1055
* f1056 = ng_over_el_RI_1996; expected 0.546448087431694
scalar f1056 = f1054/f1055
display "ng_over_el_RI_1996 = " %20.6f f1056
* f1057 = ng_SC_1996; expected 218000000.0
quietly summarize value if role == "ng_SC_1996"
assert r(N) == 1
scalar f1057 = r(mean)
display "ng_SC_1996 = " %20.6f f1057
* f1058 = el_SC_1996; expected 1688300000.0
quietly summarize value if role == "el_SC_1996"
assert r(N) == 1
scalar f1058 = r(mean)
display "el_SC_1996 = " %20.6f f1058
* f1059 = ng_over_el_SC_1996; expected 0.1291239708582598
scalar f1059 = f1057/f1058
display "ng_over_el_SC_1996 = " %20.6f f1059
* f1060 = ng_SD_1996; expected 73900000.0
quietly summarize value if role == "ng_SD_1996"
assert r(N) == 1
scalar f1060 = r(mean)
display "ng_SD_1996 = " %20.6f f1060
* f1061 = el_SD_1996; expected 240000000.0
quietly summarize value if role == "el_SD_1996"
assert r(N) == 1
scalar f1061 = r(mean)
display "el_SD_1996 = " %20.6f f1061
* f1062 = ng_over_el_SD_1996; expected 0.30791666666666667
scalar f1062 = f1060/f1061
display "ng_over_el_SD_1996 = " %20.6f f1062
* f1063 = ng_TN_1996; expected 440900000.0
quietly summarize value if role == "ng_TN_1996"
assert r(N) == 1
scalar f1063 = r(mean)
display "ng_TN_1996 = " %20.6f f1063
* f1064 = el_TN_1996; expected 2078300000.0
quietly summarize value if role == "el_TN_1996"
assert r(N) == 1
scalar f1064 = r(mean)
display "el_TN_1996 = " %20.6f f1064
* f1065 = ng_over_el_TN_1996; expected 0.21214454121156714
scalar f1065 = f1063/f1064
display "ng_over_el_TN_1996 = " %20.6f f1065
* f1066 = ng_TX_1996; expected 1349800000.0
quietly summarize value if role == "ng_TX_1996"
assert r(N) == 1
scalar f1066 = r(mean)
display "ng_TX_1996 = " %20.6f f1066
* f1067 = el_TX_1996; expected 7739900000.0
quietly summarize value if role == "el_TX_1996"
assert r(N) == 1
scalar f1067 = r(mean)
display "el_TX_1996 = " %20.6f f1067
* f1068 = ng_over_el_TX_1996; expected 0.17439501802348867
scalar f1068 = f1066/f1067
display "ng_over_el_TX_1996 = " %20.6f f1068
* f1069 = ng_UT_1996; expected 242900000.0
quietly summarize value if role == "ng_UT_1996"
assert r(N) == 1
scalar f1069 = r(mean)
display "ng_UT_1996 = " %20.6f f1069
* f1070 = el_UT_1996; expected 381400000.0
quietly summarize value if role == "el_UT_1996"
assert r(N) == 1
scalar f1070 = r(mean)
display "el_UT_1996 = " %20.6f f1070
* f1071 = ng_over_el_UT_1996; expected 0.6368641845831149
scalar f1071 = f1069/f1070
display "ng_over_el_UT_1996 = " %20.6f f1071
* f1072 = ng_VA_1996; expected 605100000.0
quietly summarize value if role == "ng_VA_1996"
assert r(N) == 1
scalar f1072 = r(mean)
display "ng_VA_1996 = " %20.6f f1072
* f1073 = el_VA_1996; expected 2632900000.0
quietly summarize value if role == "el_VA_1996"
assert r(N) == 1
scalar f1073 = r(mean)
display "el_VA_1996 = " %20.6f f1073
* f1074 = ng_over_el_VA_1996; expected 0.2298226290402218
scalar f1074 = f1072/f1073
display "ng_over_el_VA_1996 = " %20.6f f1074
* f1075 = ng_VT_1996; expected 16100000.0
quietly summarize value if role == "ng_VT_1996"
assert r(N) == 1
scalar f1075 = r(mean)
display "ng_VT_1996 = " %20.6f f1075
* f1076 = el_VT_1996; expected 220600000.0
quietly summarize value if role == "el_VT_1996"
assert r(N) == 1
scalar f1076 = r(mean)
display "el_VT_1996 = " %20.6f f1076
* f1077 = ng_over_el_VT_1996; expected 0.07298277425203989
scalar f1077 = f1075/f1076
display "ng_over_el_VT_1996 = " %20.6f f1077
* f1078 = ng_WA_1996; expected 354000000.0
quietly summarize value if role == "ng_WA_1996"
assert r(N) == 1
scalar f1078 = r(mean)
display "ng_WA_1996 = " %20.6f f1078
* f1079 = el_WA_1996; expected 1611700000.0
quietly summarize value if role == "el_WA_1996"
assert r(N) == 1
scalar f1079 = r(mean)
display "el_WA_1996 = " %20.6f f1079
* f1080 = ng_over_el_WA_1996; expected 0.21964385431531921
scalar f1080 = f1078/f1079
display "ng_over_el_WA_1996 = " %20.6f f1080
* f1081 = ng_WI_1996; expected 892700000.0
quietly summarize value if role == "ng_WI_1996"
assert r(N) == 1
scalar f1081 = r(mean)
display "ng_WI_1996 = " %20.6f f1081
* f1082 = el_WI_1996; expected 1284800000.0
quietly summarize value if role == "el_WI_1996"
assert r(N) == 1
scalar f1082 = r(mean)
display "el_WI_1996 = " %20.6f f1082
* f1083 = ng_over_el_WI_1996; expected 0.6948163138231631
scalar f1083 = f1081/f1082
display "ng_over_el_WI_1996 = " %20.6f f1083
* f1084 = ng_WV_1996; expected 262500000.0
quietly summarize value if role == "ng_WV_1996"
assert r(N) == 1
scalar f1084 = r(mean)
display "ng_WV_1996 = " %20.6f f1084
* f1085 = el_WV_1996; expected 591600000.0
quietly summarize value if role == "el_WV_1996"
assert r(N) == 1
scalar f1085 = r(mean)
display "el_WV_1996 = " %20.6f f1085
* f1086 = ng_over_el_WV_1996; expected 0.44371196754563896
scalar f1086 = f1084/f1085
display "ng_over_el_WV_1996 = " %20.6f f1086
* f1087 = ng_WY_1996; expected 57700000.0
quietly summarize value if role == "ng_WY_1996"
assert r(N) == 1
scalar f1087 = r(mean)
display "ng_WY_1996 = " %20.6f f1087
* f1088 = el_WY_1996; expected 123900000.0
quietly summarize value if role == "el_WY_1996"
assert r(N) == 1
scalar f1088 = r(mean)
display "el_WY_1996 = " %20.6f f1088
* f1089 = ng_over_el_WY_1996; expected 0.46569814366424533
scalar f1089 = f1087/f1088
display "ng_over_el_WY_1996 = " %20.6f f1089
* f1090 = ng_US_1996; expected 33218900000.0
quietly summarize value if role == "ng_US_1996"
assert r(N) == 1
scalar f1090 = r(mean)
display "ng_US_1996 = " %20.6f f1090
* f1091 = el_US_1996; expected 90502900000.0
quietly summarize value if role == "el_US_1996"
assert r(N) == 1
scalar f1091 = r(mean)
display "el_US_1996 = " %20.6f f1091
* f1092 = ng_over_el_US_1996; expected 0.3670479067521593
scalar f1092 = f1090/f1091
display "ng_over_el_US_1996 = " %20.6f f1092
* f1093 = ng_AK_1997; expected 57100000.0
quietly summarize value if role == "ng_AK_1997"
assert r(N) == 1
scalar f1093 = r(mean)
display "ng_AK_1997 = " %20.6f f1093
* f1094 = el_AK_1997; expected 197500000.0
quietly summarize value if role == "el_AK_1997"
assert r(N) == 1
scalar f1094 = r(mean)
display "el_AK_1997 = " %20.6f f1094
* f1095 = ng_over_el_AK_1997; expected 0.2891139240506329
scalar f1095 = f1093/f1094
display "ng_over_el_AK_1997 = " %20.6f f1095
* f1096 = ng_AL_1997; expected 404900000.0
quietly summarize value if role == "ng_AL_1997"
assert r(N) == 1
scalar f1096 = r(mean)
display "ng_AL_1997 = " %20.6f f1096
* f1097 = el_AL_1997; expected 1678800000.0
quietly summarize value if role == "el_AL_1997"
assert r(N) == 1
scalar f1097 = r(mean)
display "el_AL_1997 = " %20.6f f1097
* f1098 = ng_over_el_AL_1997; expected 0.24118417917560162
scalar f1098 = f1096/f1097
display "ng_over_el_AL_1997 = " %20.6f f1098
* f1099 = ng_AR_1997; expected 283000000.0
quietly summarize value if role == "ng_AR_1997"
assert r(N) == 1
scalar f1099 = r(mean)
display "ng_AR_1997 = " %20.6f f1099
* f1100 = el_AR_1997; expected 1013100000.0
quietly summarize value if role == "el_AR_1997"
assert r(N) == 1
scalar f1100 = r(mean)
display "el_AR_1997 = " %20.6f f1100
* f1101 = ng_over_el_AR_1997; expected 0.2793406376468266
scalar f1101 = f1099/f1100
display "ng_over_el_AR_1997 = " %20.6f f1101
* f1102 = ng_AZ_1997; expected 243200000.0
quietly summarize value if role == "ng_AZ_1997"
assert r(N) == 1
scalar f1102 = r(mean)
display "ng_AZ_1997 = " %20.6f f1102
* f1103 = el_AZ_1997; expected 1824000000.0
quietly summarize value if role == "el_AZ_1997"
assert r(N) == 1
scalar f1103 = r(mean)
display "el_AZ_1997 = " %20.6f f1103
* f1104 = ng_over_el_AZ_1997; expected 0.13333333333333333
scalar f1104 = f1102/f1103
display "ng_over_el_AZ_1997 = " %20.6f f1104
* f1105 = ng_CA_1997; expected 3261300000.0
quietly summarize value if role == "ng_CA_1997"
assert r(N) == 1
scalar f1105 = r(mean)
display "ng_CA_1997 = " %20.6f f1105
* f1106 = el_CA_1997; expected 8405400000.0
quietly summarize value if role == "el_CA_1997"
assert r(N) == 1
scalar f1106 = r(mean)
display "el_CA_1997 = " %20.6f f1106
* f1107 = ng_over_el_CA_1997; expected 0.38800057106146046
scalar f1107 = f1105/f1106
display "ng_over_el_CA_1997 = " %20.6f f1107
* f1108 = ng_CO_1997; expected 556000000.0
quietly summarize value if role == "ng_CO_1997"
assert r(N) == 1
scalar f1108 = r(mean)
display "ng_CO_1997 = " %20.6f f1108
* f1109 = el_CO_1997; expected 909600000.0
quietly summarize value if role == "el_CO_1997"
assert r(N) == 1
scalar f1109 = r(mean)
display "el_CO_1997 = " %20.6f f1109
* f1110 = ng_over_el_CO_1997; expected 0.6112576956904133
scalar f1110 = f1108/f1109
display "ng_over_el_CO_1997 = " %20.6f f1110
* f1111 = ng_CT_1997; expected 419000000.0
quietly summarize value if role == "ng_CT_1997"
assert r(N) == 1
scalar f1111 = r(mean)
display "ng_CT_1997 = " %20.6f f1111
* f1112 = el_CT_1997; expected 1317500000.0
quietly summarize value if role == "el_CT_1997"
assert r(N) == 1
scalar f1112 = r(mean)
display "el_CT_1997 = " %20.6f f1112
* f1113 = ng_over_el_CT_1997; expected 0.31802656546489566
scalar f1113 = f1111/f1112
display "ng_over_el_CT_1997 = " %20.6f f1113
* f1114 = ng_DC_1997; expected 148400000.0
quietly summarize value if role == "ng_DC_1997"
assert r(N) == 1
scalar f1114 = r(mean)
display "ng_DC_1997 = " %20.6f f1114
* f1115 = el_DC_1997; expected 122300000.0
quietly summarize value if role == "el_DC_1997"
assert r(N) == 1
scalar f1115 = r(mean)
display "el_DC_1997 = " %20.6f f1115
* f1116 = ng_over_el_DC_1997; expected 1.21340964840556
scalar f1116 = f1114/f1115
display "ng_over_el_DC_1997 = " %20.6f f1116
* f1117 = ng_DE_1997; expected 75000000.0
quietly summarize value if role == "ng_DE_1997"
assert r(N) == 1
scalar f1117 = r(mean)
display "ng_DE_1997 = " %20.6f f1117
* f1118 = el_DE_1997; expected 300400000.0
quietly summarize value if role == "el_DE_1997"
assert r(N) == 1
scalar f1118 = r(mean)
display "el_DE_1997 = " %20.6f f1118
* f1119 = ng_over_el_DE_1997; expected 0.2496671105193076
scalar f1119 = f1117/f1118
display "ng_over_el_DE_1997 = " %20.6f f1119
* f1120 = ng_FL_1997; expected 156100000.0
quietly summarize value if role == "ng_FL_1997"
assert r(N) == 1
scalar f1120 = r(mean)
display "ng_FL_1997 = " %20.6f f1120
* f1121 = el_FL_1997; expected 7097300000.0
quietly summarize value if role == "el_FL_1997"
assert r(N) == 1
scalar f1121 = r(mean)
display "el_FL_1997 = " %20.6f f1121
* f1122 = ng_over_el_FL_1997; expected 0.021994279514745044
scalar f1122 = f1120/f1121
display "ng_over_el_FL_1997 = " %20.6f f1122
* f1123 = ng_GA_1997; expected 847600000.0
quietly summarize value if role == "ng_GA_1997"
assert r(N) == 1
scalar f1123 = r(mean)
display "ng_GA_1997 = " %20.6f f1123
* f1124 = el_GA_1997; expected 2851700000.0
quietly summarize value if role == "el_GA_1997"
assert r(N) == 1
scalar f1124 = r(mean)
display "el_GA_1997 = " %20.6f f1124
* f1125 = ng_over_el_GA_1997; expected 0.29722621594136833
scalar f1125 = f1123/f1124
display "ng_over_el_GA_1997 = " %20.6f f1125
* f1126 = ng_HI_1997; expected 11200000.0
quietly summarize value if role == "ng_HI_1997"
assert r(N) == 1
scalar f1126 = r(mean)
display "ng_HI_1997 = " %20.6f f1126
* f1127 = el_HI_1997; expected 394900000.0
quietly summarize value if role == "el_HI_1997"
assert r(N) == 1
scalar f1127 = r(mean)
display "el_HI_1997 = " %20.6f f1127
* f1128 = ng_over_el_HI_1997; expected 0.028361610534312486
scalar f1128 = f1126/f1127
display "ng_over_el_HI_1997 = " %20.6f f1128
* f1129 = ng_IA_1997; expected 504100000.0
quietly summarize value if role == "ng_IA_1997"
assert r(N) == 1
scalar f1129 = r(mean)
display "ng_IA_1997 = " %20.6f f1129
* f1130 = el_IA_1997; expected 958100000.0
quietly summarize value if role == "el_IA_1997"
assert r(N) == 1
scalar f1130 = r(mean)
display "el_IA_1997 = " %20.6f f1130
* f1131 = ng_over_el_IA_1997; expected 0.52614549629475
scalar f1131 = f1129/f1130
display "ng_over_el_IA_1997 = " %20.6f f1131
* f1132 = ng_ID_1997; expected 78000000.0
quietly summarize value if role == "ng_ID_1997"
assert r(N) == 1
scalar f1132 = r(mean)
display "ng_ID_1997 = " %20.6f f1132
* f1133 = el_ID_1997; expected 341300000.0
quietly summarize value if role == "el_ID_1997"
assert r(N) == 1
scalar f1133 = r(mean)
display "el_ID_1997 = " %20.6f f1133
* f1134 = ng_over_el_ID_1997; expected 0.2285379431585116
scalar f1134 = f1132/f1133
display "ng_over_el_ID_1997 = " %20.6f f1134
* f1135 = ng_IL_1997; expected 2958500000.0
quietly summarize value if role == "ng_IL_1997"
assert r(N) == 1
scalar f1135 = r(mean)
display "ng_IL_1997 = " %20.6f f1135
* f1136 = el_IL_1997; expected 3887900000.0
quietly summarize value if role == "el_IL_1997"
assert r(N) == 1
scalar f1136 = r(mean)
display "el_IL_1997 = " %20.6f f1136
* f1137 = ng_over_el_IL_1997; expected 0.7609506417346125
scalar f1137 = f1135/f1136
display "ng_over_el_IL_1997 = " %20.6f f1137
* f1138 = ng_IN_1997; expected 1077400000.0
quietly summarize value if role == "ng_IN_1997"
assert r(N) == 1
scalar f1138 = r(mean)
display "ng_IN_1997 = " %20.6f f1138
* f1139 = el_IN_1997; expected 1843600000.0
quietly summarize value if role == "el_IN_1997"
assert r(N) == 1
scalar f1139 = r(mean)
display "el_IN_1997 = " %20.6f f1139
* f1140 = ng_over_el_IN_1997; expected 0.5844000867867216
scalar f1140 = f1138/f1139
display "ng_over_el_IN_1997 = " %20.6f f1140
* f1141 = ng_KS_1997; expected 445600000.0
quietly summarize value if role == "ng_KS_1997"
assert r(N) == 1
scalar f1141 = r(mean)
display "ng_KS_1997 = " %20.6f f1141
* f1142 = el_KS_1997; expected 837300000.0
quietly summarize value if role == "el_KS_1997"
assert r(N) == 1
scalar f1142 = r(mean)
display "el_KS_1997 = " %20.6f f1142
* f1143 = ng_over_el_KS_1997; expected 0.532186790875433
scalar f1143 = f1141/f1142
display "ng_over_el_KS_1997 = " %20.6f f1143
* f1144 = ng_KY_1997; expected 420600000.0
quietly summarize value if role == "ng_KY_1997"
assert r(N) == 1
scalar f1144 = r(mean)
display "ng_KY_1997 = " %20.6f f1144
* f1145 = el_KY_1997; expected 1172100000.0
quietly summarize value if role == "el_KY_1997"
assert r(N) == 1
scalar f1145 = r(mean)
display "el_KY_1997 = " %20.6f f1145
* f1146 = ng_over_el_KY_1997; expected 0.35884310212439213
scalar f1146 = f1144/f1145
display "ng_over_el_KY_1997 = " %20.6f f1146
* f1147 = ng_LA_1997; expected 377400000.0
quietly summarize value if role == "ng_LA_1997"
assert r(N) == 1
scalar f1147 = r(mean)
display "ng_LA_1997 = " %20.6f f1147
* f1148 = el_LA_1997; expected 1811300000.0
quietly summarize value if role == "el_LA_1997"
assert r(N) == 1
scalar f1148 = r(mean)
display "el_LA_1997 = " %20.6f f1148
* f1149 = ng_over_el_LA_1997; expected 0.2083586374427207
scalar f1149 = f1147/f1148
display "ng_over_el_LA_1997 = " %20.6f f1149
* f1150 = ng_MA_1997; expected 1059100000.0
quietly summarize value if role == "ng_MA_1997"
assert r(N) == 1
scalar f1150 = r(mean)
display "ng_MA_1997 = " %20.6f f1150
* f1151 = el_MA_1997; expected 1886600000.0
quietly summarize value if role == "el_MA_1997"
assert r(N) == 1
scalar f1151 = r(mean)
display "el_MA_1997 = " %20.6f f1151
* f1152 = ng_over_el_MA_1997; expected 0.5613802607866002
scalar f1152 = f1150/f1151
display "ng_over_el_MA_1997 = " %20.6f f1152
* f1153 = ng_MD_1997; expected 647900000.0
quietly summarize value if role == "ng_MD_1997"
assert r(N) == 1
scalar f1153 = r(mean)
display "ng_MD_1997 = " %20.6f f1153
* f1154 = el_MD_1997; expected 1826700000.0
quietly summarize value if role == "el_MD_1997"
assert r(N) == 1
scalar f1154 = r(mean)
display "el_MD_1997 = " %20.6f f1154
* f1155 = ng_over_el_MD_1997; expected 0.35468330869874637
scalar f1155 = f1153/f1154
display "ng_over_el_MD_1997 = " %20.6f f1155
* f1156 = ng_ME_1997; expected 8500000.0
quietly summarize value if role == "ng_ME_1997"
assert r(N) == 1
scalar f1156 = r(mean)
display "ng_ME_1997 = " %20.6f f1156
* f1157 = el_ME_1997; expected 466400000.0
quietly summarize value if role == "el_ME_1997"
assert r(N) == 1
scalar f1157 = r(mean)
display "el_ME_1997 = " %20.6f f1157
* f1158 = ng_over_el_ME_1997; expected 0.018224699828473412
scalar f1158 = f1156/f1157
display "ng_over_el_ME_1997 = " %20.6f f1158
* f1159 = ng_MI_1997; expected 1975200000.0
quietly summarize value if role == "ng_MI_1997"
assert r(N) == 1
scalar f1159 = r(mean)
display "ng_MI_1997 = " %20.6f f1159
* f1160 = el_MI_1997; expected 2461900000.0
quietly summarize value if role == "el_MI_1997"
assert r(N) == 1
scalar f1160 = r(mean)
display "el_MI_1997 = " %20.6f f1160
* f1161 = ng_over_el_MI_1997; expected 0.8023071611357082
scalar f1161 = f1159/f1160
display "ng_over_el_MI_1997 = " %20.6f f1161
* f1162 = ng_MN_1997; expected 742300000.0
quietly summarize value if role == "ng_MN_1997"
assert r(N) == 1
scalar f1162 = r(mean)
display "ng_MN_1997 = " %20.6f f1162
* f1163 = el_MN_1997; expected 1235000000.0
quietly summarize value if role == "el_MN_1997"
assert r(N) == 1
scalar f1163 = r(mean)
display "el_MN_1997 = " %20.6f f1163
* f1164 = ng_over_el_MN_1997; expected 0.6010526315789474
scalar f1164 = f1162/f1163
display "ng_over_el_MN_1997 = " %20.6f f1164
* f1165 = ng_MO_1997; expected 843600000.0
quietly summarize value if role == "ng_MO_1997"
assert r(N) == 1
scalar f1165 = r(mean)
display "ng_MO_1997 = " %20.6f f1165
* f1166 = el_MO_1997; expected 1885000000.0
quietly summarize value if role == "el_MO_1997"
assert r(N) == 1
scalar f1166 = r(mean)
display "el_MO_1997 = " %20.6f f1166
* f1167 = ng_over_el_MO_1997; expected 0.44753315649867376
scalar f1167 = f1165/f1166
display "ng_over_el_MO_1997 = " %20.6f f1167
* f1168 = ng_MS_1997; expected 175400000.0
quietly summarize value if role == "ng_MS_1997"
assert r(N) == 1
scalar f1168 = r(mean)
display "ng_MS_1997 = " %20.6f f1168
* f1169 = el_MS_1997; expected 1040400000.0
quietly summarize value if role == "el_MS_1997"
assert r(N) == 1
scalar f1169 = r(mean)
display "el_MS_1997 = " %20.6f f1169
* f1170 = ng_over_el_MS_1997; expected 0.16858900422914264
scalar f1170 = f1168/f1169
display "ng_over_el_MS_1997 = " %20.6f f1170
* f1171 = ng_MT_1997; expected 106100000.0
quietly summarize value if role == "ng_MT_1997"
assert r(N) == 1
scalar f1171 = r(mean)
display "ng_MT_1997 = " %20.6f f1171
* f1172 = el_MT_1997; expected 243600000.0
quietly summarize value if role == "el_MT_1997"
assert r(N) == 1
scalar f1172 = r(mean)
display "el_MT_1997 = " %20.6f f1172
* f1173 = ng_over_el_MT_1997; expected 0.43555008210180624
scalar f1173 = f1171/f1172
display "ng_over_el_MT_1997 = " %20.6f f1173
* f1174 = ng_NC_1997; expected 475000000.0
quietly summarize value if role == "ng_NC_1997"
assert r(N) == 1
scalar f1174 = r(mean)
display "ng_NC_1997 = " %20.6f f1174
* f1175 = el_NC_1997; expected 3262700000.0
quietly summarize value if role == "el_NC_1997"
assert r(N) == 1
scalar f1175 = r(mean)
display "el_NC_1997 = " %20.6f f1175
* f1176 = ng_over_el_NC_1997; expected 0.14558494498421554
scalar f1176 = f1174/f1175
display "ng_over_el_NC_1997 = " %20.6f f1176
* f1177 = ng_ND_1997; expected 56700000.0
quietly summarize value if role == "ng_ND_1997"
assert r(N) == 1
scalar f1177 = r(mean)
display "ng_ND_1997 = " %20.6f f1177
* f1178 = el_ND_1997; expected 215600000.0
quietly summarize value if role == "el_ND_1997"
assert r(N) == 1
scalar f1178 = r(mean)
display "el_ND_1997 = " %20.6f f1178
* f1179 = ng_over_el_ND_1997; expected 0.262987012987013
scalar f1179 = f1177/f1178
display "ng_over_el_ND_1997 = " %20.6f f1179
* f1180 = ng_NE_1997; expected 268000000.0
quietly summarize value if role == "ng_NE_1997"
assert r(N) == 1
scalar f1180 = r(mean)
display "ng_NE_1997 = " %20.6f f1180
* f1181 = el_NE_1997; expected 510000000.0
quietly summarize value if role == "el_NE_1997"
assert r(N) == 1
scalar f1181 = r(mean)
display "el_NE_1997 = " %20.6f f1181
* f1182 = ng_over_el_NE_1997; expected 0.5254901960784314
scalar f1182 = f1180/f1181
display "ng_over_el_NE_1997 = " %20.6f f1182
* f1183 = ng_NH_1997; expected 58800000.0
quietly summarize value if role == "ng_NH_1997"
assert r(N) == 1
scalar f1183 = r(mean)
display "ng_NH_1997 = " %20.6f f1183
* f1184 = el_NH_1997; expected 462100000.0
quietly summarize value if role == "el_NH_1997"
assert r(N) == 1
scalar f1184 = r(mean)
display "el_NH_1997 = " %20.6f f1184
* f1185 = ng_over_el_NH_1997; expected 0.12724518502488638
scalar f1185 = f1183/f1184
display "ng_over_el_NH_1997 = " %20.6f f1185
* f1186 = ng_NJ_1997; expected 1720200000.0
quietly summarize value if role == "ng_NJ_1997"
assert r(N) == 1
scalar f1186 = r(mean)
display "ng_NJ_1997 = " %20.6f f1186
* f1187 = el_NJ_1997; expected 2693100000.0
quietly summarize value if role == "el_NJ_1997"
assert r(N) == 1
scalar f1187 = r(mean)
display "el_NJ_1997 = " %20.6f f1187
* f1188 = ng_over_el_NJ_1997; expected 0.6387434554973822
scalar f1188 = f1186/f1187
display "ng_over_el_NJ_1997 = " %20.6f f1188
* f1189 = ng_NM_1997; expected 215000000.0
quietly summarize value if role == "ng_NM_1997"
assert r(N) == 1
scalar f1189 = r(mean)
display "ng_NM_1997 = " %20.6f f1189
* f1190 = el_NM_1997; expected 401700000.0
quietly summarize value if role == "el_NM_1997"
assert r(N) == 1
scalar f1190 = r(mean)
display "el_NM_1997 = " %20.6f f1190
* f1191 = ng_over_el_NM_1997; expected 0.5352252925068459
scalar f1191 = f1189/f1190
display "ng_over_el_NM_1997 = " %20.6f f1191
* f1192 = ng_NV_1997; expected 158300000.0
quietly summarize value if role == "ng_NV_1997"
assert r(N) == 1
scalar f1192 = r(mean)
display "ng_NV_1997 = " %20.6f f1192
* f1193 = el_NV_1997; expected 527900000.0
quietly summarize value if role == "el_NV_1997"
assert r(N) == 1
scalar f1193 = r(mean)
display "el_NV_1997 = " %20.6f f1193
* f1194 = ng_over_el_NV_1997; expected 0.29986739912862287
scalar f1194 = f1192/f1193
display "ng_over_el_NV_1997 = " %20.6f f1194
* f1195 = ng_NY_1997; expected 3655000000.0
quietly summarize value if role == "ng_NY_1997"
assert r(N) == 1
scalar f1195 = r(mean)
display "ng_NY_1997 = " %20.6f f1195
* f1196 = el_NY_1997; expected 5656500000.0
quietly summarize value if role == "el_NY_1997"
assert r(N) == 1
scalar f1196 = r(mean)
display "el_NY_1997 = " %20.6f f1196
* f1197 = ng_over_el_NY_1997; expected 0.6461592857774242
scalar f1197 = f1195/f1196
display "ng_over_el_NY_1997 = " %20.6f f1197
* f1198 = ng_OH_1997; expected 2393200000.0
quietly summarize value if role == "ng_OH_1997"
assert r(N) == 1
scalar f1198 = r(mean)
display "ng_OH_1997 = " %20.6f f1198
* f1199 = el_OH_1997; expected 3764600000.0
quietly summarize value if role == "el_OH_1997"
assert r(N) == 1
scalar f1199 = r(mean)
display "el_OH_1997 = " %20.6f f1199
* f1200 = ng_over_el_OH_1997; expected 0.6357116293895766
scalar f1200 = f1198/f1199
display "ng_over_el_OH_1997 = " %20.6f f1200
* f1201 = ng_OK_1997; expected 447100000.0
quietly summarize value if role == "ng_OK_1997"
assert r(N) == 1
scalar f1201 = r(mean)
display "ng_OK_1997 = " %20.6f f1201
* f1202 = el_OK_1997; expected 1151900000.0
quietly summarize value if role == "el_OK_1997"
assert r(N) == 1
scalar f1202 = r(mean)
display "el_OK_1997 = " %20.6f f1202
* f1203 = ng_over_el_OK_1997; expected 0.3881413317128223
scalar f1203 = f1201/f1202
display "ng_over_el_OK_1997 = " %20.6f f1203
* f1204 = ng_OR_1997; expected 202000000.0
quietly summarize value if role == "ng_OR_1997"
assert r(N) == 1
scalar f1204 = r(mean)
display "ng_OR_1997 = " %20.6f f1204
* f1205 = el_OR_1997; expected 956200000.0
quietly summarize value if role == "el_OR_1997"
assert r(N) == 1
scalar f1205 = r(mean)
display "el_OR_1997 = " %20.6f f1205
* f1206 = ng_over_el_OR_1997; expected 0.21125287596737086
scalar f1206 = f1204/f1205
display "ng_over_el_OR_1997 = " %20.6f f1206
* f1207 = ng_PA_1997; expected 2186600000.0
quietly summarize value if role == "ng_PA_1997"
assert r(N) == 1
scalar f1207 = r(mean)
display "ng_PA_1997 = " %20.6f f1207
* f1208 = el_PA_1997; expected 4232600000.0
quietly summarize value if role == "el_PA_1997"
assert r(N) == 1
scalar f1208 = r(mean)
display "el_PA_1997 = " %20.6f f1208
* f1209 = ng_over_el_PA_1997; expected 0.5166091763927609
scalar f1209 = f1207/f1208
display "ng_over_el_PA_1997 = " %20.6f f1209
* f1210 = ng_RI_1997; expected 174500000.0
quietly summarize value if role == "ng_RI_1997"
assert r(N) == 1
scalar f1210 = r(mean)
display "ng_RI_1997 = " %20.6f f1210
* f1211 = el_RI_1997; expected 301300000.0
quietly summarize value if role == "el_RI_1997"
assert r(N) == 1
scalar f1211 = r(mean)
display "el_RI_1997 = " %20.6f f1211
* f1212 = ng_over_el_RI_1997; expected 0.5791569863923001
scalar f1212 = f1210/f1211
display "ng_over_el_RI_1997 = " %20.6f f1212
* f1213 = ng_SC_1997; expected 215500000.0
quietly summarize value if role == "ng_SC_1997"
assert r(N) == 1
scalar f1213 = r(mean)
display "ng_SC_1997 = " %20.6f f1213
* f1214 = el_SC_1997; expected 1622800000.0
quietly summarize value if role == "el_SC_1997"
assert r(N) == 1
scalar f1214 = r(mean)
display "el_SC_1997 = " %20.6f f1214
* f1215 = ng_over_el_SC_1997; expected 0.13279516884397338
scalar f1215 = f1213/f1214
display "ng_over_el_SC_1997 = " %20.6f f1215
* f1216 = ng_SD_1997; expected 75900000.0
quietly summarize value if role == "ng_SD_1997"
assert r(N) == 1
scalar f1216 = r(mean)
display "ng_SD_1997 = " %20.6f f1216
* f1217 = el_SD_1997; expected 239100000.0
quietly summarize value if role == "el_SD_1997"
assert r(N) == 1
scalar f1217 = r(mean)
display "el_SD_1997 = " %20.6f f1217
* f1218 = ng_over_el_SD_1997; expected 0.3174404015056462
scalar f1218 = f1216/f1217
display "ng_over_el_SD_1997 = " %20.6f f1218
* f1219 = ng_TN_1997; expected 443100000.0
quietly summarize value if role == "ng_TN_1997"
assert r(N) == 1
scalar f1219 = r(mean)
display "ng_TN_1997 = " %20.6f f1219
* f1220 = el_TN_1997; expected 2010800000.0
quietly summarize value if role == "el_TN_1997"
assert r(N) == 1
scalar f1220 = r(mean)
display "el_TN_1997 = " %20.6f f1220
* f1221 = ng_over_el_TN_1997; expected 0.22036005569922418
scalar f1221 = f1219/f1220
display "ng_over_el_TN_1997 = " %20.6f f1221
* f1222 = ng_TX_1997; expected 1485100000.0
quietly summarize value if role == "ng_TX_1997"
assert r(N) == 1
scalar f1222 = r(mean)
display "ng_TX_1997 = " %20.6f f1222
* f1223 = el_TX_1997; expected 7904600000.0
quietly summarize value if role == "el_TX_1997"
assert r(N) == 1
scalar f1223 = r(mean)
display "el_TX_1997 = " %20.6f f1223
* f1224 = ng_over_el_TX_1997; expected 0.18787794448801964
scalar f1224 = f1222/f1223
display "ng_over_el_TX_1997 = " %20.6f f1224
* f1225 = ng_UT_1997; expected 298100000.0
quietly summarize value if role == "ng_UT_1997"
assert r(N) == 1
scalar f1225 = r(mean)
display "ng_UT_1997 = " %20.6f f1225
* f1226 = el_UT_1997; expected 389900000.0
quietly summarize value if role == "el_UT_1997"
assert r(N) == 1
scalar f1226 = r(mean)
display "el_UT_1997 = " %20.6f f1226
* f1227 = ng_over_el_UT_1997; expected 0.7645550141061811
scalar f1227 = f1225/f1226
display "ng_over_el_UT_1997 = " %20.6f f1227
* f1228 = ng_VA_1997; expected 635600000.0
quietly summarize value if role == "ng_VA_1997"
assert r(N) == 1
scalar f1228 = r(mean)
display "ng_VA_1997 = " %20.6f f1228
* f1229 = el_VA_1997; expected 2628100000.0
quietly summarize value if role == "el_VA_1997"
assert r(N) == 1
scalar f1229 = r(mean)
display "el_VA_1997 = " %20.6f f1229
* f1230 = ng_over_el_VA_1997; expected 0.2418477226893954
scalar f1230 = f1228/f1229
display "ng_over_el_VA_1997 = " %20.6f f1230
* f1231 = ng_VT_1997; expected 16900000.0
quietly summarize value if role == "ng_VT_1997"
assert r(N) == 1
scalar f1231 = r(mean)
display "ng_VT_1997 = " %20.6f f1231
* f1232 = el_VT_1997; expected 228100000.0
quietly summarize value if role == "el_VT_1997"
assert r(N) == 1
scalar f1232 = r(mean)
display "el_VT_1997 = " %20.6f f1232
* f1233 = ng_over_el_VT_1997; expected 0.07409031126698816
scalar f1233 = f1231/f1232
display "ng_over_el_VT_1997 = " %20.6f f1233
* f1234 = ng_WA_1997; expected 348600000.0
quietly summarize value if role == "ng_WA_1997"
assert r(N) == 1
scalar f1234 = r(mean)
display "ng_WA_1997 = " %20.6f f1234
* f1235 = el_WA_1997; expected 1572200000.0
quietly summarize value if role == "el_WA_1997"
assert r(N) == 1
scalar f1235 = r(mean)
display "el_WA_1997 = " %20.6f f1235
* f1236 = ng_over_el_WA_1997; expected 0.22172751558325912
scalar f1236 = f1234/f1235
display "ng_over_el_WA_1997 = " %20.6f f1236
* f1237 = ng_WI_1997; expected 873300000.0
quietly summarize value if role == "ng_WI_1997"
assert r(N) == 1
scalar f1237 = r(mean)
display "ng_WI_1997 = " %20.6f f1237
* f1238 = el_WI_1997; expected 1272600000.0
quietly summarize value if role == "el_WI_1997"
assert r(N) == 1
scalar f1238 = r(mean)
display "el_WI_1997 = " %20.6f f1238
* f1239 = ng_over_el_WI_1997; expected 0.6862329090051862
scalar f1239 = f1237/f1238
display "ng_over_el_WI_1997 = " %20.6f f1239
* f1240 = ng_WV_1997; expected 245100000.0
quietly summarize value if role == "ng_WV_1997"
assert r(N) == 1
scalar f1240 = r(mean)
display "ng_WV_1997 = " %20.6f f1240
* f1241 = el_WV_1997; expected 564800000.0
quietly summarize value if role == "el_WV_1997"
assert r(N) == 1
scalar f1241 = r(mean)
display "el_WV_1997 = " %20.6f f1241
* f1242 = ng_over_el_WV_1997; expected 0.4339589235127479
scalar f1242 = f1240/f1241
display "ng_over_el_WV_1997 = " %20.6f f1242
* f1243 = ng_WY_1997; expected 59500000.0
quietly summarize value if role == "ng_WY_1997"
assert r(N) == 1
scalar f1243 = r(mean)
display "ng_WY_1997 = " %20.6f f1243
* f1244 = el_WY_1997; expected 124900000.0
quietly summarize value if role == "el_WY_1997"
assert r(N) == 1
scalar f1244 = r(mean)
display "el_WY_1997 = " %20.6f f1244
* f1245 = ng_over_el_WY_1997; expected 0.4763811048839071
scalar f1245 = f1243/f1244
display "ng_over_el_WY_1997 = " %20.6f f1245
* f1246 = ng_US_1997; expected 34589800000.0
quietly summarize value if role == "ng_US_1997"
assert r(N) == 1
scalar f1246 = r(mean)
display "ng_US_1997 = " %20.6f f1246
* f1247 = el_US_1997; expected 90703900000.0
quietly summarize value if role == "el_US_1997"
assert r(N) == 1
scalar f1247 = r(mean)
display "el_US_1997 = " %20.6f f1247
* f1248 = ng_over_el_US_1997; expected 0.3813485417936825
scalar f1248 = f1246/f1247
display "ng_over_el_US_1997 = " %20.6f f1248
* f1249 = ng_AK_1998; expected 57300000.0
quietly summarize value if role == "ng_AK_1998"
assert r(N) == 1
scalar f1249 = r(mean)
display "ng_AK_1998 = " %20.6f f1249
* f1250 = el_AK_1998; expected 203300000.0
quietly summarize value if role == "el_AK_1998"
assert r(N) == 1
scalar f1250 = r(mean)
display "el_AK_1998 = " %20.6f f1250
* f1251 = ng_over_el_AK_1998; expected 0.2818494835218888
scalar f1251 = f1249/f1250
display "ng_over_el_AK_1998 = " %20.6f f1251
* f1252 = ng_AL_1998; expected 382100000.0
quietly summarize value if role == "ng_AL_1998"
assert r(N) == 1
scalar f1252 = r(mean)
display "ng_AL_1998 = " %20.6f f1252
* f1253 = el_AL_1998; expected 1896800000.0
quietly summarize value if role == "el_AL_1998"
assert r(N) == 1
scalar f1253 = r(mean)
display "el_AL_1998 = " %20.6f f1253
* f1254 = ng_over_el_AL_1998; expected 0.20144453816954871
scalar f1254 = f1252/f1253
display "ng_over_el_AL_1998 = " %20.6f f1254
* f1255 = ng_AR_1998; expected 261600000.0
quietly summarize value if role == "ng_AR_1998"
assert r(N) == 1
scalar f1255 = r(mean)
display "ng_AR_1998 = " %20.6f f1255
* f1256 = el_AR_1998; expected 1076400000.0
quietly summarize value if role == "el_AR_1998"
assert r(N) == 1
scalar f1256 = r(mean)
display "el_AR_1998 = " %20.6f f1256
* f1257 = ng_over_el_AR_1998; expected 0.24303232998885171
scalar f1257 = f1255/f1256
display "ng_over_el_AR_1998 = " %20.6f f1257
* f1258 = ng_AZ_1998; expected 306900000.0
quietly summarize value if role == "ng_AZ_1998"
assert r(N) == 1
scalar f1258 = r(mean)
display "ng_AZ_1998 = " %20.6f f1258
* f1259 = el_AZ_1998; expected 1874900000.0
quietly summarize value if role == "el_AZ_1998"
assert r(N) == 1
scalar f1259 = r(mean)
display "el_AZ_1998 = " %20.6f f1259
* f1260 = ng_over_el_AZ_1998; expected 0.1636887300656035
scalar f1260 = f1258/f1259
display "ng_over_el_AZ_1998 = " %20.6f f1260
* f1261 = ng_CA_1998; expected 3805500000.0
quietly summarize value if role == "ng_CA_1998"
assert r(N) == 1
scalar f1261 = r(mean)
display "ng_CA_1998 = " %20.6f f1261
* f1262 = el_CA_1998; expected 7964100000.0
quietly summarize value if role == "el_CA_1998"
assert r(N) == 1
scalar f1262 = r(mean)
display "el_CA_1998 = " %20.6f f1262
* f1263 = ng_over_el_CA_1998; expected 0.47783177006818095
scalar f1263 = f1261/f1262
display "ng_over_el_CA_1998 = " %20.6f f1263
* f1264 = ng_CO_1998; expected 578600000.0
quietly summarize value if role == "ng_CO_1998"
assert r(N) == 1
scalar f1264 = r(mean)
display "ng_CO_1998 = " %20.6f f1264
* f1265 = el_CO_1998; expected 942400000.0
quietly summarize value if role == "el_CO_1998"
assert r(N) == 1
scalar f1265 = r(mean)
display "el_CO_1998 = " %20.6f f1265
* f1266 = ng_over_el_CO_1998; expected 0.6139643463497453
scalar f1266 = f1264/f1265
display "ng_over_el_CO_1998 = " %20.6f f1266
* f1267 = ng_CT_1998; expected 374500000.0
quietly summarize value if role == "ng_CT_1998"
assert r(N) == 1
scalar f1267 = r(mean)
display "ng_CT_1998 = " %20.6f f1267
* f1268 = el_CT_1998; expected 1306300000.0
quietly summarize value if role == "el_CT_1998"
assert r(N) == 1
scalar f1268 = r(mean)
display "el_CT_1998 = " %20.6f f1268
* f1269 = ng_over_el_CT_1998; expected 0.28668759090561124
scalar f1269 = f1267/f1268
display "ng_over_el_CT_1998 = " %20.6f f1269
* f1270 = ng_DC_1998; expected 118000000.0
quietly summarize value if role == "ng_DC_1998"
assert r(N) == 1
scalar f1270 = r(mean)
display "ng_DC_1998 = " %20.6f f1270
* f1271 = el_DC_1998; expected 127700000.0
quietly summarize value if role == "el_DC_1998"
assert r(N) == 1
scalar f1271 = r(mean)
display "el_DC_1998 = " %20.6f f1271
* f1272 = ng_over_el_DC_1998; expected 0.9240407204385278
scalar f1272 = f1270/f1271
display "ng_over_el_DC_1998 = " %20.6f f1272
* f1273 = ng_DE_1998; expected 69000000.0
quietly summarize value if role == "ng_DE_1998"
assert r(N) == 1
scalar f1273 = r(mean)
display "ng_DE_1998 = " %20.6f f1273
* f1274 = el_DE_1998; expected 304800000.0
quietly summarize value if role == "el_DE_1998"
assert r(N) == 1
scalar f1274 = r(mean)
display "el_DE_1998 = " %20.6f f1274
* f1275 = ng_over_el_DE_1998; expected 0.2263779527559055
scalar f1275 = f1273/f1274
display "ng_over_el_DE_1998 = " %20.6f f1275
* f1276 = ng_FL_1998; expected 159200000.0
quietly summarize value if role == "ng_FL_1998"
assert r(N) == 1
scalar f1276 = r(mean)
display "ng_FL_1998 = " %20.6f f1276
* f1277 = el_FL_1998; expected 7557100000.0
quietly summarize value if role == "el_FL_1998"
assert r(N) == 1
scalar f1277 = r(mean)
display "el_FL_1998 = " %20.6f f1277
* f1278 = ng_over_el_FL_1998; expected 0.02106628203940665
scalar f1278 = f1276/f1277
display "ng_over_el_FL_1998 = " %20.6f f1278
* f1279 = ng_GA_1998; expected 728200000.0
quietly summarize value if role == "ng_GA_1998"
assert r(N) == 1
scalar f1279 = r(mean)
display "ng_GA_1998 = " %20.6f f1279
* f1280 = el_GA_1998; expected 3185200000.0
quietly summarize value if role == "el_GA_1998"
assert r(N) == 1
scalar f1280 = r(mean)
display "el_GA_1998 = " %20.6f f1280
* f1281 = ng_over_el_GA_1998; expected 0.22861986688434008
scalar f1281 = f1279/f1280
display "ng_over_el_GA_1998 = " %20.6f f1281
* f1282 = ng_HI_1998; expected 10300000.0
quietly summarize value if role == "ng_HI_1998"
assert r(N) == 1
scalar f1282 = r(mean)
display "ng_HI_1998 = " %20.6f f1282
* f1283 = el_HI_1998; expected 364900000.0
quietly summarize value if role == "el_HI_1998"
assert r(N) == 1
scalar f1283 = r(mean)
display "el_HI_1998 = " %20.6f f1283
* f1284 = ng_over_el_HI_1998; expected 0.028226911482597972
scalar f1284 = f1282/f1283
display "ng_over_el_HI_1998 = " %20.6f f1284
* f1285 = ng_IA_1998; expected 410700000.0
quietly summarize value if role == "ng_IA_1998"
assert r(N) == 1
scalar f1285 = r(mean)
display "ng_IA_1998 = " %20.6f f1285
* f1286 = el_IA_1998; expected 993500000.0
quietly summarize value if role == "el_IA_1998"
assert r(N) == 1
scalar f1286 = r(mean)
display "el_IA_1998 = " %20.6f f1286
* f1287 = ng_over_el_IA_1998; expected 0.41338701560140917
scalar f1287 = f1285/f1286
display "ng_over_el_IA_1998 = " %20.6f f1287
* f1288 = ng_ID_1998; expected 85300000.0
quietly summarize value if role == "ng_ID_1998"
assert r(N) == 1
scalar f1288 = r(mean)
display "ng_ID_1998 = " %20.6f f1288
* f1289 = el_ID_1998; expected 348900000.0
quietly summarize value if role == "el_ID_1998"
assert r(N) == 1
scalar f1289 = r(mean)
display "el_ID_1998 = " %20.6f f1289
* f1290 = ng_over_el_ID_1998; expected 0.24448265978790484
scalar f1290 = f1288/f1289
display "ng_over_el_ID_1998 = " %20.6f f1290
* f1291 = ng_IL_1998; expected 2241700000.0
quietly summarize value if role == "ng_IL_1998"
assert r(N) == 1
scalar f1291 = r(mean)
display "ng_IL_1998 = " %20.6f f1291
* f1292 = el_IL_1998; expected 3910200000.0
quietly summarize value if role == "el_IL_1998"
assert r(N) == 1
scalar f1292 = r(mean)
display "el_IL_1998 = " %20.6f f1292
* f1293 = ng_over_el_IL_1998; expected 0.5732954836069766
scalar f1293 = f1291/f1292
display "ng_over_el_IL_1998 = " %20.6f f1293
* f1294 = ng_IN_1998; expected 919200000.0
quietly summarize value if role == "ng_IN_1998"
assert r(N) == 1
scalar f1294 = r(mean)
display "ng_IN_1998 = " %20.6f f1294
* f1295 = el_IN_1998; expected 1916100000.0
quietly summarize value if role == "el_IN_1998"
assert r(N) == 1
scalar f1295 = r(mean)
display "el_IN_1998 = " %20.6f f1295
* f1296 = ng_over_el_IN_1998; expected 0.479724440269297
scalar f1296 = f1294/f1295
display "ng_over_el_IN_1998 = " %20.6f f1296
* f1297 = ng_KS_1998; expected 421300000.0
quietly summarize value if role == "ng_KS_1998"
assert r(N) == 1
scalar f1297 = r(mean)
display "ng_KS_1998 = " %20.6f f1297
* f1298 = el_KS_1998; expected 905500000.0
quietly summarize value if role == "el_KS_1998"
assert r(N) == 1
scalar f1298 = r(mean)
display "el_KS_1998 = " %20.6f f1298
* f1299 = ng_over_el_KS_1998; expected 0.4652678078409718
scalar f1299 = f1297/f1298
display "ng_over_el_KS_1998 = " %20.6f f1299
* f1300 = ng_KY_1998; expected 334900000.0
quietly summarize value if role == "ng_KY_1998"
assert r(N) == 1
scalar f1300 = r(mean)
display "ng_KY_1998 = " %20.6f f1300
* f1301 = el_KY_1998; expected 1215900000.0
quietly summarize value if role == "el_KY_1998"
assert r(N) == 1
scalar f1301 = r(mean)
display "el_KY_1998 = " %20.6f f1301
* f1302 = ng_over_el_KY_1998; expected 0.2754338350193272
scalar f1302 = f1300/f1301
display "ng_over_el_KY_1998 = " %20.6f f1302
* f1303 = ng_LA_1998; expected 317800000.0
quietly summarize value if role == "ng_LA_1998"
assert r(N) == 1
scalar f1303 = r(mean)
display "ng_LA_1998 = " %20.6f f1303
* f1304 = el_LA_1998; expected 1888800000.0
quietly summarize value if role == "el_LA_1998"
assert r(N) == 1
scalar f1304 = r(mean)
display "el_LA_1998 = " %20.6f f1304
* f1305 = ng_over_el_LA_1998; expected 0.16825497670478612
scalar f1305 = f1303/f1304
display "ng_over_el_LA_1998 = " %20.6f f1305
* f1306 = ng_MA_1998; expected 961400000.0
quietly summarize value if role == "ng_MA_1998"
assert r(N) == 1
scalar f1306 = r(mean)
display "ng_MA_1998 = " %20.6f f1306
* f1307 = el_MA_1998; expected 1736800000.0
quietly summarize value if role == "el_MA_1998"
assert r(N) == 1
scalar f1307 = r(mean)
display "el_MA_1998 = " %20.6f f1307
* f1308 = ng_over_el_MA_1998; expected 0.553546752648549
scalar f1308 = f1306/f1307
display "ng_over_el_MA_1998 = " %20.6f f1308
* f1309 = ng_MD_1998; expected 564200000.0
quietly summarize value if role == "ng_MD_1998"
assert r(N) == 1
scalar f1309 = r(mean)
display "ng_MD_1998 = " %20.6f f1309
* f1310 = el_MD_1998; expected 1890100000.0
quietly summarize value if role == "el_MD_1998"
assert r(N) == 1
scalar f1310 = r(mean)
display "el_MD_1998 = " %20.6f f1310
* f1311 = ng_over_el_MD_1998; expected 0.2985027247235596
scalar f1311 = f1309/f1310
display "ng_over_el_MD_1998 = " %20.6f f1311
* f1312 = ng_ME_1998; expected 7400000.0
quietly summarize value if role == "ng_ME_1998"
assert r(N) == 1
scalar f1312 = r(mean)
display "ng_ME_1998 = " %20.6f f1312
* f1313 = el_ME_1998; expected 467300000.0
quietly summarize value if role == "el_ME_1998"
assert r(N) == 1
scalar f1313 = r(mean)
display "el_ME_1998 = " %20.6f f1313
* f1314 = ng_over_el_ME_1998; expected 0.015835651615664456
scalar f1314 = f1312/f1313
display "ng_over_el_ME_1998 = " %20.6f f1314
* f1315 = ng_MI_1998; expected 1652900000.0
quietly summarize value if role == "ng_MI_1998"
assert r(N) == 1
scalar f1315 = r(mean)
display "ng_MI_1998 = " %20.6f f1315
* f1316 = el_MI_1998; expected 2584200000.0
quietly summarize value if role == "el_MI_1998"
assert r(N) == 1
scalar f1316 = r(mean)
display "el_MI_1998 = " %20.6f f1316
* f1317 = ng_over_el_MI_1998; expected 0.639617676650414
scalar f1317 = f1315/f1316
display "ng_over_el_MI_1998 = " %20.6f f1317
* f1318 = ng_MN_1998; expected 605300000.0
quietly summarize value if role == "ng_MN_1998"
assert r(N) == 1
scalar f1318 = r(mean)
display "ng_MN_1998 = " %20.6f f1318
* f1319 = el_MN_1998; expected 1273000000.0
quietly summarize value if role == "el_MN_1998"
assert r(N) == 1
scalar f1319 = r(mean)
display "el_MN_1998 = " %20.6f f1319
* f1320 = ng_over_el_MN_1998; expected 0.475490966221524
scalar f1320 = f1318/f1319
display "ng_over_el_MN_1998 = " %20.6f f1320
* f1321 = ng_MO_1998; expected 727800000.0
quietly summarize value if role == "ng_MO_1998"
assert r(N) == 1
scalar f1321 = r(mean)
display "ng_MO_1998 = " %20.6f f1321
* f1322 = el_MO_1998; expected 2001400000.0
quietly summarize value if role == "el_MO_1998"
assert r(N) == 1
scalar f1322 = r(mean)
display "el_MO_1998 = " %20.6f f1322
* f1323 = ng_over_el_MO_1998; expected 0.3636454481862696
scalar f1323 = f1321/f1322
display "ng_over_el_MO_1998 = " %20.6f f1323
* f1324 = ng_MS_1998; expected 151100000.0
quietly summarize value if role == "ng_MS_1998"
assert r(N) == 1
scalar f1324 = r(mean)
display "ng_MS_1998 = " %20.6f f1324
* f1325 = el_MS_1998; expected 1151600000.0
quietly summarize value if role == "el_MS_1998"
assert r(N) == 1
scalar f1325 = r(mean)
display "el_MS_1998 = " %20.6f f1325
* f1326 = ng_over_el_MS_1998; expected 0.13120875303924973
scalar f1326 = f1324/f1325
display "ng_over_el_MS_1998 = " %20.6f f1326
* f1327 = ng_MT_1998; expected 100700000.0
quietly summarize value if role == "ng_MT_1998"
assert r(N) == 1
scalar f1327 = r(mean)
display "ng_MT_1998 = " %20.6f f1327
* f1328 = el_MT_1998; expected 241900000.0
quietly summarize value if role == "el_MT_1998"
assert r(N) == 1
scalar f1328 = r(mean)
display "el_MT_1998 = " %20.6f f1328
* f1329 = ng_over_el_MT_1998; expected 0.4162877221992559
scalar f1329 = f1327/f1328
display "ng_over_el_MT_1998 = " %20.6f f1329
* f1330 = ng_NC_1998; expected 441300000.0
quietly summarize value if role == "ng_NC_1998"
assert r(N) == 1
scalar f1330 = r(mean)
display "ng_NC_1998 = " %20.6f f1330
* f1331 = el_NC_1998; expected 3434200000.0
quietly summarize value if role == "el_NC_1998"
assert r(N) == 1
scalar f1331 = r(mean)
display "el_NC_1998 = " %20.6f f1331
* f1332 = ng_over_el_NC_1998; expected 0.12850154329974958
scalar f1332 = f1330/f1331
display "ng_over_el_NC_1998 = " %20.6f f1332
* f1333 = ng_ND_1998; expected 52100000.0
quietly summarize value if role == "ng_ND_1998"
assert r(N) == 1
scalar f1333 = r(mean)
display "ng_ND_1998 = " %20.6f f1333
* f1334 = el_ND_1998; expected 212300000.0
quietly summarize value if role == "el_ND_1998"
assert r(N) == 1
scalar f1334 = r(mean)
display "el_ND_1998 = " %20.6f f1334
* f1335 = ng_over_el_ND_1998; expected 0.245407442298634
scalar f1335 = f1333/f1334
display "ng_over_el_ND_1998 = " %20.6f f1335
* f1336 = ng_NE_1998; expected 209200000.0
quietly summarize value if role == "ng_NE_1998"
assert r(N) == 1
scalar f1336 = r(mean)
display "ng_NE_1998 = " %20.6f f1336
* f1337 = el_NE_1998; expected 526800000.0
quietly summarize value if role == "el_NE_1998"
assert r(N) == 1
scalar f1337 = r(mean)
display "el_NE_1998 = " %20.6f f1337
* f1338 = ng_over_el_NE_1998; expected 0.39711465451784356
scalar f1338 = f1336/f1337
display "ng_over_el_NE_1998 = " %20.6f f1338
* f1339 = ng_NH_1998; expected 50900000.0
quietly summarize value if role == "ng_NH_1998"
assert r(N) == 1
scalar f1339 = r(mean)
display "ng_NH_1998 = " %20.6f f1339
* f1340 = el_NH_1998; expected 472600000.0
quietly summarize value if role == "el_NH_1998"
assert r(N) == 1
scalar f1340 = r(mean)
display "el_NH_1998 = " %20.6f f1340
* f1341 = ng_over_el_NH_1998; expected 0.10770207363520948
scalar f1341 = f1339/f1340
display "ng_over_el_NH_1998 = " %20.6f f1341
* f1342 = ng_NJ_1998; expected 1441500000.0
quietly summarize value if role == "ng_NJ_1998"
assert r(N) == 1
scalar f1342 = r(mean)
display "ng_NJ_1998 = " %20.6f f1342
* f1343 = el_NJ_1998; expected 2642000000.0
quietly summarize value if role == "el_NJ_1998"
assert r(N) == 1
scalar f1343 = r(mean)
display "el_NJ_1998 = " %20.6f f1343
* f1344 = ng_over_el_NJ_1998; expected 0.5456093868281605
scalar f1344 = f1342/f1343
display "ng_over_el_NJ_1998 = " %20.6f f1344
* f1345 = ng_NM_1998; expected 187300000.0
quietly summarize value if role == "ng_NM_1998"
assert r(N) == 1
scalar f1345 = r(mean)
display "ng_NM_1998 = " %20.6f f1345
* f1346 = el_NM_1998; expected 410700000.0
quietly summarize value if role == "el_NM_1998"
assert r(N) == 1
scalar f1346 = r(mean)
display "el_NM_1998 = " %20.6f f1346
* f1347 = ng_over_el_NM_1998; expected 0.4560506452398344
scalar f1347 = f1345/f1346
display "ng_over_el_NM_1998 = " %20.6f f1347
* f1348 = ng_NV_1998; expected 213500000.0
quietly summarize value if role == "ng_NV_1998"
assert r(N) == 1
scalar f1348 = r(mean)
display "ng_NV_1998 = " %20.6f f1348
* f1349 = el_NV_1998; expected 558200000.0
quietly summarize value if role == "el_NV_1998"
assert r(N) == 1
scalar f1349 = r(mean)
display "el_NV_1998 = " %20.6f f1349
* f1350 = ng_over_el_NV_1998; expected 0.3824793980652096
scalar f1350 = f1348/f1349
display "ng_over_el_NV_1998 = " %20.6f f1350
* f1351 = ng_NY_1998; expected 3255900000.0
quietly summarize value if role == "ng_NY_1998"
assert r(N) == 1
scalar f1351 = r(mean)
display "ng_NY_1998 = " %20.6f f1351
* f1352 = el_NY_1998; expected 5523200000.0
quietly summarize value if role == "el_NY_1998"
assert r(N) == 1
scalar f1352 = r(mean)
display "el_NY_1998 = " %20.6f f1352
* f1353 = ng_over_el_NY_1998; expected 0.5894952201622248
scalar f1353 = f1351/f1352
display "ng_over_el_NY_1998 = " %20.6f f1353
* f1354 = ng_OH_1998; expected 1907000000.0
quietly summarize value if role == "ng_OH_1998"
assert r(N) == 1
scalar f1354 = r(mean)
display "ng_OH_1998 = " %20.6f f1354
* f1355 = el_OH_1998; expected 3874700000.0
quietly summarize value if role == "el_OH_1998"
assert r(N) == 1
scalar f1355 = r(mean)
display "el_OH_1998 = " %20.6f f1355
* f1356 = ng_over_el_OH_1998; expected 0.49216713552016933
scalar f1356 = f1354/f1355
display "ng_over_el_OH_1998 = " %20.6f f1356
* f1357 = ng_OK_1998; expected 394500000.0
quietly summarize value if role == "ng_OK_1998"
assert r(N) == 1
scalar f1357 = r(mean)
display "ng_OK_1998 = " %20.6f f1357
* f1358 = el_OK_1998; expected 1281600000.0
quietly summarize value if role == "el_OK_1998"
assert r(N) == 1
scalar f1358 = r(mean)
display "el_OK_1998 = " %20.6f f1358
* f1359 = ng_over_el_OK_1998; expected 0.3078183520599251
scalar f1359 = f1357/f1358
display "ng_over_el_OK_1998 = " %20.6f f1359
* f1360 = ng_OR_1998; expected 234400000.0
quietly summarize value if role == "ng_OR_1998"
assert r(N) == 1
scalar f1360 = r(mean)
display "ng_OR_1998 = " %20.6f f1360
* f1361 = el_OR_1998; expected 1021700000.0
quietly summarize value if role == "el_OR_1998"
assert r(N) == 1
scalar f1361 = r(mean)
display "el_OR_1998 = " %20.6f f1361
* f1362 = ng_over_el_OR_1998; expected 0.2294215523147695
scalar f1362 = f1360/f1361
display "ng_over_el_OR_1998 = " %20.6f f1362
* f1363 = ng_PA_1998; expected 1841500000.0
quietly summarize value if role == "ng_PA_1998"
assert r(N) == 1
scalar f1363 = r(mean)
display "ng_PA_1998 = " %20.6f f1363
* f1364 = el_PA_1998; expected 4235000000.0
quietly summarize value if role == "el_PA_1998"
assert r(N) == 1
scalar f1364 = r(mean)
display "el_PA_1998 = " %20.6f f1364
* f1365 = ng_over_el_PA_1998; expected 0.4348288075560803
scalar f1365 = f1363/f1364
display "ng_over_el_PA_1998 = " %20.6f f1365
* f1366 = ng_RI_1998; expected 157400000.0
quietly summarize value if role == "ng_RI_1998"
assert r(N) == 1
scalar f1366 = r(mean)
display "ng_RI_1998 = " %20.6f f1366
* f1367 = el_RI_1998; expected 275100000.0
quietly summarize value if role == "el_RI_1998"
assert r(N) == 1
scalar f1367 = r(mean)
display "el_RI_1998 = " %20.6f f1367
* f1368 = ng_over_el_RI_1998; expected 0.5721555797891675
scalar f1368 = f1366/f1367
display "ng_over_el_RI_1998 = " %20.6f f1368
* f1369 = ng_SC_1998; expected 211100000.0
quietly summarize value if role == "ng_SC_1998"
assert r(N) == 1
scalar f1369 = r(mean)
display "ng_SC_1998 = " %20.6f f1369
* f1370 = el_SC_1998; expected 1766700000.0
quietly summarize value if role == "el_SC_1998"
assert r(N) == 1
scalar f1370 = r(mean)
display "el_SC_1998 = " %20.6f f1370
* f1371 = ng_over_el_SC_1998; expected 0.11948831154129168
scalar f1371 = f1369/f1370
display "ng_over_el_SC_1998 = " %20.6f f1371
* f1372 = ng_SD_1998; expected 65100000.0
quietly summarize value if role == "ng_SD_1998"
assert r(N) == 1
scalar f1372 = r(mean)
display "ng_SD_1998 = " %20.6f f1372
* f1373 = el_SD_1998; expected 240000000.0
quietly summarize value if role == "el_SD_1998"
assert r(N) == 1
scalar f1373 = r(mean)
display "el_SD_1998 = " %20.6f f1373
* f1374 = ng_over_el_SD_1998; expected 0.27125
scalar f1374 = f1372/f1373
display "ng_over_el_SD_1998 = " %20.6f f1374
* f1375 = ng_TN_1998; expected 399700000.0
quietly summarize value if role == "ng_TN_1998"
assert r(N) == 1
scalar f1375 = r(mean)
display "ng_TN_1998 = " %20.6f f1375
* f1376 = el_TN_1998; expected 2237700000.0
quietly summarize value if role == "el_TN_1998"
assert r(N) == 1
scalar f1376 = r(mean)
display "el_TN_1998 = " %20.6f f1376
* f1377 = ng_over_el_TN_1998; expected 0.17862090539393127
scalar f1377 = f1375/f1376
display "ng_over_el_TN_1998 = " %20.6f f1377
* f1378 = ng_TX_1998; expected 1228600000.0
quietly summarize value if role == "ng_TX_1998"
assert r(N) == 1
scalar f1378 = r(mean)
display "ng_TX_1998 = " %20.6f f1378
* f1379 = el_TX_1998; expected 8448200000.000001
quietly summarize value if role == "el_TX_1998"
assert r(N) == 1
scalar f1379 = r(mean)
display "el_TX_1998 = " %20.6f f1379
* f1380 = ng_over_el_TX_1998; expected 0.14542742832792782
scalar f1380 = f1378/f1379
display "ng_over_el_TX_1998 = " %20.6f f1380
* f1381 = ng_UT_1998; expected 316600000.0
quietly summarize value if role == "ng_UT_1998"
assert r(N) == 1
scalar f1381 = r(mean)
display "ng_UT_1998 = " %20.6f f1381
* f1382 = el_UT_1998; expected 393900000.0
quietly summarize value if role == "el_UT_1998"
assert r(N) == 1
scalar f1382 = r(mean)
display "el_UT_1998 = " %20.6f f1382
* f1383 = ng_over_el_UT_1998; expected 0.8037572988068038
scalar f1383 = f1381/f1382
display "ng_over_el_UT_1998 = " %20.6f f1383
* f1384 = ng_VA_1998; expected 541500000.0
quietly summarize value if role == "ng_VA_1998"
assert r(N) == 1
scalar f1384 = r(mean)
display "ng_VA_1998 = " %20.6f f1384
* f1385 = el_VA_1998; expected 2607600000.0
quietly summarize value if role == "el_VA_1998"
assert r(N) == 1
scalar f1385 = r(mean)
display "el_VA_1998 = " %20.6f f1385
* f1386 = ng_over_el_VA_1998; expected 0.20766221813161528
scalar f1386 = f1384/f1385
display "ng_over_el_VA_1998 = " %20.6f f1386
* f1387 = ng_VT_1998; expected 16100000.0
quietly summarize value if role == "ng_VT_1998"
assert r(N) == 1
scalar f1387 = r(mean)
display "ng_VT_1998 = " %20.6f f1387
* f1388 = el_VT_1998; expected 226600000.0
quietly summarize value if role == "el_VT_1998"
assert r(N) == 1
scalar f1388 = r(mean)
display "el_VT_1998 = " %20.6f f1388
* f1389 = ng_over_el_VT_1998; expected 0.07105030891438659
scalar f1389 = f1387/f1388
display "ng_over_el_VT_1998 = " %20.6f f1389
* f1390 = ng_WA_1998; expected 361700000.0
quietly summarize value if role == "ng_WA_1998"
assert r(N) == 1
scalar f1390 = r(mean)
display "ng_WA_1998 = " %20.6f f1390
* f1391 = el_WA_1998; expected 1577100000.0
quietly summarize value if role == "el_WA_1998"
assert r(N) == 1
scalar f1391 = r(mean)
display "el_WA_1998 = " %20.6f f1391
* f1392 = ng_over_el_WA_1998; expected 0.2293450003170376
scalar f1392 = f1390/f1391
display "ng_over_el_WA_1998 = " %20.6f f1392
* f1393 = ng_WI_1998; expected 713100000.0
quietly summarize value if role == "ng_WI_1998"
assert r(N) == 1
scalar f1393 = r(mean)
display "ng_WI_1998 = " %20.6f f1393
* f1394 = el_WI_1998; expected 1369000000.0
quietly summarize value if role == "el_WI_1998"
assert r(N) == 1
scalar f1394 = r(mean)
display "el_WI_1998 = " %20.6f f1394
* f1395 = ng_over_el_WI_1998; expected 0.520891161431702
scalar f1395 = f1393/f1394
display "ng_over_el_WI_1998 = " %20.6f f1395
* f1396 = ng_WV_1998; expected 216300000.0
quietly summarize value if role == "ng_WV_1998"
assert r(N) == 1
scalar f1396 = r(mean)
display "ng_WV_1998 = " %20.6f f1396
* f1397 = el_WV_1998; expected 569800000.0
quietly summarize value if role == "el_WV_1998"
assert r(N) == 1
scalar f1397 = r(mean)
display "el_WV_1998 = " %20.6f f1397
* f1398 = ng_over_el_WV_1998; expected 0.3796068796068796
scalar f1398 = f1396/f1397
display "ng_over_el_WV_1998 = " %20.6f f1398
* f1399 = ng_WY_1998; expected 65900000.0
quietly summarize value if role == "ng_WY_1998"
assert r(N) == 1
scalar f1399 = r(mean)
display "ng_WY_1998 = " %20.6f f1399
* f1400 = el_WY_1998; expected 126400000.0
quietly summarize value if role == "el_WY_1998"
assert r(N) == 1
scalar f1400 = r(mean)
display "el_WY_1998 = " %20.6f f1400
* f1401 = ng_over_el_WY_1998; expected 0.5213607594936709
scalar f1401 = f1399/f1400
display "ng_over_el_WY_1998 = " %20.6f f1401
* f1402 = ng_US_1998; expected 30874600000.0
quietly summarize value if role == "ng_US_1998"
assert r(N) == 1
scalar f1402 = r(mean)
display "ng_US_1998 = " %20.6f f1402
* f1403 = el_US_1998; expected 93360100000.0
quietly summarize value if role == "el_US_1998"
assert r(N) == 1
scalar f1403 = r(mean)
display "el_US_1998 = " %20.6f f1403
* f1404 = ng_over_el_US_1998; expected 0.33070444440397984
scalar f1404 = f1402/f1403
display "ng_over_el_US_1998 = " %20.6f f1404
* f1405 = ng_AK_1999; expected 64200000.0
quietly summarize value if role == "ng_AK_1999"
assert r(N) == 1
scalar f1405 = r(mean)
display "ng_AK_1999 = " %20.6f f1405
* f1406 = el_AK_1999; expected 208200000.0
quietly summarize value if role == "el_AK_1999"
assert r(N) == 1
scalar f1406 = r(mean)
display "el_AK_1999 = " %20.6f f1406
* f1407 = ng_over_el_AK_1999; expected 0.30835734870317005
scalar f1407 = f1405/f1406
display "ng_over_el_AK_1999 = " %20.6f f1407
* f1408 = ng_AL_1999; expected 355700000.0
quietly summarize value if role == "ng_AL_1999"
assert r(N) == 1
scalar f1408 = r(mean)
display "ng_AL_1999 = " %20.6f f1408
* f1409 = el_AL_1999; expected 1901400000.0
quietly summarize value if role == "el_AL_1999"
assert r(N) == 1
scalar f1409 = r(mean)
display "el_AL_1999 = " %20.6f f1409
* f1410 = ng_over_el_AL_1999; expected 0.1870726832859998
scalar f1410 = f1408/f1409
display "ng_over_el_AL_1999 = " %20.6f f1410
* f1411 = ng_AR_1999; expected 261700000.0
quietly summarize value if role == "ng_AR_1999"
assert r(N) == 1
scalar f1411 = r(mean)
display "ng_AR_1999 = " %20.6f f1411
* f1412 = el_AR_1999; expected 1042900000.0
quietly summarize value if role == "el_AR_1999"
assert r(N) == 1
scalar f1412 = r(mean)
display "el_AR_1999 = " %20.6f f1412
* f1413 = ng_over_el_AR_1999; expected 0.2509348930865855
scalar f1413 = f1411/f1412
display "ng_over_el_AR_1999 = " %20.6f f1413
* f1414 = ng_AZ_1999; expected 300700000.0
quietly summarize value if role == "ng_AZ_1999"
assert r(N) == 1
scalar f1414 = r(mean)
display "ng_AZ_1999 = " %20.6f f1414
* f1415 = el_AZ_1999; expected 1921800000.0
quietly summarize value if role == "el_AZ_1999"
assert r(N) == 1
scalar f1415 = r(mean)
display "el_AZ_1999 = " %20.6f f1415
* f1416 = ng_over_el_AZ_1999; expected 0.1564678946820689
scalar f1416 = f1414/f1415
display "ng_over_el_AZ_1999 = " %20.6f f1416
* f1417 = ng_CA_1999; expected 3763400000.0
quietly summarize value if role == "ng_CA_1999"
assert r(N) == 1
scalar f1417 = r(mean)
display "ng_CA_1999 = " %20.6f f1417
* f1418 = el_CA_1999; expected 8044900000.0
quietly summarize value if role == "el_CA_1999"
assert r(N) == 1
scalar f1418 = r(mean)
display "el_CA_1999 = " %20.6f f1418
* f1419 = ng_over_el_CA_1999; expected 0.46779947544407013
scalar f1419 = f1417/f1418
display "ng_over_el_CA_1999 = " %20.6f f1419
* f1420 = ng_CO_1999; expected 601200000.0
quietly summarize value if role == "ng_CO_1999"
assert r(N) == 1
scalar f1420 = r(mean)
display "ng_CO_1999 = " %20.6f f1420
* f1421 = el_CO_1999; expected 968900000.0
quietly summarize value if role == "el_CO_1999"
assert r(N) == 1
scalar f1421 = r(mean)
display "el_CO_1999 = " %20.6f f1421
* f1422 = ng_over_el_CO_1999; expected 0.6204974713592734
scalar f1422 = f1420/f1421
display "ng_over_el_CO_1999 = " %20.6f f1422
* f1423 = ng_CT_1999; expected 404400000.0
quietly summarize value if role == "ng_CT_1999"
assert r(N) == 1
scalar f1423 = r(mean)
display "ng_CT_1999 = " %20.6f f1423
* f1424 = el_CT_1999; expected 1331600000.0
quietly summarize value if role == "el_CT_1999"
assert r(N) == 1
scalar f1424 = r(mean)
display "el_CT_1999 = " %20.6f f1424
* f1425 = ng_over_el_CT_1999; expected 0.3036948032442175
scalar f1425 = f1423/f1424
display "ng_over_el_CT_1999 = " %20.6f f1425
* f1426 = ng_DC_1999; expected 123100000.0
quietly summarize value if role == "ng_DC_1999"
assert r(N) == 1
scalar f1426 = r(mean)
display "ng_DC_1999 = " %20.6f f1426
* f1427 = el_DC_1999; expected 131400000.0
quietly summarize value if role == "el_DC_1999"
assert r(N) == 1
scalar f1427 = r(mean)
display "el_DC_1999 = " %20.6f f1427
* f1428 = ng_over_el_DC_1999; expected 0.936834094368341
scalar f1428 = f1426/f1427
display "ng_over_el_DC_1999 = " %20.6f f1428
* f1429 = ng_DE_1999; expected 76500000.0
quietly summarize value if role == "ng_DE_1999"
assert r(N) == 1
scalar f1429 = r(mean)
display "ng_DE_1999 = " %20.6f f1429
* f1430 = el_DE_1999; expected 323800000.0
quietly summarize value if role == "el_DE_1999"
assert r(N) == 1
scalar f1430 = r(mean)
display "el_DE_1999 = " %20.6f f1430
* f1431 = ng_over_el_DE_1999; expected 0.23625694873378628
scalar f1431 = f1429/f1430
display "ng_over_el_DE_1999 = " %20.6f f1431
* f1432 = ng_FL_1999; expected 159900000.0
quietly summarize value if role == "ng_FL_1999"
assert r(N) == 1
scalar f1432 = r(mean)
display "ng_FL_1999 = " %20.6f f1432
* f1433 = el_FL_1999; expected 7253300000.0
quietly summarize value if role == "el_FL_1999"
assert r(N) == 1
scalar f1433 = r(mean)
display "el_FL_1999 = " %20.6f f1433
* f1434 = ng_over_el_FL_1999; expected 0.022045138075083067
scalar f1434 = f1432/f1433
display "ng_over_el_FL_1999 = " %20.6f f1434
* f1435 = ng_GA_1999; expected 431700000.0
quietly summarize value if role == "ng_GA_1999"
assert r(N) == 1
scalar f1435 = r(mean)
display "ng_GA_1999 = " %20.6f f1435
* f1436 = el_GA_1999; expected 3158800000.0
quietly summarize value if role == "el_GA_1999"
assert r(N) == 1
scalar f1436 = r(mean)
display "el_GA_1999 = " %20.6f f1436
* f1437 = ng_over_el_GA_1999; expected 0.13666582246422693
scalar f1437 = f1435/f1436
display "ng_over_el_GA_1999 = " %20.6f f1437
* f1438 = ng_HI_1999; expected 9900000.0
quietly summarize value if role == "ng_HI_1999"
assert r(N) == 1
scalar f1438 = r(mean)
display "ng_HI_1999 = " %20.6f f1438
* f1439 = el_HI_1999; expected 384400000.0
quietly summarize value if role == "el_HI_1999"
assert r(N) == 1
scalar f1439 = r(mean)
display "el_HI_1999 = " %20.6f f1439
* f1440 = ng_over_el_HI_1999; expected 0.025754422476586887
scalar f1440 = f1438/f1439
display "ng_over_el_HI_1999 = " %20.6f f1440
* f1441 = ng_IA_1999; expected 435700000.0
quietly summarize value if role == "ng_IA_1999"
assert r(N) == 1
scalar f1441 = r(mean)
display "ng_IA_1999 = " %20.6f f1441
* f1442 = el_IA_1999; expected 991100000.0
quietly summarize value if role == "el_IA_1999"
assert r(N) == 1
scalar f1442 = r(mean)
display "el_IA_1999 = " %20.6f f1442
* f1443 = ng_over_el_IA_1999; expected 0.43961255171022096
scalar f1443 = f1441/f1442
display "ng_over_el_IA_1999 = " %20.6f f1443
* f1444 = ng_ID_1999; expected 97100000.0
quietly summarize value if role == "ng_ID_1999"
assert r(N) == 1
scalar f1444 = r(mean)
display "ng_ID_1999 = " %20.6f f1444
* f1445 = el_ID_1999; expected 358100000.0
quietly summarize value if role == "el_ID_1999"
assert r(N) == 1
scalar f1445 = r(mean)
display "el_ID_1999 = " %20.6f f1445
* f1446 = ng_over_el_ID_1999; expected 0.2711533091315275
scalar f1446 = f1444/f1445
display "ng_over_el_ID_1999 = " %20.6f f1446
* f1447 = ng_IL_1999; expected 2448700000.0
quietly summarize value if role == "ng_IL_1999"
assert r(N) == 1
scalar f1447 = r(mean)
display "ng_IL_1999 = " %20.6f f1447
* f1448 = el_IL_1999; expected 3500900000.0
quietly summarize value if role == "el_IL_1999"
assert r(N) == 1
scalar f1448 = r(mean)
display "el_IL_1999 = " %20.6f f1448
* f1449 = ng_over_el_IL_1999; expected 0.6994487131880374
scalar f1449 = f1447/f1448
display "ng_over_el_IL_1999 = " %20.6f f1449
* f1450 = ng_IN_1999; expected 913700000.0
quietly summarize value if role == "ng_IN_1999"
assert r(N) == 1
scalar f1450 = r(mean)
display "ng_IN_1999 = " %20.6f f1450
* f1451 = el_IN_1999; expected 2005300000.0
quietly summarize value if role == "el_IN_1999"
assert r(N) == 1
scalar f1451 = r(mean)
display "el_IN_1999 = " %20.6f f1451
* f1452 = ng_over_el_IN_1999; expected 0.4556425472497881
scalar f1452 = f1450/f1451
display "ng_over_el_IN_1999 = " %20.6f f1452
* f1453 = ng_KS_1999; expected 407500000.0
quietly summarize value if role == "ng_KS_1999"
assert r(N) == 1
scalar f1453 = r(mean)
display "ng_KS_1999 = " %20.6f f1453
* f1454 = el_KS_1999; expected 867400000.0
quietly summarize value if role == "el_KS_1999"
assert r(N) == 1
scalar f1454 = r(mean)
display "el_KS_1999 = " %20.6f f1454
* f1455 = ng_over_el_KS_1999; expected 0.4697947890246714
scalar f1455 = f1453/f1454
display "ng_over_el_KS_1999 = " %20.6f f1455
* f1456 = ng_KY_1999; expected 338700000.0
quietly summarize value if role == "ng_KY_1999"
assert r(N) == 1
scalar f1456 = r(mean)
display "ng_KY_1999 = " %20.6f f1456
* f1457 = el_KY_1999; expected 1257400000.0
quietly summarize value if role == "el_KY_1999"
assert r(N) == 1
scalar f1457 = r(mean)
display "el_KY_1999 = " %20.6f f1457
* f1458 = ng_over_el_KY_1999; expected 0.2693653570860506
scalar f1458 = f1456/f1457
display "ng_over_el_KY_1999 = " %20.6f f1458
* f1459 = ng_LA_1999; expected 308100000.0
quietly summarize value if role == "ng_LA_1999"
assert r(N) == 1
scalar f1459 = r(mean)
display "ng_LA_1999 = " %20.6f f1459
* f1460 = el_LA_1999; expected 1881800000.0
quietly summarize value if role == "el_LA_1999"
assert r(N) == 1
scalar f1460 = r(mean)
display "el_LA_1999 = " %20.6f f1460
* f1461 = ng_over_el_LA_1999; expected 0.16372621957700073
scalar f1461 = f1459/f1460
display "ng_over_el_LA_1999 = " %20.6f f1461
* f1462 = ng_MA_1999; expected 977800000.0
quietly summarize value if role == "ng_MA_1999"
assert r(N) == 1
scalar f1462 = r(mean)
display "ng_MA_1999 = " %20.6f f1462
* f1463 = el_MA_1999; expected 1754800000.0
quietly summarize value if role == "el_MA_1999"
assert r(N) == 1
scalar f1463 = r(mean)
display "el_MA_1999 = " %20.6f f1463
* f1464 = ng_over_el_MA_1999; expected 0.5572144973786186
scalar f1464 = f1462/f1463
display "ng_over_el_MA_1999 = " %20.6f f1464
* f1465 = ng_MD_1999; expected 629500000.0
quietly summarize value if role == "ng_MD_1999"
assert r(N) == 1
scalar f1465 = r(mean)
display "ng_MD_1999 = " %20.6f f1465
* f1466 = el_MD_1999; expected 1959300000.0
quietly summarize value if role == "el_MD_1999"
assert r(N) == 1
scalar f1466 = r(mean)
display "el_MD_1999 = " %20.6f f1466
* f1467 = ng_over_el_MD_1999; expected 0.32128821517889045
scalar f1467 = f1465/f1466
display "ng_over_el_MD_1999 = " %20.6f f1467
* f1468 = ng_ME_1999; expected 7200000.0
quietly summarize value if role == "ng_ME_1999"
assert r(N) == 1
scalar f1468 = r(mean)
display "ng_ME_1999 = " %20.6f f1468
* f1469 = el_ME_1999; expected 484200000.0
quietly summarize value if role == "el_ME_1999"
assert r(N) == 1
scalar f1469 = r(mean)
display "el_ME_1999 = " %20.6f f1469
* f1470 = ng_over_el_ME_1999; expected 0.01486988847583643
scalar f1470 = f1468/f1469
display "ng_over_el_ME_1999 = " %20.6f f1470
* f1471 = ng_MI_1999; expected 1799300000.0
quietly summarize value if role == "ng_MI_1999"
assert r(N) == 1
scalar f1471 = r(mean)
display "ng_MI_1999 = " %20.6f f1471
* f1472 = el_MI_1999; expected 2676400000.0
quietly summarize value if role == "el_MI_1999"
assert r(N) == 1
scalar f1472 = r(mean)
display "el_MI_1999 = " %20.6f f1472
* f1473 = ng_over_el_MI_1999; expected 0.6722836646241219
scalar f1473 = f1471/f1472
display "ng_over_el_MI_1999 = " %20.6f f1473
* f1474 = ng_MN_1999; expected 661300000.0
quietly summarize value if role == "ng_MN_1999"
assert r(N) == 1
scalar f1474 = r(mean)
display "ng_MN_1999 = " %20.6f f1474
* f1475 = el_MN_1999; expected 1334300000.0
quietly summarize value if role == "el_MN_1999"
assert r(N) == 1
scalar f1475 = r(mean)
display "el_MN_1999 = " %20.6f f1475
* f1476 = ng_over_el_MN_1999; expected 0.4956156786329911
scalar f1476 = f1474/f1475
display "ng_over_el_MN_1999 = " %20.6f f1476
* f1477 = ng_MO_1999; expected 712600000.0
quietly summarize value if role == "ng_MO_1999"
assert r(N) == 1
scalar f1477 = r(mean)
display "ng_MO_1999 = " %20.6f f1477
* f1478 = el_MO_1999; expected 1976500000.0
quietly summarize value if role == "el_MO_1999"
assert r(N) == 1
scalar f1478 = r(mean)
display "el_MO_1999 = " %20.6f f1478
* f1479 = ng_over_el_MO_1999; expected 0.3605363015431318
scalar f1479 = f1477/f1478
display "ng_over_el_MO_1999 = " %20.6f f1479
* f1480 = ng_MS_1999; expected 147100000.0
quietly summarize value if role == "ng_MS_1999"
assert r(N) == 1
scalar f1480 = r(mean)
display "ng_MS_1999 = " %20.6f f1480
* f1481 = el_MS_1999; expected 1102000000.0
quietly summarize value if role == "el_MS_1999"
assert r(N) == 1
scalar f1481 = r(mean)
display "el_MS_1999 = " %20.6f f1481
* f1482 = ng_over_el_MS_1999; expected 0.13348457350272233
scalar f1482 = f1480/f1481
display "ng_over_el_MS_1999 = " %20.6f f1482
* f1483 = ng_MT_1999; expected 101500000.0
quietly summarize value if role == "ng_MT_1999"
assert r(N) == 1
scalar f1483 = r(mean)
display "ng_MT_1999 = " %20.6f f1483
* f1484 = el_MT_1999; expected 248600000.0
quietly summarize value if role == "el_MT_1999"
assert r(N) == 1
scalar f1484 = r(mean)
display "el_MT_1999 = " %20.6f f1484
* f1485 = ng_over_el_MT_1999; expected 0.4082864038616251
scalar f1485 = f1483/f1484
display "ng_over_el_MT_1999 = " %20.6f f1485
* f1486 = ng_NC_1999; expected 440300000.0
quietly summarize value if role == "ng_NC_1999"
assert r(N) == 1
scalar f1486 = r(mean)
display "ng_NC_1999 = " %20.6f f1486
* f1487 = el_NC_1999; expected 3486200000.0
quietly summarize value if role == "el_NC_1999"
assert r(N) == 1
scalar f1487 = r(mean)
display "el_NC_1999 = " %20.6f f1487
* f1488 = ng_over_el_NC_1999; expected 0.12629797487235386
scalar f1488 = f1486/f1487
display "ng_over_el_NC_1999 = " %20.6f f1488
* f1489 = ng_ND_1999; expected 56200000.0
quietly summarize value if role == "ng_ND_1999"
assert r(N) == 1
scalar f1489 = r(mean)
display "ng_ND_1999 = " %20.6f f1489
* f1490 = el_ND_1999; expected 214800000.0
quietly summarize value if role == "el_ND_1999"
assert r(N) == 1
scalar f1490 = r(mean)
display "el_ND_1999 = " %20.6f f1490
* f1491 = ng_over_el_ND_1999; expected 0.2616387337057728
scalar f1491 = f1489/f1490
display "ng_over_el_ND_1999 = " %20.6f f1491
* f1492 = ng_NE_1999; expected 205400000.0
quietly summarize value if role == "ng_NE_1999"
assert r(N) == 1
scalar f1492 = r(mean)
display "ng_NE_1999 = " %20.6f f1492
* f1493 = el_NE_1999; expected 517100000.0
quietly summarize value if role == "el_NE_1999"
assert r(N) == 1
scalar f1493 = r(mean)
display "el_NE_1999 = " %20.6f f1493
* f1494 = ng_over_el_NE_1999; expected 0.3972152388319474
scalar f1494 = f1492/f1493
display "ng_over_el_NE_1999 = " %20.6f f1494
* f1495 = ng_NH_1999; expected 50700000.0
quietly summarize value if role == "ng_NH_1999"
assert r(N) == 1
scalar f1495 = r(mean)
display "ng_NH_1999 = " %20.6f f1495
* f1496 = el_NH_1999; expected 500000000.0
quietly summarize value if role == "el_NH_1999"
assert r(N) == 1
scalar f1496 = r(mean)
display "el_NH_1999 = " %20.6f f1496
* f1497 = ng_over_el_NH_1999; expected 0.1014
scalar f1497 = f1495/f1496
display "ng_over_el_NH_1999 = " %20.6f f1497
* f1498 = ng_NJ_1999; expected 1562100000.0
quietly summarize value if role == "ng_NJ_1999"
assert r(N) == 1
scalar f1498 = r(mean)
display "ng_NJ_1999 = " %20.6f f1498
* f1499 = el_NJ_1999; expected 2797700000.0
quietly summarize value if role == "el_NJ_1999"
assert r(N) == 1
scalar f1499 = r(mean)
display "el_NJ_1999 = " %20.6f f1499
* f1500 = ng_over_el_NJ_1999; expected 0.5583515030203381
scalar f1500 = f1498/f1499
display "ng_over_el_NJ_1999 = " %20.6f f1500
* f1501 = ng_NM_1999; expected 178800000.0
quietly summarize value if role == "ng_NM_1999"
assert r(N) == 1
scalar f1501 = r(mean)
display "ng_NM_1999 = " %20.6f f1501
* f1502 = el_NM_1999; expected 400900000.0
quietly summarize value if role == "el_NM_1999"
assert r(N) == 1
scalar f1502 = r(mean)
display "el_NM_1999 = " %20.6f f1502
* f1503 = ng_over_el_NM_1999; expected 0.44599650785732103
scalar f1503 = f1501/f1502
display "ng_over_el_NM_1999 = " %20.6f f1503
* f1504 = ng_NV_1999; expected 205400000.0
quietly summarize value if role == "ng_NV_1999"
assert r(N) == 1
scalar f1504 = r(mean)
display "ng_NV_1999 = " %20.6f f1504
* f1505 = el_NV_1999; expected 597700000.0
quietly summarize value if role == "el_NV_1999"
assert r(N) == 1
scalar f1505 = r(mean)
display "el_NV_1999 = " %20.6f f1505
* f1506 = ng_over_el_NV_1999; expected 0.3436506608666555
scalar f1506 = f1504/f1505
display "ng_over_el_NV_1999 = " %20.6f f1506
* f1507 = ng_NY_1999; expected 3380900000.0
quietly summarize value if role == "ng_NY_1999"
assert r(N) == 1
scalar f1507 = r(mean)
display "ng_NY_1999 = " %20.6f f1507
* f1508 = el_NY_1999; expected 5696200000.0
quietly summarize value if role == "el_NY_1999"
assert r(N) == 1
scalar f1508 = r(mean)
display "el_NY_1999 = " %20.6f f1508
* f1509 = ng_over_el_NY_1999; expected 0.593536041571574
scalar f1509 = f1507/f1508
display "ng_over_el_NY_1999 = " %20.6f f1509
* f1510 = ng_OH_1999; expected 1985700000.0
quietly summarize value if role == "ng_OH_1999"
assert r(N) == 1
scalar f1510 = r(mean)
display "ng_OH_1999 = " %20.6f f1510
* f1511 = el_OH_1999; expected 4045700000.0
quietly summarize value if role == "el_OH_1999"
assert r(N) == 1
scalar f1511 = r(mean)
display "el_OH_1999 = " %20.6f f1511
* f1512 = ng_over_el_OH_1999; expected 0.49081741107842897
scalar f1512 = f1510/f1511
display "ng_over_el_OH_1999 = " %20.6f f1512
* f1513 = ng_OK_1999; expected 367800000.0
quietly summarize value if role == "ng_OK_1999"
assert r(N) == 1
scalar f1513 = r(mean)
display "ng_OK_1999 = " %20.6f f1513
* f1514 = el_OK_1999; expected 1208100000.0
quietly summarize value if role == "el_OK_1999"
assert r(N) == 1
scalar f1514 = r(mean)
display "el_OK_1999 = " %20.6f f1514
* f1515 = ng_over_el_OK_1999; expected 0.30444499627514277
scalar f1515 = f1513/f1514
display "ng_over_el_OK_1999 = " %20.6f f1515
* f1516 = ng_OR_1999; expected 275000000.0
quietly summarize value if role == "ng_OR_1999"
assert r(N) == 1
scalar f1516 = r(mean)
display "ng_OR_1999 = " %20.6f f1516
* f1517 = el_OR_1999; expected 1038100000.0
quietly summarize value if role == "el_OR_1999"
assert r(N) == 1
scalar f1517 = r(mean)
display "el_OR_1999 = " %20.6f f1517
* f1518 = ng_over_el_OR_1999; expected 0.26490704171081786
scalar f1518 = f1516/f1517
display "ng_over_el_OR_1999 = " %20.6f f1518
* f1519 = ng_PA_1999; expected 2004200000.0
quietly summarize value if role == "ng_PA_1999"
assert r(N) == 1
scalar f1519 = r(mean)
display "ng_PA_1999 = " %20.6f f1519
* f1520 = el_PA_1999; expected 4025100000.0
quietly summarize value if role == "el_PA_1999"
assert r(N) == 1
scalar f1520 = r(mean)
display "el_PA_1999 = " %20.6f f1520
* f1521 = ng_over_el_PA_1999; expected 0.4979255173784502
scalar f1521 = f1519/f1520
display "ng_over_el_PA_1999 = " %20.6f f1521
* f1522 = ng_RI_1999; expected 158200000.0
quietly summarize value if role == "ng_RI_1999"
assert r(N) == 1
scalar f1522 = r(mean)
display "ng_RI_1999 = " %20.6f f1522
* f1523 = el_RI_1999; expected 270000000.0
quietly summarize value if role == "el_RI_1999"
assert r(N) == 1
scalar f1523 = r(mean)
display "el_RI_1999 = " %20.6f f1523
* f1524 = ng_over_el_RI_1999; expected 0.585925925925926
scalar f1524 = f1522/f1523
display "ng_over_el_RI_1999 = " %20.6f f1524
* f1525 = ng_SC_1999; expected 217200000.0
quietly summarize value if role == "ng_SC_1999"
assert r(N) == 1
scalar f1525 = r(mean)
display "ng_SC_1999 = " %20.6f f1525
* f1526 = el_SC_1999; expected 1790300000.0
quietly summarize value if role == "el_SC_1999"
assert r(N) == 1
scalar f1526 = r(mean)
display "el_SC_1999 = " %20.6f f1526
* f1527 = ng_over_el_SC_1999; expected 0.12132044908674523
scalar f1527 = f1525/f1526
display "ng_over_el_SC_1999 = " %20.6f f1527
* f1528 = ng_SD_1999; expected 68600000.0
quietly summarize value if role == "ng_SD_1999"
assert r(N) == 1
scalar f1528 = r(mean)
display "ng_SD_1999 = " %20.6f f1528
* f1529 = el_SD_1999; expected 245000000.0
quietly summarize value if role == "el_SD_1999"
assert r(N) == 1
scalar f1529 = r(mean)
display "el_SD_1999 = " %20.6f f1529
* f1530 = ng_over_el_SD_1999; expected 0.28
scalar f1530 = f1528/f1529
display "ng_over_el_SD_1999 = " %20.6f f1530
* f1531 = ng_TN_1999; expected 395500000.0
quietly summarize value if role == "ng_TN_1999"
assert r(N) == 1
scalar f1531 = r(mean)
display "ng_TN_1999 = " %20.6f f1531
* f1532 = el_TN_1999; expected 2246600000.0
quietly summarize value if role == "el_TN_1999"
assert r(N) == 1
scalar f1532 = r(mean)
display "el_TN_1999 = " %20.6f f1532
* f1533 = ng_over_el_TN_1999; expected 0.17604379951927357
scalar f1533 = f1531/f1532
display "ng_over_el_TN_1999 = " %20.6f f1533
* f1534 = ng_TX_1999; expected 1071300000.0
quietly summarize value if role == "ng_TX_1999"
assert r(N) == 1
scalar f1534 = r(mean)
display "ng_TX_1999 = " %20.6f f1534
* f1535 = el_TX_1999; expected 8201200000.000001
quietly summarize value if role == "el_TX_1999"
assert r(N) == 1
scalar f1535 = r(mean)
display "el_TX_1999 = " %20.6f f1535
* f1536 = ng_over_el_TX_1999; expected 0.13062722528410475
scalar f1536 = f1534/f1535
display "ng_over_el_TX_1999 = " %20.6f f1536
* f1537 = ng_UT_1999; expected 297900000.0
quietly summarize value if role == "ng_UT_1999"
assert r(N) == 1
scalar f1537 = r(mean)
display "ng_UT_1999 = " %20.6f f1537
* f1538 = el_UT_1999; expected 391200000.0
quietly summarize value if role == "el_UT_1999"
assert r(N) == 1
scalar f1538 = r(mean)
display "el_UT_1999 = " %20.6f f1538
* f1539 = ng_over_el_UT_1999; expected 0.7615030674846626
scalar f1539 = f1537/f1538
display "ng_over_el_UT_1999 = " %20.6f f1539
* f1540 = ng_VA_1999; expected 595700000.0
quietly summarize value if role == "ng_VA_1999"
assert r(N) == 1
scalar f1540 = r(mean)
display "ng_VA_1999 = " %20.6f f1540
* f1541 = el_VA_1999; expected 2677400000.0
quietly summarize value if role == "el_VA_1999"
assert r(N) == 1
scalar f1541 = r(mean)
display "el_VA_1999 = " %20.6f f1541
* f1542 = ng_over_el_VA_1999; expected 0.2224919698214686
scalar f1542 = f1540/f1541
display "ng_over_el_VA_1999 = " %20.6f f1542
* f1543 = ng_VT_1999; expected 18400000.0
quietly summarize value if role == "ng_VT_1999"
assert r(N) == 1
scalar f1543 = r(mean)
display "ng_VT_1999 = " %20.6f f1543
* f1544 = el_VT_1999; expected 243200000.0
quietly summarize value if role == "el_VT_1999"
assert r(N) == 1
scalar f1544 = r(mean)
display "el_VT_1999 = " %20.6f f1544
* f1545 = ng_over_el_VT_1999; expected 0.0756578947368421
scalar f1545 = f1543/f1544
display "ng_over_el_VT_1999 = " %20.6f f1545
* f1546 = ng_WA_1999; expected 421600000.0
quietly summarize value if role == "ng_WA_1999"
assert r(N) == 1
scalar f1546 = r(mean)
display "ng_WA_1999 = " %20.6f f1546
* f1547 = el_WA_1999; expected 1673400000.0
quietly summarize value if role == "el_WA_1999"
assert r(N) == 1
scalar f1547 = r(mean)
display "el_WA_1999 = " %20.6f f1547
* f1548 = ng_over_el_WA_1999; expected 0.2519421536990558
scalar f1548 = f1546/f1547
display "ng_over_el_WA_1999 = " %20.6f f1548
* f1549 = ng_WI_1999; expected 787300000.0
quietly summarize value if role == "ng_WI_1999"
assert r(N) == 1
scalar f1549 = r(mean)
display "ng_WI_1999 = " %20.6f f1549
* f1550 = el_WI_1999; expected 1425700000.0
quietly summarize value if role == "el_WI_1999"
assert r(N) == 1
scalar f1550 = r(mean)
display "el_WI_1999 = " %20.6f f1550
* f1551 = ng_over_el_WI_1999; expected 0.5522199621238689
scalar f1551 = f1549/f1550
display "ng_over_el_WI_1999 = " %20.6f f1551
* f1552 = ng_WV_1999; expected 233000000.0
quietly summarize value if role == "ng_WV_1999"
assert r(N) == 1
scalar f1552 = r(mean)
display "ng_WV_1999 = " %20.6f f1552
* f1553 = el_WV_1999; expected 593000000.0
quietly summarize value if role == "el_WV_1999"
assert r(N) == 1
scalar f1553 = r(mean)
display "el_WV_1999 = " %20.6f f1553
* f1554 = ng_over_el_WV_1999; expected 0.39291736930860033
scalar f1554 = f1552/f1553
display "ng_over_el_WV_1999 = " %20.6f f1554
* f1555 = ng_WY_1999; expected 61900000.0
quietly summarize value if role == "ng_WY_1999"
assert r(N) == 1
scalar f1555 = r(mean)
display "ng_WY_1999 = " %20.6f f1555
* f1556 = el_WY_1999; expected 128300000.0
quietly summarize value if role == "el_WY_1999"
assert r(N) == 1
scalar f1556 = r(mean)
display "el_WY_1999 = " %20.6f f1556
* f1557 = ng_over_el_WY_1999; expected 0.48246297739672644
scalar f1557 = f1555/f1556
display "ng_over_el_WY_1999 = " %20.6f f1557
* f1558 = ng_US_1999; expected 31577200000.0
quietly summarize value if role == "ng_US_1999"
assert r(N) == 1
scalar f1558 = r(mean)
display "ng_US_1999 = " %20.6f f1558
* f1559 = el_US_1999; expected 93482400000.0
quietly summarize value if role == "el_US_1999"
assert r(N) == 1
scalar f1559 = r(mean)
display "el_US_1999 = " %20.6f f1559
* f1560 = ng_over_el_US_1999; expected 0.33778764772834247
scalar f1560 = f1558/f1559
display "ng_over_el_US_1999 = " %20.6f f1560
* f1561 = ng_AK_2000; expected 57200000.0
quietly summarize value if role == "ng_AK_2000"
assert r(N) == 1
scalar f1561 = r(mean)
display "ng_AK_2000 = " %20.6f f1561
* f1562 = el_AK_2000; expected 212500000.0
quietly summarize value if role == "el_AK_2000"
assert r(N) == 1
scalar f1562 = r(mean)
display "el_AK_2000 = " %20.6f f1562
* f1563 = ng_over_el_AK_2000; expected 0.2691764705882353
scalar f1563 = f1561/f1562
display "ng_over_el_AK_2000 = " %20.6f f1563
* f1564 = ng_AL_2000; expected 436000000.0
quietly summarize value if role == "ng_AL_2000"
assert r(N) == 1
scalar f1564 = r(mean)
display "ng_AL_2000 = " %20.6f f1564
* f1565 = el_AL_2000; expected 2027800000.0
quietly summarize value if role == "el_AL_2000"
assert r(N) == 1
scalar f1565 = r(mean)
display "el_AL_2000 = " %20.6f f1565
* f1566 = ng_over_el_AL_2000; expected 0.2150113423414538
scalar f1566 = f1564/f1565
display "ng_over_el_AL_2000 = " %20.6f f1566
* f1567 = ng_AR_2000; expected 314700000.0
quietly summarize value if role == "ng_AR_2000"
assert r(N) == 1
scalar f1567 = r(mean)
display "ng_AR_2000 = " %20.6f f1567
* f1568 = el_AR_2000; expected 1108500000.0
quietly summarize value if role == "el_AR_2000"
assert r(N) == 1
scalar f1568 = r(mean)
display "el_AR_2000 = " %20.6f f1568
* f1569 = ng_over_el_AR_2000; expected 0.2838971583220568
scalar f1569 = f1567/f1568
display "ng_over_el_AR_2000 = " %20.6f f1569
* f1570 = ng_AZ_2000; expected 327600000.0
quietly summarize value if role == "ng_AZ_2000"
assert r(N) == 1
scalar f1570 = r(mean)
display "ng_AZ_2000 = " %20.6f f1570
* f1571 = el_AZ_2000; expected 2096100000.0
quietly summarize value if role == "el_AZ_2000"
assert r(N) == 1
scalar f1571 = r(mean)
display "el_AZ_2000 = " %20.6f f1571
* f1572 = ng_over_el_AZ_2000; expected 0.1562902533276084
scalar f1572 = f1570/f1571
display "ng_over_el_AZ_2000 = " %20.6f f1572
* f1573 = ng_CA_2000; expected 4242400000.0
quietly summarize value if role == "ng_CA_2000"
assert r(N) == 1
scalar f1573 = r(mean)
display "ng_CA_2000 = " %20.6f f1573
* f1574 = el_CA_2000; expected 8629000000.0
quietly summarize value if role == "el_CA_2000"
assert r(N) == 1
scalar f1574 = r(mean)
display "el_CA_2000 = " %20.6f f1574
* f1575 = ng_over_el_CA_2000; expected 0.49164445474562524
scalar f1575 = f1573/f1574
display "ng_over_el_CA_2000 = " %20.6f f1575
* f1576 = ng_CO_2000; expected 714500000.0
quietly summarize value if role == "ng_CO_2000"
assert r(N) == 1
scalar f1576 = r(mean)
display "ng_CO_2000 = " %20.6f f1576
* f1577 = el_CO_2000; expected 1024800000.0
quietly summarize value if role == "el_CO_2000"
assert r(N) == 1
scalar f1577 = r(mean)
display "el_CO_2000 = " %20.6f f1577
* f1578 = ng_over_el_CO_2000; expected 0.6972092115534738
scalar f1578 = f1576/f1577
display "ng_over_el_CO_2000 = " %20.6f f1578
* f1579 = ng_CT_2000; expected 474700000.0
quietly summarize value if role == "ng_CT_2000"
assert r(N) == 1
scalar f1579 = r(mean)
display "ng_CT_2000 = " %20.6f f1579
* f1580 = el_CT_2000; expected 1264500000.0
quietly summarize value if role == "el_CT_2000"
assert r(N) == 1
scalar f1580 = r(mean)
display "el_CT_2000 = " %20.6f f1580
* f1581 = ng_over_el_CT_2000; expected 0.37540529853697113
scalar f1581 = f1579/f1580
display "ng_over_el_CT_2000 = " %20.6f f1581
* f1582 = ng_DC_2000; expected 166900000.0
quietly summarize value if role == "ng_DC_2000"
assert r(N) == 1
scalar f1582 = r(mean)
display "ng_DC_2000 = " %20.6f f1582
* f1583 = el_DC_2000; expected 130400000.0
quietly summarize value if role == "el_DC_2000"
assert r(N) == 1
scalar f1583 = r(mean)
display "el_DC_2000 = " %20.6f f1583
* f1584 = ng_over_el_DC_2000; expected 1.2799079754601228
scalar f1584 = f1582/f1583
display "ng_over_el_DC_2000 = " %20.6f f1584
* f1585 = ng_DE_2000; expected 78900000.0
quietly summarize value if role == "ng_DE_2000"
assert r(N) == 1
scalar f1585 = r(mean)
display "ng_DE_2000 = " %20.6f f1585
* f1586 = el_DE_2000; expected 305300000.0
quietly summarize value if role == "el_DE_2000"
assert r(N) == 1
scalar f1586 = r(mean)
display "el_DE_2000 = " %20.6f f1586
* f1587 = ng_over_el_DE_2000; expected 0.2584343268915821
scalar f1587 = f1585/f1586
display "ng_over_el_DE_2000 = " %20.6f f1587
* f1588 = ng_FL_2000; expected 195700000.0
quietly summarize value if role == "ng_FL_2000"
assert r(N) == 1
scalar f1588 = r(mean)
display "ng_FL_2000 = " %20.6f f1588
* f1589 = el_FL_2000; expected 7696300000.0
quietly summarize value if role == "el_FL_2000"
assert r(N) == 1
scalar f1589 = r(mean)
display "el_FL_2000 = " %20.6f f1589
* f1590 = ng_over_el_FL_2000; expected 0.025427802970258435
scalar f1590 = f1588/f1589
display "ng_over_el_FL_2000 = " %20.6f f1590
* f1591 = ng_GA_2000; expected 1180200000.0
quietly summarize value if role == "ng_GA_2000"
assert r(N) == 1
scalar f1591 = r(mean)
display "ng_GA_2000 = " %20.6f f1591
* f1592 = el_GA_2000; expected 3386300000.0
quietly summarize value if role == "el_GA_2000"
assert r(N) == 1
scalar f1592 = r(mean)
display "el_GA_2000 = " %20.6f f1592
* f1593 = ng_over_el_GA_2000; expected 0.3485219856480524
scalar f1593 = f1591/f1592
display "ng_over_el_GA_2000 = " %20.6f f1593
* f1594 = ng_HI_2000; expected 11700000.0
quietly summarize value if role == "ng_HI_2000"
assert r(N) == 1
scalar f1594 = r(mean)
display "ng_HI_2000 = " %20.6f f1594
* f1595 = el_HI_2000; expected 453600000.0
quietly summarize value if role == "el_HI_2000"
assert r(N) == 1
scalar f1595 = r(mean)
display "el_HI_2000 = " %20.6f f1595
* f1596 = ng_over_el_HI_2000; expected 0.025793650793650792
scalar f1596 = f1594/f1595
display "ng_over_el_HI_2000 = " %20.6f f1596
* f1597 = ng_IA_2000; expected 576800000.0
quietly summarize value if role == "ng_IA_2000"
assert r(N) == 1
scalar f1597 = r(mean)
display "ng_IA_2000 = " %20.6f f1597
* f1598 = el_IA_2000; expected 1007300000.0
quietly summarize value if role == "el_IA_2000"
assert r(N) == 1
scalar f1598 = r(mean)
display "el_IA_2000 = " %20.6f f1598
* f1599 = ng_over_el_IA_2000; expected 0.5726198749131342
scalar f1599 = f1597/f1598
display "ng_over_el_IA_2000 = " %20.6f f1599
* f1600 = ng_ID_2000; expected 120100000.0
quietly summarize value if role == "ng_ID_2000"
assert r(N) == 1
scalar f1600 = r(mean)
display "ng_ID_2000 = " %20.6f f1600
* f1601 = el_ID_2000; expected 377500000.0
quietly summarize value if role == "el_ID_2000"
assert r(N) == 1
scalar f1601 = r(mean)
display "el_ID_2000 = " %20.6f f1601
* f1602 = ng_over_el_ID_2000; expected 0.3181456953642384
scalar f1602 = f1600/f1601
display "ng_over_el_ID_2000 = " %20.6f f1602
* f1603 = ng_IL_2000; expected 3423500000.0
quietly summarize value if role == "ng_IL_2000"
assert r(N) == 1
scalar f1603 = r(mean)
display "ng_IL_2000 = " %20.6f f1603
* f1604 = el_IL_2000; expected 3546300000.0
quietly summarize value if role == "el_IL_2000"
assert r(N) == 1
scalar f1604 = r(mean)
display "el_IL_2000 = " %20.6f f1604
* f1605 = ng_over_el_IL_2000; expected 0.9653723599244283
scalar f1605 = f1603/f1604
display "ng_over_el_IL_2000 = " %20.6f f1605
* f1606 = ng_IN_2000; expected 1035000000.0
quietly summarize value if role == "ng_IN_2000"
assert r(N) == 1
scalar f1606 = r(mean)
display "ng_IN_2000 = " %20.6f f1606
* f1607 = el_IN_2000; expected 1966800000.0
quietly summarize value if role == "el_IN_2000"
assert r(N) == 1
scalar f1607 = r(mean)
display "el_IN_2000 = " %20.6f f1607
* f1608 = ng_over_el_IN_2000; expected 0.5262355094569859
scalar f1608 = f1606/f1607
display "ng_over_el_IN_2000 = " %20.6f f1608
* f1609 = ng_KS_2000; expected 539400000.0
quietly summarize value if role == "ng_KS_2000"
assert r(N) == 1
scalar f1609 = r(mean)
display "ng_KS_2000 = " %20.6f f1609
* f1610 = el_KS_2000; expected 958800000.0
quietly summarize value if role == "el_KS_2000"
assert r(N) == 1
scalar f1610 = r(mean)
display "el_KS_2000 = " %20.6f f1610
* f1611 = ng_over_el_KS_2000; expected 0.5625782227784731
scalar f1611 = f1609/f1610
display "ng_over_el_KS_2000 = " %20.6f f1611
* f1612 = ng_KY_2000; expected 479100000.0
quietly summarize value if role == "ng_KY_2000"
assert r(N) == 1
scalar f1612 = r(mean)
display "ng_KY_2000 = " %20.6f f1612
* f1613 = el_KY_2000; expected 1278700000.0
quietly summarize value if role == "el_KY_2000"
assert r(N) == 1
scalar f1613 = r(mean)
display "el_KY_2000 = " %20.6f f1613
* f1614 = ng_over_el_KY_2000; expected 0.3746774067412216
scalar f1614 = f1612/f1613
display "ng_over_el_KY_2000 = " %20.6f f1614
* f1615 = ng_LA_2000; expected 414900000.0
quietly summarize value if role == "ng_LA_2000"
assert r(N) == 1
scalar f1615 = r(mean)
display "ng_LA_2000 = " %20.6f f1615
* f1616 = el_LA_2000; expected 2127100000.0
quietly summarize value if role == "el_LA_2000"
assert r(N) == 1
scalar f1616 = r(mean)
display "el_LA_2000 = " %20.6f f1616
* f1617 = ng_over_el_LA_2000; expected 0.19505429928071083
scalar f1617 = f1615/f1616
display "ng_over_el_LA_2000 = " %20.6f f1617
* f1618 = ng_MA_2000; expected 1130500000.0
quietly summarize value if role == "ng_MA_2000"
assert r(N) == 1
scalar f1618 = r(mean)
display "ng_MA_2000 = " %20.6f f1618
* f1619 = el_MA_2000; expected 1850000000.0
quietly summarize value if role == "el_MA_2000"
assert r(N) == 1
scalar f1619 = r(mean)
display "el_MA_2000 = " %20.6f f1619
* f1620 = ng_over_el_MA_2000; expected 0.6110810810810811
scalar f1620 = f1618/f1619
display "ng_over_el_MA_2000 = " %20.6f f1620
* f1621 = ng_MD_2000; expected 822300000.0
quietly summarize value if role == "ng_MD_2000"
assert r(N) == 1
scalar f1621 = r(mean)
display "ng_MD_2000 = " %20.6f f1621
* f1622 = el_MD_2000; expected 1905000000.0
quietly summarize value if role == "el_MD_2000"
assert r(N) == 1
scalar f1622 = r(mean)
display "el_MD_2000 = " %20.6f f1622
* f1623 = ng_over_el_MD_2000; expected 0.4316535433070866
scalar f1623 = f1621/f1622
display "ng_over_el_MD_2000 = " %20.6f f1623
* f1624 = ng_ME_2000; expected 10100000.0
quietly summarize value if role == "ng_ME_2000"
assert r(N) == 1
scalar f1624 = r(mean)
display "ng_ME_2000 = " %20.6f f1624
* f1625 = el_ME_2000; expected 466600000.0
quietly summarize value if role == "el_ME_2000"
assert r(N) == 1
scalar f1625 = r(mean)
display "el_ME_2000 = " %20.6f f1625
* f1626 = ng_over_el_ME_2000; expected 0.021645949421345907
scalar f1626 = f1624/f1625
display "ng_over_el_ME_2000 = " %20.6f f1626
* f1627 = ng_MI_2000; expected 1879100000.0
quietly summarize value if role == "ng_MI_2000"
assert r(N) == 1
scalar f1627 = r(mean)
display "ng_MI_2000 = " %20.6f f1627
* f1628 = el_MI_2000; expected 2617700000.0
quietly summarize value if role == "el_MI_2000"
assert r(N) == 1
scalar f1628 = r(mean)
display "el_MI_2000 = " %20.6f f1628
* f1629 = ng_over_el_MI_2000; expected 0.7178439087748787
scalar f1629 = f1627/f1628
display "ng_over_el_MI_2000 = " %20.6f f1629
* f1630 = ng_MN_2000; expected 925500000.0
quietly summarize value if role == "ng_MN_2000"
assert r(N) == 1
scalar f1630 = r(mean)
display "ng_MN_2000 = " %20.6f f1630
* f1631 = el_MN_2000; expected 1400100000.0
quietly summarize value if role == "el_MN_2000"
assert r(N) == 1
scalar f1631 = r(mean)
display "el_MN_2000 = " %20.6f f1631
* f1632 = ng_over_el_MN_2000; expected 0.661024212556246
scalar f1632 = f1630/f1631
display "ng_over_el_MN_2000 = " %20.6f f1632
* f1633 = ng_MO_2000; expected 906400000.0
quietly summarize value if role == "ng_MO_2000"
assert r(N) == 1
scalar f1633 = r(mean)
display "ng_MO_2000 = " %20.6f f1633
* f1634 = el_MO_2000; expected 2083900000.0
quietly summarize value if role == "el_MO_2000"
assert r(N) == 1
scalar f1634 = r(mean)
display "el_MO_2000 = " %20.6f f1634
* f1635 = ng_over_el_MO_2000; expected 0.434953692595614
scalar f1635 = f1633/f1634
display "ng_over_el_MO_2000 = " %20.6f f1635
* f1636 = ng_MS_2000; expected 202500000.0
quietly summarize value if role == "ng_MS_2000"
assert r(N) == 1
scalar f1636 = r(mean)
display "ng_MS_2000 = " %20.6f f1636
* f1637 = el_MS_2000; expected 1191500000.0
quietly summarize value if role == "el_MS_2000"
assert r(N) == 1
scalar f1637 = r(mean)
display "el_MS_2000 = " %20.6f f1637
* f1638 = ng_over_el_MS_2000; expected 0.16995383969785985
scalar f1638 = f1636/f1637
display "ng_over_el_MS_2000 = " %20.6f f1638
* f1639 = ng_MT_2000; expected 121300000.0
quietly summarize value if role == "ng_MT_2000"
assert r(N) == 1
scalar f1639 = r(mean)
display "ng_MT_2000 = " %20.6f f1639
* f1640 = el_MT_2000; expected 253600000.0
quietly summarize value if role == "el_MT_2000"
assert r(N) == 1
scalar f1640 = r(mean)
display "el_MT_2000 = " %20.6f f1640
* f1641 = ng_over_el_MT_2000; expected 0.47831230283911674
scalar f1641 = f1639/f1640
display "ng_over_el_MT_2000 = " %20.6f f1641
* f1642 = ng_NC_2000; expected 609000000.0
quietly summarize value if role == "ng_NC_2000"
assert r(N) == 1
scalar f1642 = r(mean)
display "ng_NC_2000 = " %20.6f f1642
* f1643 = el_NC_2000; expected 3709100000.0
quietly summarize value if role == "el_NC_2000"
assert r(N) == 1
scalar f1643 = r(mean)
display "el_NC_2000 = " %20.6f f1643
* f1644 = ng_over_el_NC_2000; expected 0.1641907740422205
scalar f1644 = f1642/f1643
display "ng_over_el_NC_2000 = " %20.6f f1644
* f1645 = ng_ND_2000; expected 69800000.0
quietly summarize value if role == "ng_ND_2000"
assert r(N) == 1
scalar f1645 = r(mean)
display "ng_ND_2000 = " %20.6f f1645
* f1646 = el_ND_2000; expected 218200000.0
quietly summarize value if role == "el_ND_2000"
assert r(N) == 1
scalar f1646 = r(mean)
display "el_ND_2000 = " %20.6f f1646
* f1647 = ng_over_el_ND_2000; expected 0.3198900091659028
scalar f1647 = f1645/f1646
display "ng_over_el_ND_2000 = " %20.6f f1647
* f1648 = ng_NE_2000; expected 273300000.0
quietly summarize value if role == "ng_NE_2000"
assert r(N) == 1
scalar f1648 = r(mean)
display "ng_NE_2000 = " %20.6f f1648
* f1649 = el_NE_2000; expected 544600000.0
quietly summarize value if role == "el_NE_2000"
assert r(N) == 1
scalar f1649 = r(mean)
display "el_NE_2000 = " %20.6f f1649
* f1650 = ng_over_el_NE_2000; expected 0.5018362100624312
scalar f1650 = f1648/f1649
display "ng_over_el_NE_2000 = " %20.6f f1650
* f1651 = ng_NH_2000; expected 73200000.0
quietly summarize value if role == "ng_NH_2000"
assert r(N) == 1
scalar f1651 = r(mean)
display "ng_NH_2000 = " %20.6f f1651
* f1652 = el_NH_2000; expected 480800000.0
quietly summarize value if role == "el_NH_2000"
assert r(N) == 1
scalar f1652 = r(mean)
display "el_NH_2000 = " %20.6f f1652
* f1653 = ng_over_el_NH_2000; expected 0.15224625623960067
scalar f1653 = f1651/f1652
display "ng_over_el_NH_2000 = " %20.6f f1653
* f1654 = ng_NJ_2000; expected 1600700000.0
quietly summarize value if role == "ng_NJ_2000"
assert r(N) == 1
scalar f1654 = r(mean)
display "ng_NJ_2000 = " %20.6f f1654
* f1655 = el_NJ_2000; expected 2521900000.0
quietly summarize value if role == "el_NJ_2000"
assert r(N) == 1
scalar f1655 = r(mean)
display "el_NJ_2000 = " %20.6f f1655
* f1656 = ng_over_el_NJ_2000; expected 0.6347198540782744
scalar f1656 = f1654/f1655
display "ng_over_el_NJ_2000 = " %20.6f f1656
* f1657 = ng_NM_2000; expected 219100000.0
quietly summarize value if role == "ng_NM_2000"
assert r(N) == 1
scalar f1657 = r(mean)
display "ng_NM_2000 = " %20.6f f1657
* f1658 = el_NM_2000; expected 412700000.0
quietly summarize value if role == "el_NM_2000"
assert r(N) == 1
scalar f1658 = r(mean)
display "el_NM_2000 = " %20.6f f1658
* f1659 = ng_over_el_NM_2000; expected 0.5308941119457233
scalar f1659 = f1657/f1658
display "ng_over_el_NM_2000 = " %20.6f f1659
* f1660 = ng_NV_2000; expected 198500000.0
quietly summarize value if role == "ng_NV_2000"
assert r(N) == 1
scalar f1660 = r(mean)
display "ng_NV_2000 = " %20.6f f1660
* f1661 = el_NV_2000; expected 684900000.0
quietly summarize value if role == "el_NV_2000"
assert r(N) == 1
scalar f1661 = r(mean)
display "el_NV_2000 = " %20.6f f1661
* f1662 = ng_over_el_NV_2000; expected 0.28982333187326614
scalar f1662 = f1660/f1661
display "ng_over_el_NV_2000 = " %20.6f f1662
* f1663 = ng_NY_2000; expected 3946200000.0
quietly summarize value if role == "ng_NY_2000"
assert r(N) == 1
scalar f1663 = r(mean)
display "ng_NY_2000 = " %20.6f f1663
* f1664 = el_NY_2000; expected 6009800000.0
quietly summarize value if role == "el_NY_2000"
assert r(N) == 1
scalar f1664 = r(mean)
display "el_NY_2000 = " %20.6f f1664
* f1665 = ng_over_el_NY_2000; expected 0.6566275084029418
scalar f1665 = f1663/f1664
display "ng_over_el_NY_2000 = " %20.6f f1665
* f1666 = ng_OH_2000; expected 2648200000.0
quietly summarize value if role == "ng_OH_2000"
assert r(N) == 1
scalar f1666 = r(mean)
display "ng_OH_2000 = " %20.6f f1666
* f1667 = el_OH_2000; expected 4002200000.0
quietly summarize value if role == "el_OH_2000"
assert r(N) == 1
scalar f1667 = r(mean)
display "el_OH_2000 = " %20.6f f1667
* f1668 = ng_over_el_OH_2000; expected 0.661686072660037
scalar f1668 = f1666/f1667
display "ng_over_el_OH_2000 = " %20.6f f1668
* f1669 = ng_OK_2000; expected 492800000.0
quietly summarize value if role == "ng_OK_2000"
assert r(N) == 1
scalar f1669 = r(mean)
display "ng_OK_2000 = " %20.6f f1669
* f1670 = el_OK_2000; expected 1379800000.0
quietly summarize value if role == "el_OK_2000"
assert r(N) == 1
scalar f1670 = r(mean)
display "el_OK_2000 = " %20.6f f1670
* f1671 = ng_over_el_OK_2000; expected 0.35715321061023336
scalar f1671 = f1669/f1670
display "ng_over_el_OK_2000 = " %20.6f f1671
* f1672 = ng_OR_2000; expected 314200000.0
quietly summarize value if role == "ng_OR_2000"
assert r(N) == 1
scalar f1672 = r(mean)
display "ng_OR_2000 = " %20.6f f1672
* f1673 = el_OR_2000; expected 1070900000.0
quietly summarize value if role == "el_OR_2000"
assert r(N) == 1
scalar f1673 = r(mean)
display "el_OR_2000 = " %20.6f f1673
* f1674 = ng_over_el_OR_2000; expected 0.2933980763843496
scalar f1674 = f1672/f1673
display "ng_over_el_OR_2000 = " %20.6f f1674
* f1675 = ng_PA_2000; expected 2231100000.0
quietly summarize value if role == "ng_PA_2000"
assert r(N) == 1
scalar f1675 = r(mean)
display "ng_PA_2000 = " %20.6f f1675
* f1676 = el_PA_2000; expected 4290900000.0
quietly summarize value if role == "el_PA_2000"
assert r(N) == 1
scalar f1676 = r(mean)
display "el_PA_2000 = " %20.6f f1676
* f1677 = ng_over_el_PA_2000; expected 0.5199608473746766
scalar f1677 = f1675/f1676
display "ng_over_el_PA_2000 = " %20.6f f1677
* f1678 = ng_RI_2000; expected 183400000.0
quietly summarize value if role == "ng_RI_2000"
assert r(N) == 1
scalar f1678 = r(mean)
display "ng_RI_2000 = " %20.6f f1678
* f1679 = el_RI_2000; expected 300500000.0
quietly summarize value if role == "el_RI_2000"
assert r(N) == 1
scalar f1679 = r(mean)
display "el_RI_2000 = " %20.6f f1679
* f1680 = ng_over_el_RI_2000; expected 0.6103161397670549
scalar f1680 = f1678/f1679
display "ng_over_el_RI_2000 = " %20.6f f1680
* f1681 = ng_SC_2000; expected 265900000.0
quietly summarize value if role == "ng_SC_2000"
assert r(N) == 1
scalar f1681 = r(mean)
display "ng_SC_2000 = " %20.6f f1681
* f1682 = el_SC_2000; expected 1916200000.0
quietly summarize value if role == "el_SC_2000"
assert r(N) == 1
scalar f1682 = r(mean)
display "el_SC_2000 = " %20.6f f1682
* f1683 = ng_over_el_SC_2000; expected 0.1387642208537731
scalar f1683 = f1681/f1682
display "ng_over_el_SC_2000 = " %20.6f f1683
* f1684 = ng_SD_2000; expected 92500000.0
quietly summarize value if role == "ng_SD_2000"
assert r(N) == 1
scalar f1684 = r(mean)
display "ng_SD_2000 = " %20.6f f1684
* f1685 = el_SD_2000; expected 253900000.0
quietly summarize value if role == "el_SD_2000"
assert r(N) == 1
scalar f1685 = r(mean)
display "el_SD_2000 = " %20.6f f1685
* f1686 = ng_over_el_SD_2000; expected 0.36431666010240255
scalar f1686 = f1684/f1685
display "ng_over_el_SD_2000 = " %20.6f f1686
* f1687 = ng_TN_2000; expected 512500000.0
quietly summarize value if role == "ng_TN_2000"
assert r(N) == 1
scalar f1687 = r(mean)
display "ng_TN_2000 = " %20.6f f1687
* f1688 = el_TN_2000; expected 2316400000.0
quietly summarize value if role == "el_TN_2000"
assert r(N) == 1
scalar f1688 = r(mean)
display "el_TN_2000 = " %20.6f f1688
* f1689 = ng_over_el_TN_2000; expected 0.22124848903470903
scalar f1689 = f1687/f1688
display "ng_over_el_TN_2000 = " %20.6f f1689
* f1690 = ng_TX_2000; expected 1434200000.0
quietly summarize value if role == "ng_TX_2000"
assert r(N) == 1
scalar f1690 = r(mean)
display "ng_TX_2000 = " %20.6f f1690
* f1691 = el_TX_2000; expected 9304800000.0
quietly summarize value if role == "el_TX_2000"
assert r(N) == 1
scalar f1691 = r(mean)
display "el_TX_2000 = " %20.6f f1691
* f1692 = ng_over_el_TX_2000; expected 0.15413549995701142
scalar f1692 = f1690/f1691
display "ng_over_el_TX_2000 = " %20.6f f1692
* f1693 = ng_UT_2000; expected 344900000.0
quietly summarize value if role == "ng_UT_2000"
assert r(N) == 1
scalar f1693 = r(mean)
display "ng_UT_2000 = " %20.6f f1693
* f1694 = el_UT_2000; expected 409600000.0
quietly summarize value if role == "el_UT_2000"
assert r(N) == 1
scalar f1694 = r(mean)
display "el_UT_2000 = " %20.6f f1694
* f1695 = ng_over_el_UT_2000; expected 0.842041015625
scalar f1695 = f1693/f1694
display "ng_over_el_UT_2000 = " %20.6f f1695
* f1696 = ng_VA_2000; expected 795400000.0
quietly summarize value if role == "ng_VA_2000"
assert r(N) == 1
scalar f1696 = r(mean)
display "ng_VA_2000 = " %20.6f f1696
* f1697 = el_VA_2000; expected 2822600000.0
quietly summarize value if role == "el_VA_2000"
assert r(N) == 1
scalar f1697 = r(mean)
display "el_VA_2000 = " %20.6f f1697
* f1698 = ng_over_el_VA_2000; expected 0.2817969248210869
scalar f1698 = f1696/f1697
display "ng_over_el_VA_2000 = " %20.6f f1698
* f1699 = ng_VT_2000; expected 23100000.0
quietly summarize value if role == "ng_VT_2000"
assert r(N) == 1
scalar f1699 = r(mean)
display "ng_VT_2000 = " %20.6f f1699
* f1700 = el_VT_2000; expected 250500000.0
quietly summarize value if role == "el_VT_2000"
assert r(N) == 1
scalar f1700 = r(mean)
display "el_VT_2000 = " %20.6f f1700
* f1701 = ng_over_el_VT_2000; expected 0.09221556886227544
scalar f1701 = f1699/f1700
display "ng_over_el_VT_2000 = " %20.6f f1701
* f1702 = ng_WA_2000; expected 513900000.0
quietly summarize value if role == "ng_WA_2000"
assert r(N) == 1
scalar f1702 = r(mean)
display "ng_WA_2000 = " %20.6f f1702
* f1703 = el_WA_2000; expected 1695100000.0
quietly summarize value if role == "el_WA_2000"
assert r(N) == 1
scalar f1703 = r(mean)
display "el_WA_2000 = " %20.6f f1703
* f1704 = ng_over_el_WA_2000; expected 0.30316795469293845
scalar f1704 = f1702/f1703
display "ng_over_el_WA_2000 = " %20.6f f1704
* f1705 = ng_WI_2000; expected 1020000000.0
quietly summarize value if role == "ng_WI_2000"
assert r(N) == 1
scalar f1705 = r(mean)
display "ng_WI_2000 = " %20.6f f1705
* f1706 = el_WI_2000; expected 1501600000.0
quietly summarize value if role == "el_WI_2000"
assert r(N) == 1
scalar f1706 = r(mean)
display "el_WI_2000 = " %20.6f f1706
* f1707 = ng_over_el_WI_2000; expected 0.6792754395311668
scalar f1707 = f1705/f1706
display "ng_over_el_WI_2000 = " %20.6f f1707
* f1708 = ng_WV_2000; expected 235700000.0
quietly summarize value if role == "ng_WV_2000"
assert r(N) == 1
scalar f1708 = r(mean)
display "ng_WV_2000 = " %20.6f f1708
* f1709 = el_WV_2000; expected 610100000.0
quietly summarize value if role == "el_WV_2000"
assert r(N) == 1
scalar f1709 = r(mean)
display "el_WV_2000 = " %20.6f f1709
* f1710 = ng_over_el_WV_2000; expected 0.3863301098180626
scalar f1710 = f1708/f1709
display "ng_over_el_WV_2000 = " %20.6f f1710
* f1711 = ng_WY_2000; expected 74400000.0
quietly summarize value if role == "ng_WY_2000"
assert r(N) == 1
scalar f1711 = r(mean)
display "ng_WY_2000 = " %20.6f f1711
* f1712 = el_WY_2000; expected 136600000.0
quietly summarize value if role == "el_WY_2000"
assert r(N) == 1
scalar f1712 = r(mean)
display "el_WY_2000 = " %20.6f f1712
* f1713 = ng_over_el_WY_2000; expected 0.5446559297218155
scalar f1713 = f1711/f1712
display "ng_over_el_WY_2000 = " %20.6f f1713
* f1714 = ng_US_2000; expected 38959200000.0
quietly summarize value if role == "ng_US_2000"
assert r(N) == 1
scalar f1714 = r(mean)
display "ng_US_2000 = " %20.6f f1714
* f1715 = el_US_2000; expected 98209400000.0
quietly summarize value if role == "el_US_2000"
assert r(N) == 1
scalar f1715 = r(mean)
display "el_US_2000 = " %20.6f f1715
* f1716 = ng_over_el_US_2000; expected 0.39669522469335927
scalar f1716 = f1714/f1715
display "ng_over_el_US_2000 = " %20.6f f1716
* f1717 = ng_AK_2001; expected 71100000.0
quietly summarize value if role == "ng_AK_2001"
assert r(N) == 1
scalar f1717 = r(mean)
display "ng_AK_2001 = " %20.6f f1717
* f1718 = el_AK_2001; expected 229200000.0
quietly summarize value if role == "el_AK_2001"
assert r(N) == 1
scalar f1718 = r(mean)
display "el_AK_2001 = " %20.6f f1718
* f1719 = ng_over_el_AK_2001; expected 0.3102094240837696
scalar f1719 = f1717/f1718
display "ng_over_el_AK_2001 = " %20.6f f1719
* f1720 = ng_AL_2001; expected 593900000.0
quietly summarize value if role == "ng_AL_2001"
assert r(N) == 1
scalar f1720 = r(mean)
display "ng_AL_2001 = " %20.6f f1720
* f1721 = el_AL_2001; expected 1950100000.0
quietly summarize value if role == "el_AL_2001"
assert r(N) == 1
scalar f1721 = r(mean)
display "el_AL_2001 = " %20.6f f1721
* f1722 = ng_over_el_AL_2001; expected 0.30454848469309265
scalar f1722 = f1720/f1721
display "ng_over_el_AL_2001 = " %20.6f f1722
* f1723 = ng_AR_2001; expected 373100000.0
quietly summarize value if role == "ng_AR_2001"
assert r(N) == 1
scalar f1723 = r(mean)
display "ng_AR_2001 = " %20.6f f1723
* f1724 = el_AR_2001; expected 1165400000.0
quietly summarize value if role == "el_AR_2001"
assert r(N) == 1
scalar f1724 = r(mean)
display "el_AR_2001 = " %20.6f f1724
* f1725 = ng_over_el_AR_2001; expected 0.32014758881070876
scalar f1725 = f1723/f1724
display "ng_over_el_AR_2001 = " %20.6f f1725
* f1726 = ng_AZ_2001; expected 381000000.0
quietly summarize value if role == "ng_AZ_2001"
assert r(N) == 1
scalar f1726 = r(mean)
display "ng_AZ_2001 = " %20.6f f1726
* f1727 = el_AZ_2001; expected 2174400000.0
quietly summarize value if role == "el_AZ_2001"
assert r(N) == 1
scalar f1727 = r(mean)
display "el_AZ_2001 = " %20.6f f1727
* f1728 = ng_over_el_AZ_2001; expected 0.1752207505518764
scalar f1728 = f1726/f1727
display "ng_over_el_AZ_2001 = " %20.6f f1728
* f1729 = ng_CA_2001; expected 5347400000.0
quietly summarize value if role == "ng_CA_2001"
assert r(N) == 1
scalar f1729 = r(mean)
display "ng_CA_2001 = " %20.6f f1729
* f1730 = el_CA_2001; expected 9269000000.0
quietly summarize value if role == "el_CA_2001"
assert r(N) == 1
scalar f1730 = r(mean)
display "el_CA_2001 = " %20.6f f1730
* f1731 = ng_over_el_CA_2001; expected 0.5769122882727371
scalar f1731 = f1729/f1730
display "ng_over_el_CA_2001 = " %20.6f f1731
* f1732 = ng_CO_2001; expected 1033800000.0
quietly summarize value if role == "ng_CO_2001"
assert r(N) == 1
scalar f1732 = r(mean)
display "ng_CO_2001 = " %20.6f f1732
* f1733 = el_CO_2001; expected 1080200000.0
quietly summarize value if role == "el_CO_2001"
assert r(N) == 1
scalar f1733 = r(mean)
display "el_CO_2001 = " %20.6f f1733
* f1734 = ng_over_el_CO_2001; expected 0.9570449916682096
scalar f1734 = f1732/f1733
display "ng_over_el_CO_2001 = " %20.6f f1734
* f1735 = ng_CT_2001; expected 500500000.0
quietly summarize value if role == "ng_CT_2001"
assert r(N) == 1
scalar f1735 = r(mean)
display "ng_CT_2001 = " %20.6f f1735
* f1736 = el_CT_2001; expected 1305800000.0
quietly summarize value if role == "el_CT_2001"
assert r(N) == 1
scalar f1736 = r(mean)
display "el_CT_2001 = " %20.6f f1736
* f1737 = ng_over_el_CT_2001; expected 0.38328993720324706
scalar f1737 = f1735/f1736
display "ng_over_el_CT_2001 = " %20.6f f1737
* f1738 = ng_DC_2001; expected 163800000.0
quietly summarize value if role == "ng_DC_2001"
assert r(N) == 1
scalar f1738 = r(mean)
display "ng_DC_2001 = " %20.6f f1738
* f1739 = el_DC_2001; expected 132300000.0
quietly summarize value if role == "el_DC_2001"
assert r(N) == 1
scalar f1739 = r(mean)
display "el_DC_2001 = " %20.6f f1739
* f1740 = ng_over_el_DC_2001; expected 1.2380952380952381
scalar f1740 = f1738/f1739
display "ng_over_el_DC_2001 = " %20.6f f1740
* f1741 = ng_DE_2001; expected 83100000.0
quietly summarize value if role == "ng_DE_2001"
assert r(N) == 1
scalar f1741 = r(mean)
display "ng_DE_2001 = " %20.6f f1741
* f1742 = el_DE_2001; expected 321400000.0
quietly summarize value if role == "el_DE_2001"
assert r(N) == 1
scalar f1742 = r(mean)
display "el_DE_2001 = " %20.6f f1742
* f1743 = ng_over_el_DE_2001; expected 0.25855631611698815
scalar f1743 = f1741/f1742
display "ng_over_el_DE_2001 = " %20.6f f1743
* f1744 = ng_FL_2001; expected 244600000.0
quietly summarize value if role == "ng_FL_2001"
assert r(N) == 1
scalar f1744 = r(mean)
display "ng_FL_2001 = " %20.6f f1744
* f1745 = el_FL_2001; expected 8712900000.0
quietly summarize value if role == "el_FL_2001"
assert r(N) == 1
scalar f1745 = r(mean)
display "el_FL_2001 = " %20.6f f1745
* f1746 = ng_over_el_FL_2001; expected 0.028073316576570372
scalar f1746 = f1744/f1745
display "ng_over_el_FL_2001 = " %20.6f f1746
* f1747 = ng_GA_2001; expected 1269300000.0
quietly summarize value if role == "ng_GA_2001"
assert r(N) == 1
scalar f1747 = r(mean)
display "ng_GA_2001 = " %20.6f f1747
* f1748 = el_GA_2001; expected 3427700000.0
quietly summarize value if role == "el_GA_2001"
assert r(N) == 1
scalar f1748 = r(mean)
display "el_GA_2001 = " %20.6f f1748
* f1749 = ng_over_el_GA_2001; expected 0.3703066195991481
scalar f1749 = f1747/f1748
display "ng_over_el_GA_2001 = " %20.6f f1749
* f1750 = ng_HI_2001; expected 12100000.0
quietly summarize value if role == "ng_HI_2001"
assert r(N) == 1
scalar f1750 = r(mean)
display "ng_HI_2001 = " %20.6f f1750
* f1751 = el_HI_2001; expected 457800000.0
quietly summarize value if role == "el_HI_2001"
assert r(N) == 1
scalar f1751 = r(mean)
display "el_HI_2001 = " %20.6f f1751
* f1752 = ng_over_el_HI_2001; expected 0.026430755788553955
scalar f1752 = f1750/f1751
display "ng_over_el_HI_2001 = " %20.6f f1752
* f1753 = ng_IA_2001; expected 632600000.0
quietly summarize value if role == "ng_IA_2001"
assert r(N) == 1
scalar f1753 = r(mean)
display "ng_IA_2001 = " %20.6f f1753
* f1754 = el_IA_2001; expected 1045200000.0
quietly summarize value if role == "el_IA_2001"
assert r(N) == 1
scalar f1754 = r(mean)
display "el_IA_2001 = " %20.6f f1754
* f1755 = ng_over_el_IA_2001; expected 0.6052430156907769
scalar f1755 = f1753/f1754
display "ng_over_el_IA_2001 = " %20.6f f1755
* f1756 = ng_ID_2001; expected 162100000.0
quietly summarize value if role == "ng_ID_2001"
assert r(N) == 1
scalar f1756 = r(mean)
display "ng_ID_2001 = " %20.6f f1756
* f1757 = el_ID_2001; expected 414700000.0
quietly summarize value if role == "el_ID_2001"
assert r(N) == 1
scalar f1757 = r(mean)
display "el_ID_2001 = " %20.6f f1757
* f1758 = ng_over_el_ID_2001; expected 0.39088497709187364
scalar f1758 = f1756/f1757
display "ng_over_el_ID_2001 = " %20.6f f1758
* f1759 = ng_IL_2001; expected 3861400000.0
quietly summarize value if role == "ng_IL_2001"
assert r(N) == 1
scalar f1759 = r(mean)
display "ng_IL_2001 = " %20.6f f1759
* f1760 = el_IL_2001; expected 3644600000.0
quietly summarize value if role == "el_IL_2001"
assert r(N) == 1
scalar f1760 = r(mean)
display "el_IL_2001 = " %20.6f f1760
* f1761 = ng_over_el_IL_2001; expected 1.059485265872798
scalar f1761 = f1759/f1760
display "ng_over_el_IL_2001 = " %20.6f f1761
* f1762 = ng_IN_2001; expected 1410000000.0
quietly summarize value if role == "ng_IN_2001"
assert r(N) == 1
scalar f1762 = r(mean)
display "ng_IN_2001 = " %20.6f f1762
* f1763 = el_IN_2001; expected 2037200000.0
quietly summarize value if role == "el_IN_2001"
assert r(N) == 1
scalar f1763 = r(mean)
display "el_IN_2001 = " %20.6f f1763
* f1764 = ng_over_el_IN_2001; expected 0.6921264480659729
scalar f1764 = f1762/f1763
display "ng_over_el_IN_2001 = " %20.6f f1764
* f1765 = ng_KS_2001; expected 658300000.0
quietly summarize value if role == "ng_KS_2001"
assert r(N) == 1
scalar f1765 = r(mean)
display "ng_KS_2001 = " %20.6f f1765
* f1766 = el_KS_2001; expected 924600000.0
quietly summarize value if role == "el_KS_2001"
assert r(N) == 1
scalar f1766 = r(mean)
display "el_KS_2001 = " %20.6f f1766
* f1767 = ng_over_el_KS_2001; expected 0.7119835604585767
scalar f1767 = f1765/f1766
display "ng_over_el_KS_2001 = " %20.6f f1767
* f1768 = ng_KY_2001; expected 543300000.0
quietly summarize value if role == "ng_KY_2001"
assert r(N) == 1
scalar f1768 = r(mean)
display "ng_KY_2001 = " %20.6f f1768
* f1769 = el_KY_2001; expected 1323400000.0
quietly summarize value if role == "el_KY_2001"
assert r(N) == 1
scalar f1769 = r(mean)
display "el_KY_2001 = " %20.6f f1769
* f1770 = ng_over_el_KY_2001; expected 0.410533474384162
scalar f1770 = f1768/f1769
display "ng_over_el_KY_2001 = " %20.6f f1770
* f1771 = ng_LA_2001; expected 513100000.0
quietly summarize value if role == "ng_LA_2001"
assert r(N) == 1
scalar f1771 = r(mean)
display "ng_LA_2001 = " %20.6f f1771
* f1772 = el_LA_2001; expected 2043500000.0
quietly summarize value if role == "el_LA_2001"
assert r(N) == 1
scalar f1772 = r(mean)
display "el_LA_2001 = " %20.6f f1772
* f1773 = ng_over_el_LA_2001; expected 0.25108881820406165
scalar f1773 = f1771/f1772
display "ng_over_el_LA_2001 = " %20.6f f1773
* f1774 = ng_MA_2001; expected 1364900000.0
quietly summarize value if role == "ng_MA_2001"
assert r(N) == 1
scalar f1774 = r(mean)
display "ng_MA_2001 = " %20.6f f1774
* f1775 = el_MA_2001; expected 2242600000.0
quietly summarize value if role == "el_MA_2001"
assert r(N) == 1
scalar f1775 = r(mean)
display "el_MA_2001 = " %20.6f f1775
* f1776 = ng_over_el_MA_2001; expected 0.6086239186658343
scalar f1776 = f1774/f1775
display "ng_over_el_MA_2001 = " %20.6f f1776
* f1777 = ng_MD_2001; expected 824300000.0
quietly summarize value if role == "ng_MD_2001"
assert r(N) == 1
scalar f1777 = r(mean)
display "ng_MD_2001 = " %20.6f f1777
* f1778 = el_MD_2001; expected 1864500000.0
quietly summarize value if role == "el_MD_2001"
assert r(N) == 1
scalar f1778 = r(mean)
display "el_MD_2001 = " %20.6f f1778
* f1779 = ng_over_el_MD_2001; expected 0.4421024403325288
scalar f1779 = f1777/f1778
display "ng_over_el_MD_2001 = " %20.6f f1779
* f1780 = ng_ME_2001; expected 11700000.0
quietly summarize value if role == "ng_ME_2001"
assert r(N) == 1
scalar f1780 = r(mean)
display "ng_ME_2001 = " %20.6f f1780
* f1781 = el_ME_2001; expected 512300000.0
quietly summarize value if role == "el_ME_2001"
assert r(N) == 1
scalar f1781 = r(mean)
display "el_ME_2001 = " %20.6f f1781
* f1782 = ng_over_el_ME_2001; expected 0.022838180753464766
scalar f1782 = f1780/f1781
display "ng_over_el_ME_2001 = " %20.6f f1782
* f1783 = ng_MI_2001; expected 1983000000.0
quietly summarize value if role == "ng_MI_2001"
assert r(N) == 1
scalar f1783 = r(mean)
display "ng_MI_2001 = " %20.6f f1783
* f1784 = el_MI_2001; expected 2667200000.0
quietly summarize value if role == "el_MI_2001"
assert r(N) == 1
scalar f1784 = r(mean)
display "el_MI_2001 = " %20.6f f1784
* f1785 = ng_over_el_MI_2001; expected 0.7434763047390522
scalar f1785 = f1783/f1784
display "ng_over_el_MI_2001 = " %20.6f f1785
* f1786 = ng_MN_2001; expected 1091600000.0
quietly summarize value if role == "ng_MN_2001"
assert r(N) == 1
scalar f1786 = r(mean)
display "ng_MN_2001 = " %20.6f f1786
* f1787 = el_MN_2001; expected 1476500000.0
quietly summarize value if role == "el_MN_2001"
assert r(N) == 1
scalar f1787 = r(mean)
display "el_MN_2001 = " %20.6f f1787
* f1788 = ng_over_el_MN_2001; expected 0.7393159498814764
scalar f1788 = f1786/f1787
display "ng_over_el_MN_2001 = " %20.6f f1788
* f1789 = ng_MO_2001; expected 1216500000.0
quietly summarize value if role == "ng_MO_2001"
assert r(N) == 1
scalar f1789 = r(mean)
display "ng_MO_2001 = " %20.6f f1789
* f1790 = el_MO_2001; expected 2113300000.0
quietly summarize value if role == "el_MO_2001"
assert r(N) == 1
scalar f1790 = r(mean)
display "el_MO_2001 = " %20.6f f1790
* f1791 = ng_over_el_MO_2001; expected 0.575639994321677
scalar f1791 = f1789/f1790
display "ng_over_el_MO_2001 = " %20.6f f1791
* f1792 = ng_MS_2001; expected 288100000.0
quietly summarize value if role == "ng_MS_2001"
assert r(N) == 1
scalar f1792 = r(mean)
display "ng_MS_2001 = " %20.6f f1792
* f1793 = el_MS_2001; expected 1242800000.0
quietly summarize value if role == "el_MS_2001"
assert r(N) == 1
scalar f1793 = r(mean)
display "el_MS_2001 = " %20.6f f1793
* f1794 = ng_over_el_MS_2001; expected 0.23181525587383328
scalar f1794 = f1792/f1793
display "ng_over_el_MS_2001 = " %20.6f f1794
* f1795 = ng_MT_2001; expected 146300000.0
quietly summarize value if role == "ng_MT_2001"
assert r(N) == 1
scalar f1795 = r(mean)
display "ng_MT_2001 = " %20.6f f1795
* f1796 = el_MT_2001; expected 267200000.0
quietly summarize value if role == "el_MT_2001"
assert r(N) == 1
scalar f1796 = r(mean)
display "el_MT_2001 = " %20.6f f1796
* f1797 = ng_over_el_MT_2001; expected 0.5475299401197605
scalar f1797 = f1795/f1796
display "ng_over_el_MT_2001 = " %20.6f f1797
* f1798 = ng_NC_2001; expected 701100000.0
quietly summarize value if role == "ng_NC_2001"
assert r(N) == 1
scalar f1798 = r(mean)
display "ng_NC_2001 = " %20.6f f1798
* f1799 = el_NC_2001; expected 3749900000.0
quietly summarize value if role == "el_NC_2001"
assert r(N) == 1
scalar f1799 = r(mean)
display "el_NC_2001 = " %20.6f f1799
* f1800 = ng_over_el_NC_2001; expected 0.18696498573295287
scalar f1800 = f1798/f1799
display "ng_over_el_NC_2001 = " %20.6f f1800
* f1801 = ng_ND_2001; expected 81200000.0
quietly summarize value if role == "ng_ND_2001"
assert r(N) == 1
scalar f1801 = r(mean)
display "ng_ND_2001 = " %20.6f f1801
* f1802 = el_ND_2001; expected 225300000.0
quietly summarize value if role == "el_ND_2001"
assert r(N) == 1
scalar f1802 = r(mean)
display "el_ND_2001 = " %20.6f f1802
* f1803 = ng_over_el_ND_2001; expected 0.36040834442964936
scalar f1803 = f1801/f1802
display "ng_over_el_ND_2001 = " %20.6f f1803
* f1804 = ng_NE_2001; expected 406400000.0
quietly summarize value if role == "ng_NE_2001"
assert r(N) == 1
scalar f1804 = r(mean)
display "ng_NE_2001 = " %20.6f f1804
* f1805 = el_NE_2001; expected 561900000.0
quietly summarize value if role == "el_NE_2001"
assert r(N) == 1
scalar f1805 = r(mean)
display "el_NE_2001 = " %20.6f f1805
* f1806 = ng_over_el_NE_2001; expected 0.7232603666132764
scalar f1806 = f1804/f1805
display "ng_over_el_NE_2001 = " %20.6f f1806
* f1807 = ng_NH_2001; expected 86900000.0
quietly summarize value if role == "ng_NH_2001"
assert r(N) == 1
scalar f1807 = r(mean)
display "ng_NH_2001 = " %20.6f f1807
* f1808 = el_NH_2001; expected 473400000.0
quietly summarize value if role == "el_NH_2001"
assert r(N) == 1
scalar f1808 = r(mean)
display "el_NH_2001 = " %20.6f f1808
* f1809 = ng_over_el_NH_2001; expected 0.18356569497253908
scalar f1809 = f1807/f1808
display "ng_over_el_NH_2001 = " %20.6f f1809
* f1810 = ng_NJ_2001; expected 1640400000.0
quietly summarize value if role == "ng_NJ_2001"
assert r(N) == 1
scalar f1810 = r(mean)
display "ng_NJ_2001 = " %20.6f f1810
* f1811 = el_NJ_2001; expected 2602700000.0
quietly summarize value if role == "el_NJ_2001"
assert r(N) == 1
scalar f1811 = r(mean)
display "el_NJ_2001 = " %20.6f f1811
* f1812 = ng_over_el_NJ_2001; expected 0.6302685672570791
scalar f1812 = f1810/f1811
display "ng_over_el_NJ_2001 = " %20.6f f1812
* f1813 = ng_NM_2001; expected 268300000.0
quietly summarize value if role == "ng_NM_2001"
assert r(N) == 1
scalar f1813 = r(mean)
display "ng_NM_2001 = " %20.6f f1813
* f1814 = el_NM_2001; expected 436900000.0
quietly summarize value if role == "el_NM_2001"
assert r(N) == 1
scalar f1814 = r(mean)
display "el_NM_2001 = " %20.6f f1814
* f1815 = ng_over_el_NM_2001; expected 0.6140993362325475
scalar f1815 = f1813/f1814
display "ng_over_el_NM_2001 = " %20.6f f1815
* f1816 = ng_NV_2001; expected 292200000.0
quietly summarize value if role == "ng_NV_2001"
assert r(N) == 1
scalar f1816 = r(mean)
display "ng_NV_2001 = " %20.6f f1816
* f1817 = el_NV_2001; expected 871900000.0
quietly summarize value if role == "el_NV_2001"
assert r(N) == 1
scalar f1817 = r(mean)
display "el_NV_2001 = " %20.6f f1817
* f1818 = ng_over_el_NV_2001; expected 0.33513017547883933
scalar f1818 = f1816/f1817
display "ng_over_el_NV_2001 = " %20.6f f1818
* f1819 = ng_NY_2001; expected 4420100000.0
quietly summarize value if role == "ng_NY_2001"
assert r(N) == 1
scalar f1819 = r(mean)
display "ng_NY_2001 = " %20.6f f1819
* f1820 = el_NY_2001; expected 6209200000.0
quietly summarize value if role == "el_NY_2001"
assert r(N) == 1
scalar f1820 = r(mean)
display "el_NY_2001 = " %20.6f f1820
* f1821 = ng_over_el_NY_2001; expected 0.7118630419377697
scalar f1821 = f1819/f1820
display "ng_over_el_NY_2001 = " %20.6f f1821
* f1822 = ng_OH_2001; expected 2983500000.0
quietly summarize value if role == "ng_OH_2001"
assert r(N) == 1
scalar f1822 = r(mean)
display "ng_OH_2001 = " %20.6f f1822
* f1823 = el_OH_2001; expected 3963000000.0
quietly summarize value if role == "el_OH_2001"
assert r(N) == 1
scalar f1823 = r(mean)
display "el_OH_2001 = " %20.6f f1823
* f1824 = ng_over_el_OH_2001; expected 0.7528387585162756
scalar f1824 = f1822/f1823
display "ng_over_el_OH_2001 = " %20.6f f1824
* f1825 = ng_OK_2001; expected 619700000.0
quietly summarize value if role == "ng_OK_2001"
assert r(N) == 1
scalar f1825 = r(mean)
display "ng_OK_2001 = " %20.6f f1825
* f1826 = el_OK_2001; expected 1438600000.0
quietly summarize value if role == "el_OK_2001"
assert r(N) == 1
scalar f1826 = r(mean)
display "el_OK_2001 = " %20.6f f1826
* f1827 = ng_over_el_OK_2001; expected 0.4307660225218963
scalar f1827 = f1825/f1826
display "ng_over_el_OK_2001 = " %20.6f f1827
* f1828 = ng_OR_2001; expected 371200000.0
quietly summarize value if role == "ng_OR_2001"
assert r(N) == 1
scalar f1828 = r(mean)
display "ng_OR_2001 = " %20.6f f1828
* f1829 = el_OR_2001; expected 1100100000.0
quietly summarize value if role == "el_OR_2001"
assert r(N) == 1
scalar f1829 = r(mean)
display "el_OR_2001 = " %20.6f f1829
* f1830 = ng_over_el_OR_2001; expected 0.33742387055722206
scalar f1830 = f1828/f1829
display "ng_over_el_OR_2001 = " %20.6f f1830
* f1831 = ng_PA_2001; expected 2749100000.0
quietly summarize value if role == "ng_PA_2001"
assert r(N) == 1
scalar f1831 = r(mean)
display "ng_PA_2001 = " %20.6f f1831
* f1832 = el_PA_2001; expected 4454100000.0
quietly summarize value if role == "el_PA_2001"
assert r(N) == 1
scalar f1832 = r(mean)
display "el_PA_2001 = " %20.6f f1832
* f1833 = ng_over_el_PA_2001; expected 0.6172066186210458
scalar f1833 = f1831/f1832
display "ng_over_el_PA_2001 = " %20.6f f1833
* f1834 = ng_RI_2001; expected 218300000.0
quietly summarize value if role == "ng_RI_2001"
assert r(N) == 1
scalar f1834 = r(mean)
display "ng_RI_2001 = " %20.6f f1834
* f1835 = el_RI_2001; expected 327400000.0
quietly summarize value if role == "el_RI_2001"
assert r(N) == 1
scalar f1835 = r(mean)
display "el_RI_2001 = " %20.6f f1835
* f1836 = ng_over_el_RI_2001; expected 0.6667684789248626
scalar f1836 = f1834/f1835
display "ng_over_el_RI_2001 = " %20.6f f1836
* f1837 = ng_SC_2001; expected 332300000.0
quietly summarize value if role == "ng_SC_2001"
assert r(N) == 1
scalar f1837 = r(mean)
display "ng_SC_2001 = " %20.6f f1837
* f1838 = el_SC_2001; expected 1912000000.0
quietly summarize value if role == "el_SC_2001"
assert r(N) == 1
scalar f1838 = r(mean)
display "el_SC_2001 = " %20.6f f1838
* f1839 = ng_over_el_SC_2001; expected 0.1737970711297071
scalar f1839 = f1837/f1838
display "ng_over_el_SC_2001 = " %20.6f f1839
* f1840 = ng_SD_2001; expected 105700000.0
quietly summarize value if role == "ng_SD_2001"
assert r(N) == 1
scalar f1840 = r(mean)
display "ng_SD_2001 = " %20.6f f1840
* f1841 = el_SD_2001; expected 265600000.0
quietly summarize value if role == "el_SD_2001"
assert r(N) == 1
scalar f1841 = r(mean)
display "el_SD_2001 = " %20.6f f1841
* f1842 = ng_over_el_SD_2001; expected 0.3979668674698795
scalar f1842 = f1840/f1841
display "ng_over_el_SD_2001 = " %20.6f f1842
* f1843 = ng_TN_2001; expected 691400000.0
quietly summarize value if role == "ng_TN_2001"
assert r(N) == 1
scalar f1843 = r(mean)
display "ng_TN_2001 = " %20.6f f1843
* f1844 = el_TN_2001; expected 2334700000.0
quietly summarize value if role == "el_TN_2001"
assert r(N) == 1
scalar f1844 = r(mean)
display "el_TN_2001 = " %20.6f f1844
* f1845 = ng_over_el_TN_2001; expected 0.296140831798518
scalar f1845 = f1843/f1844
display "ng_over_el_TN_2001 = " %20.6f f1845
* f1846 = ng_TX_2001; expected 1855200000.0
quietly summarize value if role == "ng_TX_2001"
assert r(N) == 1
scalar f1846 = r(mean)
display "ng_TX_2001 = " %20.6f f1846
* f1847 = el_TX_2001; expected 10399300000.0
quietly summarize value if role == "el_TX_2001"
assert r(N) == 1
scalar f1847 = r(mean)
display "el_TX_2001 = " %20.6f f1847
* f1848 = ng_over_el_TX_2001; expected 0.17839662284961488
scalar f1848 = f1846/f1847
display "ng_over_el_TX_2001 = " %20.6f f1848
* f1849 = ng_UT_2001; expected 445000000.0
quietly summarize value if role == "ng_UT_2001"
assert r(N) == 1
scalar f1849 = r(mean)
display "ng_UT_2001 = " %20.6f f1849
* f1850 = el_UT_2001; expected 449800000.0
quietly summarize value if role == "el_UT_2001"
assert r(N) == 1
scalar f1850 = r(mean)
display "el_UT_2001 = " %20.6f f1850
* f1851 = ng_over_el_UT_2001; expected 0.9893285904846598
scalar f1851 = f1849/f1850
display "ng_over_el_UT_2001 = " %20.6f f1851
* f1852 = ng_VA_2001; expected 840200000.0
quietly summarize value if role == "ng_VA_2001"
assert r(N) == 1
scalar f1852 = r(mean)
display "ng_VA_2001 = " %20.6f f1852
* f1853 = el_VA_2001; expected 2907600000.0
quietly summarize value if role == "el_VA_2001"
assert r(N) == 1
scalar f1853 = r(mean)
display "el_VA_2001 = " %20.6f f1853
* f1854 = ng_over_el_VA_2001; expected 0.288966845508323
scalar f1854 = f1852/f1853
display "ng_over_el_VA_2001 = " %20.6f f1854
* f1855 = ng_VT_2001; expected 27400000.0
quietly summarize value if role == "ng_VT_2001"
assert r(N) == 1
scalar f1855 = r(mean)
display "ng_VT_2001 = " %20.6f f1855
* f1856 = el_VT_2001; expected 254600000.0
quietly summarize value if role == "el_VT_2001"
assert r(N) == 1
scalar f1856 = r(mean)
display "el_VT_2001 = " %20.6f f1856
* f1857 = ng_over_el_VT_2001; expected 0.10761979575805185
scalar f1857 = f1855/f1856
display "ng_over_el_VT_2001 = " %20.6f f1857
* f1858 = ng_WA_2001; expected 826400000.0
quietly summarize value if role == "ng_WA_2001"
assert r(N) == 1
scalar f1858 = r(mean)
display "ng_WA_2001 = " %20.6f f1858
* f1859 = el_WA_2001; expected 1801600000.0
quietly summarize value if role == "el_WA_2001"
assert r(N) == 1
scalar f1859 = r(mean)
display "el_WA_2001 = " %20.6f f1859
* f1860 = ng_over_el_WA_2001; expected 0.4587033747779751
scalar f1860 = f1858/f1859
display "ng_over_el_WA_2001 = " %20.6f f1860
* f1861 = ng_WI_2001; expected 1097400000.0
quietly summarize value if role == "ng_WI_2001"
assert r(N) == 1
scalar f1861 = r(mean)
display "ng_WI_2001 = " %20.6f f1861
* f1862 = el_WI_2001; expected 1612000000.0
quietly summarize value if role == "el_WI_2001"
assert r(N) == 1
scalar f1862 = r(mean)
display "el_WI_2001 = " %20.6f f1862
* f1863 = ng_over_el_WI_2001; expected 0.6807692307692308
scalar f1863 = f1861/f1862
display "ng_over_el_WI_2001 = " %20.6f f1863
* f1864 = ng_WV_2001; expected 255800000.0
quietly summarize value if role == "ng_WV_2001"
assert r(N) == 1
scalar f1864 = r(mean)
display "ng_WV_2001 = " %20.6f f1864
* f1865 = el_WV_2001; expected 615500000.0
quietly summarize value if role == "el_WV_2001"
assert r(N) == 1
scalar f1865 = r(mean)
display "el_WV_2001 = " %20.6f f1865
* f1866 = ng_over_el_WV_2001; expected 0.4155970755483347
scalar f1866 = f1864/f1865
display "ng_over_el_WV_2001 = " %20.6f f1866
* f1867 = ng_WY_2001; expected 92800000.0
quietly summarize value if role == "ng_WY_2001"
assert r(N) == 1
scalar f1867 = r(mean)
display "ng_WY_2001 = " %20.6f f1867
* f1868 = el_WY_2001; expected 145300000.0
quietly summarize value if role == "el_WY_2001"
assert r(N) == 1
scalar f1868 = r(mean)
display "el_WY_2001 = " %20.6f f1868
* f1869 = ng_over_el_WY_2001; expected 0.6386785960082588
scalar f1869 = f1867/f1868
display "ng_over_el_WY_2001 = " %20.6f f1869
* f1870 = ng_US_2001; expected 46188800000.0
quietly summarize value if role == "ng_US_2001"
assert r(N) == 1
scalar f1870 = r(mean)
display "ng_US_2001 = " %20.6f f1870
* f1871 = el_US_2001; expected 103157900000.0
quietly summarize value if role == "el_US_2001"
assert r(N) == 1
scalar f1871 = r(mean)
display "el_US_2001 = " %20.6f f1871
* f1872 = ng_over_el_US_2001; expected 0.4477485485842577
scalar f1872 = f1870/f1871
display "ng_over_el_US_2001 = " %20.6f f1872
* f1873 = ng_AK_2002; expected 71400000.0
quietly summarize value if role == "ng_AK_2002"
assert r(N) == 1
scalar f1873 = r(mean)
display "ng_AK_2002 = " %20.6f f1873
* f1874 = el_AK_2002; expected 232800000.0
quietly summarize value if role == "el_AK_2002"
assert r(N) == 1
scalar f1874 = r(mean)
display "el_AK_2002 = " %20.6f f1874
* f1875 = ng_over_el_AK_2002; expected 0.30670103092783507
scalar f1875 = f1873/f1874
display "ng_over_el_AK_2002 = " %20.6f f1875
* f1876 = ng_AL_2002; expected 489500000.0
quietly summarize value if role == "ng_AL_2002"
assert r(N) == 1
scalar f1876 = r(mean)
display "ng_AL_2002 = " %20.6f f1876
* f1877 = el_AL_2002; expected 2138400000.0
quietly summarize value if role == "el_AL_2002"
assert r(N) == 1
scalar f1877 = r(mean)
display "el_AL_2002 = " %20.6f f1877
* f1878 = ng_over_el_AL_2002; expected 0.22890946502057613
scalar f1878 = f1876/f1877
display "ng_over_el_AL_2002 = " %20.6f f1878
* f1879 = ng_AR_2002; expected 350200000.0
quietly summarize value if role == "ng_AR_2002"
assert r(N) == 1
scalar f1879 = r(mean)
display "ng_AR_2002 = " %20.6f f1879
* f1880 = el_AR_2002; expected 1126300000.0
quietly summarize value if role == "el_AR_2002"
assert r(N) == 1
scalar f1880 = r(mean)
display "el_AR_2002 = " %20.6f f1880
* f1881 = ng_over_el_AR_2002; expected 0.3109295924709225
scalar f1881 = f1879/f1880
display "ng_over_el_AR_2002 = " %20.6f f1881
* f1882 = ng_AZ_2002; expected 426800000.0
quietly summarize value if role == "ng_AZ_2002"
assert r(N) == 1
scalar f1882 = r(mean)
display "ng_AZ_2002 = " %20.6f f1882
* f1883 = el_AZ_2002; expected 2184700000.0
quietly summarize value if role == "el_AZ_2002"
assert r(N) == 1
scalar f1883 = r(mean)
display "el_AZ_2002 = " %20.6f f1883
* f1884 = ng_over_el_AZ_2002; expected 0.19535863047558016
scalar f1884 = f1882/f1883
display "ng_over_el_AZ_2002 = " %20.6f f1884
* f1885 = ng_CA_2002; expected 3633200000.0
quietly summarize value if role == "ng_CA_2002"
assert r(N) == 1
scalar f1885 = r(mean)
display "ng_CA_2002 = " %20.6f f1885
* f1886 = el_CA_2002; expected 9758500000.0
quietly summarize value if role == "el_CA_2002"
assert r(N) == 1
scalar f1886 = r(mean)
display "el_CA_2002 = " %20.6f f1886
* f1887 = ng_over_el_CA_2002; expected 0.3723113183378593
scalar f1887 = f1885/f1886
display "ng_over_el_CA_2002 = " %20.6f f1887
* f1888 = ng_CO_2002; expected 724000000.0
quietly summarize value if role == "ng_CO_2002"
assert r(N) == 1
scalar f1888 = r(mean)
display "ng_CO_2002 = " %20.6f f1888
* f1889 = el_CO_2002; expected 1137200000.0
quietly summarize value if role == "el_CO_2002"
assert r(N) == 1
scalar f1889 = r(mean)
display "el_CO_2002 = " %20.6f f1889
* f1890 = ng_over_el_CO_2002; expected 0.6366514245515301
scalar f1890 = f1888/f1889
display "ng_over_el_CO_2002 = " %20.6f f1890
* f1891 = ng_CT_2002; expected 449100000.0
quietly summarize value if role == "ng_CT_2002"
assert r(N) == 1
scalar f1891 = r(mean)
display "ng_CT_2002 = " %20.6f f1891
* f1892 = el_CT_2002; expected 1366600000.0
quietly summarize value if role == "el_CT_2002"
assert r(N) == 1
scalar f1892 = r(mean)
display "el_CT_2002 = " %20.6f f1892
* f1893 = ng_over_el_CT_2002; expected 0.32862578662373776
scalar f1893 = f1891/f1892
display "ng_over_el_CT_2002 = " %20.6f f1893
* f1894 = ng_DC_2002; expected 156900000.0
quietly summarize value if role == "ng_DC_2002"
assert r(N) == 1
scalar f1894 = r(mean)
display "ng_DC_2002 = " %20.6f f1894
* f1895 = el_DC_2002; expected 142800000.0
quietly summarize value if role == "el_DC_2002"
assert r(N) == 1
scalar f1895 = r(mean)
display "el_DC_2002 = " %20.6f f1895
* f1896 = ng_over_el_DC_2002; expected 1.0987394957983194
scalar f1896 = f1894/f1895
display "ng_over_el_DC_2002 = " %20.6f f1896
* f1897 = ng_DE_2002; expected 100600000.0
quietly summarize value if role == "ng_DE_2002"
assert r(N) == 1
scalar f1897 = r(mean)
display "ng_DE_2002 = " %20.6f f1897
* f1898 = el_DE_2002; expected 349800000.0
quietly summarize value if role == "el_DE_2002"
assert r(N) == 1
scalar f1898 = r(mean)
display "el_DE_2002 = " %20.6f f1898
* f1899 = ng_over_el_DE_2002; expected 0.2875929102344197
scalar f1899 = f1897/f1898
display "ng_over_el_DE_2002 = " %20.6f f1899
* f1900 = ng_FL_2002; expected 206600000.0
quietly summarize value if role == "ng_FL_2002"
assert r(N) == 1
scalar f1900 = r(mean)
display "ng_FL_2002 = " %20.6f f1900
* f1901 = el_FL_2002; expected 8823000000.0
quietly summarize value if role == "el_FL_2002"
assert r(N) == 1
scalar f1901 = r(mean)
display "el_FL_2002 = " %20.6f f1901
* f1902 = ng_over_el_FL_2002; expected 0.023416071630964524
scalar f1902 = f1900/f1901
display "ng_over_el_FL_2002 = " %20.6f f1902
* f1903 = ng_GA_2002; expected 1248900000.0
quietly summarize value if role == "ng_GA_2002"
assert r(N) == 1
scalar f1903 = r(mean)
display "ng_GA_2002 = " %20.6f f1903
* f1904 = el_GA_2002; expected 3705900000.0
quietly summarize value if role == "el_GA_2002"
assert r(N) == 1
scalar f1904 = r(mean)
display "el_GA_2002 = " %20.6f f1904
* f1905 = ng_over_el_GA_2002; expected 0.3370031571278232
scalar f1905 = f1903/f1904
display "ng_over_el_GA_2002 = " %20.6f f1905
* f1906 = ng_HI_2002; expected 12500000.0
quietly summarize value if role == "ng_HI_2002"
assert r(N) == 1
scalar f1906 = r(mean)
display "ng_HI_2002 = " %20.6f f1906
* f1907 = el_HI_2002; expected 453200000.0
quietly summarize value if role == "el_HI_2002"
assert r(N) == 1
scalar f1907 = r(mean)
display "el_HI_2002 = " %20.6f f1907
* f1908 = ng_over_el_HI_2002; expected 0.02758164165931156
scalar f1908 = f1906/f1907
display "ng_over_el_HI_2002 = " %20.6f f1908
* f1909 = ng_IA_2002; expected 506500000.0
quietly summarize value if role == "ng_IA_2002"
assert r(N) == 1
scalar f1909 = r(mean)
display "ng_IA_2002 = " %20.6f f1909
* f1910 = el_IA_2002; expected 1078900000.0
quietly summarize value if role == "el_IA_2002"
assert r(N) == 1
scalar f1910 = r(mean)
display "el_IA_2002 = " %20.6f f1910
* f1911 = ng_over_el_IA_2002; expected 0.4694596348132357
scalar f1911 = f1909/f1910
display "ng_over_el_IA_2002 = " %20.6f f1911
* f1912 = ng_ID_2002; expected 171600000.0
quietly summarize value if role == "ng_ID_2002"
assert r(N) == 1
scalar f1912 = r(mean)
display "ng_ID_2002 = " %20.6f f1912
* f1913 = el_ID_2002; expected 464900000.0
quietly summarize value if role == "el_ID_2002"
assert r(N) == 1
scalar f1913 = r(mean)
display "el_ID_2002 = " %20.6f f1913
* f1914 = ng_over_el_ID_2002; expected 0.36911163691116367
scalar f1914 = f1912/f1913
display "ng_over_el_ID_2002 = " %20.6f f1914
* f1915 = ng_IL_2002; expected 2944800000.0
quietly summarize value if role == "ng_IL_2002"
assert r(N) == 1
scalar f1915 = r(mean)
display "ng_IL_2002 = " %20.6f f1915
* f1916 = el_IL_2002; expected 3777900000.0
quietly summarize value if role == "el_IL_2002"
assert r(N) == 1
scalar f1916 = r(mean)
display "el_IL_2002 = " %20.6f f1916
* f1917 = ng_over_el_IL_2002; expected 0.7794806638608751
scalar f1917 = f1915/f1916
display "ng_over_el_IL_2002 = " %20.6f f1917
* f1918 = ng_IN_2002; expected 1204300000.0
quietly summarize value if role == "ng_IN_2002"
assert r(N) == 1
scalar f1918 = r(mean)
display "ng_IN_2002 = " %20.6f f1918
* f1919 = el_IN_2002; expected 2182600000.0
quietly summarize value if role == "el_IN_2002"
assert r(N) == 1
scalar f1919 = r(mean)
display "el_IN_2002 = " %20.6f f1919
* f1920 = ng_over_el_IN_2002; expected 0.5517731146339229
scalar f1920 = f1918/f1919
display "ng_over_el_IN_2002 = " %20.6f f1920
* f1921 = ng_KS_2002; expected 513800000.0
quietly summarize value if role == "ng_KS_2002"
assert r(N) == 1
scalar f1921 = r(mean)
display "ng_KS_2002 = " %20.6f f1921
* f1922 = el_KS_2002; expected 977000000.0
quietly summarize value if role == "el_KS_2002"
assert r(N) == 1
scalar f1922 = r(mean)
display "el_KS_2002 = " %20.6f f1922
* f1923 = ng_over_el_KS_2002; expected 0.5258955987717503
scalar f1923 = f1921/f1922
display "ng_over_el_KS_2002 = " %20.6f f1923
* f1924 = ng_KY_2002; expected 444500000.0
quietly summarize value if role == "ng_KY_2002"
assert r(N) == 1
scalar f1924 = r(mean)
display "ng_KY_2002 = " %20.6f f1924
* f1925 = el_KY_2002; expected 1431200000.0
quietly summarize value if role == "el_KY_2002"
assert r(N) == 1
scalar f1925 = r(mean)
display "el_KY_2002 = " %20.6f f1925
* f1926 = ng_over_el_KY_2002; expected 0.3105785354946898
scalar f1926 = f1924/f1925
display "ng_over_el_KY_2002 = " %20.6f f1926
* f1927 = ng_LA_2002; expected 396100000.0
quietly summarize value if role == "ng_LA_2002"
assert r(N) == 1
scalar f1927 = r(mean)
display "ng_LA_2002 = " %20.6f f1927
* f1928 = el_LA_2002; expected 2000400000.0
quietly summarize value if role == "el_LA_2002"
assert r(N) == 1
scalar f1928 = r(mean)
display "el_LA_2002 = " %20.6f f1928
* f1929 = ng_over_el_LA_2002; expected 0.19801039792041591
scalar f1929 = f1927/f1928
display "ng_over_el_LA_2002 = " %20.6f f1929
* f1930 = ng_MA_2002; expected 1098300000.0
quietly summarize value if role == "ng_MA_2002"
assert r(N) == 1
scalar f1930 = r(mean)
display "ng_MA_2002 = " %20.6f f1930
* f1931 = el_MA_2002; expected 2043200000.0
quietly summarize value if role == "el_MA_2002"
assert r(N) == 1
scalar f1931 = r(mean)
display "el_MA_2002 = " %20.6f f1931
* f1932 = ng_over_el_MA_2002; expected 0.5375391542678152
scalar f1932 = f1930/f1931
display "ng_over_el_MA_2002 = " %20.6f f1932
* f1933 = ng_MD_2002; expected 770000000.0
quietly summarize value if role == "ng_MD_2002"
assert r(N) == 1
scalar f1933 = r(mean)
display "ng_MD_2002 = " %20.6f f1933
* f1934 = el_MD_2002; expected 1973000000.0
quietly summarize value if role == "el_MD_2002"
assert r(N) == 1
scalar f1934 = r(mean)
display "el_MD_2002 = " %20.6f f1934
* f1935 = ng_over_el_MD_2002; expected 0.3902686264571718
scalar f1935 = f1933/f1934
display "ng_over_el_MD_2002 = " %20.6f f1935
* f1936 = ng_ME_2002; expected 12400000.0
quietly summarize value if role == "ng_ME_2002"
assert r(N) == 1
scalar f1936 = r(mean)
display "ng_ME_2002 = " %20.6f f1936
* f1937 = el_ME_2002; expected 515200000.0
quietly summarize value if role == "el_ME_2002"
assert r(N) == 1
scalar f1937 = r(mean)
display "el_ME_2002 = " %20.6f f1937
* f1938 = ng_over_el_ME_2002; expected 0.02406832298136646
scalar f1938 = f1936/f1937
display "ng_over_el_ME_2002 = " %20.6f f1938
* f1939 = ng_MI_2002; expected 2324300000.0
quietly summarize value if role == "ng_MI_2002"
assert r(N) == 1
scalar f1939 = r(mean)
display "ng_MI_2002 = " %20.6f f1939
* f1940 = el_MI_2002; expected 2844600000.0
quietly summarize value if role == "el_MI_2002"
assert r(N) == 1
scalar f1940 = r(mean)
display "el_MI_2002 = " %20.6f f1940
* f1941 = ng_over_el_MI_2002; expected 0.817092034029389
scalar f1941 = f1939/f1940
display "ng_over_el_MI_2002 = " %20.6f f1941
* f1942 = ng_MN_2002; expected 893800000.0
quietly summarize value if role == "ng_MN_2002"
assert r(N) == 1
scalar f1942 = r(mean)
display "ng_MN_2002 = " %20.6f f1942
* f1943 = el_MN_2002; expected 1531500000.0
quietly summarize value if role == "el_MN_2002"
assert r(N) == 1
scalar f1943 = r(mean)
display "el_MN_2002 = " %20.6f f1943
* f1944 = ng_over_el_MN_2002; expected 0.5836108390466862
scalar f1944 = f1942/f1943
display "ng_over_el_MN_2002 = " %20.6f f1944
* f1945 = ng_MO_2002; expected 913500000.0
quietly summarize value if role == "ng_MO_2002"
assert r(N) == 1
scalar f1945 = r(mean)
display "ng_MO_2002 = " %20.6f f1945
* f1946 = el_MO_2002; expected 2238100000.0
quietly summarize value if role == "el_MO_2002"
assert r(N) == 1
scalar f1946 = r(mean)
display "el_MO_2002 = " %20.6f f1946
* f1947 = ng_over_el_MO_2002; expected 0.4081587060453063
scalar f1947 = f1945/f1946
display "ng_over_el_MO_2002 = " %20.6f f1947
* f1948 = ng_MS_2002; expected 205300000.0
quietly summarize value if role == "ng_MS_2002"
assert r(N) == 1
scalar f1948 = r(mean)
display "ng_MS_2002 = " %20.6f f1948
* f1949 = el_MS_2002; expected 1299100000.0
quietly summarize value if role == "el_MS_2002"
assert r(N) == 1
scalar f1949 = r(mean)
display "el_MS_2002 = " %20.6f f1949
* f1950 = ng_over_el_MS_2002; expected 0.15803248402740358
scalar f1950 = f1948/f1949
display "ng_over_el_MS_2002 = " %20.6f f1950
* f1951 = ng_MT_2002; expected 115100000.0
quietly summarize value if role == "ng_MT_2002"
assert r(N) == 1
scalar f1951 = r(mean)
display "ng_MT_2002 = " %20.6f f1951
* f1952 = el_MT_2002; expected 291400000.0
quietly summarize value if role == "el_MT_2002"
assert r(N) == 1
scalar f1952 = r(mean)
display "el_MT_2002 = " %20.6f f1952
* f1953 = ng_over_el_MT_2002; expected 0.39498970487302676
scalar f1953 = f1951/f1952
display "ng_over_el_MT_2002 = " %20.6f f1953
* f1954 = ng_NC_2002; expected 551900000.0
quietly summarize value if role == "ng_NC_2002"
assert r(N) == 1
scalar f1954 = r(mean)
display "ng_NC_2002 = " %20.6f f1954
* f1955 = el_NC_2002; expected 4085400000.0
quietly summarize value if role == "el_NC_2002"
assert r(N) == 1
scalar f1955 = r(mean)
display "el_NC_2002 = " %20.6f f1955
* f1956 = ng_over_el_NC_2002; expected 0.1350908111812797
scalar f1956 = f1954/f1955
display "ng_over_el_NC_2002 = " %20.6f f1956
* f1957 = ng_ND_2002; expected 60300000.0
quietly summarize value if role == "ng_ND_2002"
assert r(N) == 1
scalar f1957 = r(mean)
display "ng_ND_2002 = " %20.6f f1957
* f1958 = el_ND_2002; expected 234100000.0
quietly summarize value if role == "el_ND_2002"
assert r(N) == 1
scalar f1958 = r(mean)
display "el_ND_2002 = " %20.6f f1958
* f1959 = ng_over_el_ND_2002; expected 0.2575822298163178
scalar f1959 = f1957/f1958
display "ng_over_el_ND_2002 = " %20.6f f1959
* f1960 = ng_NE_2002; expected 270800000.0
quietly summarize value if role == "ng_NE_2002"
assert r(N) == 1
scalar f1960 = r(mean)
display "ng_NE_2002 = " %20.6f f1960
* f1961 = el_NE_2002; expected 602900000.0
quietly summarize value if role == "el_NE_2002"
assert r(N) == 1
scalar f1961 = r(mean)
display "el_NE_2002 = " %20.6f f1961
* f1962 = ng_over_el_NE_2002; expected 0.44916238182119755
scalar f1962 = f1960/f1961
display "ng_over_el_NE_2002 = " %20.6f f1962
* f1963 = ng_NH_2002; expected 69800000.0
quietly summarize value if role == "ng_NH_2002"
assert r(N) == 1
scalar f1963 = r(mean)
display "ng_NH_2002 = " %20.6f f1963
* f1964 = el_NH_2002; expected 476000000.0
quietly summarize value if role == "el_NH_2002"
assert r(N) == 1
scalar f1964 = r(mean)
display "el_NH_2002 = " %20.6f f1964
* f1965 = ng_over_el_NH_2002; expected 0.14663865546218488
scalar f1965 = f1963/f1964
display "ng_over_el_NH_2002 = " %20.6f f1965
* f1966 = ng_NJ_2002; expected 1517100000.0
quietly summarize value if role == "ng_NJ_2002"
assert r(N) == 1
scalar f1966 = r(mean)
display "ng_NJ_2002 = " %20.6f f1966
* f1967 = el_NJ_2002; expected 2820500000.0
quietly summarize value if role == "el_NJ_2002"
assert r(N) == 1
scalar f1967 = r(mean)
display "el_NJ_2002 = " %20.6f f1967
* f1968 = ng_over_el_NJ_2002; expected 0.5378833540152456
scalar f1968 = f1966/f1967
display "ng_over_el_NJ_2002 = " %20.6f f1968
* f1969 = ng_NM_2002; expected 205300000.0
quietly summarize value if role == "ng_NM_2002"
assert r(N) == 1
scalar f1969 = r(mean)
display "ng_NM_2002 = " %20.6f f1969
* f1970 = el_NM_2002; expected 445400000.0
quietly summarize value if role == "el_NM_2002"
assert r(N) == 1
scalar f1970 = r(mean)
display "el_NM_2002 = " %20.6f f1970
* f1971 = ng_over_el_NM_2002; expected 0.46093399191737766
scalar f1971 = f1969/f1970
display "ng_over_el_NM_2002 = " %20.6f f1971
* f1972 = ng_NV_2002; expected 310000000.0
quietly summarize value if role == "ng_NV_2002"
assert r(N) == 1
scalar f1972 = r(mean)
display "ng_NV_2002 = " %20.6f f1972
* f1973 = el_NV_2002; expected 914600000.0
quietly summarize value if role == "el_NV_2002"
assert r(N) == 1
scalar f1973 = r(mean)
display "el_NV_2002 = " %20.6f f1973
* f1974 = ng_over_el_NV_2002; expected 0.3389459873168598
scalar f1974 = f1972/f1973
display "ng_over_el_NV_2002 = " %20.6f f1974
* f1975 = ng_NY_2002; expected 3640700000.0
quietly summarize value if role == "ng_NY_2002"
assert r(N) == 1
scalar f1975 = r(mean)
display "ng_NY_2002 = " %20.6f f1975
* f1976 = el_NY_2002; expected 6294500000.0
quietly summarize value if role == "el_NY_2002"
assert r(N) == 1
scalar f1976 = r(mean)
display "el_NY_2002 = " %20.6f f1976
* f1977 = ng_over_el_NY_2002; expected 0.578393835888474
scalar f1977 = f1975/f1976
display "ng_over_el_NY_2002 = " %20.6f f1977
* f1978 = ng_OH_2002; expected 2445200000.0
quietly summarize value if role == "ng_OH_2002"
assert r(N) == 1
scalar f1978 = r(mean)
display "ng_OH_2002 = " %20.6f f1978
* f1979 = el_OH_2002; expected 4193300000.0
quietly summarize value if role == "el_OH_2002"
assert r(N) == 1
scalar f1979 = r(mean)
display "el_OH_2002 = " %20.6f f1979
* f1980 = ng_over_el_OH_2002; expected 0.583120692533327
scalar f1980 = f1978/f1979
display "ng_over_el_OH_2002 = " %20.6f f1980
* f1981 = ng_OK_2002; expected 522500000.0
quietly summarize value if role == "ng_OK_2002"
assert r(N) == 1
scalar f1981 = r(mean)
display "ng_OK_2002 = " %20.6f f1981
* f1982 = el_OK_2002; expected 1340800000.0
quietly summarize value if role == "el_OK_2002"
assert r(N) == 1
scalar f1982 = r(mean)
display "el_OK_2002 = " %20.6f f1982
* f1983 = ng_over_el_OK_2002; expected 0.38969272076372313
scalar f1983 = f1981/f1982
display "ng_over_el_OK_2002 = " %20.6f f1983
* f1984 = ng_OR_2002; expected 409600000.0
quietly summarize value if role == "ng_OR_2002"
assert r(N) == 1
scalar f1984 = r(mean)
display "ng_OR_2002 = " %20.6f f1984
* f1985 = el_OR_2002; expected 1249000000.0
quietly summarize value if role == "el_OR_2002"
assert r(N) == 1
scalar f1985 = r(mean)
display "el_OR_2002 = " %20.6f f1985
* f1986 = ng_over_el_OR_2002; expected 0.3279423538831065
scalar f1986 = f1984/f1985
display "ng_over_el_OR_2002 = " %20.6f f1986
* f1987 = ng_PA_2002; expected 2262100000.0
quietly summarize value if role == "ng_PA_2002"
assert r(N) == 1
scalar f1987 = r(mean)
display "ng_PA_2002 = " %20.6f f1987
* f1988 = el_PA_2002; expected 4747400000.0
quietly summarize value if role == "el_PA_2002"
assert r(N) == 1
scalar f1988 = r(mean)
display "el_PA_2002 = " %20.6f f1988
* f1989 = ng_over_el_PA_2002; expected 0.4764923958377217
scalar f1989 = f1987/f1988
display "ng_over_el_PA_2002 = " %20.6f f1989
* f1990 = ng_RI_2002; expected 207200000.0
quietly summarize value if role == "ng_RI_2002"
assert r(N) == 1
scalar f1990 = r(mean)
display "ng_RI_2002 = " %20.6f f1990
* f1991 = el_RI_2002; expected 288700000.0
quietly summarize value if role == "el_RI_2002"
assert r(N) == 1
scalar f1991 = r(mean)
display "el_RI_2002 = " %20.6f f1991
* f1992 = ng_over_el_RI_2002; expected 0.7177000346380326
scalar f1992 = f1990/f1991
display "ng_over_el_RI_2002 = " %20.6f f1992
* f1993 = ng_SC_2002; expected 268800000.0
quietly summarize value if role == "ng_SC_2002"
assert r(N) == 1
scalar f1993 = r(mean)
display "ng_SC_2002 = " %20.6f f1993
* f1994 = el_SC_2002; expected 2069000000.0
quietly summarize value if role == "el_SC_2002"
assert r(N) == 1
scalar f1994 = r(mean)
display "el_SC_2002 = " %20.6f f1994
* f1995 = ng_over_el_SC_2002; expected 0.12991783470275495
scalar f1995 = f1993/f1994
display "ng_over_el_SC_2002 = " %20.6f f1995
* f1996 = ng_SD_2002; expected 89400000.0
quietly summarize value if role == "ng_SD_2002"
assert r(N) == 1
scalar f1996 = r(mean)
display "ng_SD_2002 = " %20.6f f1996
* f1997 = el_SD_2002; expected 276300000.0
quietly summarize value if role == "el_SD_2002"
assert r(N) == 1
scalar f1997 = r(mean)
display "el_SD_2002 = " %20.6f f1997
* f1998 = ng_over_el_SD_2002; expected 0.32356134636264927
scalar f1998 = f1996/f1997
display "ng_over_el_SD_2002 = " %20.6f f1998
* f1999 = ng_TN_2002; expected 565000000.0
quietly summarize value if role == "ng_TN_2002"
assert r(N) == 1
scalar f1999 = r(mean)
display "ng_TN_2002 = " %20.6f f1999
* f2000 = el_TN_2002; expected 2483300000.0
quietly summarize value if role == "el_TN_2002"
assert r(N) == 1
scalar f2000 = r(mean)
display "el_TN_2002 = " %20.6f f2000
* f2001 = ng_over_el_TN_2002; expected 0.2275198324809729
scalar f2001 = f1999/f2000
display "ng_over_el_TN_2002 = " %20.6f f2001
* f2002 = ng_TX_2002; expected 1530500000.0
quietly summarize value if role == "ng_TX_2002"
assert r(N) == 1
scalar f2002 = r(mean)
display "ng_TX_2002 = " %20.6f f2002
* f2003 = el_TX_2002; expected 9778300000.0
quietly summarize value if role == "el_TX_2002"
assert r(N) == 1
scalar f2003 = r(mean)
display "el_TX_2002 = " %20.6f f2003
* f2004 = ng_over_el_TX_2002; expected 0.1565200494973564
scalar f2004 = f2002/f2003
display "ng_over_el_TX_2002 = " %20.6f f2004
* f2005 = ng_UT_2002; expected 379600000.0
quietly summarize value if role == "ng_UT_2002"
assert r(N) == 1
scalar f2005 = r(mean)
display "ng_UT_2002 = " %20.6f f2005
* f2006 = el_UT_2002; expected 471300000.0
quietly summarize value if role == "el_UT_2002"
assert r(N) == 1
scalar f2006 = r(mean)
display "el_UT_2002 = " %20.6f f2006
* f2007 = ng_over_el_UT_2002; expected 0.8054317844260556
scalar f2007 = f2005/f2006
display "ng_over_el_UT_2002 = " %20.6f f2007
* f2008 = ng_VA_2002; expected 738200000.0
quietly summarize value if role == "ng_VA_2002"
assert r(N) == 1
scalar f2008 = r(mean)
display "ng_VA_2002 = " %20.6f f2008
* f2009 = el_VA_2002; expected 3144100000.0
quietly summarize value if role == "el_VA_2002"
assert r(N) == 1
scalar f2009 = r(mean)
display "el_VA_2002 = " %20.6f f2009
* f2010 = ng_over_el_VA_2002; expected 0.23478896981648167
scalar f2010 = f2008/f2009
display "ng_over_el_VA_2002 = " %20.6f f2010
* f2011 = ng_VT_2002; expected 28700000.0
quietly summarize value if role == "ng_VT_2002"
assert r(N) == 1
scalar f2011 = r(mean)
display "ng_VT_2002 = " %20.6f f2011
* f2012 = el_VT_2002; expected 261500000.0
quietly summarize value if role == "el_VT_2002"
assert r(N) == 1
scalar f2012 = r(mean)
display "el_VT_2002 = " %20.6f f2012
* f2013 = ng_over_el_VT_2002; expected 0.10975143403441683
scalar f2013 = f2011/f2012
display "ng_over_el_VT_2002 = " %20.6f f2013
* f2014 = ng_WA_2002; expected 684300000.0
quietly summarize value if role == "ng_WA_2002"
assert r(N) == 1
scalar f2014 = r(mean)
display "ng_WA_2002 = " %20.6f f2014
* f2015 = el_WA_2002; expected 2017800000.0
quietly summarize value if role == "el_WA_2002"
assert r(N) == 1
scalar f2015 = r(mean)
display "el_WA_2002 = " %20.6f f2015
* f2016 = ng_over_el_WA_2002; expected 0.3391317276241451
scalar f2016 = f2014/f2015
display "ng_over_el_WA_2002 = " %20.6f f2016
* f2017 = ng_WI_2002; expected 1008700000.0
quietly summarize value if role == "ng_WI_2002"
assert r(N) == 1
scalar f2017 = r(mean)
display "ng_WI_2002 = " %20.6f f2017
* f2018 = el_WI_2002; expected 1764600000.0
quietly summarize value if role == "el_WI_2002"
assert r(N) == 1
scalar f2018 = r(mean)
display "el_WI_2002 = " %20.6f f2018
* f2019 = ng_over_el_WI_2002; expected 0.5716309645245381
scalar f2019 = f2017/f2018
display "ng_over_el_WI_2002 = " %20.6f f2019
* f2020 = ng_WV_2002; expected 259900000.0
quietly summarize value if role == "ng_WV_2002"
assert r(N) == 1
scalar f2020 = r(mean)
display "ng_WV_2002 = " %20.6f f2020
* f2021 = el_WV_2002; expected 651200000.0
quietly summarize value if role == "el_WV_2002"
assert r(N) == 1
scalar f2021 = r(mean)
display "el_WV_2002 = " %20.6f f2021
* f2022 = ng_over_el_WV_2002; expected 0.3991093366093366
scalar f2022 = f2020/f2021
display "ng_over_el_WV_2002 = " %20.6f f2022
* f2023 = ng_WY_2002; expected 81000000.0
quietly summarize value if role == "ng_WY_2002"
assert r(N) == 1
scalar f2023 = r(mean)
display "ng_WY_2002 = " %20.6f f2023
* f2024 = el_WY_2002; expected 155600000.0
quietly summarize value if role == "el_WY_2002"
assert r(N) == 1
scalar f2024 = r(mean)
display "el_WY_2002 = " %20.6f f2024
* f2025 = ng_over_el_WY_2002; expected 0.5205655526992288
scalar f2025 = f2023/f2024
display "ng_over_el_WY_2002 = " %20.6f f2025
* f2026 = ng_US_2002; expected 38490200000.0
quietly summarize value if role == "ng_US_2002"
assert r(N) == 1
scalar f2026 = r(mean)
display "ng_US_2002 = " %20.6f f2026
* f2027 = el_US_2002; expected 106833600000.0
quietly summarize value if role == "el_US_2002"
assert r(N) == 1
scalar f2027 = r(mean)
display "el_US_2002 = " %20.6f f2027
* f2028 = ng_over_el_US_2002; expected 0.36028178400802746
scalar f2028 = f2026/f2027
display "ng_over_el_US_2002 = " %20.6f f2028
* f2029 = ng_AK_2003; expected 74000000.0
quietly summarize value if role == "ng_AK_2003"
assert r(N) == 1
scalar f2029 = r(mean)
display "ng_AK_2003 = " %20.6f f2029
* f2030 = el_AK_2003; expected 238100000.0
quietly summarize value if role == "el_AK_2003"
assert r(N) == 1
scalar f2030 = r(mean)
display "el_AK_2003 = " %20.6f f2030
* f2031 = ng_over_el_AK_2003; expected 0.3107937841243175
scalar f2031 = f2029/f2030
display "ng_over_el_AK_2003 = " %20.6f f2031
* f2032 = ng_AL_2003; expected 550500000.0
quietly summarize value if role == "ng_AL_2003"
assert r(N) == 1
scalar f2032 = r(mean)
display "ng_AL_2003 = " %20.6f f2032
* f2033 = el_AL_2003; expected 2175000000.0
quietly summarize value if role == "el_AL_2003"
assert r(N) == 1
scalar f2033 = r(mean)
display "el_AL_2003 = " %20.6f f2033
* f2034 = ng_over_el_AL_2003; expected 0.25310344827586206
scalar f2034 = f2032/f2033
display "ng_over_el_AL_2003 = " %20.6f f2034
* f2035 = ng_AR_2003; expected 392500000.0
quietly summarize value if role == "ng_AR_2003"
assert r(N) == 1
scalar f2035 = r(mean)
display "ng_AR_2003 = " %20.6f f2035
* f2036 = el_AR_2003; expected 1129800000.0
quietly summarize value if role == "el_AR_2003"
assert r(N) == 1
scalar f2036 = r(mean)
display "el_AR_2003 = " %20.6f f2036
* f2037 = ng_over_el_AR_2003; expected 0.3474066206408214
scalar f2037 = f2035/f2036
display "ng_over_el_AR_2003 = " %20.6f f2037
* f2038 = ng_AZ_2003; expected 405000000.0
quietly summarize value if role == "ng_AZ_2003"
assert r(N) == 1
scalar f2038 = r(mean)
display "ng_AZ_2003 = " %20.6f f2038
* f2039 = el_AZ_2003; expected 2315700000.0
quietly summarize value if role == "el_AZ_2003"
assert r(N) == 1
scalar f2039 = r(mean)
display "el_AZ_2003 = " %20.6f f2039
* f2040 = ng_over_el_AZ_2003; expected 0.1748931208705791
scalar f2040 = f2038/f2039
display "ng_over_el_AZ_2003 = " %20.6f f2040
* f2041 = ng_CA_2003; expected 4546300000.0
quietly summarize value if role == "ng_CA_2003"
assert r(N) == 1
scalar f2041 = r(mean)
display "ng_CA_2003 = " %20.6f f2041
* f2042 = el_CA_2003; expected 10141600000.0
quietly summarize value if role == "el_CA_2003"
assert r(N) == 1
scalar f2042 = r(mean)
display "el_CA_2003 = " %20.6f f2042
* f2043 = ng_over_el_CA_2003; expected 0.44828232231600534
scalar f2043 = f2041/f2042
display "ng_over_el_CA_2003 = " %20.6f f2043
* f2044 = ng_CO_2003; expected 821100000.0
quietly summarize value if role == "ng_CO_2003"
assert r(N) == 1
scalar f2044 = r(mean)
display "ng_CO_2003 = " %20.6f f2044
* f2045 = el_CO_2003; expected 1280500000.0
quietly summarize value if role == "el_CO_2003"
assert r(N) == 1
scalar f2045 = r(mean)
display "el_CO_2003 = " %20.6f f2045
* f2046 = ng_over_el_CO_2003; expected 0.6412338930105428
scalar f2046 = f2044/f2045
display "ng_over_el_CO_2003 = " %20.6f f2046
* f2047 = ng_CT_2003; expected 582700000.0
quietly summarize value if role == "ng_CT_2003"
assert r(N) == 1
scalar f2047 = r(mean)
display "ng_CT_2003 = " %20.6f f2047
* f2048 = el_CT_2003; expected 1491100000.0
quietly summarize value if role == "el_CT_2003"
assert r(N) == 1
scalar f2048 = r(mean)
display "el_CT_2003 = " %20.6f f2048
* f2049 = ng_over_el_CT_2003; expected 0.39078532626919726
scalar f2049 = f2047/f2048
display "ng_over_el_CT_2003 = " %20.6f f2049
* f2050 = ng_DC_2003; expected 201400000.0
quietly summarize value if role == "ng_DC_2003"
assert r(N) == 1
scalar f2050 = r(mean)
display "ng_DC_2003 = " %20.6f f2050
* f2051 = el_DC_2003; expected 137600000.0
quietly summarize value if role == "el_DC_2003"
assert r(N) == 1
scalar f2051 = r(mean)
display "el_DC_2003 = " %20.6f f2051
* f2052 = ng_over_el_DC_2003; expected 1.4636627906976745
scalar f2052 = f2050/f2051
display "ng_over_el_DC_2003 = " %20.6f f2052
* f2053 = ng_DE_2003; expected 113400000.0
quietly summarize value if role == "ng_DE_2003"
assert r(N) == 1
scalar f2053 = r(mean)
display "ng_DE_2003 = " %20.6f f2053
* f2054 = el_DE_2003; expected 360000000.0
quietly summarize value if role == "el_DE_2003"
assert r(N) == 1
scalar f2054 = r(mean)
display "el_DE_2003 = " %20.6f f2054
* f2055 = ng_over_el_DE_2003; expected 0.315
scalar f2055 = f2053/f2054
display "ng_over_el_DE_2003 = " %20.6f f2055
* f2056 = ng_FL_2003; expected 256500000.0
quietly summarize value if role == "ng_FL_2003"
assert r(N) == 1
scalar f2056 = r(mean)
display "ng_FL_2003 = " %20.6f f2056
* f2057 = el_FL_2003; expected 9636100000.0
quietly summarize value if role == "el_FL_2003"
assert r(N) == 1
scalar f2057 = r(mean)
display "el_FL_2003 = " %20.6f f2057
* f2058 = ng_over_el_FL_2003; expected 0.0266186527744627
scalar f2058 = f2056/f2057
display "ng_over_el_FL_2003 = " %20.6f f2058
* f2059 = ng_GA_2003; expected 1540700000.0
quietly summarize value if role == "ng_GA_2003"
assert r(N) == 1
scalar f2059 = r(mean)
display "ng_GA_2003 = " %20.6f f2059
* f2060 = el_GA_2003; expected 3710700000.0
quietly summarize value if role == "el_GA_2003"
assert r(N) == 1
scalar f2060 = r(mean)
display "el_GA_2003 = " %20.6f f2060
* f2061 = ng_over_el_GA_2003; expected 0.4152046783625731
scalar f2061 = f2059/f2060
display "ng_over_el_GA_2003 = " %20.6f f2061
* f2062 = ng_HI_2003; expected 14600000.0
quietly summarize value if role == "ng_HI_2003"
assert r(N) == 1
scalar f2062 = r(mean)
display "ng_HI_2003 = " %20.6f f2062
* f2063 = el_HI_2003; expected 506600000.0
quietly summarize value if role == "el_HI_2003"
assert r(N) == 1
scalar f2063 = r(mean)
display "el_HI_2003 = " %20.6f f2063
* f2064 = ng_over_el_HI_2003; expected 0.02881958152388472
scalar f2064 = f2062/f2063
display "ng_over_el_HI_2003 = " %20.6f f2064
* f2065 = ng_IA_2003; expected 676600000.0
quietly summarize value if role == "ng_IA_2003"
assert r(N) == 1
scalar f2065 = r(mean)
display "ng_IA_2003 = " %20.6f f2065
* f2066 = el_IA_2003; expected 1094000000.0
quietly summarize value if role == "el_IA_2003"
assert r(N) == 1
scalar f2066 = r(mean)
display "el_IA_2003 = " %20.6f f2066
* f2067 = ng_over_el_IA_2003; expected 0.6184643510054845
scalar f2067 = f2065/f2066
display "ng_over_el_IA_2003 = " %20.6f f2067
* f2068 = ng_ID_2003; expected 143800000.0
quietly summarize value if role == "ng_ID_2003"
assert r(N) == 1
scalar f2068 = r(mean)
display "ng_ID_2003 = " %20.6f f2068
* f2069 = el_ID_2003; expected 442600000.0
quietly summarize value if role == "el_ID_2003"
assert r(N) == 1
scalar f2069 = r(mean)
display "el_ID_2003 = " %20.6f f2069
* f2070 = ng_over_el_ID_2003; expected 0.324898328061455
scalar f2070 = f2068/f2069
display "ng_over_el_ID_2003 = " %20.6f f2070
* f2071 = ng_IL_2003; expected 4095400000.0
quietly summarize value if role == "ng_IL_2003"
assert r(N) == 1
scalar f2071 = r(mean)
display "ng_IL_2003 = " %20.6f f2071
* f2072 = el_IL_2003; expected 3615800000.0
quietly summarize value if role == "el_IL_2003"
assert r(N) == 1
scalar f2072 = r(mean)
display "el_IL_2003 = " %20.6f f2072
* f2073 = ng_over_el_IL_2003; expected 1.1326400796504232
scalar f2073 = f2071/f2072
display "ng_over_el_IL_2003 = " %20.6f f2073
* f2074 = ng_IN_2003; expected 1479100000.0
quietly summarize value if role == "ng_IN_2003"
assert r(N) == 1
scalar f2074 = r(mean)
display "ng_IN_2003 = " %20.6f f2074
* f2075 = el_IN_2003; expected 2162200000.0
quietly summarize value if role == "el_IN_2003"
assert r(N) == 1
scalar f2075 = r(mean)
display "el_IN_2003 = " %20.6f f2075
* f2076 = ng_over_el_IN_2003; expected 0.6840717787438719
scalar f2076 = f2074/f2075
display "ng_over_el_IN_2003 = " %20.6f f2076
* f2077 = ng_KS_2003; expected 629800000.0
quietly summarize value if role == "ng_KS_2003"
assert r(N) == 1
scalar f2077 = r(mean)
display "ng_KS_2003 = " %20.6f f2077
* f2078 = el_KS_2003; expected 971000000.0
quietly summarize value if role == "el_KS_2003"
assert r(N) == 1
scalar f2078 = r(mean)
display "el_KS_2003 = " %20.6f f2078
* f2079 = ng_over_el_KS_2003; expected 0.6486096807415036
scalar f2079 = f2077/f2078
display "ng_over_el_KS_2003 = " %20.6f f2079
* f2080 = ng_KY_2003; expected 567500000.0
quietly summarize value if role == "ng_KY_2003"
assert r(N) == 1
scalar f2080 = r(mean)
display "ng_KY_2003 = " %20.6f f2080
* f2081 = el_KY_2003; expected 1435000000.0
quietly summarize value if role == "el_KY_2003"
assert r(N) == 1
scalar f2081 = r(mean)
display "el_KY_2003 = " %20.6f f2081
* f2082 = ng_over_el_KY_2003; expected 0.39547038327526135
scalar f2082 = f2080/f2081
display "ng_over_el_KY_2003 = " %20.6f f2082
* f2083 = ng_LA_2003; expected 487000000.0
quietly summarize value if role == "ng_LA_2003"
assert r(N) == 1
scalar f2083 = r(mean)
display "ng_LA_2003 = " %20.6f f2083
* f2084 = el_LA_2003; expected 2240700000.0
quietly summarize value if role == "el_LA_2003"
assert r(N) == 1
scalar f2084 = r(mean)
display "el_LA_2003 = " %20.6f f2084
* f2085 = ng_over_el_LA_2003; expected 0.2173427946623823
scalar f2085 = f2083/f2084
display "ng_over_el_LA_2003 = " %20.6f f2085
* f2086 = ng_MA_2003; expected 1576000000.0
quietly summarize value if role == "ng_MA_2003"
assert r(N) == 1
scalar f2086 = r(mean)
display "ng_MA_2003 = " %20.6f f2086
* f2087 = el_MA_2003; expected 2271900000.0
quietly summarize value if role == "el_MA_2003"
assert r(N) == 1
scalar f2087 = r(mean)
display "el_MA_2003 = " %20.6f f2087
* f2088 = ng_over_el_MA_2003; expected 0.693692504071482
scalar f2088 = f2086/f2087
display "ng_over_el_MA_2003 = " %20.6f f2088
* f2089 = ng_MD_2003; expected 998300000.0
quietly summarize value if role == "ng_MD_2003"
assert r(N) == 1
scalar f2089 = r(mean)
display "ng_MD_2003 = " %20.6f f2089
* f2090 = el_MD_2003; expected 2060500000.0
quietly summarize value if role == "el_MD_2003"
assert r(N) == 1
scalar f2090 = r(mean)
display "el_MD_2003 = " %20.6f f2090
* f2091 = ng_over_el_MD_2003; expected 0.484494054841058
scalar f2091 = f2089/f2090
display "ng_over_el_MD_2003 = " %20.6f f2091
* f2092 = ng_ME_2003; expected 15500000.0
quietly summarize value if role == "ng_ME_2003"
assert r(N) == 1
scalar f2092 = r(mean)
display "ng_ME_2003 = " %20.6f f2092
* f2093 = el_ME_2003; expected 521900000.0
quietly summarize value if role == "el_ME_2003"
assert r(N) == 1
scalar f2093 = r(mean)
display "el_ME_2003 = " %20.6f f2093
* f2094 = ng_over_el_ME_2003; expected 0.02969917608737306
scalar f2094 = f2092/f2093
display "ng_over_el_ME_2003 = " %20.6f f2094
* f2095 = ng_MI_2003; expected 2818500000.0
quietly summarize value if role == "ng_MI_2003"
assert r(N) == 1
scalar f2095 = r(mean)
display "ng_MI_2003 = " %20.6f f2095
* f2096 = el_MI_2003; expected 2813100000.0
quietly summarize value if role == "el_MI_2003"
assert r(N) == 1
scalar f2096 = r(mean)
display "el_MI_2003 = " %20.6f f2096
* f2097 = ng_over_el_MI_2003; expected 1.0019195904873628
scalar f2097 = f2095/f2096
display "ng_over_el_MI_2003 = " %20.6f f2097
* f2098 = ng_MN_2003; expected 1183600000.0
quietly summarize value if role == "ng_MN_2003"
assert r(N) == 1
scalar f2098 = r(mean)
display "ng_MN_2003 = " %20.6f f2098
* f2099 = el_MN_2003; expected 1579100000.0
quietly summarize value if role == "el_MN_2003"
assert r(N) == 1
scalar f2099 = r(mean)
display "el_MN_2003 = " %20.6f f2099
* f2100 = ng_over_el_MN_2003; expected 0.7495408777151542
scalar f2100 = f2098/f2099
display "ng_over_el_MN_2003 = " %20.6f f2100
* f2101 = ng_MO_2003; expected 1087100000.0
quietly summarize value if role == "ng_MO_2003"
assert r(N) == 1
scalar f2101 = r(mean)
display "ng_MO_2003 = " %20.6f f2101
* f2102 = el_MO_2003; expected 2186000000.0
quietly summarize value if role == "el_MO_2003"
assert r(N) == 1
scalar f2102 = r(mean)
display "el_MO_2003 = " %20.6f f2102
* f2103 = ng_over_el_MO_2003; expected 0.49730100640439157
scalar f2103 = f2101/f2102
display "ng_over_el_MO_2003 = " %20.6f f2103
* f2104 = ng_MS_2003; expected 259000000.0
quietly summarize value if role == "ng_MS_2003"
assert r(N) == 1
scalar f2104 = r(mean)
display "ng_MS_2003 = " %20.6f f2104
* f2105 = el_MS_2003; expected 1342600000.0
quietly summarize value if role == "el_MS_2003"
assert r(N) == 1
scalar f2105 = r(mean)
display "el_MS_2003 = " %20.6f f2105
* f2106 = ng_over_el_MS_2003; expected 0.19290928050052136
scalar f2106 = f2104/f2105
display "ng_over_el_MS_2003 = " %20.6f f2106
* f2107 = ng_MT_2003; expected 144700000.0
quietly summarize value if role == "ng_MT_2003"
assert r(N) == 1
scalar f2107 = r(mean)
display "ng_MT_2003 = " %20.6f f2107
* f2108 = el_MT_2003; expected 311300000.0
quietly summarize value if role == "el_MT_2003"
assert r(N) == 1
scalar f2108 = r(mean)
display "el_MT_2003 = " %20.6f f2108
* f2109 = ng_over_el_MT_2003; expected 0.4648249277224542
scalar f2109 = f2107/f2108
display "ng_over_el_MT_2003 = " %20.6f f2109
* f2110 = ng_NC_2003; expected 750900000.0
quietly summarize value if role == "ng_NC_2003"
assert r(N) == 1
scalar f2110 = r(mean)
display "ng_NC_2003 = " %20.6f f2110
* f2111 = el_NC_2003; expected 4106300000.0
quietly summarize value if role == "el_NC_2003"
assert r(N) == 1
scalar f2111 = r(mean)
display "el_NC_2003 = " %20.6f f2111
* f2112 = ng_over_el_NC_2003; expected 0.18286535323770792
scalar f2112 = f2110/f2111
display "ng_over_el_NC_2003 = " %20.6f f2112
* f2113 = ng_ND_2003; expected 86100000.0
quietly summarize value if role == "ng_ND_2003"
assert r(N) == 1
scalar f2113 = r(mean)
display "ng_ND_2003 = " %20.6f f2113
* f2114 = el_ND_2003; expected 240600000.0
quietly summarize value if role == "el_ND_2003"
assert r(N) == 1
scalar f2114 = r(mean)
display "el_ND_2003 = " %20.6f f2114
* f2115 = ng_over_el_ND_2003; expected 0.35785536159601
scalar f2115 = f2113/f2114
display "ng_over_el_ND_2003 = " %20.6f f2115
* f2116 = ng_NE_2003; expected 330300000.0
quietly summarize value if role == "ng_NE_2003"
assert r(N) == 1
scalar f2116 = r(mean)
display "ng_NE_2003 = " %20.6f f2116
* f2117 = el_NE_2003; expected 607800000.0
quietly summarize value if role == "el_NE_2003"
assert r(N) == 1
scalar f2117 = r(mean)
display "el_NE_2003 = " %20.6f f2117
* f2118 = ng_over_el_NE_2003; expected 0.5434353405725567
scalar f2118 = f2116/f2117
display "ng_over_el_NE_2003 = " %20.6f f2118
* f2119 = ng_NH_2003; expected 90800000.0
quietly summarize value if role == "ng_NH_2003"
assert r(N) == 1
scalar f2119 = r(mean)
display "ng_NH_2003 = " %20.6f f2119
* f2120 = el_NH_2003; expected 509400000.0
quietly summarize value if role == "el_NH_2003"
assert r(N) == 1
scalar f2120 = r(mean)
display "el_NH_2003 = " %20.6f f2120
* f2121 = ng_over_el_NH_2003; expected 0.17824892029839026
scalar f2121 = f2119/f2120
display "ng_over_el_NH_2003 = " %20.6f f2121
* f2122 = ng_NJ_2003; expected 2074400000.0
quietly summarize value if role == "ng_NJ_2003"
assert r(N) == 1
scalar f2122 = r(mean)
display "ng_NJ_2003 = " %20.6f f2122
* f2123 = el_NJ_2003; expected 2921300000.0
quietly summarize value if role == "el_NJ_2003"
assert r(N) == 1
scalar f2123 = r(mean)
display "el_NJ_2003 = " %20.6f f2123
* f2124 = ng_over_el_NJ_2003; expected 0.7100948207989594
scalar f2124 = f2122/f2123
display "ng_over_el_NJ_2003 = " %20.6f f2124
* f2125 = ng_NM_2003; expected 265900000.0
quietly summarize value if role == "ng_NM_2003"
assert r(N) == 1
scalar f2125 = r(mean)
display "ng_NM_2003 = " %20.6f f2125
* f2126 = el_NM_2003; expected 471000000.0
quietly summarize value if role == "el_NM_2003"
assert r(N) == 1
scalar f2126 = r(mean)
display "el_NM_2003 = " %20.6f f2126
* f2127 = ng_over_el_NM_2003; expected 0.5645435244161359
scalar f2127 = f2125/f2126
display "ng_over_el_NM_2003 = " %20.6f f2127
* f2128 = ng_NV_2003; expected 294300000.0
quietly summarize value if role == "ng_NV_2003"
assert r(N) == 1
scalar f2128 = r(mean)
display "ng_NV_2003 = " %20.6f f2128
* f2129 = el_NV_2003; expected 932200000.0
quietly summarize value if role == "el_NV_2003"
assert r(N) == 1
scalar f2129 = r(mean)
display "el_NV_2003 = " %20.6f f2129
* f2130 = ng_over_el_NV_2003; expected 0.3157047843810341
scalar f2130 = f2128/f2129
display "ng_over_el_NV_2003 = " %20.6f f2130
* f2131 = ng_NY_2003; expected 4747800000.0
quietly summarize value if role == "ng_NY_2003"
assert r(N) == 1
scalar f2131 = r(mean)
display "ng_NY_2003 = " %20.6f f2131
* f2132 = el_NY_2003; expected 6742600000.0
quietly summarize value if role == "el_NY_2003"
assert r(N) == 1
scalar f2132 = r(mean)
display "el_NY_2003 = " %20.6f f2132
* f2133 = ng_over_el_NY_2003; expected 0.7041497345237742
scalar f2133 = f2131/f2132
display "ng_over_el_NY_2003 = " %20.6f f2133
* f2134 = ng_OH_2003; expected 3142200000.0
quietly summarize value if role == "ng_OH_2003"
assert r(N) == 1
scalar f2134 = r(mean)
display "ng_OH_2003 = " %20.6f f2134
* f2135 = el_OH_2003; expected 4100400000.0
quietly summarize value if role == "el_OH_2003"
assert r(N) == 1
scalar f2135 = r(mean)
display "el_OH_2003 = " %20.6f f2135
* f2136 = ng_over_el_OH_2003; expected 0.7663154814164472
scalar f2136 = f2134/f2135
display "ng_over_el_OH_2003 = " %20.6f f2136
* f2137 = ng_OK_2003; expected 583900000.0
quietly summarize value if role == "ng_OK_2003"
assert r(N) == 1
scalar f2137 = r(mean)
display "ng_OK_2003 = " %20.6f f2137
* f2138 = el_OK_2003; expected 1507000000.0
quietly summarize value if role == "el_OK_2003"
assert r(N) == 1
scalar f2138 = r(mean)
display "el_OK_2003 = " %20.6f f2138
* f2139 = ng_over_el_OK_2003; expected 0.38745852687458526
scalar f2139 = f2137/f2138
display "ng_over_el_OK_2003 = " %20.6f f2139
* f2140 = ng_OR_2003; expected 367000000.0
quietly summarize value if role == "ng_OR_2003"
assert r(N) == 1
scalar f2140 = r(mean)
display "ng_OR_2003 = " %20.6f f2140
* f2141 = el_OR_2003; expected 1252100000.0
quietly summarize value if role == "el_OR_2003"
assert r(N) == 1
scalar f2141 = r(mean)
display "el_OR_2003 = " %20.6f f2141
* f2142 = ng_over_el_OR_2003; expected 0.29310757926683173
scalar f2142 = f2140/f2141
display "ng_over_el_OR_2003 = " %20.6f f2142
* f2143 = ng_PA_2003; expected 2880800000.0
quietly summarize value if role == "ng_PA_2003"
assert r(N) == 1
scalar f2143 = r(mean)
display "ng_PA_2003 = " %20.6f f2143
* f2144 = el_PA_2003; expected 4760200000.0
quietly summarize value if role == "el_PA_2003"
assert r(N) == 1
scalar f2144 = r(mean)
display "el_PA_2003 = " %20.6f f2144
* f2145 = ng_over_el_PA_2003; expected 0.6051846561068863
scalar f2145 = f2143/f2144
display "ng_over_el_PA_2003 = " %20.6f f2145
* f2146 = ng_RI_2003; expected 239100000.0
quietly summarize value if role == "ng_RI_2003"
assert r(N) == 1
scalar f2146 = r(mean)
display "ng_RI_2003 = " %20.6f f2146
* f2147 = el_RI_2003; expected 348100000.0
quietly summarize value if role == "el_RI_2003"
assert r(N) == 1
scalar f2147 = r(mean)
display "el_RI_2003 = " %20.6f f2147
* f2148 = ng_over_el_RI_2003; expected 0.6868715886239586
scalar f2148 = f2146/f2147
display "ng_over_el_RI_2003 = " %20.6f f2148
* f2149 = ng_SC_2003; expected 321300000.0
quietly summarize value if role == "ng_SC_2003"
assert r(N) == 1
scalar f2149 = r(mean)
display "ng_SC_2003 = " %20.6f f2149
* f2150 = el_SC_2003; expected 2117200000.0
quietly summarize value if role == "el_SC_2003"
assert r(N) == 1
scalar f2150 = r(mean)
display "el_SC_2003 = " %20.6f f2150
* f2151 = ng_over_el_SC_2003; expected 0.151757037596826
scalar f2151 = f2149/f2150
display "ng_over_el_SC_2003 = " %20.6f f2151
* f2152 = ng_SD_2003; expected 111900000.0
quietly summarize value if role == "ng_SD_2003"
assert r(N) == 1
scalar f2152 = r(mean)
display "ng_SD_2003 = " %20.6f f2152
* f2153 = el_SD_2003; expected 279500000.0
quietly summarize value if role == "el_SD_2003"
assert r(N) == 1
scalar f2153 = r(mean)
display "el_SD_2003 = " %20.6f f2153
* f2154 = ng_over_el_SD_2003; expected 0.4003577817531306
scalar f2154 = f2152/f2153
display "ng_over_el_SD_2003 = " %20.6f f2154
* f2155 = ng_TN_2003; expected 673700000.0
quietly summarize value if role == "ng_TN_2003"
assert r(N) == 1
scalar f2155 = r(mean)
display "ng_TN_2003 = " %20.6f f2155
* f2156 = el_TN_2003; expected 2467500000.0
quietly summarize value if role == "el_TN_2003"
assert r(N) == 1
scalar f2156 = r(mean)
display "el_TN_2003 = " %20.6f f2156
* f2157 = ng_over_el_TN_2003; expected 0.27302938196555215
scalar f2157 = f2155/f2156
display "ng_over_el_TN_2003 = " %20.6f f2157
* f2158 = ng_TX_2003; expected 1905700000.0
quietly summarize value if role == "ng_TX_2003"
assert r(N) == 1
scalar f2158 = r(mean)
display "ng_TX_2003 = " %20.6f f2158
* f2159 = el_TX_2003; expected 11111300000.0
quietly summarize value if role == "el_TX_2003"
assert r(N) == 1
scalar f2159 = r(mean)
display "el_TX_2003 = " %20.6f f2159
* f2160 = ng_over_el_TX_2003; expected 0.1715100843285664
scalar f2160 = f2158/f2159
display "ng_over_el_TX_2003 = " %20.6f f2160
* f2161 = ng_UT_2003; expected 400500000.0
quietly summarize value if role == "ng_UT_2003"
assert r(N) == 1
scalar f2161 = r(mean)
display "ng_UT_2003 = " %20.6f f2161
* f2162 = el_UT_2003; expected 494400000.0
quietly summarize value if role == "el_UT_2003"
assert r(N) == 1
scalar f2162 = r(mean)
display "el_UT_2003 = " %20.6f f2162
* f2163 = ng_over_el_UT_2003; expected 0.8100728155339806
scalar f2163 = f2161/f2162
display "ng_over_el_UT_2003 = " %20.6f f2163
* f2164 = ng_VA_2003; expected 1010300000.0
quietly summarize value if role == "ng_VA_2003"
assert r(N) == 1
scalar f2164 = r(mean)
display "ng_VA_2003 = " %20.6f f2164
* f2165 = el_VA_2003; expected 3174000000.0
quietly summarize value if role == "el_VA_2003"
assert r(N) == 1
scalar f2165 = r(mean)
display "el_VA_2003 = " %20.6f f2165
* f2166 = ng_over_el_VA_2003; expected 0.3183049779458097
scalar f2166 = f2164/f2165
display "ng_over_el_VA_2003 = " %20.6f f2166
* f2167 = ng_VT_2003; expected 31300000.0
quietly summarize value if role == "ng_VT_2003"
assert r(N) == 1
scalar f2167 = r(mean)
display "ng_VT_2003 = " %20.6f f2167
* f2168 = el_VT_2003; expected 257900000.0
quietly summarize value if role == "el_VT_2003"
assert r(N) == 1
scalar f2168 = r(mean)
display "el_VT_2003 = " %20.6f f2168
* f2169 = ng_over_el_VT_2003; expected 0.12136487010469174
scalar f2169 = f2167/f2168
display "ng_over_el_VT_2003 = " %20.6f f2169
* f2170 = ng_WA_2003; expected 599500000.0
quietly summarize value if role == "ng_WA_2003"
assert r(N) == 1
scalar f2170 = r(mean)
display "ng_WA_2003 = " %20.6f f2170
* f2171 = el_WA_2003; expected 2010300000.0
quietly summarize value if role == "el_WA_2003"
assert r(N) == 1
scalar f2171 = r(mean)
display "el_WA_2003 = " %20.6f f2171
* f2172 = ng_over_el_WA_2003; expected 0.2982141968860369
scalar f2172 = f2170/f2171
display "ng_over_el_WA_2003 = " %20.6f f2172
* f2173 = ng_WI_2003; expected 1317000000.0
quietly summarize value if role == "ng_WI_2003"
assert r(N) == 1
scalar f2173 = r(mean)
display "ng_WI_2003 = " %20.6f f2173
* f2174 = el_WI_2003; expected 1853300000.0
quietly summarize value if role == "el_WI_2003"
assert r(N) == 1
scalar f2174 = r(mean)
display "el_WI_2003 = " %20.6f f2174
* f2175 = ng_over_el_WI_2003; expected 0.7106242918038094
scalar f2175 = f2173/f2174
display "ng_over_el_WI_2003 = " %20.6f f2175
* f2176 = ng_WV_2003; expected 306000000.0
quietly summarize value if role == "ng_WV_2003"
assert r(N) == 1
scalar f2176 = r(mean)
display "ng_WV_2003 = " %20.6f f2176
* f2177 = el_WV_2003; expected 653500000.0
quietly summarize value if role == "el_WV_2003"
assert r(N) == 1
scalar f2177 = r(mean)
display "el_WV_2003 = " %20.6f f2177
* f2178 = ng_over_el_WV_2003; expected 0.468247895944912
scalar f2178 = f2176/f2177
display "ng_over_el_WV_2003 = " %20.6f f2178
* f2179 = ng_WY_2003; expected 86700000.0
quietly summarize value if role == "ng_WY_2003"
assert r(N) == 1
scalar f2179 = r(mean)
display "ng_WY_2003 = " %20.6f f2179
* f2180 = el_WY_2003; expected 160900000.0
quietly summarize value if role == "el_WY_2003"
assert r(N) == 1
scalar f2180 = r(mean)
display "el_WY_2003 = " %20.6f f2180
* f2181 = ng_over_el_WY_2003; expected 0.5388440024860162
scalar f2181 = f2179/f2180
display "ng_over_el_WY_2003 = " %20.6f f2181
* f2182 = ng_US_2003; expected 48277900000.0
quietly summarize value if role == "ng_US_2003"
assert r(N) == 1
scalar f2182 = r(mean)
display "ng_US_2003 = " %20.6f f2182
* f2183 = el_US_2003; expected 111248900000.0
quietly summarize value if role == "el_US_2003"
assert r(N) == 1
scalar f2183 = r(mean)
display "el_US_2003 = " %20.6f f2183
* f2184 = ng_over_el_US_2003; expected 0.4339629425549376
scalar f2184 = f2182/f2183
display "ng_over_el_US_2003 = " %20.6f f2184
* f2185 = ng_AK_2004; expected 88800000.0
quietly summarize value if role == "ng_AK_2004"
assert r(N) == 1
scalar f2185 = r(mean)
display "ng_AK_2004 = " %20.6f f2185
* f2186 = el_AK_2004; expected 256500000.0
quietly summarize value if role == "el_AK_2004"
assert r(N) == 1
scalar f2186 = r(mean)
display "el_AK_2004 = " %20.6f f2186
* f2187 = ng_over_el_AK_2004; expected 0.34619883040935673
scalar f2187 = f2185/f2186
display "ng_over_el_AK_2004 = " %20.6f f2187
* f2188 = ng_AL_2004; expected 585100000.0
quietly summarize value if role == "ng_AL_2004"
assert r(N) == 1
scalar f2188 = r(mean)
display "ng_AL_2004 = " %20.6f f2188
* f2189 = el_AL_2004; expected 2295200000.0
quietly summarize value if role == "el_AL_2004"
assert r(N) == 1
scalar f2189 = r(mean)
display "el_AL_2004 = " %20.6f f2189
* f2190 = ng_over_el_AL_2004; expected 0.2549233182293482
scalar f2190 = f2188/f2189
display "ng_over_el_AL_2004 = " %20.6f f2190
* f2191 = ng_AR_2004; expected 407700000.0
quietly summarize value if role == "ng_AR_2004"
assert r(N) == 1
scalar f2191 = r(mean)
display "ng_AR_2004 = " %20.6f f2191
* f2192 = el_AR_2004; expected 1149900000.0
quietly summarize value if role == "el_AR_2004"
assert r(N) == 1
scalar f2192 = r(mean)
display "el_AR_2004 = " %20.6f f2192
* f2193 = ng_over_el_AR_2004; expected 0.3545525697886773
scalar f2193 = f2191/f2192
display "ng_over_el_AR_2004 = " %20.6f f2193
* f2194 = ng_AZ_2004; expected 464600000.0
quietly summarize value if role == "ng_AZ_2004"
assert r(N) == 1
scalar f2194 = r(mean)
display "ng_AZ_2004 = " %20.6f f2194
* f2195 = el_AZ_2004; expected 2446600000.0
quietly summarize value if role == "el_AZ_2004"
assert r(N) == 1
scalar f2195 = r(mean)
display "el_AZ_2004 = " %20.6f f2195
* f2196 = ng_over_el_AZ_2004; expected 0.18989618245728768
scalar f2196 = f2194/f2195
display "ng_over_el_AZ_2004 = " %20.6f f2196
* f2197 = ng_CA_2004; expected 5048800000.0
quietly summarize value if role == "ng_CA_2004"
assert r(N) == 1
scalar f2197 = r(mean)
display "ng_CA_2004 = " %20.6f f2197
* f2198 = el_CA_2004; expected 10168500000.0
quietly summarize value if role == "el_CA_2004"
assert r(N) == 1
scalar f2198 = r(mean)
display "el_CA_2004 = " %20.6f f2198
* f2199 = ng_over_el_CA_2004; expected 0.4965137434233171
scalar f2199 = f2197/f2198
display "ng_over_el_CA_2004 = " %20.6f f2199
* f2200 = ng_CO_2004; expected 1021300000.0
quietly summarize value if role == "ng_CO_2004"
assert r(N) == 1
scalar f2200 = r(mean)
display "ng_CO_2004 = " %20.6f f2200
* f2201 = el_CO_2004; expected 1307000000.0
quietly summarize value if role == "el_CO_2004"
assert r(N) == 1
scalar f2201 = r(mean)
display "el_CO_2004 = " %20.6f f2201
* f2202 = ng_over_el_CO_2004; expected 0.781407804131599
scalar f2202 = f2200/f2201
display "ng_over_el_CO_2004 = " %20.6f f2202
* f2203 = ng_CT_2004; expected 621200000.0
quietly summarize value if role == "ng_CT_2004"
assert r(N) == 1
scalar f2203 = r(mean)
display "ng_CT_2004 = " %20.6f f2203
* f2204 = el_CT_2004; expected 1536500000.0
quietly summarize value if role == "el_CT_2004"
assert r(N) == 1
scalar f2204 = r(mean)
display "el_CT_2004 = " %20.6f f2204
* f2205 = ng_over_el_CT_2004; expected 0.4042954767328344
scalar f2205 = f2203/f2204
display "ng_over_el_CT_2004 = " %20.6f f2205
* f2206 = ng_DC_2004; expected 204300000.0
quietly summarize value if role == "ng_DC_2004"
assert r(N) == 1
scalar f2206 = r(mean)
display "ng_DC_2004 = " %20.6f f2206
* f2207 = el_DC_2004; expected 146800000.0
quietly summarize value if role == "el_DC_2004"
assert r(N) == 1
scalar f2207 = r(mean)
display "el_DC_2004 = " %20.6f f2207
* f2208 = ng_over_el_DC_2004; expected 1.3916893732970028
scalar f2208 = f2206/f2207
display "ng_over_el_DC_2004 = " %20.6f f2208
* f2209 = ng_DE_2004; expected 125600000.0
quietly summarize value if role == "ng_DE_2004"
assert r(N) == 1
scalar f2209 = r(mean)
display "ng_DE_2004 = " %20.6f f2209
* f2210 = el_DE_2004; expected 377700000.0
quietly summarize value if role == "el_DE_2004"
assert r(N) == 1
scalar f2210 = r(mean)
display "el_DE_2004 = " %20.6f f2210
* f2211 = ng_over_el_DE_2004; expected 0.33253905215779717
scalar f2211 = f2209/f2210
display "ng_over_el_DE_2004 = " %20.6f f2211
* f2212 = ng_FL_2004; expected 282100000.0
quietly summarize value if role == "ng_FL_2004"
assert r(N) == 1
scalar f2212 = r(mean)
display "ng_FL_2004 = " %20.6f f2212
* f2213 = el_FL_2004; expected 10085900000.0
quietly summarize value if role == "el_FL_2004"
assert r(N) == 1
scalar f2213 = r(mean)
display "el_FL_2004 = " %20.6f f2213
* f2214 = ng_over_el_FL_2004; expected 0.02796973993396722
scalar f2214 = f2212/f2213
display "ng_over_el_FL_2004 = " %20.6f f2214
* f2215 = ng_GA_2004; expected 1760800000.0
quietly summarize value if role == "ng_GA_2004"
assert r(N) == 1
scalar f2215 = r(mean)
display "ng_GA_2004 = " %20.6f f2215
* f2216 = el_GA_2004; expected 4016400000.0
quietly summarize value if role == "el_GA_2004"
assert r(N) == 1
scalar f2216 = r(mean)
display "el_GA_2004 = " %20.6f f2216
* f2217 = ng_over_el_GA_2004; expected 0.43840254954685787
scalar f2217 = f2215/f2216
display "ng_over_el_GA_2004 = " %20.6f f2217
* f2218 = ng_HI_2004; expected 14200000.0
quietly summarize value if role == "ng_HI_2004"
assert r(N) == 1
scalar f2218 = r(mean)
display "ng_HI_2004 = " %20.6f f2218
* f2219 = el_HI_2004; expected 571200000.0
quietly summarize value if role == "el_HI_2004"
assert r(N) == 1
scalar f2219 = r(mean)
display "el_HI_2004 = " %20.6f f2219
* f2220 = ng_over_el_HI_2004; expected 0.024859943977591035
scalar f2220 = f2218/f2219
display "ng_over_el_HI_2004 = " %20.6f f2220
* f2221 = ng_IA_2004; expected 692800000.0
quietly summarize value if role == "ng_IA_2004"
assert r(N) == 1
scalar f2221 = r(mean)
display "ng_IA_2004 = " %20.6f f2221
* f2222 = el_IA_2004; expected 1131600000.0
quietly summarize value if role == "el_IA_2004"
assert r(N) == 1
scalar f2222 = r(mean)
display "el_IA_2004 = " %20.6f f2222
* f2223 = ng_over_el_IA_2004; expected 0.6122304701307882
scalar f2223 = f2221/f2222
display "ng_over_el_IA_2004 = " %20.6f f2223
* f2224 = ng_ID_2004; expected 187000000.0
quietly summarize value if role == "ng_ID_2004"
assert r(N) == 1
scalar f2224 = r(mean)
display "ng_ID_2004 = " %20.6f f2224
* f2225 = el_ID_2004; expected 446400000.0
quietly summarize value if role == "el_ID_2004"
assert r(N) == 1
scalar f2225 = r(mean)
display "el_ID_2004 = " %20.6f f2225
* f2226 = ng_over_el_ID_2004; expected 0.4189068100358423
scalar f2226 = f2224/f2225
display "ng_over_el_ID_2004 = " %20.6f f2226
* f2227 = ng_IL_2004; expected 4172500000.0
quietly summarize value if role == "ng_IL_2004"
assert r(N) == 1
scalar f2227 = r(mean)
display "ng_IL_2004 = " %20.6f f2227
* f2228 = el_IL_2004; expected 3638300000.0
quietly summarize value if role == "el_IL_2004"
assert r(N) == 1
scalar f2228 = r(mean)
display "el_IL_2004 = " %20.6f f2228
* f2229 = ng_over_el_IL_2004; expected 1.1468268147211609
scalar f2229 = f2227/f2228
display "ng_over_el_IL_2004 = " %20.6f f2229
* f2230 = ng_IN_2004; expected 1482900000.0
quietly summarize value if role == "ng_IN_2004"
assert r(N) == 1
scalar f2230 = r(mean)
display "ng_IN_2004 = " %20.6f f2230
* f2231 = el_IN_2004; expected 2276900000.0
quietly summarize value if role == "el_IN_2004"
assert r(N) == 1
scalar f2231 = r(mean)
display "el_IN_2004 = " %20.6f f2231
* f2232 = ng_over_el_IN_2004; expected 0.6512802494619878
scalar f2232 = f2230/f2231
display "ng_over_el_IN_2004 = " %20.6f f2232
* f2233 = ng_KS_2004; expected 698000000.0
quietly summarize value if role == "ng_KS_2004"
assert r(N) == 1
scalar f2233 = r(mean)
display "ng_KS_2004 = " %20.6f f2233
* f2234 = el_KS_2004; expected 961600000.0
quietly summarize value if role == "el_KS_2004"
assert r(N) == 1
scalar f2234 = r(mean)
display "el_KS_2004 = " %20.6f f2234
* f2235 = ng_over_el_KS_2004; expected 0.7258735440931781
scalar f2235 = f2233/f2234
display "ng_over_el_KS_2004 = " %20.6f f2235
* f2236 = ng_KY_2004; expected 619200000.0
quietly summarize value if role == "ng_KY_2004"
assert r(N) == 1
scalar f2236 = r(mean)
display "ng_KY_2004 = " %20.6f f2236
* f2237 = el_KY_2004; expected 1538400000.0
quietly summarize value if role == "el_KY_2004"
assert r(N) == 1
scalar f2237 = r(mean)
display "el_KY_2004 = " %20.6f f2237
* f2238 = ng_over_el_KY_2004; expected 0.40249609984399376
scalar f2238 = f2236/f2237
display "ng_over_el_KY_2004 = " %20.6f f2238
* f2239 = ng_LA_2004; expected 478600000.0
quietly summarize value if role == "ng_LA_2004"
assert r(N) == 1
scalar f2239 = r(mean)
display "ng_LA_2004 = " %20.6f f2239
* f2240 = el_LA_2004; expected 2324200000.0
quietly summarize value if role == "el_LA_2004"
assert r(N) == 1
scalar f2240 = r(mean)
display "el_LA_2004 = " %20.6f f2240
* f2241 = ng_over_el_LA_2004; expected 0.20592031666810084
scalar f2241 = f2239/f2240
display "ng_over_el_LA_2004 = " %20.6f f2241
* f2242 = ng_MA_2004; expected 1625200000.0
quietly summarize value if role == "ng_MA_2004"
assert r(N) == 1
scalar f2242 = r(mean)
display "ng_MA_2004 = " %20.6f f2242
* f2243 = el_MA_2004; expected 2323400000.0
quietly summarize value if role == "el_MA_2004"
assert r(N) == 1
scalar f2243 = r(mean)
display "el_MA_2004 = " %20.6f f2243
* f2244 = ng_over_el_MA_2004; expected 0.699492123611948
scalar f2244 = f2242/f2243
display "ng_over_el_MA_2004 = " %20.6f f2244
* f2245 = ng_MD_2004; expected 1070300000.0
quietly summarize value if role == "ng_MD_2004"
assert r(N) == 1
scalar f2245 = r(mean)
display "ng_MD_2004 = " %20.6f f2245
* f2246 = el_MD_2004; expected 2180600000.0
quietly summarize value if role == "el_MD_2004"
assert r(N) == 1
scalar f2246 = r(mean)
display "el_MD_2004 = " %20.6f f2246
* f2247 = ng_over_el_MD_2004; expected 0.49082821241860036
scalar f2247 = f2245/f2246
display "ng_over_el_MD_2004 = " %20.6f f2247
* f2248 = ng_ME_2004; expected 16600000.0
quietly summarize value if role == "ng_ME_2004"
assert r(N) == 1
scalar f2248 = r(mean)
display "ng_ME_2004 = " %20.6f f2248
* f2249 = el_ME_2004; expected 526600000.0
quietly summarize value if role == "el_ME_2004"
assert r(N) == 1
scalar f2249 = r(mean)
display "el_ME_2004 = " %20.6f f2249
* f2250 = ng_over_el_ME_2004; expected 0.031522977592100265
scalar f2250 = f2248/f2249
display "ng_over_el_ME_2004 = " %20.6f f2250
* f2251 = ng_MI_2004; expected 3084400000.0
quietly summarize value if role == "ng_MI_2004"
assert r(N) == 1
scalar f2251 = r(mean)
display "ng_MI_2004 = " %20.6f f2251
* f2252 = el_MI_2004; expected 2758600000.0
quietly summarize value if role == "el_MI_2004"
assert r(N) == 1
scalar f2252 = r(mean)
display "el_MI_2004 = " %20.6f f2252
* f2253 = ng_over_el_MI_2004; expected 1.1181033857753933
scalar f2253 = f2251/f2252
display "ng_over_el_MI_2004 = " %20.6f f2253
* f2254 = ng_MN_2004; expected 1262500000.0
quietly summarize value if role == "ng_MN_2004"
assert r(N) == 1
scalar f2254 = r(mean)
display "ng_MN_2004 = " %20.6f f2254
* f2255 = el_MN_2004; expected 1624400000.0
quietly summarize value if role == "el_MN_2004"
assert r(N) == 1
scalar f2255 = r(mean)
display "el_MN_2004 = " %20.6f f2255
* f2256 = ng_over_el_MN_2004; expected 0.7772100467865057
scalar f2256 = f2254/f2255
display "ng_over_el_MN_2004 = " %20.6f f2256
* f2257 = ng_MO_2004; expected 1209300000.0
quietly summarize value if role == "ng_MO_2004"
assert r(N) == 1
scalar f2257 = r(mean)
display "ng_MO_2004 = " %20.6f f2257
* f2258 = el_MO_2004; expected 2185000000.0
quietly summarize value if role == "el_MO_2004"
assert r(N) == 1
scalar f2258 = r(mean)
display "el_MO_2004 = " %20.6f f2258
* f2259 = ng_over_el_MO_2004; expected 0.5534553775743707
scalar f2259 = f2257/f2258
display "ng_over_el_MO_2004 = " %20.6f f2259
* f2260 = ng_MS_2004; expected 254900000.0
quietly summarize value if role == "ng_MS_2004"
assert r(N) == 1
scalar f2260 = r(mean)
display "ng_MS_2004 = " %20.6f f2260
* f2261 = el_MS_2004; expected 1443600000.0
quietly summarize value if role == "el_MS_2004"
assert r(N) == 1
scalar f2261 = r(mean)
display "el_MS_2004 = " %20.6f f2261
* f2262 = ng_over_el_MS_2004; expected 0.17657245774452757
scalar f2262 = f2260/f2261
display "ng_over_el_MS_2004 = " %20.6f f2262
* f2263 = ng_MT_2004; expected 182900000.0
quietly summarize value if role == "ng_MT_2004"
assert r(N) == 1
scalar f2263 = r(mean)
display "ng_MT_2004 = " %20.6f f2263
* f2264 = el_MT_2004; expected 318500000.0
quietly summarize value if role == "el_MT_2004"
assert r(N) == 1
scalar f2264 = r(mean)
display "el_MT_2004 = " %20.6f f2264
* f2265 = ng_over_el_MT_2004; expected 0.57425431711146
scalar f2265 = f2263/f2264
display "ng_over_el_MT_2004 = " %20.6f f2265
* f2266 = ng_NC_2004; expected 797600000.0
quietly summarize value if role == "ng_NC_2004"
assert r(N) == 1
scalar f2266 = r(mean)
display "ng_NC_2004 = " %20.6f f2266
* f2267 = el_NC_2004; expected 4369000000.0
quietly summarize value if role == "el_NC_2004"
assert r(N) == 1
scalar f2267 = r(mean)
display "el_NC_2004 = " %20.6f f2267
* f2268 = ng_over_el_NC_2004; expected 0.18255893797207598
scalar f2268 = f2266/f2267
display "ng_over_el_NC_2004 = " %20.6f f2268
* f2269 = ng_ND_2004; expected 100500000.0
quietly summarize value if role == "ng_ND_2004"
assert r(N) == 1
scalar f2269 = r(mean)
display "ng_ND_2004 = " %20.6f f2269
* f2270 = el_ND_2004; expected 248800000.0
quietly summarize value if role == "el_ND_2004"
assert r(N) == 1
scalar f2270 = r(mean)
display "el_ND_2004 = " %20.6f f2270
* f2271 = ng_over_el_ND_2004; expected 0.40393890675241156
scalar f2271 = f2269/f2270
display "ng_over_el_ND_2004 = " %20.6f f2271
* f2272 = ng_NE_2004; expected 349700000.0
quietly summarize value if role == "ng_NE_2004"
assert r(N) == 1
scalar f2272 = r(mean)
display "ng_NE_2004 = " %20.6f f2272
* f2273 = el_NE_2004; expected 609700000.0
quietly summarize value if role == "el_NE_2004"
assert r(N) == 1
scalar f2273 = r(mean)
display "el_NE_2004 = " %20.6f f2273
* f2274 = ng_over_el_NE_2004; expected 0.5735607675906184
scalar f2274 = f2272/f2273
display "ng_over_el_NE_2004 = " %20.6f f2274
* f2275 = ng_NH_2004; expected 102900000.0
quietly summarize value if role == "ng_NH_2004"
assert r(N) == 1
scalar f2275 = r(mean)
display "ng_NH_2004 = " %20.6f f2275
* f2276 = el_NH_2004; expected 534900000.0
quietly summarize value if role == "el_NH_2004"
assert r(N) == 1
scalar f2276 = r(mean)
display "el_NH_2004 = " %20.6f f2276
* f2277 = ng_over_el_NH_2004; expected 0.19237240605720696
scalar f2277 = f2275/f2276
display "ng_over_el_NH_2004 = " %20.6f f2277
* f2278 = ng_NJ_2004; expected 2694300000.0
quietly summarize value if role == "ng_NJ_2004"
assert r(N) == 1
scalar f2278 = r(mean)
display "ng_NJ_2004 = " %20.6f f2278
* f2279 = el_NJ_2004; expected 3148000000.0
quietly summarize value if role == "el_NJ_2004"
assert r(N) == 1
scalar f2279 = r(mean)
display "el_NJ_2004 = " %20.6f f2279
* f2280 = ng_over_el_NJ_2004; expected 0.8558767471410419
scalar f2280 = f2278/f2279
display "ng_over_el_NJ_2004 = " %20.6f f2280
* f2281 = ng_NM_2004; expected 328600000.0
quietly summarize value if role == "ng_NM_2004"
assert r(N) == 1
scalar f2281 = r(mean)
display "ng_NM_2004 = " %20.6f f2281
* f2282 = el_NM_2004; expected 488400000.0
quietly summarize value if role == "el_NM_2004"
assert r(N) == 1
scalar f2282 = r(mean)
display "el_NM_2004 = " %20.6f f2282
* f2283 = ng_over_el_NM_2004; expected 0.6728091728091729
scalar f2283 = f2281/f2282
display "ng_over_el_NM_2004 = " %20.6f f2283
* f2284 = ng_NV_2004; expected 367200000.0
quietly summarize value if role == "ng_NV_2004"
assert r(N) == 1
scalar f2284 = r(mean)
display "ng_NV_2004 = " %20.6f f2284
* f2285 = el_NV_2004; expected 1034000000.0
quietly summarize value if role == "el_NV_2004"
assert r(N) == 1
scalar f2285 = r(mean)
display "el_NV_2004 = " %20.6f f2285
* f2286 = ng_over_el_NV_2004; expected 0.3551257253384913
scalar f2286 = f2284/f2285
display "ng_over_el_NV_2004 = " %20.6f f2286
* f2287 = ng_NY_2004; expected 4909200000.0
quietly summarize value if role == "ng_NY_2004"
assert r(N) == 1
scalar f2287 = r(mean)
display "ng_NY_2004 = " %20.6f f2287
* f2288 = el_NY_2004; expected 6889600000.0
quietly summarize value if role == "el_NY_2004"
assert r(N) == 1
scalar f2288 = r(mean)
display "el_NY_2004 = " %20.6f f2288
* f2289 = ng_over_el_NY_2004; expected 0.7125522526706921
scalar f2289 = f2287/f2288
display "ng_over_el_NY_2004 = " %20.6f f2289
* f2290 = ng_OH_2004; expected 3355800000.0
quietly summarize value if role == "ng_OH_2004"
assert r(N) == 1
scalar f2290 = r(mean)
display "ng_OH_2004 = " %20.6f f2290
* f2291 = el_OH_2004; expected 4251100000.0
quietly summarize value if role == "el_OH_2004"
assert r(N) == 1
scalar f2291 = r(mean)
display "el_OH_2004 = " %20.6f f2291
* f2292 = ng_over_el_OH_2004; expected 0.789395685822493
scalar f2292 = f2290/f2291
display "ng_over_el_OH_2004 = " %20.6f f2292
* f2293 = ng_OK_2004; expected 607600000.0
quietly summarize value if role == "ng_OK_2004"
assert r(N) == 1
scalar f2293 = r(mean)
display "ng_OK_2004 = " %20.6f f2293
* f2294 = el_OK_2004; expected 1520300000.0
quietly summarize value if role == "el_OK_2004"
assert r(N) == 1
scalar f2294 = r(mean)
display "el_OK_2004 = " %20.6f f2294
* f2295 = ng_over_el_OK_2004; expected 0.3996579622442939
scalar f2295 = f2293/f2294
display "ng_over_el_OK_2004 = " %20.6f f2295
* f2296 = ng_OR_2004; expected 428100000.0
quietly summarize value if role == "ng_OR_2004"
assert r(N) == 1
scalar f2296 = r(mean)
display "ng_OR_2004 = " %20.6f f2296
* f2297 = el_OR_2004; expected 1293000000.0
quietly summarize value if role == "el_OR_2004"
assert r(N) == 1
scalar f2297 = r(mean)
display "el_OR_2004 = " %20.6f f2297
* f2298 = ng_over_el_OR_2004; expected 0.3310904872389791
scalar f2298 = f2296/f2297
display "ng_over_el_OR_2004 = " %20.6f f2298
* f2299 = ng_PA_2004; expected 3040400000.0
quietly summarize value if role == "ng_PA_2004"
assert r(N) == 1
scalar f2299 = r(mean)
display "ng_PA_2004 = " %20.6f f2299
* f2300 = el_PA_2004; expected 4852600000.0
quietly summarize value if role == "el_PA_2004"
assert r(N) == 1
scalar f2300 = r(mean)
display "el_PA_2004 = " %20.6f f2300
* f2301 = ng_over_el_PA_2004; expected 0.6265507150805754
scalar f2301 = f2299/f2300
display "ng_over_el_PA_2004 = " %20.6f f2301
* f2302 = ng_RI_2004; expected 257800000.0
quietly summarize value if role == "ng_RI_2004"
assert r(N) == 1
scalar f2302 = r(mean)
display "ng_RI_2004 = " %20.6f f2302
* f2303 = el_RI_2004; expected 365700000.0
quietly summarize value if role == "el_RI_2004"
assert r(N) == 1
scalar f2303 = r(mean)
display "el_RI_2004 = " %20.6f f2303
* f2304 = ng_over_el_RI_2004; expected 0.7049494120864096
scalar f2304 = f2302/f2303
display "ng_over_el_RI_2004 = " %20.6f f2304
* f2305 = ng_SC_2004; expected 351800000.0
quietly summarize value if role == "ng_SC_2004"
assert r(N) == 1
scalar f2305 = r(mean)
display "ng_SC_2004 = " %20.6f f2305
* f2306 = el_SC_2004; expected 2266600000.0
quietly summarize value if role == "el_SC_2004"
assert r(N) == 1
scalar f2306 = r(mean)
display "el_SC_2004 = " %20.6f f2306
* f2307 = ng_over_el_SC_2004; expected 0.155210447366099
scalar f2307 = f2305/f2306
display "ng_over_el_SC_2004 = " %20.6f f2307
* f2308 = ng_SD_2004; expected 116900000.0
quietly summarize value if role == "ng_SD_2004"
assert r(N) == 1
scalar f2308 = r(mean)
display "ng_SD_2004 = " %20.6f f2308
* f2309 = el_SD_2004; expected 282700000.0
quietly summarize value if role == "el_SD_2004"
assert r(N) == 1
scalar f2309 = r(mean)
display "el_SD_2004 = " %20.6f f2309
* f2310 = ng_over_el_SD_2004; expected 0.41351255748142907
scalar f2310 = f2308/f2309
display "ng_over_el_SD_2004 = " %20.6f f2310
* f2311 = ng_TN_2004; expected 692500000.0
quietly summarize value if role == "ng_TN_2004"
assert r(N) == 1
scalar f2311 = r(mean)
display "ng_TN_2004 = " %20.6f f2311
* f2312 = el_TN_2004; expected 2656600000.0
quietly summarize value if role == "el_TN_2004"
assert r(N) == 1
scalar f2312 = r(mean)
display "el_TN_2004 = " %20.6f f2312
* f2313 = ng_over_el_TN_2004; expected 0.2606715350447941
scalar f2313 = f2311/f2312
display "ng_over_el_TN_2004 = " %20.6f f2313
* f2314 = ng_TX_2004; expected 1985900000.0
quietly summarize value if role == "ng_TX_2004"
assert r(N) == 1
scalar f2314 = r(mean)
display "ng_TX_2004 = " %20.6f f2314
* f2315 = el_TX_2004; expected 11707100000.0
quietly summarize value if role == "el_TX_2004"
assert r(N) == 1
scalar f2315 = r(mean)
display "el_TX_2004 = " %20.6f f2315
* f2316 = ng_over_el_TX_2004; expected 0.16963210359525416
scalar f2316 = f2314/f2315
display "ng_over_el_TX_2004 = " %20.6f f2316
* f2317 = ng_UT_2004; expected 491500000.0
quietly summarize value if role == "ng_UT_2004"
assert r(N) == 1
scalar f2317 = r(mean)
display "ng_UT_2004 = " %20.6f f2317
* f2318 = el_UT_2004; expected 528300000.0
quietly summarize value if role == "el_UT_2004"
assert r(N) == 1
scalar f2318 = r(mean)
display "el_UT_2004 = " %20.6f f2318
* f2319 = ng_over_el_UT_2004; expected 0.9303426083664584
scalar f2319 = f2317/f2318
display "ng_over_el_UT_2004 = " %20.6f f2319
* f2320 = ng_VA_2004; expected 1079100000.0
quietly summarize value if role == "ng_VA_2004"
assert r(N) == 1
scalar f2320 = r(mean)
display "ng_VA_2004 = " %20.6f f2320
* f2321 = el_VA_2004; expected 3397400000.0
quietly summarize value if role == "el_VA_2004"
assert r(N) == 1
scalar f2321 = r(mean)
display "el_VA_2004 = " %20.6f f2321
* f2322 = ng_over_el_VA_2004; expected 0.31762524283275445
scalar f2322 = f2320/f2321
display "ng_over_el_VA_2004 = " %20.6f f2322
* f2323 = ng_VT_2004; expected 34300000.0
quietly summarize value if role == "ng_VT_2004"
assert r(N) == 1
scalar f2323 = r(mean)
display "ng_VT_2004 = " %20.6f f2323
* f2324 = el_VT_2004; expected 273000000.0
quietly summarize value if role == "el_VT_2004"
assert r(N) == 1
scalar f2324 = r(mean)
display "el_VT_2004 = " %20.6f f2324
* f2325 = ng_over_el_VT_2004; expected 0.12564102564102564
scalar f2325 = f2323/f2324
display "ng_over_el_VT_2004 = " %20.6f f2325
* f2326 = ng_WA_2004; expected 702900000.0
quietly summarize value if role == "ng_WA_2004"
assert r(N) == 1
scalar f2326 = r(mean)
display "ng_WA_2004 = " %20.6f f2326
* f2327 = el_WA_2004; expected 2068800000.0
quietly summarize value if role == "el_WA_2004"
assert r(N) == 1
scalar f2327 = r(mean)
display "el_WA_2004 = " %20.6f f2327
* f2328 = ng_over_el_WA_2004; expected 0.33976218097447797
scalar f2328 = f2326/f2327
display "ng_over_el_WA_2004 = " %20.6f f2328
* f2329 = ng_WI_2004; expected 1373300000.0
quietly summarize value if role == "ng_WI_2004"
assert r(N) == 1
scalar f2329 = r(mean)
display "ng_WI_2004 = " %20.6f f2329
* f2330 = el_WI_2004; expected 1922100000.0
quietly summarize value if role == "el_WI_2004"
assert r(N) == 1
scalar f2330 = r(mean)
display "el_WI_2004 = " %20.6f f2330
* f2331 = ng_over_el_WI_2004; expected 0.7144789553092972
scalar f2331 = f2329/f2330
display "ng_over_el_WI_2004 = " %20.6f f2331
* f2332 = ng_WV_2004; expected 330900000.0
quietly summarize value if role == "ng_WV_2004"
assert r(N) == 1
scalar f2332 = r(mean)
display "ng_WV_2004 = " %20.6f f2332
* f2333 = el_WV_2004; expected 669900000.0
quietly summarize value if role == "el_WV_2004"
assert r(N) == 1
scalar f2333 = r(mean)
display "el_WV_2004 = " %20.6f f2333
* f2334 = ng_over_el_WV_2004; expected 0.49395432154052843
scalar f2334 = f2332/f2333
display "ng_over_el_WV_2004 = " %20.6f f2334
* f2335 = ng_WY_2004; expected 104600000.0
quietly summarize value if role == "ng_WY_2004"
assert r(N) == 1
scalar f2335 = r(mean)
display "ng_WY_2004 = " %20.6f f2335
* f2336 = el_WY_2004; expected 163100000.0
quietly summarize value if role == "el_WY_2004"
assert r(N) == 1
scalar f2336 = r(mean)
display "el_WY_2004 = " %20.6f f2336
* f2337 = ng_over_el_WY_2004; expected 0.6413243408951563
scalar f2337 = f2335/f2336
display "ng_over_el_WY_2004 = " %20.6f f2337
* f2338 = ng_US_2004; expected 52264900000.0
quietly summarize value if role == "ng_US_2004"
assert r(N) == 1
scalar f2338 = r(mean)
display "ng_US_2004 = " %20.6f f2338
* f2339 = el_US_2004; expected 115577100000.0
quietly summarize value if role == "el_US_2004"
assert r(N) == 1
scalar f2339 = r(mean)
display "el_US_2004 = " %20.6f f2339
* f2340 = ng_over_el_US_2004; expected 0.45220809312571436
scalar f2340 = f2338/f2339
display "ng_over_el_US_2004 = " %20.6f f2340
* f2341 = ng_AK_2005; expected 103300000.0
quietly summarize value if role == "ng_AK_2005"
assert r(N) == 1
scalar f2341 = r(mean)
display "ng_AK_2005 = " %20.6f f2341
* f2342 = el_AK_2005; expected 274200000.0
quietly summarize value if role == "el_AK_2005"
assert r(N) == 1
scalar f2342 = r(mean)
display "el_AK_2005 = " %20.6f f2342
* f2343 = ng_over_el_AK_2005; expected 0.3767323121808899
scalar f2343 = f2341/f2342
display "ng_over_el_AK_2005 = " %20.6f f2343
* f2344 = ng_AL_2005; expected 665300000.0
quietly summarize value if role == "ng_AL_2005"
assert r(N) == 1
scalar f2344 = r(mean)
display "ng_AL_2005 = " %20.6f f2344
* f2345 = el_AL_2005; expected 2504000000.0
quietly summarize value if role == "el_AL_2005"
assert r(N) == 1
scalar f2345 = r(mean)
display "el_AL_2005 = " %20.6f f2345
* f2346 = ng_over_el_AL_2005; expected 0.26569488817891374
scalar f2346 = f2344/f2345
display "ng_over_el_AL_2005 = " %20.6f f2346
* f2347 = ng_AR_2005; expected 458700000.0
quietly summarize value if role == "ng_AR_2005"
assert r(N) == 1
scalar f2347 = r(mean)
display "ng_AR_2005 = " %20.6f f2347
* f2348 = el_AR_2005; expected 1370900000.0
quietly summarize value if role == "el_AR_2005"
assert r(N) == 1
scalar f2348 = r(mean)
display "el_AR_2005 = " %20.6f f2348
* f2349 = ng_over_el_AR_2005; expected 0.33459770953388285
scalar f2349 = f2347/f2348
display "ng_over_el_AR_2005 = " %20.6f f2349
* f2350 = ng_AZ_2005; expected 484300000.0
quietly summarize value if role == "ng_AZ_2005"
assert r(N) == 1
scalar f2350 = r(mean)
display "ng_AZ_2005 = " %20.6f f2350
* f2351 = el_AZ_2005; expected 2707400000.0
quietly summarize value if role == "el_AZ_2005"
assert r(N) == 1
scalar f2351 = r(mean)
display "el_AZ_2005 = " %20.6f f2351
* f2352 = ng_over_el_AZ_2005; expected 0.17888010637512003
scalar f2352 = f2350/f2351
display "ng_over_el_AZ_2005 = " %20.6f f2352
* f2353 = ng_CA_2005; expected 5731800000.0
quietly summarize value if role == "ng_CA_2005"
assert r(N) == 1
scalar f2353 = r(mean)
display "ng_CA_2005 = " %20.6f f2353
* f2354 = el_CA_2005; expected 10707600000.0
quietly summarize value if role == "el_CA_2005"
assert r(N) == 1
scalar f2354 = r(mean)
display "el_CA_2005 = " %20.6f f2354
* f2355 = ng_over_el_CA_2005; expected 0.5353020284657626
scalar f2355 = f2353/f2354
display "ng_over_el_CA_2005 = " %20.6f f2355
* f2356 = ng_CO_2005; expected 1278600000.0
quietly summarize value if role == "ng_CO_2005"
assert r(N) == 1
scalar f2356 = r(mean)
display "ng_CO_2005 = " %20.6f f2356
* f2357 = el_CO_2005; expected 1489500000.0
quietly summarize value if role == "el_CO_2005"
assert r(N) == 1
scalar f2357 = r(mean)
display "el_CO_2005 = " %20.6f f2357
* f2358 = ng_over_el_CO_2005; expected 0.8584088620342397
scalar f2358 = f2356/f2357
display "ng_over_el_CO_2005 = " %20.6f f2358
* f2359 = ng_CT_2005; expected 723000000.0
quietly summarize value if role == "ng_CT_2005"
assert r(N) == 1
scalar f2359 = r(mean)
display "ng_CT_2005 = " %20.6f f2359
* f2360 = el_CT_2005; expected 1882800000.0
quietly summarize value if role == "el_CT_2005"
assert r(N) == 1
scalar f2360 = r(mean)
display "el_CT_2005 = " %20.6f f2360
* f2361 = ng_over_el_CT_2005; expected 0.3840025493945188
scalar f2361 = f2359/f2360
display "ng_over_el_CT_2005 = " %20.6f f2361
* f2362 = ng_DC_2005; expected 233700000.0
quietly summarize value if role == "ng_DC_2005"
assert r(N) == 1
scalar f2362 = r(mean)
display "ng_DC_2005 = " %20.6f f2362
* f2363 = el_DC_2005; expected 176400000.0
quietly summarize value if role == "el_DC_2005"
assert r(N) == 1
scalar f2363 = r(mean)
display "el_DC_2005 = " %20.6f f2363
* f2364 = ng_over_el_DC_2005; expected 1.3248299319727892
scalar f2364 = f2362/f2363
display "ng_over_el_DC_2005 = " %20.6f f2364
* f2365 = ng_DE_2005; expected 150700000.0
quietly summarize value if role == "ng_DE_2005"
assert r(N) == 1
scalar f2365 = r(mean)
display "ng_DE_2005 = " %20.6f f2365
* f2366 = el_DE_2005; expected 414100000.0
quietly summarize value if role == "el_DE_2005"
assert r(N) == 1
scalar f2366 = r(mean)
display "el_DE_2005 = " %20.6f f2366
* f2367 = ng_over_el_DE_2005; expected 0.3639217580294615
scalar f2367 = f2365/f2366
display "ng_over_el_DE_2005 = " %20.6f f2367
* f2368 = ng_FL_2005; expected 324900000.0
quietly summarize value if role == "ng_FL_2005"
assert r(N) == 1
scalar f2368 = r(mean)
display "ng_FL_2005 = " %20.6f f2368
* f2369 = el_FL_2005; expected 11140700000.0
quietly summarize value if role == "el_FL_2005"
assert r(N) == 1
scalar f2369 = r(mean)
display "el_FL_2005 = " %20.6f f2369
* f2370 = ng_over_el_FL_2005; expected 0.029163338030823917
scalar f2370 = f2368/f2369
display "ng_over_el_FL_2005 = " %20.6f f2370
* f2371 = ng_GA_2005; expected 2087600000.0
quietly summarize value if role == "ng_GA_2005"
assert r(N) == 1
scalar f2371 = r(mean)
display "ng_GA_2005 = " %20.6f f2371
* f2372 = el_GA_2005; expected 4565500000.0
quietly summarize value if role == "el_GA_2005"
assert r(N) == 1
scalar f2372 = r(mean)
display "el_GA_2005 = " %20.6f f2372
* f2373 = ng_over_el_GA_2005; expected 0.45725550323075237
scalar f2373 = f2371/f2372
display "ng_over_el_GA_2005 = " %20.6f f2373
* f2374 = ng_HI_2005; expected 16000000.0
quietly summarize value if role == "ng_HI_2005"
assert r(N) == 1
scalar f2374 = r(mean)
display "ng_HI_2005 = " %20.6f f2374
* f2375 = el_HI_2005; expected 655000000.0
quietly summarize value if role == "el_HI_2005"
assert r(N) == 1
scalar f2375 = r(mean)
display "el_HI_2005 = " %20.6f f2375
* f2376 = ng_over_el_HI_2005; expected 0.024427480916030534
scalar f2376 = f2374/f2375
display "ng_over_el_HI_2005 = " %20.6f f2376
* f2377 = ng_IA_2005; expected 827400000.0
quietly summarize value if role == "ng_IA_2005"
assert r(N) == 1
scalar f2377 = r(mean)
display "ng_IA_2005 = " %20.6f f2377
* f2378 = el_IA_2005; expected 1258200000.0
quietly summarize value if role == "el_IA_2005"
assert r(N) == 1
scalar f2378 = r(mean)
display "el_IA_2005 = " %20.6f f2378
* f2379 = ng_over_el_IA_2005; expected 0.6576061039580353
scalar f2379 = f2377/f2378
display "ng_over_el_IA_2005 = " %20.6f f2379
* f2380 = ng_ID_2005; expected 228800000.0
quietly summarize value if role == "ng_ID_2005"
assert r(N) == 1
scalar f2380 = r(mean)
display "ng_ID_2005 = " %20.6f f2380
* f2381 = el_ID_2005; expected 477900000.0
quietly summarize value if role == "el_ID_2005"
assert r(N) == 1
scalar f2381 = r(mean)
display "el_ID_2005 = " %20.6f f2381
* f2382 = ng_over_el_ID_2005; expected 0.478761247122829
scalar f2382 = f2380/f2381
display "ng_over_el_ID_2005 = " %20.6f f2382
* f2383 = ng_IL_2005; expected 5084600000.0
quietly summarize value if role == "ng_IL_2005"
assert r(N) == 1
scalar f2383 = r(mean)
display "ng_IL_2005 = " %20.6f f2383
* f2384 = el_IL_2005; expected 4054900000.0
quietly summarize value if role == "el_IL_2005"
assert r(N) == 1
scalar f2384 = r(mean)
display "el_IL_2005 = " %20.6f f2384
* f2385 = ng_over_el_IL_2005; expected 1.2539396779205405
scalar f2385 = f2383/f2384
display "ng_over_el_IL_2005 = " %20.6f f2385
* f2386 = ng_IN_2005; expected 1803200000.0
quietly summarize value if role == "ng_IN_2005"
assert r(N) == 1
scalar f2386 = r(mean)
display "ng_IN_2005 = " %20.6f f2386
* f2387 = el_IN_2005; expected 2522600000.0
quietly summarize value if role == "el_IN_2005"
assert r(N) == 1
scalar f2387 = r(mean)
display "el_IN_2005 = " %20.6f f2387
* f2388 = ng_over_el_IN_2005; expected 0.714818044874336
scalar f2388 = f2386/f2387
display "ng_over_el_IN_2005 = " %20.6f f2388
* f2389 = ng_KS_2005; expected 784300000.0
quietly summarize value if role == "ng_KS_2005"
assert r(N) == 1
scalar f2389 = r(mean)
display "ng_KS_2005 = " %20.6f f2389
* f2390 = el_KS_2005; expected 1058500000.0
quietly summarize value if role == "el_KS_2005"
assert r(N) == 1
scalar f2390 = r(mean)
display "el_KS_2005 = " %20.6f f2390
* f2391 = ng_over_el_KS_2005; expected 0.7409541804440246
scalar f2391 = f2389/f2390
display "ng_over_el_KS_2005 = " %20.6f f2391
* f2392 = ng_KY_2005; expected 734900000.0
quietly summarize value if role == "ng_KY_2005"
assert r(N) == 1
scalar f2392 = r(mean)
display "ng_KY_2005 = " %20.6f f2392
* f2393 = el_KY_2005; expected 1769400000.0
quietly summarize value if role == "el_KY_2005"
assert r(N) == 1
scalar f2393 = r(mean)
display "el_KY_2005 = " %20.6f f2393
* f2394 = ng_over_el_KY_2005; expected 0.4153385328359896
scalar f2394 = f2392/f2393
display "ng_over_el_KY_2005 = " %20.6f f2394
* f2395 = ng_LA_2005; expected 545700000.0
quietly summarize value if role == "ng_LA_2005"
assert r(N) == 1
scalar f2395 = r(mean)
display "ng_LA_2005 = " %20.6f f2395
* f2396 = el_LA_2005; expected 2542000000.0
quietly summarize value if role == "el_LA_2005"
assert r(N) == 1
scalar f2396 = r(mean)
display "el_LA_2005 = " %20.6f f2396
* f2397 = ng_over_el_LA_2005; expected 0.21467348544453185
scalar f2397 = f2395/f2396
display "ng_over_el_LA_2005 = " %20.6f f2397
* f2398 = ng_MA_2005; expected 1830300000.0
quietly summarize value if role == "ng_MA_2005"
assert r(N) == 1
scalar f2398 = r(mean)
display "ng_MA_2005 = " %20.6f f2398
* f2399 = el_MA_2005; expected 2760300000.0
quietly summarize value if role == "el_MA_2005"
assert r(N) == 1
scalar f2399 = r(mean)
display "el_MA_2005 = " %20.6f f2399
* f2400 = ng_over_el_MA_2005; expected 0.6630800999891316
scalar f2400 = f2398/f2399
display "ng_over_el_MA_2005 = " %20.6f f2400
* f2401 = ng_MD_2005; expected 1269400000.0
quietly summarize value if role == "ng_MD_2005"
assert r(N) == 1
scalar f2401 = r(mean)
display "ng_MD_2005 = " %20.6f f2401
* f2402 = el_MD_2005; expected 2405200000.0
quietly summarize value if role == "el_MD_2005"
assert r(N) == 1
scalar f2402 = r(mean)
display "el_MD_2005 = " %20.6f f2402
* f2403 = ng_over_el_MD_2005; expected 0.5277731581573258
scalar f2403 = f2401/f2402
display "ng_over_el_MD_2005 = " %20.6f f2403
* f2404 = ng_ME_2005; expected 18600000.0
quietly summarize value if role == "ng_ME_2005"
assert r(N) == 1
scalar f2404 = r(mean)
display "ng_ME_2005 = " %20.6f f2404
* f2405 = el_ME_2005; expected 596000000.0
quietly summarize value if role == "el_ME_2005"
assert r(N) == 1
scalar f2405 = r(mean)
display "el_ME_2005 = " %20.6f f2405
* f2406 = ng_over_el_ME_2005; expected 0.03120805369127517
scalar f2406 = f2404/f2405
display "ng_over_el_ME_2005 = " %20.6f f2406
* f2407 = ng_MI_2005; expected 3783500000.0
quietly summarize value if role == "ng_MI_2005"
assert r(N) == 1
scalar f2407 = r(mean)
display "ng_MI_2005 = " %20.6f f2407
* f2408 = el_MI_2005; expected 3032800000.0
quietly summarize value if role == "el_MI_2005"
assert r(N) == 1
scalar f2408 = r(mean)
display "el_MI_2005 = " %20.6f f2408
* f2409 = ng_over_el_MI_2005; expected 1.247527037720918
scalar f2409 = f2407/f2408
display "ng_over_el_MI_2005 = " %20.6f f2409
* f2410 = ng_MN_2005; expected 1441900000.0
quietly summarize value if role == "ng_MN_2005"
assert r(N) == 1
scalar f2410 = r(mean)
display "ng_MN_2005 = " %20.6f f2410
* f2411 = el_MN_2005; expected 1799400000.0
quietly summarize value if role == "el_MN_2005"
assert r(N) == 1
scalar f2411 = r(mean)
display "el_MN_2005 = " %20.6f f2411
* f2412 = ng_over_el_MN_2005; expected 0.8013226631099255
scalar f2412 = f2410/f2411
display "ng_over_el_MN_2005 = " %20.6f f2412
* f2413 = ng_MO_2005; expected 1353900000.0
quietly summarize value if role == "ng_MO_2005"
assert r(N) == 1
scalar f2413 = r(mean)
display "ng_MO_2005 = " %20.6f f2413
* f2414 = el_MO_2005; expected 2436900000.0
quietly summarize value if role == "el_MO_2005"
assert r(N) == 1
scalar f2414 = r(mean)
display "el_MO_2005 = " %20.6f f2414
* f2415 = ng_over_el_MO_2005; expected 0.5555829127169765
scalar f2415 = f2413/f2414
display "ng_over_el_MO_2005 = " %20.6f f2415
* f2416 = ng_MS_2005; expected 325600000.0
quietly summarize value if role == "ng_MS_2005"
assert r(N) == 1
scalar f2416 = r(mean)
display "ng_MS_2005 = " %20.6f f2416
* f2417 = el_MS_2005; expected 1564200000.0
quietly summarize value if role == "el_MS_2005"
assert r(N) == 1
scalar f2417 = r(mean)
display "el_MS_2005 = " %20.6f f2417
* f2418 = ng_over_el_MS_2005; expected 0.20815752461322082
scalar f2418 = f2416/f2417
display "ng_over_el_MS_2005 = " %20.6f f2418
* f2419 = ng_MT_2005; expected 212200000.0
quietly summarize value if role == "ng_MT_2005"
assert r(N) == 1
scalar f2419 = r(mean)
display "ng_MT_2005 = " %20.6f f2419
* f2420 = el_MT_2005; expected 342100000.0
quietly summarize value if role == "el_MT_2005"
assert r(N) == 1
scalar f2420 = r(mean)
display "el_MT_2005 = " %20.6f f2420
* f2421 = ng_over_el_MT_2005; expected 0.62028646594563
scalar f2421 = f2419/f2420
display "ng_over_el_MT_2005 = " %20.6f f2421
* f2422 = ng_NC_2005; expected 982300000.0
quietly summarize value if role == "ng_NC_2005"
assert r(N) == 1
scalar f2422 = r(mean)
display "ng_NC_2005 = " %20.6f f2422
* f2423 = el_NC_2005; expected 4679800000.0
quietly summarize value if role == "el_NC_2005"
assert r(N) == 1
scalar f2423 = r(mean)
display "el_NC_2005 = " %20.6f f2423
* f2424 = ng_over_el_NC_2005; expected 0.20990213256976795
scalar f2424 = f2422/f2423
display "ng_over_el_NC_2005 = " %20.6f f2424
* f2425 = ng_ND_2005; expected 121900000.0
quietly summarize value if role == "ng_ND_2005"
assert r(N) == 1
scalar f2425 = r(mean)
display "ng_ND_2005 = " %20.6f f2425
* f2426 = el_ND_2005; expected 265400000.0
quietly summarize value if role == "el_ND_2005"
assert r(N) == 1
scalar f2426 = r(mean)
display "el_ND_2005 = " %20.6f f2426
* f2427 = ng_over_el_ND_2005; expected 0.45930670685757347
scalar f2427 = f2425/f2426
display "ng_over_el_ND_2005 = " %20.6f f2427
* f2428 = ng_NE_2005; expected 405400000.0
quietly summarize value if role == "ng_NE_2005"
assert r(N) == 1
scalar f2428 = r(mean)
display "ng_NE_2005 = " %20.6f f2428
* f2429 = el_NE_2005; expected 665000000.0
quietly summarize value if role == "el_NE_2005"
assert r(N) == 1
scalar f2429 = r(mean)
display "el_NE_2005 = " %20.6f f2429
* f2430 = ng_over_el_NE_2005; expected 0.609624060150376
scalar f2430 = f2428/f2429
display "ng_over_el_NE_2005 = " %20.6f f2430
* f2431 = ng_NH_2005; expected 116700000.0
quietly summarize value if role == "ng_NH_2005"
assert r(N) == 1
scalar f2431 = r(mean)
display "ng_NH_2005 = " %20.6f f2431
* f2432 = el_NH_2005; expected 607200000.0
quietly summarize value if role == "el_NH_2005"
assert r(N) == 1
scalar f2432 = r(mean)
display "el_NH_2005 = " %20.6f f2432
* f2433 = ng_over_el_NH_2005; expected 0.19219367588932806
scalar f2433 = f2431/f2432
display "ng_over_el_NH_2005 = " %20.6f f2433
* f2434 = ng_NJ_2005; expected 2419300000.0
quietly summarize value if role == "ng_NJ_2005"
assert r(N) == 1
scalar f2434 = r(mean)
display "ng_NJ_2005 = " %20.6f f2434
* f2435 = el_NJ_2005; expected 3517700000.0
quietly summarize value if role == "el_NJ_2005"
assert r(N) == 1
scalar f2435 = r(mean)
display "el_NJ_2005 = " %20.6f f2435
* f2436 = ng_over_el_NJ_2005; expected 0.6877505188049009
scalar f2436 = f2434/f2435
display "ng_over_el_NJ_2005 = " %20.6f f2436
* f2437 = ng_NM_2005; expected 370300000.0
quietly summarize value if role == "ng_NM_2005"
assert r(N) == 1
scalar f2437 = r(mean)
display "ng_NM_2005 = " %20.6f f2437
* f2438 = el_NM_2005; expected 535600000.0
quietly summarize value if role == "el_NM_2005"
assert r(N) == 1
scalar f2438 = r(mean)
display "el_NM_2005 = " %20.6f f2438
* f2439 = ng_over_el_NM_2005; expected 0.6913741598207618
scalar f2439 = f2437/f2438
display "ng_over_el_NM_2005 = " %20.6f f2439
* f2440 = ng_NV_2005; expected 453500000.0
quietly summarize value if role == "ng_NV_2005"
assert r(N) == 1
scalar f2440 = r(mean)
display "ng_NV_2005 = " %20.6f f2440
* f2441 = el_NV_2005; expected 1129600000.0
quietly summarize value if role == "el_NV_2005"
assert r(N) == 1
scalar f2441 = r(mean)
display "el_NV_2005 = " %20.6f f2441
* f2442 = ng_over_el_NV_2005; expected 0.40146954674220964
scalar f2442 = f2440/f2441
display "ng_over_el_NV_2005 = " %20.6f f2442
* f2443 = ng_NY_2005; expected 6047900000.0
quietly summarize value if role == "ng_NY_2005"
assert r(N) == 1
scalar f2443 = r(mean)
display "ng_NY_2005 = " %20.6f f2443
* f2444 = el_NY_2005; expected 7945000000.0
quietly summarize value if role == "el_NY_2005"
assert r(N) == 1
scalar f2444 = r(mean)
display "el_NY_2005 = " %20.6f f2444
* f2445 = ng_over_el_NY_2005; expected 0.7612208936438011
scalar f2445 = f2443/f2444
display "ng_over_el_NY_2005 = " %20.6f f2445
* f2446 = ng_OH_2005; expected 4195100000.0
quietly summarize value if role == "ng_OH_2005"
assert r(N) == 1
scalar f2446 = r(mean)
display "ng_OH_2005 = " %20.6f f2446
* f2447 = el_OH_2005; expected 4585500000.0
quietly summarize value if role == "el_OH_2005"
assert r(N) == 1
scalar f2447 = r(mean)
display "el_OH_2005 = " %20.6f f2447
* f2448 = ng_over_el_OH_2005; expected 0.9148620652055393
scalar f2448 = f2446/f2447
display "ng_over_el_OH_2005 = " %20.6f f2448
* f2449 = ng_OK_2005; expected 692900000.0
quietly summarize value if role == "ng_OK_2005"
assert r(N) == 1
scalar f2449 = r(mean)
display "ng_OK_2005 = " %20.6f f2449
* f2450 = el_OK_2005; expected 1694700000.0
quietly summarize value if role == "el_OK_2005"
assert r(N) == 1
scalar f2450 = r(mean)
display "el_OK_2005 = " %20.6f f2450
* f2451 = ng_over_el_OK_2005; expected 0.40886292559155013
scalar f2451 = f2449/f2450
display "ng_over_el_OK_2005 = " %20.6f f2451
* f2452 = ng_OR_2005; expected 513500000.0
quietly summarize value if role == "ng_OR_2005"
assert r(N) == 1
scalar f2452 = r(mean)
display "ng_OR_2005 = " %20.6f f2452
* f2453 = el_OR_2005; expected 1330400000.0
quietly summarize value if role == "el_OR_2005"
assert r(N) == 1
scalar f2453 = r(mean)
display "el_OR_2005 = " %20.6f f2453
* f2454 = ng_over_el_OR_2005; expected 0.3859741431148527
scalar f2454 = f2452/f2453
display "ng_over_el_OR_2005 = " %20.6f f2454
* f2455 = ng_PA_2005; expected 3482900000.0
quietly summarize value if role == "ng_PA_2005"
assert r(N) == 1
scalar f2455 = r(mean)
display "ng_PA_2005 = " %20.6f f2455
* f2456 = el_PA_2005; expected 5289400000.0
quietly summarize value if role == "el_PA_2005"
assert r(N) == 1
scalar f2456 = r(mean)
display "el_PA_2005 = " %20.6f f2456
* f2457 = ng_over_el_PA_2005; expected 0.6584678791545355
scalar f2457 = f2455/f2456
display "ng_over_el_PA_2005 = " %20.6f f2457
* f2458 = ng_RI_2005; expected 282300000.0
quietly summarize value if role == "ng_RI_2005"
assert r(N) == 1
scalar f2458 = r(mean)
display "ng_RI_2005 = " %20.6f f2458
* f2459 = el_RI_2005; expected 413500000.0
quietly summarize value if role == "el_RI_2005"
assert r(N) == 1
scalar f2459 = r(mean)
display "el_RI_2005 = " %20.6f f2459
* f2460 = ng_over_el_RI_2005; expected 0.6827085852478839
scalar f2460 = f2458/f2459
display "ng_over_el_RI_2005 = " %20.6f f2460
* f2461 = ng_SC_2005; expected 423500000.0
quietly summarize value if role == "ng_SC_2005"
assert r(N) == 1
scalar f2461 = r(mean)
display "ng_SC_2005 = " %20.6f f2461
* f2462 = el_SC_2005; expected 2487100000.0
quietly summarize value if role == "el_SC_2005"
assert r(N) == 1
scalar f2462 = r(mean)
display "el_SC_2005 = " %20.6f f2462
* f2463 = ng_over_el_SC_2005; expected 0.17027863777089783
scalar f2463 = f2461/f2462
display "ng_over_el_SC_2005 = " %20.6f f2463
* f2464 = ng_SD_2005; expected 142600000.0
quietly summarize value if role == "ng_SD_2005"
assert r(N) == 1
scalar f2464 = r(mean)
display "ng_SD_2005 = " %20.6f f2464
* f2465 = el_SD_2005; expected 308700000.0
quietly summarize value if role == "el_SD_2005"
assert r(N) == 1
scalar f2465 = r(mean)
display "el_SD_2005 = " %20.6f f2465
* f2466 = ng_over_el_SD_2005; expected 0.46193715581470685
scalar f2466 = f2464/f2465
display "ng_over_el_SD_2005 = " %20.6f f2466
* f2467 = ng_TN_2005; expected 894700000.0
quietly summarize value if role == "ng_TN_2005"
assert r(N) == 1
scalar f2467 = r(mean)
display "ng_TN_2005 = " %20.6f f2467
* f2468 = el_TN_2005; expected 2872400000.0
quietly summarize value if role == "el_TN_2005"
assert r(N) == 1
scalar f2468 = r(mean)
display "el_TN_2005 = " %20.6f f2468
* f2469 = ng_over_el_TN_2005; expected 0.31148168778721624
scalar f2469 = f2467/f2468
display "ng_over_el_TN_2005 = " %20.6f f2469
* f2470 = ng_TX_2005; expected 2310400000.0
quietly summarize value if role == "ng_TX_2005"
assert r(N) == 1
scalar f2470 = r(mean)
display "ng_TX_2005 = " %20.6f f2470
* f2471 = el_TX_2005; expected 13831800000.0
quietly summarize value if role == "el_TX_2005"
assert r(N) == 1
scalar f2471 = r(mean)
display "el_TX_2005 = " %20.6f f2471
* f2472 = ng_over_el_TX_2005; expected 0.1670353822351393
scalar f2472 = f2470/f2471
display "ng_over_el_TX_2005 = " %20.6f f2472
* f2473 = ng_UT_2005; expected 563600000.0
quietly summarize value if role == "ng_UT_2005"
assert r(N) == 1
scalar f2473 = r(mean)
display "ng_UT_2005 = " %20.6f f2473
* f2474 = el_UT_2005; expected 568700000.0
quietly summarize value if role == "el_UT_2005"
assert r(N) == 1
scalar f2474 = r(mean)
display "el_UT_2005 = " %20.6f f2474
* f2475 = ng_over_el_UT_2005; expected 0.9910321786530684
scalar f2475 = f2473/f2474
display "ng_over_el_UT_2005 = " %20.6f f2475
* f2476 = ng_VA_2005; expected 1293100000.0
quietly summarize value if role == "ng_VA_2005"
assert r(N) == 1
scalar f2476 = r(mean)
display "ng_VA_2005 = " %20.6f f2476
* f2477 = el_VA_2005; expected 3645000000.0
quietly summarize value if role == "el_VA_2005"
assert r(N) == 1
scalar f2477 = r(mean)
display "el_VA_2005 = " %20.6f f2477
* f2478 = ng_over_el_VA_2005; expected 0.3547599451303155
scalar f2478 = f2476/f2477
display "ng_over_el_VA_2005 = " %20.6f f2478
* f2479 = ng_VT_2005; expected 37700000.0
quietly summarize value if role == "ng_VT_2005"
assert r(N) == 1
scalar f2479 = r(mean)
display "ng_VT_2005 = " %20.6f f2479
* f2480 = el_VT_2005; expected 283700000.0
quietly summarize value if role == "el_VT_2005"
assert r(N) == 1
scalar f2480 = r(mean)
display "el_VT_2005 = " %20.6f f2480
* f2481 = ng_over_el_VT_2005; expected 0.13288685230877686
scalar f2481 = f2479/f2480
display "ng_over_el_VT_2005 = " %20.6f f2481
* f2482 = ng_WA_2005; expected 868800000.0
quietly summarize value if role == "ng_WA_2005"
assert r(N) == 1
scalar f2482 = r(mean)
display "ng_WA_2005 = " %20.6f f2482
* f2483 = el_WA_2005; expected 2173400000.0
quietly summarize value if role == "el_WA_2005"
assert r(N) == 1
scalar f2483 = r(mean)
display "el_WA_2005 = " %20.6f f2483
* f2484 = ng_over_el_WA_2005; expected 0.3997423391920493
scalar f2484 = f2482/f2483
display "ng_over_el_WA_2005 = " %20.6f f2484
* f2485 = ng_WI_2005; expected 1565400000.0
quietly summarize value if role == "ng_WI_2005"
assert r(N) == 1
scalar f2485 = r(mean)
display "ng_WI_2005 = " %20.6f f2485
* f2486 = el_WI_2005; expected 2170500000.0
quietly summarize value if role == "el_WI_2005"
assert r(N) == 1
scalar f2486 = r(mean)
display "el_WI_2005 = " %20.6f f2486
* f2487 = ng_over_el_WI_2005; expected 0.7212163096060815
scalar f2487 = f2485/f2486
display "ng_over_el_WI_2005 = " %20.6f f2487
* f2488 = ng_WV_2005; expected 387300000.0
quietly summarize value if role == "ng_WV_2005"
assert r(N) == 1
scalar f2488 = r(mean)
display "ng_WV_2005 = " %20.6f f2488
* f2489 = el_WV_2005; expected 706500000.0
quietly summarize value if role == "el_WV_2005"
assert r(N) == 1
scalar f2489 = r(mean)
display "el_WV_2005 = " %20.6f f2489
* f2490 = ng_over_el_WV_2005; expected 0.5481953290870488
scalar f2490 = f2488/f2489
display "ng_over_el_WV_2005 = " %20.6f f2490
* f2491 = ng_WY_2005; expected 122800000.0
quietly summarize value if role == "ng_WY_2005"
assert r(N) == 1
scalar f2491 = r(mean)
display "ng_WY_2005 = " %20.6f f2491
* f2492 = el_WY_2005; expected 177700000.0
quietly summarize value if role == "el_WY_2005"
assert r(N) == 1
scalar f2492 = r(mean)
display "el_WY_2005 = " %20.6f f2492
* f2493 = ng_over_el_WY_2005; expected 0.691052335396736
scalar f2493 = f2491/f2492
display "ng_over_el_WY_2005 = " %20.6f f2493
* f2494 = ng_US_2005; expected 61196100000.0
quietly summarize value if role == "ng_US_2005"
assert r(N) == 1
scalar f2494 = r(mean)
display "ng_US_2005 = " %20.6f f2494
* f2495 = el_US_2005; expected 128392700000.0
quietly summarize value if role == "el_US_2005"
assert r(N) == 1
scalar f2495 = r(mean)
display "el_US_2005 = " %20.6f f2495
* f2496 = ng_over_el_US_2005; expected 0.476632238437232
scalar f2496 = f2494/f2495
display "ng_over_el_US_2005 = " %20.6f f2496
* f2497 = ng_AK_2006; expected 141000000.0
quietly summarize value if role == "ng_AK_2006"
assert r(N) == 1
scalar f2497 = r(mean)
display "ng_AK_2006 = " %20.6f f2497
* f2498 = el_AK_2006; expected 314400000.0
quietly summarize value if role == "el_AK_2006"
assert r(N) == 1
scalar f2498 = r(mean)
display "el_AK_2006 = " %20.6f f2498
* f2499 = ng_over_el_AK_2006; expected 0.4484732824427481
scalar f2499 = f2497/f2498
display "ng_over_el_AK_2006 = " %20.6f f2499
* f2500 = ng_AL_2006; expected 716900000.0
quietly summarize value if role == "ng_AL_2006"
assert r(N) == 1
scalar f2500 = r(mean)
display "ng_AL_2006 = " %20.6f f2500
* f2501 = el_AL_2006; expected 2824700000.0
quietly summarize value if role == "el_AL_2006"
assert r(N) == 1
scalar f2501 = r(mean)
display "el_AL_2006 = " %20.6f f2501
* f2502 = ng_over_el_AL_2006; expected 0.25379686338372215
scalar f2502 = f2500/f2501
display "ng_over_el_AL_2006 = " %20.6f f2502
* f2503 = ng_AR_2006; expected 445600000.0
quietly summarize value if role == "ng_AR_2006"
assert r(N) == 1
scalar f2503 = r(mean)
display "ng_AR_2006 = " %20.6f f2503
* f2504 = el_AR_2006; expected 1510700000.0
quietly summarize value if role == "el_AR_2006"
assert r(N) == 1
scalar f2504 = r(mean)
display "el_AR_2006 = " %20.6f f2504
* f2505 = ng_over_el_AR_2006; expected 0.29496260011915004
scalar f2505 = f2503/f2504
display "ng_over_el_AR_2006 = " %20.6f f2505
* f2506 = ng_AZ_2006; expected 588400000.0
quietly summarize value if role == "ng_AZ_2006"
assert r(N) == 1
scalar f2506 = r(mean)
display "ng_AZ_2006 = " %20.6f f2506
* f2507 = el_AZ_2006; expected 3041700000.0
quietly summarize value if role == "el_AZ_2006"
assert r(N) == 1
scalar f2507 = r(mean)
display "el_AZ_2006 = " %20.6f f2507
* f2508 = ng_over_el_AZ_2006; expected 0.19344445540322847
scalar f2508 = f2506/f2507
display "ng_over_el_AZ_2006 = " %20.6f f2508
* f2509 = ng_CA_2006; expected 5798000000.0
quietly summarize value if role == "ng_CA_2006"
assert r(N) == 1
scalar f2509 = r(mean)
display "ng_CA_2006 = " %20.6f f2509
* f2510 = el_CA_2006; expected 12875500000.0
quietly summarize value if role == "el_CA_2006"
assert r(N) == 1
scalar f2510 = r(mean)
display "el_CA_2006 = " %20.6f f2510
* f2511 = ng_over_el_CA_2006; expected 0.45031260921905947
scalar f2511 = f2509/f2510
display "ng_over_el_CA_2006 = " %20.6f f2511
* f2512 = ng_CO_2006; expected 1246400000.0
quietly summarize value if role == "ng_CO_2006"
assert r(N) == 1
scalar f2512 = r(mean)
display "ng_CO_2006 = " %20.6f f2512
* f2513 = el_CO_2006; expected 1529000000.0
quietly summarize value if role == "el_CO_2006"
assert r(N) == 1
scalar f2513 = r(mean)
display "el_CO_2006 = " %20.6f f2513
* f2514 = ng_over_el_CO_2006; expected 0.8151733158927403
scalar f2514 = f2512/f2513
display "ng_over_el_CO_2006 = " %20.6f f2514
* f2515 = ng_CT_2006; expected 691900000.0
quietly summarize value if role == "ng_CT_2006"
assert r(N) == 1
scalar f2515 = r(mean)
display "ng_CT_2006 = " %20.6f f2515
* f2516 = el_CT_2006; expected 2185100000.0
quietly summarize value if role == "el_CT_2006"
assert r(N) == 1
scalar f2516 = r(mean)
display "el_CT_2006 = " %20.6f f2516
* f2517 = ng_over_el_CT_2006; expected 0.31664454716031304
scalar f2517 = f2515/f2516
display "ng_over_el_CT_2006 = " %20.6f f2517
* f2518 = ng_DC_2006; expected 193600000.0
quietly summarize value if role == "ng_DC_2006"
assert r(N) == 1
scalar f2518 = r(mean)
display "ng_DC_2006 = " %20.6f f2518
* f2519 = el_DC_2006; expected 180000000.0
quietly summarize value if role == "el_DC_2006"
assert r(N) == 1
scalar f2519 = r(mean)
display "el_DC_2006 = " %20.6f f2519
* f2520 = ng_over_el_DC_2006; expected 1.0755555555555556
scalar f2520 = f2518/f2519
display "ng_over_el_DC_2006 = " %20.6f f2520
* f2521 = ng_DE_2006; expected 154300000.0
quietly summarize value if role == "ng_DE_2006"
assert r(N) == 1
scalar f2521 = r(mean)
display "ng_DE_2006 = " %20.6f f2521
* f2522 = el_DE_2006; expected 504600000.0
quietly summarize value if role == "el_DE_2006"
assert r(N) == 1
scalar f2522 = r(mean)
display "el_DE_2006 = " %20.6f f2522
* f2523 = ng_over_el_DE_2006; expected 0.30578676179151804
scalar f2523 = f2521/f2522
display "ng_over_el_DE_2006 = " %20.6f f2523
* f2524 = ng_FL_2006; expected 336900000.0
quietly summarize value if role == "ng_FL_2006"
assert r(N) == 1
scalar f2524 = r(mean)
display "ng_FL_2006 = " %20.6f f2524
* f2525 = el_FL_2006; expected 13263600000.0
quietly summarize value if role == "el_FL_2006"
assert r(N) == 1
scalar f2525 = r(mean)
display "el_FL_2006 = " %20.6f f2525
* f2526 = ng_over_el_FL_2006; expected 0.025400343798063874
scalar f2526 = f2524/f2525
display "ng_over_el_FL_2006 = " %20.6f f2526
* f2527 = ng_GA_2006; expected 2025200000.0
quietly summarize value if role == "ng_GA_2006"
assert r(N) == 1
scalar f2527 = r(mean)
display "ng_GA_2006 = " %20.6f f2527
* f2528 = el_GA_2006; expected 4857700000.0
quietly summarize value if role == "el_GA_2006"
assert r(N) == 1
scalar f2528 = r(mean)
display "el_GA_2006 = " %20.6f f2528
* f2529 = ng_over_el_GA_2006; expected 0.4169051197068572
scalar f2529 = f2527/f2528
display "ng_over_el_GA_2006 = " %20.6f f2529
* f2530 = ng_HI_2006; expected 18300000.0
quietly summarize value if role == "ng_HI_2006"
assert r(N) == 1
scalar f2530 = r(mean)
display "ng_HI_2006 = " %20.6f f2530
* f2531 = el_HI_2006; expected 743000000.0
quietly summarize value if role == "el_HI_2006"
assert r(N) == 1
scalar f2531 = r(mean)
display "el_HI_2006 = " %20.6f f2531
* f2532 = ng_over_el_HI_2006; expected 0.024629878869448184
scalar f2532 = f2530/f2531
display "ng_over_el_HI_2006 = " %20.6f f2532
* f2533 = ng_IA_2006; expected 768100000.0
quietly summarize value if role == "ng_IA_2006"
assert r(N) == 1
scalar f2533 = r(mean)
display "ng_IA_2006 = " %20.6f f2533
* f2534 = el_IA_2006; expected 1285300000.0
quietly summarize value if role == "el_IA_2006"
assert r(N) == 1
scalar f2534 = r(mean)
display "el_IA_2006 = " %20.6f f2534
* f2535 = ng_over_el_IA_2006; expected 0.597603672294406
scalar f2535 = f2533/f2534
display "ng_over_el_IA_2006 = " %20.6f f2535
* f2536 = ng_ID_2006; expected 275000000.0
quietly summarize value if role == "ng_ID_2006"
assert r(N) == 1
scalar f2536 = r(mean)
display "ng_ID_2006 = " %20.6f f2536
* f2537 = el_ID_2006; expected 500200000.0
quietly summarize value if role == "el_ID_2006"
assert r(N) == 1
scalar f2537 = r(mean)
display "el_ID_2006 = " %20.6f f2537
* f2538 = ng_over_el_ID_2006; expected 0.549780087964814
scalar f2538 = f2536/f2537
display "ng_over_el_ID_2006 = " %20.6f f2538
* f2539 = ng_IL_2006; expected 4452200000.0
quietly summarize value if role == "ng_IL_2006"
assert r(N) == 1
scalar f2539 = r(mean)
display "ng_IL_2006 = " %20.6f f2539
* f2540 = el_IL_2006; expected 3907200000.0
quietly summarize value if role == "el_IL_2006"
assert r(N) == 1
scalar f2540 = r(mean)
display "el_IL_2006 = " %20.6f f2540
* f2541 = ng_over_el_IL_2006; expected 1.139486076986077
scalar f2541 = f2539/f2540
display "ng_over_el_IL_2006 = " %20.6f f2541
* f2542 = ng_IN_2006; expected 1665800000.0
quietly summarize value if role == "ng_IN_2006"
assert r(N) == 1
scalar f2542 = r(mean)
display "ng_IN_2006 = " %20.6f f2542
* f2543 = el_IN_2006; expected 2655400000.0
quietly summarize value if role == "el_IN_2006"
assert r(N) == 1
scalar f2543 = r(mean)
display "el_IN_2006 = " %20.6f f2543
* f2544 = ng_over_el_IN_2006; expected 0.6273254500263614
scalar f2544 = f2542/f2543
display "ng_over_el_IN_2006 = " %20.6f f2544
* f2545 = ng_KS_2006; expected 752900000.0
quietly summarize value if role == "ng_KS_2006"
assert r(N) == 1
scalar f2545 = r(mean)
display "ng_KS_2006 = " %20.6f f2545
* f2546 = el_KS_2006; expected 1114300000.0
quietly summarize value if role == "el_KS_2006"
assert r(N) == 1
scalar f2546 = r(mean)
display "el_KS_2006 = " %20.6f f2546
* f2547 = ng_over_el_KS_2006; expected 0.6756708247330162
scalar f2547 = f2545/f2546
display "ng_over_el_KS_2006 = " %20.6f f2547
* f2548 = ng_KY_2006; expected 669900000.0
quietly summarize value if role == "ng_KY_2006"
assert r(N) == 1
scalar f2548 = r(mean)
display "ng_KY_2006 = " %20.6f f2548
* f2549 = el_KY_2006; expected 1821800000.0
quietly summarize value if role == "el_KY_2006"
assert r(N) == 1
scalar f2549 = r(mean)
display "el_KY_2006 = " %20.6f f2549
* f2550 = ng_over_el_KY_2006; expected 0.3677132506312438
scalar f2550 = f2548/f2549
display "ng_over_el_KY_2006 = " %20.6f f2550
* f2551 = ng_LA_2006; expected 490200000.0
quietly summarize value if role == "ng_LA_2006"
assert r(N) == 1
scalar f2551 = r(mean)
display "ng_LA_2006 = " %20.6f f2551
* f2552 = el_LA_2006; expected 2568200000.0
quietly summarize value if role == "el_LA_2006"
assert r(N) == 1
scalar f2552 = r(mean)
display "el_LA_2006 = " %20.6f f2552
* f2553 = ng_over_el_LA_2006; expected 0.19087298497001792
scalar f2553 = f2551/f2552
display "ng_over_el_LA_2006 = " %20.6f f2553
* f2554 = ng_MA_2006; expected 1834600000.0
quietly summarize value if role == "ng_MA_2006"
assert r(N) == 1
scalar f2554 = r(mean)
display "ng_MA_2006 = " %20.6f f2554
* f2555 = el_MA_2006; expected 3257300000.0
quietly summarize value if role == "el_MA_2006"
assert r(N) == 1
scalar f2555 = r(mean)
display "el_MA_2006 = " %20.6f f2555
* f2556 = ng_over_el_MA_2006; expected 0.5632272127221932
scalar f2556 = f2554/f2555
display "ng_over_el_MA_2006 = " %20.6f f2556
* f2557 = ng_MD_2006; expected 1167200000.0
quietly summarize value if role == "ng_MD_2006"
assert r(N) == 1
scalar f2557 = r(mean)
display "ng_MD_2006 = " %20.6f f2557
* f2558 = el_MD_2006; expected 2613600000.0
quietly summarize value if role == "el_MD_2006"
assert r(N) == 1
scalar f2558 = r(mean)
display "el_MD_2006 = " %20.6f f2558
* f2559 = ng_over_el_MD_2006; expected 0.4465870829507193
scalar f2559 = f2557/f2558
display "ng_over_el_MD_2006 = " %20.6f f2559
* f2560 = ng_ME_2006; expected 17600000.0
quietly summarize value if role == "ng_ME_2006"
assert r(N) == 1
scalar f2560 = r(mean)
display "ng_ME_2006 = " %20.6f f2560
* f2561 = el_ME_2006; expected 600500000.0
quietly summarize value if role == "el_ME_2006"
assert r(N) == 1
scalar f2561 = r(mean)
display "el_ME_2006 = " %20.6f f2561
* f2562 = ng_over_el_ME_2006; expected 0.029308909242298085
scalar f2562 = f2560/f2561
display "ng_over_el_ME_2006 = " %20.6f f2562
* f2563 = ng_MI_2006; expected 3779800000.0
quietly summarize value if role == "ng_MI_2006"
assert r(N) == 1
scalar f2563 = r(mean)
display "ng_MI_2006 = " %20.6f f2563
* f2564 = el_MI_2006; expected 3381900000.0
quietly summarize value if role == "el_MI_2006"
assert r(N) == 1
scalar f2564 = r(mean)
display "el_MI_2006 = " %20.6f f2564
* f2565 = ng_over_el_MI_2006; expected 1.1176557556403206
scalar f2565 = f2563/f2564
display "ng_over_el_MI_2006 = " %20.6f f2565
* f2566 = ng_MN_2006; expected 1367200000.0
quietly summarize value if role == "ng_MN_2006"
assert r(N) == 1
scalar f2566 = r(mean)
display "ng_MN_2006 = " %20.6f f2566
* f2567 = el_MN_2006; expected 1905100000.0
quietly summarize value if role == "el_MN_2006"
assert r(N) == 1
scalar f2567 = r(mean)
display "el_MN_2006 = " %20.6f f2567
* f2568 = ng_over_el_MN_2006; expected 0.7176526166605428
scalar f2568 = f2566/f2567
display "ng_over_el_MN_2006 = " %20.6f f2568
* f2569 = ng_MO_2006; expected 1359400000.0
quietly summarize value if role == "ng_MO_2006"
assert r(N) == 1
scalar f2569 = r(mean)
display "ng_MO_2006 = " %20.6f f2569
* f2570 = el_MO_2006; expected 2519500000.0
quietly summarize value if role == "el_MO_2006"
assert r(N) == 1
scalar f2570 = r(mean)
display "el_MO_2006 = " %20.6f f2570
* f2571 = ng_over_el_MO_2006; expected 0.5395514983131574
scalar f2571 = f2569/f2570
display "ng_over_el_MO_2006 = " %20.6f f2571
* f2572 = ng_MS_2006; expected 314700000.0
quietly summarize value if role == "ng_MS_2006"
assert r(N) == 1
scalar f2572 = r(mean)
display "ng_MS_2006 = " %20.6f f2572
* f2573 = el_MS_2006; expected 1764900000.0
quietly summarize value if role == "el_MS_2006"
assert r(N) == 1
scalar f2573 = r(mean)
display "el_MS_2006 = " %20.6f f2573
* f2574 = ng_over_el_MS_2006; expected 0.17831038585755568
scalar f2574 = f2572/f2573
display "ng_over_el_MS_2006 = " %20.6f f2574
* f2575 = ng_MT_2006; expected 219000000.0
quietly summarize value if role == "ng_MT_2006"
assert r(N) == 1
scalar f2575 = r(mean)
display "ng_MT_2006 = " %20.6f f2575
* f2576 = el_MT_2006; expected 363900000.0
quietly summarize value if role == "el_MT_2006"
assert r(N) == 1
scalar f2576 = r(mean)
display "el_MT_2006 = " %20.6f f2576
* f2577 = ng_over_el_MT_2006; expected 0.6018136850783182
scalar f2577 = f2575/f2576
display "ng_over_el_MT_2006 = " %20.6f f2577
* f2578 = ng_NC_2006; expected 956700000.0
quietly summarize value if role == "ng_NC_2006"
assert r(N) == 1
scalar f2578 = r(mean)
display "ng_NC_2006 = " %20.6f f2578
* f2579 = el_NC_2006; expected 4818200000.0
quietly summarize value if role == "el_NC_2006"
assert r(N) == 1
scalar f2579 = r(mean)
display "el_NC_2006 = " %20.6f f2579
* f2580 = ng_over_el_NC_2006; expected 0.1985596280768752
scalar f2580 = f2578/f2579
display "ng_over_el_NC_2006 = " %20.6f f2580
* f2581 = ng_ND_2006; expected 104200000.0
quietly summarize value if role == "ng_ND_2006"
assert r(N) == 1
scalar f2581 = r(mean)
display "ng_ND_2006 = " %20.6f f2581
* f2582 = el_ND_2006; expected 275000000.0
quietly summarize value if role == "el_ND_2006"
assert r(N) == 1
scalar f2582 = r(mean)
display "el_ND_2006 = " %20.6f f2582
* f2583 = ng_over_el_ND_2006; expected 0.3789090909090909
scalar f2583 = f2581/f2582
display "ng_over_el_ND_2006 = " %20.6f f2583
* f2584 = ng_NE_2006; expected 405600000.0
quietly summarize value if role == "ng_NE_2006"
assert r(N) == 1
scalar f2584 = r(mean)
display "ng_NE_2006 = " %20.6f f2584
* f2585 = el_NE_2006; expected 688800000.0
quietly summarize value if role == "el_NE_2006"
assert r(N) == 1
scalar f2585 = r(mean)
display "el_NE_2006 = " %20.6f f2585
* f2586 = ng_over_el_NE_2006; expected 0.5888501742160279
scalar f2586 = f2584/f2585
display "ng_over_el_NE_2006 = " %20.6f f2586
* f2587 = ng_NH_2006; expected 110000000.0
quietly summarize value if role == "ng_NH_2006"
assert r(N) == 1
scalar f2587 = r(mean)
display "ng_NH_2006 = " %20.6f f2587
* f2588 = el_NH_2006; expected 646100000.0
quietly summarize value if role == "el_NH_2006"
assert r(N) == 1
scalar f2588 = r(mean)
display "el_NH_2006 = " %20.6f f2588
* f2589 = ng_over_el_NH_2006; expected 0.17025228292833927
scalar f2589 = f2587/f2588
display "ng_over_el_NH_2006 = " %20.6f f2589
* f2590 = ng_NJ_2006; expected 2940300000.0
quietly summarize value if role == "ng_NJ_2006"
assert r(N) == 1
scalar f2590 = r(mean)
display "ng_NJ_2006 = " %20.6f f2590
* f2591 = el_NJ_2006; expected 3676200000.0
quietly summarize value if role == "el_NJ_2006"
assert r(N) == 1
scalar f2591 = r(mean)
display "el_NJ_2006 = " %20.6f f2591
* f2592 = ng_over_el_NJ_2006; expected 0.7998204667863554
scalar f2592 = f2590/f2591
display "ng_over_el_NJ_2006 = " %20.6f f2592
* f2593 = ng_NM_2006; expected 384700000.0
quietly summarize value if role == "ng_NM_2006"
assert r(N) == 1
scalar f2593 = r(mean)
display "ng_NM_2006 = " %20.6f f2593
* f2594 = el_NM_2006; expected 544300000.0
quietly summarize value if role == "el_NM_2006"
assert r(N) == 1
scalar f2594 = r(mean)
display "el_NM_2006 = " %20.6f f2594
* f2595 = ng_over_el_NM_2006; expected 0.7067793496233694
scalar f2595 = f2593/f2594
display "ng_over_el_NM_2006 = " %20.6f f2595
* f2596 = ng_NV_2006; expected 542900000.0
quietly summarize value if role == "ng_NV_2006"
assert r(N) == 1
scalar f2596 = r(mean)
display "ng_NV_2006 = " %20.6f f2596
* f2597 = el_NV_2006; expected 1327000000.0
quietly summarize value if role == "el_NV_2006"
assert r(N) == 1
scalar f2597 = r(mean)
display "el_NV_2006 = " %20.6f f2597
* f2598 = ng_over_el_NV_2006; expected 0.4091183119819141
scalar f2598 = f2596/f2597
display "ng_over_el_NV_2006 = " %20.6f f2598
* f2599 = ng_NY_2006; expected 5471600000.0
quietly summarize value if role == "ng_NY_2006"
assert r(N) == 1
scalar f2599 = r(mean)
display "ng_NY_2006 = " %20.6f f2599
* f2600 = el_NY_2006; expected 8181200000.0
quietly summarize value if role == "el_NY_2006"
assert r(N) == 1
scalar f2600 = r(mean)
display "el_NY_2006 = " %20.6f f2600
* f2601 = ng_over_el_NY_2006; expected 0.6688016427907887
scalar f2601 = f2599/f2600
display "ng_over_el_NY_2006 = " %20.6f f2601
* f2602 = ng_OH_2006; expected 3917800000.0
quietly summarize value if role == "ng_OH_2006"
assert r(N) == 1
scalar f2602 = r(mean)
display "ng_OH_2006 = " %20.6f f2602
* f2603 = el_OH_2006; expected 4800800000.0
quietly summarize value if role == "el_OH_2006"
assert r(N) == 1
scalar f2603 = r(mean)
display "el_OH_2006 = " %20.6f f2603
* f2604 = ng_over_el_OH_2006; expected 0.8160723212797867
scalar f2604 = f2602/f2603
display "ng_over_el_OH_2006 = " %20.6f f2604
* f2605 = ng_OK_2006; expected 706600000.0
quietly summarize value if role == "ng_OK_2006"
assert r(N) == 1
scalar f2605 = r(mean)
display "ng_OK_2006 = " %20.6f f2605
* f2606 = el_OK_2006; expected 1854300000.0
quietly summarize value if role == "el_OK_2006"
assert r(N) == 1
scalar f2606 = r(mean)
display "el_OK_2006 = " %20.6f f2606
* f2607 = ng_over_el_OK_2006; expected 0.3810602383648816
scalar f2607 = f2605/f2606
display "ng_over_el_OK_2006 = " %20.6f f2607
* f2608 = ng_OR_2006; expected 596400000.0
quietly summarize value if role == "ng_OR_2006"
assert r(N) == 1
scalar f2608 = r(mean)
display "ng_OR_2006 = " %20.6f f2608
* f2609 = el_OR_2006; expected 1418800000.0
quietly summarize value if role == "el_OR_2006"
assert r(N) == 1
scalar f2609 = r(mean)
display "el_OR_2006 = " %20.6f f2609
* f2610 = ng_over_el_OR_2006; expected 0.42035522977163803
scalar f2610 = f2608/f2609
display "ng_over_el_OR_2006 = " %20.6f f2610
* f2611 = ng_PA_2006; expected 3385600000.0
quietly summarize value if role == "ng_PA_2006"
assert r(N) == 1
scalar f2611 = r(mean)
display "ng_PA_2006 = " %20.6f f2611
* f2612 = el_PA_2006; expected 5359000000.0
quietly summarize value if role == "el_PA_2006"
assert r(N) == 1
scalar f2612 = r(mean)
display "el_PA_2006 = " %20.6f f2612
* f2613 = ng_over_el_PA_2006; expected 0.6317596566523606
scalar f2613 = f2611/f2612
display "ng_over_el_PA_2006 = " %20.6f f2613
* f2614 = ng_RI_2006; expected 296600000.0
quietly summarize value if role == "ng_RI_2006"
assert r(N) == 1
scalar f2614 = r(mean)
display "ng_RI_2006 = " %20.6f f2614
* f2615 = el_RI_2006; expected 454700000.0
quietly summarize value if role == "el_RI_2006"
assert r(N) == 1
scalar f2615 = r(mean)
display "el_RI_2006 = " %20.6f f2615
* f2616 = ng_over_el_RI_2006; expected 0.652298218605674
scalar f2616 = f2614/f2615
display "ng_over_el_RI_2006 = " %20.6f f2616
* f2617 = ng_SC_2006; expected 432700000.0
quietly summarize value if role == "ng_SC_2006"
assert r(N) == 1
scalar f2617 = r(mean)
display "ng_SC_2006 = " %20.6f f2617
* f2618 = el_SC_2006; expected 2576300000.0
quietly summarize value if role == "el_SC_2006"
assert r(N) == 1
scalar f2618 = r(mean)
display "el_SC_2006 = " %20.6f f2618
* f2619 = ng_over_el_SC_2006; expected 0.16795404261926017
scalar f2619 = f2617/f2618
display "ng_over_el_SC_2006 = " %20.6f f2619
* f2620 = ng_SD_2006; expected 127900000.0
quietly summarize value if role == "ng_SD_2006"
assert r(N) == 1
scalar f2620 = r(mean)
display "ng_SD_2006 = " %20.6f f2620
* f2621 = el_SD_2006; expected 317300000.0
quietly summarize value if role == "el_SD_2006"
assert r(N) == 1
scalar f2621 = r(mean)
display "el_SD_2006 = " %20.6f f2621
* f2622 = ng_over_el_SD_2006; expected 0.40308855972265994
scalar f2622 = f2620/f2621
display "ng_over_el_SD_2006 = " %20.6f f2622
* f2623 = ng_TN_2006; expected 899400000.0
quietly summarize value if role == "ng_TN_2006"
assert r(N) == 1
scalar f2623 = r(mean)
display "ng_TN_2006 = " %20.6f f2623
* f2624 = el_TN_2006; expected 3164300000.0
quietly summarize value if role == "el_TN_2006"
assert r(N) == 1
scalar f2624 = r(mean)
display "el_TN_2006 = " %20.6f f2624
* f2625 = ng_over_el_TN_2006; expected 0.2842334797585564
scalar f2625 = f2623/f2624
display "ng_over_el_TN_2006 = " %20.6f f2625
* f2626 = ng_TX_2006; expected 2179200000.0
quietly summarize value if role == "ng_TX_2006"
assert r(N) == 1
scalar f2626 = r(mean)
display "ng_TX_2006 = " %20.6f f2626
* f2627 = el_TX_2006; expected 16307400000.0
quietly summarize value if role == "el_TX_2006"
assert r(N) == 1
scalar f2627 = r(mean)
display "el_TX_2006 = " %20.6f f2627
* f2628 = ng_over_el_TX_2006; expected 0.13363258398027889
scalar f2628 = f2626/f2627
display "ng_over_el_TX_2006 = " %20.6f f2628
* f2629 = ng_UT_2006; expected 661400000.0
quietly summarize value if role == "ng_UT_2006"
assert r(N) == 1
scalar f2629 = r(mean)
display "ng_UT_2006 = " %20.6f f2629
* f2630 = el_UT_2006; expected 625200000.0
quietly summarize value if role == "el_UT_2006"
assert r(N) == 1
scalar f2630 = r(mean)
display "el_UT_2006 = " %20.6f f2630
* f2631 = ng_over_el_UT_2006; expected 1.0579014715291106
scalar f2631 = f2629/f2630
display "ng_over_el_UT_2006 = " %20.6f f2631
* f2632 = ng_VA_2006; expected 1161400000.0
quietly summarize value if role == "ng_VA_2006"
assert r(N) == 1
scalar f2632 = r(mean)
display "ng_VA_2006 = " %20.6f f2632
* f2633 = el_VA_2006; expected 3641800000.0
quietly summarize value if role == "el_VA_2006"
assert r(N) == 1
scalar f2633 = r(mean)
display "el_VA_2006 = " %20.6f f2633
* f2634 = ng_over_el_VA_2006; expected 0.3189082321928717
scalar f2634 = f2632/f2633
display "ng_over_el_VA_2006 = " %20.6f f2634
* f2635 = ng_VT_2006; expected 40800000.0
quietly summarize value if role == "ng_VT_2006"
assert r(N) == 1
scalar f2635 = r(mean)
display "ng_VT_2006 = " %20.6f f2635
* f2636 = el_VT_2006; expected 286900000.0
quietly summarize value if role == "el_VT_2006"
assert r(N) == 1
scalar f2636 = r(mean)
display "el_VT_2006 = " %20.6f f2636
* f2637 = ng_over_el_VT_2006; expected 0.14220982920878356
scalar f2637 = f2635/f2636
display "ng_over_el_VT_2006 = " %20.6f f2637
* f2638 = ng_WA_2006; expected 1008600000.0
quietly summarize value if role == "ng_WA_2006"
assert r(N) == 1
scalar f2638 = r(mean)
display "ng_WA_2006 = " %20.6f f2638
* f2639 = el_WA_2006; expected 2349900000.0
quietly summarize value if role == "el_WA_2006"
assert r(N) == 1
scalar f2639 = r(mean)
display "el_WA_2006 = " %20.6f f2639
* f2640 = ng_over_el_WA_2006; expected 0.42920975360653646
scalar f2640 = f2638/f2639
display "ng_over_el_WA_2006 = " %20.6f f2640
* f2641 = ng_WI_2006; expected 1467300000.0
quietly summarize value if role == "ng_WI_2006"
assert r(N) == 1
scalar f2641 = r(mean)
display "ng_WI_2006 = " %20.6f f2641
* f2642 = el_WI_2006; expected 2288800000.0
quietly summarize value if role == "el_WI_2006"
assert r(N) == 1
scalar f2642 = r(mean)
display "el_WI_2006 = " %20.6f f2642
* f2643 = ng_over_el_WI_2006; expected 0.6410782943026914
scalar f2643 = f2641/f2642
display "ng_over_el_WI_2006 = " %20.6f f2643
* f2644 = ng_WV_2006; expected 410600000.0
quietly summarize value if role == "ng_WV_2006"
assert r(N) == 1
scalar f2644 = r(mean)
display "ng_WV_2006 = " %20.6f f2644
* f2645 = el_WV_2006; expected 699600000.0
quietly summarize value if role == "el_WV_2006"
assert r(N) == 1
scalar f2645 = r(mean)
display "el_WV_2006 = " %20.6f f2645
* f2646 = ng_over_el_WV_2006; expected 0.5869068038879359
scalar f2646 = f2644/f2645
display "ng_over_el_WV_2006 = " %20.6f f2646
* f2647 = ng_WY_2006; expected 135400000.0
quietly summarize value if role == "ng_WY_2006"
assert r(N) == 1
scalar f2647 = r(mean)
display "ng_WY_2006 = " %20.6f f2647
* f2648 = el_WY_2006; expected 191200000.0
quietly summarize value if role == "el_WY_2006"
assert r(N) == 1
scalar f2648 = r(mean)
display "el_WY_2006 = " %20.6f f2648
* f2649 = ng_over_el_WY_2006; expected 0.7081589958158996
scalar f2649 = f2647/f2648
display "ng_over_el_WY_2006 = " %20.6f f2649
* f2650 = ng_US_2006; expected 59833600000.0
quietly summarize value if role == "ng_US_2006"
assert r(N) == 1
scalar f2650 = r(mean)
display "ng_US_2006 = " %20.6f f2650
* f2651 = el_US_2006; expected 140582400000.0
quietly summarize value if role == "el_US_2006"
assert r(N) == 1
scalar f2651 = r(mean)
display "el_US_2006 = " %20.6f f2651
* f2652 = ng_over_el_US_2006; expected 0.42561230993353366
scalar f2652 = f2650/f2651
display "ng_over_el_US_2006 = " %20.6f f2652
* f2653 = ng_AK_2007; expected 172200000.0
quietly summarize value if role == "ng_AK_2007"
assert r(N) == 1
scalar f2653 = r(mean)
display "ng_AK_2007 = " %20.6f f2653
* f2654 = el_AK_2007; expected 321000000.0
quietly summarize value if role == "el_AK_2007"
assert r(N) == 1
scalar f2654 = r(mean)
display "el_AK_2007 = " %20.6f f2654
* f2655 = ng_over_el_AK_2007; expected 0.5364485981308411
scalar f2655 = f2653/f2654
display "ng_over_el_AK_2007 = " %20.6f f2655
* f2656 = ng_AL_2007; expected 643600000.0
quietly summarize value if role == "ng_AL_2007"
assert r(N) == 1
scalar f2656 = r(mean)
display "ng_AL_2007 = " %20.6f f2656
* f2657 = el_AL_2007; expected 3056800000.0
quietly summarize value if role == "el_AL_2007"
assert r(N) == 1
scalar f2657 = r(mean)
display "el_AL_2007 = " %20.6f f2657
* f2658 = ng_over_el_AL_2007; expected 0.21054697723109134
scalar f2658 = f2656/f2657
display "ng_over_el_AL_2007 = " %20.6f f2658
* f2659 = ng_AR_2007; expected 428100000.0
quietly summarize value if role == "ng_AR_2007"
assert r(N) == 1
scalar f2659 = r(mean)
display "ng_AR_2007 = " %20.6f f2659
* f2660 = el_AR_2007; expected 1520500000.0
quietly summarize value if role == "el_AR_2007"
assert r(N) == 1
scalar f2660 = r(mean)
display "el_AR_2007 = " %20.6f f2660
* f2661 = ng_over_el_AR_2007; expected 0.28155212101282473
scalar f2661 = f2659/f2660
display "ng_over_el_AR_2007 = " %20.6f f2661
* f2662 = ng_AZ_2007; expected 659500000.0
quietly summarize value if role == "ng_AZ_2007"
assert r(N) == 1
scalar f2662 = r(mean)
display "ng_AZ_2007 = " %20.6f f2662
* f2663 = el_AZ_2007; expected 3327600000.0
quietly summarize value if role == "el_AZ_2007"
assert r(N) == 1
scalar f2663 = r(mean)
display "el_AZ_2007 = " %20.6f f2663
* f2664 = ng_over_el_AZ_2007; expected 0.19819088832792403
scalar f2664 = f2662/f2663
display "ng_over_el_AZ_2007 = " %20.6f f2664
* f2665 = ng_CA_2007; expected 5696800000.0
quietly summarize value if role == "ng_CA_2007"
assert r(N) == 1
scalar f2665 = r(mean)
display "ng_CA_2007 = " %20.6f f2665
* f2666 = el_CA_2007; expected 12859800000.0
quietly summarize value if role == "el_CA_2007"
assert r(N) == 1
scalar f2666 = r(mean)
display "el_CA_2007 = " %20.6f f2666
* f2667 = ng_over_el_CA_2007; expected 0.4429928925799779
scalar f2667 = f2665/f2666
display "ng_over_el_CA_2007 = " %20.6f f2667
* f2668 = ng_CO_2007; expected 1157800000.0
quietly summarize value if role == "ng_CO_2007"
assert r(N) == 1
scalar f2668 = r(mean)
display "ng_CO_2007 = " %20.6f f2668
* f2669 = el_CO_2007; expected 1631700000.0
quietly summarize value if role == "el_CO_2007"
assert r(N) == 1
scalar f2669 = r(mean)
display "el_CO_2007 = " %20.6f f2669
* f2670 = ng_over_el_CO_2007; expected 0.7095667095667095
scalar f2670 = f2668/f2669
display "ng_over_el_CO_2007 = " %20.6f f2670
* f2671 = ng_CT_2007; expected 710500000.0
quietly summarize value if role == "ng_CT_2007"
assert r(N) == 1
scalar f2671 = r(mean)
display "ng_CT_2007 = " %20.6f f2671
* f2672 = el_CT_2007; expected 2555600000.0
quietly summarize value if role == "el_CT_2007"
assert r(N) == 1
scalar f2672 = r(mean)
display "el_CT_2007 = " %20.6f f2672
* f2673 = ng_over_el_CT_2007; expected 0.27801690405384255
scalar f2673 = f2671/f2672
display "ng_over_el_CT_2007 = " %20.6f f2673
* f2674 = ng_DC_2007; expected 209500000.0
quietly summarize value if role == "ng_DC_2007"
assert r(N) == 1
scalar f2674 = r(mean)
display "ng_DC_2007 = " %20.6f f2674
* f2675 = el_DC_2007; expected 220200000.0
quietly summarize value if role == "el_DC_2007"
assert r(N) == 1
scalar f2675 = r(mean)
display "el_DC_2007 = " %20.6f f2675
* f2676 = ng_over_el_DC_2007; expected 0.9514078110808356
scalar f2676 = f2674/f2675
display "ng_over_el_DC_2007 = " %20.6f f2676
* f2677 = ng_DE_2007; expected 162100000.0
quietly summarize value if role == "ng_DE_2007"
assert r(N) == 1
scalar f2677 = r(mean)
display "ng_DE_2007 = " %20.6f f2677
* f2678 = el_DE_2007; expected 588400000.0
quietly summarize value if role == "el_DE_2007"
assert r(N) == 1
scalar f2678 = r(mean)
display "el_DE_2007 = " %20.6f f2678
* f2679 = ng_over_el_DE_2007; expected 0.27549286199864037
scalar f2679 = f2677/f2678
display "ng_over_el_DE_2007 = " %20.6f f2679
* f2680 = ng_FL_2007; expected 310500000.0
quietly summarize value if role == "ng_FL_2007"
assert r(N) == 1
scalar f2680 = r(mean)
display "ng_FL_2007 = " %20.6f f2680
* f2681 = el_FL_2007; expected 13222600000.0
quietly summarize value if role == "el_FL_2007"
assert r(N) == 1
scalar f2681 = r(mean)
display "el_FL_2007 = " %20.6f f2681
* f2682 = ng_over_el_FL_2007; expected 0.023482522348100977
scalar f2682 = f2680/f2681
display "ng_over_el_FL_2007 = " %20.6f f2682
* f2683 = ng_GA_2007; expected 1961500000.0
quietly summarize value if role == "ng_GA_2007"
assert r(N) == 1
scalar f2683 = r(mean)
display "ng_GA_2007 = " %20.6f f2683
* f2684 = el_GA_2007; expected 5113600000.0
quietly summarize value if role == "el_GA_2007"
assert r(N) == 1
scalar f2684 = r(mean)
display "el_GA_2007 = " %20.6f f2684
* f2685 = ng_over_el_GA_2007; expected 0.38358494993742176
scalar f2685 = f2683/f2684
display "ng_over_el_GA_2007 = " %20.6f f2685
* f2686 = ng_HI_2007; expected 17300000.0
quietly summarize value if role == "ng_HI_2007"
assert r(N) == 1
scalar f2686 = r(mean)
display "ng_HI_2007 = " %20.6f f2686
* f2687 = el_HI_2007; expected 772100000.0
quietly summarize value if role == "el_HI_2007"
assert r(N) == 1
scalar f2687 = r(mean)
display "el_HI_2007 = " %20.6f f2687
* f2688 = ng_over_el_HI_2007; expected 0.022406424038337
scalar f2688 = f2686/f2687
display "ng_over_el_HI_2007 = " %20.6f f2688
* f2689 = ng_IA_2007; expected 796800000.0
quietly summarize value if role == "ng_IA_2007"
assert r(N) == 1
scalar f2689 = r(mean)
display "ng_IA_2007 = " %20.6f f2689
* f2690 = el_IA_2007; expected 1328200000.0
quietly summarize value if role == "el_IA_2007"
assert r(N) == 1
scalar f2690 = r(mean)
display "el_IA_2007 = " %20.6f f2690
* f2691 = ng_over_el_IA_2007; expected 0.5999096521608192
scalar f2691 = f2689/f2690
display "ng_over_el_IA_2007 = " %20.6f f2691
* f2692 = ng_ID_2007; expected 268600000.0
quietly summarize value if role == "ng_ID_2007"
assert r(N) == 1
scalar f2692 = r(mean)
display "ng_ID_2007 = " %20.6f f2692
* f2693 = el_ID_2007; expected 530300000.0
quietly summarize value if role == "el_ID_2007"
assert r(N) == 1
scalar f2693 = r(mean)
display "el_ID_2007 = " %20.6f f2693
* f2694 = ng_over_el_ID_2007; expected 0.506505751461437
scalar f2694 = f2692/f2693
display "ng_over_el_ID_2007 = " %20.6f f2694
* f2695 = ng_IL_2007; expected 4659600000.0
quietly summarize value if role == "ng_IL_2007"
assert r(N) == 1
scalar f2695 = r(mean)
display "ng_IL_2007 = " %20.6f f2695
* f2696 = el_IL_2007; expected 4863300000.0
quietly summarize value if role == "el_IL_2007"
assert r(N) == 1
scalar f2696 = r(mean)
display "el_IL_2007 = " %20.6f f2696
* f2697 = ng_over_el_IL_2007; expected 0.9581148602800568
scalar f2697 = f2695/f2696
display "ng_over_el_IL_2007 = " %20.6f f2697
* f2698 = ng_IN_2007; expected 1609300000.0
quietly summarize value if role == "ng_IN_2007"
assert r(N) == 1
scalar f2698 = r(mean)
display "ng_IN_2007 = " %20.6f f2698
* f2699 = el_IN_2007; expected 2862300000.0
quietly summarize value if role == "el_IN_2007"
assert r(N) == 1
scalar f2699 = r(mean)
display "el_IN_2007 = " %20.6f f2699
* f2700 = ng_over_el_IN_2007; expected 0.5622401565174859
scalar f2700 = f2698/f2699
display "ng_over_el_IN_2007 = " %20.6f f2700
* f2701 = ng_KS_2007; expected 818300000.0
quietly summarize value if role == "ng_KS_2007"
assert r(N) == 1
scalar f2701 = r(mean)
display "ng_KS_2007 = " %20.6f f2701
* f2702 = el_KS_2007; expected 1131200000.0
quietly summarize value if role == "el_KS_2007"
assert r(N) == 1
scalar f2702 = r(mean)
display "el_KS_2007 = " %20.6f f2702
* f2703 = ng_over_el_KS_2007; expected 0.7233910891089109
scalar f2703 = f2701/f2702
display "ng_over_el_KS_2007 = " %20.6f f2703
* f2704 = ng_KY_2007; expected 621000000.0
quietly summarize value if role == "ng_KY_2007"
assert r(N) == 1
scalar f2704 = r(mean)
display "ng_KY_2007 = " %20.6f f2704
* f2705 = el_KY_2007; expected 2055700000.0
quietly summarize value if role == "el_KY_2007"
assert r(N) == 1
scalar f2705 = r(mean)
display "el_KY_2007 = " %20.6f f2705
* f2706 = ng_over_el_KY_2007; expected 0.3020868803813786
scalar f2706 = f2704/f2705
display "ng_over_el_KY_2007 = " %20.6f f2706
* f2707 = ng_LA_2007; expected 527500000.0
quietly summarize value if role == "ng_LA_2007"
assert r(N) == 1
scalar f2707 = r(mean)
display "ng_LA_2007 = " %20.6f f2707
* f2708 = el_LA_2007; expected 2706800000.0
quietly summarize value if role == "el_LA_2007"
assert r(N) == 1
scalar f2708 = r(mean)
display "el_LA_2007 = " %20.6f f2708
* f2709 = ng_over_el_LA_2007; expected 0.19487956258312397
scalar f2709 = f2707/f2708
display "ng_over_el_LA_2007 = " %20.6f f2709
* f2710 = ng_MA_2007; expected 1957200000.0
quietly summarize value if role == "ng_MA_2007"
assert r(N) == 1
scalar f2710 = r(mean)
display "ng_MA_2007 = " %20.6f f2710
* f2711 = el_MA_2007; expected 3268700000.0
quietly summarize value if role == "el_MA_2007"
assert r(N) == 1
scalar f2711 = r(mean)
display "el_MA_2007 = " %20.6f f2711
* f2712 = ng_over_el_MA_2007; expected 0.5987701532719429
scalar f2712 = f2710/f2711
display "ng_over_el_MA_2007 = " %20.6f f2712
* f2713 = ng_MD_2007; expected 1266000000.0
quietly summarize value if role == "ng_MD_2007"
assert r(N) == 1
scalar f2713 = r(mean)
display "ng_MD_2007 = " %20.6f f2713
* f2714 = el_MD_2007; expected 3353200000.0
quietly summarize value if role == "el_MD_2007"
assert r(N) == 1
scalar f2714 = r(mean)
display "el_MD_2007 = " %20.6f f2714
* f2715 = ng_over_el_MD_2007; expected 0.3775498031730884
scalar f2715 = f2713/f2714
display "ng_over_el_MD_2007 = " %20.6f f2715
* f2716 = ng_ME_2007; expected 19800000.0
quietly summarize value if role == "ng_ME_2007"
assert r(N) == 1
scalar f2716 = r(mean)
display "ng_ME_2007 = " %20.6f f2716
* f2717 = el_ME_2007; expected 729200000.0
quietly summarize value if role == "el_ME_2007"
assert r(N) == 1
scalar f2717 = r(mean)
display "el_ME_2007 = " %20.6f f2717
* f2718 = ng_over_el_ME_2007; expected 0.027153044432254525
scalar f2718 = f2716/f2717
display "ng_over_el_ME_2007 = " %20.6f f2718
* f2719 = ng_MI_2007; expected 3632500000.0
quietly summarize value if role == "ng_MI_2007"
assert r(N) == 1
scalar f2719 = r(mean)
display "ng_MI_2007 = " %20.6f f2719
* f2720 = el_MI_2007; expected 3611800000.0
quietly summarize value if role == "el_MI_2007"
assert r(N) == 1
scalar f2720 = r(mean)
display "el_MI_2007 = " %20.6f f2720
* f2721 = ng_over_el_MI_2007; expected 1.0057312143529542
scalar f2721 = f2719/f2720
display "ng_over_el_MI_2007 = " %20.6f f2721
* f2722 = ng_MN_2007; expected 1435300000.0
quietly summarize value if role == "ng_MN_2007"
assert r(N) == 1
scalar f2722 = r(mean)
display "ng_MN_2007 = " %20.6f f2722
* f2723 = el_MN_2007; expected 2078500000.0
quietly summarize value if role == "el_MN_2007"
assert r(N) == 1
scalar f2723 = r(mean)
display "el_MN_2007 = " %20.6f f2723
* f2724 = ng_over_el_MN_2007; expected 0.6905460668751503
scalar f2724 = f2722/f2723
display "ng_over_el_MN_2007 = " %20.6f f2724
* f2725 = ng_MO_2007; expected 1363500000.0
quietly summarize value if role == "ng_MO_2007"
assert r(N) == 1
scalar f2725 = r(mean)
display "ng_MO_2007 = " %20.6f f2725
* f2726 = el_MO_2007; expected 2758400000.0
quietly summarize value if role == "el_MO_2007"
assert r(N) == 1
scalar f2726 = r(mean)
display "el_MO_2007 = " %20.6f f2726
* f2727 = ng_over_el_MO_2007; expected 0.49430829466357307
scalar f2727 = f2725/f2726
display "ng_over_el_MO_2007 = " %20.6f f2727
* f2728 = ng_MS_2007; expected 289800000.0
quietly summarize value if role == "ng_MS_2007"
assert r(N) == 1
scalar f2728 = r(mean)
display "ng_MS_2007 = " %20.6f f2728
* f2729 = el_MS_2007; expected 1737500000.0
quietly summarize value if role == "el_MS_2007"
assert r(N) == 1
scalar f2729 = r(mean)
display "el_MS_2007 = " %20.6f f2729
* f2730 = ng_over_el_MS_2007; expected 0.1667913669064748
scalar f2730 = f2728/f2729
display "ng_over_el_MS_2007 = " %20.6f f2730
* f2731 = ng_MT_2007; expected 195400000.0
quietly summarize value if role == "ng_MT_2007"
assert r(N) == 1
scalar f2731 = r(mean)
display "ng_MT_2007 = " %20.6f f2731
* f2732 = el_MT_2007; expected 398400000.0
quietly summarize value if role == "el_MT_2007"
assert r(N) == 1
scalar f2732 = r(mean)
display "el_MT_2007 = " %20.6f f2732
* f2733 = ng_over_el_MT_2007; expected 0.4904618473895582
scalar f2733 = f2731/f2732
display "ng_over_el_MT_2007 = " %20.6f f2733
* f2734 = ng_NC_2007; expected 916300000.0
quietly summarize value if role == "ng_NC_2007"
assert r(N) == 1
scalar f2734 = r(mean)
display "ng_NC_2007 = " %20.6f f2734
* f2735 = el_NC_2007; expected 5271000000.0
quietly summarize value if role == "el_NC_2007"
assert r(N) == 1
scalar f2735 = r(mean)
display "el_NC_2007 = " %20.6f f2735
* f2736 = ng_over_el_NC_2007; expected 0.1738379814077025
scalar f2736 = f2734/f2735
display "ng_over_el_NC_2007 = " %20.6f f2736
* f2737 = ng_ND_2007; expected 97700000.0
quietly summarize value if role == "ng_ND_2007"
assert r(N) == 1
scalar f2737 = r(mean)
display "ng_ND_2007 = " %20.6f f2737
* f2738 = el_ND_2007; expected 297100000.0
quietly summarize value if role == "el_ND_2007"
assert r(N) == 1
scalar f2738 = r(mean)
display "el_ND_2007 = " %20.6f f2738
* f2739 = ng_over_el_ND_2007; expected 0.32884550656344663
scalar f2739 = f2737/f2738
display "ng_over_el_ND_2007 = " %20.6f f2739
* f2740 = ng_NE_2007; expected 430300000.0
quietly summarize value if role == "ng_NE_2007"
assert r(N) == 1
scalar f2740 = r(mean)
display "ng_NE_2007 = " %20.6f f2740
* f2741 = el_NE_2007; expected 740000000.0
quietly summarize value if role == "el_NE_2007"
assert r(N) == 1
scalar f2741 = r(mean)
display "el_NE_2007 = " %20.6f f2741
* f2742 = ng_over_el_NE_2007; expected 0.5814864864864865
scalar f2742 = f2740/f2741
display "ng_over_el_NE_2007 = " %20.6f f2742
* f2743 = ng_NH_2007; expected 123500000.0
quietly summarize value if role == "ng_NH_2007"
assert r(N) == 1
scalar f2743 = r(mean)
display "ng_NH_2007 = " %20.6f f2743
* f2744 = el_NH_2007; expected 668500000.0
quietly summarize value if role == "el_NH_2007"
assert r(N) == 1
scalar f2744 = r(mean)
display "el_NH_2007 = " %20.6f f2744
* f2745 = ng_over_el_NH_2007; expected 0.18474195961106957
scalar f2745 = f2743/f2744
display "ng_over_el_NH_2007 = " %20.6f f2745
* f2746 = ng_NJ_2007; expected 3302200000.0
quietly summarize value if role == "ng_NJ_2007"
assert r(N) == 1
scalar f2746 = r(mean)
display "ng_NJ_2007 = " %20.6f f2746
* f2747 = el_NJ_2007; expected 4206800000.0
quietly summarize value if role == "el_NJ_2007"
assert r(N) == 1
scalar f2747 = r(mean)
display "el_NJ_2007 = " %20.6f f2747
* f2748 = ng_over_el_NJ_2007; expected 0.784967195968432
scalar f2748 = f2746/f2747
display "ng_over_el_NJ_2007 = " %20.6f f2748
* f2749 = ng_NM_2007; expected 401300000.0
quietly summarize value if role == "ng_NM_2007"
assert r(N) == 1
scalar f2749 = r(mean)
display "ng_NM_2007 = " %20.6f f2749
* f2750 = el_NM_2007; expected 582500000.0
quietly summarize value if role == "el_NM_2007"
assert r(N) == 1
scalar f2750 = r(mean)
display "el_NM_2007 = " %20.6f f2750
* f2751 = ng_over_el_NM_2007; expected 0.6889270386266094
scalar f2751 = f2749/f2750
display "ng_over_el_NM_2007 = " %20.6f f2751
* f2752 = ng_NV_2007; expected 539700000.0
quietly summarize value if role == "ng_NV_2007"
assert r(N) == 1
scalar f2752 = r(mean)
display "ng_NV_2007 = " %20.6f f2752
* f2753 = el_NV_2007; expected 1464200000.0
quietly summarize value if role == "el_NV_2007"
assert r(N) == 1
scalar f2753 = r(mean)
display "el_NV_2007 = " %20.6f f2753
* f2754 = ng_over_el_NV_2007; expected 0.3685971861767518
scalar f2754 = f2752/f2753
display "ng_over_el_NV_2007 = " %20.6f f2754
* f2755 = ng_NY_2007; expected 6296100000.0
quietly summarize value if role == "ng_NY_2007"
assert r(N) == 1
scalar f2755 = r(mean)
display "ng_NY_2007 = " %20.6f f2755
* f2756 = el_NY_2007; expected 8590700000.0
quietly summarize value if role == "el_NY_2007"
assert r(N) == 1
scalar f2756 = r(mean)
display "el_NY_2007 = " %20.6f f2756
* f2757 = ng_over_el_NY_2007; expected 0.7328972027890626
scalar f2757 = f2755/f2756
display "ng_over_el_NY_2007 = " %20.6f f2757
* f2758 = ng_OH_2007; expected 4035300000.0
quietly summarize value if role == "ng_OH_2007"
assert r(N) == 1
scalar f2758 = r(mean)
display "ng_OH_2007 = " %20.6f f2758
* f2759 = el_OH_2007; expected 5204000000.0
quietly summarize value if role == "el_OH_2007"
assert r(N) == 1
scalar f2759 = r(mean)
display "el_OH_2007 = " %20.6f f2759
* f2760 = ng_over_el_OH_2007; expected 0.7754227517294389
scalar f2760 = f2758/f2759
display "ng_over_el_OH_2007 = " %20.6f f2760
* f2761 = ng_OK_2007; expected 721900000.0
quietly summarize value if role == "ng_OK_2007"
assert r(N) == 1
scalar f2761 = r(mean)
display "ng_OK_2007 = " %20.6f f2761
* f2762 = el_OK_2007; expected 1833700000.0
quietly summarize value if role == "el_OK_2007"
assert r(N) == 1
scalar f2762 = r(mean)
display "el_OK_2007 = " %20.6f f2762
* f2763 = ng_over_el_OK_2007; expected 0.3936848993837596
scalar f2763 = f2761/f2762
display "ng_over_el_OK_2007 = " %20.6f f2763
* f2764 = ng_OR_2007; expected 628200000.0
quietly summarize value if role == "ng_OR_2007"
assert r(N) == 1
scalar f2764 = r(mean)
display "ng_OR_2007 = " %20.6f f2764
* f2765 = el_OR_2007; expected 1585900000.0
quietly summarize value if role == "el_OR_2007"
assert r(N) == 1
scalar f2765 = r(mean)
display "el_OR_2007 = " %20.6f f2765
* f2766 = ng_over_el_OR_2007; expected 0.3961157702251088
scalar f2766 = f2764/f2765
display "ng_over_el_OR_2007 = " %20.6f f2766
* f2767 = ng_PA_2007; expected 3390900000.0
quietly summarize value if role == "ng_PA_2007"
assert r(N) == 1
scalar f2767 = r(mean)
display "ng_PA_2007 = " %20.6f f2767
* f2768 = el_PA_2007; expected 5976900000.0
quietly summarize value if role == "el_PA_2007"
assert r(N) == 1
scalar f2768 = r(mean)
display "el_PA_2007 = " %20.6f f2768
* f2769 = ng_over_el_PA_2007; expected 0.5673342368117251
scalar f2769 = f2767/f2768
display "ng_over_el_PA_2007 = " %20.6f f2769
* f2770 = ng_RI_2007; expected 294400000.0
quietly summarize value if role == "ng_RI_2007"
assert r(N) == 1
scalar f2770 = r(mean)
display "ng_RI_2007 = " %20.6f f2770
* f2771 = el_RI_2007; expected 439900000.0
quietly summarize value if role == "el_RI_2007"
assert r(N) == 1
scalar f2771 = r(mean)
display "el_RI_2007 = " %20.6f f2771
* f2772 = ng_over_el_RI_2007; expected 0.6692430097749489
scalar f2772 = f2770/f2771
display "ng_over_el_RI_2007 = " %20.6f f2772
* f2773 = ng_SC_2007; expected 431500000.0
quietly summarize value if role == "ng_SC_2007"
assert r(N) == 1
scalar f2773 = r(mean)
display "ng_SC_2007 = " %20.6f f2773
* f2774 = el_SC_2007; expected 2716400000.0
quietly summarize value if role == "el_SC_2007"
assert r(N) == 1
scalar f2774 = r(mean)
display "el_SC_2007 = " %20.6f f2774
* f2775 = ng_over_el_SC_2007; expected 0.15884994846119865
scalar f2775 = f2773/f2774
display "ng_over_el_SC_2007 = " %20.6f f2775
* f2776 = ng_SD_2007; expected 130100000.0
quietly summarize value if role == "ng_SD_2007"
assert r(N) == 1
scalar f2776 = r(mean)
display "ng_SD_2007 = " %20.6f f2776
* f2777 = el_SD_2007; expected 344000000.0
quietly summarize value if role == "el_SD_2007"
assert r(N) == 1
scalar f2777 = r(mean)
display "el_SD_2007 = " %20.6f f2777
* f2778 = ng_over_el_SD_2007; expected 0.37819767441860463
scalar f2778 = f2776/f2777
display "ng_over_el_SD_2007 = " %20.6f f2778
* f2779 = ng_TN_2007; expected 815100000.0
quietly summarize value if role == "ng_TN_2007"
assert r(N) == 1
scalar f2779 = r(mean)
display "ng_TN_2007 = " %20.6f f2779
* f2780 = el_TN_2007; expected 3362600000.0
quietly summarize value if role == "el_TN_2007"
assert r(N) == 1
scalar f2780 = r(mean)
display "el_TN_2007 = " %20.6f f2780
* f2781 = ng_over_el_TN_2007; expected 0.24240171296020938
scalar f2781 = f2779/f2780
display "ng_over_el_TN_2007 = " %20.6f f2781
* f2782 = ng_TX_2007; expected 2397600000.0
quietly summarize value if role == "ng_TX_2007"
assert r(N) == 1
scalar f2782 = r(mean)
display "ng_TX_2007 = " %20.6f f2782
* f2783 = el_TX_2007; expected 15418600000.0
quietly summarize value if role == "el_TX_2007"
assert r(N) == 1
scalar f2783 = r(mean)
display "el_TX_2007 = " %20.6f f2783
* f2784 = ng_over_el_TX_2007; expected 0.1555004993968324
scalar f2784 = f2782/f2783
display "ng_over_el_TX_2007 = " %20.6f f2784
* f2785 = ng_UT_2007; expected 571700000.0
quietly summarize value if role == "ng_UT_2007"
assert r(N) == 1
scalar f2785 = r(mean)
display "ng_UT_2007 = " %20.6f f2785
* f2786 = el_UT_2007; expected 713600000.0
quietly summarize value if role == "el_UT_2007"
assert r(N) == 1
scalar f2786 = r(mean)
display "el_UT_2007 = " %20.6f f2786
* f2787 = ng_over_el_UT_2007; expected 0.8011491031390134
scalar f2787 = f2785/f2786
display "ng_over_el_UT_2007 = " %20.6f f2787
* f2788 = ng_VA_2007; expected 1248400000.0
quietly summarize value if role == "ng_VA_2007"
assert r(N) == 1
scalar f2788 = r(mean)
display "ng_VA_2007 = " %20.6f f2788
* f2789 = el_VA_2007; expected 3975900000.0
quietly summarize value if role == "el_VA_2007"
assert r(N) == 1
scalar f2789 = r(mean)
display "el_VA_2007 = " %20.6f f2789
* f2790 = ng_over_el_VA_2007; expected 0.3139918005986066
scalar f2790 = f2788/f2789
display "ng_over_el_VA_2007 = " %20.6f f2790
* f2791 = ng_VT_2007; expected 51300000.0
quietly summarize value if role == "ng_VT_2007"
assert r(N) == 1
scalar f2791 = r(mean)
display "ng_VT_2007 = " %20.6f f2791
* f2792 = el_VT_2007; expected 306900000.0
quietly summarize value if role == "el_VT_2007"
assert r(N) == 1
scalar f2792 = r(mean)
display "el_VT_2007 = " %20.6f f2792
* f2793 = ng_over_el_VT_2007; expected 0.16715542521994134
scalar f2793 = f2791/f2792
display "ng_over_el_VT_2007 = " %20.6f f2793
* f2794 = ng_WA_2007; expected 1110900000.0
quietly summarize value if role == "ng_WA_2007"
assert r(N) == 1
scalar f2794 = r(mean)
display "ng_WA_2007 = " %20.6f f2794
* f2795 = el_WA_2007; expected 2569700000.0
quietly summarize value if role == "el_WA_2007"
assert r(N) == 1
scalar f2795 = r(mean)
display "el_WA_2007 = " %20.6f f2795
* f2796 = ng_over_el_WA_2007; expected 0.4323072732225552
scalar f2796 = f2794/f2795
display "ng_over_el_WA_2007 = " %20.6f f2796
* f2797 = ng_WI_2007; expected 1576500000.0
quietly summarize value if role == "ng_WI_2007"
assert r(N) == 1
scalar f2797 = r(mean)
display "ng_WI_2007 = " %20.6f f2797
* f2798 = el_WI_2007; expected 2431000000.0
quietly summarize value if role == "el_WI_2007"
assert r(N) == 1
scalar f2798 = r(mean)
display "el_WI_2007 = " %20.6f f2798
* f2799 = ng_over_el_WI_2007; expected 0.6484985602632661
scalar f2799 = f2797/f2798
display "ng_over_el_WI_2007 = " %20.6f f2799
* f2800 = ng_WV_2007; expected 387000000.0
quietly summarize value if role == "ng_WV_2007"
assert r(N) == 1
scalar f2800 = r(mean)
display "ng_WV_2007 = " %20.6f f2800
* f2801 = el_WV_2007; expected 790900000.0
quietly summarize value if role == "el_WV_2007"
assert r(N) == 1
scalar f2801 = r(mean)
display "el_WV_2007 = " %20.6f f2801
* f2802 = ng_over_el_WV_2007; expected 0.48931596914907066
scalar f2802 = f2800/f2801
display "ng_over_el_WV_2007 = " %20.6f f2802
* f2803 = ng_WY_2007; expected 109400000.0
quietly summarize value if role == "ng_WY_2007"
assert r(N) == 1
scalar f2803 = r(mean)
display "ng_WY_2007 = " %20.6f f2803
* f2804 = el_WY_2007; expected 200900000.0
quietly summarize value if role == "el_WY_2007"
assert r(N) == 1
scalar f2804 = r(mean)
display "el_WY_2007 = " %20.6f f2804
* f2805 = ng_over_el_WY_2007; expected 0.5445495271279244
scalar f2805 = f2803/f2804
display "ng_over_el_WY_2007 = " %20.6f f2805
* f2806 = ng_US_2007; expected 61597700000.0
quietly summarize value if role == "ng_US_2007"
assert r(N) == 1
scalar f2806 = r(mean)
display "ng_US_2007 = " %20.6f f2806
* f2807 = el_US_2007; expected 148294900000.0
quietly summarize value if role == "el_US_2007"
assert r(N) == 1
scalar f2807 = r(mean)
display "el_US_2007 = " %20.6f f2807
* f2808 = ng_over_el_US_2007; expected 0.41537301687381023
scalar f2808 = f2806/f2807
display "ng_over_el_US_2007 = " %20.6f f2808
* f2809 = ng_AK_2008; expected 186900000.0
quietly summarize value if role == "ng_AK_2008"
assert r(N) == 1
scalar f2809 = r(mean)
display "ng_AK_2008 = " %20.6f f2809
* f2810 = el_AK_2008; expected 352600000.0
quietly summarize value if role == "el_AK_2008"
assert r(N) == 1
scalar f2810 = r(mean)
display "el_AK_2008 = " %20.6f f2810
* f2811 = ng_over_el_AK_2008; expected 0.5300623936471923
scalar f2811 = f2809/f2810
display "ng_over_el_AK_2008 = " %20.6f f2811
* f2812 = ng_AL_2008; expected 691600000.0
quietly summarize value if role == "ng_AL_2008"
assert r(N) == 1
scalar f2812 = r(mean)
display "ng_AL_2008 = " %20.6f f2812
* f2813 = el_AL_2008; expected 3347600000.0
quietly summarize value if role == "el_AL_2008"
assert r(N) == 1
scalar f2813 = r(mean)
display "el_AL_2008 = " %20.6f f2813
* f2814 = ng_over_el_AL_2008; expected 0.20659577010395508
scalar f2814 = f2812/f2813
display "ng_over_el_AL_2008 = " %20.6f f2814
* f2815 = ng_AR_2008; expected 503300000.0
quietly summarize value if role == "ng_AR_2008"
assert r(N) == 1
scalar f2815 = r(mean)
display "ng_AR_2008 = " %20.6f f2815
* f2816 = el_AR_2008; expected 1612800000.0
quietly summarize value if role == "el_AR_2008"
assert r(N) == 1
scalar f2816 = r(mean)
display "el_AR_2008 = " %20.6f f2816
* f2817 = ng_over_el_AR_2008; expected 0.3120659722222222
scalar f2817 = f2815/f2816
display "ng_over_el_AR_2008 = " %20.6f f2817
* f2818 = ng_AZ_2008; expected 676800000.0
quietly summarize value if role == "ng_AZ_2008"
assert r(N) == 1
scalar f2818 = r(mean)
display "ng_AZ_2008 = " %20.6f f2818
* f2819 = el_AZ_2008; expected 3412300000.0
quietly summarize value if role == "el_AZ_2008"
assert r(N) == 1
scalar f2819 = r(mean)
display "el_AZ_2008 = " %20.6f f2819
* f2820 = ng_over_el_AZ_2008; expected 0.19834129472789613
scalar f2820 = f2818/f2819
display "ng_over_el_AZ_2008 = " %20.6f f2820
* f2821 = ng_CA_2008; expected 6238600000.0
quietly summarize value if role == "ng_CA_2008"
assert r(N) == 1
scalar f2821 = r(mean)
display "ng_CA_2008 = " %20.6f f2821
* f2822 = el_CA_2008; expected 12594700000.0
quietly summarize value if role == "el_CA_2008"
assert r(N) == 1
scalar f2822 = r(mean)
display "el_CA_2008 = " %20.6f f2822
* f2823 = ng_over_el_CA_2008; expected 0.495335339468189
scalar f2823 = f2821/f2822
display "ng_over_el_CA_2008 = " %20.6f f2823
* f2824 = ng_CO_2008; expected 1308700000.0
quietly summarize value if role == "ng_CO_2008"
assert r(N) == 1
scalar f2824 = r(mean)
display "ng_CO_2008 = " %20.6f f2824
* f2825 = el_CO_2008; expected 1794400000.0
quietly summarize value if role == "el_CO_2008"
assert r(N) == 1
scalar f2825 = r(mean)
display "el_CO_2008 = " %20.6f f2825
* f2826 = ng_over_el_CO_2008; expected 0.7293245653143112
scalar f2826 = f2824/f2825
display "ng_over_el_CO_2008 = " %20.6f f2826
* f2827 = ng_CT_2008; expected 766400000.0
quietly summarize value if role == "ng_CT_2008"
assert r(N) == 1
scalar f2827 = r(mean)
display "ng_CT_2008 = " %20.6f f2827
* f2828 = el_CT_2008; expected 2487900000.0
quietly summarize value if role == "el_CT_2008"
assert r(N) == 1
scalar f2828 = r(mean)
display "el_CT_2008 = " %20.6f f2828
* f2829 = ng_over_el_CT_2008; expected 0.308050966678725
scalar f2829 = f2827/f2828
display "ng_over_el_CT_2008 = " %20.6f f2829
* f2830 = ng_DC_2008; expected 218000000.0
quietly summarize value if role == "ng_DC_2008"
assert r(N) == 1
scalar f2830 = r(mean)
display "ng_DC_2008 = " %20.6f f2830
* f2831 = el_DC_2008; expected 244900000.0
quietly summarize value if role == "el_DC_2008"
assert r(N) == 1
scalar f2831 = r(mean)
display "el_DC_2008 = " %20.6f f2831
* f2832 = ng_over_el_DC_2008; expected 0.8901592486729277
scalar f2832 = f2830/f2831
display "ng_over_el_DC_2008 = " %20.6f f2832
* f2833 = ng_DE_2008; expected 158700000.0
quietly summarize value if role == "ng_DE_2008"
assert r(N) == 1
scalar f2833 = r(mean)
display "ng_DE_2008 = " %20.6f f2833
* f2834 = el_DE_2008; expected 617000000.0
quietly summarize value if role == "el_DE_2008"
assert r(N) == 1
scalar f2834 = r(mean)
display "el_DE_2008 = " %20.6f f2834
* f2835 = ng_over_el_DE_2008; expected 0.2572123176661264
scalar f2835 = f2833/f2834
display "ng_over_el_DE_2008 = " %20.6f f2835
* f2836 = ng_FL_2008; expected 328600000.0
quietly summarize value if role == "ng_FL_2008"
assert r(N) == 1
scalar f2836 = r(mean)
display "ng_FL_2008 = " %20.6f f2836
* f2837 = el_FL_2008; expected 13278700000.0
quietly summarize value if role == "el_FL_2008"
assert r(N) == 1
scalar f2837 = r(mean)
display "el_FL_2008 = " %20.6f f2837
* f2838 = ng_over_el_FL_2008; expected 0.024746398367310053
scalar f2838 = f2836/f2837
display "ng_over_el_FL_2008 = " %20.6f f2838
* f2839 = ng_GA_2008; expected 2179800000.0
quietly summarize value if role == "ng_GA_2008"
assert r(N) == 1
scalar f2839 = r(mean)
display "ng_GA_2008 = " %20.6f f2839
* f2840 = el_GA_2008; expected 5517500000.0
quietly summarize value if role == "el_GA_2008"
assert r(N) == 1
scalar f2840 = r(mean)
display "el_GA_2008 = " %20.6f f2840
* f2841 = ng_over_el_GA_2008; expected 0.395070231082918
scalar f2841 = f2839/f2840
display "ng_over_el_GA_2008 = " %20.6f f2841
* f2842 = ng_HI_2008; expected 22200000.0
quietly summarize value if role == "ng_HI_2008"
assert r(N) == 1
scalar f2842 = r(mean)
display "ng_HI_2008 = " %20.6f f2842
* f2843 = el_HI_2008; expected 1002600000.0
quietly summarize value if role == "el_HI_2008"
assert r(N) == 1
scalar f2843 = r(mean)
display "el_HI_2008 = " %20.6f f2843
* f2844 = ng_over_el_HI_2008; expected 0.022142429682824656
scalar f2844 = f2842/f2843
display "ng_over_el_HI_2008 = " %20.6f f2844
* f2845 = ng_IA_2008; expected 898600000.0
quietly summarize value if role == "ng_IA_2008"
assert r(N) == 1
scalar f2845 = r(mean)
display "ng_IA_2008 = " %20.6f f2845
* f2846 = el_IA_2008; expected 1335600000.0
quietly summarize value if role == "el_IA_2008"
assert r(N) == 1
scalar f2846 = r(mean)
display "el_IA_2008 = " %20.6f f2846
* f2847 = ng_over_el_IA_2008; expected 0.672806229410003
scalar f2847 = f2845/f2846
display "ng_over_el_IA_2008 = " %20.6f f2847
* f2848 = ng_ID_2008; expected 304800000.0
quietly summarize value if role == "ng_ID_2008"
assert r(N) == 1
scalar f2848 = r(mean)
display "ng_ID_2008 = " %20.6f f2848
* f2849 = el_ID_2008; expected 597100000.0
quietly summarize value if role == "el_ID_2008"
assert r(N) == 1
scalar f2849 = r(mean)
display "el_ID_2008 = " %20.6f f2849
* f2850 = ng_over_el_ID_2008; expected 0.5104672584156758
scalar f2850 = f2848/f2849
display "ng_over_el_ID_2008 = " %20.6f f2850
* f2851 = ng_IL_2008; expected 5623700000.0
quietly summarize value if role == "ng_IL_2008"
assert r(N) == 1
scalar f2851 = r(mean)
display "ng_IL_2008 = " %20.6f f2851
* f2852 = el_IL_2008; expected 5177700000.0
quietly summarize value if role == "el_IL_2008"
assert r(N) == 1
scalar f2852 = r(mean)
display "el_IL_2008 = " %20.6f f2852
* f2853 = ng_over_el_IL_2008; expected 1.0861386329837572
scalar f2853 = f2851/f2852
display "ng_over_el_IL_2008 = " %20.6f f2853
* f2854 = ng_IN_2008; expected 1931700000.0
quietly summarize value if role == "ng_IN_2008"
assert r(N) == 1
scalar f2854 = r(mean)
display "ng_IN_2008 = " %20.6f f2854
* f2855 = el_IN_2008; expected 3015400000.0
quietly summarize value if role == "el_IN_2008"
assert r(N) == 1
scalar f2855 = r(mean)
display "el_IN_2008 = " %20.6f f2855
* f2856 = ng_over_el_IN_2008; expected 0.6406115274922066
scalar f2856 = f2854/f2855
display "ng_over_el_IN_2008 = " %20.6f f2856
* f2857 = ng_KS_2008; expected 914400000.0
quietly summarize value if role == "ng_KS_2008"
assert r(N) == 1
scalar f2857 = r(mean)
display "ng_KS_2008 = " %20.6f f2857
* f2858 = el_KS_2008; expected 1200900000.0
quietly summarize value if role == "el_KS_2008"
assert r(N) == 1
scalar f2858 = r(mean)
display "el_KS_2008 = " %20.6f f2858
* f2859 = ng_over_el_KS_2008; expected 0.7614289283037722
scalar f2859 = f2857/f2858
display "ng_over_el_KS_2008 = " %20.6f f2859
* f2860 = ng_KY_2008; expected 761500000.0
quietly summarize value if role == "ng_KY_2008"
assert r(N) == 1
scalar f2860 = r(mean)
display "ng_KY_2008 = " %20.6f f2860
* f2861 = el_KY_2008; expected 2189700000.0
quietly summarize value if role == "el_KY_2008"
assert r(N) == 1
scalar f2861 = r(mean)
display "el_KY_2008 = " %20.6f f2861
* f2862 = ng_over_el_KY_2008; expected 0.34776453395442297
scalar f2862 = f2860/f2861
display "ng_over_el_KY_2008 = " %20.6f f2862
* f2863 = ng_LA_2008; expected 576600000.0
quietly summarize value if role == "ng_LA_2008"
assert r(N) == 1
scalar f2863 = r(mean)
display "ng_LA_2008 = " %20.6f f2863
* f2864 = el_LA_2008; expected 2966800000.0
quietly summarize value if role == "el_LA_2008"
assert r(N) == 1
scalar f2864 = r(mean)
display "el_LA_2008 = " %20.6f f2864
* f2865 = ng_over_el_LA_2008; expected 0.19435081569367668
scalar f2865 = f2863/f2864
display "ng_over_el_LA_2008 = " %20.6f f2865
* f2866 = ng_MA_2008; expected 2281800000.0
quietly summarize value if role == "ng_MA_2008"
assert r(N) == 1
scalar f2866 = r(mean)
display "ng_MA_2008 = " %20.6f f2866
* f2867 = el_MA_2008; expected 3448700000.0
quietly summarize value if role == "el_MA_2008"
assert r(N) == 1
scalar f2867 = r(mean)
display "el_MA_2008 = " %20.6f f2867
* f2868 = ng_over_el_MA_2008; expected 0.6616406182039609
scalar f2868 = f2866/f2867
display "ng_over_el_MA_2008 = " %20.6f f2868
* f2869 = ng_MD_2008; expected 1304600000.0
quietly summarize value if role == "ng_MD_2008"
assert r(N) == 1
scalar f2869 = r(mean)
display "ng_MD_2008 = " %20.6f f2869
* f2870 = el_MD_2008; expected 3756600000.0
quietly summarize value if role == "el_MD_2008"
assert r(N) == 1
scalar f2870 = r(mean)
display "el_MD_2008 = " %20.6f f2870
* f2871 = ng_over_el_MD_2008; expected 0.3472821168077517
scalar f2871 = f2869/f2870
display "ng_over_el_MD_2008 = " %20.6f f2871
* f2872 = ng_ME_2008; expected 19200000.0
quietly summarize value if role == "ng_ME_2008"
assert r(N) == 1
scalar f2872 = r(mean)
display "ng_ME_2008 = " %20.6f f2872
* f2873 = el_ME_2008; expected 706500000.0
quietly summarize value if role == "el_ME_2008"
assert r(N) == 1
scalar f2873 = r(mean)
display "el_ME_2008 = " %20.6f f2873
* f2874 = ng_over_el_ME_2008; expected 0.027176220806794056
scalar f2874 = f2872/f2873
display "ng_over_el_ME_2008 = " %20.6f f2874
* f2875 = ng_MI_2008; expected 4077100000.0
quietly summarize value if role == "ng_MI_2008"
assert r(N) == 1
scalar f2875 = r(mean)
display "ng_MI_2008 = " %20.6f f2875
* f2876 = el_MI_2008; expected 3685400000.0
quietly summarize value if role == "el_MI_2008"
assert r(N) == 1
scalar f2876 = r(mean)
display "el_MI_2008 = " %20.6f f2876
* f2877 = ng_over_el_MI_2008; expected 1.1062842567970912
scalar f2877 = f2875/f2876
display "ng_over_el_MI_2008 = " %20.6f f2877
* f2878 = ng_MN_2008; expected 1574800000.0
quietly summarize value if role == "ng_MN_2008"
assert r(N) == 1
scalar f2878 = r(mean)
display "ng_MN_2008 = " %20.6f f2878
* f2879 = el_MN_2008; expected 2176500000.0
quietly summarize value if role == "el_MN_2008"
assert r(N) == 1
scalar f2879 = r(mean)
display "el_MN_2008 = " %20.6f f2879
* f2880 = ng_over_el_MN_2008; expected 0.7235469790948771
scalar f2880 = f2878/f2879
display "ng_over_el_MN_2008 = " %20.6f f2880
* f2881 = ng_MO_2008; expected 1523400000.0
quietly summarize value if role == "ng_MO_2008"
assert r(N) == 1
scalar f2881 = r(mean)
display "ng_MO_2008 = " %20.6f f2881
* f2882 = el_MO_2008; expected 2831600000.0
quietly summarize value if role == "el_MO_2008"
assert r(N) == 1
scalar f2882 = r(mean)
display "el_MO_2008 = " %20.6f f2882
* f2883 = ng_over_el_MO_2008; expected 0.5379997174742195
scalar f2883 = f2881/f2882
display "ng_over_el_MO_2008 = " %20.6f f2883
* f2884 = ng_MS_2008; expected 332800000.0
quietly summarize value if role == "ng_MS_2008"
assert r(N) == 1
scalar f2884 = r(mean)
display "ng_MS_2008 = " %20.6f f2884
* f2885 = el_MS_2008; expected 1901500000.0
quietly summarize value if role == "el_MS_2008"
assert r(N) == 1
scalar f2885 = r(mean)
display "el_MS_2008 = " %20.6f f2885
* f2886 = ng_over_el_MS_2008; expected 0.17501972127267945
scalar f2886 = f2884/f2885
display "ng_over_el_MS_2008 = " %20.6f f2886
* f2887 = ng_MT_2008; expected 247100000.0
quietly summarize value if role == "ng_MT_2008"
assert r(N) == 1
scalar f2887 = r(mean)
display "ng_MT_2008 = " %20.6f f2887
* f2888 = el_MT_2008; expected 426200000.0
quietly summarize value if role == "el_MT_2008"
assert r(N) == 1
scalar f2888 = r(mean)
display "el_MT_2008 = " %20.6f f2888
* f2889 = ng_over_el_MT_2008; expected 0.5797747536367902
scalar f2889 = f2887/f2888
display "ng_over_el_MT_2008 = " %20.6f f2889
* f2890 = ng_NC_2008; expected 1059700000.0
quietly summarize value if role == "ng_NC_2008"
assert r(N) == 1
scalar f2890 = r(mean)
display "ng_NC_2008 = " %20.6f f2890
* f2891 = el_NC_2008; expected 5306200000.0
quietly summarize value if role == "el_NC_2008"
assert r(N) == 1
scalar f2891 = r(mean)
display "el_NC_2008 = " %20.6f f2891
* f2892 = ng_over_el_NC_2008; expected 0.19970977347254157
scalar f2892 = f2890/f2891
display "ng_over_el_NC_2008 = " %20.6f f2892
* f2893 = ng_ND_2008; expected 118900000.0
quietly summarize value if role == "ng_ND_2008"
assert r(N) == 1
scalar f2893 = r(mean)
display "ng_ND_2008 = " %20.6f f2893
* f2894 = el_ND_2008; expected 320100000.0
quietly summarize value if role == "el_ND_2008"
assert r(N) == 1
scalar f2894 = r(mean)
display "el_ND_2008 = " %20.6f f2894
* f2895 = ng_over_el_ND_2008; expected 0.3714464229928147
scalar f2895 = f2893/f2894
display "ng_over_el_ND_2008 = " %20.6f f2895
* f2896 = ng_NE_2008; expected 470600000.0
quietly summarize value if role == "ng_NE_2008"
assert r(N) == 1
scalar f2896 = r(mean)
display "ng_NE_2008 = " %20.6f f2896
* f2897 = el_NE_2008; expected 767600000.0
quietly summarize value if role == "el_NE_2008"
assert r(N) == 1
scalar f2897 = r(mean)
display "el_NE_2008 = " %20.6f f2897
* f2898 = ng_over_el_NE_2008; expected 0.6130797290255341
scalar f2898 = f2896/f2897
display "ng_over_el_NE_2008 = " %20.6f f2898
* f2899 = ng_NH_2008; expected 116000000.0
quietly summarize value if role == "ng_NH_2008"
assert r(N) == 1
scalar f2899 = r(mean)
display "ng_NH_2008 = " %20.6f f2899
* f2900 = el_NH_2008; expected 689200000.0
quietly summarize value if role == "el_NH_2008"
assert r(N) == 1
scalar f2900 = r(mean)
display "el_NH_2008 = " %20.6f f2900
* f2901 = ng_over_el_NH_2008; expected 0.16831108531630876
scalar f2901 = f2899/f2900
display "ng_over_el_NH_2008 = " %20.6f f2901
* f2902 = ng_NJ_2008; expected 3352800000.0
quietly summarize value if role == "ng_NJ_2008"
assert r(N) == 1
scalar f2902 = r(mean)
display "ng_NJ_2008 = " %20.6f f2902
* f2903 = el_NJ_2008; expected 4559900000.0
quietly summarize value if role == "el_NJ_2008"
assert r(N) == 1
scalar f2903 = r(mean)
display "el_NJ_2008 = " %20.6f f2903
* f2904 = ng_over_el_NJ_2008; expected 0.7352792824404044
scalar f2904 = f2902/f2903
display "ng_over_el_NJ_2008 = " %20.6f f2904
* f2905 = ng_NM_2008; expected 415800000.0
quietly summarize value if role == "ng_NM_2008"
assert r(N) == 1
scalar f2905 = r(mean)
display "ng_NM_2008 = " %20.6f f2905
* f2906 = el_NM_2008; expected 638500000.0
quietly summarize value if role == "el_NM_2008"
assert r(N) == 1
scalar f2906 = r(mean)
display "el_NM_2008 = " %20.6f f2906
* f2907 = ng_over_el_NM_2008; expected 0.6512137823022709
scalar f2907 = f2905/f2906
display "ng_over_el_NM_2008 = " %20.6f f2907
* f2908 = ng_NV_2008; expected 515400000.0
quietly summarize value if role == "ng_NV_2008"
assert r(N) == 1
scalar f2908 = r(mean)
display "ng_NV_2008 = " %20.6f f2908
* f2909 = el_NV_2008; expected 1438700000.0
quietly summarize value if role == "el_NV_2008"
assert r(N) == 1
scalar f2909 = r(mean)
display "el_NV_2008 = " %20.6f f2909
* f2910 = ng_over_el_NV_2008; expected 0.3582400778480573
scalar f2910 = f2908/f2909
display "ng_over_el_NV_2008 = " %20.6f f2910
* f2911 = ng_NY_2008; expected 6614600000.0
quietly summarize value if role == "ng_NY_2008"
assert r(N) == 1
scalar f2911 = r(mean)
display "ng_NY_2008 = " %20.6f f2911
* f2912 = el_NY_2008; expected 8978200000.0
quietly summarize value if role == "el_NY_2008"
assert r(N) == 1
scalar f2912 = r(mean)
display "el_NY_2008 = " %20.6f f2912
* f2913 = ng_over_el_NY_2008; expected 0.7367401038069992
scalar f2913 = f2911/f2912
display "ng_over_el_NY_2008 = " %20.6f f2913
* f2914 = ng_OH_2008; expected 4453900000.0
quietly summarize value if role == "ng_OH_2008"
assert r(N) == 1
scalar f2914 = r(mean)
display "ng_OH_2008 = " %20.6f f2914
* f2915 = el_OH_2008; expected 5371400000.0
quietly summarize value if role == "el_OH_2008"
assert r(N) == 1
scalar f2915 = r(mean)
display "el_OH_2008 = " %20.6f f2915
* f2916 = ng_over_el_OH_2008; expected 0.8291879212123469
scalar f2916 = f2914/f2915
display "ng_over_el_OH_2008 = " %20.6f f2916
* f2917 = ng_OK_2008; expected 815900000.0
quietly summarize value if role == "ng_OK_2008"
assert r(N) == 1
scalar f2917 = r(mean)
display "ng_OK_2008 = " %20.6f f2917
* f2918 = el_OK_2008; expected 1987200000.0
quietly summarize value if role == "el_OK_2008"
assert r(N) == 1
scalar f2918 = r(mean)
display "el_OK_2008 = " %20.6f f2918
* f2919 = ng_over_el_OK_2008; expected 0.4105776972624799
scalar f2919 = f2917/f2918
display "ng_over_el_OK_2008 = " %20.6f f2919
* f2920 = ng_OR_2008; expected 625800000.0
quietly summarize value if role == "ng_OR_2008"
assert r(N) == 1
scalar f2920 = r(mean)
display "ng_OR_2008 = " %20.6f f2920
* f2921 = el_OR_2008; expected 1690800000.0
quietly summarize value if role == "el_OR_2008"
assert r(N) == 1
scalar f2921 = r(mean)
display "el_OR_2008 = " %20.6f f2921
* f2922 = ng_over_el_OR_2008; expected 0.3701206529453513
scalar f2922 = f2920/f2921
display "ng_over_el_OR_2008 = " %20.6f f2922
* f2923 = ng_PA_2008; expected 3718500000.0
quietly summarize value if role == "ng_PA_2008"
assert r(N) == 1
scalar f2923 = r(mean)
display "ng_PA_2008 = " %20.6f f2923
* f2924 = el_PA_2008; expected 6137000000.0
quietly summarize value if role == "el_PA_2008"
assert r(N) == 1
scalar f2924 = r(mean)
display "el_PA_2008 = " %20.6f f2924
* f2925 = ng_over_el_PA_2008; expected 0.605914942154147
scalar f2925 = f2923/f2924
display "ng_over_el_PA_2008 = " %20.6f f2925
* f2926 = ng_RI_2008; expected 298800000.0
quietly summarize value if role == "ng_RI_2008"
assert r(N) == 1
scalar f2926 = r(mean)
display "ng_RI_2008 = " %20.6f f2926
* f2927 = el_RI_2008; expected 531000000.0
quietly summarize value if role == "el_RI_2008"
assert r(N) == 1
scalar f2927 = r(mean)
display "el_RI_2008 = " %20.6f f2927
* f2928 = ng_over_el_RI_2008; expected 0.5627118644067797
scalar f2928 = f2926/f2927
display "ng_over_el_RI_2008 = " %20.6f f2928
* f2929 = ng_SC_2008; expected 456400000.0
quietly summarize value if role == "ng_SC_2008"
assert r(N) == 1
scalar f2929 = r(mean)
display "ng_SC_2008 = " %20.6f f2929
* f2930 = el_SC_2008; expected 2939000000.0
quietly summarize value if role == "el_SC_2008"
assert r(N) == 1
scalar f2930 = r(mean)
display "el_SC_2008 = " %20.6f f2930
* f2931 = ng_over_el_SC_2008; expected 0.1552909152773052
scalar f2931 = f2929/f2930
display "ng_over_el_SC_2008 = " %20.6f f2931
* f2932 = ng_SD_2008; expected 153600000.0
quietly summarize value if role == "ng_SD_2008"
assert r(N) == 1
scalar f2932 = r(mean)
display "ng_SD_2008 = " %20.6f f2932
* f2933 = el_SD_2008; expected 364500000.0
quietly summarize value if role == "el_SD_2008"
assert r(N) == 1
scalar f2933 = r(mean)
display "el_SD_2008 = " %20.6f f2933
* f2934 = ng_over_el_SD_2008; expected 0.4213991769547325
scalar f2934 = f2932/f2933
display "ng_over_el_SD_2008 = " %20.6f f2934
* f2935 = ng_TN_2008; expected 982400000.0
quietly summarize value if role == "ng_TN_2008"
assert r(N) == 1
scalar f2935 = r(mean)
display "ng_TN_2008 = " %20.6f f2935
* f2936 = el_TN_2008; expected 3738900000.0
quietly summarize value if role == "el_TN_2008"
assert r(N) == 1
scalar f2936 = r(mean)
display "el_TN_2008 = " %20.6f f2936
* f2937 = ng_over_el_TN_2008; expected 0.26275107651983204
scalar f2937 = f2935/f2936
display "ng_over_el_TN_2008 = " %20.6f f2937
* f2938 = ng_TX_2008; expected 2650300000.0
quietly summarize value if role == "ng_TX_2008"
assert r(N) == 1
scalar f2938 = r(mean)
display "ng_TX_2008 = " %20.6f f2938
* f2939 = el_TX_2008; expected 16712300000.0
quietly summarize value if role == "el_TX_2008"
assert r(N) == 1
scalar f2939 = r(mean)
display "el_TX_2008 = " %20.6f f2939
* f2940 = ng_over_el_TX_2008; expected 0.1585837975622745
scalar f2940 = f2938/f2939
display "ng_over_el_TX_2008 = " %20.6f f2940
* f2941 = ng_UT_2008; expected 593800000.0
quietly summarize value if role == "ng_UT_2008"
assert r(N) == 1
scalar f2941 = r(mean)
display "ng_UT_2008 = " %20.6f f2941
* f2942 = el_UT_2008; expected 725300000.0
quietly summarize value if role == "el_UT_2008"
assert r(N) == 1
scalar f2942 = r(mean)
display "el_UT_2008 = " %20.6f f2942
* f2943 = ng_over_el_UT_2008; expected 0.8186957121191232
scalar f2943 = f2941/f2942
display "ng_over_el_UT_2008 = " %20.6f f2943
* f2944 = ng_VA_2008; expected 1290700000.0
quietly summarize value if role == "ng_VA_2008"
assert r(N) == 1
scalar f2944 = r(mean)
display "ng_VA_2008 = " %20.6f f2944
* f2945 = el_VA_2008; expected 4288100000.0
quietly summarize value if role == "el_VA_2008"
assert r(N) == 1
scalar f2945 = r(mean)
display "el_VA_2008 = " %20.6f f2945
* f2946 = ng_over_el_VA_2008; expected 0.30099577901634755
scalar f2946 = f2944/f2945
display "ng_over_el_VA_2008 = " %20.6f f2946
* f2947 = ng_VT_2008; expected 56300000.0
quietly summarize value if role == "ng_VT_2008"
assert r(N) == 1
scalar f2947 = r(mean)
display "ng_VT_2008 = " %20.6f f2947
* f2948 = el_VT_2008; expected 308800000.0
quietly summarize value if role == "el_VT_2008"
assert r(N) == 1
scalar f2948 = r(mean)
display "el_VT_2008 = " %20.6f f2948
* f2949 = ng_over_el_VT_2008; expected 0.18231865284974094
scalar f2949 = f2947/f2948
display "ng_over_el_VT_2008 = " %20.6f f2949
* f2950 = ng_WA_2008; expected 1103700000.0
quietly summarize value if role == "ng_WA_2008"
assert r(N) == 1
scalar f2950 = r(mean)
display "ng_WA_2008 = " %20.6f f2950
* f2951 = el_WA_2008; expected 2740900000.0
quietly summarize value if role == "el_WA_2008"
assert r(N) == 1
scalar f2951 = r(mean)
display "el_WA_2008 = " %20.6f f2951
* f2952 = ng_over_el_WA_2008; expected 0.4026779524973549
scalar f2952 = f2950/f2951
display "ng_over_el_WA_2008 = " %20.6f f2952
* f2953 = ng_WI_2008; expected 1800800000.0
quietly summarize value if role == "ng_WI_2008"
assert r(N) == 1
scalar f2953 = r(mean)
display "ng_WI_2008 = " %20.6f f2953
* f2954 = el_WI_2008; expected 2529600000.0
quietly summarize value if role == "el_WI_2008"
assert r(N) == 1
scalar f2954 = r(mean)
display "el_WI_2008 = " %20.6f f2954
* f2955 = ng_over_el_WI_2008; expected 0.7118912080961417
scalar f2955 = f2953/f2954
display "ng_over_el_WI_2008 = " %20.6f f2955
* f2956 = ng_WV_2008; expected 399300000.0
quietly summarize value if role == "ng_WV_2008"
assert r(N) == 1
scalar f2956 = r(mean)
display "ng_WV_2008 = " %20.6f f2956
* f2957 = el_WV_2008; expected 830700000.0
quietly summarize value if role == "el_WV_2008"
assert r(N) == 1
scalar f2957 = r(mean)
display "el_WV_2008 = " %20.6f f2957
* f2958 = ng_over_el_WV_2008; expected 0.48067894546767787
scalar f2958 = f2956/f2957
display "ng_over_el_WV_2008 = " %20.6f f2958
* f2959 = ng_WY_2008; expected 135100000.0
quietly summarize value if role == "ng_WY_2008"
assert r(N) == 1
scalar f2959 = r(mean)
display "ng_WY_2008 = " %20.6f f2959
* f2960 = el_WY_2008; expected 223300000.0
quietly summarize value if role == "el_WY_2008"
assert r(N) == 1
scalar f2960 = r(mean)
display "el_WY_2008 = " %20.6f f2960
* f2961 = ng_over_el_WY_2008; expected 0.6050156739811913
scalar f2961 = f2959/f2960
display "ng_over_el_WY_2008 = " %20.6f f2961
* f2962 = ng_US_2008; expected 67850700000.0
quietly summarize value if role == "ng_US_2008"
assert r(N) == 1
scalar f2962 = r(mean)
display "ng_US_2008 = " %20.6f f2962
* f2963 = el_US_2008; expected 155496500000.0
quietly summarize value if role == "el_US_2008"
assert r(N) == 1
scalar f2963 = r(mean)
display "el_US_2008 = " %20.6f f2963
* f2964 = ng_over_el_US_2008; expected 0.4363487281064204
scalar f2964 = f2962/f2963
display "ng_over_el_US_2008 = " %20.6f f2964
* f2965 = ng_AK_2009; expected 204400000.0
quietly summarize value if role == "ng_AK_2009"
assert r(N) == 1
scalar f2965 = r(mean)
display "ng_AK_2009 = " %20.6f f2965
* f2966 = el_AK_2009; expected 362900000.0
quietly summarize value if role == "el_AK_2009"
assert r(N) == 1
scalar f2966 = r(mean)
display "el_AK_2009 = " %20.6f f2966
* f2967 = ng_over_el_AK_2009; expected 0.5632405621383301
scalar f2967 = f2965/f2966
display "ng_over_el_AK_2009 = " %20.6f f2967
* f2968 = ng_AL_2009; expected 653400000.0
quietly summarize value if role == "ng_AL_2009"
assert r(N) == 1
scalar f2968 = r(mean)
display "ng_AL_2009 = " %20.6f f2968
* f2969 = el_AL_2009; expected 3356000000.0
quietly summarize value if role == "el_AL_2009"
assert r(N) == 1
scalar f2969 = r(mean)
display "el_AL_2009 = " %20.6f f2969
* f2970 = ng_over_el_AL_2009; expected 0.19469606674612633
scalar f2970 = f2968/f2969
display "ng_over_el_AL_2009 = " %20.6f f2970
* f2971 = ng_AR_2009; expected 445200000.0
quietly summarize value if role == "ng_AR_2009"
assert r(N) == 1
scalar f2971 = r(mean)
display "ng_AR_2009 = " %20.6f f2971
* f2972 = el_AR_2009; expected 1552400000.0
quietly summarize value if role == "el_AR_2009"
assert r(N) == 1
scalar f2972 = r(mean)
display "el_AR_2009 = " %20.6f f2972
* f2973 = ng_over_el_AR_2009; expected 0.2867817572790518
scalar f2973 = f2971/f2972
display "ng_over_el_AR_2009 = " %20.6f f2973
* f2974 = ng_AZ_2009; expected 613000000.0
quietly summarize value if role == "ng_AZ_2009"
assert r(N) == 1
scalar f2974 = r(mean)
display "ng_AZ_2009 = " %20.6f f2974
* f2975 = el_AZ_2009; expected 3524100000.0
quietly summarize value if role == "el_AZ_2009"
assert r(N) == 1
scalar f2975 = r(mean)
display "el_AZ_2009 = " %20.6f f2975
* f2976 = ng_over_el_AZ_2009; expected 0.17394512074004712
scalar f2976 = f2974/f2975
display "ng_over_el_AZ_2009 = " %20.6f f2976
* f2977 = ng_CA_2009; expected 4533200000.0
quietly summarize value if role == "ng_CA_2009"
assert r(N) == 1
scalar f2977 = r(mean)
display "ng_CA_2009 = " %20.6f f2977
* f2978 = el_CA_2009; expected 13238600000.0
quietly summarize value if role == "el_CA_2009"
assert r(N) == 1
scalar f2978 = r(mean)
display "el_CA_2009 = " %20.6f f2978
* f2979 = ng_over_el_CA_2009; expected 0.3424229148097231
scalar f2979 = f2977/f2978
display "ng_over_el_CA_2009 = " %20.6f f2979
* f2980 = ng_CO_2009; expected 1135100000.0
quietly summarize value if role == "ng_CO_2009"
assert r(N) == 1
scalar f2980 = r(mean)
display "ng_CO_2009 = " %20.6f f2980
* f2981 = el_CO_2009; expected 1740500000.0
quietly summarize value if role == "el_CO_2009"
assert r(N) == 1
scalar f2981 = r(mean)
display "el_CO_2009 = " %20.6f f2981
* f2982 = ng_over_el_CO_2009; expected 0.6521689169778799
scalar f2982 = f2980/f2981
display "ng_over_el_CO_2009 = " %20.6f f2982
* f2983 = ng_CT_2009; expected 651600000.0
quietly summarize value if role == "ng_CT_2009"
assert r(N) == 1
scalar f2983 = r(mean)
display "ng_CT_2009 = " %20.6f f2983
* f2984 = el_CT_2009; expected 2557400000.0
quietly summarize value if role == "el_CT_2009"
assert r(N) == 1
scalar f2984 = r(mean)
display "el_CT_2009 = " %20.6f f2984
* f2985 = ng_over_el_CT_2009; expected 0.2547900211151951
scalar f2985 = f2983/f2984
display "ng_over_el_CT_2009 = " %20.6f f2985
* f2986 = ng_DC_2009; expected 187400000.0
quietly summarize value if role == "ng_DC_2009"
assert r(N) == 1
scalar f2986 = r(mean)
display "ng_DC_2009 = " %20.6f f2986
* f2987 = el_DC_2009; expected 260800000.0
quietly summarize value if role == "el_DC_2009"
assert r(N) == 1
scalar f2987 = r(mean)
display "el_DC_2009 = " %20.6f f2987
* f2988 = ng_over_el_DC_2009; expected 0.718558282208589
scalar f2988 = f2986/f2987
display "ng_over_el_DC_2009 = " %20.6f f2988
* f2989 = ng_DE_2009; expected 178800000.0
quietly summarize value if role == "ng_DE_2009"
assert r(N) == 1
scalar f2989 = r(mean)
display "ng_DE_2009 = " %20.6f f2989
* f2990 = el_DE_2009; expected 610000000.0
quietly summarize value if role == "el_DE_2009"
assert r(N) == 1
scalar f2990 = r(mean)
display "el_DE_2009 = " %20.6f f2990
* f2991 = ng_over_el_DE_2009; expected 0.29311475409836063
scalar f2991 = f2989/f2990
display "ng_over_el_DE_2009 = " %20.6f f2991
* f2992 = ng_FL_2009; expected 307000000.0
quietly summarize value if role == "ng_FL_2009"
assert r(N) == 1
scalar f2992 = r(mean)
display "ng_FL_2009 = " %20.6f f2992
* f2993 = el_FL_2009; expected 14302600000.0
quietly summarize value if role == "el_FL_2009"
assert r(N) == 1
scalar f2993 = r(mean)
display "el_FL_2009 = " %20.6f f2993
* f2994 = ng_over_el_FL_2009; expected 0.02146462880874806
scalar f2994 = f2992/f2993
display "ng_over_el_FL_2009 = " %20.6f f2994
* f2995 = ng_GA_2009; expected 1933000000.0
quietly summarize value if role == "ng_GA_2009"
assert r(N) == 1
scalar f2995 = r(mean)
display "ng_GA_2009 = " %20.6f f2995
* f2996 = el_GA_2009; expected 5587900000.0
quietly summarize value if role == "el_GA_2009"
assert r(N) == 1
scalar f2996 = r(mean)
display "el_GA_2009 = " %20.6f f2996
* f2997 = ng_over_el_GA_2009; expected 0.3459260187190179
scalar f2997 = f2995/f2996
display "ng_over_el_GA_2009 = " %20.6f f2997
* f2998 = ng_HI_2009; expected 18500000.0
quietly summarize value if role == "ng_HI_2009"
assert r(N) == 1
scalar f2998 = r(mean)
display "ng_HI_2009 = " %20.6f f2998
* f2999 = el_HI_2009; expected 739400000.0
quietly summarize value if role == "el_HI_2009"
assert r(N) == 1
scalar f2999 = r(mean)
display "el_HI_2009 = " %20.6f f2999
* f3000 = ng_over_el_HI_2009; expected 0.02502028671896132
scalar f3000 = f2998/f2999
display "ng_over_el_HI_2009 = " %20.6f f3000
* f3001 = ng_IA_2009; expected 689200000.0
quietly summarize value if role == "ng_IA_2009"
assert r(N) == 1
scalar f3001 = r(mean)
display "ng_IA_2009 = " %20.6f f3001
* f3002 = el_IA_2009; expected 1370600000.0
quietly summarize value if role == "el_IA_2009"
assert r(N) == 1
scalar f3002 = r(mean)
display "el_IA_2009 = " %20.6f f3002
* f3003 = ng_over_el_IA_2009; expected 0.502845469137604
scalar f3003 = f3001/f3002
display "ng_over_el_IA_2009 = " %20.6f f3003
* f3004 = ng_ID_2009; expected 269100000.0
quietly summarize value if role == "ng_ID_2009"
assert r(N) == 1
scalar f3004 = r(mean)
display "ng_ID_2009 = " %20.6f f3004
* f3005 = el_ID_2009; expected 667200000.0
quietly summarize value if role == "el_ID_2009"
assert r(N) == 1
scalar f3005 = r(mean)
display "el_ID_2009 = " %20.6f f3005
* f3006 = ng_over_el_ID_2009; expected 0.4033273381294964
scalar f3006 = f3004/f3005
display "ng_over_el_ID_2009 = " %20.6f f3006
* f3007 = ng_IL_2009; expected 3947400000.0
quietly summarize value if role == "ng_IL_2009"
assert r(N) == 1
scalar f3007 = r(mean)
display "ng_IL_2009 = " %20.6f f3007
* f3008 = el_IL_2009; expected 4996400000.0
quietly summarize value if role == "el_IL_2009"
assert r(N) == 1
scalar f3008 = r(mean)
display "el_IL_2009 = " %20.6f f3008
* f3009 = ng_over_el_IL_2009; expected 0.7900488351613162
scalar f3009 = f3007/f3008
display "ng_over_el_IL_2009 = " %20.6f f3009
* f3010 = ng_IN_2009; expected 1510600000.0
quietly summarize value if role == "ng_IN_2009"
assert r(N) == 1
scalar f3010 = r(mean)
display "ng_IN_2009 = " %20.6f f3010
* f3011 = el_IN_2009; expected 3093200000.0
quietly summarize value if role == "el_IN_2009"
assert r(N) == 1
scalar f3011 = r(mean)
display "el_IN_2009 = " %20.6f f3011
* f3012 = ng_over_el_IN_2009; expected 0.4883615673089357
scalar f3012 = f3010/f3011
display "ng_over_el_IN_2009 = " %20.6f f3012
* f3013 = ng_KS_2009; expected 788900000.0
quietly summarize value if role == "ng_KS_2009"
assert r(N) == 1
scalar f3013 = r(mean)
display "ng_KS_2009 = " %20.6f f3013
* f3014 = el_KS_2009; expected 1253600000.0
quietly summarize value if role == "el_KS_2009"
assert r(N) == 1
scalar f3014 = r(mean)
display "el_KS_2009 = " %20.6f f3014
* f3015 = ng_over_el_KS_2009; expected 0.6293075941289088
scalar f3015 = f3013/f3014
display "ng_over_el_KS_2009 = " %20.6f f3015
* f3016 = ng_KY_2009; expected 620300000.0
quietly summarize value if role == "ng_KY_2009"
assert r(N) == 1
scalar f3016 = r(mean)
display "ng_KY_2009 = " %20.6f f3016
* f3017 = el_KY_2009; expected 2223400000.0
quietly summarize value if role == "el_KY_2009"
assert r(N) == 1
scalar f3017 = r(mean)
display "el_KY_2009 = " %20.6f f3017
* f3018 = ng_over_el_KY_2009; expected 0.2789871368174867
scalar f3018 = f3016/f3017
display "ng_over_el_KY_2009 = " %20.6f f3018
* f3019 = ng_LA_2009; expected 480100000.0
quietly summarize value if role == "ng_LA_2009"
assert r(N) == 1
scalar f3019 = r(mean)
display "ng_LA_2009 = " %20.6f f3019
* f3020 = el_LA_2009; expected 2410900000.0
quietly summarize value if role == "el_LA_2009"
assert r(N) == 1
scalar f3020 = r(mean)
display "el_LA_2009 = " %20.6f f3020
* f3021 = ng_over_el_LA_2009; expected 0.19913725164876186
scalar f3021 = f3019/f3020
display "ng_over_el_LA_2009 = " %20.6f f3021
* f3022 = ng_MA_2009; expected 1973300000.0
quietly summarize value if role == "ng_MA_2009"
assert r(N) == 1
scalar f3022 = r(mean)
display "ng_MA_2009 = " %20.6f f3022
* f3023 = el_MA_2009; expected 3286200000.0
quietly summarize value if role == "el_MA_2009"
assert r(N) == 1
scalar f3023 = r(mean)
display "el_MA_2009 = " %20.6f f3023
* f3024 = ng_over_el_MA_2009; expected 0.6004807984906579
scalar f3024 = f3022/f3023
display "ng_over_el_MA_2009 = " %20.6f f3024
* f3025 = ng_MD_2009; expected 1135500000.0
quietly summarize value if role == "ng_MD_2009"
assert r(N) == 1
scalar f3025 = r(mean)
display "ng_MD_2009 = " %20.6f f3025
* f3026 = el_MD_2009; expected 4037200000.0
quietly summarize value if role == "el_MD_2009"
assert r(N) == 1
scalar f3026 = r(mean)
display "el_MD_2009 = " %20.6f f3026
* f3027 = ng_over_el_MD_2009; expected 0.2812592886158724
scalar f3027 = f3025/f3026
display "ng_over_el_MD_2009 = " %20.6f f3027
* f3028 = ng_ME_2009; expected 21100000.0
quietly summarize value if role == "ng_ME_2009"
assert r(N) == 1
scalar f3028 = r(mean)
display "ng_ME_2009 = " %20.6f f3028
* f3029 = el_ME_2009; expected 681800000.0
quietly summarize value if role == "el_ME_2009"
assert r(N) == 1
scalar f3029 = r(mean)
display "el_ME_2009 = " %20.6f f3029
* f3030 = ng_over_el_ME_2009; expected 0.030947491933118215
scalar f3030 = f3028/f3029
display "ng_over_el_ME_2009 = " %20.6f f3030
* f3031 = ng_MI_2009; expected 3686600000.0
quietly summarize value if role == "ng_MI_2009"
assert r(N) == 1
scalar f3031 = r(mean)
display "ng_MI_2009 = " %20.6f f3031
* f3032 = el_MI_2009; expected 3812700000.0
quietly summarize value if role == "el_MI_2009"
assert r(N) == 1
scalar f3032 = r(mean)
display "el_MI_2009 = " %20.6f f3032
* f3033 = ng_over_el_MI_2009; expected 0.9669263251763842
scalar f3033 = f3031/f3032
display "ng_over_el_MI_2009 = " %20.6f f3033
* f3034 = ng_MN_2009; expected 1198500000.0
quietly summarize value if role == "ng_MN_2009"
assert r(N) == 1
scalar f3034 = r(mean)
display "ng_MN_2009 = " %20.6f f3034
* f3035 = el_MN_2009; expected 2212300000.0
quietly summarize value if role == "el_MN_2009"
assert r(N) == 1
scalar f3035 = r(mean)
display "el_MN_2009 = " %20.6f f3035
* f3036 = ng_over_el_MN_2009; expected 0.5417438864530127
scalar f3036 = f3034/f3035
display "ng_over_el_MN_2009 = " %20.6f f3036
* f3037 = ng_MO_2009; expected 1340500000.0
quietly summarize value if role == "ng_MO_2009"
assert r(N) == 1
scalar f3037 = r(mean)
display "ng_MO_2009 = " %20.6f f3037
* f3038 = el_MO_2009; expected 2924100000.0
quietly summarize value if role == "el_MO_2009"
assert r(N) == 1
scalar f3038 = r(mean)
display "el_MO_2009 = " %20.6f f3038
* f3039 = ng_over_el_MO_2009; expected 0.4584316541841934
scalar f3039 = f3037/f3038
display "ng_over_el_MO_2009 = " %20.6f f3039
* f3040 = ng_MS_2009; expected 263600000.0
quietly summarize value if role == "ng_MS_2009"
assert r(N) == 1
scalar f3040 = r(mean)
display "ng_MS_2009 = " %20.6f f3040
* f3041 = el_MS_2009; expected 1849900000.0
quietly summarize value if role == "el_MS_2009"
assert r(N) == 1
scalar f3041 = r(mean)
display "el_MS_2009 = " %20.6f f3041
* f3042 = ng_over_el_MS_2009; expected 0.14249418887507434
scalar f3042 = f3040/f3041
display "ng_over_el_MS_2009 = " %20.6f f3042
* f3043 = ng_MT_2009; expected 206800000.0
quietly summarize value if role == "ng_MT_2009"
assert r(N) == 1
scalar f3043 = r(mean)
display "ng_MT_2009 = " %20.6f f3043
* f3044 = el_MT_2009; expected 428100000.0
quietly summarize value if role == "el_MT_2009"
assert r(N) == 1
scalar f3044 = r(mean)
display "el_MT_2009 = " %20.6f f3044
* f3045 = ng_over_el_MT_2009; expected 0.4830647045082925
scalar f3045 = f3043/f3044
display "ng_over_el_MT_2009 = " %20.6f f3045
* f3046 = ng_NC_2009; expected 935400000.0
quietly summarize value if role == "ng_NC_2009"
assert r(N) == 1
scalar f3046 = r(mean)
display "ng_NC_2009 = " %20.6f f3046
* f3047 = el_NC_2009; expected 5627200000.0
quietly summarize value if role == "el_NC_2009"
assert r(N) == 1
scalar f3047 = r(mean)
display "el_NC_2009 = " %20.6f f3047
* f3048 = ng_over_el_NC_2009; expected 0.16622831959056014
scalar f3048 = f3046/f3047
display "ng_over_el_NC_2009 = " %20.6f f3048
* f3049 = ng_ND_2009; expected 97400000.0
quietly summarize value if role == "ng_ND_2009"
assert r(N) == 1
scalar f3049 = r(mean)
display "ng_ND_2009 = " %20.6f f3049
* f3050 = el_ND_2009; expected 337300000.0
quietly summarize value if role == "el_ND_2009"
assert r(N) == 1
scalar f3050 = r(mean)
display "el_ND_2009 = " %20.6f f3050
* f3051 = ng_over_el_ND_2009; expected 0.28876371182923216
scalar f3051 = f3049/f3050
display "ng_over_el_ND_2009 = " %20.6f f3051
* f3052 = ng_NE_2009; expected 374900000.0
quietly summarize value if role == "ng_NE_2009"
assert r(N) == 1
scalar f3052 = r(mean)
display "ng_NE_2009 = " %20.6f f3052
* f3053 = el_NE_2009; expected 820300000.0
quietly summarize value if role == "el_NE_2009"
assert r(N) == 1
scalar f3053 = r(mean)
display "el_NE_2009 = " %20.6f f3053
* f3054 = ng_over_el_NE_2009; expected 0.4570279166158722
scalar f3054 = f3052/f3053
display "ng_over_el_NE_2009 = " %20.6f f3054
* f3055 = ng_NH_2009; expected 110600000.0
quietly summarize value if role == "ng_NH_2009"
assert r(N) == 1
scalar f3055 = r(mean)
display "ng_NH_2009 = " %20.6f f3055
* f3056 = el_NH_2009; expected 724700000.0
quietly summarize value if role == "el_NH_2009"
assert r(N) == 1
scalar f3056 = r(mean)
display "el_NH_2009 = " %20.6f f3056
* f3057 = ng_over_el_NH_2009; expected 0.15261487512073962
scalar f3057 = f3055/f3056
display "ng_over_el_NH_2009 = " %20.6f f3057
* f3058 = ng_NJ_2009; expected 3286300000.0
quietly summarize value if role == "ng_NJ_2009"
assert r(N) == 1
scalar f3058 = r(mean)
display "ng_NJ_2009 = " %20.6f f3058
* f3059 = el_NJ_2009; expected 4540700000.0
quietly summarize value if role == "el_NJ_2009"
assert r(N) == 1
scalar f3059 = r(mean)
display "el_NJ_2009 = " %20.6f f3059
* f3060 = ng_over_el_NJ_2009; expected 0.7237430352148347
scalar f3060 = f3058/f3059
display "ng_over_el_NJ_2009 = " %20.6f f3060
* f3061 = ng_NM_2009; expected 308800000.0
quietly summarize value if role == "ng_NM_2009"
assert r(N) == 1
scalar f3061 = r(mean)
display "ng_NM_2009 = " %20.6f f3061
* f3062 = el_NM_2009; expected 651900000.0
quietly summarize value if role == "el_NM_2009"
assert r(N) == 1
scalar f3062 = r(mean)
display "el_NM_2009 = " %20.6f f3062
* f3063 = ng_over_el_NM_2009; expected 0.47369228409265224
scalar f3063 = f3061/f3062
display "ng_over_el_NM_2009 = " %20.6f f3063
* f3064 = ng_NV_2009; expected 510600000.0
quietly summarize value if role == "ng_NV_2009"
assert r(N) == 1
scalar f3064 = r(mean)
display "ng_NV_2009 = " %20.6f f3064
* f3065 = el_NV_2009; expected 1527400000.0
quietly summarize value if role == "el_NV_2009"
assert r(N) == 1
scalar f3065 = r(mean)
display "el_NV_2009 = " %20.6f f3065
* f3066 = ng_over_el_NV_2009; expected 0.33429357077386407
scalar f3066 = f3064/f3065
display "ng_over_el_NV_2009 = " %20.6f f3066
* f3067 = ng_NY_2009; expected 6093300000.0
quietly summarize value if role == "ng_NY_2009"
assert r(N) == 1
scalar f3067 = r(mean)
display "ng_NY_2009 = " %20.6f f3067
* f3068 = el_NY_2009; expected 8442900000.0
quietly summarize value if role == "el_NY_2009"
assert r(N) == 1
scalar f3068 = r(mean)
display "el_NY_2009 = " %20.6f f3068
* f3069 = ng_over_el_NY_2009; expected 0.7217069964111857
scalar f3069 = f3067/f3068
display "ng_over_el_NY_2009 = " %20.6f f3069
* f3070 = ng_OH_2009; expected 3708000000.0
quietly summarize value if role == "ng_OH_2009"
assert r(N) == 1
scalar f3070 = r(mean)
display "ng_OH_2009 = " %20.6f f3070
* f3071 = el_OH_2009; expected 5484400000.0
quietly summarize value if role == "el_OH_2009"
assert r(N) == 1
scalar f3071 = r(mean)
display "el_OH_2009 = " %20.6f f3071
* f3072 = ng_over_el_OH_2009; expected 0.6760994821676026
scalar f3072 = f3070/f3071
display "ng_over_el_OH_2009 = " %20.6f f3072
* f3073 = ng_OK_2009; expected 709500000.0
quietly summarize value if role == "ng_OK_2009"
assert r(N) == 1
scalar f3073 = r(mean)
display "ng_OK_2009 = " %20.6f f3073
* f3074 = el_OK_2009; expected 1836900000.0
quietly summarize value if role == "el_OK_2009"
assert r(N) == 1
scalar f3074 = r(mean)
display "el_OK_2009 = " %20.6f f3074
* f3075 = ng_over_el_OK_2009; expected 0.38624857096194676
scalar f3075 = f3073/f3074
display "ng_over_el_OK_2009 = " %20.6f f3075
* f3076 = ng_OR_2009; expected 650800000.0
quietly summarize value if role == "ng_OR_2009"
assert r(N) == 1
scalar f3076 = r(mean)
display "ng_OR_2009 = " %20.6f f3076
* f3077 = el_OR_2009; expected 1718700000.0
quietly summarize value if role == "el_OR_2009"
assert r(N) == 1
scalar f3077 = r(mean)
display "el_OR_2009 = " %20.6f f3077
* f3078 = ng_over_el_OR_2009; expected 0.3786582882411125
scalar f3078 = f3076/f3077
display "ng_over_el_OR_2009 = " %20.6f f3078
* f3079 = ng_PA_2009; expected 3356500000.0
quietly summarize value if role == "ng_PA_2009"
assert r(N) == 1
scalar f3079 = r(mean)
display "ng_PA_2009 = " %20.6f f3079
* f3080 = el_PA_2009; expected 6162200000.0
quietly summarize value if role == "el_PA_2009"
assert r(N) == 1
scalar f3080 = r(mean)
display "el_PA_2009 = " %20.6f f3080
* f3081 = ng_over_el_PA_2009; expected 0.5446918308396352
scalar f3081 = f3079/f3080
display "ng_over_el_PA_2009 = " %20.6f f3081
* f3082 = ng_RI_2009; expected 305600000.0
quietly summarize value if role == "ng_RI_2009"
assert r(N) == 1
scalar f3082 = r(mean)
display "ng_RI_2009 = " %20.6f f3082
* f3083 = el_RI_2009; expected 458200000.0
quietly summarize value if role == "el_RI_2009"
assert r(N) == 1
scalar f3083 = r(mean)
display "el_RI_2009 = " %20.6f f3083
* f3084 = ng_over_el_RI_2009; expected 0.6669576604103011
scalar f3084 = f3082/f3083
display "ng_over_el_RI_2009 = " %20.6f f3084
* f3085 = ng_SC_2009; expected 405000000.0
quietly summarize value if role == "ng_SC_2009"
assert r(N) == 1
scalar f3085 = r(mean)
display "ng_SC_2009 = " %20.6f f3085
* f3086 = el_SC_2009; expected 3086900000.0
quietly summarize value if role == "el_SC_2009"
assert r(N) == 1
scalar f3086 = r(mean)
display "el_SC_2009 = " %20.6f f3086
* f3087 = ng_over_el_SC_2009; expected 0.1311995853445204
scalar f3087 = f3085/f3086
display "ng_over_el_SC_2009 = " %20.6f f3087
* f3088 = ng_SD_2009; expected 124300000.0
quietly summarize value if role == "ng_SD_2009"
assert r(N) == 1
scalar f3088 = r(mean)
display "ng_SD_2009 = " %20.6f f3088
* f3089 = el_SD_2009; expected 382800000.0
quietly summarize value if role == "el_SD_2009"
assert r(N) == 1
scalar f3089 = r(mean)
display "el_SD_2009 = " %20.6f f3089
* f3090 = ng_over_el_SD_2009; expected 0.32471264367816094
scalar f3090 = f3088/f3089
display "ng_over_el_SD_2009 = " %20.6f f3090
* f3091 = ng_TN_2009; expected 803200000.0
quietly summarize value if role == "ng_TN_2009"
assert r(N) == 1
scalar f3091 = r(mean)
display "ng_TN_2009 = " %20.6f f3091
* f3092 = el_TN_2009; expected 3755400000.0
quietly summarize value if role == "el_TN_2009"
assert r(N) == 1
scalar f3092 = r(mean)
display "el_TN_2009 = " %20.6f f3092
* f3093 = ng_over_el_TN_2009; expected 0.21387868136550034
scalar f3093 = f3091/f3092
display "ng_over_el_TN_2009 = " %20.6f f3093
* f3094 = ng_TX_2009; expected 2150200000.0
quietly summarize value if role == "ng_TX_2009"
assert r(N) == 1
scalar f3094 = r(mean)
display "ng_TX_2009 = " %20.6f f3094
* f3095 = el_TX_2009; expected 16074300000.0
quietly summarize value if role == "el_TX_2009"
assert r(N) == 1
scalar f3095 = r(mean)
display "el_TX_2009 = " %20.6f f3095
* f3096 = ng_over_el_TX_2009; expected 0.133766322639244
scalar f3096 = f3094/f3095
display "ng_over_el_TX_2009 = " %20.6f f3096
* f3097 = ng_UT_2009; expected 583400000.0
quietly summarize value if role == "ng_UT_2009"
assert r(N) == 1
scalar f3097 = r(mean)
display "ng_UT_2009 = " %20.6f f3097
* f3098 = el_UT_2009; expected 739900000.0
quietly summarize value if role == "el_UT_2009"
assert r(N) == 1
scalar f3098 = r(mean)
display "el_UT_2009 = " %20.6f f3098
* f3099 = ng_over_el_UT_2009; expected 0.7884849303959994
scalar f3099 = f3097/f3098
display "ng_over_el_UT_2009 = " %20.6f f3099
* f3100 = ng_VA_2009; expected 1167900000.0
quietly summarize value if role == "ng_VA_2009"
assert r(N) == 1
scalar f3100 = r(mean)
display "ng_VA_2009 = " %20.6f f3100
* f3101 = el_VA_2009; expected 4747600000.0
quietly summarize value if role == "el_VA_2009"
assert r(N) == 1
scalar f3101 = r(mean)
display "el_VA_2009 = " %20.6f f3101
* f3102 = ng_over_el_VA_2009; expected 0.24599797792568878
scalar f3102 = f3100/f3101
display "ng_over_el_VA_2009 = " %20.6f f3102
* f3103 = ng_VT_2009; expected 55000000.0
quietly summarize value if role == "ng_VT_2009"
assert r(N) == 1
scalar f3103 = r(mean)
display "ng_VT_2009 = " %20.6f f3103
* f3104 = el_VT_2009; expected 316100000.0
quietly summarize value if role == "el_VT_2009"
assert r(N) == 1
scalar f3104 = r(mean)
display "el_VT_2009 = " %20.6f f3104
* f3105 = ng_over_el_VT_2009; expected 0.17399557102182853
scalar f3105 = f3103/f3104
display "ng_over_el_VT_2009 = " %20.6f f3105
* f3106 = ng_WA_2009; expected 1173800000.0
quietly summarize value if role == "ng_WA_2009"
assert r(N) == 1
scalar f3106 = r(mean)
display "ng_WA_2009 = " %20.6f f3106
* f3107 = el_WA_2009; expected 2821800000.0
quietly summarize value if role == "el_WA_2009"
assert r(N) == 1
scalar f3107 = r(mean)
display "el_WA_2009 = " %20.6f f3107
* f3108 = ng_over_el_WA_2009; expected 0.41597561839960306
scalar f3108 = f3106/f3107
display "ng_over_el_WA_2009 = " %20.6f f3108
* f3109 = ng_WI_2009; expected 1433000000.0
quietly summarize value if role == "ng_WI_2009"
assert r(N) == 1
scalar f3109 = r(mean)
display "ng_WI_2009 = " %20.6f f3109
* f3110 = el_WI_2009; expected 2556700000.0
quietly summarize value if role == "el_WI_2009"
assert r(N) == 1
scalar f3110 = r(mean)
display "el_WI_2009 = " %20.6f f3110
* f3111 = ng_over_el_WI_2009; expected 0.5604881292290844
scalar f3111 = f3109/f3110
display "ng_over_el_WI_2009 = " %20.6f f3111
* f3112 = ng_WV_2009; expected 386000000.0
quietly summarize value if role == "ng_WV_2009"
assert r(N) == 1
scalar f3112 = r(mean)
display "ng_WV_2009 = " %20.6f f3112
* f3113 = el_WV_2009; expected 915800000.0
quietly summarize value if role == "el_WV_2009"
assert r(N) == 1
scalar f3113 = r(mean)
display "el_WV_2009 = " %20.6f f3113
* f3114 = ng_over_el_WV_2009; expected 0.42148940816772223
scalar f3114 = f3112/f3113
display "ng_over_el_WV_2009 = " %20.6f f3114
* f3115 = ng_WY_2009; expected 118800000.0
quietly summarize value if role == "ng_WY_2009"
assert r(N) == 1
scalar f3115 = r(mean)
display "ng_WY_2009 = " %20.6f f3115
* f3116 = el_WY_2009; expected 233300000.0
quietly summarize value if role == "el_WY_2009"
assert r(N) == 1
scalar f3116 = r(mean)
display "el_WY_2009 = " %20.6f f3116
* f3117 = ng_over_el_WY_2009; expected 0.5092156022288898
scalar f3117 = f3115/f3116
display "ng_over_el_WY_2009 = " %20.6f f3117
* f3118 = ng_US_2009; expected 57840500000.0
quietly summarize value if role == "ng_US_2009"
assert r(N) == 1
scalar f3118 = r(mean)
display "ng_US_2009 = " %20.6f f3118
* f3119 = el_US_2009; expected 157043600000.0
quietly summarize value if role == "el_US_2009"
assert r(N) == 1
scalar f3119 = r(mean)
display "el_US_2009 = " %20.6f f3119
* f3120 = ng_over_el_US_2009; expected 0.3683085461617029
scalar f3120 = f3118/f3119
display "ng_over_el_US_2009 = " %20.6f f3120
* f3121 = ng_AK_2010; expected 166400000.0
quietly summarize value if role == "ng_AK_2010"
assert r(N) == 1
scalar f3121 = r(mean)
display "ng_AK_2010 = " %20.6f f3121
* f3122 = el_AK_2010; expected 340300000.0
quietly summarize value if role == "el_AK_2010"
assert r(N) == 1
scalar f3122 = r(mean)
display "el_AK_2010 = " %20.6f f3122
* f3123 = ng_over_el_AK_2010; expected 0.4889803114898619
scalar f3123 = f3121/f3122
display "ng_over_el_AK_2010 = " %20.6f f3123
* f3124 = ng_AL_2010; expected 666600000.0
quietly summarize value if role == "ng_AL_2010"
assert r(N) == 1
scalar f3124 = r(mean)
display "ng_AL_2010 = " %20.6f f3124
* f3125 = el_AL_2010; expected 3790700000.0
quietly summarize value if role == "el_AL_2010"
assert r(N) == 1
scalar f3125 = r(mean)
display "el_AL_2010 = " %20.6f f3125
* f3126 = ng_over_el_AL_2010; expected 0.17585142585802094
scalar f3126 = f3124/f3125
display "ng_over_el_AL_2010 = " %20.6f f3126
* f3127 = ng_AR_2010; expected 417800000.0
quietly summarize value if role == "ng_AR_2010"
assert r(N) == 1
scalar f3127 = r(mean)
display "ng_AR_2010 = " %20.6f f3127
* f3128 = el_AR_2010; expected 1702900000.0
quietly summarize value if role == "el_AR_2010"
assert r(N) == 1
scalar f3128 = r(mean)
display "el_AR_2010 = " %20.6f f3128
* f3129 = ng_over_el_AR_2010; expected 0.2453461741734688
scalar f3129 = f3127/f3128
display "ng_over_el_AR_2010 = " %20.6f f3129
* f3130 = ng_AZ_2010; expected 600100000.0
quietly summarize value if role == "ng_AZ_2010"
assert r(N) == 1
scalar f3130 = r(mean)
display "ng_AZ_2010 = " %20.6f f3130
* f3131 = el_AZ_2010; expected 3558200000.0
quietly summarize value if role == "el_AZ_2010"
assert r(N) == 1
scalar f3131 = r(mean)
display "el_AZ_2010 = " %20.6f f3131
* f3132 = ng_over_el_AZ_2010; expected 0.16865268956213816
scalar f3132 = f3130/f3131
display "ng_over_el_AZ_2010 = " %20.6f f3132
* f3133 = ng_CA_2010; expected 4909300000.0
quietly summarize value if role == "ng_CA_2010"
assert r(N) == 1
scalar f3133 = r(mean)
display "ng_CA_2010 = " %20.6f f3133
* f3134 = el_CA_2010; expected 12873600000.0
quietly summarize value if role == "el_CA_2010"
assert r(N) == 1
scalar f3134 = r(mean)
display "el_CA_2010 = " %20.6f f3134
* f3135 = ng_over_el_CA_2010; expected 0.38134632115336814
scalar f3135 = f3133/f3134
display "ng_over_el_CA_2010 = " %20.6f f3135
* f3136 = ng_CO_2010; expected 1066900000.0
quietly summarize value if role == "ng_CO_2010"
assert r(N) == 1
scalar f3136 = r(mean)
display "ng_CO_2010 = " %20.6f f3136
* f3137 = el_CO_2010; expected 1997900000.0
quietly summarize value if role == "el_CO_2010"
assert r(N) == 1
scalar f3137 = r(mean)
display "el_CO_2010 = " %20.6f f3137
* f3138 = ng_over_el_CO_2010; expected 0.5340107112468091
scalar f3138 = f3136/f3137
display "ng_over_el_CO_2010 = " %20.6f f3138
* f3139 = ng_CT_2010; expected 637900000.0
quietly summarize value if role == "ng_CT_2010"
assert r(N) == 1
scalar f3139 = r(mean)
display "ng_CT_2010 = " %20.6f f3139
* f3140 = el_CT_2010; expected 2514500000.0
quietly summarize value if role == "el_CT_2010"
assert r(N) == 1
scalar f3140 = r(mean)
display "el_CT_2010 = " %20.6f f3140
* f3141 = ng_over_el_CT_2010; expected 0.25368860608470867
scalar f3141 = f3139/f3140
display "ng_over_el_CT_2010 = " %20.6f f3141
* f3142 = ng_DC_2010; expected 184100000.0
quietly summarize value if role == "ng_DC_2010"
assert r(N) == 1
scalar f3142 = r(mean)
display "ng_DC_2010 = " %20.6f f3142
* f3143 = el_DC_2010; expected 297500000.0
quietly summarize value if role == "el_DC_2010"
assert r(N) == 1
scalar f3143 = r(mean)
display "el_DC_2010 = " %20.6f f3143
* f3144 = ng_over_el_DC_2010; expected 0.6188235294117647
scalar f3144 = f3142/f3143
display "ng_over_el_DC_2010 = " %20.6f f3144
* f3145 = ng_DE_2010; expected 153100000.0
quietly summarize value if role == "ng_DE_2010"
assert r(N) == 1
scalar f3145 = r(mean)
display "ng_DE_2010 = " %20.6f f3145
* f3146 = el_DE_2010; expected 657100000.0
quietly summarize value if role == "el_DE_2010"
assert r(N) == 1
scalar f3146 = r(mean)
display "el_DE_2010 = " %20.6f f3146
* f3147 = ng_over_el_DE_2010; expected 0.23299345609496272
scalar f3147 = f3145/f3146
display "ng_over_el_DE_2010 = " %20.6f f3147
* f3148 = ng_FL_2010; expected 335300000.0
quietly summarize value if role == "ng_FL_2010"
assert r(N) == 1
scalar f3148 = r(mean)
display "ng_FL_2010 = " %20.6f f3148
* f3149 = el_FL_2010; expected 13982200000.0
quietly summarize value if role == "el_FL_2010"
assert r(N) == 1
scalar f3149 = r(mean)
display "el_FL_2010 = " %20.6f f3149
* f3150 = ng_over_el_FL_2010; expected 0.023980489479481053
scalar f3150 = f3148/f3149
display "ng_over_el_FL_2010 = " %20.6f f3150
* f3151 = ng_GA_2010; expected 2103600000.0
quietly summarize value if role == "ng_GA_2010"
assert r(N) == 1
scalar f3151 = r(mean)
display "ng_GA_2010 = " %20.6f f3151
* f3152 = el_GA_2010; expected 6198400000.0
quietly summarize value if role == "el_GA_2010"
assert r(N) == 1
scalar f3152 = r(mean)
display "el_GA_2010 = " %20.6f f3152
* f3153 = ng_over_el_GA_2010; expected 0.3393779039752194
scalar f3153 = f3151/f3152
display "ng_over_el_GA_2010 = " %20.6f f3153
* f3154 = ng_HI_2010; expected 22700000.0
quietly summarize value if role == "ng_HI_2010"
assert r(N) == 1
scalar f3154 = r(mean)
display "ng_HI_2010 = " %20.6f f3154
* f3155 = el_HI_2010; expected 840100000.0
quietly summarize value if role == "el_HI_2010"
assert r(N) == 1
scalar f3155 = r(mean)
display "el_HI_2010 = " %20.6f f3155
* f3156 = ng_over_el_HI_2010; expected 0.02702059278657303
scalar f3156 = f3154/f3155
display "ng_over_el_HI_2010 = " %20.6f f3156
* f3157 = ng_IA_2010; expected 654400000.0
quietly summarize value if role == "ng_IA_2010"
assert r(N) == 1
scalar f3157 = r(mean)
display "ng_IA_2010 = " %20.6f f3157
* f3158 = el_IA_2010; expected 1516900000.0
quietly summarize value if role == "el_IA_2010"
assert r(N) == 1
scalar f3158 = r(mean)
display "el_IA_2010 = " %20.6f f3158
* f3159 = ng_over_el_IA_2010; expected 0.4314061572944822
scalar f3159 = f3157/f3158
display "ng_over_el_IA_2010 = " %20.6f f3159
* f3160 = ng_ID_2010; expected 214600000.0
quietly summarize value if role == "ng_ID_2010"
assert r(N) == 1
scalar f3160 = r(mean)
display "ng_ID_2010 = " %20.6f f3160
* f3161 = el_ID_2010; expected 649800000.0
quietly summarize value if role == "el_ID_2010"
assert r(N) == 1
scalar f3161 = r(mean)
display "el_ID_2010 = " %20.6f f3161
* f3162 = ng_over_el_ID_2010; expected 0.33025546321945215
scalar f3162 = f3160/f3161
display "ng_over_el_ID_2010 = " %20.6f f3162
* f3163 = ng_IL_2010; expected 3911600000.0
quietly summarize value if role == "ng_IL_2010"
assert r(N) == 1
scalar f3163 = r(mean)
display "ng_IL_2010 = " %20.6f f3163
* f3164 = el_IL_2010; expected 5599000000.0
quietly summarize value if role == "el_IL_2010"
assert r(N) == 1
scalar f3164 = r(mean)
display "el_IL_2010 = " %20.6f f3164
* f3165 = ng_over_el_IL_2010; expected 0.6986247544204323
scalar f3165 = f3163/f3164
display "ng_over_el_IL_2010 = " %20.6f f3165
* f3166 = ng_IN_2010; expected 1194500000.0
quietly summarize value if role == "ng_IN_2010"
assert r(N) == 1
scalar f3166 = r(mean)
display "ng_IN_2010 = " %20.6f f3166
* f3167 = el_IN_2010; expected 3350400000.0
quietly summarize value if role == "el_IN_2010"
assert r(N) == 1
scalar f3167 = r(mean)
display "el_IN_2010 = " %20.6f f3167
* f3168 = ng_over_el_IN_2010; expected 0.356524594078319
scalar f3168 = f3166/f3167
display "ng_over_el_IN_2010 = " %20.6f f3168
* f3169 = ng_KS_2010; expected 712100000.0
quietly summarize value if role == "ng_KS_2010"
assert r(N) == 1
scalar f3169 = r(mean)
display "ng_KS_2010 = " %20.6f f3169
* f3170 = el_KS_2010; expected 1437100000.0
quietly summarize value if role == "el_KS_2010"
assert r(N) == 1
scalar f3170 = r(mean)
display "el_KS_2010 = " %20.6f f3170
* f3171 = ng_over_el_KS_2010; expected 0.49551179458631966
scalar f3171 = f3169/f3170
display "ng_over_el_KS_2010 = " %20.6f f3171
* f3172 = ng_KY_2010; expected 545000000.0
quietly summarize value if role == "ng_KY_2010"
assert r(N) == 1
scalar f3172 = r(mean)
display "ng_KY_2010 = " %20.6f f3172
* f3173 = el_KY_2010; expected 2496800000.0
quietly summarize value if role == "el_KY_2010"
assert r(N) == 1
scalar f3173 = r(mean)
display "el_KY_2010 = " %20.6f f3173
* f3174 = ng_over_el_KY_2010; expected 0.2182793976289651
scalar f3174 = f3172/f3173
display "ng_over_el_KY_2010 = " %20.6f f3174
* f3175 = ng_LA_2010; expected 533900000.0
quietly summarize value if role == "ng_LA_2010"
assert r(N) == 1
scalar f3175 = r(mean)
display "ng_LA_2010 = " %20.6f f3175
* f3176 = el_LA_2010; expected 2935200000.0
quietly summarize value if role == "el_LA_2010"
assert r(N) == 1
scalar f3176 = r(mean)
display "el_LA_2010 = " %20.6f f3176
* f3177 = ng_over_el_LA_2010; expected 0.18189561188334696
scalar f3177 = f3175/f3176
display "ng_over_el_LA_2010 = " %20.6f f3177
* f3178 = ng_MA_2010; expected 1825000000.0
quietly summarize value if role == "ng_MA_2010"
assert r(N) == 1
scalar f3178 = r(mean)
display "ng_MA_2010 = " %20.6f f3178
* f3179 = el_MA_2010; expected 3124500000.0
quietly summarize value if role == "el_MA_2010"
assert r(N) == 1
scalar f3179 = r(mean)
display "el_MA_2010 = " %20.6f f3179
* f3180 = ng_over_el_MA_2010; expected 0.5840934549527924
scalar f3180 = f3178/f3179
display "ng_over_el_MA_2010 = " %20.6f f3180
* f3181 = ng_MD_2010; expected 1042800000.0
quietly summarize value if role == "ng_MD_2010"
assert r(N) == 1
scalar f3181 = r(mean)
display "ng_MD_2010 = " %20.6f f3181
* f3182 = el_MD_2010; expected 4142900000.0
quietly summarize value if role == "el_MD_2010"
assert r(N) == 1
scalar f3182 = r(mean)
display "el_MD_2010 = " %20.6f f3182
* f3183 = ng_over_el_MD_2010; expected 0.2517077409544039
scalar f3183 = f3181/f3182
display "ng_over_el_MD_2010 = " %20.6f f3183
* f3184 = ng_ME_2010; expected 17400000.0
quietly summarize value if role == "ng_ME_2010"
assert r(N) == 1
scalar f3184 = r(mean)
display "ng_ME_2010 = " %20.6f f3184
* f3185 = el_ME_2010; expected 687000000.0
quietly summarize value if role == "el_ME_2010"
assert r(N) == 1
scalar f3185 = r(mean)
display "el_ME_2010 = " %20.6f f3185
* f3186 = ng_over_el_ME_2010; expected 0.025327510917030567
scalar f3186 = f3184/f3185
display "ng_over_el_ME_2010 = " %20.6f f3186
* f3187 = ng_MI_2010; expected 3445000000.0
quietly summarize value if role == "ng_MI_2010"
assert r(N) == 1
scalar f3187 = r(mean)
display "ng_MI_2010 = " %20.6f f3187
* f3188 = el_MI_2010; expected 4320800000.0
quietly summarize value if role == "el_MI_2010"
assert r(N) == 1
scalar f3188 = r(mean)
display "el_MI_2010 = " %20.6f f3188
* f3189 = ng_over_el_MI_2010; expected 0.797306054434364
scalar f3189 = f3187/f3188
display "ng_over_el_MI_2010 = " %20.6f f3189
* f3190 = ng_MN_2010; expected 1077400000.0
quietly summarize value if role == "ng_MN_2010"
assert r(N) == 1
scalar f3190 = r(mean)
display "ng_MN_2010 = " %20.6f f3190
* f3191 = el_MN_2010; expected 2379100000.0
quietly summarize value if role == "el_MN_2010"
assert r(N) == 1
scalar f3191 = r(mean)
display "el_MN_2010 = " %20.6f f3191
* f3192 = ng_over_el_MN_2010; expected 0.45286032533310916
scalar f3192 = f3190/f3191
display "ng_over_el_MN_2010 = " %20.6f f3192
* f3193 = ng_MO_2010; expected 1252200000.0
quietly summarize value if role == "ng_MO_2010"
assert r(N) == 1
scalar f3193 = r(mean)
display "ng_MO_2010 = " %20.6f f3193
* f3194 = el_MO_2010; expected 3385600000.0
quietly summarize value if role == "el_MO_2010"
assert r(N) == 1
scalar f3194 = r(mean)
display "el_MO_2010 = " %20.6f f3194
* f3195 = ng_over_el_MO_2010; expected 0.36986058601134214
scalar f3195 = f3193/f3194
display "ng_over_el_MO_2010 = " %20.6f f3195
* f3196 = ng_MS_2010; expected 276700000.0
quietly summarize value if role == "ng_MS_2010"
assert r(N) == 1
scalar f3196 = r(mean)
display "ng_MS_2010 = " %20.6f f3196
* f3197 = el_MS_2010; expected 1991600000.0
quietly summarize value if role == "el_MS_2010"
assert r(N) == 1
scalar f3197 = r(mean)
display "el_MS_2010 = " %20.6f f3197
* f3198 = ng_over_el_MS_2010; expected 0.1389335207873067
scalar f3198 = f3196/f3197
display "ng_over_el_MS_2010 = " %20.6f f3198
* f3199 = ng_MT_2010; expected 180400000.0
quietly summarize value if role == "ng_MT_2010"
assert r(N) == 1
scalar f3199 = r(mean)
display "ng_MT_2010 = " %20.6f f3199
* f3200 = el_MT_2010; expected 434400000.0
quietly summarize value if role == "el_MT_2010"
assert r(N) == 1
scalar f3200 = r(mean)
display "el_MT_2010 = " %20.6f f3200
* f3201 = ng_over_el_MT_2010; expected 0.4152854511970534
scalar f3201 = f3199/f3200
display "ng_over_el_MT_2010 = " %20.6f f3201
* f3202 = ng_NC_2010; expected 931500000.0
quietly summarize value if role == "ng_NC_2010"
assert r(N) == 1
scalar f3202 = r(mean)
display "ng_NC_2010 = " %20.6f f3202
* f3203 = el_NC_2010; expected 6288500000.0
quietly summarize value if role == "el_NC_2010"
assert r(N) == 1
scalar f3203 = r(mean)
display "el_NC_2010 = " %20.6f f3203
* f3204 = ng_over_el_NC_2010; expected 0.1481275343881689
scalar f3204 = f3202/f3203
display "ng_over_el_NC_2010 = " %20.6f f3204
* f3205 = ng_ND_2010; expected 85100000.0
quietly summarize value if role == "ng_ND_2010"
assert r(N) == 1
scalar f3205 = r(mean)
display "ng_ND_2010 = " %20.6f f3205
* f3206 = el_ND_2010; expected 357100000.0
quietly summarize value if role == "el_ND_2010"
assert r(N) == 1
scalar f3206 = r(mean)
display "el_ND_2010 = " %20.6f f3206
* f3207 = ng_over_el_ND_2010; expected 0.2383085970316438
scalar f3207 = f3205/f3206
display "ng_over_el_ND_2010 = " %20.6f f3207
* f3208 = ng_NE_2010; expected 359200000.0
quietly summarize value if role == "ng_NE_2010"
assert r(N) == 1
scalar f3208 = r(mean)
display "ng_NE_2010 = " %20.6f f3208
* f3209 = el_NE_2010; expected 903400000.0
quietly summarize value if role == "el_NE_2010"
assert r(N) == 1
scalar f3209 = r(mean)
display "el_NE_2010 = " %20.6f f3209
* f3210 = ng_over_el_NE_2010; expected 0.3976090325437237
scalar f3210 = f3208/f3209
display "ng_over_el_NE_2010 = " %20.6f f3210
* f3211 = ng_NH_2010; expected 97400000.0
quietly summarize value if role == "ng_NH_2010"
assert r(N) == 1
scalar f3211 = r(mean)
display "ng_NH_2010 = " %20.6f f3211
* f3212 = el_NH_2010; expected 732000000.0
quietly summarize value if role == "el_NH_2010"
assert r(N) == 1
scalar f3212 = r(mean)
display "el_NH_2010 = " %20.6f f3212
* f3213 = ng_over_el_NH_2010; expected 0.13306010928961748
scalar f3213 = f3211/f3212
display "ng_over_el_NH_2010 = " %20.6f f3213
* f3214 = ng_NJ_2010; expected 2813800000.0
quietly summarize value if role == "ng_NJ_2010"
assert r(N) == 1
scalar f3214 = r(mean)
display "ng_NJ_2010 = " %20.6f f3214
* f3215 = el_NJ_2010; expected 5022000000.0
quietly summarize value if role == "el_NJ_2010"
assert r(N) == 1
scalar f3215 = r(mean)
display "el_NJ_2010 = " %20.6f f3215
* f3216 = ng_over_el_NJ_2010; expected 0.5602947033054559
scalar f3216 = f3214/f3215
display "ng_over_el_NJ_2010 = " %20.6f f3216
* f3217 = ng_NM_2010; expected 339500000.0
quietly summarize value if role == "ng_NM_2010"
assert r(N) == 1
scalar f3217 = r(mean)
display "ng_NM_2010 = " %20.6f f3217
* f3218 = el_NM_2010; expected 710500000.0
quietly summarize value if role == "el_NM_2010"
assert r(N) == 1
scalar f3218 = r(mean)
display "el_NM_2010 = " %20.6f f3218
* f3219 = ng_over_el_NM_2010; expected 0.47783251231527096
scalar f3219 = f3217/f3218
display "ng_over_el_NM_2010 = " %20.6f f3219
* f3220 = ng_NV_2010; expected 482400000.0
quietly summarize value if role == "ng_NV_2010"
assert r(N) == 1
scalar f3220 = r(mean)
display "ng_NV_2010 = " %20.6f f3220
* f3221 = el_NV_2010; expected 1435700000.0
quietly summarize value if role == "el_NV_2010"
assert r(N) == 1
scalar f3221 = r(mean)
display "el_NV_2010 = " %20.6f f3221
* f3222 = ng_over_el_NV_2010; expected 0.33600334331684895
scalar f3222 = f3220/f3221
display "ng_over_el_NV_2010 = " %20.6f f3222
* f3223 = ng_NY_2010; expected 5482500000.0
quietly summarize value if role == "ng_NY_2010"
assert r(N) == 1
scalar f3223 = r(mean)
display "ng_NY_2010 = " %20.6f f3223
* f3224 = el_NY_2010; expected 9547900000.0
quietly summarize value if role == "el_NY_2010"
assert r(N) == 1
scalar f3224 = r(mean)
display "el_NY_2010 = " %20.6f f3224
* f3225 = ng_over_el_NY_2010; expected 0.5742100357146598
scalar f3225 = f3223/f3224
display "ng_over_el_NY_2010 = " %20.6f f3225
* f3226 = ng_OH_2010; expected 3157600000.0
quietly summarize value if role == "ng_OH_2010"
assert r(N) == 1
scalar f3226 = r(mean)
display "ng_OH_2010 = " %20.6f f3226
* f3227 = el_OH_2010; expected 6162000000.0
quietly summarize value if role == "el_OH_2010"
assert r(N) == 1
scalar f3227 = r(mean)
display "el_OH_2010 = " %20.6f f3227
* f3228 = ng_over_el_OH_2010; expected 0.5124310288867251
scalar f3228 = f3226/f3227
display "ng_over_el_OH_2010 = " %20.6f f3228
* f3229 = ng_OK_2010; expected 727600000.0
quietly summarize value if role == "ng_OK_2010"
assert r(N) == 1
scalar f3229 = r(mean)
display "ng_OK_2010 = " %20.6f f3229
* f3230 = el_OK_2010; expected 2164300000.0
quietly summarize value if role == "el_OK_2010"
assert r(N) == 1
scalar f3230 = r(mean)
display "el_OK_2010 = " %20.6f f3230
* f3231 = ng_over_el_OK_2010; expected 0.33618259945478907
scalar f3231 = f3229/f3230
display "ng_over_el_OK_2010 = " %20.6f f3231
* f3232 = ng_OR_2010; expected 509900000.0
quietly summarize value if role == "ng_OR_2010"
assert r(N) == 1
scalar f3232 = r(mean)
display "ng_OR_2010 = " %20.6f f3232
* f3233 = el_OR_2010; expected 1671700000.0
quietly summarize value if role == "el_OR_2010"
assert r(N) == 1
scalar f3233 = r(mean)
display "el_OR_2010 = " %20.6f f3233
* f3234 = ng_over_el_OR_2010; expected 0.3050188430938566
scalar f3234 = f3232/f3233
display "ng_over_el_OR_2010 = " %20.6f f3234
* f3235 = ng_PA_2010; expected 2885000000.0
quietly summarize value if role == "ng_PA_2010"
assert r(N) == 1
scalar f3235 = r(mean)
display "ng_PA_2010 = " %20.6f f3235
* f3236 = el_PA_2010; expected 7017200000.0
quietly summarize value if role == "el_PA_2010"
assert r(N) == 1
scalar f3236 = r(mean)
display "el_PA_2010 = " %20.6f f3236
* f3237 = ng_over_el_PA_2010; expected 0.41113264549962947
scalar f3237 = f3235/f3236
display "ng_over_el_PA_2010 = " %20.6f f3237
* f3238 = ng_RI_2010; expected 279200000.0
quietly summarize value if role == "ng_RI_2010"
assert r(N) == 1
scalar f3238 = r(mean)
display "ng_RI_2010 = " %20.6f f3238
* f3239 = el_RI_2010; expected 496500000.0
quietly summarize value if role == "el_RI_2010"
assert r(N) == 1
scalar f3239 = r(mean)
display "el_RI_2010 = " %20.6f f3239
* f3240 = ng_over_el_RI_2010; expected 0.5623363544813695
scalar f3240 = f3238/f3239
display "ng_over_el_RI_2010 = " %20.6f f3240
* f3241 = ng_SC_2010; expected 421900000.0
quietly summarize value if role == "ng_SC_2010"
assert r(N) == 1
scalar f3241 = r(mean)
display "ng_SC_2010 = " %20.6f f3241
* f3242 = el_SC_2010; expected 3449600000.0
quietly summarize value if role == "el_SC_2010"
assert r(N) == 1
scalar f3242 = r(mean)
display "el_SC_2010 = " %20.6f f3242
* f3243 = ng_over_el_SC_2010; expected 0.12230403525046382
scalar f3243 = f3241/f3242
display "ng_over_el_SC_2010 = " %20.6f f3243
* f3244 = ng_SD_2010; expected 112400000.0
quietly summarize value if role == "ng_SD_2010"
assert r(N) == 1
scalar f3244 = r(mean)
display "ng_SD_2010 = " %20.6f f3244
* f3245 = el_SD_2010; expected 415300000.0
quietly summarize value if role == "el_SD_2010"
assert r(N) == 1
scalar f3245 = r(mean)
display "el_SD_2010 = " %20.6f f3245
* f3246 = ng_over_el_SD_2010; expected 0.2706477245364797
scalar f3246 = f3244/f3245
display "ng_over_el_SD_2010 = " %20.6f f3246
* f3247 = ng_TN_2010; expected 777300000.0
quietly summarize value if role == "ng_TN_2010"
assert r(N) == 1
scalar f3247 = r(mean)
display "ng_TN_2010 = " %20.6f f3247
* f3248 = el_TN_2010; expected 4172400000.0
quietly summarize value if role == "el_TN_2010"
assert r(N) == 1
scalar f3248 = r(mean)
display "el_TN_2010 = " %20.6f f3248
* f3249 = ng_over_el_TN_2010; expected 0.1862956571757262
scalar f3249 = f3247/f3248
display "ng_over_el_TN_2010 = " %20.6f f3249
* f3250 = ng_TX_2010; expected 2450200000.0
quietly summarize value if role == "ng_TX_2010"
assert r(N) == 1
scalar f3250 = r(mean)
display "ng_TX_2010 = " %20.6f f3250
* f3251 = el_TX_2010; expected 15905900000.0
quietly summarize value if role == "el_TX_2010"
assert r(N) == 1
scalar f3251 = r(mean)
display "el_TX_2010 = " %20.6f f3251
* f3252 = ng_over_el_TX_2010; expected 0.15404346814703979
scalar f3252 = f3250/f3251
display "ng_over_el_TX_2010 = " %20.6f f3252
* f3253 = ng_UT_2010; expected 543200000.0
quietly summarize value if role == "ng_UT_2010"
assert r(N) == 1
scalar f3253 = r(mean)
display "ng_UT_2010 = " %20.6f f3253
* f3254 = el_UT_2010; expected 769100000.0
quietly summarize value if role == "el_UT_2010"
assert r(N) == 1
scalar f3254 = r(mean)
display "el_UT_2010 = " %20.6f f3254
* f3255 = ng_over_el_UT_2010; expected 0.706280067611494
scalar f3255 = f3253/f3254
display "ng_over_el_UT_2010 = " %20.6f f3255
* f3256 = ng_VA_2010; expected 1122200000.0
quietly summarize value if role == "ng_VA_2010"
assert r(N) == 1
scalar f3256 = r(mean)
display "ng_VA_2010 = " %20.6f f3256
* f3257 = el_VA_2010; expected 5061600000.0
quietly summarize value if role == "el_VA_2010"
assert r(N) == 1
scalar f3257 = r(mean)
display "el_VA_2010 = " %20.6f f3257
* f3258 = ng_over_el_VA_2010; expected 0.22170855065591907
scalar f3258 = f3256/f3257
display "ng_over_el_VA_2010 = " %20.6f f3258
* f3259 = ng_VT_2010; expected 49700000.0
quietly summarize value if role == "ng_VT_2010"
assert r(N) == 1
scalar f3259 = r(mean)
display "ng_VT_2010 = " %20.6f f3259
* f3260 = el_VT_2010; expected 331400000.0
quietly summarize value if role == "el_VT_2010"
assert r(N) == 1
scalar f3260 = r(mean)
display "el_VT_2010 = " %20.6f f3260
* f3261 = ng_over_el_VT_2010; expected 0.1499698249849125
scalar f3261 = f3259/f3260
display "ng_over_el_VT_2010 = " %20.6f f3261
* f3262 = ng_WA_2010; expected 924800000.0
quietly summarize value if role == "ng_WA_2010"
assert r(N) == 1
scalar f3262 = r(mean)
display "ng_WA_2010 = " %20.6f f3262
* f3263 = el_WA_2010; expected 2805600000.0
quietly summarize value if role == "el_WA_2010"
assert r(N) == 1
scalar f3263 = r(mean)
display "el_WA_2010 = " %20.6f f3263
* f3264 = ng_over_el_WA_2010; expected 0.3296264613629883
scalar f3264 = f3262/f3263
display "ng_over_el_WA_2010 = " %20.6f f3264
* f3265 = ng_WI_2010; expected 1278200000.0
quietly summarize value if role == "ng_WI_2010"
assert r(N) == 1
scalar f3265 = r(mean)
display "ng_WI_2010 = " %20.6f f3265
* f3266 = el_WI_2010; expected 2820600000.0
quietly summarize value if role == "el_WI_2010"
assert r(N) == 1
scalar f3266 = r(mean)
display "el_WI_2010 = " %20.6f f3266
* f3267 = ng_over_el_WI_2010; expected 0.45316599305112387
scalar f3267 = f3265/f3266
display "ng_over_el_WI_2010 = " %20.6f f3267
* f3268 = ng_WV_2010; expected 307800000.0
quietly summarize value if role == "ng_WV_2010"
assert r(N) == 1
scalar f3268 = r(mean)
display "ng_WV_2010 = " %20.6f f3268
* f3269 = el_WV_2010; expected 1094200000.0
quietly summarize value if role == "el_WV_2010"
assert r(N) == 1
scalar f3269 = r(mean)
display "el_WV_2010 = " %20.6f f3269
* f3270 = ng_over_el_WV_2010; expected 0.28130140742094684
scalar f3270 = f3268/f3269
display "ng_over_el_WV_2010 = " %20.6f f3270
* f3271 = ng_WY_2010; expected 110800000.0
quietly summarize value if role == "ng_WY_2010"
assert r(N) == 1
scalar f3271 = r(mean)
display "ng_WY_2010 = " %20.6f f3271
* f3272 = el_WY_2010; expected 239200000.0
quietly summarize value if role == "el_WY_2010"
assert r(N) == 1
scalar f3272 = r(mean)
display "el_WY_2010 = " %20.6f f3272
* f3273 = ng_over_el_WY_2010; expected 0.46321070234113715
scalar f3273 = f3271/f3272
display "ng_over_el_WY_2010 = " %20.6f f3273
* f3274 = ng_US_2010; expected 54395900000.0
quietly summarize value if role == "ng_US_2010"
assert r(N) == 1
scalar f3274 = r(mean)
display "ng_US_2010 = " %20.6f f3274
* f3275 = el_US_2010; expected 166778000000.0
quietly summarize value if role == "el_US_2010"
assert r(N) == 1
scalar f3275 = r(mean)
display "el_US_2010 = " %20.6f f3275
* f3276 = ng_over_el_US_2010; expected 0.32615752677211624
scalar f3276 = f3274/f3275
display "ng_over_el_US_2010 = " %20.6f f3276
* f3277 = ng_AK_2011; expected 177700000.0
quietly summarize value if role == "ng_AK_2011"
assert r(N) == 1
scalar f3277 = r(mean)
display "ng_AK_2011 = " %20.6f f3277
* f3278 = el_AK_2011; expected 376000000.0
quietly summarize value if role == "el_AK_2011"
assert r(N) == 1
scalar f3278 = r(mean)
display "el_AK_2011 = " %20.6f f3278
* f3279 = ng_over_el_AK_2011; expected 0.4726063829787234
scalar f3279 = f3277/f3278
display "ng_over_el_AK_2011 = " %20.6f f3279
* f3280 = ng_AL_2011; expected 551700000.0
quietly summarize value if role == "ng_AL_2011"
assert r(N) == 1
scalar f3280 = r(mean)
display "ng_AL_2011 = " %20.6f f3280
* f3281 = el_AL_2011; expected 3661500000.0
quietly summarize value if role == "el_AL_2011"
assert r(N) == 1
scalar f3281 = r(mean)
display "el_AL_2011 = " %20.6f f3281
* f3282 = ng_over_el_AL_2011; expected 0.15067595247849241
scalar f3282 = f3280/f3281
display "ng_over_el_AL_2011 = " %20.6f f3282
* f3283 = ng_AR_2011; expected 386600000.0
quietly summarize value if role == "ng_AR_2011"
assert r(N) == 1
scalar f3283 = r(mean)
display "ng_AR_2011 = " %20.6f f3283
* f3284 = el_AR_2011; expected 1693800000.0
quietly summarize value if role == "el_AR_2011"
assert r(N) == 1
scalar f3284 = r(mean)
display "el_AR_2011 = " %20.6f f3284
* f3285 = ng_over_el_AR_2011; expected 0.22824418467351518
scalar f3285 = f3283/f3284
display "ng_over_el_AR_2011 = " %20.6f f3285
* f3286 = ng_AZ_2011; expected 580400000.0
quietly summarize value if role == "ng_AZ_2011"
assert r(N) == 1
scalar f3286 = r(mean)
display "ng_AZ_2011 = " %20.6f f3286
* f3287 = el_AZ_2011; expected 3666200000.0
quietly summarize value if role == "el_AZ_2011"
assert r(N) == 1
scalar f3287 = r(mean)
display "el_AZ_2011 = " %20.6f f3287
* f3288 = ng_over_el_AZ_2011; expected 0.15831105777098903
scalar f3288 = f3286/f3287
display "ng_over_el_AZ_2011 = " %20.6f f3288
* f3289 = ng_CA_2011; expected 5089800000.0
quietly summarize value if role == "ng_CA_2011"
assert r(N) == 1
scalar f3289 = r(mean)
display "ng_CA_2011 = " %20.6f f3289
* f3290 = el_CA_2011; expected 13060900000.0
quietly summarize value if role == "el_CA_2011"
assert r(N) == 1
scalar f3290 = r(mean)
display "el_CA_2011 = " %20.6f f3290
* f3291 = ng_over_el_CA_2011; expected 0.38969749404711773
scalar f3291 = f3289/f3290
display "ng_over_el_CA_2011 = " %20.6f f3291
* f3292 = ng_CO_2011; expected 1073500000.0
quietly summarize value if role == "ng_CO_2011"
assert r(N) == 1
scalar f3292 = r(mean)
display "ng_CO_2011 = " %20.6f f3292
* f3293 = el_CO_2011; expected 2059200000.0
quietly summarize value if role == "el_CO_2011"
assert r(N) == 1
scalar f3293 = r(mean)
display "el_CO_2011 = " %20.6f f3293
* f3294 = ng_over_el_CO_2011; expected 0.5213189588189588
scalar f3294 = f3292/f3293
display "ng_over_el_CO_2011 = " %20.6f f3294
* f3295 = ng_CT_2011; expected 618500000.0
quietly summarize value if role == "ng_CT_2011"
assert r(N) == 1
scalar f3295 = r(mean)
display "ng_CT_2011 = " %20.6f f3295
* f3296 = el_CT_2011; expected 2339000000.0
quietly summarize value if role == "el_CT_2011"
assert r(N) == 1
scalar f3296 = r(mean)
display "el_CT_2011 = " %20.6f f3296
* f3297 = ng_over_el_CT_2011; expected 0.26442924326635314
scalar f3297 = f3295/f3296
display "ng_over_el_CT_2011 = " %20.6f f3297
* f3298 = ng_DC_2011; expected 161800000.0
quietly summarize value if role == "ng_DC_2011"
assert r(N) == 1
scalar f3298 = r(mean)
display "ng_DC_2011 = " %20.6f f3298
* f3299 = el_DC_2011; expected 276200000.0
quietly summarize value if role == "el_DC_2011"
assert r(N) == 1
scalar f3299 = r(mean)
display "el_DC_2011 = " %20.6f f3299
* f3300 = ng_over_el_DC_2011; expected 0.5858073859522085
scalar f3300 = f3298/f3299
display "ng_over_el_DC_2011 = " %20.6f f3300
* f3301 = ng_DE_2011; expected 154300000.0
quietly summarize value if role == "ng_DE_2011"
assert r(N) == 1
scalar f3301 = r(mean)
display "ng_DE_2011 = " %20.6f f3301
* f3302 = el_DE_2011; expected 634600000.0
quietly summarize value if role == "el_DE_2011"
assert r(N) == 1
scalar f3302 = r(mean)
display "el_DE_2011 = " %20.6f f3302
* f3303 = ng_over_el_DE_2011; expected 0.24314528837062716
scalar f3303 = f3301/f3302
display "ng_over_el_DE_2011 = " %20.6f f3303
* f3304 = ng_FL_2011; expected 297800000.0
quietly summarize value if role == "ng_FL_2011"
assert r(N) == 1
scalar f3304 = r(mean)
display "ng_FL_2011 = " %20.6f f3304
* f3305 = el_FL_2011; expected 13389000000.0
quietly summarize value if role == "el_FL_2011"
assert r(N) == 1
scalar f3305 = r(mean)
display "el_FL_2011 = " %20.6f f3305
* f3306 = ng_over_el_FL_2011; expected 0.022242139069385318
scalar f3306 = f3304/f3305
display "ng_over_el_FL_2011 = " %20.6f f3306
* f3307 = ng_GA_2011; expected 1781600000.0
quietly summarize value if role == "ng_GA_2011"
assert r(N) == 1
scalar f3307 = r(mean)
display "ng_GA_2011 = " %20.6f f3307
* f3308 = el_GA_2011; expected 6383600000.0
quietly summarize value if role == "el_GA_2011"
assert r(N) == 1
scalar f3308 = r(mean)
display "el_GA_2011 = " %20.6f f3308
* f3309 = ng_over_el_GA_2011; expected 0.27909016855692714
scalar f3309 = f3307/f3308
display "ng_over_el_GA_2011 = " %20.6f f3309
* f3310 = ng_HI_2011; expected 26900000.0
quietly summarize value if role == "ng_HI_2011"
assert r(N) == 1
scalar f3310 = r(mean)
display "ng_HI_2011 = " %20.6f f3310
* f3311 = el_HI_2011; expected 1015700000.0
quietly summarize value if role == "el_HI_2011"
assert r(N) == 1
scalar f3311 = r(mean)
display "el_HI_2011 = " %20.6f f3311
* f3312 = ng_over_el_HI_2011; expected 0.026484198089987202
scalar f3312 = f3310/f3311
display "ng_over_el_HI_2011 = " %20.6f f3312
* f3313 = ng_IA_2011; expected 640100000.0
quietly summarize value if role == "ng_IA_2011"
assert r(N) == 1
scalar f3313 = r(mean)
display "ng_IA_2011 = " %20.6f f3313
* f3314 = el_IA_2011; expected 1499100000.0
quietly summarize value if role == "el_IA_2011"
assert r(N) == 1
scalar f3314 = r(mean)
display "el_IA_2011 = " %20.6f f3314
* f3315 = ng_over_el_IA_2011; expected 0.42698952704956306
scalar f3315 = f3313/f3314
display "ng_over_el_IA_2011 = " %20.6f f3315
* f3316 = ng_ID_2011; expected 234700000.0
quietly summarize value if role == "ng_ID_2011"
assert r(N) == 1
scalar f3316 = r(mean)
display "ng_ID_2011 = " %20.6f f3316
* f3317 = el_ID_2011; expected 660600000.0
quietly summarize value if role == "el_ID_2011"
assert r(N) == 1
scalar f3317 = r(mean)
display "el_ID_2011 = " %20.6f f3317
* f3318 = ng_over_el_ID_2011; expected 0.35528307599152287
scalar f3318 = f3316/f3317
display "ng_over_el_ID_2011 = " %20.6f f3318
* f3319 = ng_IL_2011; expected 3671300000.0
quietly summarize value if role == "ng_IL_2011"
assert r(N) == 1
scalar f3319 = r(mean)
display "ng_IL_2011 = " %20.6f f3319
* f3320 = el_IL_2011; expected 5545100000.0
quietly summarize value if role == "el_IL_2011"
assert r(N) == 1
scalar f3320 = r(mean)
display "el_IL_2011 = " %20.6f f3320
* f3321 = ng_over_el_IL_2011; expected 0.6620800346251645
scalar f3321 = f3319/f3320
display "ng_over_el_IL_2011 = " %20.6f f3321
* f3322 = ng_IN_2011; expected 1249600000.0
quietly summarize value if role == "ng_IN_2011"
assert r(N) == 1
scalar f3322 = r(mean)
display "ng_IN_2011 = " %20.6f f3322
* f3323 = el_IN_2011; expected 3410400000.0
quietly summarize value if role == "el_IN_2011"
assert r(N) == 1
scalar f3323 = r(mean)
display "el_IN_2011 = " %20.6f f3323
* f3324 = ng_over_el_IN_2011; expected 0.36640863241848465
scalar f3324 = f3322/f3323
display "ng_over_el_IN_2011 = " %20.6f f3324
* f3325 = ng_KS_2011; expected 650300000.0
quietly summarize value if role == "ng_KS_2011"
assert r(N) == 1
scalar f3325 = r(mean)
display "ng_KS_2011 = " %20.6f f3325
* f3326 = el_KS_2011; expected 1527000000.0
quietly summarize value if role == "el_KS_2011"
assert r(N) == 1
scalar f3326 = r(mean)
display "el_KS_2011 = " %20.6f f3326
* f3327 = ng_over_el_KS_2011; expected 0.4258677144728225
scalar f3327 = f3325/f3326
display "ng_over_el_KS_2011 = " %20.6f f3327
* f3328 = ng_KY_2011; expected 529300000.0
quietly summarize value if role == "ng_KY_2011"
assert r(N) == 1
scalar f3328 = r(mean)
display "ng_KY_2011 = " %20.6f f3328
* f3329 = el_KY_2011; expected 2503000000.0
quietly summarize value if role == "el_KY_2011"
assert r(N) == 1
scalar f3329 = r(mean)
display "el_KY_2011 = " %20.6f f3329
* f3330 = ng_over_el_KY_2011; expected 0.21146624051138635
scalar f3330 = f3328/f3329
display "ng_over_el_KY_2011 = " %20.6f f3330
* f3331 = ng_LA_2011; expected 448100000.0
quietly summarize value if role == "ng_LA_2011"
assert r(N) == 1
scalar f3331 = r(mean)
display "ng_LA_2011 = " %20.6f f3331
* f3332 = el_LA_2011; expected 2869900000.0
quietly summarize value if role == "el_LA_2011"
assert r(N) == 1
scalar f3332 = r(mean)
display "el_LA_2011 = " %20.6f f3332
* f3333 = ng_over_el_LA_2011; expected 0.15613784452419946
scalar f3333 = f3331/f3332
display "ng_over_el_LA_2011 = " %20.6f f3333
* f3334 = ng_MA_2011; expected 1784500000.0
quietly summarize value if role == "ng_MA_2011"
assert r(N) == 1
scalar f3334 = r(mean)
display "ng_MA_2011 = " %20.6f f3334
* f3335 = el_MA_2011; expected 3003300000.0
quietly summarize value if role == "el_MA_2011"
assert r(N) == 1
scalar f3335 = r(mean)
display "el_MA_2011 = " %20.6f f3335
* f3336 = ng_over_el_MA_2011; expected 0.5941797356241467
scalar f3336 = f3334/f3335
display "ng_over_el_MA_2011 = " %20.6f f3336
* f3337 = ng_MD_2011; expected 941800000.0
quietly summarize value if role == "ng_MD_2011"
assert r(N) == 1
scalar f3337 = r(mean)
display "ng_MD_2011 = " %20.6f f3337
* f3338 = el_MD_2011; expected 3634400000.0
quietly summarize value if role == "el_MD_2011"
assert r(N) == 1
scalar f3338 = r(mean)
display "el_MD_2011 = " %20.6f f3338
* f3339 = ng_over_el_MD_2011; expected 0.25913493286374645
scalar f3339 = f3337/f3338
display "ng_over_el_MD_2011 = " %20.6f f3339
* f3340 = ng_ME_2011; expected 20000000.0
quietly summarize value if role == "ng_ME_2011"
assert r(N) == 1
scalar f3340 = r(mean)
display "ng_ME_2011 = " %20.6f f3340
* f3341 = el_ME_2011; expected 674100000.0
quietly summarize value if role == "el_ME_2011"
assert r(N) == 1
scalar f3341 = r(mean)
display "el_ME_2011 = " %20.6f f3341
* f3342 = ng_over_el_ME_2011; expected 0.02966918854769322
scalar f3342 = f3340/f3341
display "ng_over_el_ME_2011 = " %20.6f f3342
* f3343 = ng_MI_2011; expected 3329500000.0
quietly summarize value if role == "ng_MI_2011"
assert r(N) == 1
scalar f3343 = r(mean)
display "ng_MI_2011 = " %20.6f f3343
* f3344 = el_MI_2011; expected 4621200000.0
quietly summarize value if role == "el_MI_2011"
assert r(N) == 1
scalar f3344 = r(mean)
display "el_MI_2011 = " %20.6f f3344
* f3345 = ng_over_el_MI_2011; expected 0.720483857006838
scalar f3345 = f3343/f3344
display "ng_over_el_MI_2011 = " %20.6f f3345
* f3346 = ng_MN_2011; expected 1107700000.0
quietly summarize value if role == "ng_MN_2011"
assert r(N) == 1
scalar f3346 = r(mean)
display "ng_MN_2011 = " %20.6f f3346
* f3347 = el_MN_2011; expected 2469500000.0
quietly summarize value if role == "el_MN_2011"
assert r(N) == 1
scalar f3347 = r(mean)
display "el_MN_2011 = " %20.6f f3347
* f3348 = ng_over_el_MN_2011; expected 0.4485523385300668
scalar f3348 = f3346/f3347
display "ng_over_el_MN_2011 = " %20.6f f3348
* f3349 = ng_MO_2011; expected 1232600000.0
quietly summarize value if role == "ng_MO_2011"
assert r(N) == 1
scalar f3349 = r(mean)
display "ng_MO_2011 = " %20.6f f3349
* f3350 = el_MO_2011; expected 3502900000.0
quietly summarize value if role == "el_MO_2011"
assert r(N) == 1
scalar f3350 = r(mean)
display "el_MO_2011 = " %20.6f f3350
* f3351 = ng_over_el_MO_2011; expected 0.35187987096405837
scalar f3351 = f3349/f3350
display "ng_over_el_MO_2011 = " %20.6f f3351
* f3352 = ng_MS_2011; expected 230100000.0
quietly summarize value if role == "ng_MS_2011"
assert r(N) == 1
scalar f3352 = r(mean)
display "ng_MS_2011 = " %20.6f f3352
* f3353 = el_MS_2011; expected 1966100000.0
quietly summarize value if role == "el_MS_2011"
assert r(N) == 1
scalar f3353 = r(mean)
display "el_MS_2011 = " %20.6f f3353
* f3354 = ng_over_el_MS_2011; expected 0.11703372158079446
scalar f3354 = f3352/f3353
display "ng_over_el_MS_2011 = " %20.6f f3354
* f3355 = ng_MT_2011; expected 191000000.0
quietly summarize value if role == "ng_MT_2011"
assert r(N) == 1
scalar f3355 = r(mean)
display "ng_MT_2011 = " %20.6f f3355
* f3356 = el_MT_2011; expected 479200000.0
quietly summarize value if role == "el_MT_2011"
assert r(N) == 1
scalar f3356 = r(mean)
display "el_MT_2011 = " %20.6f f3356
* f3357 = ng_over_el_MT_2011; expected 0.39858096828046746
scalar f3357 = f3355/f3356
display "ng_over_el_MT_2011 = " %20.6f f3357
* f3358 = ng_NC_2011; expected 773600000.0
quietly summarize value if role == "ng_NC_2011"
assert r(N) == 1
scalar f3358 = r(mean)
display "ng_NC_2011 = " %20.6f f3358
* f3359 = el_NC_2011; expected 5954600000.0
quietly summarize value if role == "el_NC_2011"
assert r(N) == 1
scalar f3359 = r(mean)
display "el_NC_2011 = " %20.6f f3359
* f3360 = ng_over_el_NC_2011; expected 0.12991636717831592
scalar f3360 = f3358/f3359
display "ng_over_el_NC_2011 = " %20.6f f3360
* f3361 = ng_ND_2011; expected 88600000.0
quietly summarize value if role == "ng_ND_2011"
assert r(N) == 1
scalar f3361 = r(mean)
display "ng_ND_2011 = " %20.6f f3361
* f3362 = el_ND_2011; expected 390800000.0
quietly summarize value if role == "el_ND_2011"
assert r(N) == 1
scalar f3362 = r(mean)
display "el_ND_2011 = " %20.6f f3362
* f3363 = ng_over_el_ND_2011; expected 0.22671443193449334
scalar f3363 = f3361/f3362
display "ng_over_el_ND_2011 = " %20.6f f3363
* f3364 = ng_NE_2011; expected 351100000.0
quietly summarize value if role == "ng_NE_2011"
assert r(N) == 1
scalar f3364 = r(mean)
display "ng_NE_2011 = " %20.6f f3364
* f3365 = el_NE_2011; expected 927300000.0
quietly summarize value if role == "el_NE_2011"
assert r(N) == 1
scalar f3365 = r(mean)
display "el_NE_2011 = " %20.6f f3365
* f3366 = ng_over_el_NE_2011; expected 0.378626118839642
scalar f3366 = f3364/f3365
display "ng_over_el_NE_2011 = " %20.6f f3366
* f3367 = ng_NH_2011; expected 102000000.0
quietly summarize value if role == "ng_NH_2011"
assert r(N) == 1
scalar f3367 = r(mean)
display "ng_NH_2011 = " %20.6f f3367
* f3368 = el_NH_2011; expected 735800000.0
quietly summarize value if role == "el_NH_2011"
assert r(N) == 1
scalar f3368 = r(mean)
display "el_NH_2011 = " %20.6f f3368
* f3369 = ng_over_el_NH_2011; expected 0.1386246262571351
scalar f3369 = f3367/f3368
display "ng_over_el_NH_2011 = " %20.6f f3369
* f3370 = ng_NJ_2011; expected 2516600000.0
quietly summarize value if role == "ng_NJ_2011"
assert r(N) == 1
scalar f3370 = r(mean)
display "ng_NJ_2011 = " %20.6f f3370
* f3371 = el_NJ_2011; expected 4772500000.0
quietly summarize value if role == "el_NJ_2011"
assert r(N) == 1
scalar f3371 = r(mean)
display "el_NJ_2011 = " %20.6f f3371
* f3372 = ng_over_el_NJ_2011; expected 0.5273127291775799
scalar f3372 = f3370/f3371
display "ng_over_el_NJ_2011 = " %20.6f f3372
* f3373 = ng_NM_2011; expected 313500000.0
quietly summarize value if role == "ng_NM_2011"
assert r(N) == 1
scalar f3373 = r(mean)
display "ng_NM_2011 = " %20.6f f3373
* f3374 = el_NM_2011; expected 755900000.0
quietly summarize value if role == "el_NM_2011"
assert r(N) == 1
scalar f3374 = r(mean)
display "el_NM_2011 = " %20.6f f3374
* f3375 = ng_over_el_NM_2011; expected 0.41473739912686863
scalar f3375 = f3373/f3374
display "ng_over_el_NM_2011 = " %20.6f f3375
* f3376 = ng_NV_2011; expected 432700000.0
quietly summarize value if role == "ng_NV_2011"
assert r(N) == 1
scalar f3376 = r(mean)
display "ng_NV_2011 = " %20.6f f3376
* f3377 = el_NV_2011; expected 1334100000.0
quietly summarize value if role == "el_NV_2011"
assert r(N) == 1
scalar f3377 = r(mean)
display "el_NV_2011 = " %20.6f f3377
* f3378 = ng_over_el_NV_2011; expected 0.3243385053594183
scalar f3378 = f3376/f3377
display "ng_over_el_NV_2011 = " %20.6f f3378
* f3379 = ng_NY_2011; expected 5399300000.0
quietly summarize value if role == "ng_NY_2011"
assert r(N) == 1
scalar f3379 = r(mean)
display "ng_NY_2011 = " %20.6f f3379
* f3380 = el_NY_2011; expected 9357000000.0
quietly summarize value if role == "el_NY_2011"
assert r(N) == 1
scalar f3380 = r(mean)
display "el_NY_2011 = " %20.6f f3380
* f3381 = ng_over_el_NY_2011; expected 0.5770332371486587
scalar f3381 = f3379/f3380
display "ng_over_el_NY_2011 = " %20.6f f3381
* f3382 = ng_OH_2011; expected 3084500000.0
quietly summarize value if role == "ng_OH_2011"
assert r(N) == 1
scalar f3382 = r(mean)
display "ng_OH_2011 = " %20.6f f3382
* f3383 = el_OH_2011; expected 6133400000.0
quietly summarize value if role == "el_OH_2011"
assert r(N) == 1
scalar f3383 = r(mean)
display "el_OH_2011 = " %20.6f f3383
* f3384 = ng_over_el_OH_2011; expected 0.5029021423680178
scalar f3384 = f3382/f3383
display "ng_over_el_OH_2011 = " %20.6f f3384
* f3385 = ng_OK_2011; expected 633500000.0
quietly summarize value if role == "ng_OK_2011"
assert r(N) == 1
scalar f3385 = r(mean)
display "ng_OK_2011 = " %20.6f f3385
* f3386 = el_OK_2011; expected 2313000000.0
quietly summarize value if role == "el_OK_2011"
assert r(N) == 1
scalar f3386 = r(mean)
display "el_OK_2011 = " %20.6f f3386
* f3387 = ng_over_el_OK_2011; expected 0.2738867271941202
scalar f3387 = f3385/f3386
display "ng_over_el_OK_2011 = " %20.6f f3387
* f3388 = ng_OR_2011; expected 548100000.0
quietly summarize value if role == "ng_OR_2011"
assert r(N) == 1
scalar f3388 = r(mean)
display "ng_OR_2011 = " %20.6f f3388
* f3389 = el_OR_2011; expected 1852600000.0
quietly summarize value if role == "el_OR_2011"
assert r(N) == 1
scalar f3389 = r(mean)
display "el_OR_2011 = " %20.6f f3389
* f3390 = ng_over_el_OR_2011; expected 0.29585447479218396
scalar f3390 = f3388/f3389
display "ng_over_el_OR_2011 = " %20.6f f3390
* f3391 = ng_PA_2011; expected 2734300000.0
quietly summarize value if role == "ng_PA_2011"
assert r(N) == 1
scalar f3391 = r(mean)
display "ng_PA_2011 = " %20.6f f3391
* f3392 = el_PA_2011; expected 7265400000.0
quietly summarize value if role == "el_PA_2011"
assert r(N) == 1
scalar f3392 = r(mean)
display "el_PA_2011 = " %20.6f f3392
* f3393 = ng_over_el_PA_2011; expected 0.3763454180086437
scalar f3393 = f3391/f3392
display "ng_over_el_PA_2011 = " %20.6f f3393
* f3394 = ng_RI_2011; expected 258500000.0
quietly summarize value if role == "ng_RI_2011"
assert r(N) == 1
scalar f3394 = r(mean)
display "ng_RI_2011 = " %20.6f f3394
* f3395 = el_RI_2011; expected 448500000.0
quietly summarize value if role == "el_RI_2011"
assert r(N) == 1
scalar f3395 = r(mean)
display "el_RI_2011 = " %20.6f f3395
* f3396 = ng_over_el_RI_2011; expected 0.5763656633221851
scalar f3396 = f3394/f3395
display "ng_over_el_RI_2011 = " %20.6f f3396
* f3397 = ng_SC_2011; expected 347200000.0
quietly summarize value if role == "ng_SC_2011"
assert r(N) == 1
scalar f3397 = r(mean)
display "ng_SC_2011 = " %20.6f f3397
* f3398 = el_SC_2011; expected 3404900000.0
quietly summarize value if role == "el_SC_2011"
assert r(N) == 1
scalar f3398 = r(mean)
display "el_SC_2011 = " %20.6f f3398
* f3399 = ng_over_el_SC_2011; expected 0.10197068930071368
scalar f3399 = f3397/f3398
display "ng_over_el_SC_2011 = " %20.6f f3399
* f3400 = ng_SD_2011; expected 111300000.0
quietly summarize value if role == "ng_SD_2011"
assert r(N) == 1
scalar f3400 = r(mean)
display "ng_SD_2011 = " %20.6f f3400
* f3401 = el_SD_2011; expected 434700000.0
quietly summarize value if role == "el_SD_2011"
assert r(N) == 1
scalar f3401 = r(mean)
display "el_SD_2011 = " %20.6f f3401
* f3402 = ng_over_el_SD_2011; expected 0.2560386473429952
scalar f3402 = f3400/f3401
display "ng_over_el_SD_2011 = " %20.6f f3402
* f3403 = ng_TN_2011; expected 686000000.0
quietly summarize value if role == "ng_TN_2011"
assert r(N) == 1
scalar f3403 = r(mean)
display "ng_TN_2011 = " %20.6f f3403
* f3404 = el_TN_2011; expected 4298000000.0
quietly summarize value if role == "el_TN_2011"
assert r(N) == 1
scalar f3404 = r(mean)
display "el_TN_2011 = " %20.6f f3404
* f3405 = ng_over_el_TN_2011; expected 0.15960912052117263
scalar f3405 = f3403/f3404
display "ng_over_el_TN_2011 = " %20.6f f3405
* f3406 = ng_TX_2011; expected 2041600000.0
quietly summarize value if role == "ng_TX_2011"
assert r(N) == 1
scalar f3406 = r(mean)
display "ng_TX_2011 = " %20.6f f3406
* f3407 = el_TX_2011; expected 16142000000.0
quietly summarize value if role == "el_TX_2011"
assert r(N) == 1
scalar f3407 = r(mean)
display "el_TX_2011 = " %20.6f f3407
* f3408 = ng_over_el_TX_2011; expected 0.12647751208028746
scalar f3408 = f3406/f3407
display "ng_over_el_TX_2011 = " %20.6f f3408
* f3409 = ng_UT_2011; expected 591400000.0
quietly summarize value if role == "ng_UT_2011"
assert r(N) == 1
scalar f3409 = r(mean)
display "ng_UT_2011 = " %20.6f f3409
* f3410 = el_UT_2011; expected 802000000.0
quietly summarize value if role == "el_UT_2011"
assert r(N) == 1
scalar f3410 = r(mean)
display "el_UT_2011 = " %20.6f f3410
* f3411 = ng_over_el_UT_2011; expected 0.7374064837905236
scalar f3411 = f3409/f3410
display "ng_over_el_UT_2011 = " %20.6f f3411
* f3412 = ng_VA_2011; expected 1008700000.0
quietly summarize value if role == "ng_VA_2011"
assert r(N) == 1
scalar f3412 = r(mean)
display "ng_VA_2011 = " %20.6f f3412
* f3413 = el_VA_2011; expected 4871300000.0
quietly summarize value if role == "el_VA_2011"
assert r(N) == 1
scalar f3413 = r(mean)
display "el_VA_2011 = " %20.6f f3413
* f3414 = ng_over_el_VA_2011; expected 0.20706998131915505
scalar f3414 = f3412/f3413
display "ng_over_el_VA_2011 = " %20.6f f3414
* f3415 = ng_VT_2011; expected 52000000.0
quietly summarize value if role == "ng_VT_2011"
assert r(N) == 1
scalar f3415 = r(mean)
display "ng_VT_2011 = " %20.6f f3415
* f3416 = el_VT_2011; expected 345500000.0
quietly summarize value if role == "el_VT_2011"
assert r(N) == 1
scalar f3416 = r(mean)
display "el_VT_2011 = " %20.6f f3416
* f3417 = ng_over_el_VT_2011; expected 0.15050651230101303
scalar f3417 = f3415/f3416
display "ng_over_el_VT_2011 = " %20.6f f3417
* f3418 = ng_WA_2011; expected 1050300000.0
quietly summarize value if role == "ng_WA_2011"
assert r(N) == 1
scalar f3418 = r(mean)
display "ng_WA_2011 = " %20.6f f3418
* f3419 = el_WA_2011; expected 3010500000.0
quietly summarize value if role == "el_WA_2011"
assert r(N) == 1
scalar f3419 = r(mean)
display "el_WA_2011 = " %20.6f f3419
* f3420 = ng_over_el_WA_2011; expected 0.3488789237668161
scalar f3420 = f3418/f3419
display "ng_over_el_WA_2011 = " %20.6f f3420
* f3421 = ng_WI_2011; expected 1264700000.0
quietly summarize value if role == "ng_WI_2011"
assert r(N) == 1
scalar f3421 = r(mean)
display "ng_WI_2011 = " %20.6f f3421
* f3422 = el_WI_2011; expected 2884500000.0
quietly summarize value if role == "el_WI_2011"
assert r(N) == 1
scalar f3422 = r(mean)
display "el_WI_2011 = " %20.6f f3422
* f3423 = ng_over_el_WI_2011; expected 0.43844687120818165
scalar f3423 = f3421/f3422
display "ng_over_el_WI_2011 = " %20.6f f3423
* f3424 = ng_WV_2011; expected 273500000.0
quietly summarize value if role == "ng_WV_2011"
assert r(N) == 1
scalar f3424 = r(mean)
display "ng_WV_2011 = " %20.6f f3424
* f3425 = el_WV_2011; expected 1103000000.0
quietly summarize value if role == "el_WV_2011"
assert r(N) == 1
scalar f3425 = r(mean)
display "el_WV_2011 = " %20.6f f3425
* f3426 = ng_over_el_WV_2011; expected 0.24796010879419764
scalar f3426 = f3424/f3425
display "ng_over_el_WV_2011 = " %20.6f f3426
* f3427 = ng_WY_2011; expected 115800000.0
quietly summarize value if role == "ng_WY_2011"
assert r(N) == 1
scalar f3427 = r(mean)
display "ng_WY_2011 = " %20.6f f3427
* f3428 = el_WY_2011; expected 255300000.0
quietly summarize value if role == "el_WY_2011"
assert r(N) == 1
scalar f3428 = r(mean)
display "el_WY_2011 = " %20.6f f3428
* f3429 = ng_over_el_WY_2011; expected 0.4535840188014101
scalar f3429 = f3427/f3428
display "ng_over_el_WY_2011 = " %20.6f f3429
* f3430 = ng_US_2011; expected 51940100000.0
quietly summarize value if role == "ng_US_2011"
assert r(N) == 1
scalar f3430 = r(mean)
display "ng_US_2011 = " %20.6f f3430
* f3431 = el_US_2011; expected 166713900000.0
quietly summarize value if role == "el_US_2011"
assert r(N) == 1
scalar f3431 = r(mean)
display "el_US_2011 = " %20.6f f3431
* f3432 = ng_over_el_US_2011; expected 0.31155230607645795
scalar f3432 = f3430/f3431
display "ng_over_el_US_2011 = " %20.6f f3432
* f3433 = ng_AK_2012; expected 181100000.0
quietly summarize value if role == "ng_AK_2012"
assert r(N) == 1
scalar f3433 = r(mean)
display "ng_AK_2012 = " %20.6f f3433
* f3434 = el_AK_2012; expected 386300000.0
quietly summarize value if role == "el_AK_2012"
assert r(N) == 1
scalar f3434 = r(mean)
display "el_AK_2012 = " %20.6f f3434
* f3435 = ng_over_el_AK_2012; expected 0.4688066269738545
scalar f3435 = f3433/f3434
display "ng_over_el_AK_2012 = " %20.6f f3435
* f3436 = ng_AL_2012; expected 446800000.0
quietly summarize value if role == "ng_AL_2012"
assert r(N) == 1
scalar f3436 = r(mean)
display "ng_AL_2012 = " %20.6f f3436
* f3437 = el_AL_2012; expected 3491400000.0
quietly summarize value if role == "el_AL_2012"
assert r(N) == 1
scalar f3437 = r(mean)
display "el_AL_2012 = " %20.6f f3437
* f3438 = ng_over_el_AL_2012; expected 0.1279715873288652
scalar f3438 = f3436/f3437
display "ng_over_el_AL_2012 = " %20.6f f3438
* f3439 = ng_AR_2012; expected 309600000.0
quietly summarize value if role == "ng_AR_2012"
assert r(N) == 1
scalar f3439 = r(mean)
display "ng_AR_2012 = " %20.6f f3439
* f3440 = el_AR_2012; expected 1664700000.0
quietly summarize value if role == "el_AR_2012"
assert r(N) == 1
scalar f3440 = r(mean)
display "el_AR_2012 = " %20.6f f3440
* f3441 = ng_over_el_AR_2012; expected 0.1859794557577942
scalar f3441 = f3439/f3440
display "ng_over_el_AR_2012 = " %20.6f f3441
* f3442 = ng_AZ_2012; expected 550800000.0
quietly summarize value if role == "ng_AZ_2012"
assert r(N) == 1
scalar f3442 = r(mean)
display "ng_AZ_2012 = " %20.6f f3442
* f3443 = el_AZ_2012; expected 3718400000.0
quietly summarize value if role == "el_AZ_2012"
assert r(N) == 1
scalar f3443 = r(mean)
display "el_AZ_2012 = " %20.6f f3443
* f3444 = ng_over_el_AZ_2012; expected 0.14812822719449226
scalar f3444 = f3442/f3443
display "ng_over_el_AZ_2012 = " %20.6f f3444
* f3445 = ng_CA_2012; expected 4368300000.0
quietly summarize value if role == "ng_CA_2012"
assert r(N) == 1
scalar f3445 = r(mean)
display "ng_CA_2012 = " %20.6f f3445
* f3446 = el_CA_2012; expected 13821600000.0
quietly summarize value if role == "el_CA_2012"
assert r(N) == 1
scalar f3446 = r(mean)
display "el_CA_2012 = " %20.6f f3446
* f3447 = ng_over_el_CA_2012; expected 0.31604879319326273
scalar f3447 = f3445/f3446
display "ng_over_el_CA_2012 = " %20.6f f3447
* f3448 = ng_CO_2012; expected 958000000.0
quietly summarize value if role == "ng_CO_2012"
assert r(N) == 1
scalar f3448 = r(mean)
display "ng_CO_2012 = " %20.6f f3448
* f3449 = el_CO_2012; expected 2087900000.0
quietly summarize value if role == "el_CO_2012"
assert r(N) == 1
scalar f3449 = r(mean)
display "el_CO_2012 = " %20.6f f3449
* f3450 = ng_over_el_CO_2012; expected 0.4588342353560994
scalar f3450 = f3448/f3449
display "ng_over_el_CO_2012 = " %20.6f f3450
* f3451 = ng_CT_2012; expected 581700000.0
quietly summarize value if role == "ng_CT_2012"
assert r(N) == 1
scalar f3451 = r(mean)
display "ng_CT_2012 = " %20.6f f3451
* f3452 = el_CT_2012; expected 2212600000.0
quietly summarize value if role == "el_CT_2012"
assert r(N) == 1
scalar f3452 = r(mean)
display "el_CT_2012 = " %20.6f f3452
* f3453 = ng_over_el_CT_2012; expected 0.26290337159902377
scalar f3453 = f3451/f3452
display "ng_over_el_CT_2012 = " %20.6f f3453
* f3454 = ng_DC_2012; expected 136200000.0
quietly summarize value if role == "ng_DC_2012"
assert r(N) == 1
scalar f3454 = r(mean)
display "ng_DC_2012 = " %20.6f f3454
* f3455 = el_DC_2012; expected 245900000.0
quietly summarize value if role == "el_DC_2012"
assert r(N) == 1
scalar f3455 = r(mean)
display "el_DC_2012 = " %20.6f f3455
* f3456 = ng_over_el_DC_2012; expected 0.5538836925579503
scalar f3456 = f3454/f3455
display "ng_over_el_DC_2012 = " %20.6f f3456
* f3457 = ng_DE_2012; expected 130500000.0
quietly summarize value if role == "ng_DE_2012"
assert r(N) == 1
scalar f3457 = r(mean)
display "ng_DE_2012 = " %20.6f f3457
* f3458 = el_DE_2012; expected 614000000.0
quietly summarize value if role == "el_DE_2012"
assert r(N) == 1
scalar f3458 = r(mean)
display "el_DE_2012 = " %20.6f f3458
* f3459 = ng_over_el_DE_2012; expected 0.21254071661237786
scalar f3459 = f3457/f3458
display "ng_over_el_DE_2012 = " %20.6f f3459
* f3460 = ng_FL_2012; expected 263500000.0
quietly summarize value if role == "ng_FL_2012"
assert r(N) == 1
scalar f3460 = r(mean)
display "ng_FL_2012 = " %20.6f f3460
* f3461 = el_FL_2012; expected 12806800000.0
quietly summarize value if role == "el_FL_2012"
assert r(N) == 1
scalar f3461 = r(mean)
display "el_FL_2012 = " %20.6f f3461
* f3462 = ng_over_el_FL_2012; expected 0.02057500702751663
scalar f3462 = f3460/f3461
display "ng_over_el_FL_2012 = " %20.6f f3462
* f3463 = ng_GA_2012; expected 1585100000.0
quietly summarize value if role == "ng_GA_2012"
assert r(N) == 1
scalar f3463 = r(mean)
display "ng_GA_2012 = " %20.6f f3463
* f3464 = el_GA_2012; expected 5996300000.0
quietly summarize value if role == "el_GA_2012"
assert r(N) == 1
scalar f3464 = r(mean)
display "el_GA_2012 = " %20.6f f3464
* f3465 = ng_over_el_GA_2012; expected 0.2643463469139303
scalar f3465 = f3463/f3464
display "ng_over_el_GA_2012 = " %20.6f f3465
* f3466 = ng_HI_2012; expected 25400000.0
quietly summarize value if role == "ng_HI_2012"
assert r(N) == 1
scalar f3466 = r(mean)
display "ng_HI_2012 = " %20.6f f3466
* f3467 = el_HI_2012; expected 1022900000.0
quietly summarize value if role == "el_HI_2012"
assert r(N) == 1
scalar f3467 = r(mean)
display "el_HI_2012 = " %20.6f f3467
* f3468 = ng_over_el_HI_2012; expected 0.024831361814449115
scalar f3468 = f3466/f3467
display "ng_over_el_HI_2012 = " %20.6f f3468
* f3469 = ng_IA_2012; expected 528400000.0
quietly summarize value if role == "ng_IA_2012"
assert r(N) == 1
scalar f3469 = r(mean)
display "ng_IA_2012 = " %20.6f f3469
* f3470 = el_IA_2012; expected 1513400000.0
quietly summarize value if role == "el_IA_2012"
assert r(N) == 1
scalar f3470 = r(mean)
display "el_IA_2012 = " %20.6f f3470
* f3471 = ng_over_el_IA_2012; expected 0.34914761464252675
scalar f3471 = f3469/f3470
display "ng_over_el_IA_2012 = " %20.6f f3471
* f3472 = ng_ID_2012; expected 197600000.0
quietly summarize value if role == "ng_ID_2012"
assert r(N) == 1
scalar f3472 = r(mean)
display "ng_ID_2012 = " %20.6f f3472
* f3473 = el_ID_2012; expected 707200000.0
quietly summarize value if role == "el_ID_2012"
assert r(N) == 1
scalar f3473 = r(mean)
display "el_ID_2012 = " %20.6f f3473
* f3474 = ng_over_el_ID_2012; expected 0.27941176470588236
scalar f3474 = f3472/f3473
display "ng_over_el_ID_2012 = " %20.6f f3474
* f3475 = ng_IL_2012; expected 2981000000.0
quietly summarize value if role == "ng_IL_2012"
assert r(N) == 1
scalar f3475 = r(mean)
display "ng_IL_2012 = " %20.6f f3475
* f3476 = el_IL_2012; expected 5335100000.0
quietly summarize value if role == "el_IL_2012"
assert r(N) == 1
scalar f3476 = r(mean)
display "el_IL_2012 = " %20.6f f3476
* f3477 = ng_over_el_IL_2012; expected 0.5587524132631067
scalar f3477 = f3475/f3476
display "ng_over_el_IL_2012 = " %20.6f f3477
* f3478 = ng_IN_2012; expected 1032800000.0
quietly summarize value if role == "ng_IN_2012"
assert r(N) == 1
scalar f3478 = r(mean)
display "ng_IN_2012 = " %20.6f f3478
* f3479 = el_IN_2012; expected 3469900000.0
quietly summarize value if role == "el_IN_2012"
assert r(N) == 1
scalar f3479 = r(mean)
display "el_IN_2012 = " %20.6f f3479
* f3480 = ng_over_el_IN_2012; expected 0.29764546528718405
scalar f3480 = f3478/f3479
display "ng_over_el_IN_2012 = " %20.6f f3480
* f3481 = ng_KS_2012; expected 510900000.0
quietly summarize value if role == "ng_KS_2012"
assert r(N) == 1
scalar f3481 = r(mean)
display "ng_KS_2012 = " %20.6f f3481
* f3482 = el_KS_2012; expected 1551100000.0
quietly summarize value if role == "el_KS_2012"
assert r(N) == 1
scalar f3482 = r(mean)
display "el_KS_2012 = " %20.6f f3482
* f3483 = ng_over_el_KS_2012; expected 0.3293791502804461
scalar f3483 = f3481/f3482
display "ng_over_el_KS_2012 = " %20.6f f3483
* f3484 = ng_KY_2012; expected 438800000.0
quietly summarize value if role == "ng_KY_2012"
assert r(N) == 1
scalar f3484 = r(mean)
display "ng_KY_2012 = " %20.6f f3484
* f3485 = el_KY_2012; expected 2460700000.0
quietly summarize value if role == "el_KY_2012"
assert r(N) == 1
scalar f3485 = r(mean)
display "el_KY_2012 = " %20.6f f3485
* f3486 = ng_over_el_KY_2012; expected 0.17832324135408623
scalar f3486 = f3484/f3485
display "ng_over_el_KY_2012 = " %20.6f f3486
* f3487 = ng_LA_2012; expected 367400000.0
quietly summarize value if role == "ng_LA_2012"
assert r(N) == 1
scalar f3487 = r(mean)
display "ng_LA_2012 = " %20.6f f3487
* f3488 = el_LA_2012; expected 2514400000.0
quietly summarize value if role == "el_LA_2012"
assert r(N) == 1
scalar f3488 = r(mean)
display "el_LA_2012 = " %20.6f f3488
* f3489 = ng_over_el_LA_2012; expected 0.1461183582564429
scalar f3489 = f3487/f3488
display "ng_over_el_LA_2012 = " %20.6f f3489
* f3490 = ng_MA_2012; expected 1524400000.0
quietly summarize value if role == "ng_MA_2012"
assert r(N) == 1
scalar f3490 = r(mean)
display "ng_MA_2012 = " %20.6f f3490
* f3491 = el_MA_2012; expected 3029300000.0
quietly summarize value if role == "el_MA_2012"
assert r(N) == 1
scalar f3491 = r(mean)
display "el_MA_2012 = " %20.6f f3491
* f3492 = ng_over_el_MA_2012; expected 0.5032185653451292
scalar f3492 = f3490/f3491
display "ng_over_el_MA_2012 = " %20.6f f3492
* f3493 = ng_MD_2012; expected 856100000.0
quietly summarize value if role == "ng_MD_2012"
assert r(N) == 1
scalar f3493 = r(mean)
display "ng_MD_2012 = " %20.6f f3493
* f3494 = el_MD_2012; expected 3424600000.0
quietly summarize value if role == "el_MD_2012"
assert r(N) == 1
scalar f3494 = r(mean)
display "el_MD_2012 = " %20.6f f3494
* f3495 = ng_over_el_MD_2012; expected 0.24998539975471587
scalar f3495 = f3493/f3494
display "ng_over_el_MD_2012 = " %20.6f f3495
* f3496 = ng_ME_2012; expected 23700000.0
quietly summarize value if role == "ng_ME_2012"
assert r(N) == 1
scalar f3496 = r(mean)
display "ng_ME_2012 = " %20.6f f3496
* f3497 = el_ME_2012; expected 656800000.0
quietly summarize value if role == "el_ME_2012"
assert r(N) == 1
scalar f3497 = r(mean)
display "el_ME_2012 = " %20.6f f3497
* f3498 = ng_over_el_ME_2012; expected 0.03608404384896468
scalar f3498 = f3496/f3497
display "ng_over_el_ME_2012 = " %20.6f f3498
* f3499 = ng_MI_2012; expected 2753900000.0
quietly summarize value if role == "ng_MI_2012"
assert r(N) == 1
scalar f3499 = r(mean)
display "ng_MI_2012 = " %20.6f f3499
* f3500 = el_MI_2012; expected 4871000000.0
quietly summarize value if role == "el_MI_2012"
assert r(N) == 1
scalar f3500 = r(mean)
display "el_MI_2012 = " %20.6f f3500
* f3501 = ng_over_el_MI_2012; expected 0.5653664545267912
scalar f3501 = f3499/f3500
display "ng_over_el_MI_2012 = " %20.6f f3501
* f3502 = ng_MN_2012; expected 871700000.0
quietly summarize value if role == "ng_MN_2012"
assert r(N) == 1
scalar f3502 = r(mean)
display "ng_MN_2012 = " %20.6f f3502
* f3503 = el_MN_2012; expected 2504500000.0
quietly summarize value if role == "el_MN_2012"
assert r(N) == 1
scalar f3503 = r(mean)
display "el_MN_2012 = " %20.6f f3503
* f3504 = ng_over_el_MN_2012; expected 0.348053503693352
scalar f3504 = f3502/f3503
display "ng_over_el_MN_2012 = " %20.6f f3504
* f3505 = ng_MO_2012; expected 1018000000.0
quietly summarize value if role == "ng_MO_2012"
assert r(N) == 1
scalar f3505 = r(mean)
display "ng_MO_2012 = " %20.6f f3505
* f3506 = el_MO_2012; expected 3491800000.0
quietly summarize value if role == "el_MO_2012"
assert r(N) == 1
scalar f3506 = r(mean)
display "el_MO_2012 = " %20.6f f3506
* f3507 = ng_over_el_MO_2012; expected 0.29154017984993413
scalar f3507 = f3505/f3506
display "ng_over_el_MO_2012 = " %20.6f f3507
* f3508 = ng_MS_2012; expected 187900000.0
quietly summarize value if role == "ng_MS_2012"
assert r(N) == 1
scalar f3508 = r(mean)
display "ng_MS_2012 = " %20.6f f3508
* f3509 = el_MS_2012; expected 1846700000.0
quietly summarize value if role == "el_MS_2012"
assert r(N) == 1
scalar f3509 = r(mean)
display "el_MS_2012 = " %20.6f f3509
* f3510 = ng_over_el_MS_2012; expected 0.10174906590133752
scalar f3510 = f3508/f3509
display "ng_over_el_MS_2012 = " %20.6f f3510
* f3511 = ng_MT_2012; expected 153500000.0
quietly summarize value if role == "ng_MT_2012"
assert r(N) == 1
scalar f3511 = r(mean)
display "ng_MT_2012 = " %20.6f f3511
* f3512 = el_MT_2012; expected 481800000.0
quietly summarize value if role == "el_MT_2012"
assert r(N) == 1
scalar f3512 = r(mean)
display "el_MT_2012 = " %20.6f f3512
* f3513 = ng_over_el_MT_2012; expected 0.3185969281859693
scalar f3513 = f3511/f3512
display "ng_over_el_MT_2012 = " %20.6f f3513
* f3514 = ng_NC_2012; expected 688900000.0
quietly summarize value if role == "ng_NC_2012"
assert r(N) == 1
scalar f3514 = r(mean)
display "ng_NC_2012 = " %20.6f f3514
* f3515 = el_NC_2012; expected 5962700000.0
quietly summarize value if role == "el_NC_2012"
assert r(N) == 1
scalar f3515 = r(mean)
display "el_NC_2012 = " %20.6f f3515
* f3516 = ng_over_el_NC_2012; expected 0.11553490868230835
scalar f3516 = f3514/f3515
display "ng_over_el_NC_2012 = " %20.6f f3516
* f3517 = ng_ND_2012; expected 71300000.0
quietly summarize value if role == "ng_ND_2012"
assert r(N) == 1
scalar f3517 = r(mean)
display "ng_ND_2012 = " %20.6f f3517
* f3518 = el_ND_2012; expected 406300000.0
quietly summarize value if role == "el_ND_2012"
assert r(N) == 1
scalar f3518 = r(mean)
display "el_ND_2012 = " %20.6f f3518
* f3519 = ng_over_el_ND_2012; expected 0.17548609401919762
scalar f3519 = f3517/f3518
display "ng_over_el_ND_2012 = " %20.6f f3519
* f3520 = ng_NE_2012; expected 271600000.0
quietly summarize value if role == "ng_NE_2012"
assert r(N) == 1
scalar f3520 = r(mean)
display "ng_NE_2012 = " %20.6f f3520
* f3521 = el_NE_2012; expected 972300000.0
quietly summarize value if role == "el_NE_2012"
assert r(N) == 1
scalar f3521 = r(mean)
display "el_NE_2012 = " %20.6f f3521
* f3522 = ng_over_el_NE_2012; expected 0.279337652987761
scalar f3522 = f3520/f3521
display "ng_over_el_NE_2012 = " %20.6f f3522
* f3523 = ng_NH_2012; expected 88200000.0
quietly summarize value if role == "ng_NH_2012"
assert r(N) == 1
scalar f3523 = r(mean)
display "ng_NH_2012 = " %20.6f f3523
* f3524 = el_NH_2012; expected 713400000.0
quietly summarize value if role == "el_NH_2012"
assert r(N) == 1
scalar f3524 = r(mean)
display "el_NH_2012 = " %20.6f f3524
* f3525 = ng_over_el_NH_2012; expected 0.12363330529857022
scalar f3525 = f3523/f3524
display "ng_over_el_NH_2012 = " %20.6f f3525
* f3526 = ng_NJ_2012; expected 2122300000.0
quietly summarize value if role == "ng_NJ_2012"
assert r(N) == 1
scalar f3526 = r(mean)
display "ng_NJ_2012 = " %20.6f f3526
* f3527 = el_NJ_2012; expected 4523800000.0
quietly summarize value if role == "el_NJ_2012"
assert r(N) == 1
scalar f3527 = r(mean)
display "el_NJ_2012 = " %20.6f f3527
* f3528 = ng_over_el_NJ_2012; expected 0.4691409876652372
scalar f3528 = f3526/f3527
display "ng_over_el_NJ_2012 = " %20.6f f3528
* f3529 = ng_NM_2012; expected 282600000.0
quietly summarize value if role == "ng_NM_2012"
assert r(N) == 1
scalar f3529 = r(mean)
display "ng_NM_2012 = " %20.6f f3529
* f3530 = el_NM_2012; expected 769400000.0
quietly summarize value if role == "el_NM_2012"
assert r(N) == 1
scalar f3530 = r(mean)
display "el_NM_2012 = " %20.6f f3530
* f3531 = ng_over_el_NM_2012; expected 0.367299194177281
scalar f3531 = f3529/f3530
display "ng_over_el_NM_2012 = " %20.6f f3531
* f3532 = ng_NV_2012; expected 375900000.0
quietly summarize value if role == "ng_NV_2012"
assert r(N) == 1
scalar f3532 = r(mean)
display "ng_NV_2012 = " %20.6f f3532
* f3533 = el_NV_2012; expected 1433800000.0
quietly summarize value if role == "el_NV_2012"
assert r(N) == 1
scalar f3533 = r(mean)
display "el_NV_2012 = " %20.6f f3533
* f3534 = ng_over_el_NV_2012; expected 0.26217045613056217
scalar f3534 = f3532/f3533
display "ng_over_el_NV_2012 = " %20.6f f3534
* f3535 = ng_NY_2012; expected 4639500000.0
quietly summarize value if role == "ng_NY_2012"
assert r(N) == 1
scalar f3535 = r(mean)
display "ng_NY_2012 = " %20.6f f3535
* f3536 = el_NY_2012; expected 8929700000.0
quietly summarize value if role == "el_NY_2012"
assert r(N) == 1
scalar f3536 = r(mean)
display "el_NY_2012 = " %20.6f f3536
* f3537 = ng_over_el_NY_2012; expected 0.5195583278273627
scalar f3537 = f3535/f3536
display "ng_over_el_NY_2012 = " %20.6f f3537
* f3538 = ng_OH_2012; expected 2486100000.0
quietly summarize value if role == "ng_OH_2012"
assert r(N) == 1
scalar f3538 = r(mean)
display "ng_OH_2012 = " %20.6f f3538
* f3539 = el_OH_2012; expected 6148500000.0
quietly summarize value if role == "el_OH_2012"
assert r(N) == 1
scalar f3539 = r(mean)
display "el_OH_2012 = " %20.6f f3539
* f3540 = ng_over_el_OH_2012; expected 0.4043425225664796
scalar f3540 = f3538/f3539
display "ng_over_el_OH_2012 = " %20.6f f3540
* f3541 = ng_OK_2012; expected 544500000.0
quietly summarize value if role == "ng_OK_2012"
assert r(N) == 1
scalar f3541 = r(mean)
display "ng_OK_2012 = " %20.6f f3541
* f3542 = el_OK_2012; expected 2168300000.0
quietly summarize value if role == "el_OK_2012"
assert r(N) == 1
scalar f3542 = r(mean)
display "el_OK_2012 = " %20.6f f3542
* f3543 = ng_over_el_OK_2012; expected 0.25111838767698197
scalar f3543 = f3541/f3542
display "ng_over_el_OK_2012 = " %20.6f f3543
* f3544 = ng_OR_2012; expected 486200000.0
quietly summarize value if role == "ng_OR_2012"
assert r(N) == 1
scalar f3544 = r(mean)
display "ng_OR_2012 = " %20.6f f3544
* f3545 = el_OR_2012; expected 1848700000.0
quietly summarize value if role == "el_OR_2012"
assert r(N) == 1
scalar f3545 = r(mean)
display "el_OR_2012 = " %20.6f f3545
* f3546 = ng_over_el_OR_2012; expected 0.26299561854275977
scalar f3546 = f3544/f3545
display "ng_over_el_OR_2012 = " %20.6f f3546
* f3547 = ng_PA_2012; expected 2365800000.0
quietly summarize value if role == "ng_PA_2012"
assert r(N) == 1
scalar f3547 = r(mean)
display "ng_PA_2012 = " %20.6f f3547
* f3548 = el_PA_2012; expected 6741600000.0
quietly summarize value if role == "el_PA_2012"
assert r(N) == 1
scalar f3548 = r(mean)
display "el_PA_2012 = " %20.6f f3548
* f3549 = ng_over_el_PA_2012; expected 0.35092559629761483
scalar f3549 = f3547/f3548
display "ng_over_el_PA_2012 = " %20.6f f3549
* f3550 = ng_RI_2012; expected 227000000.0
quietly summarize value if role == "ng_RI_2012"
assert r(N) == 1
scalar f3550 = r(mean)
display "ng_RI_2012 = " %20.6f f3550
* f3551 = el_RI_2012; expected 449600000.0
quietly summarize value if role == "el_RI_2012"
assert r(N) == 1
scalar f3551 = r(mean)
display "el_RI_2012 = " %20.6f f3551
* f3552 = ng_over_el_RI_2012; expected 0.5048932384341637
scalar f3552 = f3550/f3551
display "ng_over_el_RI_2012 = " %20.6f f3552
* f3553 = ng_SC_2012; expected 302600000.0
quietly summarize value if role == "ng_SC_2012"
assert r(N) == 1
scalar f3553 = r(mean)
display "ng_SC_2012 = " %20.6f f3553
* f3554 = el_SC_2012; expected 3338100000.0
quietly summarize value if role == "el_SC_2012"
assert r(N) == 1
scalar f3554 = r(mean)
display "el_SC_2012 = " %20.6f f3554
* f3555 = ng_over_el_SC_2012; expected 0.09065036997094156
scalar f3555 = f3553/f3554
display "ng_over_el_SC_2012 = " %20.6f f3555
* f3556 = ng_SD_2012; expected 90100000.0
quietly summarize value if role == "ng_SD_2012"
assert r(N) == 1
scalar f3556 = r(mean)
display "ng_SD_2012 = " %20.6f f3556
* f3557 = el_SD_2012; expected 448400000.0
quietly summarize value if role == "el_SD_2012"
assert r(N) == 1
scalar f3557 = r(mean)
display "el_SD_2012 = " %20.6f f3557
* f3558 = ng_over_el_SD_2012; expected 0.20093666369313112
scalar f3558 = f3556/f3557
display "ng_over_el_SD_2012 = " %20.6f f3558
* f3559 = ng_TN_2012; expected 535400000.0
quietly summarize value if role == "ng_TN_2012"
assert r(N) == 1
scalar f3559 = r(mean)
display "ng_TN_2012 = " %20.6f f3559
* f3560 = el_TN_2012; expected 4015600000.0
quietly summarize value if role == "el_TN_2012"
assert r(N) == 1
scalar f3560 = r(mean)
display "el_TN_2012 = " %20.6f f3560
* f3561 = ng_over_el_TN_2012; expected 0.13333001294949695
scalar f3561 = f3559/f3560
display "ng_over_el_TN_2012 = " %20.6f f3561
* f3562 = ng_TX_2012; expected 1793300000.0
quietly summarize value if role == "ng_TX_2012"
assert r(N) == 1
scalar f3562 = r(mean)
display "ng_TX_2012 = " %20.6f f3562
* f3563 = el_TX_2012; expected 15087700000.0
quietly summarize value if role == "el_TX_2012"
assert r(N) == 1
scalar f3563 = r(mean)
display "el_TX_2012 = " %20.6f f3563
* f3564 = ng_over_el_TX_2012; expected 0.11885840784214957
scalar f3564 = f3562/f3563
display "ng_over_el_TX_2012 = " %20.6f f3564
* f3565 = ng_UT_2012; expected 520300000.0
quietly summarize value if role == "ng_UT_2012"
assert r(N) == 1
scalar f3565 = r(mean)
display "ng_UT_2012 = " %20.6f f3565
* f3566 = el_UT_2012; expected 912300000.0
quietly summarize value if role == "el_UT_2012"
assert r(N) == 1
scalar f3566 = r(mean)
display "el_UT_2012 = " %20.6f f3566
* f3567 = ng_over_el_UT_2012; expected 0.5703167817603858
scalar f3567 = f3565/f3566
display "ng_over_el_UT_2012 = " %20.6f f3567
* f3568 = ng_VA_2012; expected 874800000.0
quietly summarize value if role == "ng_VA_2012"
assert r(N) == 1
scalar f3568 = r(mean)
display "ng_VA_2012 = " %20.6f f3568
* f3569 = el_VA_2012; expected 4822900000.0
quietly summarize value if role == "el_VA_2012"
assert r(N) == 1
scalar f3569 = r(mean)
display "el_VA_2012 = " %20.6f f3569
* f3570 = ng_over_el_VA_2012; expected 0.18138464409380248
scalar f3570 = f3568/f3569
display "ng_over_el_VA_2012 = " %20.6f f3570
* f3571 = ng_VT_2012; expected 50400000.0
quietly summarize value if role == "ng_VT_2012"
assert r(N) == 1
scalar f3571 = r(mean)
display "ng_VT_2012 = " %20.6f f3571
* f3572 = el_VT_2012; expected 356300000.0
quietly summarize value if role == "el_VT_2012"
assert r(N) == 1
scalar f3572 = r(mean)
display "el_VT_2012 = " %20.6f f3572
* f3573 = ng_over_el_VT_2012; expected 0.14145383104125736
scalar f3573 = f3571/f3572
display "ng_over_el_VT_2012 = " %20.6f f3573
* f3574 = ng_WA_2012; expected 948300000.0
quietly summarize value if role == "ng_WA_2012"
assert r(N) == 1
scalar f3574 = r(mean)
display "ng_WA_2012 = " %20.6f f3574
* f3575 = el_WA_2012; expected 3028300000.0
quietly summarize value if role == "el_WA_2012"
assert r(N) == 1
scalar f3575 = r(mean)
display "el_WA_2012 = " %20.6f f3575
* f3576 = ng_over_el_WA_2012; expected 0.31314598949905886
scalar f3576 = f3574/f3575
display "ng_over_el_WA_2012 = " %20.6f f3576
* f3577 = ng_WI_2012; expected 1043400000.0
quietly summarize value if role == "ng_WI_2012"
assert r(N) == 1
scalar f3577 = r(mean)
display "ng_WI_2012 = " %20.6f f3577
* f3578 = el_WI_2012; expected 2905400000.0
quietly summarize value if role == "el_WI_2012"
assert r(N) == 1
scalar f3578 = r(mean)
display "el_WI_2012 = " %20.6f f3578
* f3579 = ng_over_el_WI_2012; expected 0.3591243890686308
scalar f3579 = f3577/f3578
display "ng_over_el_WI_2012 = " %20.6f f3579
* f3580 = ng_WV_2012; expected 242700000.0
quietly summarize value if role == "ng_WV_2012"
assert r(N) == 1
scalar f3580 = r(mean)
display "ng_WV_2012 = " %20.6f f3580
* f3581 = el_WV_2012; expected 1102700000.0
quietly summarize value if role == "el_WV_2012"
assert r(N) == 1
scalar f3581 = r(mean)
display "el_WV_2012 = " %20.6f f3581
* f3582 = ng_over_el_WV_2012; expected 0.22009612768658746
scalar f3582 = f3580/f3581
display "ng_over_el_WV_2012 = " %20.6f f3582
* f3583 = ng_WY_2012; expected 96800000.0
quietly summarize value if role == "ng_WY_2012"
assert r(N) == 1
scalar f3583 = r(mean)
display "ng_WY_2012 = " %20.6f f3583
* f3584 = el_WY_2012; expected 267500000.0
quietly summarize value if role == "el_WY_2012"
assert r(N) == 1
scalar f3584 = r(mean)
display "el_WY_2012 = " %20.6f f3584
* f3585 = ng_over_el_WY_2012; expected 0.3618691588785047
scalar f3585 = f3583/f3584
display "ng_over_el_WY_2012 = " %20.6f f3585
* f3586 = ng_US_2012; expected 44131100000.0
quietly summarize value if role == "ng_US_2012"
assert r(N) == 1
scalar f3586 = r(mean)
display "ng_US_2012 = " %20.6f f3586
* f3587 = el_US_2012; expected 163280400000.0
quietly summarize value if role == "el_US_2012"
assert r(N) == 1
scalar f3587 = r(mean)
display "el_US_2012 = " %20.6f f3587
* f3588 = ng_over_el_US_2012; expected 0.2702780002988724
scalar f3588 = f3586/f3587
display "ng_over_el_US_2012 = " %20.6f f3588
* f3589 = ng_AK_2013; expected 170100000.0
quietly summarize value if role == "ng_AK_2013"
assert r(N) == 1
scalar f3589 = r(mean)
display "ng_AK_2013 = " %20.6f f3589
* f3590 = el_AK_2013; expected 381200000.0
quietly summarize value if role == "el_AK_2013"
assert r(N) == 1
scalar f3590 = r(mean)
display "el_AK_2013 = " %20.6f f3590
* f3591 = ng_over_el_AK_2013; expected 0.4462224554039874
scalar f3591 = f3589/f3590
display "ng_over_el_AK_2013 = " %20.6f f3591
* f3592 = ng_AL_2013; expected 542400000.0
quietly summarize value if role == "ng_AL_2013"
assert r(N) == 1
scalar f3592 = r(mean)
display "ng_AL_2013 = " %20.6f f3592
* f3593 = el_AL_2013; expected 3532600000.0
quietly summarize value if role == "el_AL_2013"
assert r(N) == 1
scalar f3593 = r(mean)
display "el_AL_2013 = " %20.6f f3593
* f3594 = ng_over_el_AL_2013; expected 0.15354130102474098
scalar f3594 = f3592/f3593
display "ng_over_el_AL_2013 = " %20.6f f3594
* f3595 = ng_AR_2013; expected 366000000.0
quietly summarize value if role == "ng_AR_2013"
assert r(N) == 1
scalar f3595 = r(mean)
display "ng_AR_2013 = " %20.6f f3595
* f3596 = el_AR_2013; expected 1746500000.0
quietly summarize value if role == "el_AR_2013"
assert r(N) == 1
scalar f3596 = r(mean)
display "el_AR_2013 = " %20.6f f3596
* f3597 = ng_over_el_AR_2013; expected 0.20956198110506727
scalar f3597 = f3595/f3596
display "ng_over_el_AR_2013 = " %20.6f f3597
* f3598 = ng_AZ_2013; expected 552500000.0
quietly summarize value if role == "ng_AZ_2013"
assert r(N) == 1
scalar f3598 = r(mean)
display "ng_AZ_2013 = " %20.6f f3598
* f3599 = el_AZ_2013; expected 3878000000.0
quietly summarize value if role == "el_AZ_2013"
assert r(N) == 1
scalar f3599 = r(mean)
display "el_AZ_2013 = " %20.6f f3599
* f3600 = ng_over_el_AZ_2013; expected 0.1424703455389376
scalar f3600 = f3598/f3599
display "ng_over_el_AZ_2013 = " %20.6f f3600
* f3601 = ng_CA_2013; expected 4779200000.0
quietly summarize value if role == "ng_CA_2013"
assert r(N) == 1
scalar f3601 = r(mean)
display "ng_CA_2013 = " %20.6f f3601
* f3602 = el_CA_2013; expected 14481100000.0
quietly summarize value if role == "el_CA_2013"
assert r(N) == 1
scalar f3602 = r(mean)
display "el_CA_2013 = " %20.6f f3602
* f3603 = ng_over_el_CA_2013; expected 0.33003017726553924
scalar f3603 = f3601/f3602
display "ng_over_el_CA_2013 = " %20.6f f3603
* f3604 = ng_CO_2013; expected 1059200000.0
quietly summarize value if role == "ng_CO_2013"
assert r(N) == 1
scalar f3604 = r(mean)
display "ng_CO_2013 = " %20.6f f3604
* f3605 = el_CO_2013; expected 2210300000.0
quietly summarize value if role == "el_CO_2013"
assert r(N) == 1
scalar f3605 = r(mean)
display "el_CO_2013 = " %20.6f f3605
* f3606 = ng_over_el_CO_2013; expected 0.4792109668370809
scalar f3606 = f3604/f3605
display "ng_over_el_CO_2013 = " %20.6f f3606
* f3607 = ng_CT_2013; expected 623400000.0
quietly summarize value if role == "ng_CT_2013"
assert r(N) == 1
scalar f3607 = r(mean)
display "ng_CT_2013 = " %20.6f f3607
* f3608 = el_CT_2013; expected 2305800000.0
quietly summarize value if role == "el_CT_2013"
assert r(N) == 1
scalar f3608 = r(mean)
display "el_CT_2013 = " %20.6f f3608
* f3609 = ng_over_el_CT_2013; expected 0.2703616965912048
scalar f3609 = f3607/f3608
display "ng_over_el_CT_2013 = " %20.6f f3609
* f3610 = ng_DC_2013; expected 164500000.0
quietly summarize value if role == "ng_DC_2013"
assert r(N) == 1
scalar f3610 = r(mean)
display "ng_DC_2013 = " %20.6f f3610
* f3611 = el_DC_2013; expected 255600000.0
quietly summarize value if role == "el_DC_2013"
assert r(N) == 1
scalar f3611 = r(mean)
display "el_DC_2013 = " %20.6f f3611
* f3612 = ng_over_el_DC_2013; expected 0.6435837245696401
scalar f3612 = f3610/f3611
display "ng_over_el_DC_2013 = " %20.6f f3612
* f3613 = ng_DE_2013; expected 139200000.0
quietly summarize value if role == "ng_DE_2013"
assert r(N) == 1
scalar f3613 = r(mean)
display "ng_DE_2013 = " %20.6f f3613
* f3614 = el_DE_2013; expected 592000000.0
quietly summarize value if role == "el_DE_2013"
assert r(N) == 1
scalar f3614 = r(mean)
display "el_DE_2013 = " %20.6f f3614
* f3615 = ng_over_el_DE_2013; expected 0.23513513513513515
scalar f3615 = f3613/f3614
display "ng_over_el_DE_2013 = " %20.6f f3615
* f3616 = ng_FL_2013; expected 282800000.0
quietly summarize value if role == "ng_FL_2013"
assert r(N) == 1
scalar f3616 = r(mean)
display "ng_FL_2013 = " %20.6f f3616
* f3617 = el_FL_2013; expected 12770100000.0
quietly summarize value if role == "el_FL_2013"
assert r(N) == 1
scalar f3617 = r(mean)
display "el_FL_2013 = " %20.6f f3617
* f3618 = ng_over_el_FL_2013; expected 0.02214548045825796
scalar f3618 = f3616/f3617
display "ng_over_el_FL_2013 = " %20.6f f3618
* f3619 = ng_GA_2013; expected 1775800000.0
quietly summarize value if role == "ng_GA_2013"
assert r(N) == 1
scalar f3619 = r(mean)
display "ng_GA_2013 = " %20.6f f3619
* f3620 = el_GA_2013; expected 6135800000.0
quietly summarize value if role == "el_GA_2013"
assert r(N) == 1
scalar f3620 = r(mean)
display "el_GA_2013 = " %20.6f f3620
* f3621 = ng_over_el_GA_2013; expected 0.28941621304475373
scalar f3621 = f3619/f3620
display "ng_over_el_GA_2013 = " %20.6f f3621
* f3622 = ng_HI_2013; expected 28600000.0
quietly summarize value if role == "ng_HI_2013"
assert r(N) == 1
scalar f3622 = r(mean)
display "ng_HI_2013 = " %20.6f f3622
* f3623 = el_HI_2013; expected 964900000.0
quietly summarize value if role == "el_HI_2013"
assert r(N) == 1
scalar f3623 = r(mean)
display "el_HI_2013 = " %20.6f f3623
* f3624 = ng_over_el_HI_2013; expected 0.02964037724116489
scalar f3624 = f3622/f3623
display "ng_over_el_HI_2013 = " %20.6f f3624
* f3625 = ng_IA_2013; expected 651900000.0
quietly summarize value if role == "ng_IA_2013"
assert r(N) == 1
scalar f3625 = r(mean)
display "ng_IA_2013 = " %20.6f f3625
* f3626 = el_IA_2013; expected 1615000000.0
quietly summarize value if role == "el_IA_2013"
assert r(N) == 1
scalar f3626 = r(mean)
display "el_IA_2013 = " %20.6f f3626
* f3627 = ng_over_el_IA_2013; expected 0.40365325077399383
scalar f3627 = f3625/f3626
display "ng_over_el_IA_2013 = " %20.6f f3627
* f3628 = ng_ID_2013; expected 222200000.0
quietly summarize value if role == "ng_ID_2013"
assert r(N) == 1
scalar f3628 = r(mean)
display "ng_ID_2013 = " %20.6f f3628
* f3629 = el_ID_2013; expected 803700000.0
quietly summarize value if role == "el_ID_2013"
assert r(N) == 1
scalar f3629 = r(mean)
display "el_ID_2013 = " %20.6f f3629
* f3630 = ng_over_el_ID_2013; expected 0.27647132014433246
scalar f3630 = f3628/f3629
display "ng_over_el_ID_2013 = " %20.6f f3630
* f3631 = ng_IL_2013; expected 3711300000.0
quietly summarize value if role == "ng_IL_2013"
assert r(N) == 1
scalar f3631 = r(mean)
display "ng_IL_2013 = " %20.6f f3631
* f3632 = el_IL_2013; expected 4927700000.0
quietly summarize value if role == "el_IL_2013"
assert r(N) == 1
scalar f3632 = r(mean)
display "el_IL_2013 = " %20.6f f3632
* f3633 = ng_over_el_IL_2013; expected 0.7531505570550155
scalar f3633 = f3631/f3632
display "ng_over_el_IL_2013 = " %20.6f f3633
* f3634 = ng_IN_2013; expected 1218100000.0
quietly summarize value if role == "ng_IN_2013"
assert r(N) == 1
scalar f3634 = r(mean)
display "ng_IN_2013 = " %20.6f f3634
* f3635 = el_IN_2013; expected 3672700000.0
quietly summarize value if role == "el_IN_2013"
assert r(N) == 1
scalar f3635 = r(mean)
display "el_IN_2013 = " %20.6f f3635
* f3636 = ng_over_el_IN_2013; expected 0.33166335393579655
scalar f3636 = f3634/f3635
display "ng_over_el_IN_2013 = " %20.6f f3636
* f3637 = ng_KS_2013; expected 693300000.0
quietly summarize value if role == "ng_KS_2013"
assert r(N) == 1
scalar f3637 = r(mean)
display "ng_KS_2013 = " %20.6f f3637
* f3638 = el_KS_2013; expected 1582800000.0
quietly summarize value if role == "el_KS_2013"
assert r(N) == 1
scalar f3638 = r(mean)
display "el_KS_2013 = " %20.6f f3638
* f3639 = ng_over_el_KS_2013; expected 0.43802122820318423
scalar f3639 = f3637/f3638
display "ng_over_el_KS_2013 = " %20.6f f3639
* f3640 = ng_KY_2013; expected 531200000.0
quietly summarize value if role == "ng_KY_2013"
assert r(N) == 1
scalar f3640 = r(mean)
display "ng_KY_2013 = " %20.6f f3640
* f3641 = el_KY_2013; expected 2623000000.0
quietly summarize value if role == "el_KY_2013"
assert r(N) == 1
scalar f3641 = r(mean)
display "el_KY_2013 = " %20.6f f3641
* f3642 = ng_over_el_KY_2013; expected 0.2025162028211971
scalar f3642 = f3640/f3641
display "ng_over_el_KY_2013 = " %20.6f f3642
* f3643 = ng_LA_2013; expected 419300000.0
quietly summarize value if role == "ng_LA_2013"
assert r(N) == 1
scalar f3643 = r(mean)
display "ng_LA_2013 = " %20.6f f3643
* f3644 = el_LA_2013; expected 2895500000.0
quietly summarize value if role == "el_LA_2013"
assert r(N) == 1
scalar f3644 = r(mean)
display "el_LA_2013 = " %20.6f f3644
* f3645 = ng_over_el_LA_2013; expected 0.14481091348644448
scalar f3645 = f3643/f3644
display "ng_over_el_LA_2013 = " %20.6f f3645
* f3646 = ng_MA_2013; expected 1576500000.0
quietly summarize value if role == "ng_MA_2013"
assert r(N) == 1
scalar f3646 = r(mean)
display "ng_MA_2013 = " %20.6f f3646
* f3647 = el_MA_2013; expected 3282100000.0
quietly summarize value if role == "el_MA_2013"
assert r(N) == 1
scalar f3647 = r(mean)
display "el_MA_2013 = " %20.6f f3647
* f3648 = ng_over_el_MA_2013; expected 0.48033271381127934
scalar f3648 = f3646/f3647
display "ng_over_el_MA_2013 = " %20.6f f3648
* f3649 = ng_MD_2013; expected 972600000.0
quietly summarize value if role == "ng_MD_2013"
assert r(N) == 1
scalar f3649 = r(mean)
display "ng_MD_2013 = " %20.6f f3649
* f3650 = el_MD_2013; expected 3638100000.0
quietly summarize value if role == "el_MD_2013"
assert r(N) == 1
scalar f3650 = r(mean)
display "el_MD_2013 = " %20.6f f3650
* f3651 = ng_over_el_MD_2013; expected 0.26733734641708584
scalar f3651 = f3649/f3650
display "ng_over_el_MD_2013 = " %20.6f f3651
* f3652 = ng_ME_2013; expected 28700000.0
quietly summarize value if role == "ng_ME_2013"
assert r(N) == 1
scalar f3652 = r(mean)
display "ng_ME_2013 = " %20.6f f3652
* f3653 = el_ME_2013; expected 669200000.0
quietly summarize value if role == "el_ME_2013"
assert r(N) == 1
scalar f3653 = r(mean)
display "el_ME_2013 = " %20.6f f3653
* f3654 = ng_over_el_ME_2013; expected 0.04288702928870293
scalar f3654 = f3652/f3653
display "ng_over_el_ME_2013 = " %20.6f f3654
* f3655 = ng_MI_2013; expected 3038000000.0
quietly summarize value if role == "ng_MI_2013"
assert r(N) == 1
scalar f3655 = r(mean)
display "ng_MI_2013 = " %20.6f f3655
* f3656 = el_MI_2013; expected 4962400000.0
quietly summarize value if role == "el_MI_2013"
assert r(N) == 1
scalar f3656 = r(mean)
display "el_MI_2013 = " %20.6f f3656
* f3657 = ng_over_el_MI_2013; expected 0.6122037723682089
scalar f3657 = f3655/f3656
display "ng_over_el_MI_2013 = " %20.6f f3657
* f3658 = ng_MN_2013; expected 1145800000.0
quietly summarize value if role == "ng_MN_2013"
assert r(N) == 1
scalar f3658 = r(mean)
display "ng_MN_2013 = " %20.6f f3658
* f3659 = el_MN_2013; expected 2698100000.0
quietly summarize value if role == "el_MN_2013"
assert r(N) == 1
scalar f3659 = r(mean)
display "el_MN_2013 = " %20.6f f3659
* f3660 = ng_over_el_MN_2013; expected 0.4246692116674697
scalar f3660 = f3658/f3659
display "ng_over_el_MN_2013 = " %20.6f f3660
* f3661 = ng_MO_2013; expected 1158100000.0
quietly summarize value if role == "ng_MO_2013"
assert r(N) == 1
scalar f3661 = r(mean)
display "ng_MO_2013 = " %20.6f f3661
* f3662 = el_MO_2013; expected 3745000000.0
quietly summarize value if role == "el_MO_2013"
assert r(N) == 1
scalar f3662 = r(mean)
display "el_MO_2013 = " %20.6f f3662
* f3663 = ng_over_el_MO_2013; expected 0.30923898531375166
scalar f3663 = f3661/f3662
display "ng_over_el_MO_2013 = " %20.6f f3663
* f3664 = ng_MS_2013; expected 226700000.0
quietly summarize value if role == "ng_MS_2013"
assert r(N) == 1
scalar f3664 = r(mean)
display "ng_MS_2013 = " %20.6f f3664
* f3665 = el_MS_2013; expected 1989600000.0
quietly summarize value if role == "el_MS_2013"
assert r(N) == 1
scalar f3665 = r(mean)
display "el_MS_2013 = " %20.6f f3665
* f3666 = ng_over_el_MS_2013; expected 0.11394250100522718
scalar f3666 = f3664/f3665
display "ng_over_el_MS_2013 = " %20.6f f3666
* f3667 = ng_MT_2013; expected 170500000.0
quietly summarize value if role == "ng_MT_2013"
assert r(N) == 1
scalar f3667 = r(mean)
display "ng_MT_2013 = " %20.6f f3667
* f3668 = el_MT_2013; expected 508900000.0
quietly summarize value if role == "el_MT_2013"
assert r(N) == 1
scalar f3668 = r(mean)
display "el_MT_2013 = " %20.6f f3668
* f3669 = ng_over_el_MT_2013; expected 0.33503635291805856
scalar f3669 = f3667/f3668
display "ng_over_el_MT_2013 = " %20.6f f3669
* f3670 = ng_NC_2013; expected 824000000.0
quietly summarize value if role == "ng_NC_2013"
assert r(N) == 1
scalar f3670 = r(mean)
display "ng_NC_2013 = " %20.6f f3670
* f3671 = el_NC_2013; expected 6172500000.0
quietly summarize value if role == "el_NC_2013"
assert r(N) == 1
scalar f3671 = r(mean)
display "el_NC_2013 = " %20.6f f3671
* f3672 = ng_over_el_NC_2013; expected 0.13349534224382342
scalar f3672 = f3670/f3671
display "ng_over_el_NC_2013 = " %20.6f f3672
* f3673 = ng_ND_2013; expected 89800000.0
quietly summarize value if role == "ng_ND_2013"
assert r(N) == 1
scalar f3673 = r(mean)
display "ng_ND_2013 = " %20.6f f3673
* f3674 = el_ND_2013; expected 459400000.0
quietly summarize value if role == "el_ND_2013"
assert r(N) == 1
scalar f3674 = r(mean)
display "el_ND_2013 = " %20.6f f3674
* f3675 = ng_over_el_ND_2013; expected 0.195472355245973
scalar f3675 = f3673/f3674
display "ng_over_el_ND_2013 = " %20.6f f3675
* f3676 = ng_NE_2013; expected 345900000.0
quietly summarize value if role == "ng_NE_2013"
assert r(N) == 1
scalar f3676 = r(mean)
display "ng_NE_2013 = " %20.6f f3676
* f3677 = el_NE_2013; expected 1037800000.0
quietly summarize value if role == "el_NE_2013"
assert r(N) == 1
scalar f3677 = r(mean)
display "el_NE_2013 = " %20.6f f3677
* f3678 = ng_over_el_NE_2013; expected 0.33330121410676433
scalar f3678 = f3676/f3677
display "ng_over_el_NE_2013 = " %20.6f f3678
* f3679 = ng_NH_2013; expected 99400000.0
quietly summarize value if role == "ng_NH_2013"
assert r(N) == 1
scalar f3679 = r(mean)
display "ng_NH_2013 = " %20.6f f3679
* f3680 = el_NH_2013; expected 743600000.0
quietly summarize value if role == "el_NH_2013"
assert r(N) == 1
scalar f3680 = r(mean)
display "el_NH_2013 = " %20.6f f3680
* f3681 = ng_over_el_NH_2013; expected 0.1336740182894029
scalar f3681 = f3679/f3680
display "ng_over_el_NH_2013 = " %20.6f f3681
* f3682 = ng_NJ_2013; expected 2463300000.0
quietly summarize value if role == "ng_NJ_2013"
assert r(N) == 1
scalar f3682 = r(mean)
display "ng_NJ_2013 = " %20.6f f3682
* f3683 = el_NJ_2013; expected 4489700000.0
quietly summarize value if role == "el_NJ_2013"
assert r(N) == 1
scalar f3683 = r(mean)
display "el_NJ_2013 = " %20.6f f3683
* f3684 = ng_over_el_NJ_2013; expected 0.5486558121923514
scalar f3684 = f3682/f3683
display "ng_over_el_NJ_2013 = " %20.6f f3684
* f3685 = ng_NM_2013; expected 321300000.0
quietly summarize value if role == "ng_NM_2013"
assert r(N) == 1
scalar f3685 = r(mean)
display "ng_NM_2013 = " %20.6f f3685
* f3686 = el_NM_2013; expected 794900000.0
quietly summarize value if role == "el_NM_2013"
assert r(N) == 1
scalar f3686 = r(mean)
display "el_NM_2013 = " %20.6f f3686
* f3687 = ng_over_el_NM_2013; expected 0.40420178638822496
scalar f3687 = f3685/f3686
display "ng_over_el_NM_2013 = " %20.6f f3687
* f3688 = ng_NV_2013; expected 392500000.0
quietly summarize value if role == "ng_NV_2013"
assert r(N) == 1
scalar f3688 = r(mean)
display "ng_NV_2013 = " %20.6f f3688
* f3689 = el_NV_2013; expected 1444300000.0
quietly summarize value if role == "el_NV_2013"
assert r(N) == 1
scalar f3689 = r(mean)
display "el_NV_2013 = " %20.6f f3689
* f3690 = ng_over_el_NV_2013; expected 0.2717579450252718
scalar f3690 = f3688/f3689
display "ng_over_el_NV_2013 = " %20.6f f3690
* f3691 = ng_NY_2013; expected 5200300000.0
quietly summarize value if role == "ng_NY_2013"
assert r(N) == 1
scalar f3691 = r(mean)
display "ng_NY_2013 = " %20.6f f3691
* f3692 = el_NY_2013; expected 9543500000.0
quietly summarize value if role == "el_NY_2013"
assert r(N) == 1
scalar f3692 = r(mean)
display "el_NY_2013 = " %20.6f f3692
* f3693 = ng_over_el_NY_2013; expected 0.5449049091004349
scalar f3693 = f3691/f3692
display "ng_over_el_NY_2013 = " %20.6f f3693
* f3694 = ng_OH_2013; expected 2813000000.0
quietly summarize value if role == "ng_OH_2013"
assert r(N) == 1
scalar f3694 = r(mean)
display "ng_OH_2013 = " %20.6f f3694
* f3695 = el_OH_2013; expected 6264300000.0
quietly summarize value if role == "el_OH_2013"
assert r(N) == 1
scalar f3695 = r(mean)
display "el_OH_2013 = " %20.6f f3695
* f3696 = ng_over_el_OH_2013; expected 0.4490525677250451
scalar f3696 = f3694/f3695
display "ng_over_el_OH_2013 = " %20.6f f3696
* f3697 = ng_OK_2013; expected 641900000.0
quietly summarize value if role == "ng_OK_2013"
assert r(N) == 1
scalar f3697 = r(mean)
display "ng_OK_2013 = " %20.6f f3697
* f3698 = el_OK_2013; expected 2244400000.0
quietly summarize value if role == "el_OK_2013"
assert r(N) == 1
scalar f3698 = r(mean)
display "el_OK_2013 = " %20.6f f3698
* f3699 = ng_over_el_OK_2013; expected 0.2860007128854037
scalar f3699 = f3697/f3698
display "ng_over_el_OK_2013 = " %20.6f f3699
* f3700 = ng_OR_2013; expected 501400000.0
quietly summarize value if role == "ng_OR_2013"
assert r(N) == 1
scalar f3700 = r(mean)
display "ng_OR_2013 = " %20.6f f3700
* f3701 = el_OR_2013; expected 1913100000.0
quietly summarize value if role == "el_OR_2013"
assert r(N) == 1
scalar f3701 = r(mean)
display "el_OR_2013 = " %20.6f f3701
* f3702 = ng_over_el_OR_2013; expected 0.262087711044901
scalar f3702 = f3700/f3701
display "ng_over_el_OR_2013 = " %20.6f f3702
* f3703 = ng_PA_2013; expected 2696500000.0
quietly summarize value if role == "ng_PA_2013"
assert r(N) == 1
scalar f3703 = r(mean)
display "ng_PA_2013 = " %20.6f f3703
* f3704 = el_PA_2013; expected 6938400000.0
quietly summarize value if role == "el_PA_2013"
assert r(N) == 1
scalar f3704 = r(mean)
display "el_PA_2013 = " %20.6f f3704
* f3705 = ng_over_el_PA_2013; expected 0.3886342672662285
scalar f3705 = f3703/f3704
display "ng_over_el_PA_2013 = " %20.6f f3705
* f3706 = ng_RI_2013; expected 265100000.0
quietly summarize value if role == "ng_RI_2013"
assert r(N) == 1
scalar f3706 = r(mean)
display "ng_RI_2013 = " %20.6f f3706
* f3707 = el_RI_2013; expected 481000000.0
quietly summarize value if role == "el_RI_2013"
assert r(N) == 1
scalar f3707 = r(mean)
display "el_RI_2013 = " %20.6f f3707
* f3708 = ng_over_el_RI_2013; expected 0.5511434511434511
scalar f3708 = f3706/f3707
display "ng_over_el_RI_2013 = " %20.6f f3708
* f3709 = ng_SC_2013; expected 361200000.0
quietly summarize value if role == "ng_SC_2013"
assert r(N) == 1
scalar f3709 = r(mean)
display "ng_SC_2013 = " %20.6f f3709
* f3710 = el_SC_2013; expected 3455700000.0
quietly summarize value if role == "el_SC_2013"
assert r(N) == 1
scalar f3710 = r(mean)
display "el_SC_2013 = " %20.6f f3710
* f3711 = ng_over_el_SC_2013; expected 0.10452296206267905
scalar f3711 = f3709/f3710
display "ng_over_el_SC_2013 = " %20.6f f3711
* f3712 = ng_SD_2013; expected 114600000.0
quietly summarize value if role == "ng_SD_2013"
assert r(N) == 1
scalar f3712 = r(mean)
display "ng_SD_2013 = " %20.6f f3712
* f3713 = el_SD_2013; expected 494900000.0
quietly summarize value if role == "el_SD_2013"
assert r(N) == 1
scalar f3713 = r(mean)
display "el_SD_2013 = " %20.6f f3713
* f3714 = ng_over_el_SD_2013; expected 0.2315619317033744
scalar f3714 = f3712/f3713
display "ng_over_el_SD_2013 = " %20.6f f3714
* f3715 = ng_TN_2013; expected 672500000.0
quietly summarize value if role == "ng_TN_2013"
assert r(N) == 1
scalar f3715 = r(mean)
display "ng_TN_2013 = " %20.6f f3715
* f3716 = el_TN_2013; expected 4083100000.0
quietly summarize value if role == "el_TN_2013"
assert r(N) == 1
scalar f3716 = r(mean)
display "el_TN_2013 = " %20.6f f3716
* f3717 = ng_over_el_TN_2013; expected 0.16470328916754426
scalar f3717 = f3715/f3716
display "ng_over_el_TN_2013 = " %20.6f f3717
* f3718 = ng_TX_2013; expected 2175100000.0
quietly summarize value if role == "ng_TX_2013"
assert r(N) == 1
scalar f3718 = r(mean)
display "ng_TX_2013 = " %20.6f f3718
* f3719 = el_TX_2013; expected 15926100000.0
quietly summarize value if role == "el_TX_2013"
assert r(N) == 1
scalar f3719 = r(mean)
display "el_TX_2013 = " %20.6f f3719
* f3720 = ng_over_el_TX_2013; expected 0.13657455371999422
scalar f3720 = f3718/f3719
display "ng_over_el_TX_2013 = " %20.6f f3720
* f3721 = ng_UT_2013; expected 602700000.0
quietly summarize value if role == "ng_UT_2013"
assert r(N) == 1
scalar f3721 = r(mean)
display "ng_UT_2013 = " %20.6f f3721
* f3722 = el_UT_2013; expected 974800000.0
quietly summarize value if role == "el_UT_2013"
assert r(N) == 1
scalar f3722 = r(mean)
display "el_UT_2013 = " %20.6f f3722
* f3723 = ng_over_el_UT_2013; expected 0.6182806729585556
scalar f3723 = f3721/f3722
display "ng_over_el_UT_2013 = " %20.6f f3723
* f3724 = ng_VA_2013; expected 1001000000.0
quietly summarize value if role == "ng_VA_2013"
assert r(N) == 1
scalar f3724 = r(mean)
display "ng_VA_2013 = " %20.6f f3724
* f3725 = el_VA_2013; expected 4924500000.0
quietly summarize value if role == "el_VA_2013"
assert r(N) == 1
scalar f3725 = r(mean)
display "el_VA_2013 = " %20.6f f3725
* f3726 = ng_over_el_VA_2013; expected 0.20326936744847193
scalar f3726 = f3724/f3725
display "ng_over_el_VA_2013 = " %20.6f f3726
* f3727 = ng_VT_2013; expected 54200000.0
quietly summarize value if role == "ng_VT_2013"
assert r(N) == 1
scalar f3727 = r(mean)
display "ng_VT_2013 = " %20.6f f3727
* f3728 = el_VT_2013; expected 364200000.0
quietly summarize value if role == "el_VT_2013"
assert r(N) == 1
scalar f3728 = r(mean)
display "el_VT_2013 = " %20.6f f3728
* f3729 = ng_over_el_VT_2013; expected 0.14881933003844042
scalar f3729 = f3727/f3728
display "ng_over_el_VT_2013 = " %20.6f f3729
* f3730 = ng_WA_2013; expected 947900000.0
quietly summarize value if role == "ng_WA_2013"
assert r(N) == 1
scalar f3730 = r(mean)
display "ng_WA_2013 = " %20.6f f3730
* f3731 = el_WA_2013; expected 3129400000.0
quietly summarize value if role == "el_WA_2013"
assert r(N) == 1
scalar f3731 = r(mean)
display "el_WA_2013 = " %20.6f f3731
* f3732 = ng_over_el_WA_2013; expected 0.3029015146673484
scalar f3732 = f3730/f3731
display "ng_over_el_WA_2013 = " %20.6f f3732
* f3733 = ng_WI_2013; expected 1236800000.0
quietly summarize value if role == "ng_WI_2013"
assert r(N) == 1
scalar f3733 = r(mean)
display "ng_WI_2013 = " %20.6f f3733
* f3734 = el_WI_2013; expected 2993100000.0
quietly summarize value if role == "el_WI_2013"
assert r(N) == 1
scalar f3734 = r(mean)
display "el_WI_2013 = " %20.6f f3734
* f3735 = ng_over_el_WI_2013; expected 0.4132170659182787
scalar f3735 = f3733/f3734
display "ng_over_el_WI_2013 = " %20.6f f3735
* f3736 = ng_WV_2013; expected 264600000.0
quietly summarize value if role == "ng_WV_2013"
assert r(N) == 1
scalar f3736 = r(mean)
display "ng_WV_2013 = " %20.6f f3736
* f3737 = el_WV_2013; expected 1103100000.0
quietly summarize value if role == "el_WV_2013"
assert r(N) == 1
scalar f3737 = r(mean)
display "el_WV_2013 = " %20.6f f3737
* f3738 = ng_over_el_WV_2013; expected 0.2398694587979331
scalar f3738 = f3736/f3737
display "ng_over_el_WV_2013 = " %20.6f f3738
* f3739 = ng_WY_2013; expected 112800000.0
quietly summarize value if role == "ng_WY_2013"
assert r(N) == 1
scalar f3739 = r(mean)
display "ng_WY_2013 = " %20.6f f3739
* f3740 = el_WY_2013; expected 287400000.0
quietly summarize value if role == "el_WY_2013"
assert r(N) == 1
scalar f3740 = r(mean)
display "el_WY_2013 = " %20.6f f3740
* f3741 = ng_over_el_WY_2013; expected 0.3924843423799583
scalar f3741 = f3739/f3740
display "ng_over_el_WY_2013 = " %20.6f f3741
* f3742 = ng_US_2013; expected 50445700000.0
quietly summarize value if role == "ng_US_2013"
assert r(N) == 1
scalar f3742 = r(mean)
display "ng_US_2013 = " %20.6f f3742
* f3743 = el_US_2013; expected 169130600000.0
quietly summarize value if role == "el_US_2013"
assert r(N) == 1
scalar f3743 = r(mean)
display "el_US_2013 = " %20.6f f3743
* f3744 = ng_over_el_US_2013; expected 0.29826477290330666
scalar f3744 = f3742/f3743
display "ng_over_el_US_2013 = " %20.6f f3744
* f3745 = ng_AK_2014; expected 161600000.0
quietly summarize value if role == "ng_AK_2014"
assert r(N) == 1
scalar f3745 = r(mean)
display "ng_AK_2014 = " %20.6f f3745
* f3746 = el_AK_2014; expected 391100000.0
quietly summarize value if role == "el_AK_2014"
assert r(N) == 1
scalar f3746 = r(mean)
display "el_AK_2014 = " %20.6f f3746
* f3747 = ng_over_el_AK_2014; expected 0.4131935566351317
scalar f3747 = f3745/f3746
display "ng_over_el_AK_2014 = " %20.6f f3747
* f3748 = ng_AL_2014; expected 570300000.0
quietly summarize value if role == "ng_AL_2014"
assert r(N) == 1
scalar f3748 = r(mean)
display "ng_AL_2014 = " %20.6f f3748
* f3749 = el_AL_2014; expected 3781900000.0
quietly summarize value if role == "el_AL_2014"
assert r(N) == 1
scalar f3749 = r(mean)
display "el_AL_2014 = " %20.6f f3749
* f3750 = ng_over_el_AL_2014; expected 0.15079721832941115
scalar f3750 = f3748/f3749
display "ng_over_el_AL_2014 = " %20.6f f3750
* f3751 = ng_AR_2014; expected 396100000.0
quietly summarize value if role == "ng_AR_2014"
assert r(N) == 1
scalar f3751 = r(mean)
display "ng_AR_2014 = " %20.6f f3751
* f3752 = el_AR_2014; expected 1753300000.0
quietly summarize value if role == "el_AR_2014"
assert r(N) == 1
scalar f3752 = r(mean)
display "el_AR_2014 = " %20.6f f3752
* f3753 = ng_over_el_AR_2014; expected 0.2259168425255233
scalar f3753 = f3751/f3752
display "ng_over_el_AR_2014 = " %20.6f f3753
* f3754 = ng_AZ_2014; expected 557200000.0
quietly summarize value if role == "ng_AZ_2014"
assert r(N) == 1
scalar f3754 = r(mean)
display "ng_AZ_2014 = " %20.6f f3754
* f3755 = el_AZ_2014; expected 3849000000.0
quietly summarize value if role == "el_AZ_2014"
assert r(N) == 1
scalar f3755 = r(mean)
display "el_AZ_2014 = " %20.6f f3755
* f3756 = ng_over_el_AZ_2014; expected 0.144764873993245
scalar f3756 = f3754/f3755
display "ng_over_el_AZ_2014 = " %20.6f f3756
* f3757 = ng_CA_2014; expected 4575100000.0
quietly summarize value if role == "ng_CA_2014"
assert r(N) == 1
scalar f3757 = r(mean)
display "ng_CA_2014 = " %20.6f f3757
* f3758 = el_CA_2014; expected 14517400000.0
quietly summarize value if role == "el_CA_2014"
assert r(N) == 1
scalar f3758 = r(mean)
display "el_CA_2014 = " %20.6f f3758
* f3759 = ng_over_el_CA_2014; expected 0.3151459627757036
scalar f3759 = f3757/f3758
display "ng_over_el_CA_2014 = " %20.6f f3759
* f3760 = ng_CO_2014; expected 1174400000.0
quietly summarize value if role == "ng_CO_2014"
assert r(N) == 1
scalar f3760 = r(mean)
display "ng_CO_2014 = " %20.6f f3760
* f3761 = el_CO_2014; expected 2203800000.0
quietly summarize value if role == "el_CO_2014"
assert r(N) == 1
scalar f3761 = r(mean)
display "el_CO_2014 = " %20.6f f3761
* f3762 = ng_over_el_CO_2014; expected 0.5328977221163445
scalar f3762 = f3760/f3761
display "ng_over_el_CO_2014 = " %20.6f f3762
* f3763 = ng_CT_2014; expected 723400000.0
quietly summarize value if role == "ng_CT_2014"
assert r(N) == 1
scalar f3763 = r(mean)
display "ng_CT_2014 = " %20.6f f3763
* f3764 = el_CT_2014; expected 2523300000.0
quietly summarize value if role == "el_CT_2014"
assert r(N) == 1
scalar f3764 = r(mean)
display "el_CT_2014 = " %20.6f f3764
* f3765 = ng_over_el_CT_2014; expected 0.28668806721356954
scalar f3765 = f3763/f3764
display "ng_over_el_CT_2014 = " %20.6f f3765
* f3766 = ng_DC_2014; expected 185900000.0
quietly summarize value if role == "ng_DC_2014"
assert r(N) == 1
scalar f3766 = r(mean)
display "ng_DC_2014 = " %20.6f f3766
* f3767 = el_DC_2014; expected 264000000.0
quietly summarize value if role == "el_DC_2014"
assert r(N) == 1
scalar f3767 = r(mean)
display "el_DC_2014 = " %20.6f f3767
* f3768 = ng_over_el_DC_2014; expected 0.7041666666666667
scalar f3768 = f3766/f3767
display "ng_over_el_DC_2014 = " %20.6f f3768
* f3769 = ng_DE_2014; expected 149500000.0
quietly summarize value if role == "ng_DE_2014"
assert r(N) == 1
scalar f3769 = r(mean)
display "ng_DE_2014 = " %20.6f f3769
* f3770 = el_DE_2014; expected 617400000.0
quietly summarize value if role == "el_DE_2014"
assert r(N) == 1
scalar f3770 = r(mean)
display "el_DE_2014 = " %20.6f f3770
* f3771 = ng_over_el_DE_2014; expected 0.24214447683835438
scalar f3771 = f3769/f3770
display "ng_over_el_DE_2014 = " %20.6f f3771
* f3772 = ng_FL_2014; expected 316700000.0
quietly summarize value if role == "ng_FL_2014"
assert r(N) == 1
scalar f3772 = r(mean)
display "ng_FL_2014 = " %20.6f f3772
* f3773 = el_FL_2014; expected 13854500000.0
quietly summarize value if role == "el_FL_2014"
assert r(N) == 1
scalar f3773 = r(mean)
display "el_FL_2014 = " %20.6f f3773
* f3774 = ng_over_el_FL_2014; expected 0.022858998881229924
scalar f3774 = f3772/f3773
display "ng_over_el_FL_2014 = " %20.6f f3774
* f3775 = ng_GA_2014; expected 1943300000.0
quietly summarize value if role == "ng_GA_2014"
assert r(N) == 1
scalar f3775 = r(mean)
display "ng_GA_2014 = " %20.6f f3775
* f3776 = el_GA_2014; expected 6659500000.0
quietly summarize value if role == "el_GA_2014"
assert r(N) == 1
scalar f3776 = r(mean)
display "el_GA_2014 = " %20.6f f3776
* f3777 = ng_over_el_GA_2014; expected 0.2918086943464224
scalar f3777 = f3775/f3776
display "ng_over_el_GA_2014 = " %20.6f f3777
* f3778 = ng_HI_2014; expected 27700000.0
quietly summarize value if role == "ng_HI_2014"
assert r(N) == 1
scalar f3778 = r(mean)
display "ng_HI_2014 = " %20.6f f3778
* f3779 = el_HI_2014; expected 957100000.0
quietly summarize value if role == "el_HI_2014"
assert r(N) == 1
scalar f3779 = r(mean)
display "el_HI_2014 = " %20.6f f3779
* f3780 = ng_over_el_HI_2014; expected 0.02894159439974924
scalar f3780 = f3778/f3779
display "ng_over_el_HI_2014 = " %20.6f f3780
* f3781 = ng_IA_2014; expected 767300000.0
quietly summarize value if role == "ng_IA_2014"
assert r(N) == 1
scalar f3781 = r(mean)
display "ng_IA_2014 = " %20.6f f3781
* f3782 = el_IA_2014; expected 1610000000.0
quietly summarize value if role == "el_IA_2014"
assert r(N) == 1
scalar f3782 = r(mean)
display "el_IA_2014 = " %20.6f f3782
* f3783 = ng_over_el_IA_2014; expected 0.47658385093167704
scalar f3783 = f3781/f3782
display "ng_over_el_IA_2014 = " %20.6f f3783
* f3784 = ng_ID_2014; expected 210200000.0
quietly summarize value if role == "ng_ID_2014"
assert r(N) == 1
scalar f3784 = r(mean)
display "ng_ID_2014 = " %20.6f f3784
* f3785 = el_ID_2014; expected 791100000.0
quietly summarize value if role == "el_ID_2014"
assert r(N) == 1
scalar f3785 = r(mean)
display "el_ID_2014 = " %20.6f f3785
* f3786 = ng_over_el_ID_2014; expected 0.26570597901655924
scalar f3786 = f3784/f3785
display "ng_over_el_ID_2014 = " %20.6f f3786
* f3787 = ng_IL_2014; expected 4598100000.0
quietly summarize value if role == "ng_IL_2014"
assert r(N) == 1
scalar f3787 = r(mean)
display "ng_IL_2014 = " %20.6f f3787
* f3788 = el_IL_2014; expected 5481100000.0
quietly summarize value if role == "el_IL_2014"
assert r(N) == 1
scalar f3788 = r(mean)
display "el_IL_2014 = " %20.6f f3788
* f3789 = ng_over_el_IL_2014; expected 0.8389009505391254
scalar f3789 = f3787/f3788
display "ng_over_el_IL_2014 = " %20.6f f3789
* f3790 = ng_IN_2014; expected 1412900000.0
quietly summarize value if role == "ng_IN_2014"
assert r(N) == 1
scalar f3790 = r(mean)
display "ng_IN_2014 = " %20.6f f3790
* f3791 = el_IN_2014; expected 3861600000.0
quietly summarize value if role == "el_IN_2014"
assert r(N) == 1
scalar f3791 = r(mean)
display "el_IN_2014 = " %20.6f f3791
* f3792 = ng_over_el_IN_2014; expected 0.3658846074166149
scalar f3792 = f3790/f3791
display "ng_over_el_IN_2014 = " %20.6f f3792
* f3793 = ng_KS_2014; expected 753100000.0
quietly summarize value if role == "ng_KS_2014"
assert r(N) == 1
scalar f3793 = r(mean)
display "ng_KS_2014 = " %20.6f f3793
* f3794 = el_KS_2014; expected 1665600000.0
quietly summarize value if role == "el_KS_2014"
assert r(N) == 1
scalar f3794 = r(mean)
display "el_KS_2014 = " %20.6f f3794
* f3795 = ng_over_el_KS_2014; expected 0.45214937560038426
scalar f3795 = f3793/f3794
display "ng_over_el_KS_2014 = " %20.6f f3795
* f3796 = ng_KY_2014; expected 611600000.0
quietly summarize value if role == "ng_KY_2014"
assert r(N) == 1
scalar f3796 = r(mean)
display "ng_KY_2014 = " %20.6f f3796
* f3797 = el_KY_2014; expected 2785000000.0
quietly summarize value if role == "el_KY_2014"
assert r(N) == 1
scalar f3797 = r(mean)
display "el_KY_2014 = " %20.6f f3797
* f3798 = ng_over_el_KY_2014; expected 0.21960502692998204
scalar f3798 = f3796/f3797
display "ng_over_el_KY_2014 = " %20.6f f3798
* f3799 = ng_LA_2014; expected 484800000.0
quietly summarize value if role == "ng_LA_2014"
assert r(N) == 1
scalar f3799 = r(mean)
display "ng_LA_2014 = " %20.6f f3799
* f3800 = el_LA_2014; expected 3005500000.0
quietly summarize value if role == "el_LA_2014"
assert r(N) == 1
scalar f3800 = r(mean)
display "el_LA_2014 = " %20.6f f3800
* f3801 = ng_over_el_LA_2014; expected 0.16130427549492596
scalar f3801 = f3799/f3800
display "ng_over_el_LA_2014 = " %20.6f f3801
* f3802 = ng_MA_2014; expected 1840100000.0
quietly summarize value if role == "ng_MA_2014"
assert r(N) == 1
scalar f3802 = r(mean)
display "ng_MA_2014 = " %20.6f f3802
* f3803 = el_MA_2014; expected 3490600000.0
quietly summarize value if role == "el_MA_2014"
assert r(N) == 1
scalar f3803 = r(mean)
display "el_MA_2014 = " %20.6f f3803
* f3804 = ng_over_el_MA_2014; expected 0.5271586546725492
scalar f3804 = f3802/f3803
display "ng_over_el_MA_2014 = " %20.6f f3804
* f3805 = ng_MD_2014; expected 1105500000.0
quietly summarize value if role == "ng_MD_2014"
assert r(N) == 1
scalar f3805 = r(mean)
display "ng_MD_2014 = " %20.6f f3805
* f3806 = el_MD_2014; expected 3746100000.0
quietly summarize value if role == "el_MD_2014"
assert r(N) == 1
scalar f3806 = r(mean)
display "el_MD_2014 = " %20.6f f3806
* f3807 = ng_over_el_MD_2014; expected 0.29510691118763516
scalar f3807 = f3805/f3806
display "ng_over_el_MD_2014 = " %20.6f f3807
* f3808 = ng_ME_2014; expected 39800000.0
quietly summarize value if role == "ng_ME_2014"
assert r(N) == 1
scalar f3808 = r(mean)
display "ng_ME_2014 = " %20.6f f3808
* f3809 = el_ME_2014; expected 711800000.0
quietly summarize value if role == "el_ME_2014"
assert r(N) == 1
scalar f3809 = r(mean)
display "el_ME_2014 = " %20.6f f3809
* f3810 = ng_over_el_ME_2014; expected 0.05591458274796291
scalar f3810 = f3808/f3809
display "ng_over_el_ME_2014 = " %20.6f f3810
* f3811 = ng_MI_2014; expected 3309500000.0
quietly summarize value if role == "ng_MI_2014"
assert r(N) == 1
scalar f3811 = r(mean)
display "ng_MI_2014 = " %20.6f f3811
* f3812 = el_MI_2014; expected 4846500000.0
quietly summarize value if role == "el_MI_2014"
assert r(N) == 1
scalar f3812 = r(mean)
display "el_MI_2014 = " %20.6f f3812
* f3813 = ng_over_el_MI_2014; expected 0.68286392241824
scalar f3813 = f3811/f3812
display "ng_over_el_MI_2014 = " %20.6f f3813
* f3814 = ng_MN_2014; expected 1450300000.0
quietly summarize value if role == "ng_MN_2014"
assert r(N) == 1
scalar f3814 = r(mean)
display "ng_MN_2014 = " %20.6f f3814
* f3815 = el_MN_2014; expected 2737900000.0
quietly summarize value if role == "el_MN_2014"
assert r(N) == 1
scalar f3815 = r(mean)
display "el_MN_2014 = " %20.6f f3815
* f3816 = ng_over_el_MN_2014; expected 0.5297125534168523
scalar f3816 = f3814/f3815
display "ng_over_el_MN_2014 = " %20.6f f3816
* f3817 = ng_MO_2014; expected 1251000000.0
quietly summarize value if role == "ng_MO_2014"
assert r(N) == 1
scalar f3817 = r(mean)
display "ng_MO_2014 = " %20.6f f3817
* f3818 = el_MO_2014; expected 3807800000.0
quietly summarize value if role == "el_MO_2014"
assert r(N) == 1
scalar f3818 = r(mean)
display "el_MO_2014 = " %20.6f f3818
* f3819 = ng_over_el_MO_2014; expected 0.32853616261358265
scalar f3819 = f3817/f3818
display "ng_over_el_MO_2014 = " %20.6f f3819
* f3820 = ng_MS_2014; expected 268800000.0
quietly summarize value if role == "ng_MS_2014"
assert r(N) == 1
scalar f3820 = r(mean)
display "ng_MS_2014 = " %20.6f f3820
* f3821 = el_MS_2014; expected 2141300000.0
quietly summarize value if role == "el_MS_2014"
assert r(N) == 1
scalar f3821 = r(mean)
display "el_MS_2014 = " %20.6f f3821
* f3822 = ng_over_el_MS_2014; expected 0.12553121935272965
scalar f3822 = f3820/f3821
display "ng_over_el_MS_2014 = " %20.6f f3822
* f3823 = ng_MT_2014; expected 194800000.0
quietly summarize value if role == "ng_MT_2014"
assert r(N) == 1
scalar f3823 = r(mean)
display "ng_MT_2014 = " %20.6f f3823
* f3824 = el_MT_2014; expected 506000000.0
quietly summarize value if role == "el_MT_2014"
assert r(N) == 1
scalar f3824 = r(mean)
display "el_MT_2014 = " %20.6f f3824
* f3825 = ng_over_el_MT_2014; expected 0.3849802371541502
scalar f3825 = f3823/f3824
display "ng_over_el_MT_2014 = " %20.6f f3825
* f3826 = ng_NC_2014; expected 893100000.0
quietly summarize value if role == "ng_NC_2014"
assert r(N) == 1
scalar f3826 = r(mean)
display "ng_NC_2014 = " %20.6f f3826
* f3827 = el_NC_2014; expected 6511400000.0
quietly summarize value if role == "el_NC_2014"
assert r(N) == 1
scalar f3827 = r(mean)
display "el_NC_2014 = " %20.6f f3827
* f3828 = ng_over_el_NC_2014; expected 0.13715944343766318
scalar f3828 = f3826/f3827
display "ng_over_el_NC_2014 = " %20.6f f3828
* f3829 = ng_ND_2014; expected 110800000.0
quietly summarize value if role == "ng_ND_2014"
assert r(N) == 1
scalar f3829 = r(mean)
display "ng_ND_2014 = " %20.6f f3829
* f3830 = el_ND_2014; expected 490100000.0
quietly summarize value if role == "el_ND_2014"
assert r(N) == 1
scalar f3830 = r(mean)
display "el_ND_2014 = " %20.6f f3830
* f3831 = ng_over_el_ND_2014; expected 0.22607631095694755
scalar f3831 = f3829/f3830
display "ng_over_el_ND_2014 = " %20.6f f3831
* f3832 = ng_NE_2014; expected 369600000.0
quietly summarize value if role == "ng_NE_2014"
assert r(N) == 1
scalar f3832 = r(mean)
display "ng_NE_2014 = " %20.6f f3832
* f3833 = el_NE_2014; expected 1043000000.0
quietly summarize value if role == "el_NE_2014"
assert r(N) == 1
scalar f3833 = r(mean)
display "el_NE_2014 = " %20.6f f3833
* f3834 = ng_over_el_NE_2014; expected 0.35436241610738256
scalar f3834 = f3832/f3833
display "ng_over_el_NE_2014 = " %20.6f f3834
* f3835 = ng_NH_2014; expected 126200000.0
quietly summarize value if role == "ng_NH_2014"
assert r(N) == 1
scalar f3835 = r(mean)
display "ng_NH_2014 = " %20.6f f3835
* f3836 = el_NH_2014; expected 790700000.0
quietly summarize value if role == "el_NH_2014"
assert r(N) == 1
scalar f3836 = r(mean)
display "el_NH_2014 = " %20.6f f3836
* f3837 = ng_over_el_NH_2014; expected 0.1596054129252561
scalar f3837 = f3835/f3836
display "ng_over_el_NH_2014 = " %20.6f f3837
* f3838 = ng_NJ_2014; expected 2400600000.0
quietly summarize value if role == "ng_NJ_2014"
assert r(N) == 1
scalar f3838 = r(mean)
display "ng_NJ_2014 = " %20.6f f3838
* f3839 = el_NJ_2014; expected 4400200000.0
quietly summarize value if role == "el_NJ_2014"
assert r(N) == 1
scalar f3839 = r(mean)
display "el_NJ_2014 = " %20.6f f3839
* f3840 = ng_over_el_NJ_2014; expected 0.545566110631335
scalar f3840 = f3838/f3839
display "ng_over_el_NJ_2014 = " %20.6f f3840
* f3841 = ng_NM_2014; expected 327900000.0
quietly summarize value if role == "ng_NM_2014"
assert r(N) == 1
scalar f3841 = r(mean)
display "ng_NM_2014 = " %20.6f f3841
* f3842 = el_NM_2014; expected 812000000.0
quietly summarize value if role == "el_NM_2014"
assert r(N) == 1
scalar f3842 = r(mean)
display "el_NM_2014 = " %20.6f f3842
* f3843 = ng_over_el_NM_2014; expected 0.4038177339901478
scalar f3843 = f3841/f3842
display "ng_over_el_NM_2014 = " %20.6f f3843
* f3844 = ng_NV_2014; expected 401900000.0
quietly summarize value if role == "ng_NV_2014"
assert r(N) == 1
scalar f3844 = r(mean)
display "ng_NV_2014 = " %20.6f f3844
* f3845 = el_NV_2014; expected 1541100000.0
quietly summarize value if role == "el_NV_2014"
assert r(N) == 1
scalar f3845 = r(mean)
display "el_NV_2014 = " %20.6f f3845
* f3846 = ng_over_el_NV_2014; expected 0.2607877490104471
scalar f3846 = f3844/f3845
display "ng_over_el_NV_2014 = " %20.6f f3846
* f3847 = ng_NY_2014; expected 5747200000.0
quietly summarize value if role == "ng_NY_2014"
assert r(N) == 1
scalar f3847 = r(mean)
display "ng_NY_2014 = " %20.6f f3847
* f3848 = el_NY_2014; expected 10031300000.0
quietly summarize value if role == "el_NY_2014"
assert r(N) == 1
scalar f3848 = r(mean)
display "el_NY_2014 = " %20.6f f3848
* f3849 = ng_over_el_NY_2014; expected 0.5729267393059723
scalar f3849 = f3847/f3848
display "ng_over_el_NY_2014 = " %20.6f f3849
* f3850 = ng_OH_2014; expected 3257000000.0
quietly summarize value if role == "ng_OH_2014"
assert r(N) == 1
scalar f3850 = r(mean)
display "ng_OH_2014 = " %20.6f f3850
* f3851 = el_OH_2014; expected 6598200000.0
quietly summarize value if role == "el_OH_2014"
assert r(N) == 1
scalar f3851 = r(mean)
display "el_OH_2014 = " %20.6f f3851
* f3852 = ng_over_el_OH_2014; expected 0.4936194719772059
scalar f3852 = f3850/f3851
display "ng_over_el_OH_2014 = " %20.6f f3852
* f3853 = ng_OK_2014; expected 697400000.0
quietly summarize value if role == "ng_OK_2014"
assert r(N) == 1
scalar f3853 = r(mean)
display "ng_OK_2014 = " %20.6f f3853
* f3854 = el_OK_2014; expected 2343200000.0
quietly summarize value if role == "el_OK_2014"
assert r(N) == 1
scalar f3854 = r(mean)
display "el_OK_2014 = " %20.6f f3854
* f3855 = ng_over_el_OK_2014; expected 0.29762717651075454
scalar f3855 = f3853/f3854
display "ng_over_el_OK_2014 = " %20.6f f3855
* f3856 = ng_OR_2014; expected 482700000.0
quietly summarize value if role == "ng_OR_2014"
assert r(N) == 1
scalar f3856 = r(mean)
display "ng_OR_2014 = " %20.6f f3856
* f3857 = el_OR_2014; expected 1948700000.0
quietly summarize value if role == "el_OR_2014"
assert r(N) == 1
scalar f3857 = r(mean)
display "el_OR_2014 = " %20.6f f3857
* f3858 = ng_over_el_OR_2014; expected 0.24770359726997485
scalar f3858 = f3856/f3857
display "ng_over_el_OR_2014 = " %20.6f f3858
* f3859 = ng_PA_2014; expected 2999200000.0
quietly summarize value if role == "ng_PA_2014"
assert r(N) == 1
scalar f3859 = r(mean)
display "ng_PA_2014 = " %20.6f f3859
* f3860 = el_PA_2014; expected 7217800000.0
quietly summarize value if role == "el_PA_2014"
assert r(N) == 1
scalar f3860 = r(mean)
display "el_PA_2014 = " %20.6f f3860
* f3861 = ng_over_el_PA_2014; expected 0.41552827731441716
scalar f3861 = f3859/f3860
display "ng_over_el_PA_2014 = " %20.6f f3861
* f3862 = ng_RI_2014; expected 298600000.0
quietly summarize value if role == "ng_RI_2014"
assert r(N) == 1
scalar f3862 = r(mean)
display "ng_RI_2014 = " %20.6f f3862
* f3863 = el_RI_2014; expected 527100000.0
quietly summarize value if role == "el_RI_2014"
assert r(N) == 1
scalar f3863 = r(mean)
display "el_RI_2014 = " %20.6f f3863
* f3864 = ng_over_el_RI_2014; expected 0.5664959210775944
scalar f3864 = f3862/f3863
display "ng_over_el_RI_2014 = " %20.6f f3864
* f3865 = ng_SC_2014; expected 403600000.0
quietly summarize value if role == "ng_SC_2014"
assert r(N) == 1
scalar f3865 = r(mean)
display "ng_SC_2014 = " %20.6f f3865
* f3866 = el_SC_2014; expected 3824300000.0
quietly summarize value if role == "el_SC_2014"
assert r(N) == 1
scalar f3866 = r(mean)
display "el_SC_2014 = " %20.6f f3866
* f3867 = ng_over_el_SC_2014; expected 0.10553565358366238
scalar f3867 = f3865/f3866
display "ng_over_el_SC_2014 = " %20.6f f3867
* f3868 = ng_SD_2014; expected 131800000.0
quietly summarize value if role == "ng_SD_2014"
assert r(N) == 1
scalar f3868 = r(mean)
display "ng_SD_2014 = " %20.6f f3868
* f3869 = el_SD_2014; expected 505300000.0
quietly summarize value if role == "el_SD_2014"
assert r(N) == 1
scalar f3869 = r(mean)
display "el_SD_2014 = " %20.6f f3869
* f3870 = ng_over_el_SD_2014; expected 0.260835147437166
scalar f3870 = f3868/f3869
display "ng_over_el_SD_2014 = " %20.6f f3870
* f3871 = ng_TN_2014; expected 794100000.0
quietly summarize value if role == "ng_TN_2014"
assert r(N) == 1
scalar f3871 = r(mean)
display "ng_TN_2014 = " %20.6f f3871
* f3872 = el_TN_2014; expected 4392000000.0
quietly summarize value if role == "el_TN_2014"
assert r(N) == 1
scalar f3872 = r(mean)
display "el_TN_2014 = " %20.6f f3872
* f3873 = ng_over_el_TN_2014; expected 0.18080601092896176
scalar f3873 = f3871/f3872
display "ng_over_el_TN_2014 = " %20.6f f3873
* f3874 = ng_TX_2014; expected 2617200000.0
quietly summarize value if role == "ng_TX_2014"
assert r(N) == 1
scalar f3874 = r(mean)
display "ng_TX_2014 = " %20.6f f3874
* f3875 = el_TX_2014; expected 16715800000.0
quietly summarize value if role == "el_TX_2014"
assert r(N) == 1
scalar f3875 = r(mean)
display "el_TX_2014 = " %20.6f f3875
* f3876 = ng_over_el_TX_2014; expected 0.1565704303712655
scalar f3876 = f3874/f3875
display "ng_over_el_TX_2014 = " %20.6f f3876
* f3877 = ng_UT_2014; expected 592100000.0
quietly summarize value if role == "ng_UT_2014"
assert r(N) == 1
scalar f3877 = r(mean)
display "ng_UT_2014 = " %20.6f f3877
* f3878 = el_UT_2014; expected 954200000.0
quietly summarize value if role == "el_UT_2014"
assert r(N) == 1
scalar f3878 = r(mean)
display "el_UT_2014 = " %20.6f f3878
* f3879 = ng_over_el_UT_2014; expected 0.6205198071683086
scalar f3879 = f3877/f3878
display "ng_over_el_UT_2014 = " %20.6f f3879
* f3880 = ng_VA_2014; expected 1120300000.0
quietly summarize value if role == "ng_VA_2014"
assert r(N) == 1
scalar f3880 = r(mean)
display "ng_VA_2014 = " %20.6f f3880
* f3881 = el_VA_2014; expected 5155300000.0
quietly summarize value if role == "el_VA_2014"
assert r(N) == 1
scalar f3881 = r(mean)
display "el_VA_2014 = " %20.6f f3881
* f3882 = ng_over_el_VA_2014; expected 0.2173103408143076
scalar f3882 = f3880/f3881
display "ng_over_el_VA_2014 = " %20.6f f3882
* f3883 = ng_VT_2014; expected 56200000.0
quietly summarize value if role == "ng_VT_2014"
assert r(N) == 1
scalar f3883 = r(mean)
display "ng_VT_2014 = " %20.6f f3883
* f3884 = el_VT_2014; expected 370700000.0
quietly summarize value if role == "el_VT_2014"
assert r(N) == 1
scalar f3884 = r(mean)
display "el_VT_2014 = " %20.6f f3884
* f3885 = ng_over_el_VT_2014; expected 0.1516050714863771
scalar f3885 = f3883/f3884
display "ng_over_el_VT_2014 = " %20.6f f3885
* f3886 = ng_WA_2014; expected 834000000.0
quietly summarize value if role == "ng_WA_2014"
assert r(N) == 1
scalar f3886 = r(mean)
display "ng_WA_2014 = " %20.6f f3886
* f3887 = el_WA_2014; expected 3040600000.0
quietly summarize value if role == "el_WA_2014"
assert r(N) == 1
scalar f3887 = r(mean)
display "el_WA_2014 = " %20.6f f3887
* f3888 = ng_over_el_WA_2014; expected 0.27428796947970796
scalar f3888 = f3886/f3887
display "ng_over_el_WA_2014 = " %20.6f f3888
* f3889 = ng_WI_2014; expected 1582300000.0
quietly summarize value if role == "ng_WI_2014"
assert r(N) == 1
scalar f3889 = r(mean)
display "ng_WI_2014 = " %20.6f f3889
* f3890 = el_WI_2014; expected 2996200000.0
quietly summarize value if role == "el_WI_2014"
assert r(N) == 1
scalar f3890 = r(mean)
display "el_WI_2014 = " %20.6f f3890
* f3891 = ng_over_el_WI_2014; expected 0.5281022628662974
scalar f3891 = f3889/f3890
display "ng_over_el_WI_2014 = " %20.6f f3891
* f3892 = ng_WV_2014; expected 288500000.0
quietly summarize value if role == "ng_WV_2014"
assert r(N) == 1
scalar f3892 = r(mean)
display "ng_WV_2014 = " %20.6f f3892
* f3893 = el_WV_2014; expected 1119700000.0
quietly summarize value if role == "el_WV_2014"
assert r(N) == 1
scalar f3893 = r(mean)
display "el_WV_2014 = " %20.6f f3893
* f3894 = ng_over_el_WV_2014; expected 0.2576583013307136
scalar f3894 = f3892/f3893
display "ng_over_el_WV_2014 = " %20.6f f3894
* f3895 = ng_WY_2014; expected 123900000.0
quietly summarize value if role == "ng_WY_2014"
assert r(N) == 1
scalar f3895 = r(mean)
display "ng_WY_2014 = " %20.6f f3895
* f3896 = el_WY_2014; expected 288900000.0
quietly summarize value if role == "el_WY_2014"
assert r(N) == 1
scalar f3896 = r(mean)
display "el_WY_2014 = " %20.6f f3896
* f3897 = ng_over_el_WY_2014; expected 0.4288681204569055
scalar f3897 = f3895/f3896
display "ng_over_el_WY_2014 = " %20.6f f3897
* f3898 = ng_US_2014; expected 55735100000.0
quietly summarize value if role == "ng_US_2014"
assert r(N) == 1
scalar f3898 = r(mean)
display "ng_US_2014 = " %20.6f f3898
* f3899 = el_US_2014; expected 176178000000.0
quietly summarize value if role == "el_US_2014"
assert r(N) == 1
scalar f3899 = r(mean)
display "el_US_2014 = " %20.6f f3899
* f3900 = ng_over_el_US_2014; expected 0.3163567528295247
scalar f3900 = f3898/f3899
display "ng_over_el_US_2014 = " %20.6f f3900
* f3901 = ng_AK_2015; expected 179100000.0
quietly summarize value if role == "ng_AK_2015"
assert r(N) == 1
scalar f3901 = r(mean)
display "ng_AK_2015 = " %20.6f f3901
* f3902 = el_AK_2015; expected 405300000.0
quietly summarize value if role == "el_AK_2015"
assert r(N) == 1
scalar f3902 = r(mean)
display "el_AK_2015 = " %20.6f f3902
* f3903 = ng_over_el_AK_2015; expected 0.44189489267209475
scalar f3903 = f3901/f3902
display "ng_over_el_AK_2015 = " %20.6f f3903
* f3904 = ng_AL_2015; expected 462800000.0
quietly summarize value if role == "ng_AL_2015"
assert r(N) == 1
scalar f3904 = r(mean)
display "ng_AL_2015 = " %20.6f f3904
* f3905 = el_AL_2015; expected 3731800000.0
quietly summarize value if role == "el_AL_2015"
assert r(N) == 1
scalar f3905 = r(mean)
display "el_AL_2015 = " %20.6f f3905
* f3906 = ng_over_el_AL_2015; expected 0.12401522053700627
scalar f3906 = f3904/f3905
display "ng_over_el_AL_2015 = " %20.6f f3906
* f3907 = ng_AR_2015; expected 382700000.0
quietly summarize value if role == "ng_AR_2015"
assert r(N) == 1
scalar f3907 = r(mean)
display "ng_AR_2015 = " %20.6f f3907
* f3908 = el_AR_2015; expected 1794300000.0
quietly summarize value if role == "el_AR_2015"
assert r(N) == 1
scalar f3908 = r(mean)
display "el_AR_2015 = " %20.6f f3908
* f3909 = ng_over_el_AR_2015; expected 0.21328651841943932
scalar f3909 = f3907/f3908
display "ng_over_el_AR_2015 = " %20.6f f3909
* f3910 = ng_AZ_2015; expected 588200000.0
quietly summarize value if role == "ng_AZ_2015"
assert r(N) == 1
scalar f3910 = r(mean)
display "ng_AZ_2015 = " %20.6f f3910
* f3911 = el_AZ_2015; expected 4023300000.0
quietly summarize value if role == "el_AZ_2015"
assert r(N) == 1
scalar f3911 = r(mean)
display "el_AZ_2015 = " %20.6f f3911
* f3912 = ng_over_el_AZ_2015; expected 0.1461983943528944
scalar f3912 = f3910/f3911
display "ng_over_el_AZ_2015 = " %20.6f f3912
* f3913 = ng_CA_2015; expected 4569400000.0
quietly summarize value if role == "ng_CA_2015"
assert r(N) == 1
scalar f3913 = r(mean)
display "ng_CA_2015 = " %20.6f f3913
* f3914 = el_CA_2015; expected 15187800000.0
quietly summarize value if role == "el_CA_2015"
assert r(N) == 1
scalar f3914 = r(mean)
display "el_CA_2015 = " %20.6f f3914
* f3915 = ng_over_el_CA_2015; expected 0.3008599007097802
scalar f3915 = f3913/f3914
display "ng_over_el_CA_2015 = " %20.6f f3915
* f3916 = ng_CO_2015; expected 1012000000.0
quietly summarize value if role == "ng_CO_2015"
assert r(N) == 1
scalar f3916 = r(mean)
display "ng_CO_2015 = " %20.6f f3916
* f3917 = el_CO_2015; expected 2228000000.0
quietly summarize value if role == "el_CO_2015"
assert r(N) == 1
scalar f3917 = r(mean)
display "el_CO_2015 = " %20.6f f3917
* f3918 = ng_over_el_CO_2015; expected 0.4542190305206463
scalar f3918 = f3916/f3917
display "ng_over_el_CO_2015 = " %20.6f f3918
* f3919 = ng_CT_2015; expected 637200000.0
quietly summarize value if role == "ng_CT_2015"
assert r(N) == 1
scalar f3919 = r(mean)
display "ng_CT_2015 = " %20.6f f3919
* f3920 = el_CT_2015; expected 2699300000.0
quietly summarize value if role == "el_CT_2015"
assert r(N) == 1
scalar f3920 = r(mean)
display "el_CT_2015 = " %20.6f f3920
* f3921 = ng_over_el_CT_2015; expected 0.23606120105212464
scalar f3921 = f3919/f3920
display "ng_over_el_CT_2015 = " %20.6f f3921
* f3922 = ng_DC_2015; expected 161700000.0
quietly summarize value if role == "ng_DC_2015"
assert r(N) == 1
scalar f3922 = r(mean)
display "ng_DC_2015 = " %20.6f f3922
* f3923 = el_DC_2015; expected 324300000.0
quietly summarize value if role == "el_DC_2015"
assert r(N) == 1
scalar f3923 = r(mean)
display "el_DC_2015 = " %20.6f f3923
* f3924 = ng_over_el_DC_2015; expected 0.49861239592969475
scalar f3924 = f3922/f3923
display "ng_over_el_DC_2015 = " %20.6f f3924
* f3925 = ng_DE_2015; expected 142100000.0
quietly summarize value if role == "ng_DE_2015"
assert r(N) == 1
scalar f3925 = r(mean)
display "ng_DE_2015 = " %20.6f f3925
* f3926 = el_DE_2015; expected 650800000.0
quietly summarize value if role == "el_DE_2015"
assert r(N) == 1
scalar f3926 = r(mean)
display "el_DE_2015 = " %20.6f f3926
* f3927 = ng_over_el_DE_2015; expected 0.21834665027658268
scalar f3927 = f3925/f3926
display "ng_over_el_DE_2015 = " %20.6f f3927
* f3928 = ng_FL_2015; expected 298000000.0
quietly summarize value if role == "ng_FL_2015"
assert r(N) == 1
scalar f3928 = r(mean)
display "ng_FL_2015 = " %20.6f f3928
* f3929 = el_FL_2015; expected 14216600000.0
quietly summarize value if role == "el_FL_2015"
assert r(N) == 1
scalar f3929 = r(mean)
display "el_FL_2015 = " %20.6f f3929
* f3930 = ng_over_el_FL_2015; expected 0.020961411307907657
scalar f3930 = f3928/f3929
display "ng_over_el_FL_2015 = " %20.6f f3930
* f3931 = ng_GA_2015; expected 1725600000.0
quietly summarize value if role == "ng_GA_2015"
assert r(N) == 1
scalar f3931 = r(mean)
display "ng_GA_2015 = " %20.6f f3931
* f3932 = el_GA_2015; expected 6511200000.0
quietly summarize value if role == "el_GA_2015"
assert r(N) == 1
scalar f3932 = r(mean)
display "el_GA_2015 = " %20.6f f3932
* f3933 = ng_over_el_GA_2015; expected 0.26502027276078144
scalar f3933 = f3931/f3932
display "ng_over_el_GA_2015 = " %20.6f f3933
* f3934 = ng_HI_2015; expected 22900000.0
quietly summarize value if role == "ng_HI_2015"
assert r(N) == 1
scalar f3934 = r(mean)
display "ng_HI_2015 = " %20.6f f3934
* f3935 = el_HI_2015; expected 781900000.0
quietly summarize value if role == "el_HI_2015"
assert r(N) == 1
scalar f3935 = r(mean)
display "el_HI_2015 = " %20.6f f3935
* f3936 = ng_over_el_HI_2015; expected 0.02928763268960225
scalar f3936 = f3934/f3935
display "ng_over_el_HI_2015 = " %20.6f f3936
* f3937 = ng_IA_2015; expected 533900000.0
quietly summarize value if role == "ng_IA_2015"
assert r(N) == 1
scalar f3937 = r(mean)
display "ng_IA_2015 = " %20.6f f3937
* f3938 = el_IA_2015; expected 1604000000.0
quietly summarize value if role == "el_IA_2015"
assert r(N) == 1
scalar f3938 = r(mean)
display "el_IA_2015 = " %20.6f f3938
* f3939 = ng_over_el_IA_2015; expected 0.33285536159601
scalar f3939 = f3937/f3938
display "ng_over_el_IA_2015 = " %20.6f f3939
* f3940 = ng_ID_2015; expected 201700000.0
quietly summarize value if role == "ng_ID_2015"
assert r(N) == 1
scalar f3940 = r(mean)
display "ng_ID_2015 = " %20.6f f3940
* f3941 = el_ID_2015; expected 799700000.0
quietly summarize value if role == "el_ID_2015"
assert r(N) == 1
scalar f3941 = r(mean)
display "el_ID_2015 = " %20.6f f3941
* f3942 = ng_over_el_ID_2015; expected 0.25221958234337877
scalar f3942 = f3940/f3941
display "ng_over_el_ID_2015 = " %20.6f f3942
* f3943 = ng_IL_2015; expected 3195000000.0
quietly summarize value if role == "ng_IL_2015"
assert r(N) == 1
scalar f3943 = r(mean)
display "ng_IL_2015 = " %20.6f f3943
* f3944 = el_IL_2015; expected 5581100000.0
quietly summarize value if role == "el_IL_2015"
assert r(N) == 1
scalar f3944 = r(mean)
display "el_IL_2015 = " %20.6f f3944
* f3945 = ng_over_el_IL_2015; expected 0.5724677930873842
scalar f3945 = f3943/f3944
display "ng_over_el_IL_2015 = " %20.6f f3945
* f3946 = ng_IN_2015; expected 1186800000.0
quietly summarize value if role == "ng_IN_2015"
assert r(N) == 1
scalar f3946 = r(mean)
display "ng_IN_2015 = " %20.6f f3946
* f3947 = el_IN_2015; expected 3753100000.0
quietly summarize value if role == "el_IN_2015"
assert r(N) == 1
scalar f3947 = r(mean)
display "el_IN_2015 = " %20.6f f3947
* f3948 = ng_over_el_IN_2015; expected 0.31621859263009244
scalar f3948 = f3946/f3947
display "ng_over_el_IN_2015 = " %20.6f f3948
* f3949 = ng_KS_2015; expected 593800000.0
quietly summarize value if role == "ng_KS_2015"
assert r(N) == 1
scalar f3949 = r(mean)
display "ng_KS_2015 = " %20.6f f3949
* f3950 = el_KS_2015; expected 1634600000.0
quietly summarize value if role == "el_KS_2015"
assert r(N) == 1
scalar f3950 = r(mean)
display "el_KS_2015 = " %20.6f f3950
* f3951 = ng_over_el_KS_2015; expected 0.3632693013581304
scalar f3951 = f3949/f3950
display "ng_over_el_KS_2015 = " %20.6f f3951
* f3952 = ng_KY_2015; expected 537300000.0
quietly summarize value if role == "ng_KY_2015"
assert r(N) == 1
scalar f3952 = r(mean)
display "ng_KY_2015 = " %20.6f f3952
* f3953 = el_KY_2015; expected 2680300000.0
quietly summarize value if role == "el_KY_2015"
assert r(N) == 1
scalar f3953 = r(mean)
display "el_KY_2015 = " %20.6f f3953
* f3954 = ng_over_el_KY_2015; expected 0.20046263477968884
scalar f3954 = f3952/f3953
display "ng_over_el_KY_2015 = " %20.6f f3954
* f3955 = ng_LA_2015; expected 397000000.0
quietly summarize value if role == "ng_LA_2015"
assert r(N) == 1
scalar f3955 = r(mean)
display "ng_LA_2015 = " %20.6f f3955
* f3956 = el_LA_2015; expected 2943600000.0
quietly summarize value if role == "el_LA_2015"
assert r(N) == 1
scalar f3956 = r(mean)
display "el_LA_2015 = " %20.6f f3956
* f3957 = ng_over_el_LA_2015; expected 0.13486886805272455
scalar f3957 = f3955/f3956
display "ng_over_el_LA_2015 = " %20.6f f3957
* f3958 = ng_MA_2015; expected 1649100000.0
quietly summarize value if role == "ng_MA_2015"
assert r(N) == 1
scalar f3958 = r(mean)
display "ng_MA_2015 = " %20.6f f3958
* f3959 = el_MA_2015; expected 4000000000.0
quietly summarize value if role == "el_MA_2015"
assert r(N) == 1
scalar f3959 = r(mean)
display "el_MA_2015 = " %20.6f f3959
* f3960 = ng_over_el_MA_2015; expected 0.412275
scalar f3960 = f3958/f3959
display "ng_over_el_MA_2015 = " %20.6f f3960
* f3961 = ng_MD_2015; expected 996800000.0
quietly summarize value if role == "ng_MD_2015"
assert r(N) == 1
scalar f3961 = r(mean)
display "ng_MD_2015 = " %20.6f f3961
* f3962 = el_MD_2015; expected 3786900000.0
quietly summarize value if role == "el_MD_2015"
assert r(N) == 1
scalar f3962 = r(mean)
display "el_MD_2015 = " %20.6f f3962
* f3963 = ng_over_el_MD_2015; expected 0.2632232168792416
scalar f3963 = f3961/f3962
display "ng_over_el_MD_2015 = " %20.6f f3963
* f3964 = ng_ME_2015; expected 45300000.0
quietly summarize value if role == "ng_ME_2015"
assert r(N) == 1
scalar f3964 = r(mean)
display "ng_ME_2015 = " %20.6f f3964
* f3965 = el_ME_2015; expected 727900000.0
quietly summarize value if role == "el_ME_2015"
assert r(N) == 1
scalar f3965 = r(mean)
display "el_ME_2015 = " %20.6f f3965
* f3966 = ng_over_el_ME_2015; expected 0.06223382332738014
scalar f3966 = f3964/f3965
display "ng_over_el_ME_2015 = " %20.6f f3966
* f3967 = ng_MI_2015; expected 2749600000.0
quietly summarize value if role == "ng_MI_2015"
assert r(N) == 1
scalar f3967 = r(mean)
display "ng_MI_2015 = " %20.6f f3967
* f3968 = el_MI_2015; expected 4810800000.0
quietly summarize value if role == "el_MI_2015"
assert r(N) == 1
scalar f3968 = r(mean)
display "el_MI_2015 = " %20.6f f3968
* f3969 = ng_over_el_MI_2015; expected 0.5715473517918018
scalar f3969 = f3967/f3968
display "ng_over_el_MI_2015 = " %20.6f f3969
* f3970 = ng_MN_2015; expected 1033600000.0
quietly summarize value if role == "ng_MN_2015"
assert r(N) == 1
scalar f3970 = r(mean)
display "ng_MN_2015 = " %20.6f f3970
* f3971 = el_MN_2015; expected 2630700000.0
quietly summarize value if role == "el_MN_2015"
assert r(N) == 1
scalar f3971 = r(mean)
display "el_MN_2015 = " %20.6f f3971
* f3972 = ng_over_el_MN_2015; expected 0.3928992283422663
scalar f3972 = f3970/f3971
display "ng_over_el_MN_2015 = " %20.6f f3972
* f3973 = ng_MO_2015; expected 1107800000.0
quietly summarize value if role == "ng_MO_2015"
assert r(N) == 1
scalar f3973 = r(mean)
display "ng_MO_2015 = " %20.6f f3973
* f3974 = el_MO_2015; expected 3800000000.0
quietly summarize value if role == "el_MO_2015"
assert r(N) == 1
scalar f3974 = r(mean)
display "el_MO_2015 = " %20.6f f3974
* f3975 = ng_over_el_MO_2015; expected 0.2915263157894737
scalar f3975 = f3973/f3974
display "ng_over_el_MO_2015 = " %20.6f f3975
* f3976 = ng_MS_2015; expected 225500000.0
quietly summarize value if role == "ng_MS_2015"
assert r(N) == 1
scalar f3976 = r(mean)
display "ng_MS_2015 = " %20.6f f3976
* f3977 = el_MS_2015; expected 2092200000.0
quietly summarize value if role == "el_MS_2015"
assert r(N) == 1
scalar f3977 = r(mean)
display "el_MS_2015 = " %20.6f f3977
* f3978 = ng_over_el_MS_2015; expected 0.10778128286014721
scalar f3978 = f3976/f3977
display "ng_over_el_MS_2015 = " %20.6f f3978
* f3979 = ng_MT_2015; expected 155300000.0
quietly summarize value if role == "ng_MT_2015"
assert r(N) == 1
scalar f3979 = r(mean)
display "ng_MT_2015 = " %20.6f f3979
* f3980 = el_MT_2015; expected 525000000.0
quietly summarize value if role == "el_MT_2015"
assert r(N) == 1
scalar f3980 = r(mean)
display "el_MT_2015 = " %20.6f f3980
* f3981 = ng_over_el_MT_2015; expected 0.2958095238095238
scalar f3981 = f3979/f3980
display "ng_over_el_MT_2015 = " %20.6f f3981
* f3982 = ng_NC_2015; expected 746500000.0
quietly summarize value if role == "ng_NC_2015"
assert r(N) == 1
scalar f3982 = r(mean)
display "ng_NC_2015 = " %20.6f f3982
* f3983 = el_NC_2015; expected 6531800000.0
quietly summarize value if role == "el_NC_2015"
assert r(N) == 1
scalar f3983 = r(mean)
display "el_NC_2015 = " %20.6f f3983
* f3984 = ng_over_el_NC_2015; expected 0.11428702654704676
scalar f3984 = f3982/f3983
display "ng_over_el_NC_2015 = " %20.6f f3984
* f3985 = ng_ND_2015; expected 86000000.0
quietly summarize value if role == "ng_ND_2015"
assert r(N) == 1
scalar f3985 = r(mean)
display "ng_ND_2015 = " %20.6f f3985
* f3986 = el_ND_2015; expected 467900000.0
quietly summarize value if role == "el_ND_2015"
assert r(N) == 1
scalar f3986 = r(mean)
display "el_ND_2015 = " %20.6f f3986
* f3987 = ng_over_el_ND_2015; expected 0.1837999572558239
scalar f3987 = f3985/f3986
display "ng_over_el_ND_2015 = " %20.6f f3987
* f3988 = ng_NE_2015; expected 307100000.0
quietly summarize value if role == "ng_NE_2015"
assert r(N) == 1
scalar f3988 = r(mean)
display "ng_NE_2015 = " %20.6f f3988
* f3989 = el_NE_2015; expected 1010500000.0
quietly summarize value if role == "el_NE_2015"
assert r(N) == 1
scalar f3989 = r(mean)
display "el_NE_2015 = " %20.6f f3989
* f3990 = ng_over_el_NE_2015; expected 0.30390895596239487
scalar f3990 = f3988/f3989
display "ng_over_el_NE_2015 = " %20.6f f3990
* f3991 = ng_NH_2015; expected 126900000.0
quietly summarize value if role == "ng_NH_2015"
assert r(N) == 1
scalar f3991 = r(mean)
display "ng_NH_2015 = " %20.6f f3991
* f3992 = el_NH_2015; expected 837500000.0
quietly summarize value if role == "el_NH_2015"
assert r(N) == 1
scalar f3992 = r(mean)
display "el_NH_2015 = " %20.6f f3992
* f3993 = ng_over_el_NH_2015; expected 0.1515223880597015
scalar f3993 = f3991/f3992
display "ng_over_el_NH_2015 = " %20.6f f3993
* f3994 = ng_NJ_2015; expected 1972700000.0
quietly summarize value if role == "ng_NJ_2015"
assert r(N) == 1
scalar f3994 = r(mean)
display "ng_NJ_2015 = " %20.6f f3994
* f3995 = el_NJ_2015; expected 4607300000.0
quietly summarize value if role == "el_NJ_2015"
assert r(N) == 1
scalar f3995 = r(mean)
display "el_NJ_2015 = " %20.6f f3995
* f3996 = ng_over_el_NJ_2015; expected 0.42816834154493955
scalar f3996 = f3994/f3995
display "ng_over_el_NJ_2015 = " %20.6f f3996
* f3997 = ng_NM_2015; expected 285900000.0
quietly summarize value if role == "ng_NM_2015"
assert r(N) == 1
scalar f3997 = r(mean)
display "ng_NM_2015 = " %20.6f f3997
* f3998 = el_NM_2015; expected 828200000.0
quietly summarize value if role == "el_NM_2015"
assert r(N) == 1
scalar f3998 = r(mean)
display "el_NM_2015 = " %20.6f f3998
* f3999 = ng_over_el_NM_2015; expected 0.34520647186669884
scalar f3999 = f3997/f3998
display "ng_over_el_NM_2015 = " %20.6f f3999
* f4000 = ng_NV_2015; expected 437700000.0
quietly summarize value if role == "ng_NV_2015"
assert r(N) == 1
scalar f4000 = r(mean)
display "ng_NV_2015 = " %20.6f f4000
* f4001 = el_NV_2015; expected 1574100000.0
quietly summarize value if role == "el_NV_2015"
assert r(N) == 1
scalar f4001 = r(mean)
display "el_NV_2015 = " %20.6f f4001
* f4002 = ng_over_el_NV_2015; expected 0.278063655422146
scalar f4002 = f4000/f4001
display "ng_over_el_NV_2015 = " %20.6f f4002
* f4003 = ng_NY_2015; expected 5064300000.0
quietly summarize value if role == "ng_NY_2015"
assert r(N) == 1
scalar f4003 = r(mean)
display "ng_NY_2015 = " %20.6f f4003
* f4004 = el_NY_2015; expected 9456200000.0
quietly summarize value if role == "el_NY_2015"
assert r(N) == 1
scalar f4004 = r(mean)
display "el_NY_2015 = " %20.6f f4004
* f4005 = ng_over_el_NY_2015; expected 0.5355533935407457
scalar f4005 = f4003/f4004
display "ng_over_el_NY_2015 = " %20.6f f4005
* f4006 = ng_OH_2015; expected 2713300000.0
quietly summarize value if role == "ng_OH_2015"
assert r(N) == 1
scalar f4006 = r(mean)
display "ng_OH_2015 = " %20.6f f4006
* f4007 = el_OH_2015; expected 6590600000.0
quietly summarize value if role == "el_OH_2015"
assert r(N) == 1
scalar f4007 = r(mean)
display "el_OH_2015 = " %20.6f f4007
* f4008 = ng_over_el_OH_2015; expected 0.4116924104026947
scalar f4008 = f4006/f4007
display "ng_over_el_OH_2015 = " %20.6f f4008
* f4009 = ng_OK_2015; expected 608200000.0
quietly summarize value if role == "ng_OK_2015"
assert r(N) == 1
scalar f4009 = r(mean)
display "ng_OK_2015 = " %20.6f f4009
* f4010 = el_OK_2015; expected 2293600000.0
quietly summarize value if role == "el_OK_2015"
assert r(N) == 1
scalar f4010 = r(mean)
display "el_OK_2015 = " %20.6f f4010
* f4011 = ng_over_el_OK_2015; expected 0.2651726543425183
scalar f4011 = f4009/f4010
display "ng_over_el_OK_2015 = " %20.6f f4011
* f4012 = ng_OR_2015; expected 463000000.0
quietly summarize value if role == "ng_OR_2015"
assert r(N) == 1
scalar f4012 = r(mean)
display "ng_OR_2015 = " %20.6f f4012
* f4013 = el_OR_2015; expected 1948300000.0
quietly summarize value if role == "el_OR_2015"
assert r(N) == 1
scalar f4013 = r(mean)
display "el_OR_2015 = " %20.6f f4013
* f4014 = ng_over_el_OR_2015; expected 0.23764307344864755
scalar f4014 = f4012/f4013
display "ng_over_el_OR_2015 = " %20.6f f4014
* f4015 = ng_PA_2015; expected 2601800000.0
quietly summarize value if role == "ng_PA_2015"
assert r(N) == 1
scalar f4015 = r(mean)
display "ng_PA_2015 = " %20.6f f4015
* f4016 = el_PA_2015; expected 7423100000.0
quietly summarize value if role == "el_PA_2015"
assert r(N) == 1
scalar f4016 = r(mean)
display "el_PA_2015 = " %20.6f f4016
* f4017 = ng_over_el_PA_2015; expected 0.35050046476539454
scalar f4017 = f4015/f4016
display "ng_over_el_PA_2015 = " %20.6f f4017
* f4018 = ng_RI_2015; expected 285400000.0
quietly summarize value if role == "ng_RI_2015"
assert r(N) == 1
scalar f4018 = r(mean)
display "ng_RI_2015 = " %20.6f f4018
* f4019 = el_RI_2015; expected 604800000.0
quietly summarize value if role == "el_RI_2015"
assert r(N) == 1
scalar f4019 = r(mean)
display "el_RI_2015 = " %20.6f f4019
* f4020 = ng_over_el_RI_2015; expected 0.4718915343915344
scalar f4020 = f4018/f4019
display "ng_over_el_RI_2015 = " %20.6f f4020
* f4021 = ng_SC_2015; expected 358600000.0
quietly summarize value if role == "ng_SC_2015"
assert r(N) == 1
scalar f4021 = r(mean)
display "ng_SC_2015 = " %20.6f f4021
* f4022 = el_SC_2015; expected 3778500000.0
quietly summarize value if role == "el_SC_2015"
assert r(N) == 1
scalar f4022 = r(mean)
display "el_SC_2015 = " %20.6f f4022
* f4023 = ng_over_el_SC_2015; expected 0.09490538573508006
scalar f4023 = f4021/f4022
display "ng_over_el_SC_2015 = " %20.6f f4023
* f4024 = ng_SD_2015; expected 97500000.0
quietly summarize value if role == "ng_SD_2015"
assert r(N) == 1
scalar f4024 = r(mean)
display "ng_SD_2015 = " %20.6f f4024
* f4025 = el_SD_2015; expected 506500000.0
quietly summarize value if role == "el_SD_2015"
assert r(N) == 1
scalar f4025 = r(mean)
display "el_SD_2015 = " %20.6f f4025
* f4026 = ng_over_el_SD_2015; expected 0.192497532082922
scalar f4026 = f4024/f4025
display "ng_over_el_SD_2015 = " %20.6f f4026
* f4027 = ng_TN_2015; expected 647500000.0
quietly summarize value if role == "ng_TN_2015"
assert r(N) == 1
scalar f4027 = r(mean)
display "ng_TN_2015 = " %20.6f f4027
* f4028 = el_TN_2015; expected 4291900000.0
quietly summarize value if role == "el_TN_2015"
assert r(N) == 1
scalar f4028 = r(mean)
display "el_TN_2015 = " %20.6f f4028
* f4029 = ng_over_el_TN_2015; expected 0.1508655840070831
scalar f4029 = f4027/f4028
display "ng_over_el_TN_2015 = " %20.6f f4029
* f4030 = ng_TX_2015; expected 2249100000.0
quietly summarize value if role == "ng_TX_2015"
assert r(N) == 1
scalar f4030 = r(mean)
display "ng_TX_2015 = " %20.6f f4030
* f4031 = el_TX_2015; expected 16838400000.000002
quietly summarize value if role == "el_TX_2015"
assert r(N) == 1
scalar f4031 = r(mean)
display "el_TX_2015 = " %20.6f f4031
* f4032 = ng_over_el_TX_2015; expected 0.13356969783352335
scalar f4032 = f4030/f4031
display "ng_over_el_TX_2015 = " %20.6f f4032
* f4033 = ng_UT_2015; expected 569200000.0
quietly summarize value if role == "ng_UT_2015"
assert r(N) == 1
scalar f4033 = r(mean)
display "ng_UT_2015 = " %20.6f f4033
* f4034 = el_UT_2015; expected 992300000.0
quietly summarize value if role == "el_UT_2015"
assert r(N) == 1
scalar f4034 = r(mean)
display "el_UT_2015 = " %20.6f f4034
* f4035 = ng_over_el_UT_2015; expected 0.5736168497430213
scalar f4035 = f4033/f4034
display "ng_over_el_UT_2015 = " %20.6f f4035
* f4036 = ng_VA_2015; expected 994800000.0
quietly summarize value if role == "ng_VA_2015"
assert r(N) == 1
scalar f4036 = r(mean)
display "ng_VA_2015 = " %20.6f f4036
* f4037 = el_VA_2015; expected 5221300000.0
quietly summarize value if role == "el_VA_2015"
assert r(N) == 1
scalar f4037 = r(mean)
display "el_VA_2015 = " %20.6f f4037
* f4038 = ng_over_el_VA_2015; expected 0.19052726332522552
scalar f4038 = f4036/f4037
display "ng_over_el_VA_2015 = " %20.6f f4038
* f4039 = ng_VT_2015; expected 55800000.0
quietly summarize value if role == "ng_VT_2015"
assert r(N) == 1
scalar f4039 = r(mean)
display "ng_VT_2015 = " %20.6f f4039
* f4040 = el_VT_2015; expected 357000000.0
quietly summarize value if role == "el_VT_2015"
assert r(N) == 1
scalar f4040 = r(mean)
display "el_VT_2015 = " %20.6f f4040
* f4041 = ng_over_el_VT_2015; expected 0.15630252100840336
scalar f4041 = f4039/f4040
display "ng_over_el_VT_2015 = " %20.6f f4041
* f4042 = ng_WA_2015; expected 849200000.0
quietly summarize value if role == "ng_WA_2015"
assert r(N) == 1
scalar f4042 = r(mean)
display "ng_WA_2015 = " %20.6f f4042
* f4043 = el_WA_2015; expected 3098100000.0
quietly summarize value if role == "el_WA_2015"
assert r(N) == 1
scalar f4043 = r(mean)
display "el_WA_2015 = " %20.6f f4043
* f4044 = ng_over_el_WA_2015; expected 0.27410348277976826
scalar f4044 = f4042/f4043
display "ng_over_el_WA_2015 = " %20.6f f4044
* f4045 = ng_WI_2015; expected 1083300000.0
quietly summarize value if role == "ng_WI_2015"
assert r(N) == 1
scalar f4045 = r(mean)
display "ng_WI_2015 = " %20.6f f4045
* f4046 = el_WI_2015; expected 2994400000.0
quietly summarize value if role == "el_WI_2015"
assert r(N) == 1
scalar f4046 = r(mean)
display "el_WI_2015 = " %20.6f f4046
* f4047 = ng_over_el_WI_2015; expected 0.36177531391931605
scalar f4047 = f4045/f4046
display "ng_over_el_WI_2015 = " %20.6f f4047
* f4048 = ng_WV_2015; expected 260000000.0
quietly summarize value if role == "ng_WV_2015"
assert r(N) == 1
scalar f4048 = r(mean)
display "ng_WV_2015 = " %20.6f f4048
* f4049 = el_WV_2015; expected 1153300000.0
quietly summarize value if role == "el_WV_2015"
assert r(N) == 1
scalar f4049 = r(mean)
display "el_WV_2015 = " %20.6f f4049
* f4050 = ng_over_el_WV_2015; expected 0.2254400416197
scalar f4050 = f4048/f4049
display "ng_over_el_WV_2015 = " %20.6f f4050
* f4051 = ng_WY_2015; expected 108000000.0
quietly summarize value if role == "ng_WY_2015"
assert r(N) == 1
scalar f4051 = r(mean)
display "ng_WY_2015 = " %20.6f f4051
* f4052 = el_WY_2015; expected 293500000.0
quietly summarize value if role == "el_WY_2015"
assert r(N) == 1
scalar f4052 = r(mean)
display "el_WY_2015 = " %20.6f f4052
* f4053 = ng_over_el_WY_2015; expected 0.3679727427597956
scalar f4053 = f4051/f4052
display "ng_over_el_WY_2015 = " %20.6f f4053
* f4054 = ng_US_2015; expected 47761600000.0
quietly summarize value if role == "ng_US_2015"
assert r(N) == 1
scalar f4054 = r(mean)
display "ng_US_2015 = " %20.6f f4054
* f4055 = el_US_2015; expected 177623600000.0
quietly summarize value if role == "el_US_2015"
assert r(N) == 1
scalar f4055 = r(mean)
display "el_US_2015 = " %20.6f f4055
* f4056 = ng_over_el_US_2015; expected 0.26889219675763804
scalar f4056 = f4054/f4055
display "ng_over_el_US_2015 = " %20.6f f4056
* f4057 = ng_AK_2016; expected 174500000.0
quietly summarize value if role == "ng_AK_2016"
assert r(N) == 1
scalar f4057 = r(mean)
display "ng_AK_2016 = " %20.6f f4057
* f4058 = el_AK_2016; expected 407400000.0
quietly summarize value if role == "el_AK_2016"
assert r(N) == 1
scalar f4058 = r(mean)
display "el_AK_2016 = " %20.6f f4058
* f4059 = ng_over_el_AK_2016; expected 0.42832596956308294
scalar f4059 = f4057/f4058
display "ng_over_el_AK_2016 = " %20.6f f4059
* f4060 = ng_AL_2016; expected 399400000.0
quietly summarize value if role == "ng_AL_2016"
assert r(N) == 1
scalar f4060 = r(mean)
display "ng_AL_2016 = " %20.6f f4060
* f4061 = el_AL_2016; expected 3843400000.0
quietly summarize value if role == "el_AL_2016"
assert r(N) == 1
scalar f4061 = r(mean)
display "el_AL_2016 = " %20.6f f4061
* f4062 = ng_over_el_AL_2016; expected 0.10391840557839413
scalar f4062 = f4060/f4061
display "ng_over_el_AL_2016 = " %20.6f f4062
* f4063 = ng_AR_2016; expected 303000000.0
quietly summarize value if role == "ng_AR_2016"
assert r(N) == 1
scalar f4063 = r(mean)
display "ng_AR_2016 = " %20.6f f4063
* f4064 = el_AR_2016; expected 1764900000.0
quietly summarize value if role == "el_AR_2016"
assert r(N) == 1
scalar f4064 = r(mean)
display "el_AR_2016 = " %20.6f f4064
* f4065 = ng_over_el_AR_2016; expected 0.1716811150773415
scalar f4065 = f4063/f4064
display "ng_over_el_AR_2016 = " %20.6f f4065
* f4066 = ng_AZ_2016; expected 536600000.0
quietly summarize value if role == "ng_AZ_2016"
assert r(N) == 1
scalar f4066 = r(mean)
display "ng_AZ_2016 = " %20.6f f4066
* f4067 = el_AZ_2016; expected 4094400000.0
quietly summarize value if role == "el_AZ_2016"
assert r(N) == 1
scalar f4067 = r(mean)
display "el_AZ_2016 = " %20.6f f4067
* f4068 = ng_over_el_AZ_2016; expected 0.1310570535365377
scalar f4068 = f4066/f4067
display "ng_over_el_AZ_2016 = " %20.6f f4068
* f4069 = ng_CA_2016; expected 4876000000.0
quietly summarize value if role == "ng_CA_2016"
assert r(N) == 1
scalar f4069 = r(mean)
display "ng_CA_2016 = " %20.6f f4069
* f4070 = el_CA_2016; expected 15359800000.0
quietly summarize value if role == "el_CA_2016"
assert r(N) == 1
scalar f4070 = r(mean)
display "el_CA_2016 = " %20.6f f4070
* f4071 = ng_over_el_CA_2016; expected 0.3174520501569031
scalar f4071 = f4069/f4070
display "ng_over_el_CA_2016 = " %20.6f f4071
* f4072 = ng_CO_2016; expected 896400000.0
quietly summarize value if role == "ng_CO_2016"
assert r(N) == 1
scalar f4072 = r(mean)
display "ng_CO_2016 = " %20.6f f4072
* f4073 = el_CO_2016; expected 2274000000.0
quietly summarize value if role == "el_CO_2016"
assert r(N) == 1
scalar f4073 = r(mean)
display "el_CO_2016 = " %20.6f f4073
* f4074 = ng_over_el_CO_2016; expected 0.3941952506596306
scalar f4074 = f4072/f4073
display "ng_over_el_CO_2016 = " %20.6f f4074
* f4075 = ng_CT_2016; expected 594400000.0
quietly summarize value if role == "ng_CT_2016"
assert r(N) == 1
scalar f4075 = r(mean)
display "ng_CT_2016 = " %20.6f f4075
* f4076 = el_CT_2016; expected 2536800000.0
quietly summarize value if role == "el_CT_2016"
assert r(N) == 1
scalar f4076 = r(mean)
display "el_CT_2016 = " %20.6f f4076
* f4077 = ng_over_el_CT_2016; expected 0.23431094292021445
scalar f4077 = f4075/f4076
display "ng_over_el_CT_2016 = " %20.6f f4077
* f4078 = ng_DC_2016; expected 124000000.0
quietly summarize value if role == "ng_DC_2016"
assert r(N) == 1
scalar f4078 = r(mean)
display "ng_DC_2016 = " %20.6f f4078
* f4079 = el_DC_2016; expected 307500000.0
quietly summarize value if role == "el_DC_2016"
assert r(N) == 1
scalar f4079 = r(mean)
display "el_DC_2016 = " %20.6f f4079
* f4080 = ng_over_el_DC_2016; expected 0.4032520325203252
scalar f4080 = f4078/f4079
display "ng_over_el_DC_2016 = " %20.6f f4080
* f4081 = ng_DE_2016; expected 114800000.0
quietly summarize value if role == "ng_DE_2016"
assert r(N) == 1
scalar f4081 = r(mean)
display "ng_DE_2016 = " %20.6f f4081
* f4082 = el_DE_2016; expected 639100000.0
quietly summarize value if role == "el_DE_2016"
assert r(N) == 1
scalar f4082 = r(mean)
display "el_DE_2016 = " %20.6f f4082
* f4083 = ng_over_el_DE_2016; expected 0.1796276013143483
scalar f4083 = f4081/f4082
display "ng_over_el_DE_2016 = " %20.6f f4083
* f4084 = ng_FL_2016; expected 311200000.0
quietly summarize value if role == "ng_FL_2016"
assert r(N) == 1
scalar f4084 = r(mean)
display "ng_FL_2016 = " %20.6f f4084
* f4085 = el_FL_2016; expected 13545300000.0
quietly summarize value if role == "el_FL_2016"
assert r(N) == 1
scalar f4085 = r(mean)
display "el_FL_2016 = " %20.6f f4085
* f4086 = ng_over_el_FL_2016; expected 0.022974758772415525
scalar f4086 = f4084/f4085
display "ng_over_el_FL_2016 = " %20.6f f4086
* f4087 = ng_GA_2016; expected 1687800000.0
quietly summarize value if role == "ng_GA_2016"
assert r(N) == 1
scalar f4087 = r(mean)
display "ng_GA_2016 = " %20.6f f4087
* f4088 = el_GA_2016; expected 6659200000.0
quietly summarize value if role == "el_GA_2016"
assert r(N) == 1
scalar f4088 = r(mean)
display "el_GA_2016 = " %20.6f f4088
* f4089 = ng_over_el_GA_2016; expected 0.2534538683325324
scalar f4089 = f4087/f4088
display "ng_over_el_GA_2016 = " %20.6f f4089
* f4090 = ng_HI_2016; expected 20800000.0
quietly summarize value if role == "ng_HI_2016"
assert r(N) == 1
scalar f4090 = r(mean)
display "ng_HI_2016 = " %20.6f f4090
* f4091 = el_HI_2016; expected 717400000.0
quietly summarize value if role == "el_HI_2016"
assert r(N) == 1
scalar f4091 = r(mean)
display "el_HI_2016 = " %20.6f f4091
* f4092 = ng_over_el_HI_2016; expected 0.02899358795650962
scalar f4092 = f4090/f4091
display "ng_over_el_HI_2016 = " %20.6f f4092
* f4093 = ng_IA_2016; expected 497900000.0
quietly summarize value if role == "ng_IA_2016"
assert r(N) == 1
scalar f4093 = r(mean)
display "ng_IA_2016 = " %20.6f f4093
* f4094 = el_IA_2016; expected 1682400000.0
quietly summarize value if role == "el_IA_2016"
assert r(N) == 1
scalar f4094 = r(mean)
display "el_IA_2016 = " %20.6f f4094
* f4095 = ng_over_el_IA_2016; expected 0.29594626723728007
scalar f4095 = f4093/f4094
display "ng_over_el_IA_2016 = " %20.6f f4095
* f4096 = ng_ID_2016; expected 202600000.0
quietly summarize value if role == "ng_ID_2016"
assert r(N) == 1
scalar f4096 = r(mean)
display "ng_ID_2016 = " %20.6f f4096
* f4097 = el_ID_2016; expected 813500000.0
quietly summarize value if role == "el_ID_2016"
assert r(N) == 1
scalar f4097 = r(mean)
display "el_ID_2016 = " %20.6f f4097
* f4098 = ng_over_el_ID_2016; expected 0.24904732636754764
scalar f4098 = f4096/f4097
display "ng_over_el_ID_2016 = " %20.6f f4098
* f4099 = ng_IL_2016; expected 3046300000.0
quietly summarize value if role == "ng_IL_2016"
assert r(N) == 1
scalar f4099 = r(mean)
display "ng_IL_2016 = " %20.6f f4099
* f4100 = el_IL_2016; expected 5764900000.0
quietly summarize value if role == "el_IL_2016"
assert r(N) == 1
scalar f4100 = r(mean)
display "el_IL_2016 = " %20.6f f4100
* f4101 = ng_over_el_IL_2016; expected 0.5284220021162552
scalar f4101 = f4099/f4100
display "ng_over_el_IL_2016 = " %20.6f f4101
* f4102 = ng_IN_2016; expected 990300000.0
quietly summarize value if role == "ng_IN_2016"
assert r(N) == 1
scalar f4102 = r(mean)
display "ng_IN_2016 = " %20.6f f4102
* f4103 = el_IN_2016; expected 3892500000.0
quietly summarize value if role == "el_IN_2016"
assert r(N) == 1
scalar f4103 = r(mean)
display "el_IN_2016 = " %20.6f f4103
* f4104 = ng_over_el_IN_2016; expected 0.25441233140655106
scalar f4104 = f4102/f4103
display "ng_over_el_IN_2016 = " %20.6f f4104
* f4105 = ng_KS_2016; expected 532500000.0
quietly summarize value if role == "ng_KS_2016"
assert r(N) == 1
scalar f4105 = r(mean)
display "ng_KS_2016 = " %20.6f f4105
* f4106 = el_KS_2016; expected 1764200000.0
quietly summarize value if role == "el_KS_2016"
assert r(N) == 1
scalar f4106 = r(mean)
display "el_KS_2016 = " %20.6f f4106
* f4107 = ng_over_el_KS_2016; expected 0.3018365264709217
scalar f4107 = f4105/f4106
display "ng_over_el_KS_2016 = " %20.6f f4107
* f4108 = ng_KY_2016; expected 461400000.0
quietly summarize value if role == "ng_KY_2016"
assert r(N) == 1
scalar f4108 = r(mean)
display "ng_KY_2016 = " %20.6f f4108
* f4109 = el_KY_2016; expected 2763100000.0
quietly summarize value if role == "el_KY_2016"
assert r(N) == 1
scalar f4109 = r(mean)
display "el_KY_2016 = " %20.6f f4109
* f4110 = ng_over_el_KY_2016; expected 0.1669863559045999
scalar f4110 = f4108/f4109
display "ng_over_el_KY_2016 = " %20.6f f4110
* f4111 = ng_LA_2016; expected 356200000.0
quietly summarize value if role == "ng_LA_2016"
assert r(N) == 1
scalar f4111 = r(mean)
display "ng_LA_2016 = " %20.6f f4111
* f4112 = el_LA_2016; expected 2862000000.0
quietly summarize value if role == "el_LA_2016"
assert r(N) == 1
scalar f4112 = r(mean)
display "el_LA_2016 = " %20.6f f4112
* f4113 = ng_over_el_LA_2016; expected 0.12445842068483579
scalar f4113 = f4111/f4112
display "ng_over_el_LA_2016 = " %20.6f f4113
* f4114 = ng_MA_2016; expected 1396500000.0
quietly summarize value if role == "ng_MA_2016"
assert r(N) == 1
scalar f4114 = r(mean)
display "ng_MA_2016 = " %20.6f f4114
* f4115 = el_MA_2016; expected 3741900000.0
quietly summarize value if role == "el_MA_2016"
assert r(N) == 1
scalar f4115 = r(mean)
display "el_MA_2016 = " %20.6f f4115
* f4116 = ng_over_el_MA_2016; expected 0.3732061252304979
scalar f4116 = f4114/f4115
display "ng_over_el_MA_2016 = " %20.6f f4116
* f4117 = ng_MD_2016; expected 876800000.0
quietly summarize value if role == "ng_MD_2016"
assert r(N) == 1
scalar f4117 = r(mean)
display "ng_MD_2016 = " %20.6f f4117
* f4118 = el_MD_2016; expected 3886400000.0
quietly summarize value if role == "el_MD_2016"
assert r(N) == 1
scalar f4118 = r(mean)
display "el_MD_2016 = " %20.6f f4118
* f4119 = ng_over_el_MD_2016; expected 0.22560724578015645
scalar f4119 = f4117/f4118
display "ng_over_el_MD_2016 = " %20.6f f4119
* f4120 = ng_ME_2016; expected 35500000.0
quietly summarize value if role == "ng_ME_2016"
assert r(N) == 1
scalar f4120 = r(mean)
display "ng_ME_2016 = " %20.6f f4120
* f4121 = el_ME_2016; expected 725700000.0
quietly summarize value if role == "el_ME_2016"
assert r(N) == 1
scalar f4121 = r(mean)
display "el_ME_2016 = " %20.6f f4121
* f4122 = ng_over_el_ME_2016; expected 0.04891828579302742
scalar f4122 = f4120/f4121
display "ng_over_el_ME_2016 = " %20.6f f4122
* f4123 = ng_MI_2016; expected 2415000000.0
quietly summarize value if role == "ng_MI_2016"
assert r(N) == 1
scalar f4123 = r(mean)
display "ng_MI_2016 = " %20.6f f4123
* f4124 = el_MI_2016; expected 5258100000.0
quietly summarize value if role == "el_MI_2016"
assert r(N) == 1
scalar f4124 = r(mean)
display "el_MI_2016 = " %20.6f f4124
* f4125 = ng_over_el_MI_2016; expected 0.45929137901523365
scalar f4125 = f4123/f4124
display "ng_over_el_MI_2016 = " %20.6f f4125
* f4126 = ng_MN_2016; expected 942000000.0
quietly summarize value if role == "ng_MN_2016"
assert r(N) == 1
scalar f4126 = r(mean)
display "ng_MN_2016 = " %20.6f f4126
* f4127 = el_MN_2016; expected 2762800000.0
quietly summarize value if role == "el_MN_2016"
assert r(N) == 1
scalar f4127 = r(mean)
display "el_MN_2016 = " %20.6f f4127
* f4128 = ng_over_el_MN_2016; expected 0.3409584479513537
scalar f4128 = f4126/f4127
display "ng_over_el_MN_2016 = " %20.6f f4128
* f4129 = ng_MO_2016; expected 954700000.0
quietly summarize value if role == "ng_MO_2016"
assert r(N) == 1
scalar f4129 = r(mean)
display "ng_MO_2016 = " %20.6f f4129
* f4130 = el_MO_2016; expected 3850700000.0
quietly summarize value if role == "el_MO_2016"
assert r(N) == 1
scalar f4130 = r(mean)
display "el_MO_2016 = " %20.6f f4130
* f4131 = ng_over_el_MO_2016; expected 0.24792894798348353
scalar f4131 = f4129/f4130
display "ng_over_el_MO_2016 = " %20.6f f4131
* f4132 = ng_MS_2016; expected 203100000.0
quietly summarize value if role == "ng_MS_2016"
assert r(N) == 1
scalar f4132 = r(mean)
display "ng_MS_2016 = " %20.6f f4132
* f4133 = el_MS_2016; expected 1932000000.0
quietly summarize value if role == "el_MS_2016"
assert r(N) == 1
scalar f4133 = r(mean)
display "el_MS_2016 = " %20.6f f4133
* f4134 = ng_over_el_MS_2016; expected 0.10512422360248447
scalar f4134 = f4132/f4133
display "ng_over_el_MS_2016 = " %20.6f f4134
* f4135 = ng_MT_2016; expected 138900000.0
quietly summarize value if role == "ng_MT_2016"
assert r(N) == 1
scalar f4135 = r(mean)
display "ng_MT_2016 = " %20.6f f4135
* f4136 = el_MT_2016; expected 530700000.0
quietly summarize value if role == "el_MT_2016"
assert r(N) == 1
scalar f4136 = r(mean)
display "el_MT_2016 = " %20.6f f4136
* f4137 = ng_over_el_MT_2016; expected 0.26172979084228376
scalar f4137 = f4135/f4136
display "ng_over_el_MT_2016 = " %20.6f f4137
* f4138 = ng_NC_2016; expected 730000000.0
quietly summarize value if role == "ng_NC_2016"
assert r(N) == 1
scalar f4138 = r(mean)
display "ng_NC_2016 = " %20.6f f4138
* f4139 = el_NC_2016; expected 6446100000.0
quietly summarize value if role == "el_NC_2016"
assert r(N) == 1
scalar f4139 = r(mean)
display "el_NC_2016 = " %20.6f f4139
* f4140 = ng_over_el_NC_2016; expected 0.11324676936442189
scalar f4140 = f4138/f4139
display "ng_over_el_NC_2016 = " %20.6f f4140
* f4141 = ng_ND_2016; expected 72500000.0
quietly summarize value if role == "ng_ND_2016"
assert r(N) == 1
scalar f4141 = r(mean)
display "ng_ND_2016 = " %20.6f f4141
* f4142 = el_ND_2016; expected 481700000.0
quietly summarize value if role == "el_ND_2016"
assert r(N) == 1
scalar f4142 = r(mean)
display "el_ND_2016 = " %20.6f f4142
* f4143 = ng_over_el_ND_2016; expected 0.15050861532073906
scalar f4143 = f4141/f4142
display "ng_over_el_ND_2016 = " %20.6f f4143
* f4144 = ng_NE_2016; expected 264700000.0
quietly summarize value if role == "ng_NE_2016"
assert r(N) == 1
scalar f4144 = r(mean)
display "ng_NE_2016 = " %20.6f f4144
* f4145 = el_NE_2016; expected 1055600000.0
quietly summarize value if role == "el_NE_2016"
assert r(N) == 1
scalar f4145 = r(mean)
display "el_NE_2016 = " %20.6f f4145
* f4146 = ng_over_el_NE_2016; expected 0.2507578628268283
scalar f4146 = f4144/f4145
display "ng_over_el_NE_2016 = " %20.6f f4146
* f4147 = ng_NH_2016; expected 97800000.0
quietly summarize value if role == "ng_NH_2016"
assert r(N) == 1
scalar f4147 = r(mean)
display "ng_NH_2016 = " %20.6f f4147
* f4148 = el_NH_2016; expected 815800000.0
quietly summarize value if role == "el_NH_2016"
assert r(N) == 1
scalar f4148 = r(mean)
display "el_NH_2016 = " %20.6f f4148
* f4149 = ng_over_el_NH_2016; expected 0.11988232409904388
scalar f4149 = f4147/f4148
display "ng_over_el_NH_2016 = " %20.6f f4149
* f4150 = ng_NJ_2016; expected 1788700000.0
quietly summarize value if role == "ng_NJ_2016"
assert r(N) == 1
scalar f4150 = r(mean)
display "ng_NJ_2016 = " %20.6f f4150
* f4151 = el_NJ_2016; expected 4573800000.0
quietly summarize value if role == "el_NJ_2016"
assert r(N) == 1
scalar f4151 = r(mean)
display "el_NJ_2016 = " %20.6f f4151
* f4152 = ng_over_el_NJ_2016; expected 0.39107525471161836
scalar f4152 = f4150/f4151
display "ng_over_el_NJ_2016 = " %20.6f f4152
* f4153 = ng_NM_2016; expected 262200000.0
quietly summarize value if role == "ng_NM_2016"
assert r(N) == 1
scalar f4153 = r(mean)
display "ng_NM_2016 = " %20.6f f4153
* f4154 = el_NM_2016; expected 799300000.0
quietly summarize value if role == "el_NM_2016"
assert r(N) == 1
scalar f4154 = r(mean)
display "el_NM_2016 = " %20.6f f4154
* f4155 = ng_over_el_NM_2016; expected 0.3280370324033529
scalar f4155 = f4153/f4154
display "ng_over_el_NM_2016 = " %20.6f f4155
* f4156 = ng_NV_2016; expected 399700000.0
quietly summarize value if role == "ng_NV_2016"
assert r(N) == 1
scalar f4156 = r(mean)
display "ng_NV_2016 = " %20.6f f4156
* f4157 = el_NV_2016; expected 1447600000.0
quietly summarize value if role == "el_NV_2016"
assert r(N) == 1
scalar f4157 = r(mean)
display "el_NV_2016 = " %20.6f f4157
* f4158 = ng_over_el_NV_2016; expected 0.2761121856866538
scalar f4158 = f4156/f4157
display "ng_over_el_NV_2016 = " %20.6f f4158
* f4159 = ng_NY_2016; expected 4471100000.0
quietly summarize value if role == "ng_NY_2016"
assert r(N) == 1
scalar f4159 = r(mean)
display "ng_NY_2016 = " %20.6f f4159
* f4160 = el_NY_2016; expected 8933600000.0
quietly summarize value if role == "el_NY_2016"
assert r(N) == 1
scalar f4160 = r(mean)
display "el_NY_2016 = " %20.6f f4160
* f4161 = ng_over_el_NY_2016; expected 0.5004813289155547
scalar f4161 = f4159/f4160
display "ng_over_el_NY_2016 = " %20.6f f4161
* f4162 = ng_OH_2016; expected 2310100000.0
quietly summarize value if role == "ng_OH_2016"
assert r(N) == 1
scalar f4162 = r(mean)
display "ng_OH_2016 = " %20.6f f4162
* f4163 = el_OH_2016; expected 6551200000.0
quietly summarize value if role == "el_OH_2016"
assert r(N) == 1
scalar f4163 = r(mean)
display "el_OH_2016 = " %20.6f f4163
* f4164 = ng_over_el_OH_2016; expected 0.3526224203199414
scalar f4164 = f4162/f4163
display "ng_over_el_OH_2016 = " %20.6f f4164
* f4165 = ng_OK_2016; expected 534600000.0
quietly summarize value if role == "ng_OK_2016"
assert r(N) == 1
scalar f4165 = r(mean)
display "ng_OK_2016 = " %20.6f f4165
* f4166 = el_OK_2016; expected 2323600000.0
quietly summarize value if role == "el_OK_2016"
assert r(N) == 1
scalar f4166 = r(mean)
display "el_OK_2016 = " %20.6f f4166
* f4167 = ng_over_el_OK_2016; expected 0.23007402306765365
scalar f4167 = f4165/f4166
display "ng_over_el_OK_2016 = " %20.6f f4167
* f4168 = ng_OR_2016; expected 459700000.0
quietly summarize value if role == "ng_OR_2016"
assert r(N) == 1
scalar f4168 = r(mean)
display "ng_OR_2016 = " %20.6f f4168
* f4169 = el_OR_2016; expected 1980600000.0
quietly summarize value if role == "el_OR_2016"
assert r(N) == 1
scalar f4169 = r(mean)
display "el_OR_2016 = " %20.6f f4169
* f4170 = ng_over_el_OR_2016; expected 0.23210138341916592
scalar f4170 = f4168/f4169
display "ng_over_el_OR_2016 = " %20.6f f4170
* f4171 = ng_PA_2016; expected 2193900000.0
quietly summarize value if role == "ng_PA_2016"
assert r(N) == 1
scalar f4171 = r(mean)
display "ng_PA_2016 = " %20.6f f4171
* f4172 = el_PA_2016; expected 7470000000.0
quietly summarize value if role == "el_PA_2016"
assert r(N) == 1
scalar f4172 = r(mean)
display "el_PA_2016 = " %20.6f f4172
* f4173 = ng_over_el_PA_2016; expected 0.29369477911646585
scalar f4173 = f4171/f4172
display "ng_over_el_PA_2016 = " %20.6f f4173
* f4174 = ng_RI_2016; expected 237400000.0
quietly summarize value if role == "ng_RI_2016"
assert r(N) == 1
scalar f4174 = r(mean)
display "ng_RI_2016 = " %20.6f f4174
* f4175 = el_RI_2016; expected 573700000.0
quietly summarize value if role == "el_RI_2016"
assert r(N) == 1
scalar f4175 = r(mean)
display "el_RI_2016 = " %20.6f f4175
* f4176 = ng_over_el_RI_2016; expected 0.41380512462959734
scalar f4176 = f4174/f4175
display "ng_over_el_RI_2016 = " %20.6f f4176
* f4177 = ng_SC_2016; expected 347800000.0
quietly summarize value if role == "ng_SC_2016"
assert r(N) == 1
scalar f4177 = r(mean)
display "ng_SC_2016 = " %20.6f f4177
* f4178 = el_SC_2016; expected 3873800000.0
quietly summarize value if role == "el_SC_2016"
assert r(N) == 1
scalar f4178 = r(mean)
display "el_SC_2016 = " %20.6f f4178
* f4179 = ng_over_el_SC_2016; expected 0.08978264236666839
scalar f4179 = f4177/f4178
display "ng_over_el_SC_2016 = " %20.6f f4179
* f4180 = ng_SD_2016; expected 88600000.0
quietly summarize value if role == "ng_SD_2016"
assert r(N) == 1
scalar f4180 = r(mean)
display "ng_SD_2016 = " %20.6f f4180
* f4181 = el_SD_2016; expected 529600000.0
quietly summarize value if role == "el_SD_2016"
assert r(N) == 1
scalar f4181 = r(mean)
display "el_SD_2016 = " %20.6f f4181
* f4182 = ng_over_el_SD_2016; expected 0.16729607250755288
scalar f4182 = f4180/f4181
display "ng_over_el_SD_2016 = " %20.6f f4182
* f4183 = ng_TN_2016; expected 542700000.0
quietly summarize value if role == "ng_TN_2016"
assert r(N) == 1
scalar f4183 = r(mean)
display "ng_TN_2016 = " %20.6f f4183
* f4184 = el_TN_2016; expected 4349600000.0
quietly summarize value if role == "el_TN_2016"
assert r(N) == 1
scalar f4184 = r(mean)
display "el_TN_2016 = " %20.6f f4184
* f4185 = ng_over_el_TN_2016; expected 0.12477009380172889
scalar f4185 = f4183/f4184
display "ng_over_el_TN_2016 = " %20.6f f4185
* f4186 = ng_TX_2016; expected 2056600000.0
quietly summarize value if role == "ng_TX_2016"
assert r(N) == 1
scalar f4186 = r(mean)
display "ng_TX_2016 = " %20.6f f4186
* f4187 = el_TX_2016; expected 16048300000.0
quietly summarize value if role == "el_TX_2016"
assert r(N) == 1
scalar f4187 = r(mean)
display "el_TX_2016 = " %20.6f f4187
* f4188 = ng_over_el_TX_2016; expected 0.1281506452396827
scalar f4188 = f4186/f4187
display "ng_over_el_TX_2016 = " %20.6f f4188
* f4189 = ng_UT_2016; expected 583000000.0
quietly summarize value if role == "ng_UT_2016"
assert r(N) == 1
scalar f4189 = r(mean)
display "ng_UT_2016 = " %20.6f f4189
* f4190 = el_UT_2016; expected 1032300000.0
quietly summarize value if role == "el_UT_2016"
assert r(N) == 1
scalar f4190 = r(mean)
display "el_UT_2016 = " %20.6f f4190
* f4191 = ng_over_el_UT_2016; expected 0.5647583066937906
scalar f4191 = f4189/f4190
display "ng_over_el_UT_2016 = " %20.6f f4191
* f4192 = ng_VA_2016; expected 839600000.0
quietly summarize value if role == "ng_VA_2016"
assert r(N) == 1
scalar f4192 = r(mean)
display "ng_VA_2016 = " %20.6f f4192
* f4193 = el_VA_2016; expected 5131000000.0
quietly summarize value if role == "el_VA_2016"
assert r(N) == 1
scalar f4193 = r(mean)
display "el_VA_2016 = " %20.6f f4193
* f4194 = ng_over_el_VA_2016; expected 0.1636328201130384
scalar f4194 = f4192/f4193
display "ng_over_el_VA_2016 = " %20.6f f4194
* f4195 = ng_VT_2016; expected 49800000.0
quietly summarize value if role == "ng_VT_2016"
assert r(N) == 1
scalar f4195 = r(mean)
display "ng_VT_2016 = " %20.6f f4195
* f4196 = el_VT_2016; expected 357100000.0
quietly summarize value if role == "el_VT_2016"
assert r(N) == 1
scalar f4196 = r(mean)
display "el_VT_2016 = " %20.6f f4196
* f4197 = ng_over_el_VT_2016; expected 0.13945673480817697
scalar f4197 = f4195/f4196
display "ng_over_el_VT_2016 = " %20.6f f4197
* f4198 = ng_WA_2016; expected 822700000.0
quietly summarize value if role == "ng_WA_2016"
assert r(N) == 1
scalar f4198 = r(mean)
display "ng_WA_2016 = " %20.6f f4198
* f4199 = el_WA_2016; expected 3244700000.0
quietly summarize value if role == "el_WA_2016"
assert r(N) == 1
scalar f4199 = r(mean)
display "el_WA_2016 = " %20.6f f4199
* f4200 = ng_over_el_WA_2016; expected 0.253551946250809
scalar f4200 = f4198/f4199
display "ng_over_el_WA_2016 = " %20.6f f4200
* f4201 = ng_WI_2016; expected 1012400000.0
quietly summarize value if role == "ng_WI_2016"
assert r(N) == 1
scalar f4201 = r(mean)
display "ng_WI_2016 = " %20.6f f4201
* f4202 = el_WI_2016; expected 3069400000.0
quietly summarize value if role == "el_WI_2016"
assert r(N) == 1
scalar f4202 = r(mean)
display "el_WI_2016 = " %20.6f f4202
* f4203 = ng_over_el_WI_2016; expected 0.32983645012054474
scalar f4203 = f4201/f4202
display "ng_over_el_WI_2016 = " %20.6f f4203
* f4204 = ng_WV_2016; expected 214900000.0
quietly summarize value if role == "ng_WV_2016"
assert r(N) == 1
scalar f4204 = r(mean)
display "ng_WV_2016 = " %20.6f f4204
* f4205 = el_WV_2016; expected 1301900000.0
quietly summarize value if role == "el_WV_2016"
assert r(N) == 1
scalar f4205 = r(mean)
display "el_WV_2016 = " %20.6f f4205
* f4206 = ng_over_el_WV_2016; expected 0.16506644135494278
scalar f4206 = f4204/f4205
display "ng_over_el_WV_2016 = " %20.6f f4206
* f4207 = ng_WY_2016; expected 102100000.0
quietly summarize value if role == "ng_WY_2016"
assert r(N) == 1
scalar f4207 = r(mean)
display "ng_WY_2016 = " %20.6f f4207
* f4208 = el_WY_2016; expected 306300000.0
quietly summarize value if role == "el_WY_2016"
assert r(N) == 1
scalar f4208 = r(mean)
display "el_WY_2016 = " %20.6f f4208
* f4209 = ng_over_el_WY_2016; expected 0.3333333333333333
scalar f4209 = f4207/f4208
display "ng_over_el_WY_2016 = " %20.6f f4209
* f4210 = ng_US_2016; expected 43571600000.0
quietly summarize value if role == "ng_US_2016"
assert r(N) == 1
scalar f4210 = r(mean)
display "ng_US_2016 = " %20.6f f4210
* f4211 = el_US_2016; expected 177076700000.0
quietly summarize value if role == "el_US_2016"
assert r(N) == 1
scalar f4211 = r(mean)
display "el_US_2016 = " %20.6f f4211
* f4212 = ng_over_el_US_2016; expected 0.24606060537608845
scalar f4212 = f4210/f4211
display "ng_over_el_US_2016 = " %20.6f f4212
* f4213 = ng_AK_2017; expected 213000000.0
quietly summarize value if role == "ng_AK_2017"
assert r(N) == 1
scalar f4213 = r(mean)
display "ng_AK_2017 = " %20.6f f4213
* f4214 = el_AK_2017; expected 438200000.0
quietly summarize value if role == "el_AK_2017"
assert r(N) == 1
scalar f4214 = r(mean)
display "el_AK_2017 = " %20.6f f4214
* f4215 = ng_over_el_AK_2017; expected 0.48607941579187586
scalar f4215 = f4213/f4214
display "ng_over_el_AK_2017 = " %20.6f f4215
* f4216 = ng_AL_2017; expected 424600000.0
quietly summarize value if role == "ng_AL_2017"
assert r(N) == 1
scalar f4216 = r(mean)
display "ng_AL_2017 = " %20.6f f4216
* f4217 = el_AL_2017; expected 3786700000.0
quietly summarize value if role == "el_AL_2017"
assert r(N) == 1
scalar f4217 = r(mean)
display "el_AL_2017 = " %20.6f f4217
* f4218 = ng_over_el_AL_2017; expected 0.11212929463649088
scalar f4218 = f4216/f4217
display "ng_over_el_AL_2017 = " %20.6f f4218
* f4219 = ng_AR_2017; expected 333400000.0
quietly summarize value if role == "ng_AR_2017"
assert r(N) == 1
scalar f4219 = r(mean)
display "ng_AR_2017 = " %20.6f f4219
* f4220 = el_AR_2017; expected 1749700000.0
quietly summarize value if role == "el_AR_2017"
assert r(N) == 1
scalar f4220 = r(mean)
display "el_AR_2017 = " %20.6f f4220
* f4221 = ng_over_el_AR_2017; expected 0.19054695090586957
scalar f4221 = f4219/f4220
display "ng_over_el_AR_2017 = " %20.6f f4221
* f4222 = ng_AZ_2017; expected 517900000.0
quietly summarize value if role == "ng_AZ_2017"
assert r(N) == 1
scalar f4222 = r(mean)
display "ng_AZ_2017 = " %20.6f f4222
* f4223 = el_AZ_2017; expected 4259300000.0
quietly summarize value if role == "el_AZ_2017"
assert r(N) == 1
scalar f4223 = r(mean)
display "el_AZ_2017 = " %20.6f f4223
* f4224 = ng_over_el_AZ_2017; expected 0.12159274998239147
scalar f4224 = f4222/f4223
display "ng_over_el_AZ_2017 = " %20.6f f4224
* f4225 = ng_CA_2017; expected 5383300000.0
quietly summarize value if role == "ng_CA_2017"
assert r(N) == 1
scalar f4225 = r(mean)
display "ng_CA_2017 = " %20.6f f4225
* f4226 = el_CA_2017; expected 16500800000.0
quietly summarize value if role == "el_CA_2017"
assert r(N) == 1
scalar f4226 = r(mean)
display "el_CA_2017 = " %20.6f f4226
* f4227 = ng_over_el_CA_2017; expected 0.32624478813148455
scalar f4227 = f4225/f4226
display "ng_over_el_CA_2017 = " %20.6f f4227
* f4228 = ng_CO_2017; expected 958200000.0
quietly summarize value if role == "ng_CO_2017"
assert r(N) == 1
scalar f4228 = r(mean)
display "ng_CO_2017 = " %20.6f f4228
* f4229 = el_CO_2017; expected 2264600000.0
quietly summarize value if role == "el_CO_2017"
assert r(N) == 1
scalar f4229 = r(mean)
display "el_CO_2017 = " %20.6f f4229
* f4230 = ng_over_el_CO_2017; expected 0.4231210809856045
scalar f4230 = f4228/f4229
display "ng_over_el_CO_2017 = " %20.6f f4230
* f4231 = ng_CT_2017; expected 675600000.0
quietly summarize value if role == "ng_CT_2017"
assert r(N) == 1
scalar f4231 = r(mean)
display "ng_CT_2017 = " %20.6f f4231
* f4232 = el_CT_2017; expected 2512000000.0
quietly summarize value if role == "el_CT_2017"
assert r(N) == 1
scalar f4232 = r(mean)
display "el_CT_2017 = " %20.6f f4232
* f4233 = ng_over_el_CT_2017; expected 0.2689490445859873
scalar f4233 = f4231/f4232
display "ng_over_el_CT_2017 = " %20.6f f4233
* f4234 = ng_DC_2017; expected 149200000.0
quietly summarize value if role == "ng_DC_2017"
assert r(N) == 1
scalar f4234 = r(mean)
display "ng_DC_2017 = " %20.6f f4234
* f4235 = el_DC_2017; expected 309800000.0
quietly summarize value if role == "el_DC_2017"
assert r(N) == 1
scalar f4235 = r(mean)
display "el_DC_2017 = " %20.6f f4235
* f4236 = ng_over_el_DC_2017; expected 0.4816010329244674
scalar f4236 = f4234/f4235
display "ng_over_el_DC_2017 = " %20.6f f4236
* f4237 = ng_DE_2017; expected 127100000.0
quietly summarize value if role == "ng_DE_2017"
assert r(N) == 1
scalar f4237 = r(mean)
display "ng_DE_2017 = " %20.6f f4237
* f4238 = el_DE_2017; expected 622400000.0
quietly summarize value if role == "el_DE_2017"
assert r(N) == 1
scalar f4238 = r(mean)
display "el_DE_2017 = " %20.6f f4238
* f4239 = ng_over_el_DE_2017; expected 0.2042095115681234
scalar f4239 = f4237/f4238
display "ng_over_el_DE_2017 = " %20.6f f4239
* f4240 = ng_FL_2017; expected 315900000.0
quietly summarize value if role == "ng_FL_2017"
assert r(N) == 1
scalar f4240 = r(mean)
display "ng_FL_2017 = " %20.6f f4240
* f4241 = el_FL_2017; expected 14097700000.0
quietly summarize value if role == "el_FL_2017"
assert r(N) == 1
scalar f4241 = r(mean)
display "el_FL_2017 = " %20.6f f4241
* f4242 = ng_over_el_FL_2017; expected 0.022407910510225074
scalar f4242 = f4240/f4241
display "ng_over_el_FL_2017 = " %20.6f f4242
* f4243 = ng_GA_2017; expected 1883400000.0
quietly summarize value if role == "ng_GA_2017"
assert r(N) == 1
scalar f4243 = r(mean)
display "ng_GA_2017 = " %20.6f f4243
* f4244 = el_GA_2017; expected 6516800000.0
quietly summarize value if role == "el_GA_2017"
assert r(N) == 1
scalar f4244 = r(mean)
display "el_GA_2017 = " %20.6f f4244
* f4245 = ng_over_el_GA_2017; expected 0.28900687453965135
scalar f4245 = f4243/f4244
display "ng_over_el_GA_2017 = " %20.6f f4245
* f4246 = ng_HI_2017; expected 22200000.0
quietly summarize value if role == "ng_HI_2017"
assert r(N) == 1
scalar f4246 = r(mean)
display "ng_HI_2017 = " %20.6f f4246
* f4247 = el_HI_2017; expected 775900000.0
quietly summarize value if role == "el_HI_2017"
assert r(N) == 1
scalar f4247 = r(mean)
display "el_HI_2017 = " %20.6f f4247
* f4248 = ng_over_el_HI_2017; expected 0.028611934527645315
scalar f4248 = f4246/f4247
display "ng_over_el_HI_2017 = " %20.6f f4248
* f4249 = ng_IA_2017; expected 561400000.0
quietly summarize value if role == "ng_IA_2017"
assert r(N) == 1
scalar f4249 = r(mean)
display "ng_IA_2017 = " %20.6f f4249
* f4250 = el_IA_2017; expected 1692800000.0
quietly summarize value if role == "el_IA_2017"
assert r(N) == 1
scalar f4250 = r(mean)
display "el_IA_2017 = " %20.6f f4250
* f4251 = ng_over_el_IA_2017; expected 0.3316398865784499
scalar f4251 = f4249/f4250
display "ng_over_el_IA_2017 = " %20.6f f4251
* f4252 = ng_ID_2017; expected 220300000.0
quietly summarize value if role == "ng_ID_2017"
assert r(N) == 1
scalar f4252 = r(mean)
display "ng_ID_2017 = " %20.6f f4252
* f4253 = el_ID_2017; expected 876400000.0
quietly summarize value if role == "el_ID_2017"
assert r(N) == 1
scalar f4253 = r(mean)
display "el_ID_2017 = " %20.6f f4253
* f4254 = ng_over_el_ID_2017; expected 0.25136923779096304
scalar f4254 = f4252/f4253
display "ng_over_el_ID_2017 = " %20.6f f4254
* f4255 = ng_IL_2017; expected 3333400000.0
quietly summarize value if role == "ng_IL_2017"
assert r(N) == 1
scalar f4255 = r(mean)
display "ng_IL_2017 = " %20.6f f4255
* f4256 = el_IL_2017; expected 5661900000.0
quietly summarize value if role == "el_IL_2017"
assert r(N) == 1
scalar f4256 = r(mean)
display "el_IL_2017 = " %20.6f f4256
* f4257 = ng_over_el_IL_2017; expected 0.5887422949893145
scalar f4257 = f4255/f4256
display "ng_over_el_IL_2017 = " %20.6f f4257
* f4258 = ng_IN_2017; expected 1107200000.0
quietly summarize value if role == "ng_IN_2017"
assert r(N) == 1
scalar f4258 = r(mean)
display "ng_IN_2017 = " %20.6f f4258
* f4259 = el_IN_2017; expected 3878300000.0
quietly summarize value if role == "el_IN_2017"
assert r(N) == 1
scalar f4259 = r(mean)
display "el_IN_2017 = " %20.6f f4259
* f4260 = ng_over_el_IN_2017; expected 0.28548590877446306
scalar f4260 = f4258/f4259
display "ng_over_el_IN_2017 = " %20.6f f4260
* f4261 = ng_KS_2017; expected 596200000.0
quietly summarize value if role == "ng_KS_2017"
assert r(N) == 1
scalar f4261 = r(mean)
display "ng_KS_2017 = " %20.6f f4261
* f4262 = el_KS_2017; expected 1732500000.0
quietly summarize value if role == "el_KS_2017"
assert r(N) == 1
scalar f4262 = r(mean)
display "el_KS_2017 = " %20.6f f4262
* f4263 = ng_over_el_KS_2017; expected 0.3441269841269841
scalar f4263 = f4261/f4262
display "ng_over_el_KS_2017 = " %20.6f f4263
* f4264 = ng_KY_2017; expected 502600000.0
quietly summarize value if role == "ng_KY_2017"
assert r(N) == 1
scalar f4264 = r(mean)
display "ng_KY_2017 = " %20.6f f4264
* f4265 = el_KY_2017; expected 2699900000.0
quietly summarize value if role == "el_KY_2017"
assert r(N) == 1
scalar f4265 = r(mean)
display "el_KY_2017 = " %20.6f f4265
* f4266 = ng_over_el_KY_2017; expected 0.1861550427793622
scalar f4266 = f4264/f4265
display "ng_over_el_KY_2017 = " %20.6f f4266
* f4267 = ng_LA_2017; expected 379100000.0
quietly summarize value if role == "ng_LA_2017"
assert r(N) == 1
scalar f4267 = r(mean)
display "ng_LA_2017 = " %20.6f f4267
* f4268 = el_LA_2017; expected 2875000000.0
quietly summarize value if role == "el_LA_2017"
assert r(N) == 1
scalar f4268 = r(mean)
display "el_LA_2017 = " %20.6f f4268
* f4269 = ng_over_el_LA_2017; expected 0.1318608695652174
scalar f4269 = f4267/f4268
display "ng_over_el_LA_2017 = " %20.6f f4269
* f4270 = ng_MA_2017; expected 1614100000.0
quietly summarize value if role == "ng_MA_2017"
assert r(N) == 1
scalar f4270 = r(mean)
display "ng_MA_2017 = " %20.6f f4270
* f4271 = el_MA_2017; expected 3879100000.0
quietly summarize value if role == "el_MA_2017"
assert r(N) == 1
scalar f4271 = r(mean)
display "el_MA_2017 = " %20.6f f4271
* f4272 = ng_over_el_MA_2017; expected 0.41610167306849527
scalar f4272 = f4270/f4271
display "ng_over_el_MA_2017 = " %20.6f f4272
* f4273 = ng_MD_2017; expected 983000000.0
quietly summarize value if role == "ng_MD_2017"
assert r(N) == 1
scalar f4273 = r(mean)
display "ng_MD_2017 = " %20.6f f4273
* f4274 = el_MD_2017; expected 3640800000.0
quietly summarize value if role == "el_MD_2017"
assert r(N) == 1
scalar f4274 = r(mean)
display "el_MD_2017 = " %20.6f f4274
* f4275 = ng_over_el_MD_2017; expected 0.269995605361459
scalar f4275 = f4273/f4274
display "ng_over_el_MD_2017 = " %20.6f f4275
* f4276 = ng_ME_2017; expected 40100000.0
quietly summarize value if role == "ng_ME_2017"
assert r(N) == 1
scalar f4276 = r(mean)
display "ng_ME_2017 = " %20.6f f4276
* f4277 = el_ME_2017; expected 740700000.0
quietly summarize value if role == "el_ME_2017"
assert r(N) == 1
scalar f4277 = r(mean)
display "el_ME_2017 = " %20.6f f4277
* f4278 = ng_over_el_ME_2017; expected 0.05413797758876738
scalar f4278 = f4276/f4277
display "ng_over_el_ME_2017 = " %20.6f f4278
* f4279 = ng_MI_2017; expected 2506900000.0
quietly summarize value if role == "ng_MI_2017"
assert r(N) == 1
scalar f4279 = r(mean)
display "ng_MI_2017 = " %20.6f f4279
* f4280 = el_MI_2017; expected 5078000000.0
quietly summarize value if role == "el_MI_2017"
assert r(N) == 1
scalar f4280 = r(mean)
display "el_MI_2017 = " %20.6f f4280
* f4281 = ng_over_el_MI_2017; expected 0.4936786136274124
scalar f4281 = f4279/f4280
display "ng_over_el_MI_2017 = " %20.6f f4281
* f4282 = ng_MN_2017; expected 1049400000.0
quietly summarize value if role == "ng_MN_2017"
assert r(N) == 1
scalar f4282 = r(mean)
display "ng_MN_2017 = " %20.6f f4282
* f4283 = el_MN_2017; expected 2814000000.0
quietly summarize value if role == "el_MN_2017"
assert r(N) == 1
scalar f4283 = r(mean)
display "el_MN_2017 = " %20.6f f4283
* f4284 = ng_over_el_MN_2017; expected 0.37292110874200424
scalar f4284 = f4282/f4283
display "ng_over_el_MN_2017 = " %20.6f f4284
* f4285 = ng_MO_2017; expected 1023300000.0
quietly summarize value if role == "ng_MO_2017"
assert r(N) == 1
scalar f4285 = r(mean)
display "ng_MO_2017 = " %20.6f f4285
* f4286 = el_MO_2017; expected 3844000000.0
quietly summarize value if role == "el_MO_2017"
assert r(N) == 1
scalar f4286 = r(mean)
display "el_MO_2017 = " %20.6f f4286
* f4287 = ng_over_el_MO_2017; expected 0.266207075962539
scalar f4287 = f4285/f4286
display "ng_over_el_MO_2017 = " %20.6f f4287
* f4288 = ng_MS_2017; expected 218200000.0
quietly summarize value if role == "ng_MS_2017"
assert r(N) == 1
scalar f4288 = r(mean)
display "ng_MS_2017 = " %20.6f f4288
* f4289 = el_MS_2017; expected 1932700000.0
quietly summarize value if role == "el_MS_2017"
assert r(N) == 1
scalar f4289 = r(mean)
display "el_MS_2017 = " %20.6f f4289
* f4290 = ng_over_el_MS_2017; expected 0.11289905313809696
scalar f4290 = f4288/f4289
display "ng_over_el_MS_2017 = " %20.6f f4290
* f4291 = ng_MT_2017; expected 163700000.0
quietly summarize value if role == "ng_MT_2017"
assert r(N) == 1
scalar f4291 = r(mean)
display "ng_MT_2017 = " %20.6f f4291
* f4292 = el_MT_2017; expected 572300000.0
quietly summarize value if role == "el_MT_2017"
assert r(N) == 1
scalar f4292 = r(mean)
display "el_MT_2017 = " %20.6f f4292
* f4293 = ng_over_el_MT_2017; expected 0.28603879084396294
scalar f4293 = f4291/f4292
display "ng_over_el_MT_2017 = " %20.6f f4293
* f4294 = ng_NC_2017; expected 796500000.0
quietly summarize value if role == "ng_NC_2017"
assert r(N) == 1
scalar f4294 = r(mean)
display "ng_NC_2017 = " %20.6f f4294
* f4295 = el_NC_2017; expected 6138400000.0
quietly summarize value if role == "el_NC_2017"
assert r(N) == 1
scalar f4295 = r(mean)
display "el_NC_2017 = " %20.6f f4295
* f4296 = ng_over_el_NC_2017; expected 0.12975693991919718
scalar f4296 = f4294/f4295
display "ng_over_el_NC_2017 = " %20.6f f4296
* f4297 = ng_ND_2017; expected 84200000.0
quietly summarize value if role == "ng_ND_2017"
assert r(N) == 1
scalar f4297 = r(mean)
display "ng_ND_2017 = " %20.6f f4297
* f4298 = el_ND_2017; expected 498900000.0
quietly summarize value if role == "el_ND_2017"
assert r(N) == 1
scalar f4298 = r(mean)
display "el_ND_2017 = " %20.6f f4298
* f4299 = ng_over_el_ND_2017; expected 0.16877129685307676
scalar f4299 = f4297/f4298
display "ng_over_el_ND_2017 = " %20.6f f4299
* f4300 = ng_NE_2017; expected 307000000.0
quietly summarize value if role == "ng_NE_2017"
assert r(N) == 1
scalar f4300 = r(mean)
display "ng_NE_2017 = " %20.6f f4300
* f4301 = el_NE_2017; expected 1060400000.0
quietly summarize value if role == "el_NE_2017"
assert r(N) == 1
scalar f4301 = r(mean)
display "el_NE_2017 = " %20.6f f4301
* f4302 = ng_over_el_NE_2017; expected 0.28951339117314223
scalar f4302 = f4300/f4301
display "ng_over_el_NE_2017 = " %20.6f f4302
* f4303 = ng_NH_2017; expected 106700000.0
quietly summarize value if role == "ng_NH_2017"
assert r(N) == 1
scalar f4303 = r(mean)
display "ng_NH_2017 = " %20.6f f4303
* f4304 = el_NH_2017; expected 853000000.0
quietly summarize value if role == "el_NH_2017"
assert r(N) == 1
scalar f4304 = r(mean)
display "el_NH_2017 = " %20.6f f4304
* f4305 = ng_over_el_NH_2017; expected 0.12508792497069168
scalar f4305 = f4303/f4304
display "ng_over_el_NH_2017 = " %20.6f f4305
* f4306 = ng_NJ_2017; expected 2025500000.0
quietly summarize value if role == "ng_NJ_2017"
assert r(N) == 1
scalar f4306 = r(mean)
display "ng_NJ_2017 = " %20.6f f4306
* f4307 = el_NJ_2017; expected 4344100000.0
quietly summarize value if role == "el_NJ_2017"
assert r(N) == 1
scalar f4307 = r(mean)
display "el_NJ_2017 = " %20.6f f4307
* f4308 = ng_over_el_NJ_2017; expected 0.46626458875256094
scalar f4308 = f4306/f4307
display "ng_over_el_NJ_2017 = " %20.6f f4308
* f4309 = ng_NM_2017; expected 276500000.0
quietly summarize value if role == "ng_NM_2017"
assert r(N) == 1
scalar f4309 = r(mean)
display "ng_NM_2017 = " %20.6f f4309
* f4310 = el_NM_2017; expected 836800000.0
quietly summarize value if role == "el_NM_2017"
assert r(N) == 1
scalar f4310 = r(mean)
display "el_NM_2017 = " %20.6f f4310
* f4311 = ng_over_el_NM_2017; expected 0.33042543021032506
scalar f4311 = f4309/f4310
display "ng_over_el_NM_2017 = " %20.6f f4311
* f4312 = ng_NV_2017; expected 360800000.0
quietly summarize value if role == "ng_NV_2017"
assert r(N) == 1
scalar f4312 = r(mean)
display "ng_NV_2017 = " %20.6f f4312
* f4313 = el_NV_2017; expected 1550500000.0
quietly summarize value if role == "el_NV_2017"
assert r(N) == 1
scalar f4313 = r(mean)
display "el_NV_2017 = " %20.6f f4313
* f4314 = ng_over_el_NV_2017; expected 0.2326991293131248
scalar f4314 = f4312/f4313
display "ng_over_el_NV_2017 = " %20.6f f4314
* f4315 = ng_NY_2017; expected 5208100000.0
quietly summarize value if role == "ng_NY_2017"
assert r(N) == 1
scalar f4315 = r(mean)
display "ng_NY_2017 = " %20.6f f4315
* f4316 = el_NY_2017; expected 8849100000.0
quietly summarize value if role == "el_NY_2017"
assert r(N) == 1
scalar f4316 = r(mean)
display "el_NY_2017 = " %20.6f f4316
* f4317 = ng_over_el_NY_2017; expected 0.588545727814128
scalar f4317 = f4315/f4316
display "ng_over_el_NY_2017 = " %20.6f f4317
* f4318 = ng_OH_2017; expected 2514600000.0
quietly summarize value if role == "ng_OH_2017"
assert r(N) == 1
scalar f4318 = r(mean)
display "ng_OH_2017 = " %20.6f f4318
* f4319 = el_OH_2017; expected 6287000000.0
quietly summarize value if role == "el_OH_2017"
assert r(N) == 1
scalar f4319 = r(mean)
display "el_OH_2017 = " %20.6f f4319
* f4320 = ng_over_el_OH_2017; expected 0.3999681883251153
scalar f4320 = f4318/f4319
display "ng_over_el_OH_2017 = " %20.6f f4320
* f4321 = ng_OK_2017; expected 582200000.0
quietly summarize value if role == "ng_OK_2017"
assert r(N) == 1
scalar f4321 = r(mean)
display "ng_OK_2017 = " %20.6f f4321
* f4322 = el_OK_2017; expected 2317000000.0
quietly summarize value if role == "el_OK_2017"
assert r(N) == 1
scalar f4322 = r(mean)
display "el_OK_2017 = " %20.6f f4322
* f4323 = ng_over_el_OK_2017; expected 0.2512731981009927
scalar f4323 = f4321/f4322
display "ng_over_el_OK_2017 = " %20.6f f4323
* f4324 = ng_OR_2017; expected 506600000.0
quietly summarize value if role == "ng_OR_2017"
assert r(N) == 1
scalar f4324 = r(mean)
display "ng_OR_2017 = " %20.6f f4324
* f4325 = el_OR_2017; expected 2138500000.0
quietly summarize value if role == "el_OR_2017"
assert r(N) == 1
scalar f4325 = r(mean)
display "el_OR_2017 = " %20.6f f4325
* f4326 = ng_over_el_OR_2017; expected 0.23689501987374328
scalar f4326 = f4324/f4325
display "ng_over_el_OR_2017 = " %20.6f f4326
* f4327 = ng_PA_2017; expected 2493600000.0
quietly summarize value if role == "ng_PA_2017"
assert r(N) == 1
scalar f4327 = r(mean)
display "ng_PA_2017 = " %20.6f f4327
* f4328 = el_PA_2017; expected 7359000000.0
quietly summarize value if role == "el_PA_2017"
assert r(N) == 1
scalar f4328 = r(mean)
display "el_PA_2017 = " %20.6f f4328
* f4329 = ng_over_el_PA_2017; expected 0.33885038728088057
scalar f4329 = f4327/f4328
display "ng_over_el_PA_2017 = " %20.6f f4329
* f4330 = ng_RI_2017; expected 258300000.0
quietly summarize value if role == "ng_RI_2017"
assert r(N) == 1
scalar f4330 = r(mean)
display "ng_RI_2017 = " %20.6f f4330
* f4331 = el_RI_2017; expected 554800000.0
quietly summarize value if role == "el_RI_2017"
assert r(N) == 1
scalar f4331 = r(mean)
display "el_RI_2017 = " %20.6f f4331
* f4332 = ng_over_el_RI_2017; expected 0.46557317952415284
scalar f4332 = f4330/f4331
display "ng_over_el_RI_2017 = " %20.6f f4332
* f4333 = ng_SC_2017; expected 369500000.0
quietly summarize value if role == "ng_SC_2017"
assert r(N) == 1
scalar f4333 = r(mean)
display "ng_SC_2017 = " %20.6f f4333
* f4334 = el_SC_2017; expected 3804300000.0
quietly summarize value if role == "el_SC_2017"
assert r(N) == 1
scalar f4334 = r(mean)
display "el_SC_2017 = " %20.6f f4334
* f4335 = ng_over_el_SC_2017; expected 0.09712693531004389
scalar f4335 = f4333/f4334
display "ng_over_el_SC_2017 = " %20.6f f4335
* f4336 = ng_SD_2017; expected 99400000.0
quietly summarize value if role == "ng_SD_2017"
assert r(N) == 1
scalar f4336 = r(mean)
display "ng_SD_2017 = " %20.6f f4336
* f4337 = el_SD_2017; expected 547600000.0
quietly summarize value if role == "el_SD_2017"
assert r(N) == 1
scalar f4337 = r(mean)
display "el_SD_2017 = " %20.6f f4337
* f4338 = ng_over_el_SD_2017; expected 0.18151935719503287
scalar f4338 = f4336/f4337
display "ng_over_el_SD_2017 = " %20.6f f4338
* f4339 = ng_TN_2017; expected 584200000.0
quietly summarize value if role == "ng_TN_2017"
assert r(N) == 1
scalar f4339 = r(mean)
display "ng_TN_2017 = " %20.6f f4339
* f4340 = el_TN_2017; expected 4213500000.0
quietly summarize value if role == "el_TN_2017"
assert r(N) == 1
scalar f4340 = r(mean)
display "el_TN_2017 = " %20.6f f4340
* f4341 = ng_over_el_TN_2017; expected 0.1386495787350184
scalar f4341 = f4339/f4340
display "ng_over_el_TN_2017 = " %20.6f f4341
* f4342 = ng_TX_2017; expected 2234000000.0
quietly summarize value if role == "ng_TX_2017"
assert r(N) == 1
scalar f4342 = r(mean)
display "ng_TX_2017 = " %20.6f f4342
* f4343 = el_TX_2017; expected 15886400000.0
quietly summarize value if role == "el_TX_2017"
assert r(N) == 1
scalar f4343 = r(mean)
display "el_TX_2017 = " %20.6f f4343
* f4344 = ng_over_el_TX_2017; expected 0.14062342632692115
scalar f4344 = f4342/f4343
display "ng_over_el_TX_2017 = " %20.6f f4344
* f4345 = ng_UT_2017; expected 603600000.0
quietly summarize value if role == "ng_UT_2017"
assert r(N) == 1
scalar f4345 = r(mean)
display "ng_UT_2017 = " %20.6f f4345
* f4346 = el_UT_2017; expected 1041800000.0
quietly summarize value if role == "el_UT_2017"
assert r(N) == 1
scalar f4346 = r(mean)
display "el_UT_2017 = " %20.6f f4346
* f4347 = ng_over_el_UT_2017; expected 0.5793818391245921
scalar f4347 = f4345/f4346
display "ng_over_el_UT_2017 = " %20.6f f4347
* f4348 = ng_VA_2017; expected 949000000.0
quietly summarize value if role == "ng_VA_2017"
assert r(N) == 1
scalar f4348 = r(mean)
display "ng_VA_2017 = " %20.6f f4348
* f4349 = el_VA_2017; expected 5078900000.0
quietly summarize value if role == "el_VA_2017"
assert r(N) == 1
scalar f4349 = r(mean)
display "el_VA_2017 = " %20.6f f4349
* f4350 = ng_over_el_VA_2017; expected 0.1868514835889661
scalar f4350 = f4348/f4349
display "ng_over_el_VA_2017 = " %20.6f f4350
* f4351 = ng_VT_2017; expected 49500000.0
quietly summarize value if role == "ng_VT_2017"
assert r(N) == 1
scalar f4351 = r(mean)
display "ng_VT_2017 = " %20.6f f4351
* f4352 = el_VT_2017; expected 357600000.0
quietly summarize value if role == "el_VT_2017"
assert r(N) == 1
scalar f4352 = r(mean)
display "el_VT_2017 = " %20.6f f4352
* f4353 = ng_over_el_VT_2017; expected 0.13842281879194632
scalar f4353 = f4351/f4352
display "ng_over_el_VT_2017 = " %20.6f f4353
* f4354 = ng_WA_2017; expected 966700000.0
quietly summarize value if role == "ng_WA_2017"
assert r(N) == 1
scalar f4354 = r(mean)
display "ng_WA_2017 = " %20.6f f4354
* f4355 = el_WA_2017; expected 3600600000.0
quietly summarize value if role == "el_WA_2017"
assert r(N) == 1
scalar f4355 = r(mean)
display "el_WA_2017 = " %20.6f f4355
* f4356 = ng_over_el_WA_2017; expected 0.2684830306060101
scalar f4356 = f4354/f4355
display "ng_over_el_WA_2017 = " %20.6f f4356
* f4357 = ng_WI_2017; expected 1100600000.0
quietly summarize value if role == "ng_WI_2017"
assert r(N) == 1
scalar f4357 = r(mean)
display "ng_WI_2017 = " %20.6f f4357
* f4358 = el_WI_2017; expected 3046000000.0
quietly summarize value if role == "el_WI_2017"
assert r(N) == 1
scalar f4358 = r(mean)
display "el_WI_2017 = " %20.6f f4358
* f4359 = ng_over_el_WI_2017; expected 0.3613263296126067
scalar f4359 = f4357/f4358
display "ng_over_el_WI_2017 = " %20.6f f4359
* f4360 = ng_WV_2017; expected 211100000.0
quietly summarize value if role == "ng_WV_2017"
assert r(N) == 1
scalar f4360 = r(mean)
display "ng_WV_2017 = " %20.6f f4360
* f4361 = el_WV_2017; expected 1229700000.0
quietly summarize value if role == "el_WV_2017"
assert r(N) == 1
scalar f4361 = r(mean)
display "el_WV_2017 = " %20.6f f4361
* f4362 = ng_over_el_WV_2017; expected 0.17166788647637635
scalar f4362 = f4360/f4361
display "ng_over_el_WV_2017 = " %20.6f f4362
* f4363 = ng_WY_2017; expected 113100000.0
quietly summarize value if role == "ng_WY_2017"
assert r(N) == 1
scalar f4363 = r(mean)
display "ng_WY_2017 = " %20.6f f4363
* f4364 = el_WY_2017; expected 315300000.0
quietly summarize value if role == "el_WY_2017"
assert r(N) == 1
scalar f4364 = r(mean)
display "el_WY_2017 = " %20.6f f4364
* f4365 = ng_over_el_WY_2017; expected 0.3587059942911513
scalar f4365 = f4363/f4364
display "ng_over_el_WY_2017 = " %20.6f f4365
* f4366 = ng_US_2017; expected 48103800000.0
quietly summarize value if role == "ng_US_2017"
assert r(N) == 1
scalar f4366 = r(mean)
display "ng_US_2017 = " %20.6f f4366
* f4367 = el_US_2017; expected 177661200000.0
quietly summarize value if role == "el_US_2017"
assert r(N) == 1
scalar f4367 = r(mean)
display "el_US_2017 = " %20.6f f4367
* f4368 = ng_over_el_US_2017; expected 0.2707614268056278
scalar f4368 = f4366/f4367
display "ng_over_el_US_2017 = " %20.6f f4368
* f4369 = ng_AK_2018; expected 204500000.0
quietly summarize value if role == "ng_AK_2018"
assert r(N) == 1
scalar f4369 = r(mean)
display "ng_AK_2018 = " %20.6f f4369
* f4370 = el_AK_2018; expected 433200000.0
quietly summarize value if role == "el_AK_2018"
assert r(N) == 1
scalar f4370 = r(mean)
display "el_AK_2018 = " %20.6f f4370
* f4371 = ng_over_el_AK_2018; expected 0.47206832871652815
scalar f4371 = f4369/f4370
display "ng_over_el_AK_2018 = " %20.6f f4371
* f4372 = ng_AL_2018; expected 528500000.0
quietly summarize value if role == "ng_AL_2018"
assert r(N) == 1
scalar f4372 = r(mean)
display "ng_AL_2018 = " %20.6f f4372
* f4373 = el_AL_2018; expected 4027600000.0
quietly summarize value if role == "el_AL_2018"
assert r(N) == 1
scalar f4373 = r(mean)
display "el_AL_2018 = " %20.6f f4373
* f4374 = ng_over_el_AL_2018; expected 0.13121958486443538
scalar f4374 = f4372/f4373
display "ng_over_el_AL_2018 = " %20.6f f4374
* f4375 = ng_AR_2018; expected 411700000.0
quietly summarize value if role == "ng_AR_2018"
assert r(N) == 1
scalar f4375 = r(mean)
display "ng_AR_2018 = " %20.6f f4375
* f4376 = el_AR_2018; expected 1888700000.0
quietly summarize value if role == "el_AR_2018"
assert r(N) == 1
scalar f4376 = r(mean)
display "el_AR_2018 = " %20.6f f4376
* f4377 = ng_over_el_AR_2018; expected 0.21798062159157092
scalar f4377 = f4375/f4376
display "ng_over_el_AR_2018 = " %20.6f f4377
* f4378 = ng_AZ_2018; expected 539200000.0
quietly summarize value if role == "ng_AZ_2018"
assert r(N) == 1
scalar f4378 = r(mean)
display "ng_AZ_2018 = " %20.6f f4378
* f4379 = el_AZ_2018; expected 4425200000.0
quietly summarize value if role == "el_AZ_2018"
assert r(N) == 1
scalar f4379 = r(mean)
display "el_AZ_2018 = " %20.6f f4379
* f4380 = ng_over_el_AZ_2018; expected 0.12184760010846968
scalar f4380 = f4378/f4379
display "ng_over_el_AZ_2018 = " %20.6f f4380
* f4381 = ng_CA_2018; expected 5214200000.0
quietly summarize value if role == "ng_CA_2018"
assert r(N) == 1
scalar f4381 = r(mean)
display "ng_CA_2018 = " %20.6f f4381
* f4382 = el_CA_2018; expected 16782200000.0
quietly summarize value if role == "el_CA_2018"
assert r(N) == 1
scalar f4382 = r(mean)
display "el_CA_2018 = " %20.6f f4382
* f4383 = ng_over_el_CA_2018; expected 0.31069823980169464
scalar f4383 = f4381/f4382
display "ng_over_el_CA_2018 = " %20.6f f4383
* f4384 = ng_CO_2018; expected 991900000.0
quietly summarize value if role == "ng_CO_2018"
assert r(N) == 1
scalar f4384 = r(mean)
display "ng_CO_2018 = " %20.6f f4384
* f4385 = el_CO_2018; expected 2342800000.0
quietly summarize value if role == "el_CO_2018"
assert r(N) == 1
scalar f4385 = r(mean)
display "el_CO_2018 = " %20.6f f4385
* f4386 = ng_over_el_CO_2018; expected 0.42338227761652725
scalar f4386 = f4384/f4385
display "ng_over_el_CO_2018 = " %20.6f f4386
* f4387 = ng_CT_2018; expected 739200000.0
quietly summarize value if role == "ng_CT_2018"
assert r(N) == 1
scalar f4387 = r(mean)
display "ng_CT_2018 = " %20.6f f4387
* f4388 = el_CT_2018; expected 2769100000.0
quietly summarize value if role == "el_CT_2018"
assert r(N) == 1
scalar f4388 = r(mean)
display "el_CT_2018 = " %20.6f f4388
* f4389 = ng_over_el_CT_2018; expected 0.2669459391137915
scalar f4389 = f4387/f4388
display "ng_over_el_CT_2018 = " %20.6f f4389
* f4390 = ng_DC_2018; expected 154500000.0
quietly summarize value if role == "ng_DC_2018"
assert r(N) == 1
scalar f4390 = r(mean)
display "ng_DC_2018 = " %20.6f f4390
* f4391 = el_DC_2018; expected 332900000.0
quietly summarize value if role == "el_DC_2018"
assert r(N) == 1
scalar f4391 = r(mean)
display "el_DC_2018 = " %20.6f f4391
* f4392 = ng_over_el_DC_2018; expected 0.464103334334635
scalar f4392 = f4390/f4391
display "ng_over_el_DC_2018 = " %20.6f f4392
* f4393 = ng_DE_2018; expected 152200000.0
quietly summarize value if role == "ng_DE_2018"
assert r(N) == 1
scalar f4393 = r(mean)
display "ng_DE_2018 = " %20.6f f4393
* f4394 = el_DE_2018; expected 635400000.0
quietly summarize value if role == "el_DE_2018"
assert r(N) == 1
scalar f4394 = r(mean)
display "el_DE_2018 = " %20.6f f4394
* f4395 = ng_over_el_DE_2018; expected 0.23953415171545483
scalar f4395 = f4393/f4394
display "ng_over_el_DE_2018 = " %20.6f f4395
* f4396 = ng_FL_2018; expected 364700000.0
quietly summarize value if role == "ng_FL_2018"
assert r(N) == 1
scalar f4396 = r(mean)
display "ng_FL_2018 = " %20.6f f4396
* f4397 = el_FL_2018; expected 14485300000.0
quietly summarize value if role == "el_FL_2018"
assert r(N) == 1
scalar f4397 = r(mean)
display "el_FL_2018 = " %20.6f f4397
* f4398 = ng_over_el_FL_2018; expected 0.025177248658985317
scalar f4398 = f4396/f4397
display "ng_over_el_FL_2018 = " %20.6f f4398
* f4399 = ng_GA_2018; expected 1860500000.0
quietly summarize value if role == "ng_GA_2018"
assert r(N) == 1
scalar f4399 = r(mean)
display "ng_GA_2018 = " %20.6f f4399
* f4400 = el_GA_2018; expected 6847300000.0
quietly summarize value if role == "el_GA_2018"
assert r(N) == 1
scalar f4400 = r(mean)
display "el_GA_2018 = " %20.6f f4400
* f4401 = ng_over_el_GA_2018; expected 0.2717129379463438
scalar f4401 = f4399/f4400
display "ng_over_el_GA_2018 = " %20.6f f4401
* f4402 = ng_HI_2018; expected 25700000.0
quietly summarize value if role == "ng_HI_2018"
assert r(N) == 1
scalar f4402 = r(mean)
display "ng_HI_2018 = " %20.6f f4402
* f4403 = el_HI_2018; expected 880200000.0
quietly summarize value if role == "el_HI_2018"
assert r(N) == 1
scalar f4403 = r(mean)
display "el_HI_2018 = " %20.6f f4403
* f4404 = ng_over_el_HI_2018; expected 0.029197909566007724
scalar f4404 = f4402/f4403
display "ng_over_el_HI_2018 = " %20.6f f4404
* f4405 = ng_IA_2018; expected 634300000.0
quietly summarize value if role == "ng_IA_2018"
assert r(N) == 1
scalar f4405 = r(mean)
display "ng_IA_2018 = " %20.6f f4405
* f4406 = el_IA_2018; expected 1817100000.0
quietly summarize value if role == "el_IA_2018"
assert r(N) == 1
scalar f4406 = r(mean)
display "el_IA_2018 = " %20.6f f4406
* f4407 = ng_over_el_IA_2018; expected 0.349072698255462
scalar f4407 = f4405/f4406
display "ng_over_el_IA_2018 = " %20.6f f4407
* f4408 = ng_ID_2018; expected 195400000.0
quietly summarize value if role == "ng_ID_2018"
assert r(N) == 1
scalar f4408 = r(mean)
display "ng_ID_2018 = " %20.6f f4408
* f4409 = el_ID_2018; expected 855200000.0
quietly summarize value if role == "el_ID_2018"
assert r(N) == 1
scalar f4409 = r(mean)
display "el_ID_2018 = " %20.6f f4409
* f4410 = ng_over_el_ID_2018; expected 0.2284845650140318
scalar f4410 = f4408/f4409
display "ng_over_el_ID_2018 = " %20.6f f4410
* f4411 = ng_IL_2018; expected 3571500000.0
quietly summarize value if role == "ng_IL_2018"
assert r(N) == 1
scalar f4411 = r(mean)
display "ng_IL_2018 = " %20.6f f4411
* f4412 = el_IL_2018; expected 6028500000.0
quietly summarize value if role == "el_IL_2018"
assert r(N) == 1
scalar f4412 = r(mean)
display "el_IL_2018 = " %20.6f f4412
* f4413 = ng_over_el_IL_2018; expected 0.5924359293356556
scalar f4413 = f4411/f4412
display "ng_over_el_IL_2018 = " %20.6f f4413
* f4414 = ng_IN_2018; expected 1257500000.0
quietly summarize value if role == "ng_IN_2018"
assert r(N) == 1
scalar f4414 = r(mean)
display "ng_IN_2018 = " %20.6f f4414
* f4415 = el_IN_2018; expected 4239900000.0
quietly summarize value if role == "el_IN_2018"
assert r(N) == 1
scalar f4415 = r(mean)
display "el_IN_2018 = " %20.6f f4415
* f4416 = ng_over_el_IN_2018; expected 0.296587183659992
scalar f4416 = f4414/f4415
display "ng_over_el_IN_2018 = " %20.6f f4416
* f4417 = ng_KS_2018; expected 683400000.0
quietly summarize value if role == "ng_KS_2018"
assert r(N) == 1
scalar f4417 = r(mean)
display "ng_KS_2018 = " %20.6f f4417
* f4418 = el_KS_2018; expected 1894100000.0
quietly summarize value if role == "el_KS_2018"
assert r(N) == 1
scalar f4418 = r(mean)
display "el_KS_2018 = " %20.6f f4418
* f4419 = ng_over_el_KS_2018; expected 0.36080460376960033
scalar f4419 = f4417/f4418
display "ng_over_el_KS_2018 = " %20.6f f4419
* f4420 = ng_KY_2018; expected 543600000.0
quietly summarize value if role == "ng_KY_2018"
assert r(N) == 1
scalar f4420 = r(mean)
display "ng_KY_2018 = " %20.6f f4420
* f4421 = el_KY_2018; expected 2936400000.0
quietly summarize value if role == "el_KY_2018"
assert r(N) == 1
scalar f4421 = r(mean)
display "el_KY_2018 = " %20.6f f4421
* f4422 = ng_over_el_KY_2018; expected 0.18512464241928892
scalar f4422 = f4420/f4421
display "ng_over_el_KY_2018 = " %20.6f f4422
* f4423 = ng_LA_2018; expected 440800000.0
quietly summarize value if role == "ng_LA_2018"
assert r(N) == 1
scalar f4423 = r(mean)
display "ng_LA_2018 = " %20.6f f4423
* f4424 = el_LA_2018; expected 3074100000.0
quietly summarize value if role == "el_LA_2018"
assert r(N) == 1
scalar f4424 = r(mean)
display "el_LA_2018 = " %20.6f f4424
* f4425 = ng_over_el_LA_2018; expected 0.14339156175791287
scalar f4425 = f4423/f4424
display "ng_over_el_LA_2018 = " %20.6f f4425
* f4426 = ng_MA_2018; expected 2015700000.0
quietly summarize value if role == "ng_MA_2018"
assert r(N) == 1
scalar f4426 = r(mean)
display "ng_MA_2018 = " %20.6f f4426
* f4427 = el_MA_2018; expected 4383400000.0
quietly summarize value if role == "el_MA_2018"
assert r(N) == 1
scalar f4427 = r(mean)
display "el_MA_2018 = " %20.6f f4427
* f4428 = ng_over_el_MA_2018; expected 0.4598485194141534
scalar f4428 = f4426/f4427
display "ng_over_el_MA_2018 = " %20.6f f4428
* f4429 = ng_MD_2018; expected 1018600000.0
quietly summarize value if role == "ng_MD_2018"
assert r(N) == 1
scalar f4429 = r(mean)
display "ng_MD_2018 = " %20.6f f4429
* f4430 = el_MD_2018; expected 3741600000.0
quietly summarize value if role == "el_MD_2018"
assert r(N) == 1
scalar f4430 = r(mean)
display "el_MD_2018 = " %20.6f f4430
* f4431 = ng_over_el_MD_2018; expected 0.2722364763737439
scalar f4431 = f4429/f4430
display "ng_over_el_MD_2018 = " %20.6f f4431
* f4432 = ng_ME_2018; expected 50200000.0
quietly summarize value if role == "ng_ME_2018"
assert r(N) == 1
scalar f4432 = r(mean)
display "ng_ME_2018 = " %20.6f f4432
* f4433 = el_ME_2018; expected 820600000.0
quietly summarize value if role == "el_ME_2018"
assert r(N) == 1
scalar f4433 = r(mean)
display "el_ME_2018 = " %20.6f f4433
* f4434 = ng_over_el_ME_2018; expected 0.06117475018279308
scalar f4434 = f4432/f4433
display "ng_over_el_ME_2018 = " %20.6f f4434
* f4435 = ng_MI_2018; expected 2677800000.0
quietly summarize value if role == "ng_MI_2018"
assert r(N) == 1
scalar f4435 = r(mean)
display "ng_MI_2018 = " %20.6f f4435
* f4436 = el_MI_2018; expected 5426800000.0
quietly summarize value if role == "el_MI_2018"
assert r(N) == 1
scalar f4436 = r(mean)
display "el_MI_2018 = " %20.6f f4436
* f4437 = ng_over_el_MI_2018; expected 0.4934399646200339
scalar f4437 = f4435/f4436
display "ng_over_el_MI_2018 = " %20.6f f4437
* f4438 = ng_MN_2018; expected 1228800000.0
quietly summarize value if role == "ng_MN_2018"
assert r(N) == 1
scalar f4438 = r(mean)
display "ng_MN_2018 = " %20.6f f4438
* f4439 = el_MN_2018; expected 3001400000.0
quietly summarize value if role == "el_MN_2018"
assert r(N) == 1
scalar f4439 = r(mean)
display "el_MN_2018 = " %20.6f f4439
* f4440 = ng_over_el_MN_2018; expected 0.409408942493503
scalar f4440 = f4438/f4439
display "ng_over_el_MN_2018 = " %20.6f f4440
* f4441 = ng_MO_2018; expected 1181500000.0
quietly summarize value if role == "ng_MO_2018"
assert r(N) == 1
scalar f4441 = r(mean)
display "ng_MO_2018 = " %20.6f f4441
* f4442 = el_MO_2018; expected 4248600000.0
quietly summarize value if role == "el_MO_2018"
assert r(N) == 1
scalar f4442 = r(mean)
display "el_MO_2018 = " %20.6f f4442
* f4443 = ng_over_el_MO_2018; expected 0.2780916066468955
scalar f4443 = f4441/f4442
display "ng_over_el_MO_2018 = " %20.6f f4443
* f4444 = ng_MS_2018; expected 255000000.0
quietly summarize value if role == "ng_MS_2018"
assert r(N) == 1
scalar f4444 = r(mean)
display "ng_MS_2018 = " %20.6f f4444
* f4445 = el_MS_2018; expected 2146500000.0
quietly summarize value if role == "el_MS_2018"
assert r(N) == 1
scalar f4445 = r(mean)
display "el_MS_2018 = " %20.6f f4445
* f4446 = ng_over_el_MS_2018; expected 0.1187980433263452
scalar f4446 = f4444/f4445
display "ng_over_el_MS_2018 = " %20.6f f4446
* f4447 = ng_MT_2018; expected 165600000.0
quietly summarize value if role == "ng_MT_2018"
assert r(N) == 1
scalar f4447 = r(mean)
display "ng_MT_2018 = " %20.6f f4447
* f4448 = el_MT_2018; expected 569800000.0
quietly summarize value if role == "el_MT_2018"
assert r(N) == 1
scalar f4448 = r(mean)
display "el_MT_2018 = " %20.6f f4448
* f4449 = ng_over_el_MT_2018; expected 0.29062829062829065
scalar f4449 = f4447/f4448
display "ng_over_el_MT_2018 = " %20.6f f4449
* f4450 = ng_NC_2018; expected 887200000.0
quietly summarize value if role == "ng_NC_2018"
assert r(N) == 1
scalar f4450 = r(mean)
display "ng_NC_2018 = " %20.6f f4450
* f4451 = el_NC_2018; expected 6834700000.0
quietly summarize value if role == "el_NC_2018"
assert r(N) == 1
scalar f4451 = r(mean)
display "el_NC_2018 = " %20.6f f4451
* f4452 = ng_over_el_NC_2018; expected 0.12980818470452252
scalar f4452 = f4450/f4451
display "ng_over_el_NC_2018 = " %20.6f f4452
* f4453 = ng_ND_2018; expected 91300000.0
quietly summarize value if role == "ng_ND_2018"
assert r(N) == 1
scalar f4453 = r(mean)
display "ng_ND_2018 = " %20.6f f4453
* f4454 = el_ND_2018; expected 526100000.0
quietly summarize value if role == "el_ND_2018"
assert r(N) == 1
scalar f4454 = r(mean)
display "el_ND_2018 = " %20.6f f4454
* f4455 = ng_over_el_ND_2018; expected 0.17354115187226762
scalar f4455 = f4453/f4454
display "ng_over_el_ND_2018 = " %20.6f f4455
* f4456 = ng_NE_2018; expected 361900000.0
quietly summarize value if role == "ng_NE_2018"
assert r(N) == 1
scalar f4456 = r(mean)
display "ng_NE_2018 = " %20.6f f4456
* f4457 = el_NE_2018; expected 1114400000.0
quietly summarize value if role == "el_NE_2018"
assert r(N) == 1
scalar f4457 = r(mean)
display "el_NE_2018 = " %20.6f f4457
* f4458 = ng_over_el_NE_2018; expected 0.32474874371859297
scalar f4458 = f4456/f4457
display "ng_over_el_NE_2018 = " %20.6f f4458
* f4459 = ng_NH_2018; expected 124900000.0
quietly summarize value if role == "ng_NH_2018"
assert r(N) == 1
scalar f4459 = r(mean)
display "ng_NH_2018 = " %20.6f f4459
* f4460 = el_NH_2018; expected 913600000.0
quietly summarize value if role == "el_NH_2018"
assert r(N) == 1
scalar f4460 = r(mean)
display "el_NH_2018 = " %20.6f f4460
* f4461 = ng_over_el_NH_2018; expected 0.13671190893169877
scalar f4461 = f4459/f4460
display "ng_over_el_NH_2018 = " %20.6f f4461
* f4462 = ng_NJ_2018; expected 2250500000.0
quietly summarize value if role == "ng_NJ_2018"
assert r(N) == 1
scalar f4462 = r(mean)
display "ng_NJ_2018 = " %20.6f f4462
* f4463 = el_NJ_2018; expected 4550400000.0
quietly summarize value if role == "el_NJ_2018"
assert r(N) == 1
scalar f4463 = r(mean)
display "el_NJ_2018 = " %20.6f f4463
* f4464 = ng_over_el_NJ_2018; expected 0.49457190576652604
scalar f4464 = f4462/f4463
display "ng_over_el_NJ_2018 = " %20.6f f4464
* f4465 = ng_NM_2018; expected 271700000.0
quietly summarize value if role == "ng_NM_2018"
assert r(N) == 1
scalar f4465 = r(mean)
display "ng_NM_2018 = " %20.6f f4465
* f4466 = el_NM_2018; expected 865800000.0
quietly summarize value if role == "el_NM_2018"
assert r(N) == 1
scalar f4466 = r(mean)
display "el_NM_2018 = " %20.6f f4466
* f4467 = ng_over_el_NM_2018; expected 0.3138138138138138
scalar f4467 = f4465/f4466
display "ng_over_el_NM_2018 = " %20.6f f4467
* f4468 = ng_NV_2018; expected 386600000.0
quietly summarize value if role == "ng_NV_2018"
assert r(N) == 1
scalar f4468 = r(mean)
display "ng_NV_2018 = " %20.6f f4468
* f4469 = el_NV_2018; expected 1593400000.0
quietly summarize value if role == "el_NV_2018"
assert r(N) == 1
scalar f4469 = r(mean)
display "el_NV_2018 = " %20.6f f4469
* f4470 = ng_over_el_NV_2018; expected 0.24262583155516507
scalar f4470 = f4468/f4469
display "ng_over_el_NV_2018 = " %20.6f f4470
* f4471 = ng_NY_2018; expected 6008000000.0
quietly summarize value if role == "ng_NY_2018"
assert r(N) == 1
scalar f4471 = r(mean)
display "ng_NY_2018 = " %20.6f f4471
* f4472 = el_NY_2018; expected 9658600000.0
quietly summarize value if role == "el_NY_2018"
assert r(N) == 1
scalar f4472 = r(mean)
display "el_NY_2018 = " %20.6f f4472
* f4473 = ng_over_el_NY_2018; expected 0.6220363199635558
scalar f4473 = f4471/f4472
display "ng_over_el_NY_2018 = " %20.6f f4473
* f4474 = ng_OH_2018; expected 2741200000.0
quietly summarize value if role == "ng_OH_2018"
assert r(N) == 1
scalar f4474 = r(mean)
display "ng_OH_2018 = " %20.6f f4474
* f4475 = el_OH_2018; expected 6839800000.0
quietly summarize value if role == "el_OH_2018"
assert r(N) == 1
scalar f4475 = r(mean)
display "el_OH_2018 = " %20.6f f4475
* f4476 = ng_over_el_OH_2018; expected 0.4007719523962689
scalar f4476 = f4474/f4475
display "ng_over_el_OH_2018 = " %20.6f f4476
* f4477 = ng_OK_2018; expected 622900000.0
quietly summarize value if role == "ng_OK_2018"
assert r(N) == 1
scalar f4477 = r(mean)
display "ng_OK_2018 = " %20.6f f4477
* f4478 = el_OK_2018; expected 2484000000.0
quietly summarize value if role == "el_OK_2018"
assert r(N) == 1
scalar f4478 = r(mean)
display "el_OK_2018 = " %20.6f f4478
* f4479 = ng_over_el_OK_2018; expected 0.2507648953301127
scalar f4479 = f4477/f4478
display "ng_over_el_OK_2018 = " %20.6f f4479
* f4480 = ng_OR_2018; expected 454000000.0
quietly summarize value if role == "ng_OR_2018"
assert r(N) == 1
scalar f4480 = r(mean)
display "ng_OR_2018 = " %20.6f f4480
* f4481 = el_OR_2018; expected 2079200000.0
quietly summarize value if role == "el_OR_2018"
assert r(N) == 1
scalar f4481 = r(mean)
display "el_OR_2018 = " %20.6f f4481
* f4482 = ng_over_el_OR_2018; expected 0.2183532127741439
scalar f4482 = f4480/f4481
display "ng_over_el_OR_2018 = " %20.6f f4482
* f4483 = ng_PA_2018; expected 2843100000.0
quietly summarize value if role == "ng_PA_2018"
assert r(N) == 1
scalar f4483 = r(mean)
display "ng_PA_2018 = " %20.6f f4483
* f4484 = el_PA_2018; expected 7764900000.0
quietly summarize value if role == "el_PA_2018"
assert r(N) == 1
scalar f4484 = r(mean)
display "el_PA_2018 = " %20.6f f4484
* f4485 = ng_over_el_PA_2018; expected 0.3661476644902059
scalar f4485 = f4483/f4484
display "ng_over_el_PA_2018 = " %20.6f f4485
* f4486 = ng_RI_2018; expected 321200000.0
quietly summarize value if role == "ng_RI_2018"
assert r(N) == 1
scalar f4486 = r(mean)
display "ng_RI_2018 = " %20.6f f4486
* f4487 = el_RI_2018; expected 642000000.0
quietly summarize value if role == "el_RI_2018"
assert r(N) == 1
scalar f4487 = r(mean)
display "el_RI_2018 = " %20.6f f4487
* f4488 = ng_over_el_RI_2018; expected 0.5003115264797507
scalar f4488 = f4486/f4487
display "ng_over_el_RI_2018 = " %20.6f f4488
* f4489 = ng_SC_2018; expected 430600000.0
quietly summarize value if role == "ng_SC_2018"
assert r(N) == 1
scalar f4489 = r(mean)
display "ng_SC_2018 = " %20.6f f4489
* f4490 = el_SC_2018; expected 3962900000.0
quietly summarize value if role == "el_SC_2018"
assert r(N) == 1
scalar f4490 = r(mean)
display "el_SC_2018 = " %20.6f f4490
* f4491 = ng_over_el_SC_2018; expected 0.10865780110525121
scalar f4491 = f4489/f4490
display "ng_over_el_SC_2018 = " %20.6f f4491
* f4492 = ng_SD_2018; expected 109400000.0
quietly summarize value if role == "ng_SD_2018"
assert r(N) == 1
scalar f4492 = r(mean)
display "ng_SD_2018 = " %20.6f f4492
* f4493 = el_SD_2018; expected 581800000.0
quietly summarize value if role == "el_SD_2018"
assert r(N) == 1
scalar f4493 = r(mean)
display "el_SD_2018 = " %20.6f f4493
* f4494 = ng_over_el_SD_2018; expected 0.1880371261601925
scalar f4494 = f4492/f4493
display "ng_over_el_SD_2018 = " %20.6f f4494
* f4495 = ng_TN_2018; expected 707600000.0
quietly summarize value if role == "ng_TN_2018"
assert r(N) == 1
scalar f4495 = r(mean)
display "ng_TN_2018 = " %20.6f f4495
* f4496 = el_TN_2018; expected 4751700000.0
quietly summarize value if role == "el_TN_2018"
assert r(N) == 1
scalar f4496 = r(mean)
display "el_TN_2018 = " %20.6f f4496
* f4497 = ng_over_el_TN_2018; expected 0.1489151251131174
scalar f4497 = f4495/f4496
display "ng_over_el_TN_2018 = " %20.6f f4497
* f4498 = ng_TX_2018; expected 2592700000.0
quietly summarize value if role == "ng_TX_2018"
assert r(N) == 1
scalar f4498 = r(mean)
display "ng_TX_2018 = " %20.6f f4498
* f4499 = el_TX_2018; expected 17609600000.0
quietly summarize value if role == "el_TX_2018"
assert r(N) == 1
scalar f4499 = r(mean)
display "el_TX_2018 = " %20.6f f4499
* f4500 = ng_over_el_TX_2018; expected 0.14723219153189168
scalar f4500 = f4498/f4499
display "ng_over_el_TX_2018 = " %20.6f f4500
* f4501 = ng_UT_2018; expected 609400000.0
quietly summarize value if role == "ng_UT_2018"
assert r(N) == 1
scalar f4501 = r(mean)
display "ng_UT_2018 = " %20.6f f4501
* f4502 = el_UT_2018; expected 1011400000.0
quietly summarize value if role == "el_UT_2018"
assert r(N) == 1
scalar f4502 = r(mean)
display "el_UT_2018 = " %20.6f f4502
* f4503 = ng_over_el_UT_2018; expected 0.6025311449475974
scalar f4503 = f4501/f4502
display "ng_over_el_UT_2018 = " %20.6f f4503
* f4504 = ng_VA_2018; expected 1042600000.0
quietly summarize value if role == "ng_VA_2018"
assert r(N) == 1
scalar f4504 = r(mean)
display "ng_VA_2018 = " %20.6f f4504
* f4505 = el_VA_2018; expected 5624500000.0
quietly summarize value if role == "el_VA_2018"
assert r(N) == 1
scalar f4505 = r(mean)
display "el_VA_2018 = " %20.6f f4505
* f4506 = ng_over_el_VA_2018; expected 0.18536758823006488
scalar f4506 = f4504/f4505
display "ng_over_el_VA_2018 = " %20.6f f4506
* f4507 = ng_VT_2018; expected 55700000.0
quietly summarize value if role == "ng_VT_2018"
assert r(N) == 1
scalar f4507 = r(mean)
display "ng_VT_2018 = " %20.6f f4507
* f4508 = el_VT_2018; expected 381300000.0
quietly summarize value if role == "el_VT_2018"
assert r(N) == 1
scalar f4508 = r(mean)
display "el_VT_2018 = " %20.6f f4508
* f4509 = ng_over_el_VT_2018; expected 0.14607920272751115
scalar f4509 = f4507/f4508
display "ng_over_el_VT_2018 = " %20.6f f4509
* f4510 = ng_WA_2018; expected 859100000.0
quietly summarize value if role == "ng_WA_2018"
assert r(N) == 1
scalar f4510 = r(mean)
display "ng_WA_2018 = " %20.6f f4510
* f4511 = el_WA_2018; expected 3446400000.0
quietly summarize value if role == "el_WA_2018"
assert r(N) == 1
scalar f4511 = r(mean)
display "el_WA_2018 = " %20.6f f4511
* f4512 = ng_over_el_WA_2018; expected 0.2492746053853296
scalar f4512 = f4510/f4511
display "ng_over_el_WA_2018 = " %20.6f f4512
* f4513 = ng_WI_2018; expected 1161900000.0
quietly summarize value if role == "ng_WI_2018"
assert r(N) == 1
scalar f4513 = r(mean)
display "ng_WI_2018 = " %20.6f f4513
* f4514 = el_WI_2018; expected 3146100000.0
quietly summarize value if role == "el_WI_2018"
assert r(N) == 1
scalar f4514 = r(mean)
display "el_WI_2018 = " %20.6f f4514
* f4515 = ng_over_el_WI_2018; expected 0.3693143892438257
scalar f4515 = f4513/f4514
display "ng_over_el_WI_2018 = " %20.6f f4515
* f4516 = ng_WV_2018; expected 258400000.0
quietly summarize value if role == "ng_WV_2018"
assert r(N) == 1
scalar f4516 = r(mean)
display "ng_WV_2018 = " %20.6f f4516
* f4517 = el_WV_2018; expected 1306100000.0
quietly summarize value if role == "el_WV_2018"
assert r(N) == 1
scalar f4517 = r(mean)
display "el_WV_2018 = " %20.6f f4517
* f4518 = ng_over_el_WV_2018; expected 0.19784090039047547
scalar f4518 = f4516/f4517
display "ng_over_el_WV_2018 = " %20.6f f4518
* f4519 = ng_WY_2018; expected 113000000.0
quietly summarize value if role == "ng_WY_2018"
assert r(N) == 1
scalar f4519 = r(mean)
display "ng_WY_2018 = " %20.6f f4519
* f4520 = el_WY_2018; expected 310200000.0
quietly summarize value if role == "el_WY_2018"
assert r(N) == 1
scalar f4520 = r(mean)
display "el_WY_2018 = " %20.6f f4520
* f4521 = ng_over_el_WY_2018; expected 0.36428110896196003
scalar f4521 = f4519/f4520
display "ng_over_el_WY_2018 = " %20.6f f4521
* f4522 = ng_US_2018; expected 52411400000.0
quietly summarize value if role == "ng_US_2018"
assert r(N) == 1
scalar f4522 = r(mean)
display "ng_US_2018 = " %20.6f f4522
* f4523 = el_US_2018; expected 189033000000.0
quietly summarize value if role == "el_US_2018"
assert r(N) == 1
scalar f4523 = r(mean)
display "el_US_2018 = " %20.6f f4523
* f4524 = ng_over_el_US_2018; expected 0.2772605841308131
scalar f4524 = f4522/f4523
display "ng_over_el_US_2018 = " %20.6f f4524
* f4525 = ng_AK_2019; expected 199400000.0
quietly summarize value if role == "ng_AK_2019"
assert r(N) == 1
scalar f4525 = r(mean)
display "ng_AK_2019 = " %20.6f f4525
* f4526 = el_AK_2019; expected 441900000.0
quietly summarize value if role == "el_AK_2019"
assert r(N) == 1
scalar f4526 = r(mean)
display "el_AK_2019 = " %20.6f f4526
* f4527 = ng_over_el_AK_2019; expected 0.45123331070377914
scalar f4527 = f4525/f4526
display "ng_over_el_AK_2019 = " %20.6f f4527
* f4528 = ng_AL_2019; expected 478500000.0
quietly summarize value if role == "ng_AL_2019"
assert r(N) == 1
scalar f4528 = r(mean)
display "ng_AL_2019 = " %20.6f f4528
* f4529 = el_AL_2019; expected 4061200000.0
quietly summarize value if role == "el_AL_2019"
assert r(N) == 1
scalar f4529 = r(mean)
display "el_AL_2019 = " %20.6f f4529
* f4530 = ng_over_el_AL_2019; expected 0.11782231852654387
scalar f4530 = f4528/f4529
display "ng_over_el_AL_2019 = " %20.6f f4530
* f4531 = ng_AR_2019; expected 372600000.0
quietly summarize value if role == "ng_AR_2019"
assert r(N) == 1
scalar f4531 = r(mean)
display "ng_AR_2019 = " %20.6f f4531
* f4532 = el_AR_2019; expected 1834900000.0
quietly summarize value if role == "el_AR_2019"
assert r(N) == 1
scalar f4532 = r(mean)
display "el_AR_2019 = " %20.6f f4532
* f4533 = ng_over_el_AR_2019; expected 0.20306283721183715
scalar f4533 = f4531/f4532
display "ng_over_el_AR_2019 = " %20.6f f4533
* f4534 = ng_AZ_2019; expected 566500000.0
quietly summarize value if role == "ng_AZ_2019"
assert r(N) == 1
scalar f4534 = r(mean)
display "ng_AZ_2019 = " %20.6f f4534
* f4535 = el_AZ_2019; expected 4317100000.0
quietly summarize value if role == "el_AZ_2019"
assert r(N) == 1
scalar f4535 = r(mean)
display "el_AZ_2019 = " %20.6f f4535
* f4536 = ng_over_el_AZ_2019; expected 0.1312223483356883
scalar f4536 = f4534/f4535
display "ng_over_el_AZ_2019 = " %20.6f f4536
* f4537 = ng_CA_2019; expected 6017500000.0
quietly summarize value if role == "ng_CA_2019"
assert r(N) == 1
scalar f4537 = r(mean)
display "ng_CA_2019 = " %20.6f f4537
* f4538 = el_CA_2019; expected 16763800000.0
quietly summarize value if role == "el_CA_2019"
assert r(N) == 1
scalar f4538 = r(mean)
display "el_CA_2019 = " %20.6f f4538
* f4539 = ng_over_el_CA_2019; expected 0.3589579928178575
scalar f4539 = f4537/f4538
display "ng_over_el_CA_2019 = " %20.6f f4539
* f4540 = ng_CO_2019; expected 1108700000.0
quietly summarize value if role == "ng_CO_2019"
assert r(N) == 1
scalar f4540 = r(mean)
display "ng_CO_2019 = " %20.6f f4540
* f4541 = el_CO_2019; expected 2362600000.0
quietly summarize value if role == "el_CO_2019"
assert r(N) == 1
scalar f4541 = r(mean)
display "el_CO_2019 = " %20.6f f4541
* f4542 = ng_over_el_CO_2019; expected 0.469271141962245
scalar f4542 = f4540/f4541
display "ng_over_el_CO_2019 = " %20.6f f4542
* f4543 = ng_CT_2019; expected 763100000.0
quietly summarize value if role == "ng_CT_2019"
assert r(N) == 1
scalar f4543 = r(mean)
display "ng_CT_2019 = " %20.6f f4543
* f4544 = el_CT_2019; expected 2732700000.0
quietly summarize value if role == "el_CT_2019"
assert r(N) == 1
scalar f4544 = r(mean)
display "el_CT_2019 = " %20.6f f4544
* f4545 = ng_over_el_CT_2019; expected 0.27924763054854174
scalar f4545 = f4543/f4544
display "ng_over_el_CT_2019 = " %20.6f f4545
* f4546 = ng_DC_2019; expected 154600000.0
quietly summarize value if role == "ng_DC_2019"
assert r(N) == 1
scalar f4546 = r(mean)
display "ng_DC_2019 = " %20.6f f4546
* f4547 = el_DC_2019; expected 330700000.0
quietly summarize value if role == "el_DC_2019"
assert r(N) == 1
scalar f4547 = r(mean)
display "el_DC_2019 = " %20.6f f4547
* f4548 = ng_over_el_DC_2019; expected 0.467493196250378
scalar f4548 = f4546/f4547
display "ng_over_el_DC_2019 = " %20.6f f4548
* f4549 = ng_DE_2019; expected 140900000.0
quietly summarize value if role == "ng_DE_2019"
assert r(N) == 1
scalar f4549 = r(mean)
display "ng_DE_2019 = " %20.6f f4549
* f4550 = el_DE_2019; expected 628000000.0
quietly summarize value if role == "el_DE_2019"
assert r(N) == 1
scalar f4550 = r(mean)
display "el_DE_2019 = " %20.6f f4550
* f4551 = ng_over_el_DE_2019; expected 0.22436305732484077
scalar f4551 = f4549/f4550
display "ng_over_el_DE_2019 = " %20.6f f4551
* f4552 = ng_FL_2019; expected 360200000.0
quietly summarize value if role == "ng_FL_2019"
assert r(N) == 1
scalar f4552 = r(mean)
display "ng_FL_2019 = " %20.6f f4552
* f4553 = el_FL_2019; expected 14882800000.0
quietly summarize value if role == "el_FL_2019"
assert r(N) == 1
scalar f4553 = r(mean)
display "el_FL_2019 = " %20.6f f4553
* f4554 = ng_over_el_FL_2019; expected 0.024202435025667213
scalar f4554 = f4552/f4553
display "ng_over_el_FL_2019 = " %20.6f f4554
* f4555 = ng_GA_2019; expected 1832800000.0
quietly summarize value if role == "ng_GA_2019"
assert r(N) == 1
scalar f4555 = r(mean)
display "ng_GA_2019 = " %20.6f f4555
* f4556 = el_GA_2019; expected 6979100000.0
quietly summarize value if role == "el_GA_2019"
assert r(N) == 1
scalar f4556 = r(mean)
display "el_GA_2019 = " %20.6f f4556
* f4557 = ng_over_el_GA_2019; expected 0.26261265779255205
scalar f4557 = f4555/f4556
display "ng_over_el_GA_2019 = " %20.6f f4557
* f4558 = ng_HI_2019; expected 25400000.0
quietly summarize value if role == "ng_HI_2019"
assert r(N) == 1
scalar f4558 = r(mean)
display "ng_HI_2019 = " %20.6f f4558
* f4559 = el_HI_2019; expected 884800000.0
quietly summarize value if role == "el_HI_2019"
assert r(N) == 1
scalar f4559 = r(mean)
display "el_HI_2019 = " %20.6f f4559
* f4560 = ng_over_el_HI_2019; expected 0.028707052441229657
scalar f4560 = f4558/f4559
display "ng_over_el_HI_2019 = " %20.6f f4560
* f4561 = ng_IA_2019; expected 584600000.0
quietly summarize value if role == "ng_IA_2019"
assert r(N) == 1
scalar f4561 = r(mean)
display "ng_IA_2019 = " %20.6f f4561
* f4562 = el_IA_2019; expected 1805900000.0
quietly summarize value if role == "el_IA_2019"
assert r(N) == 1
scalar f4562 = r(mean)
display "el_IA_2019 = " %20.6f f4562
* f4563 = ng_over_el_IA_2019; expected 0.3237167063514037
scalar f4563 = f4561/f4562
display "ng_over_el_IA_2019 = " %20.6f f4563
* f4564 = ng_ID_2019; expected 200200000.0
quietly summarize value if role == "ng_ID_2019"
assert r(N) == 1
scalar f4564 = r(mean)
display "ng_ID_2019 = " %20.6f f4564
* f4565 = el_ID_2019; expected 860000000.0
quietly summarize value if role == "el_ID_2019"
assert r(N) == 1
scalar f4565 = r(mean)
display "el_ID_2019 = " %20.6f f4565
* f4566 = ng_over_el_ID_2019; expected 0.2327906976744186
scalar f4566 = f4564/f4565
display "ng_over_el_ID_2019 = " %20.6f f4566
* f4567 = ng_IL_2019; expected 3522500000.0
quietly summarize value if role == "ng_IL_2019"
assert r(N) == 1
scalar f4567 = r(mean)
display "ng_IL_2019 = " %20.6f f4567
* f4568 = el_IL_2019; expected 5891000000.0
quietly summarize value if role == "el_IL_2019"
assert r(N) == 1
scalar f4568 = r(mean)
display "el_IL_2019 = " %20.6f f4568
* f4569 = ng_over_el_IL_2019; expected 0.5979460193515532
scalar f4569 = f4567/f4568
display "ng_over_el_IL_2019 = " %20.6f f4569
* f4570 = ng_IN_2019; expected 1239600000.0
quietly summarize value if role == "ng_IN_2019"
assert r(N) == 1
scalar f4570 = r(mean)
display "ng_IN_2019 = " %20.6f f4570
* f4571 = el_IN_2019; expected 4182900000.0
quietly summarize value if role == "el_IN_2019"
assert r(N) == 1
scalar f4571 = r(mean)
display "el_IN_2019 = " %20.6f f4571
* f4572 = ng_over_el_IN_2019; expected 0.2963494226493581
scalar f4572 = f4570/f4571
display "ng_over_el_IN_2019 = " %20.6f f4572
* f4573 = ng_KS_2019; expected 629500000.0
quietly summarize value if role == "ng_KS_2019"
assert r(N) == 1
scalar f4573 = r(mean)
display "ng_KS_2019 = " %20.6f f4573
* f4574 = el_KS_2019; expected 1732700000.0
quietly summarize value if role == "el_KS_2019"
assert r(N) == 1
scalar f4574 = r(mean)
display "el_KS_2019 = " %20.6f f4574
* f4575 = ng_over_el_KS_2019; expected 0.3633058232815837
scalar f4575 = f4573/f4574
display "ng_over_el_KS_2019 = " %20.6f f4575
* f4576 = ng_KY_2019; expected 529200000.0
quietly summarize value if role == "ng_KY_2019"
assert r(N) == 1
scalar f4576 = r(mean)
display "ng_KY_2019 = " %20.6f f4576
* f4577 = el_KY_2019; expected 2869100000.0
quietly summarize value if role == "el_KY_2019"
assert r(N) == 1
scalar f4577 = r(mean)
display "el_KY_2019 = " %20.6f f4577
* f4578 = ng_over_el_KY_2019; expected 0.1844480847652574
scalar f4578 = f4576/f4577
display "ng_over_el_KY_2019 = " %20.6f f4578
* f4579 = ng_LA_2019; expected 412900000.0
quietly summarize value if role == "ng_LA_2019"
assert r(N) == 1
scalar f4579 = r(mean)
display "ng_LA_2019 = " %20.6f f4579
* f4580 = el_LA_2019; expected 3035100000.0
quietly summarize value if role == "el_LA_2019"
assert r(N) == 1
scalar f4580 = r(mean)
display "el_LA_2019 = " %20.6f f4580
* f4581 = ng_over_el_LA_2019; expected 0.13604164607426444
scalar f4581 = f4579/f4580
display "ng_over_el_LA_2019 = " %20.6f f4581
* f4582 = ng_MA_2019; expected 1988900000.0
quietly summarize value if role == "ng_MA_2019"
assert r(N) == 1
scalar f4582 = r(mean)
display "ng_MA_2019 = " %20.6f f4582
* f4583 = el_MA_2019; expected 4233100000.0
quietly summarize value if role == "el_MA_2019"
assert r(N) == 1
scalar f4583 = r(mean)
display "el_MA_2019 = " %20.6f f4583
* f4584 = ng_over_el_MA_2019; expected 0.4698447945949777
scalar f4584 = f4582/f4583
display "ng_over_el_MA_2019 = " %20.6f f4584
* f4585 = ng_MD_2019; expected 1027200000.0
quietly summarize value if role == "ng_MD_2019"
assert r(N) == 1
scalar f4585 = r(mean)
display "ng_MD_2019 = " %20.6f f4585
* f4586 = el_MD_2019; expected 3611300000.0
quietly summarize value if role == "el_MD_2019"
assert r(N) == 1
scalar f4586 = r(mean)
display "el_MD_2019 = " %20.6f f4586
* f4587 = ng_over_el_MD_2019; expected 0.28444050618890704
scalar f4587 = f4585/f4586
display "ng_over_el_MD_2019 = " %20.6f f4587
* f4588 = ng_ME_2019; expected 50300000.0
quietly summarize value if role == "ng_ME_2019"
assert r(N) == 1
scalar f4588 = r(mean)
display "ng_ME_2019 = " %20.6f f4588
* f4589 = el_ME_2019; expected 857600000.0
quietly summarize value if role == "el_ME_2019"
assert r(N) == 1
scalar f4589 = r(mean)
display "el_ME_2019 = " %20.6f f4589
* f4590 = ng_over_el_ME_2019; expected 0.05865205223880597
scalar f4590 = f4588/f4589
display "ng_over_el_ME_2019 = " %20.6f f4590
* f4591 = ng_MI_2019; expected 2684600000.0
quietly summarize value if role == "ng_MI_2019"
assert r(N) == 1
scalar f4591 = r(mean)
display "ng_MI_2019 = " %20.6f f4591
* f4592 = el_MI_2019; expected 5273100000.0
quietly summarize value if role == "el_MI_2019"
assert r(N) == 1
scalar f4592 = r(mean)
display "el_MI_2019 = " %20.6f f4592
* f4593 = ng_over_el_MI_2019; expected 0.5091122868900647
scalar f4593 = f4591/f4592
display "ng_over_el_MI_2019 = " %20.6f f4593
* f4594 = ng_MN_2019; expected 1165300000.0
quietly summarize value if role == "ng_MN_2019"
assert r(N) == 1
scalar f4594 = r(mean)
display "ng_MN_2019 = " %20.6f f4594
* f4595 = el_MN_2019; expected 2906600000.0
quietly summarize value if role == "el_MN_2019"
assert r(N) == 1
scalar f4595 = r(mean)
display "el_MN_2019 = " %20.6f f4595
* f4596 = ng_over_el_MN_2019; expected 0.4009151586045552
scalar f4596 = f4594/f4595
display "ng_over_el_MN_2019 = " %20.6f f4596
* f4597 = ng_MO_2019; expected 1151500000.0
quietly summarize value if role == "ng_MO_2019"
assert r(N) == 1
scalar f4597 = r(mean)
display "ng_MO_2019 = " %20.6f f4597
* f4598 = el_MO_2019; expected 3975600000.0
quietly summarize value if role == "el_MO_2019"
assert r(N) == 1
scalar f4598 = r(mean)
display "el_MO_2019 = " %20.6f f4598
* f4599 = ng_over_el_MO_2019; expected 0.2896418150719388
scalar f4599 = f4597/f4598
display "ng_over_el_MO_2019 = " %20.6f f4599
* f4600 = ng_MS_2019; expected 245100000.0
quietly summarize value if role == "ng_MS_2019"
assert r(N) == 1
scalar f4600 = r(mean)
display "ng_MS_2019 = " %20.6f f4600
* f4601 = el_MS_2019; expected 2108800000.0
quietly summarize value if role == "el_MS_2019"
assert r(N) == 1
scalar f4601 = r(mean)
display "el_MS_2019 = " %20.6f f4601
* f4602 = ng_over_el_MS_2019; expected 0.11622723823975721
scalar f4602 = f4600/f4601
display "ng_over_el_MS_2019 = " %20.6f f4602
* f4603 = ng_MT_2019; expected 169700000.0
quietly summarize value if role == "ng_MT_2019"
assert r(N) == 1
scalar f4603 = r(mean)
display "ng_MT_2019 = " %20.6f f4603
* f4604 = el_MT_2019; expected 590900000.0
quietly summarize value if role == "el_MT_2019"
assert r(N) == 1
scalar f4604 = r(mean)
display "el_MT_2019 = " %20.6f f4604
* f4605 = ng_over_el_MT_2019; expected 0.2871890336774412
scalar f4605 = f4603/f4604
display "ng_over_el_MT_2019 = " %20.6f f4605
* f4606 = ng_NC_2019; expected 875200000.0
quietly summarize value if role == "ng_NC_2019"
assert r(N) == 1
scalar f4606 = r(mean)
display "ng_NC_2019 = " %20.6f f4606
* f4607 = el_NC_2019; expected 6834000000.0
quietly summarize value if role == "el_NC_2019"
assert r(N) == 1
scalar f4607 = r(mean)
display "el_NC_2019 = " %20.6f f4607
* f4608 = ng_over_el_NC_2019; expected 0.12806555458004096
scalar f4608 = f4606/f4607
display "ng_over_el_NC_2019 = " %20.6f f4608
* f4609 = ng_ND_2019; expected 91900000.0
quietly summarize value if role == "ng_ND_2019"
assert r(N) == 1
scalar f4609 = r(mean)
display "ng_ND_2019 = " %20.6f f4609
* f4610 = el_ND_2019; expected 528000000.0
quietly summarize value if role == "el_ND_2019"
assert r(N) == 1
scalar f4610 = r(mean)
display "el_ND_2019 = " %20.6f f4610
* f4611 = ng_over_el_ND_2019; expected 0.1740530303030303
scalar f4611 = f4609/f4610
display "ng_over_el_ND_2019 = " %20.6f f4611
* f4612 = ng_NE_2019; expected 328900000.0
quietly summarize value if role == "ng_NE_2019"
assert r(N) == 1
scalar f4612 = r(mean)
display "ng_NE_2019 = " %20.6f f4612
* f4613 = el_NE_2019; expected 1109700000.0
quietly summarize value if role == "el_NE_2019"
assert r(N) == 1
scalar f4613 = r(mean)
display "el_NE_2019 = " %20.6f f4613
* f4614 = ng_over_el_NE_2019; expected 0.2963864107416419
scalar f4614 = f4612/f4613
display "ng_over_el_NE_2019 = " %20.6f f4614
* f4615 = ng_NH_2019; expected 126500000.0
quietly summarize value if role == "ng_NH_2019"
assert r(N) == 1
scalar f4615 = r(mean)
display "ng_NH_2019 = " %20.6f f4615
* f4616 = el_NH_2019; expected 903600000.0
quietly summarize value if role == "el_NH_2019"
assert r(N) == 1
scalar f4616 = r(mean)
display "el_NH_2019 = " %20.6f f4616
* f4617 = ng_over_el_NH_2019; expected 0.13999557326250553
scalar f4617 = f4615/f4616
display "ng_over_el_NH_2019 = " %20.6f f4617
* f4618 = ng_NJ_2019; expected 2326000000.0
quietly summarize value if role == "ng_NJ_2019"
assert r(N) == 1
scalar f4618 = r(mean)
display "ng_NJ_2019 = " %20.6f f4618
* f4619 = el_NJ_2019; expected 4535000000.0
quietly summarize value if role == "el_NJ_2019"
assert r(N) == 1
scalar f4619 = r(mean)
display "el_NJ_2019 = " %20.6f f4619
* f4620 = ng_over_el_NJ_2019; expected 0.5128996692392502
scalar f4620 = f4618/f4619
display "ng_over_el_NJ_2019 = " %20.6f f4620
* f4621 = ng_NM_2019; expected 271300000.0
quietly summarize value if role == "ng_NM_2019"
assert r(N) == 1
scalar f4621 = r(mean)
display "ng_NM_2019 = " %20.6f f4621
* f4622 = el_NM_2019; expected 859700000.0
quietly summarize value if role == "el_NM_2019"
assert r(N) == 1
scalar f4622 = r(mean)
display "el_NM_2019 = " %20.6f f4622
* f4623 = ng_over_el_NM_2019; expected 0.31557520065139
scalar f4623 = f4621/f4622
display "ng_over_el_NM_2019 = " %20.6f f4623
* f4624 = ng_NV_2019; expected 455300000.0
quietly summarize value if role == "ng_NV_2019"
assert r(N) == 1
scalar f4624 = r(mean)
display "ng_NV_2019 = " %20.6f f4624
* f4625 = el_NV_2019; expected 1544700000.0
quietly summarize value if role == "el_NV_2019"
assert r(N) == 1
scalar f4625 = r(mean)
display "el_NV_2019 = " %20.6f f4625
* f4626 = ng_over_el_NV_2019; expected 0.2947497896031592
scalar f4626 = f4624/f4625
display "ng_over_el_NV_2019 = " %20.6f f4626
* f4627 = ng_NY_2019; expected 5972300000.0
quietly summarize value if role == "ng_NY_2019"
assert r(N) == 1
scalar f4627 = r(mean)
display "ng_NY_2019 = " %20.6f f4627
* f4628 = el_NY_2019; expected 8995400000.0
quietly summarize value if role == "el_NY_2019"
assert r(N) == 1
scalar f4628 = r(mean)
display "el_NY_2019 = " %20.6f f4628
* f4629 = ng_over_el_NY_2019; expected 0.6639282299842142
scalar f4629 = f4627/f4628
display "ng_over_el_NY_2019 = " %20.6f f4629
* f4630 = ng_OH_2019; expected 2779000000.0
quietly summarize value if role == "ng_OH_2019"
assert r(N) == 1
scalar f4630 = r(mean)
display "ng_OH_2019 = " %20.6f f4630
* f4631 = el_OH_2019; expected 6464500000.0
quietly summarize value if role == "el_OH_2019"
assert r(N) == 1
scalar f4631 = r(mean)
display "el_OH_2019 = " %20.6f f4631
* f4632 = ng_over_el_OH_2019; expected 0.4298863021115322
scalar f4632 = f4630/f4631
display "ng_over_el_OH_2019 = " %20.6f f4632
* f4633 = ng_OK_2019; expected 638400000.0
quietly summarize value if role == "ng_OK_2019"
assert r(N) == 1
scalar f4633 = r(mean)
display "ng_OK_2019 = " %20.6f f4633
* f4634 = el_OK_2019; expected 2429700000.0
quietly summarize value if role == "el_OK_2019"
assert r(N) == 1
scalar f4634 = r(mean)
display "el_OK_2019 = " %20.6f f4634
* f4635 = ng_over_el_OK_2019; expected 0.2627484874675886
scalar f4635 = f4633/f4634
display "ng_over_el_OK_2019 = " %20.6f f4635
* f4636 = ng_OR_2019; expected 477800000.0
quietly summarize value if role == "ng_OR_2019"
assert r(N) == 1
scalar f4636 = r(mean)
display "ng_OR_2019 = " %20.6f f4636
* f4637 = el_OR_2019; expected 2123900000.0
quietly summarize value if role == "el_OR_2019"
assert r(N) == 1
scalar f4637 = r(mean)
display "el_OR_2019 = " %20.6f f4637
* f4638 = ng_over_el_OR_2019; expected 0.2249635105230943
scalar f4638 = f4636/f4637
display "ng_over_el_OR_2019 = " %20.6f f4638
* f4639 = ng_PA_2019; expected 2768600000.0
quietly summarize value if role == "ng_PA_2019"
assert r(N) == 1
scalar f4639 = r(mean)
display "ng_PA_2019 = " %20.6f f4639
* f4640 = el_PA_2019; expected 7508600000.0
quietly summarize value if role == "el_PA_2019"
assert r(N) == 1
scalar f4640 = r(mean)
display "el_PA_2019 = " %20.6f f4640
* f4641 = ng_over_el_PA_2019; expected 0.3687238633034121
scalar f4641 = f4639/f4640
display "ng_over_el_PA_2019 = " %20.6f f4641
* f4642 = ng_RI_2019; expected 305500000.0
quietly summarize value if role == "ng_RI_2019"
assert r(N) == 1
scalar f4642 = r(mean)
display "ng_RI_2019 = " %20.6f f4642
* f4643 = el_RI_2019; expected 648300000.0
quietly summarize value if role == "el_RI_2019"
assert r(N) == 1
scalar f4643 = r(mean)
display "el_RI_2019 = " %20.6f f4643
* f4644 = ng_over_el_RI_2019; expected 0.4712324541107512
scalar f4644 = f4642/f4643
display "ng_over_el_RI_2019 = " %20.6f f4644
* f4645 = ng_SC_2019; expected 396200000.0
quietly summarize value if role == "ng_SC_2019"
assert r(N) == 1
scalar f4645 = r(mean)
display "ng_SC_2019 = " %20.6f f4645
* f4646 = el_SC_2019; expected 4048100000.0
quietly summarize value if role == "el_SC_2019"
assert r(N) == 1
scalar f4646 = r(mean)
display "el_SC_2019 = " %20.6f f4646
* f4647 = ng_over_el_SC_2019; expected 0.09787307625799758
scalar f4647 = f4645/f4646
display "ng_over_el_SC_2019 = " %20.6f f4647
* f4648 = ng_SD_2019; expected 108000000.0
quietly summarize value if role == "ng_SD_2019"
assert r(N) == 1
scalar f4648 = r(mean)
display "ng_SD_2019 = " %20.6f f4648
* f4649 = el_SD_2019; expected 584300000.0
quietly summarize value if role == "el_SD_2019"
assert r(N) == 1
scalar f4649 = r(mean)
display "el_SD_2019 = " %20.6f f4649
* f4650 = ng_over_el_SD_2019; expected 0.18483655656340922
scalar f4650 = f4648/f4649
display "ng_over_el_SD_2019 = " %20.6f f4650
* f4651 = ng_TN_2019; expected 653600000.0
quietly summarize value if role == "ng_TN_2019"
assert r(N) == 1
scalar f4651 = r(mean)
display "ng_TN_2019 = " %20.6f f4651
* f4652 = el_TN_2019; expected 4628900000.0
quietly summarize value if role == "el_TN_2019"
assert r(N) == 1
scalar f4652 = r(mean)
display "el_TN_2019 = " %20.6f f4652
* f4653 = ng_over_el_TN_2019; expected 0.14119985309684807
scalar f4653 = f4651/f4652
display "ng_over_el_TN_2019 = " %20.6f f4653
* f4654 = ng_TX_2019; expected 2420600000.0
quietly summarize value if role == "ng_TX_2019"
assert r(N) == 1
scalar f4654 = r(mean)
display "ng_TX_2019 = " %20.6f f4654
* f4655 = el_TX_2019; expected 18287000000.0
quietly summarize value if role == "el_TX_2019"
assert r(N) == 1
scalar f4655 = r(mean)
display "el_TX_2019 = " %20.6f f4655
* f4656 = ng_over_el_TX_2019; expected 0.13236725542735275
scalar f4656 = f4654/f4655
display "ng_over_el_TX_2019 = " %20.6f f4656
* f4657 = ng_UT_2019; expected 593800000.0
quietly summarize value if role == "ng_UT_2019"
assert r(N) == 1
scalar f4657 = r(mean)
display "ng_UT_2019 = " %20.6f f4657
* f4658 = el_UT_2019; expected 1013000000.0
quietly summarize value if role == "el_UT_2019"
assert r(N) == 1
scalar f4658 = r(mean)
display "el_UT_2019 = " %20.6f f4658
* f4659 = ng_over_el_UT_2019; expected 0.5861796643632774
scalar f4659 = f4657/f4658
display "ng_over_el_UT_2019 = " %20.6f f4659
* f4660 = ng_VA_2019; expected 1032700000.0
quietly summarize value if role == "ng_VA_2019"
assert r(N) == 1
scalar f4660 = r(mean)
display "ng_VA_2019 = " %20.6f f4660
* f4661 = el_VA_2019; expected 5632100000.0
quietly summarize value if role == "el_VA_2019"
assert r(N) == 1
scalar f4661 = r(mean)
display "el_VA_2019 = " %20.6f f4661
* f4662 = ng_over_el_VA_2019; expected 0.18335967046039667
scalar f4662 = f4660/f4661
display "ng_over_el_VA_2019 = " %20.6f f4662
* f4663 = ng_VT_2019; expected 54400000.0
quietly summarize value if role == "ng_VT_2019"
assert r(N) == 1
scalar f4663 = r(mean)
display "ng_VT_2019 = " %20.6f f4663
* f4664 = el_VT_2019; expected 368700000.0
quietly summarize value if role == "el_VT_2019"
assert r(N) == 1
scalar f4664 = r(mean)
display "el_VT_2019 = " %20.6f f4664
* f4665 = ng_over_el_VT_2019; expected 0.14754542988879848
scalar f4665 = f4663/f4664
display "ng_over_el_VT_2019 = " %20.6f f4665
* f4666 = ng_WA_2019; expected 883500000.0
quietly summarize value if role == "ng_WA_2019"
assert r(N) == 1
scalar f4666 = r(mean)
display "ng_WA_2019 = " %20.6f f4666
* f4667 = el_WA_2019; expected 3544700000.0
quietly summarize value if role == "el_WA_2019"
assert r(N) == 1
scalar f4667 = r(mean)
display "el_WA_2019 = " %20.6f f4667
* f4668 = ng_over_el_WA_2019; expected 0.24924535221598443
scalar f4668 = f4666/f4667
display "ng_over_el_WA_2019 = " %20.6f f4668
* f4669 = ng_WI_2019; expected 1164200000.0
quietly summarize value if role == "ng_WI_2019"
assert r(N) == 1
scalar f4669 = r(mean)
display "ng_WI_2019 = " %20.6f f4669
* f4670 = el_WI_2019; expected 3118000000.0
quietly summarize value if role == "el_WI_2019"
assert r(N) == 1
scalar f4670 = r(mean)
display "el_WI_2019 = " %20.6f f4670
* f4671 = ng_over_el_WI_2019; expected 0.3733803720333547
scalar f4671 = f4669/f4670
display "ng_over_el_WI_2019 = " %20.6f f4671
* f4672 = ng_WV_2019; expected 236100000.0
quietly summarize value if role == "ng_WV_2019"
assert r(N) == 1
scalar f4672 = r(mean)
display "ng_WV_2019 = " %20.6f f4672
* f4673 = el_WV_2019; expected 1254600000.0
quietly summarize value if role == "el_WV_2019"
assert r(N) == 1
scalar f4673 = r(mean)
display "el_WV_2019 = " %20.6f f4673
* f4674 = ng_over_el_WV_2019; expected 0.18818747010999523
scalar f4674 = f4672/f4673
display "ng_over_el_WV_2019 = " %20.6f f4674
* f4675 = ng_WY_2019; expected 113300000.0
quietly summarize value if role == "ng_WY_2019"
assert r(N) == 1
scalar f4675 = r(mean)
display "ng_WY_2019 = " %20.6f f4675
* f4676 = el_WY_2019; expected 318400000.0
quietly summarize value if role == "el_WY_2019"
assert r(N) == 1
scalar f4676 = r(mean)
display "el_WY_2019 = " %20.6f f4676
* f4677 = ng_over_el_WY_2019; expected 0.3558417085427136
scalar f4677 = f4675/f4676
display "ng_over_el_WY_2019 = " %20.6f f4677
* f4678 = ng_US_2019; expected 52694300000.0
quietly summarize value if role == "ng_US_2019"
assert r(N) == 1
scalar f4678 = r(mean)
display "ng_US_2019 = " %20.6f f4678
* f4679 = el_US_2019; expected 187436000000.0
quietly summarize value if role == "el_US_2019"
assert r(N) == 1
scalar f4679 = r(mean)
display "el_US_2019 = " %20.6f f4679
* f4680 = ng_over_el_US_2019; expected 0.28113222646663394
scalar f4680 = f4678/f4679
display "ng_over_el_US_2019 = " %20.6f f4680
* f4681 = ng_AK_2020; expected 234500000.0
quietly summarize value if role == "ng_AK_2020"
assert r(N) == 1
scalar f4681 = r(mean)
display "ng_AK_2020 = " %20.6f f4681
* f4682 = el_AK_2020; expected 471500000.0
quietly summarize value if role == "el_AK_2020"
assert r(N) == 1
scalar f4682 = r(mean)
display "el_AK_2020 = " %20.6f f4682
* f4683 = ng_over_el_AK_2020; expected 0.4973488865323436
scalar f4683 = f4681/f4682
display "ng_over_el_AK_2020 = " %20.6f f4683
* f4684 = ng_AL_2020; expected 451100000.0
quietly summarize value if role == "ng_AL_2020"
assert r(N) == 1
scalar f4684 = r(mean)
display "ng_AL_2020 = " %20.6f f4684
* f4685 = el_AL_2020; expected 3939900000.0
quietly summarize value if role == "el_AL_2020"
assert r(N) == 1
scalar f4685 = r(mean)
display "el_AL_2020 = " %20.6f f4685
* f4686 = ng_over_el_AL_2020; expected 0.11449529175867408
scalar f4686 = f4684/f4685
display "ng_over_el_AL_2020 = " %20.6f f4686
* f4687 = ng_AR_2020; expected 372100000.0
quietly summarize value if role == "ng_AR_2020"
assert r(N) == 1
scalar f4687 = r(mean)
display "ng_AR_2020 = " %20.6f f4687
* f4688 = el_AR_2020; expected 1871400000.0
quietly summarize value if role == "el_AR_2020"
assert r(N) == 1
scalar f4688 = r(mean)
display "el_AR_2020 = " %20.6f f4688
* f4689 = ng_over_el_AR_2020; expected 0.19883509671903388
scalar f4689 = f4687/f4688
display "ng_over_el_AR_2020 = " %20.6f f4689
* f4690 = ng_AZ_2020; expected 543800000.0
quietly summarize value if role == "ng_AZ_2020"
assert r(N) == 1
scalar f4690 = r(mean)
display "ng_AZ_2020 = " %20.6f f4690
* f4691 = el_AZ_2020; expected 4751000000.0
quietly summarize value if role == "el_AZ_2020"
assert r(N) == 1
scalar f4691 = r(mean)
display "el_AZ_2020 = " %20.6f f4691
* f4692 = ng_over_el_AZ_2020; expected 0.11446011366028204
scalar f4692 = f4690/f4691
display "ng_over_el_AZ_2020 = " %20.6f f4692
* f4693 = ng_CA_2020; expected 6483200000.0
quietly summarize value if role == "ng_CA_2020"
assert r(N) == 1
scalar f4693 = r(mean)
display "ng_CA_2020 = " %20.6f f4693
* f4694 = el_CA_2020; expected 19413300000.0
quietly summarize value if role == "el_CA_2020"
assert r(N) == 1
scalar f4694 = r(mean)
display "el_CA_2020 = " %20.6f f4694
* f4695 = ng_over_el_CA_2020; expected 0.33395661737056553
scalar f4695 = f4693/f4694
display "ng_over_el_CA_2020 = " %20.6f f4695
* f4696 = ng_CO_2020; expected 986200000.0
quietly summarize value if role == "ng_CO_2020"
assert r(N) == 1
scalar f4696 = r(mean)
display "ng_CO_2020 = " %20.6f f4696
* f4697 = el_CO_2020; expected 2531300000.0
quietly summarize value if role == "el_CO_2020"
assert r(N) == 1
scalar f4697 = r(mean)
display "el_CO_2020 = " %20.6f f4697
* f4698 = ng_over_el_CO_2020; expected 0.3896021806976652
scalar f4698 = f4696/f4697
display "ng_over_el_CO_2020 = " %20.6f f4698
* f4699 = ng_CT_2020; expected 714900000.0
quietly summarize value if role == "ng_CT_2020"
assert r(N) == 1
scalar f4699 = r(mean)
display "ng_CT_2020 = " %20.6f f4699
* f4700 = el_CT_2020; expected 2948800000.0
quietly summarize value if role == "el_CT_2020"
assert r(N) == 1
scalar f4700 = r(mean)
display "el_CT_2020 = " %20.6f f4700
* f4701 = ng_over_el_CT_2020; expected 0.24243760173629952
scalar f4701 = f4699/f4700
display "ng_over_el_CT_2020 = " %20.6f f4701
* f4702 = ng_DC_2020; expected 133900000.0
quietly summarize value if role == "ng_DC_2020"
assert r(N) == 1
scalar f4702 = r(mean)
display "ng_DC_2020 = " %20.6f f4702
* f4703 = el_DC_2020; expected 309800000.0
quietly summarize value if role == "el_DC_2020"
assert r(N) == 1
scalar f4703 = r(mean)
display "el_DC_2020 = " %20.6f f4703
* f4704 = ng_over_el_DC_2020; expected 0.43221433182698515
scalar f4704 = f4702/f4703
display "ng_over_el_DC_2020 = " %20.6f f4704
* f4705 = ng_DE_2020; expected 140500000.0
quietly summarize value if role == "ng_DE_2020"
assert r(N) == 1
scalar f4705 = r(mean)
display "ng_DE_2020 = " %20.6f f4705
* f4706 = el_DE_2020; expected 627000000.0
quietly summarize value if role == "el_DE_2020"
assert r(N) == 1
scalar f4706 = r(mean)
display "el_DE_2020 = " %20.6f f4706
* f4707 = ng_over_el_DE_2020; expected 0.2240829346092504
scalar f4707 = f4705/f4706
display "ng_over_el_DE_2020 = " %20.6f f4707
* f4708 = ng_FL_2020; expected 370400000.0
quietly summarize value if role == "ng_FL_2020"
assert r(N) == 1
scalar f4708 = r(mean)
display "ng_FL_2020 = " %20.6f f4708
* f4709 = el_FL_2020; expected 15021400000.0
quietly summarize value if role == "el_FL_2020"
assert r(N) == 1
scalar f4709 = r(mean)
display "el_FL_2020 = " %20.6f f4709
* f4710 = ng_over_el_FL_2020; expected 0.024658154366437215
scalar f4710 = f4708/f4709
display "ng_over_el_FL_2020 = " %20.6f f4710
* f4711 = ng_GA_2020; expected 1850800000.0
quietly summarize value if role == "ng_GA_2020"
assert r(N) == 1
scalar f4711 = r(mean)
display "ng_GA_2020 = " %20.6f f4711
* f4712 = el_GA_2020; expected 6995900000.0
quietly summarize value if role == "el_GA_2020"
assert r(N) == 1
scalar f4712 = r(mean)
display "el_GA_2020 = " %20.6f f4712
* f4713 = ng_over_el_GA_2020; expected 0.2645549536156892
scalar f4713 = f4711/f4712
display "ng_over_el_GA_2020 = " %20.6f f4713
* f4714 = ng_HI_2020; expected 22800000.0
quietly summarize value if role == "ng_HI_2020"
assert r(N) == 1
scalar f4714 = r(mean)
display "ng_HI_2020 = " %20.6f f4714
* f4715 = el_HI_2020; expected 862800000.0
quietly summarize value if role == "el_HI_2020"
assert r(N) == 1
scalar f4715 = r(mean)
display "el_HI_2020 = " %20.6f f4715
* f4716 = ng_over_el_HI_2020; expected 0.02642559109874826
scalar f4716 = f4714/f4715
display "ng_over_el_HI_2020 = " %20.6f f4716
* f4717 = ng_IA_2020; expected 498600000.0
quietly summarize value if role == "ng_IA_2020"
assert r(N) == 1
scalar f4717 = r(mean)
display "ng_IA_2020 = " %20.6f f4717
* f4718 = el_IA_2020; expected 1815000000.0
quietly summarize value if role == "el_IA_2020"
assert r(N) == 1
scalar f4718 = r(mean)
display "el_IA_2020 = " %20.6f f4718
* f4719 = ng_over_el_IA_2020; expected 0.2747107438016529
scalar f4719 = f4717/f4718
display "ng_over_el_IA_2020 = " %20.6f f4719
* f4720 = ng_ID_2020; expected 206400000.0
quietly summarize value if role == "ng_ID_2020"
assert r(N) == 1
scalar f4720 = r(mean)
display "ng_ID_2020 = " %20.6f f4720
* f4721 = el_ID_2020; expected 892500000.0
quietly summarize value if role == "el_ID_2020"
assert r(N) == 1
scalar f4721 = r(mean)
display "el_ID_2020 = " %20.6f f4721
* f4722 = ng_over_el_ID_2020; expected 0.23126050420168068
scalar f4722 = f4720/f4721
display "ng_over_el_ID_2020 = " %20.6f f4722
* f4723 = ng_IL_2020; expected 3141300000.0
quietly summarize value if role == "ng_IL_2020"
assert r(N) == 1
scalar f4723 = r(mean)
display "ng_IL_2020 = " %20.6f f4723
* f4724 = el_IL_2020; expected 6022000000.0
quietly summarize value if role == "el_IL_2020"
assert r(N) == 1
scalar f4724 = r(mean)
display "el_IL_2020 = " %20.6f f4724
* f4725 = ng_over_el_IL_2020; expected 0.5216373297907672
scalar f4725 = f4723/f4724
display "ng_over_el_IL_2020 = " %20.6f f4725
* f4726 = ng_IN_2020; expected 1149200000.0
quietly summarize value if role == "ng_IN_2020"
assert r(N) == 1
scalar f4726 = r(mean)
display "ng_IN_2020 = " %20.6f f4726
* f4727 = el_IN_2020; expected 4217000000.0
quietly summarize value if role == "el_IN_2020"
assert r(N) == 1
scalar f4727 = r(mean)
display "el_IN_2020 = " %20.6f f4727
* f4728 = ng_over_el_IN_2020; expected 0.2725160066397913
scalar f4728 = f4726/f4727
display "ng_over_el_IN_2020 = " %20.6f f4728
* f4729 = ng_KS_2020; expected 583900000.0
quietly summarize value if role == "ng_KS_2020"
assert r(N) == 1
scalar f4729 = r(mean)
display "ng_KS_2020 = " %20.6f f4729
* f4730 = el_KS_2020; expected 1747100000.0
quietly summarize value if role == "el_KS_2020"
assert r(N) == 1
scalar f4730 = r(mean)
display "el_KS_2020 = " %20.6f f4730
* f4731 = ng_over_el_KS_2020; expected 0.3342109781924332
scalar f4731 = f4729/f4730
display "ng_over_el_KS_2020 = " %20.6f f4731
* f4732 = ng_KY_2020; expected 512000000.0
quietly summarize value if role == "ng_KY_2020"
assert r(N) == 1
scalar f4732 = r(mean)
display "ng_KY_2020 = " %20.6f f4732
* f4733 = el_KY_2020; expected 2818400000.0
quietly summarize value if role == "el_KY_2020"
assert r(N) == 1
scalar f4733 = r(mean)
display "el_KY_2020 = " %20.6f f4733
* f4734 = ng_over_el_KY_2020; expected 0.1816633550950894
scalar f4734 = f4732/f4733
display "ng_over_el_KY_2020 = " %20.6f f4734
* f4735 = ng_LA_2020; expected 390300000.0
quietly summarize value if role == "ng_LA_2020"
assert r(N) == 1
scalar f4735 = r(mean)
display "ng_LA_2020 = " %20.6f f4735
* f4736 = el_LA_2020; expected 2943000000.0
quietly summarize value if role == "el_LA_2020"
assert r(N) == 1
scalar f4736 = r(mean)
display "el_LA_2020 = " %20.6f f4736
* f4737 = ng_over_el_LA_2020; expected 0.1326197757390418
scalar f4737 = f4735/f4736
display "ng_over_el_LA_2020 = " %20.6f f4737
* f4738 = ng_MA_2020; expected 1770100000.0
quietly summarize value if role == "ng_MA_2020"
assert r(N) == 1
scalar f4738 = r(mean)
display "ng_MA_2020 = " %20.6f f4738
* f4739 = el_MA_2020; expected 4469000000.0
quietly summarize value if role == "el_MA_2020"
assert r(N) == 1
scalar f4739 = r(mean)
display "el_MA_2020 = " %20.6f f4739
* f4740 = ng_over_el_MA_2020; expected 0.3960841351532781
scalar f4740 = f4738/f4739
display "ng_over_el_MA_2020 = " %20.6f f4740
* f4741 = ng_MD_2020; expected 1010000000.0
quietly summarize value if role == "ng_MD_2020"
assert r(N) == 1
scalar f4741 = r(mean)
display "ng_MD_2020 = " %20.6f f4741
* f4742 = el_MD_2020; expected 3551300000.0
quietly summarize value if role == "el_MD_2020"
assert r(N) == 1
scalar f4742 = r(mean)
display "el_MD_2020 = " %20.6f f4742
* f4743 = ng_over_el_MD_2020; expected 0.28440289471461155
scalar f4743 = f4741/f4742
display "ng_over_el_MD_2020 = " %20.6f f4743
* f4744 = ng_ME_2020; expected 44100000.0
quietly summarize value if role == "ng_ME_2020"
assert r(N) == 1
scalar f4744 = r(mean)
display "ng_ME_2020 = " %20.6f f4744
* f4745 = el_ME_2020; expected 824700000.0
quietly summarize value if role == "el_ME_2020"
assert r(N) == 1
scalar f4745 = r(mean)
display "el_ME_2020 = " %20.6f f4745
* f4746 = ng_over_el_ME_2020; expected 0.05347399054201528
scalar f4746 = f4744/f4745
display "ng_over_el_ME_2020 = " %20.6f f4746
* f4747 = ng_MI_2020; expected 2509600000.0
quietly summarize value if role == "ng_MI_2020"
assert r(N) == 1
scalar f4747 = r(mean)
display "ng_MI_2020 = " %20.6f f4747
* f4748 = el_MI_2020; expected 5831500000.0
quietly summarize value if role == "el_MI_2020"
assert r(N) == 1
scalar f4748 = r(mean)
display "el_MI_2020 = " %20.6f f4748
* f4749 = ng_over_el_MI_2020; expected 0.4303523964674612
scalar f4749 = f4747/f4748
display "ng_over_el_MI_2020 = " %20.6f f4749
* f4750 = ng_MN_2020; expected 1046200000.0
quietly summarize value if role == "ng_MN_2020"
assert r(N) == 1
scalar f4750 = r(mean)
display "ng_MN_2020 = " %20.6f f4750
* f4751 = el_MN_2020; expected 3020200000.0
quietly summarize value if role == "el_MN_2020"
assert r(N) == 1
scalar f4751 = r(mean)
display "el_MN_2020 = " %20.6f f4751
* f4752 = ng_over_el_MN_2020; expected 0.3464009006026091
scalar f4752 = f4750/f4751
display "ng_over_el_MN_2020 = " %20.6f f4752
* f4753 = ng_MO_2020; expected 1038800000.0
quietly summarize value if role == "ng_MO_2020"
assert r(N) == 1
scalar f4753 = r(mean)
display "ng_MO_2020 = " %20.6f f4753
* f4754 = el_MO_2020; expected 3922600000.0
quietly summarize value if role == "el_MO_2020"
assert r(N) == 1
scalar f4754 = r(mean)
display "el_MO_2020 = " %20.6f f4754
* f4755 = ng_over_el_MO_2020; expected 0.2648243511956355
scalar f4755 = f4753/f4754
display "ng_over_el_MO_2020 = " %20.6f f4755
* f4756 = ng_MS_2020; expected 237200000.0
quietly summarize value if role == "ng_MS_2020"
assert r(N) == 1
scalar f4756 = r(mean)
display "ng_MS_2020 = " %20.6f f4756
* f4757 = el_MS_2020; expected 2010500000.0
quietly summarize value if role == "el_MS_2020"
assert r(N) == 1
scalar f4757 = r(mean)
display "el_MS_2020 = " %20.6f f4757
* f4758 = ng_over_el_MS_2020; expected 0.11798060184033822
scalar f4758 = f4756/f4757
display "ng_over_el_MS_2020 = " %20.6f f4758
* f4759 = ng_MT_2020; expected 157100000.0
quietly summarize value if role == "ng_MT_2020"
assert r(N) == 1
scalar f4759 = r(mean)
display "ng_MT_2020 = " %20.6f f4759
* f4760 = el_MT_2020; expected 604800000.0
quietly summarize value if role == "el_MT_2020"
assert r(N) == 1
scalar f4760 = r(mean)
display "el_MT_2020 = " %20.6f f4760
* f4761 = ng_over_el_MT_2020; expected 0.259755291005291
scalar f4761 = f4759/f4760
display "ng_over_el_MT_2020 = " %20.6f f4761
* f4762 = ng_NC_2020; expected 847300000.0
quietly summarize value if role == "ng_NC_2020"
assert r(N) == 1
scalar f4762 = r(mean)
display "ng_NC_2020 = " %20.6f f4762
* f4763 = el_NC_2020; expected 6672900000.0
quietly summarize value if role == "el_NC_2020"
assert r(N) == 1
scalar f4763 = r(mean)
display "el_NC_2020 = " %20.6f f4763
* f4764 = ng_over_el_NC_2020; expected 0.12697627718083593
scalar f4764 = f4762/f4763
display "ng_over_el_NC_2020 = " %20.6f f4764
* f4765 = ng_ND_2020; expected 81600000.0
quietly summarize value if role == "ng_ND_2020"
assert r(N) == 1
scalar f4765 = r(mean)
display "ng_ND_2020 = " %20.6f f4765
* f4766 = el_ND_2020; expected 526700000.0
quietly summarize value if role == "el_ND_2020"
assert r(N) == 1
scalar f4766 = r(mean)
display "el_ND_2020 = " %20.6f f4766
* f4767 = ng_over_el_ND_2020; expected 0.1549269033605468
scalar f4767 = f4765/f4766
display "ng_over_el_ND_2020 = " %20.6f f4767
* f4768 = ng_NE_2020; expected 297500000.0
quietly summarize value if role == "ng_NE_2020"
assert r(N) == 1
scalar f4768 = r(mean)
display "ng_NE_2020 = " %20.6f f4768
* f4769 = el_NE_2020; expected 1135300000.0
quietly summarize value if role == "el_NE_2020"
assert r(N) == 1
scalar f4769 = r(mean)
display "el_NE_2020 = " %20.6f f4769
* f4770 = ng_over_el_NE_2020; expected 0.2620452743768167
scalar f4770 = f4768/f4769
display "ng_over_el_NE_2020 = " %20.6f f4770
* f4771 = ng_NH_2020; expected 108500000.0
quietly summarize value if role == "ng_NH_2020"
assert r(N) == 1
scalar f4771 = r(mean)
display "ng_NH_2020 = " %20.6f f4771
* f4772 = el_NH_2020; expected 912000000.0
quietly summarize value if role == "el_NH_2020"
assert r(N) == 1
scalar f4772 = r(mean)
display "el_NH_2020 = " %20.6f f4772
* f4773 = ng_over_el_NH_2020; expected 0.11896929824561403
scalar f4773 = f4771/f4772
display "ng_over_el_NH_2020 = " %20.6f f4773
* f4774 = ng_NJ_2020; expected 2215800000.0
quietly summarize value if role == "ng_NJ_2020"
assert r(N) == 1
scalar f4774 = r(mean)
display "ng_NJ_2020 = " %20.6f f4774
* f4775 = el_NJ_2020; expected 4756800000.0
quietly summarize value if role == "el_NJ_2020"
assert r(N) == 1
scalar f4775 = r(mean)
display "el_NJ_2020 = " %20.6f f4775
* f4776 = ng_over_el_NJ_2020; expected 0.4658173562058527
scalar f4776 = f4774/f4775
display "ng_over_el_NJ_2020 = " %20.6f f4776
* f4777 = ng_NM_2020; expected 256500000.0
quietly summarize value if role == "ng_NM_2020"
assert r(N) == 1
scalar f4777 = r(mean)
display "ng_NM_2020 = " %20.6f f4777
* f4778 = el_NM_2020; expected 942000000.0
quietly summarize value if role == "el_NM_2020"
assert r(N) == 1
scalar f4778 = r(mean)
display "el_NM_2020 = " %20.6f f4778
* f4779 = ng_over_el_NM_2020; expected 0.27229299363057324
scalar f4779 = f4777/f4778
display "ng_over_el_NM_2020 = " %20.6f f4779
* f4780 = ng_NV_2020; expected 476700000.0
quietly summarize value if role == "ng_NV_2020"
assert r(N) == 1
scalar f4780 = r(mean)
display "ng_NV_2020 = " %20.6f f4780
* f4781 = el_NV_2020; expected 1624400000.0
quietly summarize value if role == "el_NV_2020"
assert r(N) == 1
scalar f4781 = r(mean)
display "el_NV_2020 = " %20.6f f4781
* f4782 = ng_over_el_NV_2020; expected 0.29346220142821966
scalar f4782 = f4780/f4781
display "ng_over_el_NV_2020 = " %20.6f f4782
* f4783 = ng_NY_2020; expected 5595200000.0
quietly summarize value if role == "ng_NY_2020"
assert r(N) == 1
scalar f4783 = r(mean)
display "ng_NY_2020 = " %20.6f f4783
* f4784 = el_NY_2020; expected 9596800000.0
quietly summarize value if role == "el_NY_2020"
assert r(N) == 1
scalar f4784 = r(mean)
display "el_NY_2020 = " %20.6f f4784
* f4785 = ng_over_el_NY_2020; expected 0.583027675891964
scalar f4785 = f4783/f4784
display "ng_over_el_NY_2020 = " %20.6f f4785
* f4786 = ng_OH_2020; expected 2590900000.0
quietly summarize value if role == "ng_OH_2020"
assert r(N) == 1
scalar f4786 = r(mean)
display "ng_OH_2020 = " %20.6f f4786
* f4787 = el_OH_2020; expected 6457200000.0
quietly summarize value if role == "el_OH_2020"
assert r(N) == 1
scalar f4787 = r(mean)
display "el_OH_2020 = " %20.6f f4787
* f4788 = ng_over_el_OH_2020; expected 0.40124202440686363
scalar f4788 = f4786/f4787
display "ng_over_el_OH_2020 = " %20.6f f4788
* f4789 = ng_OK_2020; expected 553200000.0
quietly summarize value if role == "ng_OK_2020"
assert r(N) == 1
scalar f4789 = r(mean)
display "ng_OK_2020 = " %20.6f f4789
* f4790 = el_OK_2020; expected 2350100000.0
quietly summarize value if role == "el_OK_2020"
assert r(N) == 1
scalar f4790 = r(mean)
display "el_OK_2020 = " %20.6f f4790
* f4791 = ng_over_el_OK_2020; expected 0.23539423854304073
scalar f4791 = f4789/f4790
display "ng_over_el_OK_2020 = " %20.6f f4791
* f4792 = ng_OR_2020; expected 496300000.0
quietly summarize value if role == "ng_OR_2020"
assert r(N) == 1
scalar f4792 = r(mean)
display "ng_OR_2020 = " %20.6f f4792
* f4793 = el_OR_2020; expected 2191900000.0
quietly summarize value if role == "el_OR_2020"
assert r(N) == 1
scalar f4793 = r(mean)
display "el_OR_2020 = " %20.6f f4793
* f4794 = ng_over_el_OR_2020; expected 0.22642456316437792
scalar f4794 = f4792/f4793
display "ng_over_el_OR_2020 = " %20.6f f4794
* f4795 = ng_PA_2020; expected 2540500000.0
quietly summarize value if role == "ng_PA_2020"
assert r(N) == 1
scalar f4795 = r(mean)
display "ng_PA_2020 = " %20.6f f4795
* f4796 = el_PA_2020; expected 7512000000.0
quietly summarize value if role == "el_PA_2020"
assert r(N) == 1
scalar f4796 = r(mean)
display "el_PA_2020 = " %20.6f f4796
* f4797 = ng_over_el_PA_2020; expected 0.33819222577209795
scalar f4797 = f4795/f4796
display "ng_over_el_PA_2020 = " %20.6f f4797
* f4798 = ng_RI_2020; expected 275300000.0
quietly summarize value if role == "ng_RI_2020"
assert r(N) == 1
scalar f4798 = r(mean)
display "ng_RI_2020 = " %20.6f f4798
* f4799 = el_RI_2020; expected 692800000.0
quietly summarize value if role == "el_RI_2020"
assert r(N) == 1
scalar f4799 = r(mean)
display "el_RI_2020 = " %20.6f f4799
* f4800 = ng_over_el_RI_2020; expected 0.3973729792147806
scalar f4800 = f4798/f4799
display "ng_over_el_RI_2020 = " %20.6f f4800
* f4801 = ng_SC_2020; expected 392700000.0
quietly summarize value if role == "ng_SC_2020"
assert r(N) == 1
scalar f4801 = r(mean)
display "ng_SC_2020 = " %20.6f f4801
* f4802 = el_SC_2020; expected 3940900000.0
quietly summarize value if role == "el_SC_2020"
assert r(N) == 1
scalar f4802 = r(mean)
display "el_SC_2020 = " %20.6f f4802
* f4803 = ng_over_el_SC_2020; expected 0.09964728869040067
scalar f4803 = f4801/f4802
display "ng_over_el_SC_2020 = " %20.6f f4803
* f4804 = ng_SD_2020; expected 93900000.0
quietly summarize value if role == "ng_SD_2020"
assert r(N) == 1
scalar f4804 = r(mean)
display "ng_SD_2020 = " %20.6f f4804
* f4805 = el_SD_2020; expected 595500000.0
quietly summarize value if role == "el_SD_2020"
assert r(N) == 1
scalar f4805 = r(mean)
display "el_SD_2020 = " %20.6f f4805
* f4806 = ng_over_el_SD_2020; expected 0.15768261964735517
scalar f4806 = f4804/f4805
display "ng_over_el_SD_2020 = " %20.6f f4806
* f4807 = ng_TN_2020; expected 588500000.0
quietly summarize value if role == "ng_TN_2020"
assert r(N) == 1
scalar f4807 = r(mean)
display "ng_TN_2020 = " %20.6f f4807
* f4808 = el_TN_2020; expected 4420300000.0
quietly summarize value if role == "el_TN_2020"
assert r(N) == 1
scalar f4808 = r(mean)
display "el_TN_2020 = " %20.6f f4808
* f4809 = ng_over_el_TN_2020; expected 0.1331357600162885
scalar f4809 = f4807/f4808
display "ng_over_el_TN_2020 = " %20.6f f4809
* f4810 = ng_TX_2020; expected 2379900000.0
quietly summarize value if role == "ng_TX_2020"
assert r(N) == 1
scalar f4810 = r(mean)
display "ng_TX_2020 = " %20.6f f4810
* f4811 = el_TX_2020; expected 18322000000.0
quietly summarize value if role == "el_TX_2020"
assert r(N) == 1
scalar f4811 = r(mean)
display "el_TX_2020 = " %20.6f f4811
* f4812 = ng_over_el_TX_2020; expected 0.12989302477895426
scalar f4812 = f4810/f4811
display "ng_over_el_TX_2020 = " %20.6f f4812
* f4813 = ng_UT_2020; expected 604700000.0
quietly summarize value if role == "ng_UT_2020"
assert r(N) == 1
scalar f4813 = r(mean)
display "ng_UT_2020 = " %20.6f f4813
* f4814 = el_UT_2020; expected 1100700000.0
quietly summarize value if role == "el_UT_2020"
assert r(N) == 1
scalar f4814 = r(mean)
display "el_UT_2020 = " %20.6f f4814
* f4815 = ng_over_el_UT_2020; expected 0.549377668756246
scalar f4815 = f4813/f4814
display "ng_over_el_UT_2020 = " %20.6f f4815
* f4816 = ng_VA_2020; expected 957400000.0
quietly summarize value if role == "ng_VA_2020"
assert r(N) == 1
scalar f4816 = r(mean)
display "ng_VA_2020 = " %20.6f f4816
* f4817 = el_VA_2020; expected 5542900000.0
quietly summarize value if role == "el_VA_2020"
assert r(N) == 1
scalar f4817 = r(mean)
display "el_VA_2020 = " %20.6f f4817
* f4818 = ng_over_el_VA_2020; expected 0.1727254686175107
scalar f4818 = f4816/f4817
display "ng_over_el_VA_2020 = " %20.6f f4818
* f4819 = ng_VT_2020; expected 50300000.0
quietly summarize value if role == "ng_VT_2020"
assert r(N) == 1
scalar f4819 = r(mean)
display "ng_VT_2020 = " %20.6f f4819
* f4820 = el_VT_2020; expected 421400000.0
quietly summarize value if role == "el_VT_2020"
assert r(N) == 1
scalar f4820 = r(mean)
display "el_VT_2020 = " %20.6f f4820
* f4821 = ng_over_el_VT_2020; expected 0.1193640246796393
scalar f4821 = f4819/f4820
display "ng_over_el_VT_2020 = " %20.6f f4821
* f4822 = ng_WA_2020; expected 956500000.0
quietly summarize value if role == "ng_WA_2020"
assert r(N) == 1
scalar f4822 = r(mean)
display "ng_WA_2020 = " %20.6f f4822
* f4823 = el_WA_2020; expected 3639300000.0
quietly summarize value if role == "el_WA_2020"
assert r(N) == 1
scalar f4823 = r(mean)
display "el_WA_2020 = " %20.6f f4823
* f4824 = ng_over_el_WA_2020; expected 0.26282526859560906
scalar f4824 = f4822/f4823
display "ng_over_el_WA_2020 = " %20.6f f4824
* f4825 = ng_WI_2020; expected 1040600000.0
quietly summarize value if role == "ng_WI_2020"
assert r(N) == 1
scalar f4825 = r(mean)
display "ng_WI_2020 = " %20.6f f4825
* f4826 = el_WI_2020; expected 3271800000.0
quietly summarize value if role == "el_WI_2020"
assert r(N) == 1
scalar f4826 = r(mean)
display "el_WI_2020 = " %20.6f f4826
* f4827 = ng_over_el_WI_2020; expected 0.3180512256250382
scalar f4827 = f4825/f4826
display "ng_over_el_WI_2020 = " %20.6f f4827
* f4828 = ng_WV_2020; expected 231000000.0
quietly summarize value if role == "ng_WV_2020"
assert r(N) == 1
scalar f4828 = r(mean)
display "ng_WV_2020 = " %20.6f f4828
* f4829 = el_WV_2020; expected 1284000000.0
quietly summarize value if role == "el_WV_2020"
assert r(N) == 1
scalar f4829 = r(mean)
display "el_WV_2020 = " %20.6f f4829
* f4830 = ng_over_el_WV_2020; expected 0.17990654205607476
scalar f4830 = f4828/f4829
display "ng_over_el_WV_2020 = " %20.6f f4830
* f4831 = ng_WY_2020; expected 114600000.0
quietly summarize value if role == "ng_WY_2020"
assert r(N) == 1
scalar f4831 = r(mean)
display "ng_WY_2020 = " %20.6f f4831
* f4832 = el_WY_2020; expected 319900000.0
quietly summarize value if role == "el_WY_2020"
assert r(N) == 1
scalar f4832 = r(mean)
display "el_WY_2020 = " %20.6f f4832
* f4833 = ng_over_el_WY_2020; expected 0.35823694904657705
scalar f4833 = f4831/f4832
display "ng_over_el_WY_2020 = " %20.6f f4833
* f4834 = ng_US_2020; expected 50344300000.0
quietly summarize value if role == "ng_US_2020"
assert r(N) == 1
scalar f4834 = r(mean)
display "ng_US_2020 = " %20.6f f4834
* f4835 = el_US_2020; expected 192663200000.0
quietly summarize value if role == "el_US_2020"
assert r(N) == 1
scalar f4835 = r(mean)
display "el_US_2020 = " %20.6f f4835
* f4836 = ng_over_el_US_2020; expected 0.26130729687869814
scalar f4836 = f4834/f4835
display "ng_over_el_US_2020 = " %20.6f f4836
* f4837 = ng_AK_2021; expected 235600000.0
quietly summarize value if role == "ng_AK_2021"
assert r(N) == 1
scalar f4837 = r(mean)
display "ng_AK_2021 = " %20.6f f4837
* f4838 = el_AK_2021; expected 469900000.0
quietly summarize value if role == "el_AK_2021"
assert r(N) == 1
scalar f4838 = r(mean)
display "el_AK_2021 = " %20.6f f4838
* f4839 = ng_over_el_AK_2021; expected 0.5013832730368163
scalar f4839 = f4837/f4838
display "ng_over_el_AK_2021 = " %20.6f f4839
* f4840 = ng_AL_2021; expected 506600000.0
quietly summarize value if role == "ng_AL_2021"
assert r(N) == 1
scalar f4840 = r(mean)
display "ng_AL_2021 = " %20.6f f4840
* f4841 = el_AL_2021; expected 4092400000.0
quietly summarize value if role == "el_AL_2021"
assert r(N) == 1
scalar f4841 = r(mean)
display "el_AL_2021 = " %20.6f f4841
* f4842 = ng_over_el_AL_2021; expected 0.12379044081712443
scalar f4842 = f4840/f4841
display "ng_over_el_AL_2021 = " %20.6f f4842
* f4843 = ng_AR_2021; expected 424700000.0
quietly summarize value if role == "ng_AR_2021"
assert r(N) == 1
scalar f4843 = r(mean)
display "ng_AR_2021 = " %20.6f f4843
* f4844 = el_AR_2021; expected 2131700000.0
quietly summarize value if role == "el_AR_2021"
assert r(N) == 1
scalar f4844 = r(mean)
display "el_AR_2021 = " %20.6f f4844
* f4845 = ng_over_el_AR_2021; expected 0.19923066097480885
scalar f4845 = f4843/f4844
display "ng_over_el_AR_2021 = " %20.6f f4845
* f4846 = ng_AZ_2021; expected 618100000.0
quietly summarize value if role == "ng_AZ_2021"
assert r(N) == 1
scalar f4846 = r(mean)
display "ng_AZ_2021 = " %20.6f f4846
* f4847 = el_AZ_2021; expected 4655900000.0
quietly summarize value if role == "el_AZ_2021"
assert r(N) == 1
scalar f4847 = r(mean)
display "el_AZ_2021 = " %20.6f f4847
* f4848 = ng_over_el_AZ_2021; expected 0.1327562877209562
scalar f4848 = f4846/f4847
display "ng_over_el_AZ_2021 = " %20.6f f4848
* f4849 = ng_CA_2021; expected 7341700000.0
quietly summarize value if role == "ng_CA_2021"
assert r(N) == 1
scalar f4849 = r(mean)
display "ng_CA_2021 = " %20.6f f4849
* f4850 = el_CA_2021; expected 20604400000.0
quietly summarize value if role == "el_CA_2021"
assert r(N) == 1
scalar f4850 = r(mean)
display "el_CA_2021 = " %20.6f f4850
* f4851 = ng_over_el_CA_2021; expected 0.3563170973190192
scalar f4851 = f4849/f4850
display "ng_over_el_CA_2021 = " %20.6f f4851
* f4852 = ng_CO_2021; expected 1232800000.0
quietly summarize value if role == "ng_CO_2021"
assert r(N) == 1
scalar f4852 = r(mean)
display "ng_CO_2021 = " %20.6f f4852
* f4853 = el_CO_2021; expected 2696100000.0
quietly summarize value if role == "el_CO_2021"
assert r(N) == 1
scalar f4853 = r(mean)
display "el_CO_2021 = " %20.6f f4853
* f4854 = ng_over_el_CO_2021; expected 0.45725306924817327
scalar f4854 = f4852/f4853
display "ng_over_el_CO_2021 = " %20.6f f4854
* f4855 = ng_CT_2021; expected 801000000.0
quietly summarize value if role == "ng_CT_2021"
assert r(N) == 1
scalar f4855 = r(mean)
display "ng_CT_2021 = " %20.6f f4855
* f4856 = el_CT_2021; expected 2868400000.0
quietly summarize value if role == "el_CT_2021"
assert r(N) == 1
scalar f4856 = r(mean)
display "el_CT_2021 = " %20.6f f4856
* f4857 = ng_over_el_CT_2021; expected 0.27924975596151164
scalar f4857 = f4855/f4856
display "ng_over_el_CT_2021 = " %20.6f f4857
* f4858 = ng_DC_2021; expected 164600000.0
quietly summarize value if role == "ng_DC_2021"
assert r(N) == 1
scalar f4858 = r(mean)
display "ng_DC_2021 = " %20.6f f4858
* f4859 = el_DC_2021; expected 330900000.0
quietly summarize value if role == "el_DC_2021"
assert r(N) == 1
scalar f4859 = r(mean)
display "el_DC_2021 = " %20.6f f4859
* f4860 = ng_over_el_DC_2021; expected 0.49743124811121187
scalar f4860 = f4858/f4859
display "ng_over_el_DC_2021 = " %20.6f f4860
* f4861 = ng_DE_2021; expected 151400000.0
quietly summarize value if role == "ng_DE_2021"
assert r(N) == 1
scalar f4861 = r(mean)
display "ng_DE_2021 = " %20.6f f4861
* f4862 = el_DE_2021; expected 647100000.0
quietly summarize value if role == "el_DE_2021"
assert r(N) == 1
scalar f4862 = r(mean)
display "el_DE_2021 = " %20.6f f4862
* f4863 = ng_over_el_DE_2021; expected 0.23396692937722144
scalar f4863 = f4861/f4862
display "ng_over_el_DE_2021 = " %20.6f f4863
* f4864 = ng_FL_2021; expected 444400000.0
quietly summarize value if role == "ng_FL_2021"
assert r(N) == 1
scalar f4864 = r(mean)
display "ng_FL_2021 = " %20.6f f4864
* f4865 = el_FL_2021; expected 15518200000.0
quietly summarize value if role == "el_FL_2021"
assert r(N) == 1
scalar f4865 = r(mean)
display "el_FL_2021 = " %20.6f f4865
* f4866 = ng_over_el_FL_2021; expected 0.028637341959763373
scalar f4866 = f4864/f4865
display "ng_over_el_FL_2021 = " %20.6f f4866
* f4867 = ng_GA_2021; expected 2015300000.0
quietly summarize value if role == "ng_GA_2021"
assert r(N) == 1
scalar f4867 = r(mean)
display "ng_GA_2021 = " %20.6f f4867
* f4868 = el_GA_2021; expected 7339600000.0
quietly summarize value if role == "el_GA_2021"
assert r(N) == 1
scalar f4868 = r(mean)
display "el_GA_2021 = " %20.6f f4868
* f4869 = ng_over_el_GA_2021; expected 0.27457899613057934
scalar f4869 = f4867/f4868
display "ng_over_el_GA_2021 = " %20.6f f4869
* f4870 = ng_HI_2021; expected 29000000.0
quietly summarize value if role == "ng_HI_2021"
assert r(N) == 1
scalar f4870 = r(mean)
display "ng_HI_2021 = " %20.6f f4870
* f4871 = el_HI_2021; expected 946200000.0
quietly summarize value if role == "el_HI_2021"
assert r(N) == 1
scalar f4871 = r(mean)
display "el_HI_2021 = " %20.6f f4871
* f4872 = ng_over_el_HI_2021; expected 0.030648911435214542
scalar f4872 = f4870/f4871
display "ng_over_el_HI_2021 = " %20.6f f4872
* f4873 = ng_IA_2021; expected 630400000.0
quietly summarize value if role == "ng_IA_2021"
assert r(N) == 1
scalar f4873 = r(mean)
display "ng_IA_2021 = " %20.6f f4873
* f4874 = el_IA_2021; expected 1864600000.0
quietly summarize value if role == "el_IA_2021"
assert r(N) == 1
scalar f4874 = r(mean)
display "el_IA_2021 = " %20.6f f4874
* f4875 = ng_over_el_IA_2021; expected 0.3380885980907433
scalar f4875 = f4873/f4874
display "ng_over_el_IA_2021 = " %20.6f f4875
* f4876 = ng_ID_2021; expected 215600000.0
quietly summarize value if role == "ng_ID_2021"
assert r(N) == 1
scalar f4876 = r(mean)
display "ng_ID_2021 = " %20.6f f4876
* f4877 = el_ID_2021; expected 944600000.0
quietly summarize value if role == "el_ID_2021"
assert r(N) == 1
scalar f4877 = r(mean)
display "el_ID_2021 = " %20.6f f4877
* f4878 = ng_over_el_ID_2021; expected 0.22824475968663985
scalar f4878 = f4876/f4877
display "ng_over_el_ID_2021 = " %20.6f f4878
* f4879 = ng_IL_2021; expected 4079900000.0
quietly summarize value if role == "ng_IL_2021"
assert r(N) == 1
scalar f4879 = r(mean)
display "ng_IL_2021 = " %20.6f f4879
* f4880 = el_IL_2021; expected 6167800000.0
quietly summarize value if role == "el_IL_2021"
assert r(N) == 1
scalar f4880 = r(mean)
display "el_IL_2021 = " %20.6f f4880
* f4881 = ng_over_el_IL_2021; expected 0.6614838354032232
scalar f4881 = f4879/f4880
display "ng_over_el_IL_2021 = " %20.6f f4881
* f4882 = ng_IN_2021; expected 1316400000.0
quietly summarize value if role == "ng_IN_2021"
assert r(N) == 1
scalar f4882 = r(mean)
display "ng_IN_2021 = " %20.6f f4882
* f4883 = el_IN_2021; expected 4476500000.0
quietly summarize value if role == "el_IN_2021"
assert r(N) == 1
scalar f4883 = r(mean)
display "el_IN_2021 = " %20.6f f4883
* f4884 = ng_over_el_IN_2021; expected 0.2940690271417402
scalar f4884 = f4882/f4883
display "ng_over_el_IN_2021 = " %20.6f f4884
* f4885 = ng_KS_2021; expected 668200000.0
quietly summarize value if role == "ng_KS_2021"
assert r(N) == 1
scalar f4885 = r(mean)
display "ng_KS_2021 = " %20.6f f4885
* f4886 = el_KS_2021; expected 1787500000.0
quietly summarize value if role == "el_KS_2021"
assert r(N) == 1
scalar f4886 = r(mean)
display "el_KS_2021 = " %20.6f f4886
* f4887 = ng_over_el_KS_2021; expected 0.3738181818181818
scalar f4887 = f4885/f4886
display "ng_over_el_KS_2021 = " %20.6f f4887
* f4888 = ng_KY_2021; expected 572900000.0
quietly summarize value if role == "ng_KY_2021"
assert r(N) == 1
scalar f4888 = r(mean)
display "ng_KY_2021 = " %20.6f f4888
* f4889 = el_KY_2021; expected 3040800000.0
quietly summarize value if role == "el_KY_2021"
assert r(N) == 1
scalar f4889 = r(mean)
display "el_KY_2021 = " %20.6f f4889
* f4890 = ng_over_el_KY_2021; expected 0.1884043672717706
scalar f4890 = f4888/f4889
display "ng_over_el_KY_2021 = " %20.6f f4890
* f4891 = ng_LA_2021; expected 466800000.0
quietly summarize value if role == "ng_LA_2021"
assert r(N) == 1
scalar f4891 = r(mean)
display "ng_LA_2021 = " %20.6f f4891
* f4892 = el_LA_2021; expected 3351600000.0
quietly summarize value if role == "el_LA_2021"
assert r(N) == 1
scalar f4892 = r(mean)
display "el_LA_2021 = " %20.6f f4892
* f4893 = ng_over_el_LA_2021; expected 0.13927676333691372
scalar f4893 = f4891/f4892
display "ng_over_el_LA_2021 = " %20.6f f4893
* f4894 = ng_MA_2021; expected 1967400000.0
quietly summarize value if role == "ng_MA_2021"
assert r(N) == 1
scalar f4894 = r(mean)
display "ng_MA_2021 = " %20.6f f4894
* f4895 = el_MA_2021; expected 4647900000.0
quietly summarize value if role == "el_MA_2021"
assert r(N) == 1
scalar f4895 = r(mean)
display "el_MA_2021 = " %20.6f f4895
* f4896 = ng_over_el_MA_2021; expected 0.42328793648744595
scalar f4896 = f4894/f4895
display "ng_over_el_MA_2021 = " %20.6f f4896
* f4897 = ng_MD_2021; expected 1130000000.0
quietly summarize value if role == "ng_MD_2021"
assert r(N) == 1
scalar f4897 = r(mean)
display "ng_MD_2021 = " %20.6f f4897
* f4898 = el_MD_2021; expected 3669200000.0
quietly summarize value if role == "el_MD_2021"
assert r(N) == 1
scalar f4898 = r(mean)
display "el_MD_2021 = " %20.6f f4898
* f4899 = ng_over_el_MD_2021; expected 0.30796903957265886
scalar f4899 = f4897/f4898
display "ng_over_el_MD_2021 = " %20.6f f4899
* f4900 = ng_ME_2021; expected 48600000.0
quietly summarize value if role == "ng_ME_2021"
assert r(N) == 1
scalar f4900 = r(mean)
display "ng_ME_2021 = " %20.6f f4900
* f4901 = el_ME_2021; expected 861600000.0
quietly summarize value if role == "el_ME_2021"
assert r(N) == 1
scalar f4901 = r(mean)
display "el_ME_2021 = " %20.6f f4901
* f4902 = ng_over_el_ME_2021; expected 0.056406685236768804
scalar f4902 = f4900/f4901
display "ng_over_el_ME_2021 = " %20.6f f4902
* f4903 = ng_MI_2021; expected 2726500000.0
quietly summarize value if role == "ng_MI_2021"
assert r(N) == 1
scalar f4903 = r(mean)
display "ng_MI_2021 = " %20.6f f4903
* f4904 = el_MI_2021; expected 6289800000.0
quietly summarize value if role == "el_MI_2021"
assert r(N) == 1
scalar f4904 = r(mean)
display "el_MI_2021 = " %20.6f f4904
* f4905 = ng_over_el_MI_2021; expected 0.4334796018951318
scalar f4905 = f4903/f4904
display "ng_over_el_MI_2021 = " %20.6f f4905
* f4906 = ng_MN_2021; expected 1227500000.0
quietly summarize value if role == "ng_MN_2021"
assert r(N) == 1
scalar f4906 = r(mean)
display "ng_MN_2021 = " %20.6f f4906
* f4907 = el_MN_2021; expected 3138300000.0
quietly summarize value if role == "el_MN_2021"
assert r(N) == 1
scalar f4907 = r(mean)
display "el_MN_2021 = " %20.6f f4907
* f4908 = ng_over_el_MN_2021; expected 0.3911353280438454
scalar f4908 = f4906/f4907
display "ng_over_el_MN_2021 = " %20.6f f4908
* f4909 = ng_MO_2021; expected 1102900000.0
quietly summarize value if role == "ng_MO_2021"
assert r(N) == 1
scalar f4909 = r(mean)
display "ng_MO_2021 = " %20.6f f4909
* f4910 = el_MO_2021; expected 4071500000.0
quietly summarize value if role == "el_MO_2021"
assert r(N) == 1
scalar f4910 = r(mean)
display "el_MO_2021 = " %20.6f f4910
* f4911 = ng_over_el_MO_2021; expected 0.27088296696549186
scalar f4911 = f4909/f4910
display "ng_over_el_MO_2021 = " %20.6f f4911
* f4912 = ng_MS_2021; expected 269200000.0
quietly summarize value if role == "ng_MS_2021"
assert r(N) == 1
scalar f4912 = r(mean)
display "ng_MS_2021 = " %20.6f f4912
* f4913 = el_MS_2021; expected 2145800000.0
quietly summarize value if role == "el_MS_2021"
assert r(N) == 1
scalar f4913 = r(mean)
display "el_MS_2021 = " %20.6f f4913
* f4914 = ng_over_el_MS_2021; expected 0.12545437599030665
scalar f4914 = f4912/f4913
display "ng_over_el_MS_2021 = " %20.6f f4914
* f4915 = ng_MT_2021; expected 187000000.0
quietly summarize value if role == "ng_MT_2021"
assert r(N) == 1
scalar f4915 = r(mean)
display "ng_MT_2021 = " %20.6f f4915
* f4916 = el_MT_2021; expected 623900000.0
quietly summarize value if role == "el_MT_2021"
assert r(N) == 1
scalar f4916 = r(mean)
display "el_MT_2021 = " %20.6f f4916
* f4917 = ng_over_el_MT_2021; expected 0.2997275204359673
scalar f4917 = f4915/f4916
display "ng_over_el_MT_2021 = " %20.6f f4917
* f4918 = ng_NC_2021; expected 1017600000.0
quietly summarize value if role == "ng_NC_2021"
assert r(N) == 1
scalar f4918 = r(mean)
display "ng_NC_2021 = " %20.6f f4918
* f4919 = el_NC_2021; expected 6897000000.0
quietly summarize value if role == "el_NC_2021"
assert r(N) == 1
scalar f4919 = r(mean)
display "el_NC_2021 = " %20.6f f4919
* f4920 = ng_over_el_NC_2021; expected 0.1475424097433667
scalar f4920 = f4918/f4919
display "ng_over_el_NC_2021 = " %20.6f f4920
* f4921 = ng_ND_2021; expected 101600000.0
quietly summarize value if role == "ng_ND_2021"
assert r(N) == 1
scalar f4921 = r(mean)
display "ng_ND_2021 = " %20.6f f4921
* f4922 = el_ND_2021; expected 530300000.0
quietly summarize value if role == "el_ND_2021"
assert r(N) == 1
scalar f4922 = r(mean)
display "el_ND_2021 = " %20.6f f4922
* f4923 = ng_over_el_ND_2021; expected 0.19158966622666415
scalar f4923 = f4921/f4922
display "ng_over_el_ND_2021 = " %20.6f f4923
* f4924 = ng_NE_2021; expected 348900000.0
quietly summarize value if role == "ng_NE_2021"
assert r(N) == 1
scalar f4924 = r(mean)
display "ng_NE_2021 = " %20.6f f4924
* f4925 = el_NE_2021; expected 1128000000.0
quietly summarize value if role == "el_NE_2021"
assert r(N) == 1
scalar f4925 = r(mean)
display "el_NE_2021 = " %20.6f f4925
* f4926 = ng_over_el_NE_2021; expected 0.3093085106382979
scalar f4926 = f4924/f4925
display "ng_over_el_NE_2021 = " %20.6f f4926
* f4927 = ng_NH_2021; expected 121300000.0
quietly summarize value if role == "ng_NH_2021"
assert r(N) == 1
scalar f4927 = r(mean)
display "ng_NH_2021 = " %20.6f f4927
* f4928 = el_NH_2021; expected 959200000.0
quietly summarize value if role == "el_NH_2021"
assert r(N) == 1
scalar f4928 = r(mean)
display "el_NH_2021 = " %20.6f f4928
* f4929 = ng_over_el_NH_2021; expected 0.12645954962468725
scalar f4929 = f4927/f4928
display "ng_over_el_NH_2021 = " %20.6f f4929
* f4930 = ng_NJ_2021; expected 2382600000.0
quietly summarize value if role == "ng_NJ_2021"
assert r(N) == 1
scalar f4930 = r(mean)
display "ng_NJ_2021 = " %20.6f f4930
* f4931 = el_NJ_2021; expected 4921100000.0
quietly summarize value if role == "el_NJ_2021"
assert r(N) == 1
scalar f4931 = r(mean)
display "el_NJ_2021 = " %20.6f f4931
* f4932 = ng_over_el_NJ_2021; expected 0.48416004551827846
scalar f4932 = f4930/f4931
display "ng_over_el_NJ_2021 = " %20.6f f4932
* f4933 = ng_NM_2021; expected 347400000.0
quietly summarize value if role == "ng_NM_2021"
assert r(N) == 1
scalar f4933 = r(mean)
display "ng_NM_2021 = " %20.6f f4933
* f4934 = el_NM_2021; expected 958100000.0
quietly summarize value if role == "el_NM_2021"
assert r(N) == 1
scalar f4934 = r(mean)
display "el_NM_2021 = " %20.6f f4934
* f4935 = ng_over_el_NM_2021; expected 0.36259263124934765
scalar f4935 = f4933/f4934
display "ng_over_el_NM_2021 = " %20.6f f4935
* f4936 = ng_NV_2021; expected 435900000.0
quietly summarize value if role == "ng_NV_2021"
assert r(N) == 1
scalar f4936 = r(mean)
display "ng_NV_2021 = " %20.6f f4936
* f4937 = el_NV_2021; expected 1651800000.0
quietly summarize value if role == "el_NV_2021"
assert r(N) == 1
scalar f4937 = r(mean)
display "el_NV_2021 = " %20.6f f4937
* f4938 = ng_over_el_NV_2021; expected 0.26389393389030147
scalar f4938 = f4936/f4937
display "ng_over_el_NV_2021 = " %20.6f f4938
* f4939 = ng_NY_2021; expected 6139900000.0
quietly summarize value if role == "ng_NY_2021"
assert r(N) == 1
scalar f4939 = r(mean)
display "ng_NY_2021 = " %20.6f f4939
* f4940 = el_NY_2021; expected 10161800000.0
quietly summarize value if role == "el_NY_2021"
assert r(N) == 1
scalar f4940 = r(mean)
display "el_NY_2021 = " %20.6f f4940
* f4941 = ng_over_el_NY_2021; expected 0.604213820386152
scalar f4941 = f4939/f4940
display "ng_over_el_NY_2021 = " %20.6f f4941
* f4942 = ng_OH_2021; expected 3021200000.0
quietly summarize value if role == "ng_OH_2021"
assert r(N) == 1
scalar f4942 = r(mean)
display "ng_OH_2021 = " %20.6f f4942
* f4943 = el_OH_2021; expected 6789200000.0
quietly summarize value if role == "el_OH_2021"
assert r(N) == 1
scalar f4943 = r(mean)
display "el_OH_2021 = " %20.6f f4943
* f4944 = ng_over_el_OH_2021; expected 0.44500088375655455
scalar f4944 = f4942/f4943
display "ng_over_el_OH_2021 = " %20.6f f4944
* f4945 = ng_OK_2021; expected 658600000.0
quietly summarize value if role == "ng_OK_2021"
assert r(N) == 1
scalar f4945 = r(mean)
display "ng_OK_2021 = " %20.6f f4945
* f4946 = el_OK_2021; expected 2612400000.0
quietly summarize value if role == "el_OK_2021"
assert r(N) == 1
scalar f4946 = r(mean)
display "el_OK_2021 = " %20.6f f4946
* f4947 = ng_over_el_OK_2021; expected 0.25210534374521515
scalar f4947 = f4945/f4946
display "ng_over_el_OK_2021 = " %20.6f f4947
* f4948 = ng_OR_2021; expected 543300000.0
quietly summarize value if role == "ng_OR_2021"
assert r(N) == 1
scalar f4948 = r(mean)
display "ng_OR_2021 = " %20.6f f4948
* f4949 = el_OR_2021; expected 2307400000.0
quietly summarize value if role == "el_OR_2021"
assert r(N) == 1
scalar f4949 = r(mean)
display "el_OR_2021 = " %20.6f f4949
* f4950 = ng_over_el_OR_2021; expected 0.2354598249111554
scalar f4950 = f4948/f4949
display "ng_over_el_OR_2021 = " %20.6f f4950
* f4951 = ng_PA_2021; expected 2719700000.0
quietly summarize value if role == "ng_PA_2021"
assert r(N) == 1
scalar f4951 = r(mean)
display "ng_PA_2021 = " %20.6f f4951
* f4952 = el_PA_2021; expected 7697600000.0
quietly summarize value if role == "el_PA_2021"
assert r(N) == 1
scalar f4952 = r(mean)
display "el_PA_2021 = " %20.6f f4952
* f4953 = ng_over_el_PA_2021; expected 0.3533179172729162
scalar f4953 = f4951/f4952
display "ng_over_el_PA_2021 = " %20.6f f4953
* f4954 = ng_RI_2021; expected 300600000.0
quietly summarize value if role == "ng_RI_2021"
assert r(N) == 1
scalar f4954 = r(mean)
display "ng_RI_2021 = " %20.6f f4954
* f4955 = el_RI_2021; expected 698400000.0
quietly summarize value if role == "el_RI_2021"
assert r(N) == 1
scalar f4955 = r(mean)
display "el_RI_2021 = " %20.6f f4955
* f4956 = ng_over_el_RI_2021; expected 0.43041237113402064
scalar f4956 = f4954/f4955
display "ng_over_el_RI_2021 = " %20.6f f4956
* f4957 = ng_SC_2021; expected 474500000.0
quietly summarize value if role == "ng_SC_2021"
assert r(N) == 1
scalar f4957 = r(mean)
display "ng_SC_2021 = " %20.6f f4957
* f4958 = el_SC_2021; expected 4037500000.0
quietly summarize value if role == "el_SC_2021"
assert r(N) == 1
scalar f4958 = r(mean)
display "el_SC_2021 = " %20.6f f4958
* f4959 = ng_over_el_SC_2021; expected 0.11752321981424149
scalar f4959 = f4957/f4958
display "ng_over_el_SC_2021 = " %20.6f f4959
* f4960 = ng_SD_2021; expected 121400000.0
quietly summarize value if role == "ng_SD_2021"
assert r(N) == 1
scalar f4960 = r(mean)
display "ng_SD_2021 = " %20.6f f4960
* f4961 = el_SD_2021; expected 616500000.0
quietly summarize value if role == "el_SD_2021"
assert r(N) == 1
scalar f4961 = r(mean)
display "el_SD_2021 = " %20.6f f4961
* f4962 = ng_over_el_SD_2021; expected 0.19691808596918087
scalar f4962 = f4960/f4961
display "ng_over_el_SD_2021 = " %20.6f f4962
* f4963 = ng_TN_2021; expected 737900000.0
quietly summarize value if role == "ng_TN_2021"
assert r(N) == 1
scalar f4963 = r(mean)
display "ng_TN_2021 = " %20.6f f4963
* f4964 = el_TN_2021; expected 4741600000.0
quietly summarize value if role == "el_TN_2021"
assert r(N) == 1
scalar f4964 = r(mean)
display "el_TN_2021 = " %20.6f f4964
* f4965 = ng_over_el_TN_2021; expected 0.15562257465834317
scalar f4965 = f4963/f4964
display "ng_over_el_TN_2021 = " %20.6f f4965
* f4966 = ng_TX_2021; expected 2908200000.0
quietly summarize value if role == "ng_TX_2021"
assert r(N) == 1
scalar f4966 = r(mean)
display "ng_TX_2021 = " %20.6f f4966
* f4967 = el_TX_2021; expected 18772300000.0
quietly summarize value if role == "el_TX_2021"
assert r(N) == 1
scalar f4967 = r(mean)
display "el_TX_2021 = " %20.6f f4967
* f4968 = ng_over_el_TX_2021; expected 0.15491974877878575
scalar f4968 = f4966/f4967
display "ng_over_el_TX_2021 = " %20.6f f4968
* f4969 = ng_UT_2021; expected 643900000.0
quietly summarize value if role == "ng_UT_2021"
assert r(N) == 1
scalar f4969 = r(mean)
display "ng_UT_2021 = " %20.6f f4969
* f4970 = el_UT_2021; expected 1142200000.0
quietly summarize value if role == "el_UT_2021"
assert r(N) == 1
scalar f4970 = r(mean)
display "el_UT_2021 = " %20.6f f4970
* f4971 = ng_over_el_UT_2021; expected 0.5637366485729295
scalar f4971 = f4969/f4970
display "ng_over_el_UT_2021 = " %20.6f f4971
* f4972 = ng_VA_2021; expected 1111700000.0
quietly summarize value if role == "ng_VA_2021"
assert r(N) == 1
scalar f4972 = r(mean)
display "ng_VA_2021 = " %20.6f f4972
* f4973 = el_VA_2021; expected 5579600000.0
quietly summarize value if role == "el_VA_2021"
assert r(N) == 1
scalar f4973 = r(mean)
display "el_VA_2021 = " %20.6f f4973
* f4974 = ng_over_el_VA_2021; expected 0.19924367338160442
scalar f4974 = f4972/f4973
display "ng_over_el_VA_2021 = " %20.6f f4974
* f4975 = ng_VT_2021; expected 52300000.0
quietly summarize value if role == "ng_VT_2021"
assert r(N) == 1
scalar f4975 = r(mean)
display "ng_VT_2021 = " %20.6f f4975
* f4976 = el_VT_2021; expected 418700000.0
quietly summarize value if role == "el_VT_2021"
assert r(N) == 1
scalar f4976 = r(mean)
display "el_VT_2021 = " %20.6f f4976
* f4977 = ng_over_el_VT_2021; expected 0.1249104370671125
scalar f4977 = f4975/f4976
display "ng_over_el_VT_2021 = " %20.6f f4977
* f4978 = ng_WA_2021; expected 1041000000.0
quietly summarize value if role == "ng_WA_2021"
assert r(N) == 1
scalar f4978 = r(mean)
display "ng_WA_2021 = " %20.6f f4978
* f4979 = el_WA_2021; expected 3843700000.0
quietly summarize value if role == "el_WA_2021"
assert r(N) == 1
scalar f4979 = r(mean)
display "el_WA_2021 = " %20.6f f4979
* f4980 = ng_over_el_WA_2021; expected 0.2708327913208627
scalar f4980 = f4978/f4979
display "ng_over_el_WA_2021 = " %20.6f f4980
* f4981 = ng_WI_2021; expected 1289300000.0
quietly summarize value if role == "ng_WI_2021"
assert r(N) == 1
scalar f4981 = r(mean)
display "ng_WI_2021 = " %20.6f f4981
* f4982 = el_WI_2021; expected 3320200000.0
quietly summarize value if role == "el_WI_2021"
assert r(N) == 1
scalar f4982 = r(mean)
display "el_WI_2021 = " %20.6f f4982
* f4983 = ng_over_el_WI_2021; expected 0.38831998072405277
scalar f4983 = f4981/f4982
display "ng_over_el_WI_2021 = " %20.6f f4983
* f4984 = ng_WV_2021; expected 249100000.0
quietly summarize value if role == "ng_WV_2021"
assert r(N) == 1
scalar f4984 = r(mean)
display "ng_WV_2021 = " %20.6f f4984
* f4985 = el_WV_2021; expected 1343200000.0
quietly summarize value if role == "el_WV_2021"
assert r(N) == 1
scalar f4985 = r(mean)
display "el_WV_2021 = " %20.6f f4985
* f4986 = ng_over_el_WV_2021; expected 0.1854526503871352
scalar f4986 = f4984/f4985
display "ng_over_el_WV_2021 = " %20.6f f4986
* f4987 = ng_WY_2021; expected 129000000.0
quietly summarize value if role == "ng_WY_2021"
assert r(N) == 1
scalar f4987 = r(mean)
display "ng_WY_2021 = " %20.6f f4987
* f4988 = el_WY_2021; expected 323700000.0
quietly summarize value if role == "el_WY_2021"
assert r(N) == 1
scalar f4988 = r(mean)
display "el_WY_2021 = " %20.6f f4988
* f4989 = ng_over_el_WY_2021; expected 0.3985171455050973
scalar f4989 = f4987/f4988
display "ng_over_el_WY_2021 = " %20.6f f4989
* f4990 = ng_US_2021; expected 57471700000.0
quietly summarize value if role == "ng_US_2021"
assert r(N) == 1
scalar f4990 = r(mean)
display "ng_US_2021 = " %20.6f f4990
* f4991 = el_US_2021; expected 200833900000.0
quietly summarize value if role == "el_US_2021"
assert r(N) == 1
scalar f4991 = r(mean)
display "el_US_2021 = " %20.6f f4991
* f4992 = ng_over_el_US_2021; expected 0.28616533364138225
scalar f4992 = f4990/f4991
display "ng_over_el_US_2021 = " %20.6f f4992
* f4993 = ng_AK_2022; expected 223800000.0
quietly summarize value if role == "ng_AK_2022"
assert r(N) == 1
scalar f4993 = r(mean)
display "ng_AK_2022 = " %20.6f f4993
* f4994 = el_AK_2022; expected 473800000.0
quietly summarize value if role == "el_AK_2022"
assert r(N) == 1
scalar f4994 = r(mean)
display "el_AK_2022 = " %20.6f f4994
* f4995 = ng_over_el_AK_2022; expected 0.4723512030392571
scalar f4995 = f4993/f4994
display "ng_over_el_AK_2022 = " %20.6f f4995
* f4996 = ng_AL_2022; expected 528100000.0
quietly summarize value if role == "ng_AL_2022"
assert r(N) == 1
scalar f4996 = r(mean)
display "ng_AL_2022 = " %20.6f f4996
* f4997 = el_AL_2022; expected 4690800000.0
quietly summarize value if role == "el_AL_2022"
assert r(N) == 1
scalar f4997 = r(mean)
display "el_AL_2022 = " %20.6f f4997
* f4998 = ng_over_el_AL_2022; expected 0.11258207555214463
scalar f4998 = f4996/f4997
display "ng_over_el_AL_2022 = " %20.6f f4998
* f4999 = ng_AR_2022; expected 531800000.0
quietly summarize value if role == "ng_AR_2022"
assert r(N) == 1
scalar f4999 = r(mean)
display "ng_AR_2022 = " %20.6f f4999
* f5000 = el_AR_2022; expected 2320500000.0
quietly summarize value if role == "el_AR_2022"
assert r(N) == 1
scalar f5000 = r(mean)
display "el_AR_2022 = " %20.6f f5000
* f5001 = ng_over_el_AR_2022; expected 0.22917474682180564
scalar f5001 = f4999/f5000
display "ng_over_el_AR_2022 = " %20.6f f5001
* f5002 = ng_AZ_2022; expected 750900000.0
quietly summarize value if role == "ng_AZ_2022"
assert r(N) == 1
scalar f5002 = r(mean)
display "ng_AZ_2022 = " %20.6f f5002
* f5003 = el_AZ_2022; expected 4994800000.0
quietly summarize value if role == "el_AZ_2022"
assert r(N) == 1
scalar f5003 = r(mean)
display "el_AZ_2022 = " %20.6f f5003
* f5004 = ng_over_el_AZ_2022; expected 0.15033634980379595
scalar f5004 = f5002/f5003
display "ng_over_el_AZ_2022 = " %20.6f f5004
* f5005 = ng_CA_2022; expected 8717600000.0
quietly summarize value if role == "ng_CA_2022"
assert r(N) == 1
scalar f5005 = r(mean)
display "ng_CA_2022 = " %20.6f f5005
* f5006 = el_CA_2022; expected 23136700000.0
quietly summarize value if role == "el_CA_2022"
assert r(N) == 1
scalar f5006 = r(mean)
display "el_CA_2022 = " %20.6f f5006
* f5007 = ng_over_el_CA_2022; expected 0.37678666361235613
scalar f5007 = f5005/f5006
display "ng_over_el_CA_2022 = " %20.6f f5007
* f5008 = ng_CO_2022; expected 1810900000.0
quietly summarize value if role == "ng_CO_2022"
assert r(N) == 1
scalar f5008 = r(mean)
display "ng_CO_2022 = " %20.6f f5008
* f5009 = el_CO_2022; expected 2922500000.0
quietly summarize value if role == "el_CO_2022"
assert r(N) == 1
scalar f5009 = r(mean)
display "el_CO_2022 = " %20.6f f5009
* f5010 = ng_over_el_CO_2022; expected 0.6196407185628743
scalar f5010 = f5008/f5009
display "ng_over_el_CO_2022 = " %20.6f f5010
* f5011 = ng_CT_2022; expected 931700000.0
quietly summarize value if role == "ng_CT_2022"
assert r(N) == 1
scalar f5011 = r(mean)
display "ng_CT_2022 = " %20.6f f5011
* f5012 = el_CT_2022; expected 3246400000.0
quietly summarize value if role == "el_CT_2022"
assert r(N) == 1
scalar f5012 = r(mean)
display "el_CT_2022 = " %20.6f f5012
* f5013 = ng_over_el_CT_2022; expected 0.286994825036964
scalar f5013 = f5011/f5012
display "ng_over_el_CT_2022 = " %20.6f f5013
* f5014 = ng_DC_2022; expected 198200000.0
quietly summarize value if role == "ng_DC_2022"
assert r(N) == 1
scalar f5014 = r(mean)
display "ng_DC_2022 = " %20.6f f5014
* f5015 = el_DC_2022; expected 357300000.0
quietly summarize value if role == "el_DC_2022"
assert r(N) == 1
scalar f5015 = r(mean)
display "el_DC_2022 = " %20.6f f5015
* f5016 = ng_over_el_DC_2022; expected 0.554715924993003
scalar f5016 = f5014/f5015
display "ng_over_el_DC_2022 = " %20.6f f5016
* f5017 = ng_DE_2022; expected 179100000.0
quietly summarize value if role == "ng_DE_2022"
assert r(N) == 1
scalar f5017 = r(mean)
display "ng_DE_2022 = " %20.6f f5017
* f5018 = el_DE_2022; expected 714300000.0
quietly summarize value if role == "el_DE_2022"
assert r(N) == 1
scalar f5018 = r(mean)
display "el_DE_2022 = " %20.6f f5018
* f5019 = ng_over_el_DE_2022; expected 0.250734985300294
scalar f5019 = f5017/f5018
display "ng_over_el_DE_2022 = " %20.6f f5019
* f5020 = ng_FL_2022; expected 498600000.0
quietly summarize value if role == "ng_FL_2022"
assert r(N) == 1
scalar f5020 = r(mean)
display "ng_FL_2022 = " %20.6f f5020
* f5021 = el_FL_2022; expected 18664400000.0
quietly summarize value if role == "el_FL_2022"
assert r(N) == 1
scalar f5021 = r(mean)
display "el_FL_2022 = " %20.6f f5021
* f5022 = ng_over_el_FL_2022; expected 0.026713958123486422
scalar f5022 = f5020/f5021
display "ng_over_el_FL_2022 = " %20.6f f5022
* f5023 = ng_GA_2022; expected 2424700000.0
quietly summarize value if role == "ng_GA_2022"
assert r(N) == 1
scalar f5023 = r(mean)
display "ng_GA_2022 = " %20.6f f5023
* f5024 = el_GA_2022; expected 8437900000.0
quietly summarize value if role == "el_GA_2022"
assert r(N) == 1
scalar f5024 = r(mean)
display "el_GA_2022 = " %20.6f f5024
* f5025 = ng_over_el_GA_2022; expected 0.2873582289432205
scalar f5025 = f5023/f5024
display "ng_over_el_GA_2022 = " %20.6f f5025
* f5026 = ng_HI_2022; expected 34400000.0
quietly summarize value if role == "ng_HI_2022"
assert r(N) == 1
scalar f5026 = r(mean)
display "ng_HI_2022 = " %20.6f f5026
* f5027 = el_HI_2022; expected 1182600000.0
quietly summarize value if role == "el_HI_2022"
assert r(N) == 1
scalar f5027 = r(mean)
display "el_HI_2022 = " %20.6f f5027
* f5028 = ng_over_el_HI_2022; expected 0.02908844917977338
scalar f5028 = f5026/f5027
display "ng_over_el_HI_2022 = " %20.6f f5028
* f5029 = ng_IA_2022; expected 924600000.0
quietly summarize value if role == "ng_IA_2022"
assert r(N) == 1
scalar f5029 = r(mean)
display "ng_IA_2022 = " %20.6f f5029
* f5030 = el_IA_2022; expected 1997100000.0
quietly summarize value if role == "el_IA_2022"
assert r(N) == 1
scalar f5030 = r(mean)
display "el_IA_2022 = " %20.6f f5030
* f5031 = ng_over_el_IA_2022; expected 0.46297130839717593
scalar f5031 = f5029/f5030
display "ng_over_el_IA_2022 = " %20.6f f5031
* f5032 = ng_ID_2022; expected 286700000.0
quietly summarize value if role == "ng_ID_2022"
assert r(N) == 1
scalar f5032 = r(mean)
display "ng_ID_2022 = " %20.6f f5032
* f5033 = el_ID_2022; expected 1033600000.0
quietly summarize value if role == "el_ID_2022"
assert r(N) == 1
scalar f5033 = r(mean)
display "el_ID_2022 = " %20.6f f5033
* f5034 = ng_over_el_ID_2022; expected 0.27738003095975233
scalar f5034 = f5032/f5033
display "ng_over_el_ID_2022 = " %20.6f f5034
* f5035 = ng_IL_2022; expected 5855200000.0
quietly summarize value if role == "ng_IL_2022"
assert r(N) == 1
scalar f5035 = r(mean)
display "ng_IL_2022 = " %20.6f f5035
* f5036 = el_IL_2022; expected 7274100000.0
quietly summarize value if role == "el_IL_2022"
assert r(N) == 1
scalar f5036 = r(mean)
display "el_IL_2022 = " %20.6f f5036
* f5037 = ng_over_el_IL_2022; expected 0.8049380679396764
scalar f5037 = f5035/f5036
display "ng_over_el_IL_2022 = " %20.6f f5037
* f5038 = ng_IN_2022; expected 1665400000.0
quietly summarize value if role == "ng_IN_2022"
assert r(N) == 1
scalar f5038 = r(mean)
display "ng_IN_2022 = " %20.6f f5038
* f5039 = el_IN_2022; expected 4970200000.0
quietly summarize value if role == "el_IN_2022"
assert r(N) == 1
scalar f5039 = r(mean)
display "el_IN_2022 = " %20.6f f5039
* f5040 = ng_over_el_IN_2022; expected 0.3350770592732687
scalar f5040 = f5038/f5039
display "ng_over_el_IN_2022 = " %20.6f f5040
* f5041 = ng_KS_2022; expected 938300000.0
quietly summarize value if role == "ng_KS_2022"
assert r(N) == 1
scalar f5041 = r(mean)
display "ng_KS_2022 = " %20.6f f5041
* f5042 = el_KS_2022; expected 2020800000.0
quietly summarize value if role == "el_KS_2022"
assert r(N) == 1
scalar f5042 = r(mean)
display "el_KS_2022 = " %20.6f f5042
* f5043 = ng_over_el_KS_2022; expected 0.4643210609659541
scalar f5043 = f5041/f5042
display "ng_over_el_KS_2022 = " %20.6f f5043
* f5044 = ng_KY_2022; expected 726400000.0
quietly summarize value if role == "ng_KY_2022"
assert r(N) == 1
scalar f5044 = r(mean)
display "ng_KY_2022 = " %20.6f f5044
* f5045 = el_KY_2022; expected 3466100000.0
quietly summarize value if role == "el_KY_2022"
assert r(N) == 1
scalar f5045 = r(mean)
display "el_KY_2022 = " %20.6f f5045
* f5046 = ng_over_el_KY_2022; expected 0.20957271861746632
scalar f5046 = f5044/f5045
display "ng_over_el_KY_2022 = " %20.6f f5046
* f5047 = ng_LA_2022; expected 561200000.0
quietly summarize value if role == "ng_LA_2022"
assert r(N) == 1
scalar f5047 = r(mean)
display "ng_LA_2022 = " %20.6f f5047
* f5048 = el_LA_2022; expected 4067100000.0
quietly summarize value if role == "el_LA_2022"
assert r(N) == 1
scalar f5048 = r(mean)
display "el_LA_2022 = " %20.6f f5048
* f5049 = ng_over_el_LA_2022; expected 0.13798529664871775
scalar f5049 = f5047/f5048
display "ng_over_el_LA_2022 = " %20.6f f5049
* f5050 = ng_MA_2022; expected 2690100000.0
quietly summarize value if role == "ng_MA_2022"
assert r(N) == 1
scalar f5050 = r(mean)
display "ng_MA_2022 = " %20.6f f5050
* f5051 = el_MA_2022; expected 5196300000.0
quietly summarize value if role == "el_MA_2022"
assert r(N) == 1
scalar f5051 = r(mean)
display "el_MA_2022 = " %20.6f f5051
* f5052 = ng_over_el_MA_2022; expected 0.5176952831822643
scalar f5052 = f5050/f5051
display "ng_over_el_MA_2022 = " %20.6f f5052
* f5053 = ng_MD_2022; expected 1400600000.0
quietly summarize value if role == "ng_MD_2022"
assert r(N) == 1
scalar f5053 = r(mean)
display "ng_MD_2022 = " %20.6f f5053
* f5054 = el_MD_2022; expected 4057900000.0
quietly summarize value if role == "el_MD_2022"
assert r(N) == 1
scalar f5054 = r(mean)
display "el_MD_2022 = " %20.6f f5054
* f5055 = ng_over_el_MD_2022; expected 0.3451538973360605
scalar f5055 = f5053/f5054
display "ng_over_el_MD_2022 = " %20.6f f5055
* f5056 = ng_ME_2022; expected 63400000.0
quietly summarize value if role == "ng_ME_2022"
assert r(N) == 1
scalar f5056 = r(mean)
display "ng_ME_2022 = " %20.6f f5056
* f5057 = el_ME_2022; expected 1142500000.0
quietly summarize value if role == "el_ME_2022"
assert r(N) == 1
scalar f5057 = r(mean)
display "el_ME_2022 = " %20.6f f5057
* f5058 = ng_over_el_ME_2022; expected 0.05549234135667396
scalar f5058 = f5056/f5057
display "ng_over_el_ME_2022 = " %20.6f f5058
* f5059 = ng_MI_2022; expected 3717700000.0
quietly summarize value if role == "ng_MI_2022"
assert r(N) == 1
scalar f5059 = r(mean)
display "ng_MI_2022 = " %20.6f f5059
* f5060 = el_MI_2022; expected 6256000000.0
quietly summarize value if role == "el_MI_2022"
assert r(N) == 1
scalar f5060 = r(mean)
display "el_MI_2022 = " %20.6f f5060
* f5061 = ng_over_el_MI_2022; expected 0.5942615089514066
scalar f5061 = f5059/f5060
display "ng_over_el_MI_2022 = " %20.6f f5061
* f5062 = ng_MN_2022; expected 1827200000.0
quietly summarize value if role == "ng_MN_2022"
assert r(N) == 1
scalar f5062 = r(mean)
display "ng_MN_2022 = " %20.6f f5062
* f5063 = el_MN_2022; expected 3336400000.0
quietly summarize value if role == "el_MN_2022"
assert r(N) == 1
scalar f5063 = r(mean)
display "el_MN_2022 = " %20.6f f5063
* f5064 = ng_over_el_MN_2022; expected 0.5476561563361707
scalar f5064 = f5062/f5063
display "ng_over_el_MN_2022 = " %20.6f f5064
* f5065 = ng_MO_2022; expected 1481000000.0
quietly summarize value if role == "ng_MO_2022"
assert r(N) == 1
scalar f5065 = r(mean)
display "ng_MO_2022 = " %20.6f f5065
* f5066 = el_MO_2022; expected 4373900000.0
quietly summarize value if role == "el_MO_2022"
assert r(N) == 1
scalar f5066 = r(mean)
display "el_MO_2022 = " %20.6f f5066
* f5067 = ng_over_el_MO_2022; expected 0.3385994192825625
scalar f5067 = f5065/f5066
display "ng_over_el_MO_2022 = " %20.6f f5067
* f5068 = ng_MS_2022; expected 324900000.0
quietly summarize value if role == "ng_MS_2022"
assert r(N) == 1
scalar f5068 = r(mean)
display "ng_MS_2022 = " %20.6f f5068
* f5069 = el_MS_2022; expected 2348600000.0
quietly summarize value if role == "el_MS_2022"
assert r(N) == 1
scalar f5069 = r(mean)
display "el_MS_2022 = " %20.6f f5069
* f5070 = ng_over_el_MS_2022; expected 0.13833773311760197
scalar f5070 = f5068/f5069
display "ng_over_el_MS_2022 = " %20.6f f5070
* f5071 = ng_MT_2022; expected 242400000.0
quietly summarize value if role == "ng_MT_2022"
assert r(N) == 1
scalar f5071 = r(mean)
display "ng_MT_2022 = " %20.6f f5071
* f5072 = el_MT_2022; expected 668000000.0
quietly summarize value if role == "el_MT_2022"
assert r(N) == 1
scalar f5072 = r(mean)
display "el_MT_2022 = " %20.6f f5072
* f5073 = ng_over_el_MT_2022; expected 0.362874251497006
scalar f5073 = f5071/f5072
display "ng_over_el_MT_2022 = " %20.6f f5073
* f5074 = ng_NC_2022; expected 1238100000.0
quietly summarize value if role == "ng_NC_2022"
assert r(N) == 1
scalar f5074 = r(mean)
display "ng_NC_2022 = " %20.6f f5074
* f5075 = el_NC_2022; expected 7253500000.0
quietly summarize value if role == "el_NC_2022"
assert r(N) == 1
scalar f5075 = r(mean)
display "el_NC_2022 = " %20.6f f5075
* f5076 = ng_over_el_NC_2022; expected 0.17069001171848072
scalar f5076 = f5074/f5075
display "ng_over_el_NC_2022 = " %20.6f f5076
* f5077 = ng_ND_2022; expected 152400000.0
quietly summarize value if role == "ng_ND_2022"
assert r(N) == 1
scalar f5077 = r(mean)
display "ng_ND_2022 = " %20.6f f5077
* f5078 = el_ND_2022; expected 575500000.0
quietly summarize value if role == "el_ND_2022"
assert r(N) == 1
scalar f5078 = r(mean)
display "el_ND_2022 = " %20.6f f5078
* f5079 = ng_over_el_ND_2022; expected 0.2648132059079062
scalar f5079 = f5077/f5078
display "ng_over_el_ND_2022 = " %20.6f f5079
* f5080 = ng_NE_2022; expected 505600000.0
quietly summarize value if role == "ng_NE_2022"
assert r(N) == 1
scalar f5080 = r(mean)
display "ng_NE_2022 = " %20.6f f5080
* f5081 = el_NE_2022; expected 1185500000.0
quietly summarize value if role == "el_NE_2022"
assert r(N) == 1
scalar f5081 = r(mean)
display "el_NE_2022 = " %20.6f f5081
* f5082 = ng_over_el_NE_2022; expected 0.42648671446646985
scalar f5082 = f5080/f5081
display "ng_over_el_NE_2022 = " %20.6f f5082
* f5083 = ng_NH_2022; expected 152300000.0
quietly summarize value if role == "ng_NH_2022"
assert r(N) == 1
scalar f5083 = r(mean)
display "ng_NH_2022 = " %20.6f f5083
* f5084 = el_NH_2022; expected 1224100000.0
quietly summarize value if role == "el_NH_2022"
assert r(N) == 1
scalar f5084 = r(mean)
display "el_NH_2022 = " %20.6f f5084
* f5085 = ng_over_el_NH_2022; expected 0.12441793971080795
scalar f5085 = f5083/f5084
display "ng_over_el_NH_2022 = " %20.6f f5085
* f5086 = ng_NJ_2022; expected 2987800000.0
quietly summarize value if role == "ng_NJ_2022"
assert r(N) == 1
scalar f5086 = r(mean)
display "ng_NJ_2022 = " %20.6f f5086
* f5087 = el_NJ_2022; expected 5031600000.0
quietly summarize value if role == "el_NJ_2022"
assert r(N) == 1
scalar f5087 = r(mean)
display "el_NJ_2022 = " %20.6f f5087
* f5088 = ng_over_el_NJ_2022; expected 0.5938071388822641
scalar f5088 = f5086/f5087
display "ng_over_el_NJ_2022 = " %20.6f f5088
* f5089 = ng_NM_2022; expected 458100000.0
quietly summarize value if role == "ng_NM_2022"
assert r(N) == 1
scalar f5089 = r(mean)
display "ng_NM_2022 = " %20.6f f5089
* f5090 = el_NM_2022; expected 1008200000.0
quietly summarize value if role == "el_NM_2022"
assert r(N) == 1
scalar f5090 = r(mean)
display "el_NM_2022 = " %20.6f f5090
* f5091 = ng_over_el_NM_2022; expected 0.4543741321166435
scalar f5091 = f5089/f5090
display "ng_over_el_NM_2022 = " %20.6f f5091
* f5092 = ng_NV_2022; expected 599300000.0
quietly summarize value if role == "ng_NV_2022"
assert r(N) == 1
scalar f5092 = r(mean)
display "ng_NV_2022 = " %20.6f f5092
* f5093 = el_NV_2022; expected 1971500000.0
quietly summarize value if role == "el_NV_2022"
assert r(N) == 1
scalar f5093 = r(mean)
display "el_NV_2022 = " %20.6f f5093
* f5094 = ng_over_el_NV_2022; expected 0.3039817397920365
scalar f5094 = f5092/f5093
display "ng_over_el_NV_2022 = " %20.6f f5094
* f5095 = ng_NY_2022; expected 7350400000.0
quietly summarize value if role == "ng_NY_2022"
assert r(N) == 1
scalar f5095 = r(mean)
display "ng_NY_2022 = " %20.6f f5095
* f5096 = el_NY_2022; expected 11531700000.0
quietly summarize value if role == "el_NY_2022"
assert r(N) == 1
scalar f5096 = r(mean)
display "el_NY_2022 = " %20.6f f5096
* f5097 = ng_over_el_NY_2022; expected 0.6374081878647554
scalar f5097 = f5095/f5096
display "ng_over_el_NY_2022 = " %20.6f f5097
* f5098 = ng_OH_2022; expected 3826000000.0
quietly summarize value if role == "ng_OH_2022"
assert r(N) == 1
scalar f5098 = r(mean)
display "ng_OH_2022 = " %20.6f f5098
* f5099 = el_OH_2022; expected 7384100000.0
quietly summarize value if role == "el_OH_2022"
assert r(N) == 1
scalar f5099 = r(mean)
display "el_OH_2022 = " %20.6f f5099
* f5100 = ng_over_el_OH_2022; expected 0.5181403285437629
scalar f5100 = f5098/f5099
display "ng_over_el_OH_2022 = " %20.6f f5100
* f5101 = ng_OK_2022; expected 904900000.0
quietly summarize value if role == "ng_OK_2022"
assert r(N) == 1
scalar f5101 = r(mean)
display "ng_OK_2022 = " %20.6f f5101
* f5102 = el_OK_2022; expected 3170100000.0
quietly summarize value if role == "el_OK_2022"
assert r(N) == 1
scalar f5102 = r(mean)
display "el_OK_2022 = " %20.6f f5102
* f5103 = ng_over_el_OK_2022; expected 0.28544840856755305
scalar f5103 = f5101/f5102
display "ng_over_el_OK_2022 = " %20.6f f5103
* f5104 = ng_OR_2022; expected 629100000.0
quietly summarize value if role == "ng_OR_2022"
assert r(N) == 1
scalar f5104 = r(mean)
display "ng_OR_2022 = " %20.6f f5104
* f5105 = el_OR_2022; expected 2367500000.0
quietly summarize value if role == "el_OR_2022"
assert r(N) == 1
scalar f5105 = r(mean)
display "el_OR_2022 = " %20.6f f5105
* f5106 = ng_over_el_OR_2022; expected 0.2657233368532207
scalar f5106 = f5104/f5105
display "ng_over_el_OR_2022 = " %20.6f f5106
* f5107 = ng_PA_2022; expected 3546300000.0
quietly summarize value if role == "ng_PA_2022"
assert r(N) == 1
scalar f5107 = r(mean)
display "ng_PA_2022 = " %20.6f f5107
* f5108 = el_PA_2022; expected 8994500000.0
quietly summarize value if role == "el_PA_2022"
assert r(N) == 1
scalar f5108 = r(mean)
display "el_PA_2022 = " %20.6f f5108
* f5109 = ng_over_el_PA_2022; expected 0.39427427872588805
scalar f5109 = f5107/f5108
display "ng_over_el_PA_2022 = " %20.6f f5109
* f5110 = ng_RI_2022; expected 331100000.0
quietly summarize value if role == "ng_RI_2022"
assert r(N) == 1
scalar f5110 = r(mean)
display "ng_RI_2022 = " %20.6f f5110
* f5111 = el_RI_2022; expected 735400000.0
quietly summarize value if role == "el_RI_2022"
assert r(N) == 1
scalar f5111 = r(mean)
display "el_RI_2022 = " %20.6f f5111
* f5112 = ng_over_el_RI_2022; expected 0.4502311667119935
scalar f5112 = f5110/f5111
display "ng_over_el_RI_2022 = " %20.6f f5112
* f5113 = ng_SC_2022; expected 524300000.0
quietly summarize value if role == "ng_SC_2022"
assert r(N) == 1
scalar f5113 = r(mean)
display "ng_SC_2022 = " %20.6f f5113
* f5114 = el_SC_2022; expected 4387000000.0
quietly summarize value if role == "el_SC_2022"
assert r(N) == 1
scalar f5114 = r(mean)
display "el_SC_2022 = " %20.6f f5114
* f5115 = ng_over_el_SC_2022; expected 0.11951219512195121
scalar f5115 = f5113/f5114
display "ng_over_el_SC_2022 = " %20.6f f5115
* f5116 = ng_SD_2022; expected 160200000.0
quietly summarize value if role == "ng_SD_2022"
assert r(N) == 1
scalar f5116 = r(mean)
display "ng_SD_2022 = " %20.6f f5116
* f5117 = el_SD_2022; expected 643700000.0
quietly summarize value if role == "el_SD_2022"
assert r(N) == 1
scalar f5117 = r(mean)
display "el_SD_2022 = " %20.6f f5117
* f5118 = ng_over_el_SD_2022; expected 0.2488736989280721
scalar f5118 = f5116/f5117
display "ng_over_el_SD_2022 = " %20.6f f5118
* f5119 = ng_TN_2022; expected 907300000.0
quietly summarize value if role == "ng_TN_2022"
assert r(N) == 1
scalar f5119 = r(mean)
display "ng_TN_2022 = " %20.6f f5119
* f5120 = el_TN_2022; expected 5339500000.0
quietly summarize value if role == "el_TN_2022"
assert r(N) == 1
scalar f5120 = r(mean)
display "el_TN_2022 = " %20.6f f5120
* f5121 = ng_over_el_TN_2022; expected 0.16992227736679463
scalar f5121 = f5119/f5120
display "ng_over_el_TN_2022 = " %20.6f f5121
* f5122 = ng_TX_2022; expected 3845300000.0
quietly summarize value if role == "ng_TX_2022"
assert r(N) == 1
scalar f5122 = r(mean)
display "ng_TX_2022 = " %20.6f f5122
* f5123 = el_TX_2022; expected 23474700000.0
quietly summarize value if role == "el_TX_2022"
assert r(N) == 1
scalar f5123 = r(mean)
display "el_TX_2022 = " %20.6f f5123
* f5124 = ng_over_el_TX_2022; expected 0.16380614022756415
scalar f5124 = f5122/f5123
display "ng_over_el_TX_2022 = " %20.6f f5124
* f5125 = ng_UT_2022; expected 825700000.0
quietly summarize value if role == "ng_UT_2022"
assert r(N) == 1
scalar f5125 = r(mean)
display "ng_UT_2022 = " %20.6f f5125
* f5126 = el_UT_2022; expected 1230200000.0
quietly summarize value if role == "el_UT_2022"
assert r(N) == 1
scalar f5126 = r(mean)
display "el_UT_2022 = " %20.6f f5126
* f5127 = ng_over_el_UT_2022; expected 0.6711916761502195
scalar f5127 = f5125/f5126
display "ng_over_el_UT_2022 = " %20.6f f5127
* f5128 = ng_VA_2022; expected 1356500000.0
quietly summarize value if role == "ng_VA_2022"
assert r(N) == 1
scalar f5128 = r(mean)
display "ng_VA_2022 = " %20.6f f5128
* f5129 = el_VA_2022; expected 6233100000.0
quietly summarize value if role == "el_VA_2022"
assert r(N) == 1
scalar f5129 = r(mean)
display "el_VA_2022 = " %20.6f f5129
* f5130 = ng_over_el_VA_2022; expected 0.21762846737578412
scalar f5130 = f5128/f5129
display "ng_over_el_VA_2022 = " %20.6f f5130
* f5131 = ng_VT_2022; expected 60700000.0
quietly summarize value if role == "ng_VT_2022"
assert r(N) == 1
scalar f5131 = r(mean)
display "ng_VT_2022 = " %20.6f f5131
* f5132 = el_VT_2022; expected 435900000.0
quietly summarize value if role == "el_VT_2022"
assert r(N) == 1
scalar f5132 = r(mean)
display "el_VT_2022 = " %20.6f f5132
* f5133 = ng_over_el_VT_2022; expected 0.1392521220463409
scalar f5133 = f5131/f5132
display "ng_over_el_VT_2022 = " %20.6f f5133
* f5134 = ng_WA_2022; expected 1205100000.0
quietly summarize value if role == "ng_WA_2022"
assert r(N) == 1
scalar f5134 = r(mean)
display "ng_WA_2022 = " %20.6f f5134
* f5135 = el_WA_2022; expected 4079200000.0
quietly summarize value if role == "el_WA_2022"
assert r(N) == 1
scalar f5135 = r(mean)
display "el_WA_2022 = " %20.6f f5135
* f5136 = ng_over_el_WA_2022; expected 0.2954255736418906
scalar f5136 = f5134/f5135
display "ng_over_el_WA_2022 = " %20.6f f5136
* f5137 = ng_WI_2022; expected 1692100000.0
quietly summarize value if role == "ng_WI_2022"
assert r(N) == 1
scalar f5137 = r(mean)
display "ng_WI_2022 = " %20.6f f5137
* f5138 = el_WI_2022; expected 3575900000.0
quietly summarize value if role == "el_WI_2022"
assert r(N) == 1
scalar f5138 = r(mean)
display "el_WI_2022 = " %20.6f f5138
* f5139 = ng_over_el_WI_2022; expected 0.4731955591599318
scalar f5139 = f5137/f5138
display "ng_over_el_WI_2022 = " %20.6f f5139
* f5140 = ng_WV_2022; expected 302600000.0
quietly summarize value if role == "ng_WV_2022"
assert r(N) == 1
scalar f5140 = r(mean)
display "ng_WV_2022 = " %20.6f f5140
* f5141 = el_WV_2022; expected 1473400000.0
quietly summarize value if role == "el_WV_2022"
assert r(N) == 1
scalar f5141 = r(mean)
display "el_WV_2022 = " %20.6f f5141
* f5142 = ng_over_el_WV_2022; expected 0.20537532238360257
scalar f5142 = f5140/f5141
display "ng_over_el_WV_2022 = " %20.6f f5142
* f5143 = ng_WY_2022; expected 180000000.0
quietly summarize value if role == "ng_WY_2022"
assert r(N) == 1
scalar f5143 = r(mean)
display "ng_WY_2022 = " %20.6f f5143
* f5144 = el_WY_2022; expected 333600000.0
quietly summarize value if role == "el_WY_2022"
assert r(N) == 1
scalar f5144 = r(mean)
display "el_WY_2022 = " %20.6f f5144
* f5145 = ng_over_el_WY_2022; expected 0.539568345323741
scalar f5145 = f5143/f5144
display "ng_over_el_WY_2022 = " %20.6f f5145
* f5146 = ng_US_2022; expected 73276400000.0
quietly summarize value if role == "ng_US_2022"
assert r(N) == 1
scalar f5146 = r(mean)
display "ng_US_2022 = " %20.6f f5146
* f5147 = el_US_2022; expected 226989600000.0
quietly summarize value if role == "el_US_2022"
assert r(N) == 1
scalar f5147 = r(mean)
display "el_US_2022 = " %20.6f f5147
* f5148 = ng_over_el_US_2022; expected 0.3228183141430268
scalar f5148 = f5146/f5147
display "ng_over_el_US_2022 = " %20.6f f5148
* f5149 = ng_AK_2023; expected 235800000.0
quietly summarize value if role == "ng_AK_2023"
assert r(N) == 1
scalar f5149 = r(mean)
display "ng_AK_2023 = " %20.6f f5149
* f5150 = el_AK_2023; expected 490100000.0
quietly summarize value if role == "el_AK_2023"
assert r(N) == 1
scalar f5150 = r(mean)
display "el_AK_2023 = " %20.6f f5150
* f5151 = ng_over_el_AK_2023; expected 0.48112630075494794
scalar f5151 = f5149/f5150
display "ng_over_el_AK_2023 = " %20.6f f5151
* f5152 = ng_AL_2023; expected 551000000.0
quietly summarize value if role == "ng_AL_2023"
assert r(N) == 1
scalar f5152 = r(mean)
display "ng_AL_2023 = " %20.6f f5152
* f5153 = el_AL_2023; expected 4593800000.0
quietly summarize value if role == "el_AL_2023"
assert r(N) == 1
scalar f5153 = r(mean)
display "el_AL_2023 = " %20.6f f5153
* f5154 = ng_over_el_AL_2023; expected 0.11994427271539902
scalar f5154 = f5152/f5153
display "ng_over_el_AL_2023 = " %20.6f f5154
* f5155 = ng_AR_2023; expected 514400000.0
quietly summarize value if role == "ng_AR_2023"
assert r(N) == 1
scalar f5155 = r(mean)
display "ng_AR_2023 = " %20.6f f5155
* f5156 = el_AR_2023; expected 2251200000.0
quietly summarize value if role == "el_AR_2023"
assert r(N) == 1
scalar f5156 = r(mean)
display "el_AR_2023 = " %20.6f f5156
* f5157 = ng_over_el_AR_2023; expected 0.228500355366027
scalar f5157 = f5155/f5156
display "ng_over_el_AR_2023 = " %20.6f f5157
* f5158 = ng_AZ_2023; expected 876100000.0
quietly summarize value if role == "ng_AZ_2023"
assert r(N) == 1
scalar f5158 = r(mean)
display "ng_AZ_2023 = " %20.6f f5158
* f5159 = el_AZ_2023; expected 5466100000.0
quietly summarize value if role == "el_AZ_2023"
assert r(N) == 1
scalar f5159 = r(mean)
display "el_AZ_2023 = " %20.6f f5159
* f5160 = ng_over_el_AZ_2023; expected 0.16027880938877812
scalar f5160 = f5158/f5159
display "ng_over_el_AZ_2023 = " %20.6f f5160
* f5161 = ng_CA_2023; expected 10119400000.0
quietly summarize value if role == "ng_CA_2023"
assert r(N) == 1
scalar f5161 = r(mean)
display "ng_CA_2023 = " %20.6f f5161
* f5162 = el_CA_2023; expected 24439800000.0
quietly summarize value if role == "el_CA_2023"
assert r(N) == 1
scalar f5162 = r(mean)
display "el_CA_2023 = " %20.6f f5162
* f5163 = ng_over_el_CA_2023; expected 0.4140541248291721
scalar f5163 = f5161/f5162
display "ng_over_el_CA_2023 = " %20.6f f5163
* f5164 = ng_CO_2023; expected 1653100000.0
quietly summarize value if role == "ng_CO_2023"
assert r(N) == 1
scalar f5164 = r(mean)
display "ng_CO_2023 = " %20.6f f5164
* f5165 = el_CO_2023; expected 2859300000.0
quietly summarize value if role == "el_CO_2023"
assert r(N) == 1
scalar f5165 = r(mean)
display "el_CO_2023 = " %20.6f f5165
* f5166 = ng_over_el_CO_2023; expected 0.5781484978840975
scalar f5166 = f5164/f5165
display "ng_over_el_CO_2023 = " %20.6f f5166
* f5167 = ng_CT_2023; expected 886800000.0
quietly summarize value if role == "ng_CT_2023"
assert r(N) == 1
scalar f5167 = r(mean)
display "ng_CT_2023 = " %20.6f f5167
* f5168 = el_CT_2023; expected 3751200000.0
quietly summarize value if role == "el_CT_2023"
assert r(N) == 1
scalar f5168 = r(mean)
display "el_CT_2023 = " %20.6f f5168
* f5169 = ng_over_el_CT_2023; expected 0.2364043506078055
scalar f5169 = f5167/f5168
display "ng_over_el_CT_2023 = " %20.6f f5169
* f5170 = ng_DC_2023; expected 172300000.0
quietly summarize value if role == "ng_DC_2023"
assert r(N) == 1
scalar f5170 = r(mean)
display "ng_DC_2023 = " %20.6f f5170
* f5171 = el_DC_2023; expected 390000000.0
quietly summarize value if role == "el_DC_2023"
assert r(N) == 1
scalar f5171 = r(mean)
display "el_DC_2023 = " %20.6f f5171
* f5172 = ng_over_el_DC_2023; expected 0.4417948717948718
scalar f5172 = f5170/f5171
display "ng_over_el_DC_2023 = " %20.6f f5172
* f5173 = ng_DE_2023; expected 192100000.0
quietly summarize value if role == "ng_DE_2023"
assert r(N) == 1
scalar f5173 = r(mean)
display "ng_DE_2023 = " %20.6f f5173
* f5174 = el_DE_2023; expected 775800000.0
quietly summarize value if role == "el_DE_2023"
assert r(N) == 1
scalar f5174 = r(mean)
display "el_DE_2023 = " %20.6f f5174
* f5175 = ng_over_el_DE_2023; expected 0.24761536478473833
scalar f5175 = f5173/f5174
display "ng_over_el_DE_2023 = " %20.6f f5175
* f5176 = ng_FL_2023; expected 465000000.0
quietly summarize value if role == "ng_FL_2023"
assert r(N) == 1
scalar f5176 = r(mean)
display "ng_FL_2023 = " %20.6f f5176
* f5177 = el_FL_2023; expected 20652000000.0
quietly summarize value if role == "el_FL_2023"
assert r(N) == 1
scalar f5177 = r(mean)
display "el_FL_2023 = " %20.6f f5177
* f5178 = ng_over_el_FL_2023; expected 0.02251597908192911
scalar f5178 = f5176/f5177
display "ng_over_el_FL_2023 = " %20.6f f5178
* f5179 = ng_GA_2023; expected 2319300000.0
quietly summarize value if role == "ng_GA_2023"
assert r(N) == 1
scalar f5179 = r(mean)
display "ng_GA_2023 = " %20.6f f5179
* f5180 = el_GA_2023; expected 7996700000.0
quietly summarize value if role == "el_GA_2023"
assert r(N) == 1
scalar f5180 = r(mean)
display "el_GA_2023 = " %20.6f f5180
* f5181 = ng_over_el_GA_2023; expected 0.290032138257031
scalar f5181 = f5179/f5180
display "ng_over_el_GA_2023 = " %20.6f f5181
* f5182 = ng_HI_2023; expected 31700000.0
quietly summarize value if role == "ng_HI_2023"
assert r(N) == 1
scalar f5182 = r(mean)
display "ng_HI_2023 = " %20.6f f5182
* f5183 = el_HI_2023; expected 1141700000.0
quietly summarize value if role == "el_HI_2023"
assert r(N) == 1
scalar f5183 = r(mean)
display "el_HI_2023 = " %20.6f f5183
* f5184 = ng_over_el_HI_2023; expected 0.027765612682841376
scalar f5184 = f5182/f5183
display "ng_over_el_HI_2023 = " %20.6f f5184
* f5185 = ng_IA_2023; expected 709900000.0
quietly summarize value if role == "ng_IA_2023"
assert r(N) == 1
scalar f5185 = r(mean)
display "ng_IA_2023 = " %20.6f f5185
* f5186 = el_IA_2023; expected 1940400000.0
quietly summarize value if role == "el_IA_2023"
assert r(N) == 1
scalar f5186 = r(mean)
display "el_IA_2023 = " %20.6f f5186
* f5187 = ng_over_el_IA_2023; expected 0.3658524015666873
scalar f5187 = f5185/f5186
display "ng_over_el_IA_2023 = " %20.6f f5187
* f5188 = ng_ID_2023; expected 337100000.0
quietly summarize value if role == "ng_ID_2023"
assert r(N) == 1
scalar f5188 = r(mean)
display "ng_ID_2023 = " %20.6f f5188
* f5189 = el_ID_2023; expected 1082500000.0
quietly summarize value if role == "el_ID_2023"
assert r(N) == 1
scalar f5189 = r(mean)
display "el_ID_2023 = " %20.6f f5189
* f5190 = ng_over_el_ID_2023; expected 0.3114087759815242
scalar f5190 = f5188/f5189
display "ng_over_el_ID_2023 = " %20.6f f5190
* f5191 = ng_IL_2023; expected 4207000000.0
quietly summarize value if role == "ng_IL_2023"
assert r(N) == 1
scalar f5191 = r(mean)
display "ng_IL_2023 = " %20.6f f5191
* f5192 = el_IL_2023; expected 6804100000.0
quietly summarize value if role == "el_IL_2023"
assert r(N) == 1
scalar f5192 = r(mean)
display "el_IL_2023 = " %20.6f f5192
* f5193 = ng_over_el_IL_2023; expected 0.6183036698461222
scalar f5193 = f5191/f5192
display "ng_over_el_IL_2023 = " %20.6f f5193
* f5194 = ng_IN_2023; expected 1439000000.0
quietly summarize value if role == "ng_IN_2023"
assert r(N) == 1
scalar f5194 = r(mean)
display "ng_IN_2023 = " %20.6f f5194
* f5195 = el_IN_2023; expected 4741400000.0
quietly summarize value if role == "el_IN_2023"
assert r(N) == 1
scalar f5195 = r(mean)
display "el_IN_2023 = " %20.6f f5195
* f5196 = ng_over_el_IN_2023; expected 0.30349685746825833
scalar f5196 = f5194/f5195
display "ng_over_el_IN_2023 = " %20.6f f5196
* f5197 = ng_KS_2023; expected 858500000.0
quietly summarize value if role == "ng_KS_2023"
assert r(N) == 1
scalar f5197 = r(mean)
display "ng_KS_2023 = " %20.6f f5197
* f5198 = el_KS_2023; expected 1848900000.0
quietly summarize value if role == "el_KS_2023"
assert r(N) == 1
scalar f5198 = r(mean)
display "el_KS_2023 = " %20.6f f5198
* f5199 = ng_over_el_KS_2023; expected 0.4643301422467413
scalar f5199 = f5197/f5198
display "ng_over_el_KS_2023 = " %20.6f f5199
* f5200 = ng_KY_2023; expected 634700000.0
quietly summarize value if role == "ng_KY_2023"
assert r(N) == 1
scalar f5200 = r(mean)
display "ng_KY_2023 = " %20.6f f5200
* f5201 = el_KY_2023; expected 3106300000.0
quietly summarize value if role == "el_KY_2023"
assert r(N) == 1
scalar f5201 = r(mean)
display "el_KY_2023 = " %20.6f f5201
* f5202 = ng_over_el_KY_2023; expected 0.20432669091845604
scalar f5202 = f5200/f5201
display "ng_over_el_KY_2023 = " %20.6f f5202
* f5203 = ng_LA_2023; expected 479900000.0
quietly summarize value if role == "ng_LA_2023"
assert r(N) == 1
scalar f5203 = r(mean)
display "ng_LA_2023 = " %20.6f f5203
* f5204 = el_LA_2023; expected 3666400000.0
quietly summarize value if role == "el_LA_2023"
assert r(N) == 1
scalar f5204 = r(mean)
display "el_LA_2023 = " %20.6f f5204
* f5205 = ng_over_el_LA_2023; expected 0.13089133755182195
scalar f5205 = f5203/f5204
display "ng_over_el_LA_2023 = " %20.6f f5205
* f5206 = ng_MA_2023; expected 2354200000.0
quietly summarize value if role == "ng_MA_2023"
assert r(N) == 1
scalar f5206 = r(mean)
display "ng_MA_2023 = " %20.6f f5206
* f5207 = el_MA_2023; expected 5733900000.0
quietly summarize value if role == "el_MA_2023"
assert r(N) == 1
scalar f5207 = r(mean)
display "el_MA_2023 = " %20.6f f5207
* f5208 = ng_over_el_MA_2023; expected 0.4105756989134795
scalar f5208 = f5206/f5207
display "ng_over_el_MA_2023 = " %20.6f f5208
* f5209 = ng_MD_2023; expected 1242900000.0
quietly summarize value if role == "ng_MD_2023"
assert r(N) == 1
scalar f5209 = r(mean)
display "ng_MD_2023 = " %20.6f f5209
* f5210 = el_MD_2023; expected 4333200000.0
quietly summarize value if role == "el_MD_2023"
assert r(N) == 1
scalar f5210 = r(mean)
display "el_MD_2023 = " %20.6f f5210
* f5211 = ng_over_el_MD_2023; expected 0.28683190252007756
scalar f5211 = f5209/f5210
display "ng_over_el_MD_2023 = " %20.6f f5211
* f5212 = ng_ME_2023; expected 57000000.0
quietly summarize value if role == "ng_ME_2023"
assert r(N) == 1
scalar f5212 = r(mean)
display "ng_ME_2023 = " %20.6f f5212
* f5213 = el_ME_2023; expected 1348800000.0
quietly summarize value if role == "el_ME_2023"
assert r(N) == 1
scalar f5213 = r(mean)
display "el_ME_2023 = " %20.6f f5213
* f5214 = ng_over_el_ME_2023; expected 0.04225978647686833
scalar f5214 = f5212/f5213
display "ng_over_el_ME_2023 = " %20.6f f5214
* f5215 = ng_MI_2023; expected 3270800000.0
quietly summarize value if role == "ng_MI_2023"
assert r(N) == 1
scalar f5215 = r(mean)
display "ng_MI_2023 = " %20.6f f5215
* f5216 = el_MI_2023; expected 6130300000.0
quietly summarize value if role == "el_MI_2023"
assert r(N) == 1
scalar f5216 = r(mean)
display "el_MI_2023 = " %20.6f f5216
* f5217 = ng_over_el_MI_2023; expected 0.5335464822276235
scalar f5217 = f5215/f5216
display "ng_over_el_MI_2023 = " %20.6f f5217
* f5218 = ng_MN_2023; expected 1559400000.0
quietly summarize value if role == "ng_MN_2023"
assert r(N) == 1
scalar f5218 = r(mean)
display "ng_MN_2023 = " %20.6f f5218
* f5219 = el_MN_2023; expected 3391900000.0
quietly summarize value if role == "el_MN_2023"
assert r(N) == 1
scalar f5219 = r(mean)
display "el_MN_2023 = " %20.6f f5219
* f5220 = ng_over_el_MN_2023; expected 0.45974232730917775
scalar f5220 = f5218/f5219
display "ng_over_el_MN_2023 = " %20.6f f5220
* f5221 = ng_MO_2023; expected 1579300000.0
quietly summarize value if role == "ng_MO_2023"
assert r(N) == 1
scalar f5221 = r(mean)
display "ng_MO_2023 = " %20.6f f5221
* f5222 = el_MO_2023; expected 4397800000.0
quietly summarize value if role == "el_MO_2023"
assert r(N) == 1
scalar f5222 = r(mean)
display "el_MO_2023 = " %20.6f f5222
* f5223 = ng_over_el_MO_2023; expected 0.3591113738687526
scalar f5223 = f5221/f5222
display "ng_over_el_MO_2023 = " %20.6f f5223
* f5224 = ng_MS_2023; expected 305600000.0
quietly summarize value if role == "ng_MS_2023"
assert r(N) == 1
scalar f5224 = r(mean)
display "ng_MS_2023 = " %20.6f f5224
* f5225 = el_MS_2023; expected 2452700000.0
quietly summarize value if role == "el_MS_2023"
assert r(N) == 1
scalar f5225 = r(mean)
display "el_MS_2023 = " %20.6f f5225
* f5226 = ng_over_el_MS_2023; expected 0.12459738247645452
scalar f5226 = f5224/f5225
display "ng_over_el_MS_2023 = " %20.6f f5226
* f5227 = ng_MT_2023; expected 224800000.0
quietly summarize value if role == "ng_MT_2023"
assert r(N) == 1
scalar f5227 = r(mean)
display "ng_MT_2023 = " %20.6f f5227
* f5228 = el_MT_2023; expected 721700000.0
quietly summarize value if role == "el_MT_2023"
assert r(N) == 1
scalar f5228 = r(mean)
display "el_MT_2023 = " %20.6f f5228
* f5229 = ng_over_el_MT_2023; expected 0.3114867673548566
scalar f5229 = f5227/f5228
display "ng_over_el_MT_2023 = " %20.6f f5229
* f5230 = ng_NC_2023; expected 1097000000.0
quietly summarize value if role == "ng_NC_2023"
assert r(N) == 1
scalar f5230 = r(mean)
display "ng_NC_2023 = " %20.6f f5230
* f5231 = el_NC_2023; expected 7593100000.0
quietly summarize value if role == "el_NC_2023"
assert r(N) == 1
scalar f5231 = r(mean)
display "el_NC_2023 = " %20.6f f5231
* f5232 = ng_over_el_NC_2023; expected 0.14447327178622696
scalar f5232 = f5230/f5231
display "ng_over_el_NC_2023 = " %20.6f f5232
* f5233 = ng_ND_2023; expected 126400000.0
quietly summarize value if role == "ng_ND_2023"
assert r(N) == 1
scalar f5233 = r(mean)
display "ng_ND_2023 = " %20.6f f5233
* f5234 = el_ND_2023; expected 557900000.0
quietly summarize value if role == "el_ND_2023"
assert r(N) == 1
scalar f5234 = r(mean)
display "el_ND_2023 = " %20.6f f5234
* f5235 = ng_over_el_ND_2023; expected 0.2265639003405628
scalar f5235 = f5233/f5234
display "ng_over_el_ND_2023 = " %20.6f f5235
* f5236 = ng_NE_2023; expected 494400000.0
quietly summarize value if role == "ng_NE_2023"
assert r(N) == 1
scalar f5236 = r(mean)
display "ng_NE_2023 = " %20.6f f5236
* f5237 = el_NE_2023; expected 1195200000.0
quietly summarize value if role == "el_NE_2023"
assert r(N) == 1
scalar f5237 = r(mean)
display "el_NE_2023 = " %20.6f f5237
* f5238 = ng_over_el_NE_2023; expected 0.41365461847389556
scalar f5238 = f5236/f5237
display "ng_over_el_NE_2023 = " %20.6f f5238
* f5239 = ng_NH_2023; expected 148100000.0
quietly summarize value if role == "ng_NH_2023"
assert r(N) == 1
scalar f5239 = r(mean)
display "ng_NH_2023 = " %20.6f f5239
* f5240 = el_NH_2023; expected 1310500000.0
quietly summarize value if role == "el_NH_2023"
assert r(N) == 1
scalar f5240 = r(mean)
display "el_NH_2023 = " %20.6f f5240
* f5241 = ng_over_el_NH_2023; expected 0.11301030141167494
scalar f5241 = f5239/f5240
display "ng_over_el_NH_2023 = " %20.6f f5241
* f5242 = ng_NJ_2023; expected 2851500000.0
quietly summarize value if role == "ng_NJ_2023"
assert r(N) == 1
scalar f5242 = r(mean)
display "ng_NJ_2023 = " %20.6f f5242
* f5243 = el_NJ_2023; expected 5030500000.0
quietly summarize value if role == "el_NJ_2023"
assert r(N) == 1
scalar f5243 = r(mean)
display "el_NJ_2023 = " %20.6f f5243
* f5244 = ng_over_el_NJ_2023; expected 0.5668422622005764
scalar f5244 = f5242/f5243
display "ng_over_el_NJ_2023 = " %20.6f f5244
* f5245 = ng_NM_2023; expected 428800000.0
quietly summarize value if role == "ng_NM_2023"
assert r(N) == 1
scalar f5245 = r(mean)
display "ng_NM_2023 = " %20.6f f5245
* f5246 = el_NM_2023; expected 1015800000.0
quietly summarize value if role == "el_NM_2023"
assert r(N) == 1
scalar f5246 = r(mean)
display "el_NM_2023 = " %20.6f f5246
* f5247 = ng_over_el_NM_2023; expected 0.42213034061823196
scalar f5247 = f5245/f5246
display "ng_over_el_NM_2023 = " %20.6f f5247
* f5248 = ng_NV_2023; expected 858800000.0
quietly summarize value if role == "ng_NV_2023"
assert r(N) == 1
scalar f5248 = r(mean)
display "ng_NV_2023 = " %20.6f f5248
* f5249 = el_NV_2023; expected 2251600000.0
quietly summarize value if role == "el_NV_2023"
assert r(N) == 1
scalar f5249 = r(mean)
display "el_NV_2023 = " %20.6f f5249
* f5250 = ng_over_el_NV_2023; expected 0.38141765855391724
scalar f5250 = f5248/f5249
display "ng_over_el_NV_2023 = " %20.6f f5250
* f5251 = ng_NY_2023; expected 7010600000.0
quietly summarize value if role == "ng_NY_2023"
assert r(N) == 1
scalar f5251 = r(mean)
display "ng_NY_2023 = " %20.6f f5251
* f5252 = el_NY_2023; expected 11147700000.0
quietly summarize value if role == "el_NY_2023"
assert r(N) == 1
scalar f5252 = r(mean)
display "el_NY_2023 = " %20.6f f5252
* f5253 = ng_over_el_NY_2023; expected 0.6288830879912448
scalar f5253 = f5251/f5252
display "ng_over_el_NY_2023 = " %20.6f f5253
* f5254 = ng_OH_2023; expected 3531400000.0
quietly summarize value if role == "ng_OH_2023"
assert r(N) == 1
scalar f5254 = r(mean)
display "ng_OH_2023 = " %20.6f f5254
* f5255 = el_OH_2023; expected 7646800000.0
quietly summarize value if role == "el_OH_2023"
assert r(N) == 1
scalar f5255 = r(mean)
display "el_OH_2023 = " %20.6f f5255
* f5256 = ng_over_el_OH_2023; expected 0.46181409216927344
scalar f5256 = f5254/f5255
display "ng_over_el_OH_2023 = " %20.6f f5256
* f5257 = ng_OK_2023; expected 889800000.0
quietly summarize value if role == "ng_OK_2023"
assert r(N) == 1
scalar f5257 = r(mean)
display "ng_OK_2023 = " %20.6f f5257
* f5258 = el_OK_2023; expected 2877100000.0
quietly summarize value if role == "el_OK_2023"
assert r(N) == 1
scalar f5258 = r(mean)
display "el_OK_2023 = " %20.6f f5258
* f5259 = ng_over_el_OK_2023; expected 0.30926975079072677
scalar f5259 = f5257/f5258
display "ng_over_el_OK_2023 = " %20.6f f5259
* f5260 = ng_OR_2023; expected 739000000.0
quietly summarize value if role == "ng_OR_2023"
assert r(N) == 1
scalar f5260 = r(mean)
display "ng_OR_2023 = " %20.6f f5260
* f5261 = el_OR_2023; expected 2603100000.0
quietly summarize value if role == "el_OR_2023"
assert r(N) == 1
scalar f5261 = r(mean)
display "el_OR_2023 = " %20.6f f5261
* f5262 = ng_over_el_OR_2023; expected 0.2838922822788214
scalar f5262 = f5260/f5261
display "ng_over_el_OR_2023 = " %20.6f f5262
* f5263 = ng_PA_2023; expected 3194500000.0
quietly summarize value if role == "ng_PA_2023"
assert r(N) == 1
scalar f5263 = r(mean)
display "ng_PA_2023 = " %20.6f f5263
* f5264 = el_PA_2023; expected 9472200000.0
quietly summarize value if role == "el_PA_2023"
assert r(N) == 1
scalar f5264 = r(mean)
display "el_PA_2023 = " %20.6f f5264
* f5265 = ng_over_el_PA_2023; expected 0.33725005806465236
scalar f5265 = f5263/f5264
display "ng_over_el_PA_2023 = " %20.6f f5265
* f5266 = ng_RI_2023; expected 353700000.0
quietly summarize value if role == "ng_RI_2023"
assert r(N) == 1
scalar f5266 = r(mean)
display "ng_RI_2023 = " %20.6f f5266
* f5267 = el_RI_2023; expected 809200000.0
quietly summarize value if role == "el_RI_2023"
assert r(N) == 1
scalar f5267 = r(mean)
display "el_RI_2023 = " %20.6f f5267
* f5268 = ng_over_el_RI_2023; expected 0.43709836875926844
scalar f5268 = f5266/f5267
display "ng_over_el_RI_2023 = " %20.6f f5268
* f5269 = ng_SC_2023; expected 533600000.0
quietly summarize value if role == "ng_SC_2023"
assert r(N) == 1
scalar f5269 = r(mean)
display "ng_SC_2023 = " %20.6f f5269
* f5270 = el_SC_2023; expected 4228100000.0
quietly summarize value if role == "el_SC_2023"
assert r(N) == 1
scalar f5270 = r(mean)
display "el_SC_2023 = " %20.6f f5270
* f5271 = ng_over_el_SC_2023; expected 0.12620325914713465
scalar f5271 = f5269/f5270
display "ng_over_el_SC_2023 = " %20.6f f5271
* f5272 = ng_SD_2023; expected 139900000.0
quietly summarize value if role == "ng_SD_2023"
assert r(N) == 1
scalar f5272 = r(mean)
display "ng_SD_2023 = " %20.6f f5272
* f5273 = el_SD_2023; expected 646500000.0
quietly summarize value if role == "el_SD_2023"
assert r(N) == 1
scalar f5273 = r(mean)
display "el_SD_2023 = " %20.6f f5273
* f5274 = ng_over_el_SD_2023; expected 0.21639597834493426
scalar f5274 = f5272/f5273
display "ng_over_el_SD_2023 = " %20.6f f5274
* f5275 = ng_TN_2023; expected 736300000.0
quietly summarize value if role == "ng_TN_2023"
assert r(N) == 1
scalar f5275 = r(mean)
display "ng_TN_2023 = " %20.6f f5275
* f5276 = el_TN_2023; expected 5041400000.0
quietly summarize value if role == "el_TN_2023"
assert r(N) == 1
scalar f5276 = r(mean)
display "el_TN_2023 = " %20.6f f5276
* f5277 = ng_over_el_TN_2023; expected 0.14605070020232475
scalar f5277 = f5275/f5276
display "ng_over_el_TN_2023 = " %20.6f f5277
* f5278 = ng_TX_2023; expected 3481700000.0
quietly summarize value if role == "ng_TX_2023"
assert r(N) == 1
scalar f5278 = r(mean)
display "ng_TX_2023 = " %20.6f f5278
* f5279 = el_TX_2023; expected 24388800000.0
quietly summarize value if role == "el_TX_2023"
assert r(N) == 1
scalar f5279 = r(mean)
display "el_TX_2023 = " %20.6f f5279
* f5280 = ng_over_el_TX_2023; expected 0.14275815128255592
scalar f5280 = f5278/f5279
display "ng_over_el_TX_2023 = " %20.6f f5280
* f5281 = ng_UT_2023; expected 1106700000.0
quietly summarize value if role == "ng_UT_2023"
assert r(N) == 1
scalar f5281 = r(mean)
display "ng_UT_2023 = " %20.6f f5281
* f5282 = el_UT_2023; expected 1268500000.0
quietly summarize value if role == "el_UT_2023"
assert r(N) == 1
scalar f5282 = r(mean)
display "el_UT_2023 = " %20.6f f5282
* f5283 = ng_over_el_UT_2023; expected 0.8724477729601892
scalar f5283 = f5281/f5282
display "ng_over_el_UT_2023 = " %20.6f f5283
* f5284 = ng_VA_2023; expected 1252900000.0
quietly summarize value if role == "ng_VA_2023"
assert r(N) == 1
scalar f5284 = r(mean)
display "ng_VA_2023 = " %20.6f f5284
* f5285 = el_VA_2023; expected 6145500000.0
quietly summarize value if role == "el_VA_2023"
assert r(N) == 1
scalar f5285 = r(mean)
display "el_VA_2023 = " %20.6f f5285
* f5286 = ng_over_el_VA_2023; expected 0.20387275242047026
scalar f5286 = f5284/f5285
display "ng_over_el_VA_2023 = " %20.6f f5286
* f5287 = ng_VT_2023; expected 62500000.0
quietly summarize value if role == "ng_VT_2023"
assert r(N) == 1
scalar f5287 = r(mean)
display "ng_VT_2023 = " %20.6f f5287
* f5288 = el_VT_2023; expected 453100000.0
quietly summarize value if role == "el_VT_2023"
assert r(N) == 1
scalar f5288 = r(mean)
display "el_VT_2023 = " %20.6f f5288
* f5289 = ng_over_el_VT_2023; expected 0.13793864489075258
scalar f5289 = f5287/f5288
display "ng_over_el_VT_2023 = " %20.6f f5289
* f5290 = ng_WA_2023; expected 1350200000.0
quietly summarize value if role == "ng_WA_2023"
assert r(N) == 1
scalar f5290 = r(mean)
display "ng_WA_2023 = " %20.6f f5290
* f5291 = el_WA_2023; expected 4276700000.0
quietly summarize value if role == "el_WA_2023"
assert r(N) == 1
scalar f5291 = r(mean)
display "el_WA_2023 = " %20.6f f5291
* f5292 = ng_over_el_WA_2023; expected 0.3157107115299179
scalar f5292 = f5290/f5291
display "ng_over_el_WA_2023 = " %20.6f f5292
* f5293 = ng_WI_2023; expected 1418600000.0
quietly summarize value if role == "ng_WI_2023"
assert r(N) == 1
scalar f5293 = r(mean)
display "ng_WI_2023 = " %20.6f f5293
* f5294 = el_WI_2023; expected 3749600000.0
quietly summarize value if role == "el_WI_2023"
assert r(N) == 1
scalar f5294 = r(mean)
display "el_WI_2023 = " %20.6f f5294
* f5295 = ng_over_el_WI_2023; expected 0.37833368892681885
scalar f5295 = f5293/f5294
display "ng_over_el_WI_2023 = " %20.6f f5295
* f5296 = ng_WV_2023; expected 338200000.0
quietly summarize value if role == "ng_WV_2023"
assert r(N) == 1
scalar f5296 = r(mean)
display "ng_WV_2023 = " %20.6f f5296
* f5297 = el_WV_2023; expected 1437900000.0
quietly summarize value if role == "el_WV_2023"
assert r(N) == 1
scalar f5297 = r(mean)
display "el_WV_2023 = " %20.6f f5297
* f5298 = ng_over_el_WV_2023; expected 0.2352041171152375
scalar f5298 = f5296/f5297
display "ng_over_el_WV_2023 = " %20.6f f5298
* f5299 = ng_WY_2023; expected 185300000.0
quietly summarize value if role == "ng_WY_2023"
assert r(N) == 1
scalar f5299 = r(mean)
display "ng_WY_2023 = " %20.6f f5299
* f5300 = el_WY_2023; expected 337900000.0
quietly summarize value if role == "el_WY_2023"
assert r(N) == 1
scalar f5300 = r(mean)
display "el_WY_2023 = " %20.6f f5300
* f5301 = ng_over_el_WY_2023; expected 0.5483870967741935
scalar f5301 = f5299/f5300
display "ng_over_el_WY_2023 = " %20.6f f5301
* f5302 = ng_US_2023; expected 69607100000.0
quietly summarize value if role == "ng_US_2023"
assert r(N) == 1
scalar f5302 = r(mean)
display "ng_US_2023 = " %20.6f f5302
* f5303 = el_US_2023; expected 231992700000.0
quietly summarize value if role == "el_US_2023"
assert r(N) == 1
scalar f5303 = r(mean)
display "el_US_2023 = " %20.6f f5303
* f5304 = ng_over_el_US_2023; expected 0.3000400443634649
scalar f5304 = f5302/f5303
display "ng_over_el_US_2023 = " %20.6f f5304
* f5305 = ng_AK_2024; expected 249900000.0
quietly summarize value if role == "ng_AK_2024"
assert r(N) == 1
scalar f5305 = r(mean)
display "ng_AK_2024 = " %20.6f f5305
* f5306 = el_AK_2024; expected 514000000.0
quietly summarize value if role == "el_AK_2024"
assert r(N) == 1
scalar f5306 = r(mean)
display "el_AK_2024 = " %20.6f f5306
* f5307 = ng_over_el_AK_2024; expected 0.48618677042801556
scalar f5307 = f5305/f5306
display "ng_over_el_AK_2024 = " %20.6f f5307
* f5308 = ng_AL_2024; expected 549500000.0
quietly summarize value if role == "ng_AL_2024"
assert r(N) == 1
scalar f5308 = r(mean)
display "ng_AL_2024 = " %20.6f f5308
* f5309 = el_AL_2024; expected 4993100000.0
quietly summarize value if role == "el_AL_2024"
assert r(N) == 1
scalar f5309 = r(mean)
display "el_AL_2024 = " %20.6f f5309
* f5310 = ng_over_el_AL_2024; expected 0.11005187158278425
scalar f5310 = f5308/f5309
display "ng_over_el_AL_2024 = " %20.6f f5310
* f5311 = ng_AR_2024; expected 443500000.0
quietly summarize value if role == "ng_AR_2024"
assert r(N) == 1
scalar f5311 = r(mean)
display "ng_AR_2024 = " %20.6f f5311
* f5312 = el_AR_2024; expected 2288700000.0
quietly summarize value if role == "el_AR_2024"
assert r(N) == 1
scalar f5312 = r(mean)
display "el_AR_2024 = " %20.6f f5312
* f5313 = ng_over_el_AR_2024; expected 0.1937781273211867
scalar f5313 = f5311/f5312
display "ng_over_el_AR_2024 = " %20.6f f5313
* f5314 = ng_AZ_2024; expected 845600000.0
quietly summarize value if role == "ng_AZ_2024"
assert r(N) == 1
scalar f5314 = r(mean)
display "ng_AZ_2024 = " %20.6f f5314
* f5315 = el_AZ_2024; expected 6027500000.0
quietly summarize value if role == "el_AZ_2024"
assert r(N) == 1
scalar f5315 = r(mean)
display "el_AZ_2024 = " %20.6f f5315
* f5316 = ng_over_el_AZ_2024; expected 0.1402903359601825
scalar f5316 = f5314/f5315
display "ng_over_el_AZ_2024 = " %20.6f f5316
* f5317 = ng_CA_2024; expected 8029300000.0
quietly summarize value if role == "ng_CA_2024"
assert r(N) == 1
scalar f5317 = r(mean)
display "ng_CA_2024 = " %20.6f f5317
* f5318 = el_CA_2024; expected 27443700000.0
quietly summarize value if role == "el_CA_2024"
assert r(N) == 1
scalar f5318 = r(mean)
display "el_CA_2024 = " %20.6f f5318
* f5319 = ng_over_el_CA_2024; expected 0.2925735232494161
scalar f5319 = f5317/f5318
display "ng_over_el_CA_2024 = " %20.6f f5319
* f5320 = ng_CO_2024; expected 1363000000.0
quietly summarize value if role == "ng_CO_2024"
assert r(N) == 1
scalar f5320 = r(mean)
display "ng_CO_2024 = " %20.6f f5320
* f5321 = el_CO_2024; expected 3086800000.0
quietly summarize value if role == "el_CO_2024"
assert r(N) == 1
scalar f5321 = r(mean)
display "el_CO_2024 = " %20.6f f5321
* f5322 = ng_over_el_CO_2024; expected 0.44155760010366724
scalar f5322 = f5320/f5321
display "ng_over_el_CO_2024 = " %20.6f f5322
* f5323 = ng_CT_2024; expected 801700000.0
quietly summarize value if role == "ng_CT_2024"
assert r(N) == 1
scalar f5323 = r(mean)
display "ng_CT_2024 = " %20.6f f5323
* f5324 = el_CT_2024; expected 3720200000.0
quietly summarize value if role == "el_CT_2024"
assert r(N) == 1
scalar f5324 = r(mean)
display "el_CT_2024 = " %20.6f f5324
* f5325 = ng_over_el_CT_2024; expected 0.21549916671146713
scalar f5325 = f5323/f5324
display "ng_over_el_CT_2024 = " %20.6f f5325
* f5326 = ng_DC_2024; expected 169500000.0
quietly summarize value if role == "ng_DC_2024"
assert r(N) == 1
scalar f5326 = r(mean)
display "ng_DC_2024 = " %20.6f f5326
* f5327 = el_DC_2024; expected 433100000.0
quietly summarize value if role == "el_DC_2024"
assert r(N) == 1
scalar f5327 = r(mean)
display "el_DC_2024 = " %20.6f f5327
* f5328 = ng_over_el_DC_2024; expected 0.3913645809281921
scalar f5328 = f5326/f5327
display "ng_over_el_DC_2024 = " %20.6f f5328
* f5329 = ng_DE_2024; expected 163400000.0
quietly summarize value if role == "ng_DE_2024"
assert r(N) == 1
scalar f5329 = r(mean)
display "ng_DE_2024 = " %20.6f f5329
* f5330 = el_DE_2024; expected 857300000.0
quietly summarize value if role == "el_DE_2024"
assert r(N) == 1
scalar f5330 = r(mean)
display "el_DE_2024 = " %20.6f f5330
* f5331 = ng_over_el_DE_2024; expected 0.19059839029511255
scalar f5331 = f5329/f5330
display "ng_over_el_DE_2024 = " %20.6f f5331
* f5332 = ng_FL_2024; expected 515500000.0
quietly summarize value if role == "ng_FL_2024"
assert r(N) == 1
scalar f5332 = r(mean)
display "ng_FL_2024 = " %20.6f f5332
* f5333 = el_FL_2024; expected 19561200000.0
quietly summarize value if role == "el_FL_2024"
assert r(N) == 1
scalar f5333 = r(mean)
display "el_FL_2024 = " %20.6f f5333
* f5334 = ng_over_el_FL_2024; expected 0.02635318896591211
scalar f5334 = f5332/f5333
display "ng_over_el_FL_2024 = " %20.6f f5334
* f5335 = ng_GA_2024; expected 2392000000.0
quietly summarize value if role == "ng_GA_2024"
assert r(N) == 1
scalar f5335 = r(mean)
display "ng_GA_2024 = " %20.6f f5335
* f5336 = el_GA_2024; expected 8740000000.0
quietly summarize value if role == "el_GA_2024"
assert r(N) == 1
scalar f5336 = r(mean)
display "el_GA_2024 = " %20.6f f5336
* f5337 = ng_over_el_GA_2024; expected 0.2736842105263158
scalar f5337 = f5335/f5336
display "ng_over_el_GA_2024 = " %20.6f f5337
* f5338 = ng_HI_2024; expected 30100000.0
quietly summarize value if role == "ng_HI_2024"
assert r(N) == 1
scalar f5338 = r(mean)
display "ng_HI_2024 = " %20.6f f5338
* f5339 = el_HI_2024; expected 1136600000.0
quietly summarize value if role == "el_HI_2024"
assert r(N) == 1
scalar f5339 = r(mean)
display "el_HI_2024 = " %20.6f f5339
* f5340 = ng_over_el_HI_2024; expected 0.026482491641738517
scalar f5340 = f5338/f5339
display "ng_over_el_HI_2024 = " %20.6f f5340
* f5341 = ng_IA_2024; expected 576200000.0
quietly summarize value if role == "ng_IA_2024"
assert r(N) == 1
scalar f5341 = r(mean)
display "ng_IA_2024 = " %20.6f f5341
* f5342 = el_IA_2024; expected 1939200000.0
quietly summarize value if role == "el_IA_2024"
assert r(N) == 1
scalar f5342 = r(mean)
display "el_IA_2024 = " %20.6f f5342
* f5343 = ng_over_el_IA_2024; expected 0.29713283828382836
scalar f5343 = f5341/f5342
display "ng_over_el_IA_2024 = " %20.6f f5343
* f5344 = ng_ID_2024; expected 282200000.0
quietly summarize value if role == "ng_ID_2024"
assert r(N) == 1
scalar f5344 = r(mean)
display "ng_ID_2024 = " %20.6f f5344
* f5345 = el_ID_2024; expected 1132700000.0
quietly summarize value if role == "el_ID_2024"
assert r(N) == 1
scalar f5345 = r(mean)
display "el_ID_2024 = " %20.6f f5345
* f5346 = ng_over_el_ID_2024; expected 0.24913922486095172
scalar f5346 = f5344/f5345
display "ng_over_el_ID_2024 = " %20.6f f5346
* f5347 = ng_IL_2024; expected 3827000000.0
quietly summarize value if role == "ng_IL_2024"
assert r(N) == 1
scalar f5347 = r(mean)
display "ng_IL_2024 = " %20.6f f5347
* f5348 = el_IL_2024; expected 7117500000.0
quietly summarize value if role == "el_IL_2024"
assert r(N) == 1
scalar f5348 = r(mean)
display "el_IL_2024 = " %20.6f f5348
* f5349 = ng_over_el_IL_2024; expected 0.5376887952230418
scalar f5349 = f5347/f5348
display "ng_over_el_IL_2024 = " %20.6f f5349
* f5350 = ng_IN_2024; expected 1266600000.0
quietly summarize value if role == "ng_IN_2024"
assert r(N) == 1
scalar f5350 = r(mean)
display "ng_IN_2024 = " %20.6f f5350
* f5351 = el_IN_2024; expected 4879900000.0
quietly summarize value if role == "el_IN_2024"
assert r(N) == 1
scalar f5351 = r(mean)
display "el_IN_2024 = " %20.6f f5351
* f5352 = ng_over_el_IN_2024; expected 0.25955449906760386
scalar f5352 = f5350/f5351
display "ng_over_el_IN_2024 = " %20.6f f5352
* f5353 = ng_KS_2024; expected 706200000.0
quietly summarize value if role == "ng_KS_2024"
assert r(N) == 1
scalar f5353 = r(mean)
display "ng_KS_2024 = " %20.6f f5353
* f5354 = el_KS_2024; expected 1958300000.0
quietly summarize value if role == "el_KS_2024"
assert r(N) == 1
scalar f5354 = r(mean)
display "el_KS_2024 = " %20.6f f5354
* f5355 = ng_over_el_KS_2024; expected 0.36061890415156
scalar f5355 = f5353/f5354
display "ng_over_el_KS_2024 = " %20.6f f5355
* f5356 = ng_KY_2024; expected 568400000.0
quietly summarize value if role == "ng_KY_2024"
assert r(N) == 1
scalar f5356 = r(mean)
display "ng_KY_2024 = " %20.6f f5356
* f5357 = el_KY_2024; expected 3335300000.0
quietly summarize value if role == "el_KY_2024"
assert r(N) == 1
scalar f5357 = r(mean)
display "el_KY_2024 = " %20.6f f5357
* f5358 = ng_over_el_KY_2024; expected 0.1704194525230114
scalar f5358 = f5356/f5357
display "ng_over_el_KY_2024 = " %20.6f f5358
* f5359 = ng_LA_2024; expected 519400000.0
quietly summarize value if role == "ng_LA_2024"
assert r(N) == 1
scalar f5359 = r(mean)
display "ng_LA_2024 = " %20.6f f5359
* f5360 = el_LA_2024; expected 3633000000.0
quietly summarize value if role == "el_LA_2024"
assert r(N) == 1
scalar f5360 = r(mean)
display "el_LA_2024 = " %20.6f f5360
* f5361 = ng_over_el_LA_2024; expected 0.14296724470134875
scalar f5361 = f5359/f5360
display "ng_over_el_LA_2024 = " %20.6f f5361
* f5362 = ng_MA_2024; expected 2457500000.0
quietly summarize value if role == "ng_MA_2024"
assert r(N) == 1
scalar f5362 = r(mean)
display "ng_MA_2024 = " %20.6f f5362
* f5363 = el_MA_2024; expected 5867800000.0
quietly summarize value if role == "el_MA_2024"
assert r(N) == 1
scalar f5363 = r(mean)
display "el_MA_2024 = " %20.6f f5363
* f5364 = ng_over_el_MA_2024; expected 0.41881113875728554
scalar f5364 = f5362/f5363
display "ng_over_el_MA_2024 = " %20.6f f5364
* f5365 = ng_MD_2024; expected 1185800000.0
quietly summarize value if role == "ng_MD_2024"
assert r(N) == 1
scalar f5365 = r(mean)
display "ng_MD_2024 = " %20.6f f5365
* f5366 = el_MD_2024; expected 4880100000.0
quietly summarize value if role == "el_MD_2024"
assert r(N) == 1
scalar f5366 = r(mean)
display "el_MD_2024 = " %20.6f f5366
* f5367 = ng_over_el_MD_2024; expected 0.24298682404049096
scalar f5367 = f5365/f5366
display "ng_over_el_MD_2024 = " %20.6f f5367
* f5368 = ng_ME_2024; expected 56100000.0
quietly summarize value if role == "ng_ME_2024"
assert r(N) == 1
scalar f5368 = r(mean)
display "ng_ME_2024 = " %20.6f f5368
* f5369 = el_ME_2024; expected 1190400000.0
quietly summarize value if role == "el_ME_2024"
assert r(N) == 1
scalar f5369 = r(mean)
display "el_ME_2024 = " %20.6f f5369
* f5370 = ng_over_el_ME_2024; expected 0.04712701612903226
scalar f5370 = f5368/f5369
display "ng_over_el_ME_2024 = " %20.6f f5370
* f5371 = ng_MI_2024; expected 2945400000.0
quietly summarize value if role == "ng_MI_2024"
assert r(N) == 1
scalar f5371 = r(mean)
display "ng_MI_2024 = " %20.6f f5371
* f5372 = el_MI_2024; expected 6466100000.0
quietly summarize value if role == "el_MI_2024"
assert r(N) == 1
scalar f5372 = r(mean)
display "el_MI_2024 = " %20.6f f5372
* f5373 = ng_over_el_MI_2024; expected 0.4555141429919117
scalar f5373 = f5371/f5372
display "ng_over_el_MI_2024 = " %20.6f f5373
* f5374 = ng_MN_2024; expected 1266800000.0
quietly summarize value if role == "ng_MN_2024"
assert r(N) == 1
scalar f5374 = r(mean)
display "ng_MN_2024 = " %20.6f f5374
* f5375 = el_MN_2024; expected 3409000000.0
quietly summarize value if role == "el_MN_2024"
assert r(N) == 1
scalar f5375 = r(mean)
display "el_MN_2024 = " %20.6f f5375
* f5376 = ng_over_el_MN_2024; expected 0.3716045761220299
scalar f5376 = f5374/f5375
display "ng_over_el_MN_2024 = " %20.6f f5376
* f5377 = ng_MO_2024; expected 1439000000.0
quietly summarize value if role == "ng_MO_2024"
assert r(N) == 1
scalar f5377 = r(mean)
display "ng_MO_2024 = " %20.6f f5377
* f5378 = el_MO_2024; expected 4548200000.0
quietly summarize value if role == "el_MO_2024"
assert r(N) == 1
scalar f5378 = r(mean)
display "el_MO_2024 = " %20.6f f5378
* f5379 = ng_over_el_MO_2024; expected 0.31638890110373336
scalar f5379 = f5377/f5378
display "ng_over_el_MO_2024 = " %20.6f f5379
* f5380 = ng_MS_2024; expected 297800000.0
quietly summarize value if role == "ng_MS_2024"
assert r(N) == 1
scalar f5380 = r(mean)
display "ng_MS_2024 = " %20.6f f5380
* f5381 = el_MS_2024; expected 2490400000.0
quietly summarize value if role == "el_MS_2024"
assert r(N) == 1
scalar f5381 = r(mean)
display "el_MS_2024 = " %20.6f f5381
* f5382 = ng_over_el_MS_2024; expected 0.11957918406681657
scalar f5382 = f5380/f5381
display "ng_over_el_MS_2024 = " %20.6f f5382
* f5383 = ng_MT_2024; expected 172900000.0
quietly summarize value if role == "ng_MT_2024"
assert r(N) == 1
scalar f5383 = r(mean)
display "ng_MT_2024 = " %20.6f f5383
* f5384 = el_MT_2024; expected 721800000.0
quietly summarize value if role == "el_MT_2024"
assert r(N) == 1
scalar f5384 = r(mean)
display "el_MT_2024 = " %20.6f f5384
* f5385 = ng_over_el_MT_2024; expected 0.2395400387919091
scalar f5385 = f5383/f5384
display "ng_over_el_MT_2024 = " %20.6f f5385
* f5386 = ng_NC_2024; expected 1129300000.0
quietly summarize value if role == "ng_NC_2024"
assert r(N) == 1
scalar f5386 = r(mean)
display "ng_NC_2024 = " %20.6f f5386
* f5387 = el_NC_2024; expected 8726600000.0
quietly summarize value if role == "el_NC_2024"
assert r(N) == 1
scalar f5387 = r(mean)
display "el_NC_2024 = " %20.6f f5387
* f5388 = ng_over_el_NC_2024; expected 0.12940893360529873
scalar f5388 = f5386/f5387
display "ng_over_el_NC_2024 = " %20.6f f5388
* f5389 = ng_ND_2024; expected 104500000.0
quietly summarize value if role == "ng_ND_2024"
assert r(N) == 1
scalar f5389 = r(mean)
display "ng_ND_2024 = " %20.6f f5389
* f5390 = el_ND_2024; expected 565100000.0
quietly summarize value if role == "el_ND_2024"
assert r(N) == 1
scalar f5390 = r(mean)
display "el_ND_2024 = " %20.6f f5390
* f5391 = ng_over_el_ND_2024; expected 0.1849230224738984
scalar f5391 = f5389/f5390
display "ng_over_el_ND_2024 = " %20.6f f5391
* f5392 = ng_NE_2024; expected 355700000.0
quietly summarize value if role == "ng_NE_2024"
assert r(N) == 1
scalar f5392 = r(mean)
display "ng_NE_2024 = " %20.6f f5392
* f5393 = el_NE_2024; expected 1198200000.0
quietly summarize value if role == "el_NE_2024"
assert r(N) == 1
scalar f5393 = r(mean)
display "el_NE_2024 = " %20.6f f5393
* f5394 = ng_over_el_NE_2024; expected 0.29686195960607575
scalar f5394 = f5392/f5393
display "ng_over_el_NE_2024 = " %20.6f f5394
* f5395 = ng_NH_2024; expected 129500000.0
quietly summarize value if role == "ng_NH_2024"
assert r(N) == 1
scalar f5395 = r(mean)
display "ng_NH_2024 = " %20.6f f5395
* f5396 = el_NH_2024; expected 1134500000.0
quietly summarize value if role == "el_NH_2024"
assert r(N) == 1
scalar f5396 = r(mean)
display "el_NH_2024 = " %20.6f f5396
* f5397 = ng_over_el_NH_2024; expected 0.11414720141031291
scalar f5397 = f5395/f5396
display "ng_over_el_NH_2024 = " %20.6f f5397
* f5398 = ng_NJ_2024; expected 2904600000.0
quietly summarize value if role == "ng_NJ_2024"
assert r(N) == 1
scalar f5398 = r(mean)
display "ng_NJ_2024 = " %20.6f f5398
* f5399 = el_NJ_2024; expected 5743700000.0
quietly summarize value if role == "el_NJ_2024"
assert r(N) == 1
scalar f5399 = r(mean)
display "el_NJ_2024 = " %20.6f f5399
* f5400 = ng_over_el_NJ_2024; expected 0.5057018994724655
scalar f5400 = f5398/f5399
display "ng_over_el_NJ_2024 = " %20.6f f5400
* f5401 = ng_NM_2024; expected 324100000.0
quietly summarize value if role == "ng_NM_2024"
assert r(N) == 1
scalar f5401 = r(mean)
display "ng_NM_2024 = " %20.6f f5401
* f5402 = el_NM_2024; expected 1043300000.0
quietly summarize value if role == "el_NM_2024"
assert r(N) == 1
scalar f5402 = r(mean)
display "el_NM_2024 = " %20.6f f5402
* f5403 = ng_over_el_NM_2024; expected 0.3106489025208473
scalar f5403 = f5401/f5402
display "ng_over_el_NM_2024 = " %20.6f f5403
* f5404 = ng_NV_2024; expected 823600000.0
quietly summarize value if role == "ng_NV_2024"
assert r(N) == 1
scalar f5404 = r(mean)
display "ng_NV_2024 = " %20.6f f5404
* f5405 = el_NV_2024; expected 2194100000.0
quietly summarize value if role == "el_NV_2024"
assert r(N) == 1
scalar f5405 = r(mean)
display "el_NV_2024 = " %20.6f f5405
* f5406 = ng_over_el_NV_2024; expected 0.37537031128936693
scalar f5406 = f5404/f5405
display "ng_over_el_NV_2024 = " %20.6f f5406
* f5407 = ng_NY_2024; expected 6639400000.0
quietly summarize value if role == "ng_NY_2024"
assert r(N) == 1
scalar f5407 = r(mean)
display "ng_NY_2024 = " %20.6f f5407
* f5408 = el_NY_2024; expected 12424300000.0
quietly summarize value if role == "el_NY_2024"
assert r(N) == 1
scalar f5408 = r(mean)
display "el_NY_2024 = " %20.6f f5408
* f5409 = ng_over_el_NY_2024; expected 0.534388255273939
scalar f5409 = f5407/f5408
display "ng_over_el_NY_2024 = " %20.6f f5409
* f5410 = ng_OH_2024; expected 3404600000.0
quietly summarize value if role == "ng_OH_2024"
assert r(N) == 1
scalar f5410 = r(mean)
display "ng_OH_2024 = " %20.6f f5410
* f5411 = el_OH_2024; expected 8340100000.0
quietly summarize value if role == "el_OH_2024"
assert r(N) == 1
scalar f5411 = r(mean)
display "el_OH_2024 = " %20.6f f5411
* f5412 = ng_over_el_OH_2024; expected 0.40822052493375377
scalar f5412 = f5410/f5411
display "ng_over_el_OH_2024 = " %20.6f f5412
* f5413 = ng_OK_2024; expected 748100000.0
quietly summarize value if role == "ng_OK_2024"
assert r(N) == 1
scalar f5413 = r(mean)
display "ng_OK_2024 = " %20.6f f5413
* f5414 = el_OK_2024; expected 2977100000.0
quietly summarize value if role == "el_OK_2024"
assert r(N) == 1
scalar f5414 = r(mean)
display "el_OK_2024 = " %20.6f f5414
* f5415 = ng_over_el_OK_2024; expected 0.2512848073628699
scalar f5415 = f5413/f5414
display "ng_over_el_OK_2024 = " %20.6f f5415
* f5416 = ng_OR_2024; expected 705500000.0
quietly summarize value if role == "ng_OR_2024"
assert r(N) == 1
scalar f5416 = r(mean)
display "ng_OR_2024 = " %20.6f f5416
* f5417 = el_OR_2024; expected 2905600000.0
quietly summarize value if role == "el_OR_2024"
assert r(N) == 1
scalar f5417 = r(mean)
display "el_OR_2024 = " %20.6f f5417
* f5418 = ng_over_el_OR_2024; expected 0.24280699339207049
scalar f5418 = f5416/f5417
display "ng_over_el_OR_2024 = " %20.6f f5418
* f5419 = ng_PA_2024; expected 2882800000.0
quietly summarize value if role == "ng_PA_2024"
assert r(N) == 1
scalar f5419 = r(mean)
display "ng_PA_2024 = " %20.6f f5419
* f5420 = el_PA_2024; expected 9641600000.0
quietly summarize value if role == "el_PA_2024"
assert r(N) == 1
scalar f5420 = r(mean)
display "el_PA_2024 = " %20.6f f5420
* f5421 = ng_over_el_PA_2024; expected 0.2989960172585463
scalar f5421 = f5419/f5420
display "ng_over_el_PA_2024 = " %20.6f f5421
* f5422 = ng_RI_2024; expected 382300000.0
quietly summarize value if role == "ng_RI_2024"
assert r(N) == 1
scalar f5422 = r(mean)
display "ng_RI_2024 = " %20.6f f5422
* f5423 = el_RI_2024; expected 891400000.0
quietly summarize value if role == "el_RI_2024"
assert r(N) == 1
scalar f5423 = r(mean)
display "el_RI_2024 = " %20.6f f5423
* f5424 = ng_over_el_RI_2024; expected 0.428875925510433
scalar f5424 = f5422/f5423
display "ng_over_el_RI_2024 = " %20.6f f5424
* f5425 = ng_SC_2024; expected 564200000.0
quietly summarize value if role == "ng_SC_2024"
assert r(N) == 1
scalar f5425 = r(mean)
display "ng_SC_2024 = " %20.6f f5425
* f5426 = el_SC_2024; expected 4632100000.0
quietly summarize value if role == "el_SC_2024"
assert r(N) == 1
scalar f5426 = r(mean)
display "el_SC_2024 = " %20.6f f5426
* f5427 = ng_over_el_SC_2024; expected 0.12180220634269553
scalar f5427 = f5425/f5426
display "ng_over_el_SC_2024 = " %20.6f f5427
* f5428 = ng_SD_2024; expected 114400000.0
quietly summarize value if role == "ng_SD_2024"
assert r(N) == 1
scalar f5428 = r(mean)
display "ng_SD_2024 = " %20.6f f5428
* f5429 = el_SD_2024; expected 664900000.0
quietly summarize value if role == "el_SD_2024"
assert r(N) == 1
scalar f5429 = r(mean)
display "el_SD_2024 = " %20.6f f5429
* f5430 = ng_over_el_SD_2024; expected 0.17205594826289666
scalar f5430 = f5428/f5429
display "ng_over_el_SD_2024 = " %20.6f f5430
* f5431 = ng_TN_2024; expected 713500000.0
quietly summarize value if role == "ng_TN_2024"
assert r(N) == 1
scalar f5431 = r(mean)
display "ng_TN_2024 = " %20.6f f5431
* f5432 = el_TN_2024; expected 5445100000.0
quietly summarize value if role == "el_TN_2024"
assert r(N) == 1
scalar f5432 = r(mean)
display "el_TN_2024 = " %20.6f f5432
* f5433 = ng_over_el_TN_2024; expected 0.1310352426952673
scalar f5433 = f5431/f5432
display "ng_over_el_TN_2024 = " %20.6f f5433
* f5434 = ng_TX_2024; expected 3543600000.0
quietly summarize value if role == "ng_TX_2024"
assert r(N) == 1
scalar f5434 = r(mean)
display "ng_TX_2024 = " %20.6f f5434
* f5435 = el_TX_2024; expected 24652400000.0
quietly summarize value if role == "el_TX_2024"
assert r(N) == 1
scalar f5435 = r(mean)
display "el_TX_2024 = " %20.6f f5435
* f5436 = ng_over_el_TX_2024; expected 0.1437425970696565
scalar f5436 = f5434/f5435
display "ng_over_el_TX_2024 = " %20.6f f5436
* f5437 = ng_UT_2024; expected 974500000.0
quietly summarize value if role == "ng_UT_2024"
assert r(N) == 1
scalar f5437 = r(mean)
display "ng_UT_2024 = " %20.6f f5437
* f5438 = el_UT_2024; expected 1444500000.0
quietly summarize value if role == "el_UT_2024"
assert r(N) == 1
scalar f5438 = r(mean)
display "el_UT_2024 = " %20.6f f5438
* f5439 = ng_over_el_UT_2024; expected 0.6746278989269644
scalar f5439 = f5437/f5438
display "ng_over_el_UT_2024 = " %20.6f f5439
* f5440 = ng_VA_2024; expected 1158800000.0
quietly summarize value if role == "ng_VA_2024"
assert r(N) == 1
scalar f5440 = r(mean)
display "ng_VA_2024 = " %20.6f f5440
* f5441 = el_VA_2024; expected 6524000000.0
quietly summarize value if role == "el_VA_2024"
assert r(N) == 1
scalar f5441 = r(mean)
display "el_VA_2024 = " %20.6f f5441
* f5442 = ng_over_el_VA_2024; expected 0.17762109135499693
scalar f5442 = f5440/f5441
display "ng_over_el_VA_2024 = " %20.6f f5442
* f5443 = ng_VT_2024; expected 61400000.0
quietly summarize value if role == "ng_VT_2024"
assert r(N) == 1
scalar f5443 = r(mean)
display "ng_VT_2024 = " %20.6f f5443
* f5444 = el_VT_2024; expected 488500000.0
quietly summarize value if role == "el_VT_2024"
assert r(N) == 1
scalar f5444 = r(mean)
display "el_VT_2024 = " %20.6f f5444
* f5445 = ng_over_el_VT_2024; expected 0.1256908904810645
scalar f5445 = f5443/f5444
display "ng_over_el_VT_2024 = " %20.6f f5445
* f5446 = ng_WA_2024; expected 1075100000.0
quietly summarize value if role == "ng_WA_2024"
assert r(N) == 1
scalar f5446 = r(mean)
display "ng_WA_2024 = " %20.6f f5446
* f5447 = el_WA_2024; expected 4595900000.0
quietly summarize value if role == "el_WA_2024"
assert r(N) == 1
scalar f5447 = r(mean)
display "el_WA_2024 = " %20.6f f5447
* f5448 = ng_over_el_WA_2024; expected 0.23392589046759069
scalar f5448 = f5446/f5447
display "ng_over_el_WA_2024 = " %20.6f f5448
* f5449 = ng_WI_2024; expected 1248100000.0
quietly summarize value if role == "ng_WI_2024"
assert r(N) == 1
scalar f5449 = r(mean)
display "ng_WI_2024 = " %20.6f f5449
* f5450 = el_WI_2024; expected 3783400000.0
quietly summarize value if role == "el_WI_2024"
assert r(N) == 1
scalar f5450 = r(mean)
display "el_WI_2024 = " %20.6f f5450
* f5451 = ng_over_el_WI_2024; expected 0.32988846011524026
scalar f5451 = f5449/f5450
display "ng_over_el_WI_2024 = " %20.6f f5451
* f5452 = ng_WV_2024; expected 319800000.0
quietly summarize value if role == "ng_WV_2024"
assert r(N) == 1
scalar f5452 = r(mean)
display "ng_WV_2024 = " %20.6f f5452
* f5453 = el_WV_2024; expected 1609100000.0
quietly summarize value if role == "el_WV_2024"
assert r(N) == 1
scalar f5453 = r(mean)
display "el_WV_2024 = " %20.6f f5453
* f5454 = ng_over_el_WV_2024; expected 0.19874463986079174
scalar f5454 = f5452/f5453
display "ng_over_el_WV_2024 = " %20.6f f5454
* f5455 = ng_WY_2024; expected 150400000.0
quietly summarize value if role == "ng_WY_2024"
assert r(N) == 1
scalar f5455 = r(mean)
display "ng_WY_2024 = " %20.6f f5455
* f5456 = el_WY_2024; expected 370100000.0
quietly summarize value if role == "el_WY_2024"
assert r(N) == 1
scalar f5456 = r(mean)
display "el_WY_2024 = " %20.6f f5456
* f5457 = ng_over_el_WY_2024; expected 0.4063766549581194
scalar f5457 = f5455/f5456
display "ng_over_el_WY_2024 = " %20.6f f5457
* f5458 = ng_US_2024; expected 63578300000.0
quietly summarize value if role == "ng_US_2024"
assert r(N) == 1
scalar f5458 = r(mean)
display "ng_US_2024 = " %20.6f f5458
* f5459 = el_US_2024; expected 244367400000.0
quietly summarize value if role == "el_US_2024"
assert r(N) == 1
scalar f5459 = r(mean)
display "el_US_2024 = " %20.6f f5459
* f5460 = ng_over_el_US_2024; expected 0.2601750478991879
scalar f5460 = f5458/f5459
display "ng_over_el_US_2024 = " %20.6f f5460
