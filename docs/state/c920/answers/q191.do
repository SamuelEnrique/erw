* Reprint the figures of question q191 of chain 920 from q191.csv (Stata; not run here).
* Which states get the largest share of their electricity from nuclear plants?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q191.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_a; expected 7537732.25
quietly summarize value if role == "AK_a"
scalar f1 = r(sum)
display "AK_a = " %20.6f f1
* f2 = AL_a; expected 142994795.07
quietly summarize value if role == "AL_a"
scalar f2 = r(sum)
display "AL_a = " %20.6f f2
* f3 = AL_n; expected 42672668.0
quietly summarize value if role == "AL_n"
scalar f3 = r(sum)
display "AL_n = " %20.6f f3
* f4 = AL_s; expected 29.842112769986155
scalar f4 = f3/f2*100
display "AL_s = " %20.6f f4
* f5 = AR_a; expected 68607241.02
quietly summarize value if role == "AR_a"
scalar f5 = r(sum)
display "AR_a = " %20.6f f5
* f6 = AR_n; expected 15193050.0
quietly summarize value if role == "AR_n"
scalar f6 = r(sum)
display "AR_n = " %20.6f f6
* f7 = AR_s; expected 22.144965712250414
scalar f7 = f6/f5*100
display "AR_s = " %20.6f f7
* f8 = AZ_a; expected 116470875.97
quietly summarize value if role == "AZ_a"
scalar f8 = r(sum)
display "AZ_a = " %20.6f f8
* f9 = AZ_n; expected 31321808.0
quietly summarize value if role == "AZ_n"
scalar f9 = r(sum)
display "AZ_n = " %20.6f f9
* f10 = AZ_s; expected 26.892394977837824
scalar f10 = f9/f8*100
display "AZ_s = " %20.6f f10
* f11 = CA_a; expected 205105814.24
quietly summarize value if role == "CA_a"
scalar f11 = r(sum)
display "CA_a = " %20.6f f11
* f12 = CA_n; expected 17558394.0
quietly summarize value if role == "CA_n"
scalar f12 = r(sum)
display "CA_n = " %20.6f f12
* f13 = CA_s; expected 8.560651517881613
scalar f13 = f12/f11*100
display "CA_s = " %20.6f f13
* f14 = CO_a; expected 56644901.15
quietly summarize value if role == "CO_a"
scalar f14 = r(sum)
display "CO_a = " %20.6f f14
* f15 = CT_a; expected 43773266.27
quietly summarize value if role == "CT_a"
scalar f15 = r(sum)
display "CT_a = " %20.6f f15
* f16 = CT_n; expected 16708717.0
quietly summarize value if role == "CT_n"
scalar f16 = r(sum)
display "CT_n = " %20.6f f16
* f17 = CT_s; expected 38.17105375901847
scalar f17 = f16/f15*100
display "CT_s = " %20.6f f17
* f18 = DC_a; expected 198158.72
quietly summarize value if role == "DC_a"
scalar f18 = r(sum)
display "DC_a = " %20.6f f18
* f19 = DE_a; expected 5461634.0200000005
quietly summarize value if role == "DE_a"
scalar f19 = r(sum)
display "DE_a = " %20.6f f19
* f20 = FL_a; expected 268262996.45
quietly summarize value if role == "FL_a"
scalar f20 = r(sum)
display "FL_a = " %20.6f f20
* f21 = FL_n; expected 30587612.0
quietly summarize value if role == "FL_n"
scalar f21 = r(sum)
display "FL_n = " %20.6f f21
* f22 = FL_s; expected 11.402098837623715
scalar f22 = f21/f20*100
display "FL_s = " %20.6f f22
* f23 = GA_a; expected 145688390.72
quietly summarize value if role == "GA_a"
scalar f23 = r(sum)
display "GA_a = " %20.6f f23
* f24 = GA_n; expected 51224793.0
quietly summarize value if role == "GA_n"
scalar f24 = r(sum)
display "GA_n = " %20.6f f24
* f25 = GA_s; expected 35.16051810775331
scalar f25 = f24/f23*100
display "GA_s = " %20.6f f25
* f26 = HI_a; expected 9323134.87
quietly summarize value if role == "HI_a"
scalar f26 = r(sum)
display "HI_a = " %20.6f f26
* f27 = IA_a; expected 74504731.93
quietly summarize value if role == "IA_a"
scalar f27 = r(sum)
display "IA_a = " %20.6f f27
* f28 = ID_a; expected 20285349.3
quietly summarize value if role == "ID_a"
scalar f28 = r(sum)
display "ID_a = " %20.6f f28
* f29 = IL_a; expected 191820799.09
quietly summarize value if role == "IL_a"
scalar f29 = r(sum)
display "IL_a = " %20.6f f29
* f30 = IL_n; expected 97670262.0
quietly summarize value if role == "IL_n"
scalar f30 = r(sum)
display "IL_n = " %20.6f f30
* f31 = IL_s; expected 50.91745132089367
scalar f31 = f30/f29*100
display "IL_s = " %20.6f f31
* f32 = IN_a; expected 106896527.33
quietly summarize value if role == "IN_a"
scalar f32 = r(sum)
display "IN_a = " %20.6f f32
* f33 = KS_a; expected 61984540.02
quietly summarize value if role == "KS_a"
scalar f33 = r(sum)
display "KS_a = " %20.6f f33
* f34 = KS_n; expected 9269040.0
quietly summarize value if role == "KS_n"
scalar f34 = r(sum)
display "KS_n = " %20.6f f34
* f35 = KS_s; expected 14.953793312024644
scalar f35 = f34/f33*100
display "KS_s = " %20.6f f35
* f36 = KY_a; expected 74373406.58
quietly summarize value if role == "KY_a"
scalar f36 = r(sum)
display "KY_a = " %20.6f f36
* f37 = LA_a; expected 102391851.00999999
quietly summarize value if role == "LA_a"
scalar f37 = r(sum)
display "LA_a = " %20.6f f37
* f38 = LA_n; expected 15254572.0
quietly summarize value if role == "LA_n"
scalar f38 = r(sum)
display "LA_n = " %20.6f f38
* f39 = LA_s; expected 14.89822856948858
scalar f39 = f38/f37*100
display "LA_s = " %20.6f f39
* f40 = MA_a; expected 22455567.38
quietly summarize value if role == "MA_a"
scalar f40 = r(sum)
display "MA_a = " %20.6f f40
* f41 = MD_a; expected 37605845.97
quietly summarize value if role == "MD_a"
scalar f41 = r(sum)
display "MD_a = " %20.6f f41
* f42 = MD_n; expected 14795150.0
quietly summarize value if role == "MD_n"
scalar f42 = r(sum)
display "MD_n = " %20.6f f42
* f43 = MD_s; expected 39.3426862722429
scalar f43 = f42/f41*100
display "MD_s = " %20.6f f43
* f44 = ME_a; expected 14843055.42
quietly summarize value if role == "ME_a"
scalar f44 = r(sum)
display "ME_a = " %20.6f f44
* f45 = MI_a; expected 128531694.39
quietly summarize value if role == "MI_a"
scalar f45 = r(sum)
display "MI_a = " %20.6f f45
* f46 = MI_n; expected 27533963.0
quietly summarize value if role == "MI_n"
scalar f46 = r(sum)
display "MI_n = " %20.6f f46
* f47 = MI_s; expected 21.421924865048844
scalar f47 = f46/f45*100
display "MI_s = " %20.6f f47
* f48 = MN_a; expected 58830394.84
quietly summarize value if role == "MN_a"
scalar f48 = r(sum)
display "MN_a = " %20.6f f48
* f49 = MN_n; expected 13213321.0
quietly summarize value if role == "MN_n"
scalar f49 = r(sum)
display "MN_n = " %20.6f f49
* f50 = MN_s; expected 22.460024339350497
scalar f50 = f49/f48*100
display "MN_s = " %20.6f f50
* f51 = MO_a; expected 71526875.37
quietly summarize value if role == "MO_a"
scalar f51 = r(sum)
display "MO_a = " %20.6f f51
* f52 = MO_n; expected 7116161.0
quietly summarize value if role == "MO_n"
scalar f52 = r(sum)
display "MO_n = " %20.6f f52
* f53 = MO_s; expected 9.948933129245402
scalar f53 = f52/f51*100
display "MO_s = " %20.6f f53
* f54 = MS_a; expected 78429347.65
quietly summarize value if role == "MS_a"
scalar f54 = r(sum)
display "MS_a = " %20.6f f54
* f55 = MS_n; expected 11807221.0
quietly summarize value if role == "MS_n"
scalar f55 = r(sum)
display "MS_n = " %20.6f f55
* f56 = MS_s; expected 15.054595446453389
scalar f56 = f55/f54*100
display "MS_s = " %20.6f f56
* f57 = MT_a; expected 26725203.009999998
quietly summarize value if role == "MT_a"
scalar f57 = r(sum)
display "MT_a = " %20.6f f57
* f58 = NC_a; expected 134695641.93
quietly summarize value if role == "NC_a"
scalar f58 = r(sum)
display "NC_a = " %20.6f f58
* f59 = NC_n; expected 43046739.0
quietly summarize value if role == "NC_n"
scalar f59 = r(sum)
display "NC_n = " %20.6f f59
* f60 = NC_s; expected 31.958523960538354
scalar f60 = f59/f58*100
display "NC_s = " %20.6f f60
* f61 = ND_a; expected 42873330.01
quietly summarize value if role == "ND_a"
scalar f61 = r(sum)
display "ND_a = " %20.6f f61
* f62 = NE_a; expected 39808303.87
quietly summarize value if role == "NE_a"
scalar f62 = r(sum)
display "NE_a = " %20.6f f62
* f63 = NE_n; expected 6921979.0
quietly summarize value if role == "NE_n"
scalar f63 = r(sum)
display "NE_n = " %20.6f f63
* f64 = NE_s; expected 17.38827914548875
scalar f64 = f63/f62*100
display "NE_s = " %20.6f f64
* f65 = NH_a; expected 19112245.580000002
quietly summarize value if role == "NH_a"
scalar f65 = r(sum)
display "NH_a = " %20.6f f65
* f66 = NH_n; expected 10910165.0
quietly summarize value if role == "NH_n"
scalar f66 = r(sum)
display "NH_n = " %20.6f f66
* f67 = NH_s; expected 57.08468402800839
scalar f67 = f66/f65*100
display "NH_s = " %20.6f f67
* f68 = NJ_a; expected 60963388.35
quietly summarize value if role == "NJ_a"
scalar f68 = r(sum)
display "NJ_a = " %20.6f f68
* f69 = NJ_n; expected 27917718.0
quietly summarize value if role == "NJ_n"
scalar f69 = r(sum)
display "NJ_n = " %20.6f f69
* f70 = NJ_s; expected 45.794236107284874
scalar f70 = f69/f68*100
display "NJ_s = " %20.6f f70
* f71 = NM_a; expected 39439512.81
quietly summarize value if role == "NM_a"
scalar f71 = r(sum)
display "NM_a = " %20.6f f71
* f72 = NV_a; expected 45192785.01
quietly summarize value if role == "NV_a"
scalar f72 = r(sum)
display "NV_a = " %20.6f f72
* f73 = NY_a; expected 130936043.14
quietly summarize value if role == "NY_a"
scalar f73 = r(sum)
display "NY_a = " %20.6f f73
* f74 = NY_n; expected 28407580.0
quietly summarize value if role == "NY_n"
scalar f74 = r(sum)
display "NY_n = " %20.6f f74
* f75 = NY_s; expected 21.695767886941507
scalar f75 = f74/f73*100
display "NY_s = " %20.6f f75
* f76 = OH_a; expected 145331001.56
quietly summarize value if role == "OH_a"
scalar f76 = r(sum)
display "OH_a = " %20.6f f76
* f77 = OH_n; expected 17141858.0
quietly summarize value if role == "OH_n"
scalar f77 = r(sum)
display "OH_n = " %20.6f f77
* f78 = OH_s; expected 11.795045665410193
scalar f78 = f77/f76*100
display "OH_s = " %20.6f f78
* f79 = OK_a; expected 89894620.03
quietly summarize value if role == "OK_a"
scalar f79 = r(sum)
display "OK_a = " %20.6f f79
* f80 = OR_a; expected 64282545.17
quietly summarize value if role == "OR_a"
scalar f80 = r(sum)
display "OR_a = " %20.6f f80
* f81 = PA_a; expected 245720750.91
quietly summarize value if role == "PA_a"
scalar f81 = r(sum)
display "PA_a = " %20.6f f81
* f82 = PA_n; expected 75049210.0
quietly summarize value if role == "PA_n"
scalar f82 = r(sum)
display "PA_n = " %20.6f f82
* f83 = PA_s; expected 30.542479510608462
scalar f83 = f82/f81*100
display "PA_s = " %20.6f f83
* f84 = RI_a; expected 9812010.14
quietly summarize value if role == "RI_a"
scalar f84 = r(sum)
display "RI_a = " %20.6f f84
* f85 = SC_a; expected 103942989.53999999
quietly summarize value if role == "SC_a"
scalar f85 = r(sum)
display "SC_a = " %20.6f f85
* f86 = SC_n; expected 56670524.0
quietly summarize value if role == "SC_n"
scalar f86 = r(sum)
display "SC_n = " %20.6f f86
* f87 = SC_s; expected 54.52077552396325
scalar f87 = f86/f85*100
display "SC_s = " %20.6f f87
* f88 = SD_a; expected 21865727.34
quietly summarize value if role == "SD_a"
scalar f88 = r(sum)
display "SD_a = " %20.6f f88
* f89 = TN_a; expected 75446353.13
quietly summarize value if role == "TN_a"
scalar f89 = r(sum)
display "TN_a = " %20.6f f89
* f90 = TN_n; expected 29333225.0
quietly summarize value if role == "TN_n"
scalar f90 = r(sum)
display "TN_n = " %20.6f f90
* f91 = TN_s; expected 38.87957970540544
scalar f91 = f90/f89*100
display "TN_s = " %20.6f f91
* f92 = TX_a; expected 600981979.53
quietly summarize value if role == "TX_a"
scalar f92 = r(sum)
display "TX_a = " %20.6f f92
* f93 = TX_n; expected 41840814.0
quietly summarize value if role == "TX_n"
scalar f93 = r(sum)
display "TX_n = " %20.6f f93
* f94 = TX_s; expected 6.962074642025332
scalar f94 = f93/f92*100
display "TX_s = " %20.6f f94
* f95 = UT_a; expected 38144054.78
quietly summarize value if role == "UT_a"
scalar f95 = r(sum)
display "UT_a = " %20.6f f95
* f96 = VA_a; expected 106388642.5
quietly summarize value if role == "VA_a"
scalar f96 = r(sum)
display "VA_a = " %20.6f f96
* f97 = VA_n; expected 28214205.0
quietly summarize value if role == "VA_n"
scalar f97 = r(sum)
display "VA_n = " %20.6f f97
* f98 = VA_s; expected 26.519940791612225
scalar f98 = f97/f96*100
display "VA_s = " %20.6f f98
* f99 = VT_a; expected 2033030.3699999999
quietly summarize value if role == "VT_a"
scalar f99 = r(sum)
display "VT_a = " %20.6f f99
* f100 = WA_a; expected 101670382.0
quietly summarize value if role == "WA_a"
scalar f100 = r(sum)
display "WA_a = " %20.6f f100
* f101 = WA_n; expected 7748114.0
quietly summarize value if role == "WA_n"
scalar f101 = r(sum)
display "WA_n = " %20.6f f101
* f102 = WA_s; expected 7.620817240560776
scalar f102 = f101/f100*100
display "WA_s = " %20.6f f102
* f103 = WI_a; expected 66253086.199999996
quietly summarize value if role == "WI_a"
scalar f103 = r(sum)
display "WI_a = " %20.6f f103
* f104 = WI_n; expected 10175529.0
quietly summarize value if role == "WI_n"
scalar f104 = r(sum)
display "WI_n = " %20.6f f104
* f105 = WI_s; expected 15.35857359049336
scalar f105 = f104/f103*100
display "WI_s = " %20.6f f105
* f106 = WV_a; expected 53389455.5
quietly summarize value if role == "WV_a"
scalar f106 = r(sum)
display "WV_a = " %20.6f f106
* f107 = WY_a; expected 45576516.81
quietly summarize value if role == "WY_a"
scalar f107 = r(sum)
display "WY_a = " %20.6f f107
* f108 = US_a; expected 4425028525.98
quietly summarize value if role == "US_a"
scalar f108 = r(sum)
display "US_a = " %20.6f f108
* f109 = US_n; expected 785304392.0
quietly summarize value if role == "US_n"
scalar f109 = r(sum)
display "US_n = " %20.6f f109
* f110 = US_s; expected 17.74687750348639
scalar f110 = f109/f108*100
display "US_s = " %20.6f f110
