* Reprint the figures of question q130 of chain 920 from q130.csv (Stata; not run here).
* How many more dollars does the richest group of households spend on home energy than the poorest, and as a share of income?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q130.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_cost0; expected 3292.2607
quietly summarize value if role == "AK_cost0"
assert r(N) == 1
scalar f1 = r(mean)
display "AK_cost0 = " %20.6f f1
* f2 = AK_inc0; expected 13588.7549
quietly summarize value if role == "AK_inc0"
assert r(N) == 1
scalar f2 = r(mean)
display "AK_inc0 = " %20.6f f2
* f3 = AK_burden0; expected 24.227831940658522
scalar f3 = f1/f2*100
display "AK_burden0 = " %20.6f f3
* f4 = AL_cost0; expected 2084.6862
quietly summarize value if role == "AL_cost0"
assert r(N) == 1
scalar f4 = r(mean)
display "AL_cost0 = " %20.6f f4
* f5 = AL_inc0; expected 9232.2611
quietly summarize value if role == "AL_inc0"
assert r(N) == 1
scalar f5 = r(mean)
display "AL_inc0 = " %20.6f f5
* f6 = AL_burden0; expected 22.580451066315707
scalar f6 = f4/f5*100
display "AL_burden0 = " %20.6f f6
* f7 = AR_cost0; expected 1960.0258
quietly summarize value if role == "AR_cost0"
assert r(N) == 1
scalar f7 = r(mean)
display "AR_cost0 = " %20.6f f7
* f8 = AR_inc0; expected 8759.1001
quietly summarize value if role == "AR_inc0"
assert r(N) == 1
scalar f8 = r(mean)
display "AR_inc0 = " %20.6f f8
* f9 = AR_burden0; expected 22.37702249800753
scalar f9 = f7/f8*100
display "AR_burden0 = " %20.6f f9
* f10 = AZ_cost0; expected 1682.1483
quietly summarize value if role == "AZ_cost0"
assert r(N) == 1
scalar f10 = r(mean)
display "AZ_cost0 = " %20.6f f10
* f11 = AZ_inc0; expected 10085.2344
quietly summarize value if role == "AZ_inc0"
assert r(N) == 1
scalar f11 = r(mean)
display "AZ_inc0 = " %20.6f f11
* f12 = AZ_burden0; expected 16.679317835190822
scalar f12 = f10/f11*100
display "AZ_burden0 = " %20.6f f12
* f13 = CA_cost0; expected 1761.2738
quietly summarize value if role == "CA_cost0"
assert r(N) == 1
scalar f13 = r(mean)
display "CA_cost0 = " %20.6f f13
* f14 = CA_inc0; expected 16036.768
quietly summarize value if role == "CA_inc0"
assert r(N) == 1
scalar f14 = r(mean)
display "CA_inc0 = " %20.6f f14
* f15 = CA_burden0; expected 10.982722952654798
scalar f15 = f13/f14*100
display "CA_burden0 = " %20.6f f15
* f16 = CO_cost0; expected 1755.9328
quietly summarize value if role == "CO_cost0"
assert r(N) == 1
scalar f16 = r(mean)
display "CO_cost0 = " %20.6f f16
* f17 = CO_inc0; expected 13618.2528
quietly summarize value if role == "CO_inc0"
assert r(N) == 1
scalar f17 = r(mean)
display "CO_inc0 = " %20.6f f17
* f18 = CO_burden0; expected 12.893965369771959
scalar f18 = f16/f17*100
display "CO_burden0 = " %20.6f f18
* f19 = CT_cost0; expected 2797.3827
quietly summarize value if role == "CT_cost0"
assert r(N) == 1
scalar f19 = r(mean)
display "CT_cost0 = " %20.6f f19
* f20 = CT_inc0; expected 15248.3909
quietly summarize value if role == "CT_inc0"
assert r(N) == 1
scalar f20 = r(mean)
display "CT_inc0 = " %20.6f f20
* f21 = CT_burden0; expected 18.345428828165733
scalar f21 = f19/f20*100
display "CT_burden0 = " %20.6f f21
* f22 = DC_cost0; expected 1753.9195
quietly summarize value if role == "DC_cost0"
assert r(N) == 1
scalar f22 = r(mean)
display "DC_cost0 = " %20.6f f22
* f23 = DC_inc0; expected 14298.6926
quietly summarize value if role == "DC_inc0"
assert r(N) == 1
scalar f23 = r(mean)
display "DC_inc0 = " %20.6f f23
* f24 = DC_burden0; expected 12.266292793790111
scalar f24 = f22/f23*100
display "DC_burden0 = " %20.6f f24
* f25 = DE_cost0; expected 2136.5549
quietly summarize value if role == "DE_cost0"
assert r(N) == 1
scalar f25 = r(mean)
display "DE_cost0 = " %20.6f f25
* f26 = DE_inc0; expected 12136.0145
quietly summarize value if role == "DE_inc0"
assert r(N) == 1
scalar f26 = r(mean)
display "DE_inc0 = " %20.6f f26
* f27 = DE_burden0; expected 17.605078668948526
scalar f27 = f25/f26*100
display "DE_burden0 = " %20.6f f27
* f28 = FL_cost0; expected 1633.4784
quietly summarize value if role == "FL_cost0"
assert r(N) == 1
scalar f28 = r(mean)
display "FL_cost0 = " %20.6f f28
* f29 = FL_inc0; expected 10510.9198
quietly summarize value if role == "FL_inc0"
assert r(N) == 1
scalar f29 = r(mean)
display "FL_inc0 = " %20.6f f29
* f30 = FL_burden0; expected 15.540775032837754
scalar f30 = f28/f29*100
display "FL_burden0 = " %20.6f f30
* f31 = GA_cost0; expected 1918.8774
quietly summarize value if role == "GA_cost0"
assert r(N) == 1
scalar f31 = r(mean)
display "GA_cost0 = " %20.6f f31
* f32 = GA_inc0; expected 10387.3145
quietly summarize value if role == "GA_inc0"
assert r(N) == 1
scalar f32 = r(mean)
display "GA_inc0 = " %20.6f f32
* f33 = GA_burden0; expected 18.473277188247263
scalar f33 = f31/f32*100
display "GA_burden0 = " %20.6f f33
* f34 = HI_cost0; expected 2363.9191
quietly summarize value if role == "HI_cost0"
assert r(N) == 1
scalar f34 = r(mean)
display "HI_cost0 = " %20.6f f34
* f35 = HI_inc0; expected 15590.1187
quietly summarize value if role == "HI_inc0"
assert r(N) == 1
scalar f35 = r(mean)
display "HI_inc0 = " %20.6f f35
* f36 = HI_burden0; expected 15.162932017958273
scalar f36 = f34/f35*100
display "HI_burden0 = " %20.6f f36
* f37 = IA_cost0; expected 2211.105
quietly summarize value if role == "IA_cost0"
assert r(N) == 1
scalar f37 = r(mean)
display "IA_cost0 = " %20.6f f37
* f38 = IA_inc0; expected 11667.1915
quietly summarize value if role == "IA_inc0"
assert r(N) == 1
scalar f38 = r(mean)
display "IA_inc0 = " %20.6f f38
* f39 = IA_burden0; expected 18.95147602574278
scalar f39 = f37/f38*100
display "IA_burden0 = " %20.6f f39
* f40 = ID_cost0; expected 1739.7319
quietly summarize value if role == "ID_cost0"
assert r(N) == 1
scalar f40 = r(mean)
display "ID_cost0 = " %20.6f f40
* f41 = ID_inc0; expected 10188.1514
quietly summarize value if role == "ID_inc0"
assert r(N) == 1
scalar f41 = r(mean)
display "ID_inc0 = " %20.6f f41
* f42 = ID_burden0; expected 17.076031084500766
scalar f42 = f40/f41*100
display "ID_burden0 = " %20.6f f42
* f43 = IL_cost0; expected 2257.5516
quietly summarize value if role == "IL_cost0"
assert r(N) == 1
scalar f43 = r(mean)
display "IL_cost0 = " %20.6f f43
* f44 = IL_inc0; expected 11956.7331
quietly summarize value if role == "IL_inc0"
assert r(N) == 1
scalar f44 = r(mean)
display "IL_inc0 = " %20.6f f44
* f45 = IL_burden0; expected 18.881006886404446
scalar f45 = f43/f44*100
display "IL_burden0 = " %20.6f f45
* f46 = IN_cost0; expected 2086.7298
quietly summarize value if role == "IN_cost0"
assert r(N) == 1
scalar f46 = r(mean)
display "IN_cost0 = " %20.6f f46
* f47 = IN_inc0; expected 10169.0893
quietly summarize value if role == "IN_inc0"
assert r(N) == 1
scalar f47 = r(mean)
display "IN_inc0 = " %20.6f f47
* f48 = IN_burden0; expected 20.52032132316903
scalar f48 = f46/f47*100
display "IN_burden0 = " %20.6f f48
* f49 = KS_cost0; expected 2239.4641
quietly summarize value if role == "KS_cost0"
assert r(N) == 1
scalar f49 = r(mean)
display "KS_cost0 = " %20.6f f49
* f50 = KS_inc0; expected 10764.2814
quietly summarize value if role == "KS_inc0"
assert r(N) == 1
scalar f50 = r(mean)
display "KS_inc0 = " %20.6f f50
* f51 = KS_burden0; expected 20.80458524616423
scalar f51 = f49/f50*100
display "KS_burden0 = " %20.6f f51
* f52 = KY_cost0; expected 1963.3046
quietly summarize value if role == "KY_cost0"
assert r(N) == 1
scalar f52 = r(mean)
display "KY_cost0 = " %20.6f f52
* f53 = KY_inc0; expected 9458.5573
quietly summarize value if role == "KY_inc0"
assert r(N) == 1
scalar f53 = r(mean)
display "KY_inc0 = " %20.6f f53
* f54 = KY_burden0; expected 20.756913953463073
scalar f54 = f52/f53*100
display "KY_burden0 = " %20.6f f54
* f55 = LA_cost0; expected 2031.2967
quietly summarize value if role == "LA_cost0"
assert r(N) == 1
scalar f55 = r(mean)
display "LA_cost0 = " %20.6f f55
* f56 = LA_inc0; expected 8973.5153
quietly summarize value if role == "LA_inc0"
assert r(N) == 1
scalar f56 = r(mean)
display "LA_inc0 = " %20.6f f56
* f57 = LA_burden0; expected 22.636576994525214
scalar f57 = f55/f56*100
display "LA_burden0 = " %20.6f f57
* f58 = MA_cost0; expected 2428.1927
quietly summarize value if role == "MA_cost0"
assert r(N) == 1
scalar f58 = r(mean)
display "MA_cost0 = " %20.6f f58
* f59 = MA_inc0; expected 15368.2369
quietly summarize value if role == "MA_inc0"
assert r(N) == 1
scalar f59 = r(mean)
display "MA_inc0 = " %20.6f f59
* f60 = MA_burden0; expected 15.800073331769113
scalar f60 = f58/f59*100
display "MA_burden0 = " %20.6f f60
* f61 = MD_cost0; expected 2128.9035
quietly summarize value if role == "MD_cost0"
assert r(N) == 1
scalar f61 = r(mean)
display "MD_cost0 = " %20.6f f61
* f62 = MD_inc0; expected 15612.9574
quietly summarize value if role == "MD_inc0"
assert r(N) == 1
scalar f62 = r(mean)
display "MD_inc0 = " %20.6f f62
* f63 = MD_burden0; expected 13.635491633378823
scalar f63 = f61/f62*100
display "MD_burden0 = " %20.6f f63
* f64 = ME_cost0; expected 2941.3988
quietly summarize value if role == "ME_cost0"
assert r(N) == 1
scalar f64 = r(mean)
display "ME_cost0 = " %20.6f f64
* f65 = ME_inc0; expected 11151.2956
quietly summarize value if role == "ME_inc0"
assert r(N) == 1
scalar f65 = r(mean)
display "ME_inc0 = " %20.6f f65
* f66 = ME_burden0; expected 26.377193337068384
scalar f66 = f64/f65*100
display "ME_burden0 = " %20.6f f66
* f67 = MI_cost0; expected 2324.3327
quietly summarize value if role == "MI_cost0"
assert r(N) == 1
scalar f67 = r(mean)
display "MI_cost0 = " %20.6f f67
* f68 = MI_inc0; expected 10777.5754
quietly summarize value if role == "MI_inc0"
assert r(N) == 1
scalar f68 = r(mean)
display "MI_inc0 = " %20.6f f68
* f69 = MI_burden0; expected 21.566378463935404
scalar f69 = f67/f68*100
display "MI_burden0 = " %20.6f f69
* f70 = MN_cost0; expected 2027.3002
quietly summarize value if role == "MN_cost0"
assert r(N) == 1
scalar f70 = r(mean)
display "MN_cost0 = " %20.6f f70
* f71 = MN_inc0; expected 13932.8708
quietly summarize value if role == "MN_inc0"
assert r(N) == 1
scalar f71 = r(mean)
display "MN_inc0 = " %20.6f f71
* f72 = MN_burden0; expected 14.550484455794995
scalar f72 = f70/f71*100
display "MN_burden0 = " %20.6f f72
* f73 = MO_cost0; expected 2100.9134
quietly summarize value if role == "MO_cost0"
assert r(N) == 1
scalar f73 = r(mean)
display "MO_cost0 = " %20.6f f73
* f74 = MO_inc0; expected 10689.2692
quietly summarize value if role == "MO_inc0"
assert r(N) == 1
scalar f74 = r(mean)
display "MO_inc0 = " %20.6f f74
* f75 = MO_burden0; expected 19.654415663888415
scalar f75 = f73/f74*100
display "MO_burden0 = " %20.6f f75
* f76 = MS_cost0; expected 2037.7046
quietly summarize value if role == "MS_cost0"
assert r(N) == 1
scalar f76 = r(mean)
display "MS_cost0 = " %20.6f f76
* f77 = MS_inc0; expected 8090.9076
quietly summarize value if role == "MS_inc0"
assert r(N) == 1
scalar f77 = r(mean)
display "MS_inc0 = " %20.6f f77
* f78 = MS_burden0; expected 25.185117674561013
scalar f78 = f76/f77*100
display "MS_burden0 = " %20.6f f78
* f79 = MT_cost0; expected 2294.2251
quietly summarize value if role == "MT_cost0"
assert r(N) == 1
scalar f79 = r(mean)
display "MT_cost0 = " %20.6f f79
* f80 = MT_inc0; expected 10874.402
quietly summarize value if role == "MT_inc0"
assert r(N) == 1
scalar f80 = r(mean)
display "MT_inc0 = " %20.6f f80
* f81 = MT_burden0; expected 21.09748287767916
scalar f81 = f79/f80*100
display "MT_burden0 = " %20.6f f81
* f82 = NC_cost0; expected 1795.941
quietly summarize value if role == "NC_cost0"
assert r(N) == 1
scalar f82 = r(mean)
display "NC_cost0 = " %20.6f f82
* f83 = NC_inc0; expected 10446.8364
quietly summarize value if role == "NC_inc0"
assert r(N) == 1
scalar f83 = r(mean)
display "NC_inc0 = " %20.6f f83
* f84 = NC_burden0; expected 17.191242700038835
scalar f84 = f82/f83*100
display "NC_burden0 = " %20.6f f84
* f85 = ND_cost0; expected 2067.814
quietly summarize value if role == "ND_cost0"
assert r(N) == 1
scalar f85 = r(mean)
display "ND_cost0 = " %20.6f f85
* f86 = ND_inc0; expected 12620.3781
quietly summarize value if role == "ND_inc0"
assert r(N) == 1
scalar f86 = r(mean)
display "ND_inc0 = " %20.6f f86
* f87 = ND_burden0; expected 16.384723053582682
scalar f87 = f85/f86*100
display "ND_burden0 = " %20.6f f87
* f88 = NE_cost0; expected 2232.6921
quietly summarize value if role == "NE_cost0"
assert r(N) == 1
scalar f88 = r(mean)
display "NE_cost0 = " %20.6f f88
* f89 = NE_inc0; expected 11365.3852
quietly summarize value if role == "NE_inc0"
assert r(N) == 1
scalar f89 = r(mean)
display "NE_inc0 = " %20.6f f89
* f90 = NE_burden0; expected 19.644667212863144
scalar f90 = f88/f89*100
display "NE_burden0 = " %20.6f f90
* f91 = NH_cost0; expected 2875.2714
quietly summarize value if role == "NH_cost0"
assert r(N) == 1
scalar f91 = r(mean)
display "NH_cost0 = " %20.6f f91
* f92 = NH_inc0; expected 14078.2335
quietly summarize value if role == "NH_inc0"
assert r(N) == 1
scalar f92 = r(mean)
display "NH_inc0 = " %20.6f f92
* f93 = NH_burden0; expected 20.423524016702807
scalar f93 = f91/f92*100
display "NH_burden0 = " %20.6f f93
* f94 = NJ_cost0; expected 1857.0913
quietly summarize value if role == "NJ_cost0"
assert r(N) == 1
scalar f94 = r(mean)
display "NJ_cost0 = " %20.6f f94
* f95 = NJ_inc0; expected 15404.2983
quietly summarize value if role == "NJ_inc0"
assert r(N) == 1
scalar f95 = r(mean)
display "NJ_inc0 = " %20.6f f95
* f96 = NJ_burden0; expected 12.055669552958475
scalar f96 = f94/f95*100
display "NJ_burden0 = " %20.6f f96
* f97 = NM_cost0; expected 1788.4546
quietly summarize value if role == "NM_cost0"
assert r(N) == 1
scalar f97 = r(mean)
display "NM_cost0 = " %20.6f f97
* f98 = NM_inc0; expected 8917.4935
quietly summarize value if role == "NM_inc0"
assert r(N) == 1
scalar f98 = r(mean)
display "NM_inc0 = " %20.6f f98
* f99 = NM_burden0; expected 20.055575033500165
scalar f99 = f97/f98*100
display "NM_burden0 = " %20.6f f99
* f100 = NV_cost0; expected 1858.2063
quietly summarize value if role == "NV_cost0"
assert r(N) == 1
scalar f100 = r(mean)
display "NV_cost0 = " %20.6f f100
* f101 = NV_inc0; expected 9717.8581
quietly summarize value if role == "NV_inc0"
assert r(N) == 1
scalar f101 = r(mean)
display "NV_inc0 = " %20.6f f101
* f102 = NV_burden0; expected 19.121562394495143
scalar f102 = f100/f101*100
display "NV_burden0 = " %20.6f f102
* f103 = NY_cost0; expected 2235.6284
quietly summarize value if role == "NY_cost0"
assert r(N) == 1
scalar f103 = r(mean)
display "NY_cost0 = " %20.6f f103
* f104 = NY_inc0; expected 15244.9616
quietly summarize value if role == "NY_inc0"
assert r(N) == 1
scalar f104 = r(mean)
display "NY_inc0 = " %20.6f f104
* f105 = NY_burden0; expected 14.664703386330602
scalar f105 = f103/f104*100
display "NY_burden0 = " %20.6f f105
* f106 = OH_cost0; expected 2010.817
quietly summarize value if role == "OH_cost0"
assert r(N) == 1
scalar f106 = r(mean)
display "OH_cost0 = " %20.6f f106
* f107 = OH_inc0; expected 10599.3198
quietly summarize value if role == "OH_inc0"
assert r(N) == 1
scalar f107 = r(mean)
display "OH_inc0 = " %20.6f f107
* f108 = OH_burden0; expected 18.97118907573673
scalar f108 = f106/f107*100
display "OH_burden0 = " %20.6f f108
* f109 = OK_cost0; expected 2200.477
quietly summarize value if role == "OK_cost0"
assert r(N) == 1
scalar f109 = r(mean)
display "OK_cost0 = " %20.6f f109
* f110 = OK_inc0; expected 9416.5697
quietly summarize value if role == "OK_inc0"
assert r(N) == 1
scalar f110 = r(mean)
display "OK_inc0 = " %20.6f f110
* f111 = OK_burden0; expected 23.36813797491458
scalar f111 = f109/f110*100
display "OK_burden0 = " %20.6f f111
* f112 = OR_cost0; expected 1448.627
quietly summarize value if role == "OR_cost0"
assert r(N) == 1
scalar f112 = r(mean)
display "OR_cost0 = " %20.6f f112
* f113 = OR_inc0; expected 11647.2292
quietly summarize value if role == "OR_inc0"
assert r(N) == 1
scalar f113 = r(mean)
display "OR_inc0 = " %20.6f f113
* f114 = OR_burden0; expected 12.437524626028653
scalar f114 = f112/f113*100
display "OR_burden0 = " %20.6f f114
* f115 = PA_cost0; expected 2347.9459
quietly summarize value if role == "PA_cost0"
assert r(N) == 1
scalar f115 = r(mean)
display "PA_cost0 = " %20.6f f115
* f116 = PA_inc0; expected 11835.0477
quietly summarize value if role == "PA_inc0"
assert r(N) == 1
scalar f116 = r(mean)
display "PA_inc0 = " %20.6f f116
* f117 = PA_burden0; expected 19.838922153224615
scalar f117 = f115/f116*100
display "PA_burden0 = " %20.6f f117
* f118 = RI_cost0; expected 2275.2344
quietly summarize value if role == "RI_cost0"
assert r(N) == 1
scalar f118 = r(mean)
display "RI_cost0 = " %20.6f f118
* f119 = RI_inc0; expected 12335.4837
quietly summarize value if role == "RI_inc0"
assert r(N) == 1
scalar f119 = r(mean)
display "RI_inc0 = " %20.6f f119
* f120 = RI_burden0; expected 18.444630590367524
scalar f120 = f118/f119*100
display "RI_burden0 = " %20.6f f120
* f121 = SC_cost0; expected 1969.3399
quietly summarize value if role == "SC_cost0"
assert r(N) == 1
scalar f121 = r(mean)
display "SC_cost0 = " %20.6f f121
* f122 = SC_inc0; expected 9368.6615
quietly summarize value if role == "SC_inc0"
assert r(N) == 1
scalar f122 = r(mean)
display "SC_inc0 = " %20.6f f122
* f123 = SC_burden0; expected 21.02050436980779
scalar f123 = f121/f122*100
display "SC_burden0 = " %20.6f f123
* f124 = SD_cost0; expected 2229.9576
quietly summarize value if role == "SD_cost0"
assert r(N) == 1
scalar f124 = r(mean)
display "SD_cost0 = " %20.6f f124
* f125 = SD_inc0; expected 11150.9861
quietly summarize value if role == "SD_inc0"
assert r(N) == 1
scalar f125 = r(mean)
display "SD_inc0 = " %20.6f f125
* f126 = SD_burden0; expected 19.99785113174879
scalar f126 = f124/f125*100
display "SD_burden0 = " %20.6f f126
* f127 = TN_cost0; expected 1844.6293
quietly summarize value if role == "TN_cost0"
assert r(N) == 1
scalar f127 = r(mean)
display "TN_cost0 = " %20.6f f127
* f128 = TN_inc0; expected 9719.5408
quietly summarize value if role == "TN_inc0"
assert r(N) == 1
scalar f128 = r(mean)
display "TN_inc0 = " %20.6f f128
* f129 = TN_burden0; expected 18.97856429595933
scalar f129 = f127/f128*100
display "TN_burden0 = " %20.6f f129
* f130 = TX_cost0; expected 1905.145
quietly summarize value if role == "TX_cost0"
assert r(N) == 1
scalar f130 = r(mean)
display "TX_cost0 = " %20.6f f130
* f131 = TX_inc0; expected 11150.5559
quietly summarize value if role == "TX_inc0"
assert r(N) == 1
scalar f131 = r(mean)
display "TX_inc0 = " %20.6f f131
* f132 = TX_burden0; expected 17.085650411384425
scalar f132 = f130/f131*100
display "TX_burden0 = " %20.6f f132
* f133 = UT_cost0; expected 1659.0001
quietly summarize value if role == "UT_cost0"
assert r(N) == 1
scalar f133 = r(mean)
display "UT_cost0 = " %20.6f f133
* f134 = UT_inc0; expected 12927.4813
quietly summarize value if role == "UT_inc0"
assert r(N) == 1
scalar f134 = r(mean)
display "UT_inc0 = " %20.6f f134
* f135 = UT_burden0; expected 12.833127053140661
scalar f135 = f133/f134*100
display "UT_burden0 = " %20.6f f135
* f136 = VA_cost0; expected 2056.377
quietly summarize value if role == "VA_cost0"
assert r(N) == 1
scalar f136 = r(mean)
display "VA_cost0 = " %20.6f f136
* f137 = VA_inc0; expected 13192.834
quietly summarize value if role == "VA_inc0"
assert r(N) == 1
scalar f137 = r(mean)
display "VA_inc0 = " %20.6f f137
* f138 = VA_burden0; expected 15.587075529033411
scalar f138 = f136/f137*100
display "VA_burden0 = " %20.6f f138
* f139 = VT_cost0; expected 3007.2723
quietly summarize value if role == "VT_cost0"
assert r(N) == 1
scalar f139 = r(mean)
display "VT_cost0 = " %20.6f f139
* f140 = VT_inc0; expected 12359.8107
quietly summarize value if role == "VT_inc0"
assert r(N) == 1
scalar f140 = r(mean)
display "VT_inc0 = " %20.6f f140
* f141 = VT_burden0; expected 24.331054681929718
scalar f141 = f139/f140*100
display "VT_burden0 = " %20.6f f141
* f142 = WA_cost0; expected 1324.7792
quietly summarize value if role == "WA_cost0"
assert r(N) == 1
scalar f142 = r(mean)
display "WA_cost0 = " %20.6f f142
* f143 = WA_inc0; expected 13661.7108
quietly summarize value if role == "WA_inc0"
assert r(N) == 1
scalar f143 = r(mean)
display "WA_inc0 = " %20.6f f143
* f144 = WA_burden0; expected 9.69702271841386
scalar f144 = f142/f143*100
display "WA_burden0 = " %20.6f f144
* f145 = WI_cost0; expected 1972.2694
quietly summarize value if role == "WI_cost0"
assert r(N) == 1
scalar f145 = r(mean)
display "WI_cost0 = " %20.6f f145
* f146 = WI_inc0; expected 11805.6895
quietly summarize value if role == "WI_inc0"
assert r(N) == 1
scalar f146 = r(mean)
display "WI_inc0 = " %20.6f f146
* f147 = WI_burden0; expected 16.706092431111287
scalar f147 = f145/f146*100
display "WI_burden0 = " %20.6f f147
* f148 = WV_cost0; expected 2118.1289
quietly summarize value if role == "WV_cost0"
assert r(N) == 1
scalar f148 = r(mean)
display "WV_cost0 = " %20.6f f148
* f149 = WV_inc0; expected 8749.3129
quietly summarize value if role == "WV_inc0"
assert r(N) == 1
scalar f149 = r(mean)
display "WV_inc0 = " %20.6f f149
* f150 = WV_burden0; expected 24.209088464535313
scalar f150 = f148/f149*100
display "WV_burden0 = " %20.6f f150
* f151 = WY_cost0; expected 2550.2261
quietly summarize value if role == "WY_cost0"
assert r(N) == 1
scalar f151 = r(mean)
display "WY_cost0 = " %20.6f f151
* f152 = WY_inc0; expected 11597.9769
quietly summarize value if role == "WY_inc0"
assert r(N) == 1
scalar f152 = r(mean)
display "WY_inc0 = " %20.6f f152
* f153 = WY_burden0; expected 21.98854267419691
scalar f153 = f151/f152*100
display "WY_burden0 = " %20.6f f153
* f154 = ami_0_30_ch; expected 32693382562.938946
quietly summarize value if role == "ami_0_30_ch"
scalar f154 = r(sum)
display "ami_0_30_ch = " %20.6f f154
* f155 = ami_0_30_ih; expected 202595800236.85168
quietly summarize value if role == "ami_0_30_ih"
scalar f155 = r(sum)
display "ami_0_30_ih = " %20.6f f155
* f156 = ami_0_30_h; expected 16354595.5226
quietly summarize value if role == "ami_0_30_h"
scalar f156 = r(sum)
display "ami_0_30_h = " %20.6f f156
* f157 = ami_0_30_cost; expected 1999.0333920371672
scalar f157 = f154/f156
display "ami_0_30_cost = " %20.6f f157
* f158 = ami_0_30_income; expected 12387.698610882164
scalar f158 = f155/f156
display "ami_0_30_income = " %20.6f f158
* f159 = ami_0_30_burden; expected 16.137245947209966
scalar f159 = f154/f155*100
display "ami_0_30_burden = " %20.6f f159
* f160 = ami_0_30_states; expected 51.0
quietly summarize value if role == "ami_0_30_h"
scalar f160 = r(N)
display "ami_0_30_states = " %20.6f f160
* f161 = ami_30_60_ch; expected 46110177266.78501
quietly summarize value if role == "ami_30_60_ch"
scalar f161 = r(sum)
display "ami_30_60_ch = " %20.6f f161
* f162 = ami_30_60_ih; expected 758915652217.2302
quietly summarize value if role == "ami_30_60_ih"
scalar f162 = r(sum)
display "ami_30_60_ih = " %20.6f f162
* f163 = ami_30_60_h; expected 20994314.6676
quietly summarize value if role == "ami_30_60_h"
scalar f163 = r(sum)
display "ami_30_60_h = " %20.6f f163
* f164 = ami_30_60_cost; expected 2196.3173362332086
scalar f164 = f161/f163
display "ami_30_60_cost = " %20.6f f164
* f165 = ami_30_60_income; expected 36148.62710371993
scalar f165 = f162/f163
display "ami_30_60_income = " %20.6f f165
* f166 = ami_30_60_burden; expected 6.075797373801765
scalar f166 = f161/f162*100
display "ami_30_60_burden = " %20.6f f166
* f167 = ami_30_60_states; expected 51.0
quietly summarize value if role == "ami_30_60_h"
scalar f167 = r(N)
display "ami_30_60_states = " %20.6f f167
* f168 = ami_60_80_ch; expected 30860531356.286304
quietly summarize value if role == "ami_60_80_ch"
scalar f168 = r(sum)
display "ami_60_80_ch = " %20.6f f168
* f169 = ami_60_80_ih; expected 752774073620.8196
quietly summarize value if role == "ami_60_80_ih"
scalar f169 = r(sum)
display "ami_60_80_ih = " %20.6f f169
* f170 = ami_60_80_h; expected 13388893.7666
quietly summarize value if role == "ami_60_80_h"
scalar f170 = r(sum)
display "ami_60_80_h = " %20.6f f170
* f171 = ami_60_80_cost; expected 2304.935112210027
scalar f171 = f168/f170
display "ami_60_80_cost = " %20.6f f171
* f172 = ami_60_80_income; expected 56223.7692481132
scalar f172 = f169/f170
display "ami_60_80_income = " %20.6f f172
* f173 = ami_60_80_burden; expected 4.09957415348381
scalar f173 = f168/f169*100
display "ami_60_80_burden = " %20.6f f173
* f174 = ami_60_80_states; expected 51.0
quietly summarize value if role == "ami_60_80_h"
scalar f174 = r(N)
display "ami_60_80_states = " %20.6f f174
* f175 = ami_80_100_ch; expected 30619471301.06808
quietly summarize value if role == "ami_80_100_ch"
scalar f175 = r(sum)
display "ami_80_100_ch = " %20.6f f175
* f176 = ami_80_100_ih; expected 973614477917.9603
quietly summarize value if role == "ami_80_100_ih"
scalar f176 = r(sum)
display "ami_80_100_ih = " %20.6f f176
* f177 = ami_80_100_h; expected 12699422.2767
quietly summarize value if role == "ami_80_100_h"
scalar f177 = r(sum)
display "ami_80_100_h = " %20.6f f177
* f178 = ami_80_100_cost; expected 2411.0916728272373
scalar f178 = f175/f177
display "ami_80_100_cost = " %20.6f f178
* f179 = ami_80_100_income; expected 76666.04485656637
scalar f179 = f176/f177
display "ami_80_100_income = " %20.6f f179
* f180 = ami_80_100_burden; expected 3.1449276890938105
scalar f180 = f175/f176*100
display "ami_80_100_burden = " %20.6f f180
* f181 = ami_80_100_states; expected 51.0
quietly summarize value if role == "ami_80_100_h"
scalar f181 = r(N)
display "ami_80_100_states = " %20.6f f181
* f182 = ami_100_150_ch; expected 74307199347.0066
quietly summarize value if role == "ami_100_150_ch"
scalar f182 = r(sum)
display "ami_100_150_ch = " %20.6f f182
* f183 = ami_100_150_ih; expected 3583494580168.857
quietly summarize value if role == "ami_100_150_ih"
scalar f183 = r(sum)
display "ami_100_150_ih = " %20.6f f183
* f184 = ami_100_150_h; expected 27769593.6085
quietly summarize value if role == "ami_100_150_h"
scalar f184 = r(sum)
display "ami_100_150_h = " %20.6f f184
* f185 = ami_100_150_cost; expected 2675.8475617108743
scalar f185 = f182/f184
display "ami_100_150_cost = " %20.6f f185
* f186 = ami_100_150_income; expected 129043.8250803924
scalar f186 = f183/f184
display "ami_100_150_income = " %20.6f f186
* f187 = ami_100_150_burden; expected 2.0735959741148875
scalar f187 = f182/f183*100
display "ami_100_150_burden = " %20.6f f187
* f188 = ami_100_150_states; expected 51.0
quietly summarize value if role == "ami_100_150_h"
scalar f188 = r(N)
display "ami_100_150_states = " %20.6f f188
* f189 = ami_150_up_ch; expected 98535632524.55429
quietly summarize value if role == "ami_150_up_ch"
scalar f189 = r(sum)
display "ami_150_up_ch = " %20.6f f189
* f190 = ami_150_up_ih; expected 7242104078823.996
quietly summarize value if role == "ami_150_up_ih"
scalar f190 = r(sum)
display "ami_150_up_ih = " %20.6f f190
* f191 = ami_150_up_h; expected 35025283.8559
quietly summarize value if role == "ami_150_up_h"
scalar f191 = r(sum)
display "ami_150_up_h = " %20.6f f191
* f192 = ami_150_up_cost; expected 2813.271490673615
scalar f192 = f189/f191
display "ami_150_up_cost = " %20.6f f192
* f193 = ami_150_up_income; expected 206767.89112171796
scalar f193 = f190/f191
display "ami_150_up_income = " %20.6f f193
* f194 = ami_150_up_burden; expected 1.3605939855610987
scalar f194 = f189/f190*100
display "ami_150_up_burden = " %20.6f f194
* f195 = ami_150_up_states; expected 51.0
quietly summarize value if role == "ami_150_up_h"
scalar f195 = r(N)
display "ami_150_up_states = " %20.6f f195
* f196 = rich_over_poor_cost; expected 1.4073159067176348
scalar f196 = f192/f157
display "rich_over_poor_cost = " %20.6f f196
* f197 = rich_minus_poor_cost; expected 814.2380986364478
scalar f197 = f192-f157
display "rich_minus_poor_cost = " %20.6f f197
* f198 = poor_over_rich_burden; expected 11.86044192349938
scalar f198 = f159/f194
display "poor_over_rich_burden = " %20.6f f198
