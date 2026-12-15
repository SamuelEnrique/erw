* Reprint the figures of question q168 of chain 920 from q168.csv (Stata; not run here).
* In how many states was a month of 2026 the month of most electricity used ever?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q168.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_max; expected 632249.46
quietly summarize value if role == "AK_m"
scalar f1 = r(max)
display "AK_max = " %20.6f f1
* f2 = AK_max_m; expected 2026-01
quietly summarize value if role == "AK_m"
levelsof label if role == "AK_m" & value == r(max), local(f2) clean
display "AK_max_m = `f2'"
* f3 = AK_n; expected 309.0
quietly summarize value if role == "AK_m"
scalar f3 = r(N)
display "AK_n = " %20.6f f3
* f4 = AL_max; expected 9505242.87
quietly summarize value if role == "AL_m"
scalar f4 = r(max)
display "AL_max = " %20.6f f4
* f5 = AL_max_m; expected 2007-08
quietly summarize value if role == "AL_m"
levelsof label if role == "AL_m" & value == r(max), local(f5) clean
display "AL_max_m = `f5'"
* f6 = AL_n; expected 309.0
quietly summarize value if role == "AL_m"
scalar f6 = r(N)
display "AL_n = " %20.6f f6
* f7 = AR_max; expected 5718432.63
quietly summarize value if role == "AR_m"
scalar f7 = r(max)
display "AR_max = " %20.6f f7
* f8 = AR_max_m; expected 2026-08
quietly summarize value if role == "AR_m"
levelsof label if role == "AR_m" & value == r(max), local(f8) clean
display "AR_max_m = `f8'"
* f9 = AR_n; expected 309.0
quietly summarize value if role == "AR_m"
scalar f9 = r(N)
display "AR_n = " %20.6f f9
* f10 = AZ_max; expected 11723019.58
quietly summarize value if role == "AZ_m"
scalar f10 = r(max)
display "AZ_max = " %20.6f f10
* f11 = AZ_max_m; expected 2026-08
quietly summarize value if role == "AZ_m"
levelsof label if role == "AZ_m" & value == r(max), local(f11) clean
display "AZ_max_m = `f11'"
* f12 = AZ_n; expected 309.0
quietly summarize value if role == "AZ_m"
scalar f12 = r(N)
display "AZ_n = " %20.6f f12
* f13 = CA_max; expected 29874598.26
quietly summarize value if role == "CA_m"
scalar f13 = r(max)
display "CA_max = " %20.6f f13
* f14 = CA_max_m; expected 2018-08
quietly summarize value if role == "CA_m"
levelsof label if role == "CA_m" & value == r(max), local(f14) clean
display "CA_max_m = `f14'"
* f15 = CA_n; expected 309.0
quietly summarize value if role == "CA_m"
scalar f15 = r(N)
display "CA_n = " %20.6f f15
* f16 = CO_max; expected 6115586.18
quietly summarize value if role == "CO_m"
scalar f16 = r(max)
display "CO_max = " %20.6f f16
* f17 = CO_max_m; expected 2026-07
quietly summarize value if role == "CO_m"
levelsof label if role == "CO_m" & value == r(max), local(f17) clean
display "CO_max_m = `f17'"
* f18 = CO_n; expected 309.0
quietly summarize value if role == "CO_m"
scalar f18 = r(N)
display "CO_n = " %20.6f f18
* f19 = CT_max; expected 3323599.17
quietly summarize value if role == "CT_m"
scalar f19 = r(max)
display "CT_max = " %20.6f f19
* f20 = CT_max_m; expected 2007-08
quietly summarize value if role == "CT_m"
levelsof label if role == "CT_m" & value == r(max), local(f20) clean
display "CT_max_m = `f20'"
* f21 = CT_n; expected 309.0
quietly summarize value if role == "CT_m"
scalar f21 = r(N)
display "CT_n = " %20.6f f21
* f22 = DC_max; expected 1250834.25
quietly summarize value if role == "DC_m"
scalar f22 = r(max)
display "DC_max = " %20.6f f22
* f23 = DC_max_m; expected 2011-07
quietly summarize value if role == "DC_m"
levelsof label if role == "DC_m" & value == r(max), local(f23) clean
display "DC_max_m = `f23'"
* f24 = DC_n; expected 309.0
quietly summarize value if role == "DC_m"
scalar f24 = r(N)
display "DC_n = " %20.6f f24
* f25 = DE_max; expected 1283959.28
quietly summarize value if role == "DE_m"
scalar f25 = r(max)
display "DE_max = " %20.6f f25
* f26 = DE_max_m; expected 2012-07
quietly summarize value if role == "DE_m"
levelsof label if role == "DE_m" & value == r(max), local(f26) clean
display "DE_max_m = `f26'"
* f27 = DE_n; expected 309.0
quietly summarize value if role == "DE_m"
scalar f27 = r(N)
display "DE_n = " %20.6f f27
* f28 = FL_max; expected 27583090.24
quietly summarize value if role == "FL_m"
scalar f28 = r(max)
display "FL_max = " %20.6f f28
* f29 = FL_max_m; expected 2026-07
quietly summarize value if role == "FL_m"
levelsof label if role == "FL_m" & value == r(max), local(f29) clean
display "FL_max_m = `f29'"
* f30 = FL_n; expected 309.0
quietly summarize value if role == "FL_m"
scalar f30 = r(N)
display "FL_n = " %20.6f f30
* f31 = GA_max; expected 16355107.16
quietly summarize value if role == "GA_m"
scalar f31 = r(max)
display "GA_max = " %20.6f f31
* f32 = GA_max_m; expected 2026-08
quietly summarize value if role == "GA_m"
levelsof label if role == "GA_m" & value == r(max), local(f32) clean
display "GA_max_m = `f32'"
* f33 = GA_n; expected 309.0
quietly summarize value if role == "GA_m"
scalar f33 = r(N)
display "GA_n = " %20.6f f33
* f34 = HI_max; expected 972049.37
quietly summarize value if role == "HI_m"
scalar f34 = r(max)
display "HI_max = " %20.6f f34
* f35 = HI_max_m; expected 2004-08
quietly summarize value if role == "HI_m"
levelsof label if role == "HI_m" & value == r(max), local(f35) clean
display "HI_max_m = `f35'"
* f36 = HI_n; expected 309.0
quietly summarize value if role == "HI_m"
scalar f36 = r(N)
display "HI_n = " %20.6f f36
* f37 = IA_max; expected 5831533.32
quietly summarize value if role == "IA_m"
scalar f37 = r(max)
display "IA_max = " %20.6f f37
* f38 = IA_max_m; expected 2026-07
quietly summarize value if role == "IA_m"
levelsof label if role == "IA_m" & value == r(max), local(f38) clean
display "IA_max_m = `f38'"
* f39 = IA_n; expected 309.0
quietly summarize value if role == "IA_m"
scalar f39 = r(N)
display "IA_n = " %20.6f f39
* f40 = ID_max; expected 3007585.36
quietly summarize value if role == "ID_m"
scalar f40 = r(max)
display "ID_max = " %20.6f f40
* f41 = ID_max_m; expected 2026-07
quietly summarize value if role == "ID_m"
levelsof label if role == "ID_m" & value == r(max), local(f41) clean
display "ID_max_m = `f41'"
* f42 = ID_n; expected 309.0
quietly summarize value if role == "ID_m"
scalar f42 = r(N)
display "ID_n = " %20.6f f42
* f43 = IL_max; expected 15636181.62
quietly summarize value if role == "IL_m"
scalar f43 = r(max)
display "IL_max = " %20.6f f43
* f44 = IL_max_m; expected 2012-07
quietly summarize value if role == "IL_m"
levelsof label if role == "IL_m" & value == r(max), local(f44) clean
display "IL_max_m = `f44'"
* f45 = IL_n; expected 309.0
quietly summarize value if role == "IL_m"
scalar f45 = r(N)
display "IL_n = " %20.6f f45
* f46 = IN_max; expected 10644456.81
quietly summarize value if role == "IN_m"
scalar f46 = r(max)
display "IN_max = " %20.6f f46
* f47 = IN_max_m; expected 2012-07
quietly summarize value if role == "IN_m"
levelsof label if role == "IN_m" & value == r(max), local(f47) clean
display "IN_max_m = `f47'"
* f48 = IN_n; expected 309.0
quietly summarize value if role == "IN_m"
scalar f48 = r(N)
display "IN_n = " %20.6f f48
* f49 = KS_max; expected 4643959.86
quietly summarize value if role == "KS_m"
scalar f49 = r(max)
display "KS_max = " %20.6f f49
* f50 = KS_max_m; expected 2026-07
quietly summarize value if role == "KS_m"
levelsof label if role == "KS_m" & value == r(max), local(f50) clean
display "KS_max_m = `f50'"
* f51 = KS_n; expected 309.0
quietly summarize value if role == "KS_m"
scalar f51 = r(N)
display "KS_n = " %20.6f f51
* f52 = KY_max; expected 8799075.86
quietly summarize value if role == "KY_m"
scalar f52 = r(max)
display "KY_max = " %20.6f f52
* f53 = KY_max_m; expected 2008-01
quietly summarize value if role == "KY_m"
levelsof label if role == "KY_m" & value == r(max), local(f53) clean
display "KY_max_m = `f53'"
* f54 = KY_n; expected 309.0
quietly summarize value if role == "KY_m"
scalar f54 = r(N)
display "KY_n = " %20.6f f54
* f55 = LA_max; expected 10190923.52
quietly summarize value if role == "LA_m"
scalar f55 = r(max)
display "LA_max = " %20.6f f55
* f56 = LA_max_m; expected 2026-08
quietly summarize value if role == "LA_m"
levelsof label if role == "LA_m" & value == r(max), local(f56) clean
display "LA_max_m = `f56'"
* f57 = LA_n; expected 309.0
quietly summarize value if role == "LA_m"
scalar f57 = r(N)
display "LA_n = " %20.6f f57
* f58 = MA_max; expected 5684133.98
quietly summarize value if role == "MA_m"
scalar f58 = r(max)
display "MA_max = " %20.6f f58
* f59 = MA_max_m; expected 2013-07
quietly summarize value if role == "MA_m"
levelsof label if role == "MA_m" & value == r(max), local(f59) clean
display "MA_max_m = `f59'"
* f60 = MA_n; expected 309.0
quietly summarize value if role == "MA_m"
scalar f60 = r(N)
display "MA_n = " %20.6f f60
* f61 = MD_max; expected 7036272.97
quietly summarize value if role == "MD_m"
scalar f61 = r(max)
display "MD_max = " %20.6f f61
* f62 = MD_max_m; expected 2002-12
quietly summarize value if role == "MD_m"
levelsof label if role == "MD_m" & value == r(max), local(f62) clean
display "MD_max_m = `f62'"
* f63 = MD_n; expected 309.0
quietly summarize value if role == "MD_m"
scalar f63 = r(N)
display "MD_n = " %20.6f f63
* f64 = ME_max; expected 1346624.57
quietly summarize value if role == "ME_m"
scalar f64 = r(max)
display "ME_max = " %20.6f f64
* f65 = ME_max_m; expected 2018-01
quietly summarize value if role == "ME_m"
levelsof label if role == "ME_m" & value == r(max), local(f65) clean
display "ME_max_m = `f65'"
* f66 = ME_n; expected 309.0
quietly summarize value if role == "ME_m"
scalar f66 = r(N)
display "ME_n = " %20.6f f66
* f67 = MI_max; expected 11002233.67
quietly summarize value if role == "MI_m"
scalar f67 = r(max)
display "MI_max = " %20.6f f67
* f68 = MI_max_m; expected 2012-07
quietly summarize value if role == "MI_m"
levelsof label if role == "MI_m" & value == r(max), local(f68) clean
display "MI_max_m = `f68'"
* f69 = MI_n; expected 309.0
quietly summarize value if role == "MI_m"
scalar f69 = r(N)
display "MI_n = " %20.6f f69
* f70 = MN_max; expected 6793567.14
quietly summarize value if role == "MN_m"
scalar f70 = r(max)
display "MN_max = " %20.6f f70
* f71 = MN_max_m; expected 2012-07
quietly summarize value if role == "MN_m"
levelsof label if role == "MN_m" & value == r(max), local(f71) clean
display "MN_max_m = `f71'"
* f72 = MN_n; expected 309.0
quietly summarize value if role == "MN_m"
scalar f72 = r(N)
display "MN_n = " %20.6f f72
* f73 = MO_max; expected 9175710.83
quietly summarize value if role == "MO_m"
scalar f73 = r(max)
display "MO_max = " %20.6f f73
* f74 = MO_max_m; expected 2012-07
quietly summarize value if role == "MO_m"
levelsof label if role == "MO_m" & value == r(max), local(f74) clean
display "MO_max_m = `f74'"
* f75 = MO_n; expected 309.0
quietly summarize value if role == "MO_m"
scalar f75 = r(N)
display "MO_n = " %20.6f f75
* f76 = MS_max; expected 5367507.02
quietly summarize value if role == "MS_m"
scalar f76 = r(max)
display "MS_max = " %20.6f f76
* f77 = MS_max_m; expected 2026-08
quietly summarize value if role == "MS_m"
levelsof label if role == "MS_m" & value == r(max), local(f77) clean
display "MS_max_m = `f77'"
* f78 = MS_n; expected 309.0
quietly summarize value if role == "MS_m"
scalar f78 = r(N)
display "MS_n = " %20.6f f78
* f79 = MT_max; expected 1548344.25
quietly summarize value if role == "MT_m"
scalar f79 = r(max)
display "MT_max = " %20.6f f79
* f80 = MT_max_m; expected 2022-12
quietly summarize value if role == "MT_m"
levelsof label if role == "MT_m" & value == r(max), local(f80) clean
display "MT_max_m = `f80'"
* f81 = MT_n; expected 309.0
quietly summarize value if role == "MT_m"
scalar f81 = r(N)
display "MT_n = " %20.6f f81
* f82 = NC_max; expected 14774183.71
quietly summarize value if role == "NC_m"
scalar f82 = r(max)
display "NC_max = " %20.6f f82
* f83 = NC_max_m; expected 2025-07
quietly summarize value if role == "NC_m"
levelsof label if role == "NC_m" & value == r(max), local(f83) clean
display "NC_max_m = `f83'"
* f84 = NC_n; expected 309.0
quietly summarize value if role == "NC_m"
scalar f84 = r(N)
display "NC_n = " %20.6f f84
* f85 = ND_max; expected 2871403.32
quietly summarize value if role == "ND_m"
scalar f85 = r(max)
display "ND_max = " %20.6f f85
* f86 = ND_max_m; expected 2025-01
quietly summarize value if role == "ND_m"
levelsof label if role == "ND_m" & value == r(max), local(f86) clean
display "ND_max_m = `f86'"
* f87 = ND_n; expected 309.0
quietly summarize value if role == "ND_m"
scalar f87 = r(N)
display "ND_n = " %20.6f f87
* f88 = NE_max; expected 4137539.3
quietly summarize value if role == "NE_m"
scalar f88 = r(max)
display "NE_max = " %20.6f f88
* f89 = NE_max_m; expected 2026-07
quietly summarize value if role == "NE_m"
levelsof label if role == "NE_m" & value == r(max), local(f89) clean
display "NE_max_m = `f89'"
* f90 = NE_n; expected 309.0
quietly summarize value if role == "NE_m"
scalar f90 = r(N)
display "NE_n = " %20.6f f90
* f91 = NH_max; expected 1142243.6
quietly summarize value if role == "NH_m"
scalar f91 = r(max)
display "NH_max = " %20.6f f91
* f92 = NH_max_m; expected 2024-07
quietly summarize value if role == "NH_m"
levelsof label if role == "NH_m" & value == r(max), local(f92) clean
display "NH_max_m = `f92'"
* f93 = NH_n; expected 309.0
quietly summarize value if role == "NH_m"
scalar f93 = r(N)
display "NH_n = " %20.6f f93
* f94 = NJ_max; expected 8912566.33
quietly summarize value if role == "NJ_m"
scalar f94 = r(max)
display "NJ_max = " %20.6f f94
* f95 = NJ_max_m; expected 2005-08
quietly summarize value if role == "NJ_m"
levelsof label if role == "NJ_m" & value == r(max), local(f95) clean
display "NJ_max_m = `f95'"
* f96 = NJ_n; expected 309.0
quietly summarize value if role == "NJ_m"
scalar f96 = r(N)
display "NJ_n = " %20.6f f96
* f97 = NM_max; expected 3461547.18
quietly summarize value if role == "NM_m"
scalar f97 = r(max)
display "NM_max = " %20.6f f97
* f98 = NM_max_m; expected 2026-08
quietly summarize value if role == "NM_m"
levelsof label if role == "NM_m" & value == r(max), local(f98) clean
display "NM_max_m = `f98'"
* f99 = NM_n; expected 309.0
quietly summarize value if role == "NM_m"
scalar f99 = r(N)
display "NM_n = " %20.6f f99
* f100 = NV_max; expected 4945301.68
quietly summarize value if role == "NV_m"
scalar f100 = r(max)
display "NV_max = " %20.6f f100
* f101 = NV_max_m; expected 2026-07
quietly summarize value if role == "NV_m"
levelsof label if role == "NV_m" & value == r(max), local(f101) clean
display "NV_max_m = `f101'"
* f102 = NV_n; expected 309.0
quietly summarize value if role == "NV_m"
scalar f102 = r(N)
display "NV_n = " %20.6f f102
* f103 = NY_max; expected 15262546.1
quietly summarize value if role == "NY_m"
scalar f103 = r(max)
display "NY_max = " %20.6f f103
* f104 = NY_max_m; expected 2016-08
quietly summarize value if role == "NY_m"
levelsof label if role == "NY_m" & value == r(max), local(f104) clean
display "NY_max_m = `f104'"
* f105 = NY_n; expected 309.0
quietly summarize value if role == "NY_m"
scalar f105 = r(N)
display "NY_n = " %20.6f f105
* f106 = OH_max; expected 16867448.63
quietly summarize value if role == "OH_m"
scalar f106 = r(max)
display "OH_max = " %20.6f f106
* f107 = OH_max_m; expected 2026-07
quietly summarize value if role == "OH_m"
levelsof label if role == "OH_m" & value == r(max), local(f107) clean
display "OH_max_m = `f107'"
* f108 = OH_n; expected 309.0
quietly summarize value if role == "OH_m"
scalar f108 = r(N)
display "OH_n = " %20.6f f108
* f109 = OK_max; expected 8133994.51
quietly summarize value if role == "OK_m"
scalar f109 = r(max)
display "OK_max = " %20.6f f109
* f110 = OK_max_m; expected 2026-08
quietly summarize value if role == "OK_m"
levelsof label if role == "OK_m" & value == r(max), local(f110) clean
display "OK_max_m = `f110'"
* f111 = OK_n; expected 309.0
quietly summarize value if role == "OK_m"
scalar f111 = r(N)
display "OK_n = " %20.6f f111
* f112 = OR_max; expected 5877260.04
quietly summarize value if role == "OR_m"
scalar f112 = r(max)
display "OR_max = " %20.6f f112
* f113 = OR_max_m; expected 2025-01
quietly summarize value if role == "OR_m"
levelsof label if role == "OR_m" & value == r(max), local(f113) clean
display "OR_max_m = `f113'"
* f114 = OR_n; expected 309.0
quietly summarize value if role == "OR_m"
scalar f114 = r(N)
display "OR_n = " %20.6f f114
* f115 = PA_max; expected 14712164.64
quietly summarize value if role == "PA_m"
scalar f115 = r(max)
display "PA_max = " %20.6f f115
* f116 = PA_max_m; expected 2011-01
quietly summarize value if role == "PA_m"
levelsof label if role == "PA_m" & value == r(max), local(f116) clean
display "PA_max_m = `f116'"
* f117 = PA_n; expected 309.0
quietly summarize value if role == "PA_m"
scalar f117 = r(N)
display "PA_n = " %20.6f f117
* f118 = RI_max; expected 902049.31
quietly summarize value if role == "RI_m"
scalar f118 = r(max)
display "RI_max = " %20.6f f118
* f119 = RI_max_m; expected 2013-07
quietly summarize value if role == "RI_m"
levelsof label if role == "RI_m" & value == r(max), local(f119) clean
display "RI_max_m = `f119'"
* f120 = RI_n; expected 309.0
quietly summarize value if role == "RI_m"
scalar f120 = r(N)
display "RI_n = " %20.6f f120
* f121 = SC_max; expected 9098757.0
quietly summarize value if role == "SC_m"
scalar f121 = r(max)
display "SC_max = " %20.6f f121
* f122 = SC_max_m; expected 2026-07
quietly summarize value if role == "SC_m"
levelsof label if role == "SC_m" & value == r(max), local(f122) clean
display "SC_max_m = `f122'"
* f123 = SC_n; expected 309.0
quietly summarize value if role == "SC_m"
scalar f123 = r(N)
display "SC_n = " %20.6f f123
* f124 = SD_max; expected 1331100.98
quietly summarize value if role == "SD_m"
scalar f124 = r(max)
display "SD_max = " %20.6f f124
* f125 = SD_max_m; expected 2026-07
quietly summarize value if role == "SD_m"
levelsof label if role == "SD_m" & value == r(max), local(f125) clean
display "SD_max_m = `f125'"
* f126 = SD_n; expected 309.0
quietly summarize value if role == "SD_m"
scalar f126 = r(N)
display "SD_n = " %20.6f f126
* f127 = TN_max; expected 10886305.51
quietly summarize value if role == "TN_m"
scalar f127 = r(max)
display "TN_max = " %20.6f f127
* f128 = TN_max_m; expected 2026-08
quietly summarize value if role == "TN_m"
levelsof label if role == "TN_m" & value == r(max), local(f128) clean
display "TN_max_m = `f128'"
* f129 = TN_n; expected 309.0
quietly summarize value if role == "TN_m"
scalar f129 = r(N)
display "TN_n = " %20.6f f129
* f130 = TX_max; expected 54795756.05
quietly summarize value if role == "TX_m"
scalar f130 = r(max)
display "TX_max = " %20.6f f130
* f131 = TX_max_m; expected 2026-08
quietly summarize value if role == "TX_m"
levelsof label if role == "TX_m" & value == r(max), local(f131) clean
display "TX_max_m = `f131'"
* f132 = TX_n; expected 309.0
quietly summarize value if role == "TX_m"
scalar f132 = r(N)
display "TX_n = " %20.6f f132
* f133 = UT_max; expected 4055371.38
quietly summarize value if role == "UT_m"
scalar f133 = r(max)
display "UT_max = " %20.6f f133
* f134 = UT_max_m; expected 2026-08
quietly summarize value if role == "UT_m"
levelsof label if role == "UT_m" & value == r(max), local(f134) clean
display "UT_max_m = `f134'"
* f135 = UT_n; expected 309.0
quietly summarize value if role == "UT_m"
scalar f135 = r(N)
display "UT_n = " %20.6f f135
* f136 = VA_max; expected 14628675.5
quietly summarize value if role == "VA_m"
scalar f136 = r(max)
display "VA_max = " %20.6f f136
* f137 = VA_max_m; expected 2026-07
quietly summarize value if role == "VA_m"
levelsof label if role == "VA_m" & value == r(max), local(f137) clean
display "VA_max_m = `f137'"
* f138 = VA_n; expected 309.0
quietly summarize value if role == "VA_m"
scalar f138 = r(N)
display "VA_n = " %20.6f f138
* f139 = VT_max; expected 545056.71
quietly summarize value if role == "VT_m"
scalar f139 = r(max)
display "VT_max = " %20.6f f139
* f140 = VT_max_m; expected 2005-01
quietly summarize value if role == "VT_m"
levelsof label if role == "VT_m" & value == r(max), local(f140) clean
display "VT_max_m = `f140'"
* f141 = VT_n; expected 309.0
quietly summarize value if role == "VT_m"
scalar f141 = r(N)
display "VT_n = " %20.6f f141
* f142 = WA_max; expected 9528262.35
quietly summarize value if role == "WA_m"
scalar f142 = r(max)
display "WA_max = " %20.6f f142
* f143 = WA_max_m; expected 2017-01
quietly summarize value if role == "WA_m"
levelsof label if role == "WA_m" & value == r(max), local(f143) clean
display "WA_max_m = `f143'"
* f144 = WA_n; expected 309.0
quietly summarize value if role == "WA_m"
scalar f144 = r(N)
display "WA_n = " %20.6f f144
* f145 = WI_max; expected 7301037.33
quietly summarize value if role == "WI_m"
scalar f145 = r(max)
display "WI_max = " %20.6f f145
* f146 = WI_max_m; expected 2026-07
quietly summarize value if role == "WI_m"
levelsof label if role == "WI_m" & value == r(max), local(f146) clean
display "WI_max_m = `f146'"
* f147 = WI_n; expected 309.0
quietly summarize value if role == "WI_m"
scalar f147 = r(N)
display "WI_n = " %20.6f f147
* f148 = WV_max; expected 3524426.87
quietly summarize value if role == "WV_m"
scalar f148 = r(max)
display "WV_max = " %20.6f f148
* f149 = WV_max_m; expected 2014-01
quietly summarize value if role == "WV_m"
levelsof label if role == "WV_m" & value == r(max), local(f149) clean
display "WV_max_m = `f149'"
* f150 = WV_n; expected 309.0
quietly summarize value if role == "WV_m"
scalar f150 = r(N)
display "WV_n = " %20.6f f150
* f151 = WY_max; expected 1618282.25
quietly summarize value if role == "WY_m"
scalar f151 = r(max)
display "WY_max = " %20.6f f151
* f152 = WY_max_m; expected 2025-01
quietly summarize value if role == "WY_m"
levelsof label if role == "WY_m" & value == r(max), local(f152) clean
display "WY_max_m = `f152'"
* f153 = WY_n; expected 309.0
quietly summarize value if role == "WY_m"
scalar f153 = r(N)
display "WY_n = " %20.6f f153
* f154 = US_max; expected 415228509.23
quietly summarize value if role == "US_m"
scalar f154 = r(max)
display "US_max = " %20.6f f154
* f155 = US_max_m; expected 2026-07
quietly summarize value if role == "US_m"
levelsof label if role == "US_m" & value == r(max), local(f155) clean
display "US_max_m = `f155'"
* f156 = US_n; expected 309.0
quietly summarize value if role == "US_m"
scalar f156 = r(N)
display "US_n = " %20.6f f156
