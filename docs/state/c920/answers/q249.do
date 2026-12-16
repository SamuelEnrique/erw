* Reprint the figures of question q249 of chain 920 from q249.csv (Stata; not run here).
* In which state does energy cost each resident the most, and in which the least?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q249.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_usd; expected 1509651500000.0
quietly summarize value if role == "US_usd"
assert r(N) == 1
scalar f1 = r(mean)
display "US_usd = " %20.6f f1
* f2 = US_pop; expected 340004000.0
quietly summarize value if role == "US_pop"
assert r(N) == 1
scalar f2 = r(mean)
display "US_pop = " %20.6f f2
* f3 = US_pp; expected 4440.099234126657
scalar f3 = f1/f2
display "US_pp = " %20.6f f3
* f4 = AK_usd; expected 8334200000.000001
quietly summarize value if role == "AK_usd"
assert r(N) == 1
scalar f4 = r(mean)
display "AK_usd = " %20.6f f4
* f5 = AK_pop; expected 737000.0
quietly summarize value if role == "AK_pop"
assert r(N) == 1
scalar f5 = r(mean)
display "AK_pop = " %20.6f f5
* f6 = AK_pp; expected 11308.276797829038
scalar f6 = f4/f5
display "AK_pp = " %20.6f f6
* f7 = AL_usd; expected 27120300000.0
quietly summarize value if role == "AL_usd"
assert r(N) == 1
scalar f7 = r(mean)
display "AL_usd = " %20.6f f7
* f8 = AL_pop; expected 5163000.0
quietly summarize value if role == "AL_pop"
assert r(N) == 1
scalar f8 = r(mean)
display "AL_pop = " %20.6f f8
* f9 = AL_pp; expected 5252.818128994771
scalar f9 = f7/f8
display "AL_pp = " %20.6f f9
* f10 = AR_usd; expected 14722400000.0
quietly summarize value if role == "AR_usd"
assert r(N) == 1
scalar f10 = r(mean)
display "AR_usd = " %20.6f f10
* f11 = AR_pop; expected 3096000.0
quietly summarize value if role == "AR_pop"
assert r(N) == 1
scalar f11 = r(mean)
display "AR_pop = " %20.6f f11
* f12 = AR_pp; expected 4755.297157622739
scalar f12 = f10/f11
display "AR_pp = " %20.6f f12
* f13 = AZ_usd; expected 30963800000.0
quietly summarize value if role == "AZ_usd"
assert r(N) == 1
scalar f13 = r(mean)
display "AZ_usd = " %20.6f f13
* f14 = AZ_pop; expected 7556000.0
quietly summarize value if role == "AZ_pop"
assert r(N) == 1
scalar f14 = r(mean)
display "AZ_pop = " %20.6f f14
* f15 = AZ_pp; expected 4097.908946532557
scalar f15 = f13/f14
display "AZ_pp = " %20.6f f15
* f16 = CA_usd; expected 192641800000.0
quietly summarize value if role == "CA_usd"
assert r(N) == 1
scalar f16 = r(mean)
display "CA_usd = " %20.6f f16
* f17 = CA_pop; expected 39365000.0
quietly summarize value if role == "CA_pop"
assert r(N) == 1
scalar f17 = r(mean)
display "CA_pop = " %20.6f f17
* f18 = CA_pp; expected 4893.733011558491
scalar f18 = f16/f17
display "CA_pp = " %20.6f f18
* f19 = CO_usd; expected 21963200000.0
quietly summarize value if role == "CO_usd"
assert r(N) == 1
scalar f19 = r(mean)
display "CO_usd = " %20.6f f19
* f20 = CO_pop; expected 5989000.0
quietly summarize value if role == "CO_pop"
assert r(N) == 1
scalar f20 = r(mean)
display "CO_pop = " %20.6f f20
* f21 = CO_pp; expected 3667.2566371681414
scalar f21 = f19/f20
display "CO_pp = " %20.6f f21
* f22 = CT_usd; expected 16731400000.000002
quietly summarize value if role == "CT_usd"
assert r(N) == 1
scalar f22 = r(mean)
display "CT_usd = " %20.6f f22
* f23 = CT_pop; expected 3674000.0
quietly summarize value if role == "CT_pop"
assert r(N) == 1
scalar f23 = r(mean)
display "CT_pop = " %20.6f f23
* f24 = CT_pp; expected 4554.001088731628
scalar f24 = f22/f23
display "CT_pp = " %20.6f f24
* f25 = DC_usd; expected 2589500000.0
quietly summarize value if role == "DC_usd"
assert r(N) == 1
scalar f25 = r(mean)
display "DC_usd = " %20.6f f25
* f26 = DC_pop; expected 691000.0
quietly summarize value if role == "DC_pop"
assert r(N) == 1
scalar f26 = r(mean)
display "DC_pop = " %20.6f f26
* f27 = DC_pp; expected 3747.467438494935
scalar f27 = f25/f26
display "DC_pp = " %20.6f f27
* f28 = DE_usd; expected 4387200000.0
quietly summarize value if role == "DE_usd"
assert r(N) == 1
scalar f28 = r(mean)
display "DE_usd = " %20.6f f28
* f29 = DE_pop; expected 1050000.0
quietly summarize value if role == "DE_pop"
assert r(N) == 1
scalar f29 = r(mean)
display "DE_pop = " %20.6f f29
* f30 = DE_pp; expected 4178.285714285715
scalar f30 = f28/f29
display "DE_pp = " %20.6f f30
* f31 = FL_usd; expected 81145600000.0
quietly summarize value if role == "FL_usd"
assert r(N) == 1
scalar f31 = r(mean)
display "FL_usd = " %20.6f f31
* f32 = FL_pop; expected 23266000.0
quietly summarize value if role == "FL_pop"
assert r(N) == 1
scalar f32 = r(mean)
display "FL_pop = " %20.6f f32
* f33 = FL_pp; expected 3487.733172870283
scalar f33 = f31/f32
display "FL_pp = " %20.6f f33
* f34 = GA_usd; expected 45981000000.0
quietly summarize value if role == "GA_usd"
assert r(N) == 1
scalar f34 = r(mean)
display "GA_usd = " %20.6f f34
* f35 = GA_pop; expected 11204000.0
quietly summarize value if role == "GA_pop"
assert r(N) == 1
scalar f35 = r(mean)
display "GA_pop = " %20.6f f35
* f36 = GA_pp; expected 4103.98072117101
scalar f36 = f34/f35
display "GA_pp = " %20.6f f36
* f37 = HI_usd; expected 8005400000.0
quietly summarize value if role == "HI_usd"
assert r(N) == 1
scalar f37 = r(mean)
display "HI_usd = " %20.6f f37
* f38 = HI_pop; expected 1435000.0
quietly summarize value if role == "HI_pop"
assert r(N) == 1
scalar f38 = r(mean)
display "HI_pop = " %20.6f f38
* f39 = HI_pp; expected 5578.675958188153
scalar f39 = f37/f38
display "HI_pp = " %20.6f f39
* f40 = IA_usd; expected 17709300000.0
quietly summarize value if role == "IA_usd"
assert r(N) == 1
scalar f40 = r(mean)
display "IA_usd = " %20.6f f40
* f41 = IA_pop; expected 3230000.0
quietly summarize value if role == "IA_pop"
assert r(N) == 1
scalar f41 = r(mean)
display "IA_pop = " %20.6f f41
* f42 = IA_pp; expected 5482.755417956656
scalar f42 = f40/f41
display "IA_pp = " %20.6f f42
* f43 = ID_usd; expected 8277299999.999999
quietly summarize value if role == "ID_usd"
assert r(N) == 1
scalar f43 = r(mean)
display "ID_usd = " %20.6f f43
* f44 = ID_pop; expected 2001000.0
quietly summarize value if role == "ID_pop"
assert r(N) == 1
scalar f44 = r(mean)
display "ID_pop = " %20.6f f44
* f45 = ID_pp; expected 4136.581709145426
scalar f45 = f43/f44
display "ID_pp = " %20.6f f45
* f46 = IL_usd; expected 49440300000.0
quietly summarize value if role == "IL_usd"
assert r(N) == 1
scalar f46 = r(mean)
display "IL_usd = " %20.6f f46
* f47 = IL_pop; expected 12703000.0
quietly summarize value if role == "IL_pop"
assert r(N) == 1
scalar f47 = r(mean)
display "IL_pop = " %20.6f f47
* f48 = IL_pp; expected 3892.0176336298514
scalar f48 = f46/f47
display "IL_pp = " %20.6f f48
* f49 = IN_usd; expected 32919500000.0
quietly summarize value if role == "IN_usd"
assert r(N) == 1
scalar f49 = r(mean)
display "IN_usd = " %20.6f f49
* f50 = IN_pop; expected 6935000.0
quietly summarize value if role == "IN_pop"
assert r(N) == 1
scalar f50 = r(mean)
display "IN_pop = " %20.6f f50
* f51 = IN_pp; expected 4746.863734679164
scalar f51 = f49/f50
display "IN_pp = " %20.6f f51
* f52 = KS_usd; expected 14278600000.0
quietly summarize value if role == "KS_usd"
assert r(N) == 1
scalar f52 = r(mean)
display "KS_usd = " %20.6f f52
* f53 = KS_pop; expected 2965000.0
quietly summarize value if role == "KS_pop"
assert r(N) == 1
scalar f53 = r(mean)
display "KS_pop = " %20.6f f53
* f54 = KS_pp; expected 4815.716694772344
scalar f54 = f52/f53
display "KS_pp = " %20.6f f54
* f55 = KY_usd; expected 22302100000.0
quietly summarize value if role == "KY_usd"
assert r(N) == 1
scalar f55 = r(mean)
display "KY_usd = " %20.6f f55
* f56 = KY_pop; expected 4584000.0
quietly summarize value if role == "KY_pop"
assert r(N) == 1
scalar f56 = r(mean)
display "KY_pop = " %20.6f f56
* f57 = KY_pp; expected 4865.205061082024
scalar f57 = f55/f56
display "KY_pp = " %20.6f f57
* f58 = LA_usd; expected 33616100000.0
quietly summarize value if role == "LA_usd"
assert r(N) == 1
scalar f58 = r(mean)
display "LA_usd = " %20.6f f58
* f59 = LA_pop; expected 4615000.0
quietly summarize value if role == "LA_pop"
assert r(N) == 1
scalar f59 = r(mean)
display "LA_pop = " %20.6f f59
* f60 = LA_pp; expected 7284.09534127844
scalar f60 = f58/f59
display "LA_pp = " %20.6f f60
* f61 = MA_usd; expected 31079900000.0
quietly summarize value if role == "MA_usd"
assert r(N) == 1
scalar f61 = r(mean)
display "MA_usd = " %20.6f f61
* f62 = MA_pop; expected 7139000.0
quietly summarize value if role == "MA_pop"
assert r(N) == 1
scalar f62 = r(mean)
display "MA_pop = " %20.6f f62
* f63 = MA_pp; expected 4353.536909931363
scalar f63 = f61/f62
display "MA_pp = " %20.6f f63
* f64 = MD_usd; expected 23067900000.0
quietly summarize value if role == "MD_usd"
assert r(N) == 1
scalar f64 = r(mean)
display "MD_usd = " %20.6f f64
* f65 = MD_pop; expected 6245000.0
quietly summarize value if role == "MD_pop"
assert r(N) == 1
scalar f65 = r(mean)
display "MD_pop = " %20.6f f65
* f66 = MD_pp; expected 3693.819055244195
scalar f66 = f64/f65
display "MD_pp = " %20.6f f66
* f67 = ME_usd; expected 7311100000.0
quietly summarize value if role == "ME_usd"
assert r(N) == 1
scalar f67 = r(mean)
display "ME_usd = " %20.6f f67
* f68 = ME_pop; expected 1408000.0
quietly summarize value if role == "ME_pop"
assert r(N) == 1
scalar f68 = r(mean)
display "ME_pop = " %20.6f f68
* f69 = ME_pp; expected 5192.542613636364
scalar f69 = f67/f68
display "ME_pp = " %20.6f f69
* f70 = MI_usd; expected 40286100000.0
quietly summarize value if role == "MI_usd"
assert r(N) == 1
scalar f70 = r(mean)
display "MI_usd = " %20.6f f70
* f71 = MI_pop; expected 10100000.0
quietly summarize value if role == "MI_pop"
assert r(N) == 1
scalar f71 = r(mean)
display "MI_pop = " %20.6f f71
* f72 = MI_pp; expected 3988.7227722772277
scalar f72 = f70/f71
display "MI_pp = " %20.6f f72
* f73 = MN_usd; expected 24717700000.0
quietly summarize value if role == "MN_usd"
assert r(N) == 1
scalar f73 = r(mean)
display "MN_usd = " %20.6f f73
* f74 = MN_pop; expected 5797000.0
quietly summarize value if role == "MN_pop"
assert r(N) == 1
scalar f74 = r(mean)
display "MN_pop = " %20.6f f74
* f75 = MN_pp; expected 4263.877867862688
scalar f75 = f73/f74
display "MN_pp = " %20.6f f75
* f76 = MO_usd; expected 26950000000.0
quietly summarize value if role == "MO_usd"
assert r(N) == 1
scalar f76 = r(mean)
display "MO_usd = " %20.6f f76
* f77 = MO_pop; expected 6244000.0
quietly summarize value if role == "MO_pop"
assert r(N) == 1
scalar f77 = r(mean)
display "MO_pop = " %20.6f f77
* f78 = MO_pp; expected 4316.143497757847
scalar f78 = f76/f77
display "MO_pp = " %20.6f f78
* f79 = MS_usd; expected 14886200000.0
quietly summarize value if role == "MS_usd"
assert r(N) == 1
scalar f79 = r(mean)
display "MS_usd = " %20.6f f79
* f80 = MS_pop; expected 2950000.0
quietly summarize value if role == "MS_pop"
assert r(N) == 1
scalar f80 = r(mean)
display "MS_pop = " %20.6f f80
* f81 = MS_pp; expected 5046.169491525424
scalar f81 = f79/f80
display "MS_pp = " %20.6f f81
* f82 = MT_usd; expected 5881400000.0
quietly summarize value if role == "MT_usd"
assert r(N) == 1
scalar f82 = r(mean)
display "MT_usd = " %20.6f f82
* f83 = MT_pop; expected 1138000.0
quietly summarize value if role == "MT_pop"
assert r(N) == 1
scalar f83 = r(mean)
display "MT_pop = " %20.6f f83
* f84 = MT_pp; expected 5168.189806678383
scalar f84 = f82/f83
display "MT_pp = " %20.6f f84
* f85 = NC_usd; expected 43631900000.0
quietly summarize value if role == "NC_usd"
assert r(N) == 1
scalar f85 = r(mean)
display "NC_usd = " %20.6f f85
* f86 = NC_pop; expected 11052000.0
quietly summarize value if role == "NC_pop"
assert r(N) == 1
scalar f86 = r(mean)
display "NC_pop = " %20.6f f86
* f87 = NC_pp; expected 3947.8736880202678
scalar f87 = f85/f86
display "NC_pp = " %20.6f f87
* f88 = ND_usd; expected 6850000000.0
quietly summarize value if role == "ND_usd"
assert r(N) == 1
scalar f88 = r(mean)
display "ND_usd = " %20.6f f88
* f89 = ND_pop; expected 793000.0
quietly summarize value if role == "ND_pop"
assert r(N) == 1
scalar f89 = r(mean)
display "ND_pop = " %20.6f f89
* f90 = ND_pp; expected 8638.083228247162
scalar f90 = f88/f89
display "ND_pp = " %20.6f f90
* f91 = NE_usd; expected 10480000000.0
quietly summarize value if role == "NE_usd"
assert r(N) == 1
scalar f91 = r(mean)
display "NE_usd = " %20.6f f91
* f92 = NE_pop; expected 2006000.0
quietly summarize value if role == "NE_pop"
assert r(N) == 1
scalar f92 = r(mean)
display "NE_pop = " %20.6f f92
* f93 = NE_pp; expected 5224.3270189431705
scalar f93 = f91/f92
display "NE_pp = " %20.6f f93
* f94 = NH_usd; expected 6708200000.0
quietly summarize value if role == "NH_usd"
assert r(N) == 1
scalar f94 = r(mean)
display "NH_usd = " %20.6f f94
* f95 = NH_pop; expected 1409000.0
quietly summarize value if role == "NH_pop"
assert r(N) == 1
scalar f95 = r(mean)
display "NH_pop = " %20.6f f95
* f96 = NH_pp; expected 4760.965223562811
scalar f96 = f94/f95
display "NH_pp = " %20.6f f96
* f97 = NJ_usd; expected 35976700000.0
quietly summarize value if role == "NJ_usd"
assert r(N) == 1
scalar f97 = r(mean)
display "NJ_usd = " %20.6f f97
* f98 = NJ_pop; expected 9506000.0
quietly summarize value if role == "NJ_pop"
assert r(N) == 1
scalar f98 = r(mean)
display "NJ_pop = " %20.6f f98
* f99 = NJ_pp; expected 3784.630759520303
scalar f99 = f97/f98
display "NJ_pp = " %20.6f f99
* f100 = NM_usd; expected 9511600000.0
quietly summarize value if role == "NM_usd"
assert r(N) == 1
scalar f100 = r(mean)
display "NM_usd = " %20.6f f100
* f101 = NM_pop; expected 2127000.0
quietly summarize value if role == "NM_pop"
assert r(N) == 1
scalar f101 = r(mean)
display "NM_pop = " %20.6f f101
* f102 = NM_pp; expected 4471.838269863658
scalar f102 = f100/f101
display "NM_pp = " %20.6f f102
* f103 = NV_usd; expected 14557900000.0
quietly summarize value if role == "NV_usd"
assert r(N) == 1
scalar f103 = r(mean)
display "NV_usd = " %20.6f f103
* f104 = NV_pop; expected 3254000.0
quietly summarize value if role == "NV_pop"
assert r(N) == 1
scalar f104 = r(mean)
display "NV_pop = " %20.6f f104
* f105 = NV_pp; expected 4473.847572218808
scalar f105 = f103/f104
display "NV_pp = " %20.6f f105
* f106 = NY_usd; expected 71851300000.0
quietly summarize value if role == "NY_usd"
assert r(N) == 1
scalar f106 = r(mean)
display "NY_usd = " %20.6f f106
* f107 = NY_pop; expected 20001000.0
quietly summarize value if role == "NY_pop"
assert r(N) == 1
scalar f107 = r(mean)
display "NY_pop = " %20.6f f107
* f108 = NY_pp; expected 3592.3853807309633
scalar f108 = f106/f107
display "NY_pp = " %20.6f f108
* f109 = OH_usd; expected 50803800000.0
quietly summarize value if role == "OH_usd"
assert r(N) == 1
scalar f109 = r(mean)
display "OH_usd = " %20.6f f109
* f110 = OH_pop; expected 11861000.0
quietly summarize value if role == "OH_pop"
assert r(N) == 1
scalar f110 = r(mean)
display "OH_pop = " %20.6f f110
* f111 = OH_pp; expected 4283.2644802293225
scalar f111 = f109/f110
display "OH_pp = " %20.6f f111
* f112 = OK_usd; expected 20129700000.0
quietly summarize value if role == "OK_usd"
assert r(N) == 1
scalar f112 = r(mean)
display "OK_usd = " %20.6f f112
* f113 = OK_pop; expected 4098000.0
quietly summarize value if role == "OK_pop"
assert r(N) == 1
scalar f113 = r(mean)
display "OK_pop = " %20.6f f113
* f114 = OK_pp; expected 4912.07906295754
scalar f114 = f112/f113
display "OK_pp = " %20.6f f114
* f115 = OR_usd; expected 18935400000.0
quietly summarize value if role == "OR_usd"
assert r(N) == 1
scalar f115 = r(mean)
display "OR_usd = " %20.6f f115
* f116 = OR_pop; expected 4265000.0
quietly summarize value if role == "OR_pop"
assert r(N) == 1
scalar f116 = r(mean)
display "OR_pop = " %20.6f f116
* f117 = OR_pp; expected 4439.718640093786
scalar f117 = f115/f116
display "OR_pp = " %20.6f f117
* f118 = PA_usd; expected 53720900000.0
quietly summarize value if role == "PA_usd"
assert r(N) == 1
scalar f118 = r(mean)
display "PA_usd = " %20.6f f118
* f119 = PA_pop; expected 13046000.0
quietly summarize value if role == "PA_pop"
assert r(N) == 1
scalar f119 = r(mean)
display "PA_pop = " %20.6f f119
* f120 = PA_pp; expected 4117.806224130001
scalar f120 = f118/f119
display "PA_pp = " %20.6f f120
* f121 = RI_usd; expected 4752100000.0
quietly summarize value if role == "RI_usd"
assert r(N) == 1
scalar f121 = r(mean)
display "RI_usd = " %20.6f f121
* f122 = RI_pop; expected 1110000.0
quietly summarize value if role == "RI_pop"
assert r(N) == 1
scalar f122 = r(mean)
display "RI_pop = " %20.6f f122
* f123 = RI_pp; expected 4281.171171171171
scalar f123 = f121/f122
display "RI_pp = " %20.6f f123
* f124 = SC_usd; expected 23757300000.0
quietly summarize value if role == "SC_usd"
assert r(N) == 1
scalar f124 = r(mean)
display "SC_usd = " %20.6f f124
* f125 = SC_pop; expected 5490000.0
quietly summarize value if role == "SC_pop"
assert r(N) == 1
scalar f125 = r(mean)
display "SC_pop = " %20.6f f125
* f126 = SC_pp; expected 4327.377049180328
scalar f126 = f124/f125
display "SC_pp = " %20.6f f126
* f127 = SD_usd; expected 4953500000.0
quietly summarize value if role == "SD_usd"
assert r(N) == 1
scalar f127 = r(mean)
display "SD_usd = " %20.6f f127
* f128 = SD_pop; expected 927000.0
quietly summarize value if role == "SD_pop"
assert r(N) == 1
scalar f128 = r(mean)
display "SD_pop = " %20.6f f128
* f129 = SD_pp; expected 5343.581445523193
scalar f129 = f127/f128
display "SD_pp = " %20.6f f129
* f130 = TN_usd; expected 30862700000.0
quietly summarize value if role == "TN_usd"
assert r(N) == 1
scalar f130 = r(mean)
display "TN_usd = " %20.6f f130
* f131 = TN_pop; expected 7251000.0
quietly summarize value if role == "TN_pop"
assert r(N) == 1
scalar f131 = r(mean)
display "TN_pop = " %20.6f f131
* f132 = TN_pp; expected 4256.337056957661
scalar f132 = f130/f131
display "TN_pp = " %20.6f f132
* f133 = TX_usd; expected 169409000000.0
quietly summarize value if role == "TX_usd"
assert r(N) == 1
scalar f133 = r(mean)
display "TX_usd = " %20.6f f133
* f134 = TX_pop; expected 31319000.0
quietly summarize value if role == "TX_pop"
assert r(N) == 1
scalar f134 = r(mean)
display "TX_pop = " %20.6f f134
* f135 = TX_pp; expected 5409.144608703981
scalar f135 = f133/f134
display "TX_pp = " %20.6f f135
* f136 = UT_usd; expected 13423600000.0
quietly summarize value if role == "UT_usd"
assert r(N) == 1
scalar f136 = r(mean)
display "UT_usd = " %20.6f f136
* f137 = UT_pop; expected 3503000.0
quietly summarize value if role == "UT_pop"
assert r(N) == 1
scalar f137 = r(mean)
display "UT_pop = " %20.6f f137
* f138 = UT_pp; expected 3832.0296888381386
scalar f138 = f136/f137
display "UT_pp = " %20.6f f138
* f139 = VA_usd; expected 38217500000.0
quietly summarize value if role == "VA_usd"
assert r(N) == 1
scalar f139 = r(mean)
display "VA_usd = " %20.6f f139
* f140 = VA_pop; expected 8820000.0
quietly summarize value if role == "VA_pop"
assert r(N) == 1
scalar f140 = r(mean)
display "VA_pop = " %20.6f f140
* f141 = VA_pp; expected 4333.049886621316
scalar f141 = f139/f140
display "VA_pp = " %20.6f f141
* f142 = VT_usd; expected 3096600000.0
quietly summarize value if role == "VT_usd"
assert r(N) == 1
scalar f142 = r(mean)
display "VT_usd = " %20.6f f142
* f143 = VT_pop; expected 647000.0
quietly summarize value if role == "VT_pop"
assert r(N) == 1
scalar f143 = r(mean)
display "VT_pop = " %20.6f f143
* f144 = VT_pp; expected 4786.0896445131375
scalar f144 = f142/f143
display "VT_pp = " %20.6f f144
* f145 = WA_usd; expected 30937200000.0
quietly summarize value if role == "WA_usd"
assert r(N) == 1
scalar f145 = r(mean)
display "WA_usd = " %20.6f f145
* f146 = WA_pop; expected 7928000.0
quietly summarize value if role == "WA_pop"
assert r(N) == 1
scalar f146 = r(mean)
display "WA_pop = " %20.6f f146
* f147 = WA_pp; expected 3902.270433905146
scalar f147 = f145/f146
display "WA_pp = " %20.6f f147
* f148 = WI_usd; expected 25129000000.0
quietly summarize value if role == "WI_usd"
assert r(N) == 1
scalar f148 = r(mean)
display "WI_usd = " %20.6f f148
* f149 = WI_pop; expected 5957000.0
quietly summarize value if role == "WI_pop"
assert r(N) == 1
scalar f149 = r(mean)
display "WI_pop = " %20.6f f149
* f150 = WI_pp; expected 4218.398522746349
scalar f150 = f148/f149
display "WI_pp = " %20.6f f150
* f151 = WV_usd; expected 9609300000.0
quietly summarize value if role == "WV_usd"
assert r(N) == 1
scalar f151 = r(mean)
display "WV_usd = " %20.6f f151
* f152 = WV_pop; expected 1767000.0
quietly summarize value if role == "WV_pop"
assert r(N) == 1
scalar f152 = r(mean)
display "WV_pop = " %20.6f f152
* f153 = WV_pp; expected 5438.200339558573
scalar f153 = f151/f152
display "WV_pp = " %20.6f f153
* f154 = WY_usd; expected 5535000000.0
quietly summarize value if role == "WY_usd"
assert r(N) == 1
scalar f154 = r(mean)
display "WY_usd = " %20.6f f154
* f155 = WY_pop; expected 587000.0
quietly summarize value if role == "WY_pop"
assert r(N) == 1
scalar f155 = r(mean)
display "WY_pop = " %20.6f f155
* f156 = WY_pp; expected 9429.301533219761
scalar f156 = f154/f155
display "WY_pp = " %20.6f f156
