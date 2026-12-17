* Reprint the figures of question q253 of chain 920 from q253.csv (Stata; not run here).
* In how many states did the sun make more electricity than coal in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q253.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_COW_2025; expected 584628.77
quietly summarize value if role == "AK_COW_2025"
scalar f1 = r(sum)
display "AK_COW_2025 = " %20.6f f1
* f2 = AK_SUN_2025; expected 7604.0
quietly summarize value if role == "AK_SUN_2025"
scalar f2 = r(sum)
display "AK_SUN_2025 = " %20.6f f2
* f3 = AK_DPV_2025; expected 20210.03
quietly summarize value if role == "AK_DPV_2025"
scalar f3 = r(sum)
display "AK_DPV_2025 = " %20.6f f3
* f4 = AL_COW_2025; expected 16205377.27
quietly summarize value if role == "AL_COW_2025"
scalar f4 = r(sum)
display "AL_COW_2025 = " %20.6f f4
* f5 = AL_SUN_2025; expected 1066554.0
quietly summarize value if role == "AL_SUN_2025"
scalar f5 = r(sum)
display "AL_SUN_2025 = " %20.6f f5
* f6 = AR_COW_2025; expected 15168688.5
quietly summarize value if role == "AR_COW_2025"
scalar f6 = r(sum)
display "AR_COW_2025 = " %20.6f f6
* f7 = AR_SUN_2025; expected 3873357.74
quietly summarize value if role == "AR_SUN_2025"
scalar f7 = r(sum)
display "AR_SUN_2025 = " %20.6f f7
* f8 = AR_DPV_2025; expected 461105.6
quietly summarize value if role == "AR_DPV_2025"
scalar f8 = r(sum)
display "AR_DPV_2025 = " %20.6f f8
* f9 = AZ_COW_2025; expected 6715059.29
quietly summarize value if role == "AZ_COW_2025"
scalar f9 = r(sum)
display "AZ_COW_2025 = " %20.6f f9
* f10 = AZ_SUN_2025; expected 12420556.26
quietly summarize value if role == "AZ_SUN_2025"
scalar f10 = r(sum)
display "AZ_SUN_2025 = " %20.6f f10
* f11 = AZ_DPV_2025; expected 4496409.3
quietly summarize value if role == "AZ_DPV_2025"
scalar f11 = r(sum)
display "AZ_DPV_2025 = " %20.6f f11
* f12 = CA_COW_2025; expected 179242.02000000002
quietly summarize value if role == "CA_COW_2025"
scalar f12 = r(sum)
display "CA_COW_2025 = " %20.6f f12
* f13 = CA_SUN_2025; expected 44989443.64
quietly summarize value if role == "CA_SUN_2025"
scalar f13 = r(sum)
display "CA_SUN_2025 = " %20.6f f13
* f14 = CA_DPV_2025; expected 27202435.02
quietly summarize value if role == "CA_DPV_2025"
scalar f14 = r(sum)
display "CA_DPV_2025 = " %20.6f f14
* f15 = CO_COW_2025; expected 11655428.32
quietly summarize value if role == "CO_COW_2025"
scalar f15 = r(sum)
display "CO_COW_2025 = " %20.6f f15
* f16 = CO_SUN_2025; expected 4462434.02
quietly summarize value if role == "CO_SUN_2025"
scalar f16 = r(sum)
display "CO_SUN_2025 = " %20.6f f16
* f17 = CO_DPV_2025; expected 1745775.48
quietly summarize value if role == "CO_DPV_2025"
scalar f17 = r(sum)
display "CO_DPV_2025 = " %20.6f f17
* f18 = CT_COW_2025; expected 0.0
quietly summarize value if role == "CT_COW_2025"
scalar f18 = r(sum)
display "CT_COW_2025 = " %20.6f f18
* f19 = CT_SUN_2025; expected 547370.96
quietly summarize value if role == "CT_SUN_2025"
scalar f19 = r(sum)
display "CT_SUN_2025 = " %20.6f f19
* f20 = CT_DPV_2025; expected 1406435.51
quietly summarize value if role == "CT_DPV_2025"
scalar f20 = r(sum)
display "CT_DPV_2025 = " %20.6f f20
* f21 = DC_SUN_2025; expected 29197.0
quietly summarize value if role == "DC_SUN_2025"
scalar f21 = r(sum)
display "DC_SUN_2025 = " %20.6f f21
* f22 = DC_DPV_2025; expected 310872.42
quietly summarize value if role == "DC_DPV_2025"
scalar f22 = r(sum)
display "DC_DPV_2025 = " %20.6f f22
* f23 = DE_COW_2025; expected 252716.30000000002
quietly summarize value if role == "DE_COW_2025"
scalar f23 = r(sum)
display "DE_COW_2025 = " %20.6f f23
* f24 = DE_SUN_2025; expected 138032.2
quietly summarize value if role == "DE_SUN_2025"
scalar f24 = r(sum)
display "DE_SUN_2025 = " %20.6f f24
* f25 = DE_DPV_2025; expected 180020.8
quietly summarize value if role == "DE_DPV_2025"
scalar f25 = r(sum)
display "DE_DPV_2025 = " %20.6f f25
* f26 = FL_COW_2025; expected 7575926.0
quietly summarize value if role == "FL_COW_2025"
scalar f26 = r(sum)
display "FL_COW_2025 = " %20.6f f26
* f27 = FL_SUN_2025; expected 19341063.67
quietly summarize value if role == "FL_SUN_2025"
scalar f27 = r(sum)
display "FL_SUN_2025 = " %20.6f f27
* f28 = FL_DPV_2025; expected 4023562.2600000002
quietly summarize value if role == "FL_DPV_2025"
scalar f28 = r(sum)
display "FL_DPV_2025 = " %20.6f f28
* f29 = GA_COW_2025; expected 15600524.73
quietly summarize value if role == "GA_COW_2025"
scalar f29 = r(sum)
display "GA_COW_2025 = " %20.6f f29
* f30 = GA_SUN_2025; expected 9029704.91
quietly summarize value if role == "GA_SUN_2025"
scalar f30 = r(sum)
display "GA_SUN_2025 = " %20.6f f30
* f31 = GA_DPV_2025; expected 482131.51
quietly summarize value if role == "GA_DPV_2025"
scalar f31 = r(sum)
display "GA_DPV_2025 = " %20.6f f31
* f32 = HI_SUN_2025; expected 746373.79
quietly summarize value if role == "HI_SUN_2025"
scalar f32 = r(sum)
display "HI_SUN_2025 = " %20.6f f32
* f33 = HI_DPV_2025; expected 1273666.3399999999
quietly summarize value if role == "HI_DPV_2025"
scalar f33 = r(sum)
display "HI_DPV_2025 = " %20.6f f33
* f34 = IA_COW_2025; expected 13955230.59
quietly summarize value if role == "IA_COW_2025"
scalar f34 = r(sum)
display "IA_COW_2025 = " %20.6f f34
* f35 = IA_SUN_2025; expected 1101421.92
quietly summarize value if role == "IA_SUN_2025"
scalar f35 = r(sum)
display "IA_SUN_2025 = " %20.6f f35
* f36 = IA_DPV_2025; expected 449607.65
quietly summarize value if role == "IA_DPV_2025"
scalar f36 = r(sum)
display "IA_DPV_2025 = " %20.6f f36
* f37 = ID_COW_2025; expected 0.0
quietly summarize value if role == "ID_COW_2025"
scalar f37 = r(sum)
display "ID_COW_2025 = " %20.6f f37
* f38 = ID_SUN_2025; expected 1399068.0
quietly summarize value if role == "ID_SUN_2025"
scalar f38 = r(sum)
display "ID_SUN_2025 = " %20.6f f38
* f39 = ID_DPV_2025; expected 252869.42
quietly summarize value if role == "ID_DPV_2025"
scalar f39 = r(sum)
display "ID_DPV_2025 = " %20.6f f39
* f40 = IL_COW_2025; expected 23174720.29
quietly summarize value if role == "IL_COW_2025"
scalar f40 = r(sum)
display "IL_COW_2025 = " %20.6f f40
* f41 = IL_SUN_2025; expected 5510318.28
quietly summarize value if role == "IL_SUN_2025"
scalar f41 = r(sum)
display "IL_SUN_2025 = " %20.6f f41
* f42 = IL_DPV_2025; expected 1818191.32
quietly summarize value if role == "IL_DPV_2025"
scalar f42 = r(sum)
display "IL_DPV_2025 = " %20.6f f42
* f43 = IN_COW_2025; expected 37527220.53
quietly summarize value if role == "IN_COW_2025"
scalar f43 = r(sum)
display "IN_COW_2025 = " %20.6f f43
* f44 = IN_SUN_2025; expected 5374975.07
quietly summarize value if role == "IN_SUN_2025"
scalar f44 = r(sum)
display "IN_SUN_2025 = " %20.6f f44
* f45 = IN_DPV_2025; expected 349827.55
quietly summarize value if role == "IN_DPV_2025"
scalar f45 = r(sum)
display "IN_DPV_2025 = " %20.6f f45
* f46 = KS_COW_2025; expected 15638519.64
quietly summarize value if role == "KS_COW_2025"
scalar f46 = r(sum)
display "KS_COW_2025 = " %20.6f f46
* f47 = KS_SUN_2025; expected 327573.07
quietly summarize value if role == "KS_SUN_2025"
scalar f47 = r(sum)
display "KS_SUN_2025 = " %20.6f f47
* f48 = KS_DPV_2025; expected 158131.52
quietly summarize value if role == "KS_DPV_2025"
scalar f48 = r(sum)
display "KS_DPV_2025 = " %20.6f f48
* f49 = KY_COW_2025; expected 37363378.49
quietly summarize value if role == "KY_COW_2025"
scalar f49 = r(sum)
display "KY_COW_2025 = " %20.6f f49
* f50 = KY_SUN_2025; expected 1237879.32
quietly summarize value if role == "KY_SUN_2025"
scalar f50 = r(sum)
display "KY_SUN_2025 = " %20.6f f50
* f51 = KY_DPV_2025; expected 145500.41
quietly summarize value if role == "KY_DPV_2025"
scalar f51 = r(sum)
display "KY_DPV_2025 = " %20.6f f51
* f52 = LA_COW_2025; expected 4364280.4
quietly summarize value if role == "LA_COW_2025"
scalar f52 = r(sum)
display "LA_COW_2025 = " %20.6f f52
* f53 = LA_SUN_2025; expected 1886768.1099999999
quietly summarize value if role == "LA_SUN_2025"
scalar f53 = r(sum)
display "LA_SUN_2025 = " %20.6f f53
* f54 = LA_DPV_2025; expected 304813.08999999997
quietly summarize value if role == "LA_DPV_2025"
scalar f54 = r(sum)
display "LA_DPV_2025 = " %20.6f f54
* f55 = MA_COW_2025; expected 0.0
quietly summarize value if role == "MA_COW_2025"
scalar f55 = r(sum)
display "MA_COW_2025 = " %20.6f f55
* f56 = MA_SUN_2025; expected 1751261.15
quietly summarize value if role == "MA_SUN_2025"
scalar f56 = r(sum)
display "MA_SUN_2025 = " %20.6f f56
* f57 = MA_DPV_2025; expected 3449531.37
quietly summarize value if role == "MA_DPV_2025"
scalar f57 = r(sum)
display "MA_DPV_2025 = " %20.6f f57
* f58 = MD_COW_2025; expected 1820628.7
quietly summarize value if role == "MD_COW_2025"
scalar f58 = r(sum)
display "MD_COW_2025 = " %20.6f f58
* f59 = MD_SUN_2025; expected 1023512.1
quietly summarize value if role == "MD_SUN_2025"
scalar f59 = r(sum)
display "MD_SUN_2025 = " %20.6f f59
* f60 = MD_DPV_2025; expected 1379476.9
quietly summarize value if role == "MD_DPV_2025"
scalar f60 = r(sum)
display "MD_DPV_2025 = " %20.6f f60
* f61 = ME_COW_2025; expected 24836.9
quietly summarize value if role == "ME_COW_2025"
scalar f61 = r(sum)
display "ME_COW_2025 = " %20.6f f61
* f62 = ME_SUN_2025; expected 1248975.49
quietly summarize value if role == "ME_SUN_2025"
scalar f62 = r(sum)
display "ME_SUN_2025 = " %20.6f f62
* f63 = ME_DPV_2025; expected 1101384.4
quietly summarize value if role == "ME_DPV_2025"
scalar f63 = r(sum)
display "ME_DPV_2025 = " %20.6f f63
* f64 = MI_COW_2025; expected 22632867.43
quietly summarize value if role == "MI_COW_2025"
scalar f64 = r(sum)
display "MI_COW_2025 = " %20.6f f64
* f65 = MI_SUN_2025; expected 2326409.0
quietly summarize value if role == "MI_SUN_2025"
scalar f65 = r(sum)
display "MI_SUN_2025 = " %20.6f f65
* f66 = MI_DPV_2025; expected 349076.77999999997
quietly summarize value if role == "MI_DPV_2025"
scalar f66 = r(sum)
display "MI_DPV_2025 = " %20.6f f66
* f67 = MN_COW_2025; expected 10960118.540000001
quietly summarize value if role == "MN_COW_2025"
scalar f67 = r(sum)
display "MN_COW_2025 = " %20.6f f67
* f68 = MN_SUN_2025; expected 2513432.41
quietly summarize value if role == "MN_SUN_2025"
scalar f68 = r(sum)
display "MN_SUN_2025 = " %20.6f f68
* f69 = MN_DPV_2025; expected 398661.32
quietly summarize value if role == "MN_DPV_2025"
scalar f69 = r(sum)
display "MN_DPV_2025 = " %20.6f f69
* f70 = MO_COW_2025; expected 34982179.76
quietly summarize value if role == "MO_COW_2025"
scalar f70 = r(sum)
display "MO_COW_2025 = " %20.6f f70
* f71 = MO_SUN_2025; expected 1214235.6300000001
quietly summarize value if role == "MO_SUN_2025"
scalar f71 = r(sum)
display "MO_SUN_2025 = " %20.6f f71
* f72 = MO_DPV_2025; expected 640253.28
quietly summarize value if role == "MO_DPV_2025"
scalar f72 = r(sum)
display "MO_DPV_2025 = " %20.6f f72
* f73 = MS_COW_2025; expected 3362538.74
quietly summarize value if role == "MS_COW_2025"
scalar f73 = r(sum)
display "MS_COW_2025 = " %20.6f f73
* f74 = MS_SUN_2025; expected 2310161.0
quietly summarize value if role == "MS_SUN_2025"
scalar f74 = r(sum)
display "MS_SUN_2025 = " %20.6f f74
* f75 = MS_DPV_2025; expected 25975.239999999998
quietly summarize value if role == "MS_DPV_2025"
scalar f75 = r(sum)
display "MS_DPV_2025 = " %20.6f f75
* f76 = MT_COW_2025; expected 7074256.69
quietly summarize value if role == "MT_COW_2025"
scalar f76 = r(sum)
display "MT_COW_2025 = " %20.6f f76
* f77 = MT_SUN_2025; expected 301864.0
quietly summarize value if role == "MT_SUN_2025"
scalar f77 = r(sum)
display "MT_SUN_2025 = " %20.6f f77
* f78 = MT_DPV_2025; expected 120572.29
quietly summarize value if role == "MT_DPV_2025"
scalar f78 = r(sum)
display "MT_DPV_2025 = " %20.6f f78
* f79 = NC_COW_2025; expected 13525570.29
quietly summarize value if role == "NC_COW_2025"
scalar f79 = r(sum)
display "NC_COW_2025 = " %20.6f f79
* f80 = NC_SUN_2025; expected 9566908.61
quietly summarize value if role == "NC_SUN_2025"
scalar f80 = r(sum)
display "NC_SUN_2025 = " %20.6f f80
* f81 = NC_DPV_2025; expected 804569.54
quietly summarize value if role == "NC_DPV_2025"
scalar f81 = r(sum)
display "NC_DPV_2025 = " %20.6f f81
* f82 = ND_COW_2025; expected 16515571.09
quietly summarize value if role == "ND_COW_2025"
scalar f82 = r(sum)
display "ND_COW_2025 = " %20.6f f82
* f83 = ND_DPV_2025; expected 2803.77
quietly summarize value if role == "ND_DPV_2025"
scalar f83 = r(sum)
display "ND_DPV_2025 = " %20.6f f83
* f84 = NE_COW_2025; expected 13372372.74
quietly summarize value if role == "NE_COW_2025"
scalar f84 = r(sum)
display "NE_COW_2025 = " %20.6f f84
* f85 = NE_SUN_2025; expected 219474.61
quietly summarize value if role == "NE_SUN_2025"
scalar f85 = r(sum)
display "NE_SUN_2025 = " %20.6f f85
* f86 = NE_DPV_2025; expected 50228.95
quietly summarize value if role == "NE_DPV_2025"
scalar f86 = r(sum)
display "NE_DPV_2025 = " %20.6f f86
* f87 = NH_COW_2025; expected 239427.83
quietly summarize value if role == "NH_COW_2025"
scalar f87 = r(sum)
display "NH_COW_2025 = " %20.6f f87
* f88 = NH_SUN_2025; expected 2758.0
quietly summarize value if role == "NH_SUN_2025"
scalar f88 = r(sum)
display "NH_SUN_2025 = " %20.6f f88
* f89 = NH_DPV_2025; expected 334426.88
quietly summarize value if role == "NH_DPV_2025"
scalar f89 = r(sum)
display "NH_DPV_2025 = " %20.6f f89
* f90 = NJ_COW_2025; expected 0.0
quietly summarize value if role == "NJ_COW_2025"
scalar f90 = r(sum)
display "NJ_COW_2025 = " %20.6f f90
* f91 = NJ_SUN_2025; expected 1315012.97
quietly summarize value if role == "NJ_SUN_2025"
scalar f91 = r(sum)
display "NJ_SUN_2025 = " %20.6f f91
* f92 = NJ_DPV_2025; expected 2976292.48
quietly summarize value if role == "NJ_DPV_2025"
scalar f92 = r(sum)
display "NJ_DPV_2025 = " %20.6f f92
* f93 = NM_COW_2025; expected 5645559.04
quietly summarize value if role == "NM_COW_2025"
scalar f93 = r(sum)
display "NM_COW_2025 = " %20.6f f93
* f94 = NM_SUN_2025; expected 4890224.7
quietly summarize value if role == "NM_SUN_2025"
scalar f94 = r(sum)
display "NM_SUN_2025 = " %20.6f f94
* f95 = NM_DPV_2025; expected 654141.81
quietly summarize value if role == "NM_DPV_2025"
scalar f95 = r(sum)
display "NM_DPV_2025 = " %20.6f f95
* f96 = NV_COW_2025; expected 1958834.19
quietly summarize value if role == "NV_COW_2025"
scalar f96 = r(sum)
display "NV_COW_2025 = " %20.6f f96
* f97 = NV_SUN_2025; expected 11400813.03
quietly summarize value if role == "NV_SUN_2025"
scalar f97 = r(sum)
display "NV_SUN_2025 = " %20.6f f97
* f98 = NV_DPV_2025; expected 1772461.18
quietly summarize value if role == "NV_DPV_2025"
scalar f98 = r(sum)
display "NV_DPV_2025 = " %20.6f f98
* f99 = NY_COW_2025; expected 0.0
quietly summarize value if role == "NY_COW_2025"
scalar f99 = r(sum)
display "NY_COW_2025 = " %20.6f f99
* f100 = NY_SUN_2025; expected 3616330.09
quietly summarize value if role == "NY_SUN_2025"
scalar f100 = r(sum)
display "NY_SUN_2025 = " %20.6f f100
* f101 = NY_DPV_2025; expected 4221530.53
quietly summarize value if role == "NY_DPV_2025"
scalar f101 = r(sum)
display "NY_DPV_2025 = " %20.6f f101
* f102 = OH_COW_2025; expected 27922337.94
quietly summarize value if role == "OH_COW_2025"
scalar f102 = r(sum)
display "OH_COW_2025 = " %20.6f f102
* f103 = OH_SUN_2025; expected 6717253.97
quietly summarize value if role == "OH_SUN_2025"
scalar f103 = r(sum)
display "OH_SUN_2025 = " %20.6f f103
* f104 = OH_DPV_2025; expected 495100.19
quietly summarize value if role == "OH_DPV_2025"
scalar f104 = r(sum)
display "OH_DPV_2025 = " %20.6f f104
* f105 = OK_COW_2025; expected 7263319.02
quietly summarize value if role == "OK_COW_2025"
scalar f105 = r(sum)
display "OK_COW_2025 = " %20.6f f105
* f106 = OK_SUN_2025; expected 486753.0
quietly summarize value if role == "OK_SUN_2025"
scalar f106 = r(sum)
display "OK_SUN_2025 = " %20.6f f106
* f107 = OK_DPV_2025; expected 214144.63
quietly summarize value if role == "OK_DPV_2025"
scalar f107 = r(sum)
display "OK_DPV_2025 = " %20.6f f107
* f108 = OR_SUN_2025; expected 2327627.07
quietly summarize value if role == "OR_SUN_2025"
scalar f108 = r(sum)
display "OR_SUN_2025 = " %20.6f f108
* f109 = OR_DPV_2025; expected 619187.28
quietly summarize value if role == "OR_DPV_2025"
scalar f109 = r(sum)
display "OR_DPV_2025 = " %20.6f f109
* f110 = PA_COW_2025; expected 13553082.21
quietly summarize value if role == "PA_COW_2025"
scalar f110 = r(sum)
display "PA_COW_2025 = " %20.6f f110
* f111 = PA_SUN_2025; expected 1379373.84
quietly summarize value if role == "PA_SUN_2025"
scalar f111 = r(sum)
display "PA_SUN_2025 = " %20.6f f111
* f112 = PA_DPV_2025; expected 1189021.47
quietly summarize value if role == "PA_DPV_2025"
scalar f112 = r(sum)
display "PA_DPV_2025 = " %20.6f f112
* f113 = RI_COW_2025; expected 0.0
quietly summarize value if role == "RI_COW_2025"
scalar f113 = r(sum)
display "RI_COW_2025 = " %20.6f f113
* f114 = RI_SUN_2025; expected 570483.22
quietly summarize value if role == "RI_SUN_2025"
scalar f114 = r(sum)
display "RI_SUN_2025 = " %20.6f f114
* f115 = RI_DPV_2025; expected 253538.66
quietly summarize value if role == "RI_DPV_2025"
scalar f115 = r(sum)
display "RI_DPV_2025 = " %20.6f f115
* f116 = SC_COW_2025; expected 14302879.26
quietly summarize value if role == "SC_COW_2025"
scalar f116 = r(sum)
display "SC_COW_2025 = " %20.6f f116
* f117 = SC_SUN_2025; expected 2570249.83
quietly summarize value if role == "SC_SUN_2025"
scalar f117 = r(sum)
display "SC_SUN_2025 = " %20.6f f117
* f118 = SC_DPV_2025; expected 523525.79
quietly summarize value if role == "SC_DPV_2025"
scalar f118 = r(sum)
display "SC_DPV_2025 = " %20.6f f118
* f119 = SD_COW_2025; expected 1587260.83
quietly summarize value if role == "SD_COW_2025"
scalar f119 = r(sum)
display "SD_COW_2025 = " %20.6f f119
* f120 = SD_SUN_2025; expected 383677.0
quietly summarize value if role == "SD_SUN_2025"
scalar f120 = r(sum)
display "SD_SUN_2025 = " %20.6f f120
* f121 = SD_DPV_2025; expected 5841.349999999999
quietly summarize value if role == "SD_DPV_2025"
scalar f121 = r(sum)
display "SD_DPV_2025 = " %20.6f f121
* f122 = TN_COW_2025; expected 14576582.41
quietly summarize value if role == "TN_COW_2025"
scalar f122 = r(sum)
display "TN_COW_2025 = " %20.6f f122
* f123 = TN_SUN_2025; expected 992360.0
quietly summarize value if role == "TN_SUN_2025"
scalar f123 = r(sum)
display "TN_SUN_2025 = " %20.6f f123
* f124 = TN_DPV_2025; expected 69276.70999999999
quietly summarize value if role == "TN_DPV_2025"
scalar f124 = r(sum)
display "TN_DPV_2025 = " %20.6f f124
* f125 = TX_COW_2025; expected 52513570.07
quietly summarize value if role == "TX_COW_2025"
scalar f125 = r(sum)
display "TX_COW_2025 = " %20.6f f125
* f126 = TX_SUN_2025; expected 51385738.78
quietly summarize value if role == "TX_SUN_2025"
scalar f126 = r(sum)
display "TX_SUN_2025 = " %20.6f f126
* f127 = TX_DPV_2025; expected 4228755.8100000005
quietly summarize value if role == "TX_DPV_2025"
scalar f127 = r(sum)
display "TX_DPV_2025 = " %20.6f f127
* f128 = UT_COW_2025; expected 13921692.06
quietly summarize value if role == "UT_COW_2025"
scalar f128 = r(sum)
display "UT_COW_2025 = " %20.6f f128
* f129 = UT_SUN_2025; expected 5309517.37
quietly summarize value if role == "UT_SUN_2025"
scalar f129 = r(sum)
display "UT_SUN_2025 = " %20.6f f129
* f130 = UT_DPV_2025; expected 872749.07
quietly summarize value if role == "UT_DPV_2025"
scalar f130 = r(sum)
display "UT_DPV_2025 = " %20.6f f130
* f131 = VA_COW_2025; expected 2270031.58
quietly summarize value if role == "VA_COW_2025"
scalar f131 = r(sum)
display "VA_COW_2025 = " %20.6f f131
* f132 = VA_SUN_2025; expected 7264467.36
quietly summarize value if role == "VA_SUN_2025"
scalar f132 = r(sum)
display "VA_SUN_2025 = " %20.6f f132
* f133 = VA_DPV_2025; expected 876014.64
quietly summarize value if role == "VA_DPV_2025"
scalar f133 = r(sum)
display "VA_DPV_2025 = " %20.6f f133
* f134 = VT_SUN_2025; expected 179225.11
quietly summarize value if role == "VT_SUN_2025"
scalar f134 = r(sum)
display "VT_SUN_2025 = " %20.6f f134
* f135 = VT_DPV_2025; expected 210245.98
quietly summarize value if role == "VT_DPV_2025"
scalar f135 = r(sum)
display "VT_DPV_2025 = " %20.6f f135
* f136 = WA_COW_2025; expected 2274812.81
quietly summarize value if role == "WA_COW_2025"
scalar f136 = r(sum)
display "WA_COW_2025 = " %20.6f f136
* f137 = WA_SUN_2025; expected 556150.17
quietly summarize value if role == "WA_SUN_2025"
scalar f137 = r(sum)
display "WA_SUN_2025 = " %20.6f f137
* f138 = WA_DPV_2025; expected 622321.35
quietly summarize value if role == "WA_DPV_2025"
scalar f138 = r(sum)
display "WA_DPV_2025 = " %20.6f f138
* f139 = WI_COW_2025; expected 17970311.12
quietly summarize value if role == "WI_COW_2025"
scalar f139 = r(sum)
display "WI_COW_2025 = " %20.6f f139
* f140 = WI_SUN_2025; expected 3392015.41
quietly summarize value if role == "WI_SUN_2025"
scalar f140 = r(sum)
display "WI_SUN_2025 = " %20.6f f140
* f141 = WI_DPV_2025; expected 340885.69
quietly summarize value if role == "WI_DPV_2025"
scalar f141 = r(sum)
display "WI_DPV_2025 = " %20.6f f141
* f142 = WV_COW_2025; expected 34414125.17
quietly summarize value if role == "WV_COW_2025"
scalar f142 = r(sum)
display "WV_COW_2025 = " %20.6f f142
* f143 = WV_SUN_2025; expected 193495.0
quietly summarize value if role == "WV_SUN_2025"
scalar f143 = r(sum)
display "WV_SUN_2025 = " %20.6f f143
* f144 = WV_DPV_2025; expected 62909.9
quietly summarize value if role == "WV_DPV_2025"
scalar f144 = r(sum)
display "WV_DPV_2025 = " %20.6f f144
* f145 = WY_COW_2025; expected 19684678.88
quietly summarize value if role == "WY_COW_2025"
scalar f145 = r(sum)
display "WY_COW_2025 = " %20.6f f145
* f146 = WY_SUN_2025; expected 416318.0
quietly summarize value if role == "WY_SUN_2025"
scalar f146 = r(sum)
display "WY_SUN_2025 = " %20.6f f146
* f147 = WY_DPV_2025; expected 32611.04
quietly summarize value if role == "WY_DPV_2025"
scalar f147 = r(sum)
display "WY_DPV_2025 = " %20.6f f147
* f148 = US_COW_2025; expected 560330386.3199999
quietly summarize value if role == "US_COW_2025"
scalar f148 = r(sum)
display "US_COW_2025 = " %20.6f f148
* f149 = US_SUN_2025; expected 241315773.67
quietly summarize value if role == "US_SUN_2025"
scalar f149 = r(sum)
display "US_SUN_2025 = " %20.6f f149
* f150 = US_DPV_2025; expected 74002943.62
quietly summarize value if role == "US_DPV_2025"
scalar f150 = r(sum)
display "US_DPV_2025 = " %20.6f f150
* f151 = AK_COW_2026; expected 577092.49
quietly summarize value if role == "AK_COW_2026"
scalar f151 = r(sum)
display "AK_COW_2026 = " %20.6f f151
* f152 = AK_DPV_2026; expected 24011.57
quietly summarize value if role == "AK_DPV_2026"
scalar f152 = r(sum)
display "AK_DPV_2026 = " %20.6f f152
* f153 = AL_COW_2026; expected 15802311.33
quietly summarize value if role == "AL_COW_2026"
scalar f153 = r(sum)
display "AL_COW_2026 = " %20.6f f153
* f154 = AL_SUN_2026; expected 1496503.06
quietly summarize value if role == "AL_SUN_2026"
scalar f154 = r(sum)
display "AL_SUN_2026 = " %20.6f f154
* f155 = AR_COW_2026; expected 13681301.78
quietly summarize value if role == "AR_COW_2026"
scalar f155 = r(sum)
display "AR_COW_2026 = " %20.6f f155
* f156 = AR_SUN_2026; expected 4843712.49
quietly summarize value if role == "AR_SUN_2026"
scalar f156 = r(sum)
display "AR_SUN_2026 = " %20.6f f156
* f157 = AR_DPV_2026; expected 524520.12
quietly summarize value if role == "AR_DPV_2026"
scalar f157 = r(sum)
display "AR_DPV_2026 = " %20.6f f157
* f158 = AZ_COW_2026; expected 5853824.81
quietly summarize value if role == "AZ_COW_2026"
scalar f158 = r(sum)
display "AZ_COW_2026 = " %20.6f f158
* f159 = AZ_SUN_2026; expected 15400322.69
quietly summarize value if role == "AZ_SUN_2026"
scalar f159 = r(sum)
display "AZ_SUN_2026 = " %20.6f f159
* f160 = AZ_DPV_2026; expected 4792303.9
quietly summarize value if role == "AZ_DPV_2026"
scalar f160 = r(sum)
display "AZ_DPV_2026 = " %20.6f f160
* f161 = CA_COW_2026; expected 13728.460000000001
quietly summarize value if role == "CA_COW_2026"
scalar f161 = r(sum)
display "CA_COW_2026 = " %20.6f f161
* f162 = CA_SUN_2026; expected 46929003.14
quietly summarize value if role == "CA_SUN_2026"
scalar f162 = r(sum)
display "CA_SUN_2026 = " %20.6f f162
* f163 = CA_DPV_2026; expected 30302487.39
quietly summarize value if role == "CA_DPV_2026"
scalar f163 = r(sum)
display "CA_DPV_2026 = " %20.6f f163
* f164 = CO_COW_2026; expected 6380203.05
quietly summarize value if role == "CO_COW_2026"
scalar f164 = r(sum)
display "CO_COW_2026 = " %20.6f f164
* f165 = CO_SUN_2026; expected 5738089.84
quietly summarize value if role == "CO_SUN_2026"
scalar f165 = r(sum)
display "CO_SUN_2026 = " %20.6f f165
* f166 = CO_DPV_2026; expected 2004585.3800000001
quietly summarize value if role == "CO_DPV_2026"
scalar f166 = r(sum)
display "CO_DPV_2026 = " %20.6f f166
* f167 = CT_COW_2026; expected 0.0
quietly summarize value if role == "CT_COW_2026"
scalar f167 = r(sum)
display "CT_COW_2026 = " %20.6f f167
* f168 = CT_SUN_2026; expected 662134.3
quietly summarize value if role == "CT_SUN_2026"
scalar f168 = r(sum)
display "CT_SUN_2026 = " %20.6f f168
* f169 = CT_DPV_2026; expected 1685578.63
quietly summarize value if role == "CT_DPV_2026"
scalar f169 = r(sum)
display "CT_DPV_2026 = " %20.6f f169
* f170 = DC_SUN_2026; expected 44249.78
quietly summarize value if role == "DC_SUN_2026"
scalar f170 = r(sum)
display "DC_SUN_2026 = " %20.6f f170
* f171 = DC_DPV_2026; expected 356770.39
quietly summarize value if role == "DC_DPV_2026"
scalar f171 = r(sum)
display "DC_DPV_2026 = " %20.6f f171
* f172 = DE_COW_2026; expected 0.0
quietly summarize value if role == "DE_COW_2026"
scalar f172 = r(sum)
display "DE_COW_2026 = " %20.6f f172
* f173 = DE_SUN_2026; expected 197586.43
quietly summarize value if role == "DE_SUN_2026"
scalar f173 = r(sum)
display "DE_SUN_2026 = " %20.6f f173
* f174 = DE_DPV_2026; expected 197540.63
quietly summarize value if role == "DE_DPV_2026"
scalar f174 = r(sum)
display "DE_DPV_2026 = " %20.6f f174
* f175 = FL_COW_2026; expected 9709076.73
quietly summarize value if role == "FL_COW_2026"
scalar f175 = r(sum)
display "FL_COW_2026 = " %20.6f f175
* f176 = FL_SUN_2026; expected 21946840.55
quietly summarize value if role == "FL_SUN_2026"
scalar f176 = r(sum)
display "FL_SUN_2026 = " %20.6f f176
* f177 = FL_DPV_2026; expected 4523070.56
quietly summarize value if role == "FL_DPV_2026"
scalar f177 = r(sum)
display "FL_DPV_2026 = " %20.6f f177
* f178 = GA_COW_2026; expected 17531831.59
quietly summarize value if role == "GA_COW_2026"
scalar f178 = r(sum)
display "GA_COW_2026 = " %20.6f f178
* f179 = GA_SUN_2026; expected 9254736.8
quietly summarize value if role == "GA_SUN_2026"
scalar f179 = r(sum)
display "GA_SUN_2026 = " %20.6f f179
* f180 = GA_DPV_2026; expected 516756.19
quietly summarize value if role == "GA_DPV_2026"
scalar f180 = r(sum)
display "GA_DPV_2026 = " %20.6f f180
* f181 = HI_SUN_2026; expected 706004.3
quietly summarize value if role == "HI_SUN_2026"
scalar f181 = r(sum)
display "HI_SUN_2026 = " %20.6f f181
* f182 = HI_DPV_2026; expected 1362926.49
quietly summarize value if role == "HI_DPV_2026"
scalar f182 = r(sum)
display "HI_DPV_2026 = " %20.6f f182
* f183 = IA_COW_2026; expected 16060272.46
quietly summarize value if role == "IA_COW_2026"
scalar f183 = r(sum)
display "IA_COW_2026 = " %20.6f f183
* f184 = IA_SUN_2026; expected 1105443.26
quietly summarize value if role == "IA_SUN_2026"
scalar f184 = r(sum)
display "IA_SUN_2026 = " %20.6f f184
* f185 = IA_DPV_2026; expected 511164.13
quietly summarize value if role == "IA_DPV_2026"
scalar f185 = r(sum)
display "IA_DPV_2026 = " %20.6f f185
* f186 = ID_COW_2026; expected 0.0
quietly summarize value if role == "ID_COW_2026"
scalar f186 = r(sum)
display "ID_COW_2026 = " %20.6f f186
* f187 = ID_SUN_2026; expected 1628741.41
quietly summarize value if role == "ID_SUN_2026"
scalar f187 = r(sum)
display "ID_SUN_2026 = " %20.6f f187
* f188 = ID_DPV_2026; expected 277069.47
quietly summarize value if role == "ID_DPV_2026"
scalar f188 = r(sum)
display "ID_DPV_2026 = " %20.6f f188
* f189 = IL_COW_2026; expected 21824156.79
quietly summarize value if role == "IL_COW_2026"
scalar f189 = r(sum)
display "IL_COW_2026 = " %20.6f f189
* f190 = IL_SUN_2026; expected 8595158.22
quietly summarize value if role == "IL_SUN_2026"
scalar f190 = r(sum)
display "IL_SUN_2026 = " %20.6f f190
* f191 = IL_DPV_2026; expected 2437313.08
quietly summarize value if role == "IL_DPV_2026"
scalar f191 = r(sum)
display "IL_DPV_2026 = " %20.6f f191
* f192 = IN_COW_2026; expected 34929481.18
quietly summarize value if role == "IN_COW_2026"
scalar f192 = r(sum)
display "IN_COW_2026 = " %20.6f f192
* f193 = IN_SUN_2026; expected 7781625.399999999
quietly summarize value if role == "IN_SUN_2026"
scalar f193 = r(sum)
display "IN_SUN_2026 = " %20.6f f193
* f194 = IN_DPV_2026; expected 372803.77
quietly summarize value if role == "IN_DPV_2026"
scalar f194 = r(sum)
display "IN_DPV_2026 = " %20.6f f194
* f195 = KS_COW_2026; expected 13968072.32
quietly summarize value if role == "KS_COW_2026"
scalar f195 = r(sum)
display "KS_COW_2026 = " %20.6f f195
* f196 = KS_SUN_2026; expected 713778.47
quietly summarize value if role == "KS_SUN_2026"
scalar f196 = r(sum)
display "KS_SUN_2026 = " %20.6f f196
* f197 = KS_DPV_2026; expected 185081.38
quietly summarize value if role == "KS_DPV_2026"
scalar f197 = r(sum)
display "KS_DPV_2026 = " %20.6f f197
* f198 = KY_COW_2026; expected 34838052.56
quietly summarize value if role == "KY_COW_2026"
scalar f198 = r(sum)
display "KY_COW_2026 = " %20.6f f198
* f199 = KY_SUN_2026; expected 2028527.13
quietly summarize value if role == "KY_SUN_2026"
scalar f199 = r(sum)
display "KY_SUN_2026 = " %20.6f f199
* f200 = KY_DPV_2026; expected 160622.11000000002
quietly summarize value if role == "KY_DPV_2026"
scalar f200 = r(sum)
display "KY_DPV_2026 = " %20.6f f200
* f201 = LA_COW_2026; expected 4382000.91
quietly summarize value if role == "LA_COW_2026"
scalar f201 = r(sum)
display "LA_COW_2026 = " %20.6f f201
* f202 = LA_SUN_2026; expected 2396403.33
quietly summarize value if role == "LA_SUN_2026"
scalar f202 = r(sum)
display "LA_SUN_2026 = " %20.6f f202
* f203 = LA_DPV_2026; expected 316690.75
quietly summarize value if role == "LA_DPV_2026"
scalar f203 = r(sum)
display "LA_DPV_2026 = " %20.6f f203
* f204 = MA_COW_2026; expected 0.0
quietly summarize value if role == "MA_COW_2026"
scalar f204 = r(sum)
display "MA_COW_2026 = " %20.6f f204
* f205 = MA_SUN_2026; expected 1897455.97
quietly summarize value if role == "MA_SUN_2026"
scalar f205 = r(sum)
display "MA_SUN_2026 = " %20.6f f205
* f206 = MA_DPV_2026; expected 3779643.6999999997
quietly summarize value if role == "MA_DPV_2026"
scalar f206 = r(sum)
display "MA_DPV_2026 = " %20.6f f206
* f207 = MD_COW_2026; expected 2931892.59
quietly summarize value if role == "MD_COW_2026"
scalar f207 = r(sum)
display "MD_COW_2026 = " %20.6f f207
* f208 = MD_SUN_2026; expected 1757975.53
quietly summarize value if role == "MD_SUN_2026"
scalar f208 = r(sum)
display "MD_SUN_2026 = " %20.6f f208
* f209 = MD_DPV_2026; expected 1610257.6199999999
quietly summarize value if role == "MD_DPV_2026"
scalar f209 = r(sum)
display "MD_DPV_2026 = " %20.6f f209
* f210 = ME_COW_2026; expected 16270.64
quietly summarize value if role == "ME_COW_2026"
scalar f210 = r(sum)
display "ME_COW_2026 = " %20.6f f210
* f211 = ME_SUN_2026; expected 1341816.04
quietly summarize value if role == "ME_SUN_2026"
scalar f211 = r(sum)
display "ME_SUN_2026 = " %20.6f f211
* f212 = ME_DPV_2026; expected 1223157.81
quietly summarize value if role == "ME_DPV_2026"
scalar f212 = r(sum)
display "ME_DPV_2026 = " %20.6f f212
* f213 = MI_COW_2026; expected 16528922.45
quietly summarize value if role == "MI_COW_2026"
scalar f213 = r(sum)
display "MI_COW_2026 = " %20.6f f213
* f214 = MI_SUN_2026; expected 3932037.44
quietly summarize value if role == "MI_SUN_2026"
scalar f214 = r(sum)
display "MI_SUN_2026 = " %20.6f f214
* f215 = MI_DPV_2026; expected 413147.18
quietly summarize value if role == "MI_DPV_2026"
scalar f215 = r(sum)
display "MI_DPV_2026 = " %20.6f f215
* f216 = MN_COW_2026; expected 9448473.83
quietly summarize value if role == "MN_COW_2026"
scalar f216 = r(sum)
display "MN_COW_2026 = " %20.6f f216
* f217 = MN_SUN_2026; expected 3008979.11
quietly summarize value if role == "MN_SUN_2026"
scalar f217 = r(sum)
display "MN_SUN_2026 = " %20.6f f217
* f218 = MN_DPV_2026; expected 469077.76
quietly summarize value if role == "MN_DPV_2026"
scalar f218 = r(sum)
display "MN_DPV_2026 = " %20.6f f218
* f219 = MO_COW_2026; expected 29690912.37
quietly summarize value if role == "MO_COW_2026"
scalar f219 = r(sum)
display "MO_COW_2026 = " %20.6f f219
* f220 = MO_SUN_2026; expected 2915014.16
quietly summarize value if role == "MO_SUN_2026"
scalar f220 = r(sum)
display "MO_SUN_2026 = " %20.6f f220
* f221 = MO_DPV_2026; expected 706603.12
quietly summarize value if role == "MO_DPV_2026"
scalar f221 = r(sum)
display "MO_DPV_2026 = " %20.6f f221
* f222 = MS_COW_2026; expected 2490972.61
quietly summarize value if role == "MS_COW_2026"
scalar f222 = r(sum)
display "MS_COW_2026 = " %20.6f f222
* f223 = MS_SUN_2026; expected 2896138.02
quietly summarize value if role == "MS_SUN_2026"
scalar f223 = r(sum)
display "MS_SUN_2026 = " %20.6f f223
* f224 = MS_DPV_2026; expected 30632.73
quietly summarize value if role == "MS_DPV_2026"
scalar f224 = r(sum)
display "MS_DPV_2026 = " %20.6f f224
* f225 = MT_COW_2026; expected 5930481.17
quietly summarize value if role == "MT_COW_2026"
scalar f225 = r(sum)
display "MT_COW_2026 = " %20.6f f225
* f226 = MT_SUN_2026; expected 250739.63999999998
quietly summarize value if role == "MT_SUN_2026"
scalar f226 = r(sum)
display "MT_SUN_2026 = " %20.6f f226
* f227 = MT_DPV_2026; expected 153373.1
quietly summarize value if role == "MT_DPV_2026"
scalar f227 = r(sum)
display "MT_DPV_2026 = " %20.6f f227
* f228 = NC_COW_2026; expected 15827274.61
quietly summarize value if role == "NC_COW_2026"
scalar f228 = r(sum)
display "NC_COW_2026 = " %20.6f f228
* f229 = NC_SUN_2026; expected 10332225.47
quietly summarize value if role == "NC_SUN_2026"
scalar f229 = r(sum)
display "NC_SUN_2026 = " %20.6f f229
* f230 = NC_DPV_2026; expected 887669.19
quietly summarize value if role == "NC_DPV_2026"
scalar f230 = r(sum)
display "NC_DPV_2026 = " %20.6f f230
* f231 = ND_COW_2026; expected 17872650.32
quietly summarize value if role == "ND_COW_2026"
scalar f231 = r(sum)
display "ND_COW_2026 = " %20.6f f231
* f232 = ND_DPV_2026; expected 3418.3
quietly summarize value if role == "ND_DPV_2026"
scalar f232 = r(sum)
display "ND_DPV_2026 = " %20.6f f232
* f233 = NE_COW_2026; expected 13667576.62
quietly summarize value if role == "NE_COW_2026"
scalar f233 = r(sum)
display "NE_COW_2026 = " %20.6f f233
* f234 = NE_SUN_2026; expected 246752.74
quietly summarize value if role == "NE_SUN_2026"
scalar f234 = r(sum)
display "NE_SUN_2026 = " %20.6f f234
* f235 = NE_DPV_2026; expected 55523.01
quietly summarize value if role == "NE_DPV_2026"
scalar f235 = r(sum)
display "NE_DPV_2026 = " %20.6f f235
* f236 = NH_COW_2026; expected 0.0
quietly summarize value if role == "NH_COW_2026"
scalar f236 = r(sum)
display "NH_COW_2026 = " %20.6f f236
* f237 = NH_DPV_2026; expected 383144.63
quietly summarize value if role == "NH_DPV_2026"
scalar f237 = r(sum)
display "NH_DPV_2026 = " %20.6f f237
* f238 = NJ_COW_2026; expected 0.0
quietly summarize value if role == "NJ_COW_2026"
scalar f238 = r(sum)
display "NJ_COW_2026 = " %20.6f f238
* f239 = NJ_SUN_2026; expected 1570250.17
quietly summarize value if role == "NJ_SUN_2026"
scalar f239 = r(sum)
display "NJ_SUN_2026 = " %20.6f f239
* f240 = NJ_DPV_2026; expected 3226981.78
quietly summarize value if role == "NJ_DPV_2026"
scalar f240 = r(sum)
display "NJ_DPV_2026 = " %20.6f f240
* f241 = NM_COW_2026; expected 6942138.19
quietly summarize value if role == "NM_COW_2026"
scalar f241 = r(sum)
display "NM_COW_2026 = " %20.6f f241
* f242 = NM_SUN_2026; expected 6464531.63
quietly summarize value if role == "NM_SUN_2026"
scalar f242 = r(sum)
display "NM_SUN_2026 = " %20.6f f242
* f243 = NM_DPV_2026; expected 655827.67
quietly summarize value if role == "NM_DPV_2026"
scalar f243 = r(sum)
display "NM_DPV_2026 = " %20.6f f243
* f244 = NV_COW_2026; expected 801202.38
quietly summarize value if role == "NV_COW_2026"
scalar f244 = r(sum)
display "NV_COW_2026 = " %20.6f f244
* f245 = NV_SUN_2026; expected 11598953.51
quietly summarize value if role == "NV_SUN_2026"
scalar f245 = r(sum)
display "NV_SUN_2026 = " %20.6f f245
* f246 = NV_DPV_2026; expected 1958028.63
quietly summarize value if role == "NV_DPV_2026"
scalar f246 = r(sum)
display "NV_DPV_2026 = " %20.6f f246
* f247 = NY_COW_2026; expected 0.0
quietly summarize value if role == "NY_COW_2026"
scalar f247 = r(sum)
display "NY_COW_2026 = " %20.6f f247
* f248 = NY_SUN_2026; expected 4292421.22
quietly summarize value if role == "NY_SUN_2026"
scalar f248 = r(sum)
display "NY_SUN_2026 = " %20.6f f248
* f249 = NY_DPV_2026; expected 4814799.0
quietly summarize value if role == "NY_DPV_2026"
scalar f249 = r(sum)
display "NY_DPV_2026 = " %20.6f f249
* f250 = OH_COW_2026; expected 25570683.57
quietly summarize value if role == "OH_COW_2026"
scalar f250 = r(sum)
display "OH_COW_2026 = " %20.6f f250
* f251 = OH_SUN_2026; expected 8082002.37
quietly summarize value if role == "OH_SUN_2026"
scalar f251 = r(sum)
display "OH_SUN_2026 = " %20.6f f251
* f252 = OH_DPV_2026; expected 593402.17
quietly summarize value if role == "OH_DPV_2026"
scalar f252 = r(sum)
display "OH_DPV_2026 = " %20.6f f252
* f253 = OK_COW_2026; expected 5053157.07
quietly summarize value if role == "OK_COW_2026"
scalar f253 = r(sum)
display "OK_COW_2026 = " %20.6f f253
* f254 = OK_SUN_2026; expected 1660421.18
quietly summarize value if role == "OK_SUN_2026"
scalar f254 = r(sum)
display "OK_SUN_2026 = " %20.6f f254
* f255 = OK_DPV_2026; expected 239685.55
quietly summarize value if role == "OK_DPV_2026"
scalar f255 = r(sum)
display "OK_DPV_2026 = " %20.6f f255
* f256 = OR_SUN_2026; expected 2456710.79
quietly summarize value if role == "OR_SUN_2026"
scalar f256 = r(sum)
display "OR_SUN_2026 = " %20.6f f256
* f257 = OR_DPV_2026; expected 713821.4
quietly summarize value if role == "OR_DPV_2026"
scalar f257 = r(sum)
display "OR_DPV_2026 = " %20.6f f257
* f258 = PA_COW_2026; expected 12981566.92
quietly summarize value if role == "PA_COW_2026"
scalar f258 = r(sum)
display "PA_COW_2026 = " %20.6f f258
* f259 = PA_SUN_2026; expected 1681234.66
quietly summarize value if role == "PA_SUN_2026"
scalar f259 = r(sum)
display "PA_SUN_2026 = " %20.6f f259
* f260 = PA_DPV_2026; expected 1578975.0
quietly summarize value if role == "PA_DPV_2026"
scalar f260 = r(sum)
display "PA_DPV_2026 = " %20.6f f260
* f261 = RI_COW_2026; expected 0.0
quietly summarize value if role == "RI_COW_2026"
scalar f261 = r(sum)
display "RI_COW_2026 = " %20.6f f261
* f262 = RI_SUN_2026; expected 593525.55
quietly summarize value if role == "RI_SUN_2026"
scalar f262 = r(sum)
display "RI_SUN_2026 = " %20.6f f262
* f263 = RI_DPV_2026; expected 264429.31
quietly summarize value if role == "RI_DPV_2026"
scalar f263 = r(sum)
display "RI_DPV_2026 = " %20.6f f263
* f264 = SC_COW_2026; expected 14388846.32
quietly summarize value if role == "SC_COW_2026"
scalar f264 = r(sum)
display "SC_COW_2026 = " %20.6f f264
* f265 = SC_SUN_2026; expected 3245359.47
quietly summarize value if role == "SC_SUN_2026"
scalar f265 = r(sum)
display "SC_SUN_2026 = " %20.6f f265
* f266 = SC_DPV_2026; expected 546562.36
quietly summarize value if role == "SC_DPV_2026"
scalar f266 = r(sum)
display "SC_DPV_2026 = " %20.6f f266
* f267 = SD_COW_2026; expected 1179610.73
quietly summarize value if role == "SD_COW_2026"
scalar f267 = r(sum)
display "SD_COW_2026 = " %20.6f f267
* f268 = SD_SUN_2026; expected 384680.39
quietly summarize value if role == "SD_SUN_2026"
scalar f268 = r(sum)
display "SD_SUN_2026 = " %20.6f f268
* f269 = SD_DPV_2026; expected 5636.91
quietly summarize value if role == "SD_DPV_2026"
scalar f269 = r(sum)
display "SD_DPV_2026 = " %20.6f f269
* f270 = TN_COW_2026; expected 14651449.64
quietly summarize value if role == "TN_COW_2026"
scalar f270 = r(sum)
display "TN_COW_2026 = " %20.6f f270
* f271 = TN_SUN_2026; expected 1869044.5
quietly summarize value if role == "TN_SUN_2026"
scalar f271 = r(sum)
display "TN_SUN_2026 = " %20.6f f271
* f272 = TN_DPV_2026; expected 69095.18
quietly summarize value if role == "TN_DPV_2026"
scalar f272 = r(sum)
display "TN_DPV_2026 = " %20.6f f272
* f273 = TX_COW_2026; expected 50219721.67
quietly summarize value if role == "TX_COW_2026"
scalar f273 = r(sum)
display "TX_COW_2026 = " %20.6f f273
* f274 = TX_SUN_2026; expected 64844653.83
quietly summarize value if role == "TX_SUN_2026"
scalar f274 = r(sum)
display "TX_SUN_2026 = " %20.6f f274
* f275 = TX_DPV_2026; expected 4563385.84
quietly summarize value if role == "TX_DPV_2026"
scalar f275 = r(sum)
display "TX_DPV_2026 = " %20.6f f275
* f276 = UT_COW_2026; expected 9594045.86
quietly summarize value if role == "UT_COW_2026"
scalar f276 = r(sum)
display "UT_COW_2026 = " %20.6f f276
* f277 = UT_SUN_2026; expected 6346715.0
quietly summarize value if role == "UT_SUN_2026"
scalar f277 = r(sum)
display "UT_SUN_2026 = " %20.6f f277
* f278 = UT_DPV_2026; expected 933327.6
quietly summarize value if role == "UT_DPV_2026"
scalar f278 = r(sum)
display "UT_DPV_2026 = " %20.6f f278
* f279 = VA_COW_2026; expected 2283119.77
quietly summarize value if role == "VA_COW_2026"
scalar f279 = r(sum)
display "VA_COW_2026 = " %20.6f f279
* f280 = VA_SUN_2026; expected 8162217.93
quietly summarize value if role == "VA_SUN_2026"
scalar f280 = r(sum)
display "VA_SUN_2026 = " %20.6f f280
* f281 = VA_DPV_2026; expected 963795.13
quietly summarize value if role == "VA_DPV_2026"
scalar f281 = r(sum)
display "VA_DPV_2026 = " %20.6f f281
* f282 = VT_SUN_2026; expected 182851.73
quietly summarize value if role == "VT_SUN_2026"
scalar f282 = r(sum)
display "VT_SUN_2026 = " %20.6f f282
* f283 = VT_DPV_2026; expected 405253.03
quietly summarize value if role == "VT_DPV_2026"
scalar f283 = r(sum)
display "VT_DPV_2026 = " %20.6f f283
* f284 = WA_COW_2026; expected 7129.83
quietly summarize value if role == "WA_COW_2026"
scalar f284 = r(sum)
display "WA_COW_2026 = " %20.6f f284
* f285 = WA_SUN_2026; expected 634178.11
quietly summarize value if role == "WA_SUN_2026"
scalar f285 = r(sum)
display "WA_SUN_2026 = " %20.6f f285
* f286 = WA_DPV_2026; expected 707180.1
quietly summarize value if role == "WA_DPV_2026"
scalar f286 = r(sum)
display "WA_DPV_2026 = " %20.6f f286
* f287 = WI_COW_2026; expected 16343959.84
quietly summarize value if role == "WI_COW_2026"
scalar f287 = r(sum)
display "WI_COW_2026 = " %20.6f f287
* f288 = WI_SUN_2026; expected 3620352.06
quietly summarize value if role == "WI_SUN_2026"
scalar f288 = r(sum)
display "WI_SUN_2026 = " %20.6f f288
* f289 = WI_DPV_2026; expected 396241.59
quietly summarize value if role == "WI_DPV_2026"
scalar f289 = r(sum)
display "WI_DPV_2026 = " %20.6f f289
* f290 = WV_COW_2026; expected 37333429.31
quietly summarize value if role == "WV_COW_2026"
scalar f290 = r(sum)
display "WV_COW_2026 = " %20.6f f290
* f291 = WV_SUN_2026; expected 212121.03
quietly summarize value if role == "WV_SUN_2026"
scalar f291 = r(sum)
display "WV_SUN_2026 = " %20.6f f291
* f292 = WV_DPV_2026; expected 83266.92
quietly summarize value if role == "WV_DPV_2026"
scalar f292 = r(sum)
display "WV_DPV_2026 = " %20.6f f292
* f293 = WY_COW_2026; expected 15586834.08
quietly summarize value if role == "WY_COW_2026"
scalar f293 = r(sum)
display "WY_COW_2026 = " %20.6f f293
* f294 = WY_SUN_2026; expected 412234.0
quietly summarize value if role == "WY_SUN_2026"
scalar f294 = r(sum)
display "WY_SUN_2026 = " %20.6f f294
* f295 = WY_DPV_2026; expected 37439.12
quietly summarize value if role == "WY_DPV_2026"
scalar f295 = r(sum)
display "WY_DPV_2026 = " %20.6f f295
* f296 = US_COW_2026; expected 522893728.67
quietly summarize value if role == "US_COW_2026"
scalar f296 = r(sum)
display "US_COW_2026 = " %20.6f f296
* f297 = US_SUN_2026; expected 288377155.65999997
quietly summarize value if role == "US_SUN_2026"
scalar f297 = r(sum)
display "US_SUN_2026 = " %20.6f f297
* f298 = US_DPV_2026; expected 83051073.52
quietly summarize value if role == "US_DPV_2026"
scalar f298 = r(sum)
display "US_DPV_2026 = " %20.6f f298
