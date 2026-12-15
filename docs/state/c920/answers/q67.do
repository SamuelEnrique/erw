* Reprint the figures of question q67 of chain 920 from q67.csv (Stata; not run here).
* Did the number of homes buying electricity grow this year, and where fastest?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q67.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_c26; expected 306282.0
quietly summarize value if role == "AK_c26"
assert r(N) == 1
scalar f1 = r(mean)
display "AK_c26 = " %20.6f f1
* f2 = AK_c25; expected 303064.0
quietly summarize value if role == "AK_c25"
assert r(N) == 1
scalar f2 = r(mean)
display "AK_c25 = " %20.6f f2
* f3 = AK_growth_pct; expected 1.0618219254018957
scalar f3 = (f1/f2-1)*100
display "AK_growth_pct = " %20.6f f3
* f4 = AK_added; expected 3218.0
scalar f4 = f1-f2
display "AK_added = " %20.6f f4
* f5 = AL_c26; expected 2449833.0
quietly summarize value if role == "AL_c26"
assert r(N) == 1
scalar f5 = r(mean)
display "AL_c26 = " %20.6f f5
* f6 = AL_c25; expected 2435478.0
quietly summarize value if role == "AL_c25"
assert r(N) == 1
scalar f6 = r(mean)
display "AL_c25 = " %20.6f f6
* f7 = AL_growth_pct; expected 0.5894120168607575
scalar f7 = (f5/f6-1)*100
display "AL_growth_pct = " %20.6f f7
* f8 = AL_added; expected 14355.0
scalar f8 = f5-f6
display "AL_added = " %20.6f f8
* f9 = AR_c26; expected 1506573.0
quietly summarize value if role == "AR_c26"
assert r(N) == 1
scalar f9 = r(mean)
display "AR_c26 = " %20.6f f9
* f10 = AR_c25; expected 1498300.0
quietly summarize value if role == "AR_c25"
assert r(N) == 1
scalar f10 = r(mean)
display "AR_c25 = " %20.6f f10
* f11 = AR_growth_pct; expected 0.552159113662154
scalar f11 = (f9/f10-1)*100
display "AR_growth_pct = " %20.6f f11
* f12 = AR_added; expected 8273.0
scalar f12 = f9-f10
display "AR_added = " %20.6f f12
* f13 = AZ_c26; expected 3216256.0
quietly summarize value if role == "AZ_c26"
assert r(N) == 1
scalar f13 = r(mean)
display "AZ_c26 = " %20.6f f13
* f14 = AZ_c25; expected 3229462.0
quietly summarize value if role == "AZ_c25"
assert r(N) == 1
scalar f14 = r(mean)
display "AZ_c25 = " %20.6f f14
* f15 = AZ_growth_pct; expected -0.4089226007303992
scalar f15 = (f13/f14-1)*100
display "AZ_growth_pct = " %20.6f f15
* f16 = AZ_added; expected -13206.0
scalar f16 = f13-f14
display "AZ_added = " %20.6f f16
* f17 = CA_c26; expected 14339251.0
quietly summarize value if role == "CA_c26"
assert r(N) == 1
scalar f17 = r(mean)
display "CA_c26 = " %20.6f f17
* f18 = CA_c25; expected 14533649.0
quietly summarize value if role == "CA_c25"
assert r(N) == 1
scalar f18 = r(mean)
display "CA_c25 = " %20.6f f18
* f19 = CA_growth_pct; expected -1.3375718651248536
scalar f19 = (f17/f18-1)*100
display "CA_growth_pct = " %20.6f f19
* f20 = CA_added; expected -194398.0
scalar f20 = f17-f18
display "CA_added = " %20.6f f20
* f21 = CT_c26; expected 1595746.0
quietly summarize value if role == "CT_c26"
assert r(N) == 1
scalar f21 = r(mean)
display "CT_c26 = " %20.6f f21
* f22 = CT_c25; expected 1597711.0
quietly summarize value if role == "CT_c25"
assert r(N) == 1
scalar f22 = r(mean)
display "CT_c25 = " %20.6f f22
* f23 = CT_growth_pct; expected -0.12298845035177974
scalar f23 = (f21/f22-1)*100
display "CT_growth_pct = " %20.6f f23
* f24 = CT_added; expected -1965.0
scalar f24 = f21-f22
display "CT_added = " %20.6f f24
* f25 = DC_c26; expected 327166.0
quietly summarize value if role == "DC_c26"
assert r(N) == 1
scalar f25 = r(mean)
display "DC_c26 = " %20.6f f25
* f26 = DC_c25; expected 325077.0
quietly summarize value if role == "DC_c25"
assert r(N) == 1
scalar f26 = r(mean)
display "DC_c25 = " %20.6f f26
* f27 = DC_growth_pct; expected 0.6426169799770509
scalar f27 = (f25/f26-1)*100
display "DC_growth_pct = " %20.6f f27
* f28 = DC_added; expected 2089.0
scalar f28 = f25-f26
display "DC_added = " %20.6f f28
* f29 = DE_c26; expected 484634.0
quietly summarize value if role == "DE_c26"
assert r(N) == 1
scalar f29 = r(mean)
display "DE_c26 = " %20.6f f29
* f30 = DE_c25; expected 483371.0
quietly summarize value if role == "DE_c25"
assert r(N) == 1
scalar f30 = r(mean)
display "DE_c25 = " %20.6f f30
* f31 = DE_growth_pct; expected 0.2612899822289627
scalar f31 = (f29/f30-1)*100
display "DE_growth_pct = " %20.6f f31
* f32 = DE_added; expected 1263.0
scalar f32 = f29-f30
display "DE_added = " %20.6f f32
* f33 = FL_c26; expected 10801109.0
quietly summarize value if role == "FL_c26"
assert r(N) == 1
scalar f33 = r(mean)
display "FL_c26 = " %20.6f f33
* f34 = FL_c25; expected 10816568.0
quietly summarize value if role == "FL_c25"
assert r(N) == 1
scalar f34 = r(mean)
display "FL_c25 = " %20.6f f34
* f35 = FL_growth_pct; expected -0.1429196395751453
scalar f35 = (f33/f34-1)*100
display "FL_growth_pct = " %20.6f f35
* f36 = FL_added; expected -15459.0
scalar f36 = f33-f34
display "FL_added = " %20.6f f36
* f37 = GA_c26; expected 4921011.0
quietly summarize value if role == "GA_c26"
assert r(N) == 1
scalar f37 = r(mean)
display "GA_c26 = " %20.6f f37
* f38 = GA_c25; expected 4893549.0
quietly summarize value if role == "GA_c25"
assert r(N) == 1
scalar f38 = r(mean)
display "GA_c25 = " %20.6f f38
* f39 = GA_growth_pct; expected 0.5611878005104209
scalar f39 = (f37/f38-1)*100
display "GA_growth_pct = " %20.6f f39
* f40 = GA_added; expected 27462.0
scalar f40 = f37-f38
display "GA_added = " %20.6f f40
* f41 = HI_c26; expected 451110.0
quietly summarize value if role == "HI_c26"
assert r(N) == 1
scalar f41 = r(mean)
display "HI_c26 = " %20.6f f41
* f42 = HI_c25; expected 450380.0
quietly summarize value if role == "HI_c25"
assert r(N) == 1
scalar f42 = r(mean)
display "HI_c25 = " %20.6f f42
* f43 = HI_growth_pct; expected 0.16208535014876624
scalar f43 = (f41/f42-1)*100
display "HI_growth_pct = " %20.6f f43
* f44 = HI_added; expected 730.0
scalar f44 = f41-f42
display "HI_added = " %20.6f f44
* f45 = IA_c26; expected 1487336.0
quietly summarize value if role == "IA_c26"
assert r(N) == 1
scalar f45 = r(mean)
display "IA_c26 = " %20.6f f45
* f46 = IA_c25; expected 1464470.0
quietly summarize value if role == "IA_c25"
assert r(N) == 1
scalar f46 = r(mean)
display "IA_c25 = " %20.6f f46
* f47 = IA_growth_pct; expected 1.5613839819183628
scalar f47 = (f45/f46-1)*100
display "IA_growth_pct = " %20.6f f47
* f48 = IA_added; expected 22866.0
scalar f48 = f45-f46
display "IA_added = " %20.6f f48
* f49 = ID_c26; expected 911631.0
quietly summarize value if role == "ID_c26"
assert r(N) == 1
scalar f49 = r(mean)
display "ID_c26 = " %20.6f f49
* f50 = ID_c25; expected 891917.0
quietly summarize value if role == "ID_c25"
assert r(N) == 1
scalar f50 = r(mean)
display "ID_c25 = " %20.6f f50
* f51 = ID_growth_pct; expected 2.2102953525944713
scalar f51 = (f49/f50-1)*100
display "ID_growth_pct = " %20.6f f51
* f52 = ID_added; expected 19714.0
scalar f52 = f49-f50
display "ID_added = " %20.6f f52
* f53 = IL_c26; expected 5419615.0
quietly summarize value if role == "IL_c26"
assert r(N) == 1
scalar f53 = r(mean)
display "IL_c26 = " %20.6f f53
* f54 = IL_c25; expected 5454020.0
quietly summarize value if role == "IL_c25"
assert r(N) == 1
scalar f54 = r(mean)
display "IL_c25 = " %20.6f f54
* f55 = IL_growth_pct; expected -0.6308191022401877
scalar f55 = (f53/f54-1)*100
display "IL_growth_pct = " %20.6f f55
* f56 = IL_added; expected -34405.0
scalar f56 = f53-f54
display "IL_added = " %20.6f f56
* f57 = IN_c26; expected 3046696.0
quietly summarize value if role == "IN_c26"
assert r(N) == 1
scalar f57 = r(mean)
display "IN_c26 = " %20.6f f57
* f58 = IN_c25; expected 3088775.0
quietly summarize value if role == "IN_c25"
assert r(N) == 1
scalar f58 = r(mean)
display "IN_c25 = " %20.6f f58
* f59 = IN_growth_pct; expected -1.3623200135976288
scalar f59 = (f57/f58-1)*100
display "IN_growth_pct = " %20.6f f59
* f60 = IN_added; expected -42079.0
scalar f60 = f57-f58
display "IN_added = " %20.6f f60
* f61 = KS_c26; expected 1359510.0
quietly summarize value if role == "KS_c26"
assert r(N) == 1
scalar f61 = r(mean)
display "KS_c26 = " %20.6f f61
* f62 = KS_c25; expected 1332876.0
quietly summarize value if role == "KS_c25"
assert r(N) == 1
scalar f62 = r(mean)
display "KS_c25 = " %20.6f f62
* f63 = KS_growth_pct; expected 1.9982353947403997
scalar f63 = (f61/f62-1)*100
display "KS_growth_pct = " %20.6f f63
* f64 = KS_added; expected 26634.0
scalar f64 = f61-f62
display "KS_added = " %20.6f f64
* f65 = KY_c26; expected 2036045.0
quietly summarize value if role == "KY_c26"
assert r(N) == 1
scalar f65 = r(mean)
display "KY_c26 = " %20.6f f65
* f66 = KY_c25; expected 2093443.0
quietly summarize value if role == "KY_c25"
assert r(N) == 1
scalar f66 = r(mean)
display "KY_c25 = " %20.6f f66
* f67 = KY_growth_pct; expected -2.741799036324366
scalar f67 = (f65/f66-1)*100
display "KY_growth_pct = " %20.6f f67
* f68 = KY_added; expected -57398.0
scalar f68 = f65-f66
display "KY_added = " %20.6f f68
* f69 = LA_c26; expected 2176421.0
quietly summarize value if role == "LA_c26"
assert r(N) == 1
scalar f69 = r(mean)
display "LA_c26 = " %20.6f f69
* f70 = LA_c25; expected 2164466.0
quietly summarize value if role == "LA_c25"
assert r(N) == 1
scalar f70 = r(mean)
display "LA_c25 = " %20.6f f70
* f71 = LA_growth_pct; expected 0.552330228333453
scalar f71 = (f69/f70-1)*100
display "LA_growth_pct = " %20.6f f71
* f72 = LA_added; expected 11955.0
scalar f72 = f69-f70
display "LA_added = " %20.6f f72
* f73 = MA_c26; expected 2914008.0
quietly summarize value if role == "MA_c26"
assert r(N) == 1
scalar f73 = r(mean)
display "MA_c26 = " %20.6f f73
* f74 = MA_c25; expected 2934249.0
quietly summarize value if role == "MA_c25"
assert r(N) == 1
scalar f74 = r(mean)
display "MA_c25 = " %20.6f f74
* f75 = MA_growth_pct; expected -0.6898187577127901
scalar f75 = (f73/f74-1)*100
display "MA_growth_pct = " %20.6f f75
* f76 = MA_added; expected -20241.0
scalar f76 = f73-f74
display "MA_added = " %20.6f f76
* f77 = MD_c26; expected 2482510.0
quietly summarize value if role == "MD_c26"
assert r(N) == 1
scalar f77 = r(mean)
display "MD_c26 = " %20.6f f77
* f78 = MD_c25; expected 2476861.0
quietly summarize value if role == "MD_c25"
assert r(N) == 1
scalar f78 = r(mean)
display "MD_c25 = " %20.6f f78
* f79 = MD_growth_pct; expected 0.22807093333052642
scalar f79 = (f77/f78-1)*100
display "MD_growth_pct = " %20.6f f79
* f80 = MD_added; expected 5649.0
scalar f80 = f77-f78
display "MD_added = " %20.6f f80
* f81 = ME_c26; expected 761490.0
quietly summarize value if role == "ME_c26"
assert r(N) == 1
scalar f81 = r(mean)
display "ME_c26 = " %20.6f f81
* f82 = ME_c25; expected 758916.0
quietly summarize value if role == "ME_c25"
assert r(N) == 1
scalar f82 = r(mean)
display "ME_c25 = " %20.6f f82
* f83 = ME_growth_pct; expected 0.3391679711588713
scalar f83 = (f81/f82-1)*100
display "ME_growth_pct = " %20.6f f83
* f84 = ME_added; expected 2574.0
scalar f84 = f81-f82
display "ME_added = " %20.6f f84
* f85 = MI_c26; expected 4565215.0
quietly summarize value if role == "MI_c26"
assert r(N) == 1
scalar f85 = r(mean)
display "MI_c26 = " %20.6f f85
* f86 = MI_c25; expected 4541305.0
quietly summarize value if role == "MI_c25"
assert r(N) == 1
scalar f86 = r(mean)
display "MI_c25 = " %20.6f f86
* f87 = MI_growth_pct; expected 0.5265006424364893
scalar f87 = (f85/f86-1)*100
display "MI_growth_pct = " %20.6f f87
* f88 = MI_added; expected 23910.0
scalar f88 = f85-f86
display "MI_added = " %20.6f f88
* f89 = MN_c26; expected 2645647.0
quietly summarize value if role == "MN_c26"
assert r(N) == 1
scalar f89 = r(mean)
display "MN_c26 = " %20.6f f89
* f90 = MN_c25; expected 2612753.0
quietly summarize value if role == "MN_c25"
assert r(N) == 1
scalar f90 = r(mean)
display "MN_c25 = " %20.6f f90
* f91 = MN_growth_pct; expected 1.258978556335033
scalar f91 = (f89/f90-1)*100
display "MN_growth_pct = " %20.6f f91
* f92 = MN_added; expected 32894.0
scalar f92 = f89-f90
display "MN_added = " %20.6f f92
* f93 = MO_c26; expected 2914252.0
quietly summarize value if role == "MO_c26"
assert r(N) == 1
scalar f93 = r(mean)
display "MO_c26 = " %20.6f f93
* f94 = MO_c25; expected 2955657.0
quietly summarize value if role == "MO_c25"
assert r(N) == 1
scalar f94 = r(mean)
display "MO_c25 = " %20.6f f94
* f95 = MO_growth_pct; expected -1.4008729700367817
scalar f95 = (f93/f94-1)*100
display "MO_growth_pct = " %20.6f f95
* f96 = MO_added; expected -41405.0
scalar f96 = f93-f94
display "MO_added = " %20.6f f96
* f97 = MS_c26; expected 1356523.0
quietly summarize value if role == "MS_c26"
assert r(N) == 1
scalar f97 = r(mean)
display "MS_c26 = " %20.6f f97
* f98 = MS_c25; expected 1352893.0
quietly summarize value if role == "MS_c25"
assert r(N) == 1
scalar f98 = r(mean)
display "MS_c25 = " %20.6f f98
* f99 = MS_growth_pct; expected 0.2683139021341763
scalar f99 = (f97/f98-1)*100
display "MS_growth_pct = " %20.6f f99
* f100 = MS_added; expected 3630.0
scalar f100 = f97-f98
display "MS_added = " %20.6f f100
* f101 = MT_c26; expected 575790.0
quietly summarize value if role == "MT_c26"
assert r(N) == 1
scalar f101 = r(mean)
display "MT_c26 = " %20.6f f101
* f102 = MT_c25; expected 567356.0
quietly summarize value if role == "MT_c25"
assert r(N) == 1
scalar f102 = r(mean)
display "MT_c25 = " %20.6f f102
* f103 = MT_growth_pct; expected 1.4865446033883511
scalar f103 = (f101/f102-1)*100
display "MT_growth_pct = " %20.6f f103
* f104 = MT_added; expected 8434.0
scalar f104 = f101-f102
display "MT_added = " %20.6f f104
* f105 = NC_c26; expected 5258005.0
quietly summarize value if role == "NC_c26"
assert r(N) == 1
scalar f105 = r(mean)
display "NC_c26 = " %20.6f f105
* f106 = NC_c25; expected 5198044.0
quietly summarize value if role == "NC_c25"
assert r(N) == 1
scalar f106 = r(mean)
display "NC_c25 = " %20.6f f106
* f107 = NC_growth_pct; expected 1.1535300586143604
scalar f107 = (f105/f106-1)*100
display "NC_growth_pct = " %20.6f f107
* f108 = NC_added; expected 59961.0
scalar f108 = f105-f106
display "NC_added = " %20.6f f108
* f109 = ND_c26; expected 402470.0
quietly summarize value if role == "ND_c26"
assert r(N) == 1
scalar f109 = r(mean)
display "ND_c26 = " %20.6f f109
* f110 = ND_c25; expected 400690.0
quietly summarize value if role == "ND_c25"
assert r(N) == 1
scalar f110 = r(mean)
display "ND_c25 = " %20.6f f110
* f111 = ND_growth_pct; expected 0.4442336968728977
scalar f111 = (f109/f110-1)*100
display "ND_growth_pct = " %20.6f f111
* f112 = ND_added; expected 1780.0
scalar f112 = f109-f110
display "ND_added = " %20.6f f112
* f113 = NE_c26; expected 936787.0
quietly summarize value if role == "NE_c26"
assert r(N) == 1
scalar f113 = r(mean)
display "NE_c26 = " %20.6f f113
* f114 = NE_c25; expected 918465.0
quietly summarize value if role == "NE_c25"
assert r(N) == 1
scalar f114 = r(mean)
display "NE_c25 = " %20.6f f114
* f115 = NE_growth_pct; expected 1.9948501031612498
scalar f115 = (f113/f114-1)*100
display "NE_growth_pct = " %20.6f f115
* f116 = NE_added; expected 18322.0
scalar f116 = f113-f114
display "NE_added = " %20.6f f116
* f117 = NH_c26; expected 664702.0
quietly summarize value if role == "NH_c26"
assert r(N) == 1
scalar f117 = r(mean)
display "NH_c26 = " %20.6f f117
* f118 = NH_c25; expected 661049.0
quietly summarize value if role == "NH_c25"
assert r(N) == 1
scalar f118 = r(mean)
display "NH_c25 = " %20.6f f118
* f119 = NH_growth_pct; expected 0.5526065390008883
scalar f119 = (f117/f118-1)*100
display "NH_growth_pct = " %20.6f f119
* f120 = NH_added; expected 3653.0
scalar f120 = f117-f118
display "NH_added = " %20.6f f120
* f121 = NJ_c26; expected 3800608.0
quietly summarize value if role == "NJ_c26"
assert r(N) == 1
scalar f121 = r(mean)
display "NJ_c26 = " %20.6f f121
* f122 = NJ_c25; expected 3832736.0
quietly summarize value if role == "NJ_c25"
assert r(N) == 1
scalar f122 = r(mean)
display "NJ_c25 = " %20.6f f122
* f123 = NJ_growth_pct; expected -0.8382523607156855
scalar f123 = (f121/f122-1)*100
display "NJ_growth_pct = " %20.6f f123
* f124 = NJ_added; expected -32128.0
scalar f124 = f121-f122
display "NJ_added = " %20.6f f124
* f125 = NV_c26; expected 1353003.0
quietly summarize value if role == "NV_c26"
assert r(N) == 1
scalar f125 = r(mean)
display "NV_c26 = " %20.6f f125
* f126 = NV_c25; expected 1343645.0
quietly summarize value if role == "NV_c25"
assert r(N) == 1
scalar f126 = r(mean)
display "NV_c25 = " %20.6f f126
* f127 = NV_growth_pct; expected 0.696463723677021
scalar f127 = (f125/f126-1)*100
display "NV_growth_pct = " %20.6f f127
* f128 = NV_added; expected 9358.0
scalar f128 = f125-f126
display "NV_added = " %20.6f f128
* f129 = NY_c26; expected 7529146.0
quietly summarize value if role == "NY_c26"
assert r(N) == 1
scalar f129 = r(mean)
display "NY_c26 = " %20.6f f129
* f130 = NY_c25; expected 7480137.0
quietly summarize value if role == "NY_c25"
assert r(N) == 1
scalar f130 = r(mean)
display "NY_c25 = " %20.6f f130
* f131 = NY_growth_pct; expected 0.6551885346484987
scalar f131 = (f129/f130-1)*100
display "NY_growth_pct = " %20.6f f131
* f132 = NY_added; expected 49009.0
scalar f132 = f129-f130
display "NY_added = " %20.6f f132
* f133 = OH_c26; expected 5134981.0
quietly summarize value if role == "OH_c26"
assert r(N) == 1
scalar f133 = r(mean)
display "OH_c26 = " %20.6f f133
* f134 = OH_c25; expected 5168469.0
quietly summarize value if role == "OH_c25"
assert r(N) == 1
scalar f134 = r(mean)
display "OH_c25 = " %20.6f f134
* f135 = OH_growth_pct; expected -0.6479288160575192
scalar f135 = (f133/f134-1)*100
display "OH_growth_pct = " %20.6f f135
* f136 = OH_added; expected -33488.0
scalar f136 = f133-f134
display "OH_added = " %20.6f f136
* f137 = OK_c26; expected 1926976.0
quietly summarize value if role == "OK_c26"
assert r(N) == 1
scalar f137 = r(mean)
display "OK_c26 = " %20.6f f137
* f138 = OK_c25; expected 1901087.0
quietly summarize value if role == "OK_c25"
assert r(N) == 1
scalar f138 = r(mean)
display "OK_c25 = " %20.6f f138
* f139 = OK_growth_pct; expected 1.3617998545042864
scalar f139 = (f137/f138-1)*100
display "OK_growth_pct = " %20.6f f139
* f140 = OK_added; expected 25889.0
scalar f140 = f137-f138
display "OK_added = " %20.6f f140
* f141 = OR_c26; expected 1905947.0
quietly summarize value if role == "OR_c26"
assert r(N) == 1
scalar f141 = r(mean)
display "OR_c26 = " %20.6f f141
* f142 = OR_c25; expected 1896001.0
quietly summarize value if role == "OR_c25"
assert r(N) == 1
scalar f142 = r(mean)
display "OR_c25 = " %20.6f f142
* f143 = OR_growth_pct; expected 0.5245777823956743
scalar f143 = (f141/f142-1)*100
display "OR_growth_pct = " %20.6f f143
* f144 = OR_added; expected 9946.0
scalar f144 = f141-f142
display "OR_added = " %20.6f f144
* f145 = PA_c26; expected 5545970.0
quietly summarize value if role == "PA_c26"
assert r(N) == 1
scalar f145 = r(mean)
display "PA_c26 = " %20.6f f145
* f146 = PA_c25; expected 5565257.0
quietly summarize value if role == "PA_c25"
assert r(N) == 1
scalar f146 = r(mean)
display "PA_c25 = " %20.6f f146
* f147 = PA_growth_pct; expected -0.34656081471170497
scalar f147 = (f145/f146-1)*100
display "PA_growth_pct = " %20.6f f147
* f148 = PA_added; expected -19287.0
scalar f148 = f145-f146
display "PA_added = " %20.6f f148
* f149 = RI_c26; expected 470560.0
quietly summarize value if role == "RI_c26"
assert r(N) == 1
scalar f149 = r(mean)
display "RI_c26 = " %20.6f f149
* f150 = RI_c25; expected 467669.0
quietly summarize value if role == "RI_c25"
assert r(N) == 1
scalar f150 = r(mean)
display "RI_c25 = " %20.6f f150
* f151 = RI_growth_pct; expected 0.6181722543080692
scalar f151 = (f149/f150-1)*100
display "RI_growth_pct = " %20.6f f151
* f152 = RI_added; expected 2891.0
scalar f152 = f149-f150
display "RI_added = " %20.6f f152
* f153 = SC_c26; expected 2670925.0
quietly summarize value if role == "SC_c26"
assert r(N) == 1
scalar f153 = r(mean)
display "SC_c26 = " %20.6f f153
* f154 = SC_c25; expected 2647023.0
quietly summarize value if role == "SC_c25"
assert r(N) == 1
scalar f154 = r(mean)
display "SC_c25 = " %20.6f f154
* f155 = SC_growth_pct; expected 0.9029766647286497
scalar f155 = (f153/f154-1)*100
display "SC_growth_pct = " %20.6f f155
* f156 = SC_added; expected 23902.0
scalar f156 = f153-f154
display "SC_added = " %20.6f f156
* f157 = SD_c26; expected 450511.0
quietly summarize value if role == "SD_c26"
assert r(N) == 1
scalar f157 = r(mean)
display "SD_c26 = " %20.6f f157
* f158 = SD_c25; expected 447381.0
quietly summarize value if role == "SD_c25"
assert r(N) == 1
scalar f158 = r(mean)
display "SD_c25 = " %20.6f f158
* f159 = SD_growth_pct; expected 0.6996273869475989
scalar f159 = (f157/f158-1)*100
display "SD_growth_pct = " %20.6f f159
* f160 = SD_added; expected 3130.0
scalar f160 = f157-f158
display "SD_added = " %20.6f f160
* f161 = TN_c26; expected 3159676.0
quietly summarize value if role == "TN_c26"
assert r(N) == 1
scalar f161 = r(mean)
display "TN_c26 = " %20.6f f161
* f162 = TN_c25; expected 3214919.0
quietly summarize value if role == "TN_c25"
assert r(N) == 1
scalar f162 = r(mean)
display "TN_c25 = " %20.6f f162
* f163 = TN_growth_pct; expected -1.7183325614113398
scalar f163 = (f161/f162-1)*100
display "TN_growth_pct = " %20.6f f163
* f164 = TN_added; expected -55243.0
scalar f164 = f161-f162
display "TN_added = " %20.6f f164
* f165 = TX_c26; expected 12950697.0
quietly summarize value if role == "TX_c26"
assert r(N) == 1
scalar f165 = r(mean)
display "TX_c26 = " %20.6f f165
* f166 = TX_c25; expected 12861438.0
quietly summarize value if role == "TX_c25"
assert r(N) == 1
scalar f166 = r(mean)
display "TX_c25 = " %20.6f f166
* f167 = TX_growth_pct; expected 0.694004822788874
scalar f167 = (f165/f166-1)*100
display "TX_growth_pct = " %20.6f f167
* f168 = TX_added; expected 89259.0
scalar f168 = f165-f166
display "TX_added = " %20.6f f168
* f169 = UT_c26; expected 1291002.0
quietly summarize value if role == "UT_c26"
assert r(N) == 1
scalar f169 = r(mean)
display "UT_c26 = " %20.6f f169
* f170 = UT_c25; expected 1310406.0
quietly summarize value if role == "UT_c25"
assert r(N) == 1
scalar f170 = r(mean)
display "UT_c25 = " %20.6f f170
* f171 = UT_growth_pct; expected -1.4807624507213846
scalar f171 = (f169/f170-1)*100
display "UT_growth_pct = " %20.6f f171
* f172 = UT_added; expected -19404.0
scalar f172 = f169-f170
display "UT_added = " %20.6f f172
* f173 = VA_c26; expected 3725592.0
quietly summarize value if role == "VA_c26"
assert r(N) == 1
scalar f173 = r(mean)
display "VA_c26 = " %20.6f f173
* f174 = VA_c25; expected 3694870.0
quietly summarize value if role == "VA_c25"
assert r(N) == 1
scalar f174 = r(mean)
display "VA_c25 = " %20.6f f174
* f175 = VA_growth_pct; expected 0.8314771561651613
scalar f175 = (f173/f174-1)*100
display "VA_growth_pct = " %20.6f f175
* f176 = VA_added; expected 30722.0
scalar f176 = f173-f174
display "VA_added = " %20.6f f176
* f177 = VT_c26; expected 314416.0
quietly summarize value if role == "VT_c26"
assert r(N) == 1
scalar f177 = r(mean)
display "VT_c26 = " %20.6f f177
* f178 = VT_c25; expected 314771.0
quietly summarize value if role == "VT_c25"
assert r(N) == 1
scalar f178 = r(mean)
display "VT_c25 = " %20.6f f178
* f179 = VT_growth_pct; expected -0.11278040226069264
scalar f179 = (f177/f178-1)*100
display "VT_growth_pct = " %20.6f f179
* f180 = VT_added; expected -355.0
scalar f180 = f177-f178
display "VT_added = " %20.6f f180
* f181 = WA_c26; expected 3442883.0
quietly summarize value if role == "WA_c26"
assert r(N) == 1
scalar f181 = r(mean)
display "WA_c26 = " %20.6f f181
* f182 = WA_c25; expected 3413647.0
quietly summarize value if role == "WA_c25"
assert r(N) == 1
scalar f182 = r(mean)
display "WA_c25 = " %20.6f f182
* f183 = WA_growth_pct; expected 0.8564447349125537
scalar f183 = (f181/f182-1)*100
display "WA_growth_pct = " %20.6f f183
* f184 = WA_added; expected 29236.0
scalar f184 = f181-f182
display "WA_added = " %20.6f f184
* f185 = WI_c26; expected 2900890.0
quietly summarize value if role == "WI_c26"
assert r(N) == 1
scalar f185 = r(mean)
display "WI_c26 = " %20.6f f185
* f186 = WI_c25; expected 2875746.0
quietly summarize value if role == "WI_c25"
assert r(N) == 1
scalar f186 = r(mean)
display "WI_c25 = " %20.6f f186
* f187 = WI_growth_pct; expected 0.8743470389944052
scalar f187 = (f185/f186-1)*100
display "WI_growth_pct = " %20.6f f187
* f188 = WI_added; expected 25144.0
scalar f188 = f185-f186
display "WI_added = " %20.6f f188
* f189 = WV_c26; expected 868543.0
quietly summarize value if role == "WV_c26"
assert r(N) == 1
scalar f189 = r(mean)
display "WV_c26 = " %20.6f f189
* f190 = WV_c25; expected 866276.0
quietly summarize value if role == "WV_c25"
assert r(N) == 1
scalar f190 = r(mean)
display "WV_c25 = " %20.6f f190
* f191 = WV_growth_pct; expected 0.2616948870798774
scalar f191 = (f189/f190-1)*100
display "WV_growth_pct = " %20.6f f191
* f192 = WV_added; expected 2267.0
scalar f192 = f189-f190
display "WV_added = " %20.6f f192
* f193 = WY_c26; expected 293038.0
quietly summarize value if role == "WY_c26"
assert r(N) == 1
scalar f193 = r(mean)
display "WY_c26 = " %20.6f f193
* f194 = WY_c25; expected 293081.0
quietly summarize value if role == "WY_c25"
assert r(N) == 1
scalar f194 = r(mean)
display "WY_c25 = " %20.6f f194
* f195 = WY_growth_pct; expected -0.014671711915814623
scalar f195 = (f193/f194-1)*100
display "WY_growth_pct = " %20.6f f195
* f196 = WY_added; expected -43.0
scalar f196 = f193-f194
display "WY_added = " %20.6f f196
* f197 = US_c26; expected 145518622.0
quietly summarize value if role == "US_c26"
assert r(N) == 1
scalar f197 = r(mean)
display "US_c26 = " %20.6f f197
* f198 = US_c25; expected 145593076.0
quietly summarize value if role == "US_c25"
assert r(N) == 1
scalar f198 = r(mean)
display "US_c25 = " %20.6f f198
* f199 = US_growth_pct; expected -0.05113842089577991
scalar f199 = (f197/f198-1)*100
display "US_growth_pct = " %20.6f f199
* f200 = US_added; expected -74454.0
scalar f200 = f197-f198
display "US_added = " %20.6f f200
