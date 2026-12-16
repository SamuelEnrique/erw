* Reprint the figures of question q255 of chain 920 from q255.csv (Stata; not run here).
* Which state burns the most coal for power, and how far has it fallen since 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q255.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_COW_2010; expected 447567.53
quietly summarize value if role == "AK_COW_2010"
scalar f1 = r(sum)
display "AK_COW_2010 = " %20.6f f1
* f2 = AL_COW_2010; expected 49616477.12
quietly summarize value if role == "AL_COW_2010"
scalar f2 = r(sum)
display "AL_COW_2010 = " %20.6f f2
* f3 = AR_COW_2010; expected 21320100.75
quietly summarize value if role == "AR_COW_2010"
scalar f3 = r(sum)
display "AR_COW_2010 = " %20.6f f3
* f4 = AZ_COW_2010; expected 32456286.21
quietly summarize value if role == "AZ_COW_2010"
scalar f4 = r(sum)
display "AZ_COW_2010 = " %20.6f f4
* f5 = CA_COW_2010; expected 1607297.47
quietly summarize value if role == "CA_COW_2010"
scalar f5 = r(sum)
display "CA_COW_2010 = " %20.6f f5
* f6 = CO_COW_2010; expected 25652753.43
quietly summarize value if role == "CO_COW_2010"
scalar f6 = r(sum)
display "CO_COW_2010 = " %20.6f f6
* f7 = CT_COW_2010; expected 2092357.82
quietly summarize value if role == "CT_COW_2010"
scalar f7 = r(sum)
display "CT_COW_2010 = " %20.6f f7
* f8 = DE_COW_2010; expected 2183431.71
quietly summarize value if role == "DE_COW_2010"
scalar f8 = r(sum)
display "DE_COW_2010 = " %20.6f f8
* f9 = FL_COW_2010; expected 45722242.75
quietly summarize value if role == "FL_COW_2010"
scalar f9 = r(sum)
display "FL_COW_2010 = " %20.6f f9
* f10 = GA_COW_2010; expected 57683078.9
quietly summarize value if role == "GA_COW_2010"
scalar f10 = r(sum)
display "GA_COW_2010 = " %20.6f f10
* f11 = HI_COW_2010; expected 1143509.42
quietly summarize value if role == "HI_COW_2010"
scalar f11 = r(sum)
display "HI_COW_2010 = " %20.6f f11
* f12 = IA_COW_2010; expected 31234029.63
quietly summarize value if role == "IA_COW_2010"
scalar f12 = r(sum)
display "IA_COW_2010 = " %20.6f f12
* f13 = ID_COW_2010; expected 58490.36
quietly summarize value if role == "ID_COW_2010"
scalar f13 = r(sum)
display "ID_COW_2010 = " %20.6f f13
* f14 = IL_COW_2010; expected 69756580.95
quietly summarize value if role == "IL_COW_2010"
scalar f14 = r(sum)
display "IL_COW_2010 = " %20.6f f14
* f15 = IN_COW_2010; expected 84929885.28999999
quietly summarize value if role == "IN_COW_2010"
scalar f15 = r(sum)
display "IN_COW_2010 = " %20.6f f15
* f16 = KS_COW_2010; expected 25183596.64
quietly summarize value if role == "KS_COW_2010"
scalar f16 = r(sum)
display "KS_COW_2010 = " %20.6f f16
* f17 = KY_COW_2010; expected 68855870.01
quietly summarize value if role == "KY_COW_2010"
scalar f17 = r(sum)
display "KY_COW_2010 = " %20.6f f17
* f18 = LA_COW_2010; expected 17677842.61
quietly summarize value if role == "LA_COW_2010"
scalar f18 = r(sum)
display "LA_COW_2010 = " %20.6f f18
* f19 = MA_COW_2010; expected 6673768.39
quietly summarize value if role == "MA_COW_2010"
scalar f19 = r(sum)
display "MA_COW_2010 = " %20.6f f19
* f20 = MD_COW_2010; expected 18550941.81
quietly summarize value if role == "MD_COW_2010"
scalar f20 = r(sum)
display "MD_COW_2010 = " %20.6f f20
* f21 = ME_COW_2010; expected 68740.46
quietly summarize value if role == "ME_COW_2010"
scalar f21 = r(sum)
display "ME_COW_2010 = " %20.6f f21
* f22 = MI_COW_2010; expected 50342890.93
quietly summarize value if role == "MI_COW_2010"
scalar f22 = r(sum)
display "MI_COW_2010 = " %20.6f f22
* f23 = MN_COW_2010; expected 21942591.85
quietly summarize value if role == "MN_COW_2010"
scalar f23 = r(sum)
display "MN_COW_2010 = " %20.6f f23
* f24 = MO_COW_2010; expected 56396036.16
quietly summarize value if role == "MO_COW_2010"
scalar f24 = r(sum)
display "MO_COW_2010 = " %20.6f f24
* f25 = MS_COW_2010; expected 10646333.39
quietly summarize value if role == "MS_COW_2010"
scalar f25 = r(sum)
display "MS_COW_2010 = " %20.6f f25
* f26 = MT_COW_2010; expected 13826207.62
quietly summarize value if role == "MT_COW_2010"
scalar f26 = r(sum)
display "MT_COW_2010 = " %20.6f f26
* f27 = NC_COW_2010; expected 55728342.19
quietly summarize value if role == "NC_COW_2010"
scalar f27 = r(sum)
display "NC_COW_2010 = " %20.6f f27
* f28 = ND_COW_2010; expected 21563947.83
quietly summarize value if role == "ND_COW_2010"
scalar f28 = r(sum)
display "ND_COW_2010 = " %20.6f f28
* f29 = NE_COW_2010; expected 17861977.63
quietly summarize value if role == "NE_COW_2010"
scalar f29 = r(sum)
display "NE_COW_2010 = " %20.6f f29
* f30 = NH_COW_2010; expected 2585185.76
quietly summarize value if role == "NH_COW_2010"
scalar f30 = r(sum)
display "NH_COW_2010 = " %20.6f f30
* f31 = NJ_COW_2010; expected 5373459.2700000005
quietly summarize value if role == "NJ_COW_2010"
scalar f31 = r(sum)
display "NJ_COW_2010 = " %20.6f f31
* f32 = NM_COW_2010; expected 18505039.57
quietly summarize value if role == "NM_COW_2010"
scalar f32 = r(sum)
display "NM_COW_2010 = " %20.6f f32
* f33 = NV_COW_2010; expected 5409089.57
quietly summarize value if role == "NV_COW_2010"
scalar f33 = r(sum)
display "NV_COW_2010 = " %20.6f f33
* f34 = NY_COW_2010; expected 10707162.8
quietly summarize value if role == "NY_COW_2010"
scalar f34 = r(sum)
display "NY_COW_2010 = " %20.6f f34
* f35 = OH_COW_2010; expected 90701828.22
quietly summarize value if role == "OH_COW_2010"
scalar f35 = r(sum)
display "OH_COW_2010 = " %20.6f f35
* f36 = OK_COW_2010; expected 24455114.82
quietly summarize value if role == "OK_COW_2010"
scalar f36 = r(sum)
display "OK_COW_2010 = " %20.6f f36
* f37 = OR_COW_2010; expected 2889463.59
quietly summarize value if role == "OR_COW_2010"
scalar f37 = r(sum)
display "OR_COW_2010 = " %20.6f f37
* f38 = PA_COW_2010; expected 83612038.43
quietly summarize value if role == "PA_COW_2010"
scalar f38 = r(sum)
display "PA_COW_2010 = " %20.6f f38
* f39 = SC_COW_2010; expected 29771808.57
quietly summarize value if role == "SC_COW_2010"
scalar f39 = r(sum)
display "SC_COW_2010 = " %20.6f f39
* f40 = SD_COW_2010; expected 2516368.42
quietly summarize value if role == "SD_COW_2010"
scalar f40 = r(sum)
display "SD_COW_2010 = " %20.6f f40
* f41 = TN_COW_2010; expected 33694438.85
quietly summarize value if role == "TN_COW_2010"
scalar f41 = r(sum)
display "TN_COW_2010 = " %20.6f f41
* f42 = TX_COW_2010; expected 113453786.41
quietly summarize value if role == "TX_COW_2010"
scalar f42 = r(sum)
display "TX_COW_2010 = " %20.6f f42
* f43 = UT_COW_2010; expected 26946648.68
quietly summarize value if role == "UT_COW_2010"
scalar f43 = r(sum)
display "UT_COW_2010 = " %20.6f f43
* f44 = VA_COW_2010; expected 20929480.16
quietly summarize value if role == "VA_COW_2010"
scalar f44 = r(sum)
display "VA_COW_2010 = " %20.6f f44
* f45 = WA_COW_2010; expected 6077164.3
quietly summarize value if role == "WA_COW_2010"
scalar f45 = r(sum)
display "WA_COW_2010 = " %20.6f f45
* f46 = WI_COW_2010; expected 30595315.35
quietly summarize value if role == "WI_COW_2010"
scalar f46 = r(sum)
display "WI_COW_2010 = " %20.6f f46
* f47 = WV_COW_2010; expected 61610987.75
quietly summarize value if role == "WV_COW_2010"
scalar f47 = r(sum)
display "WV_COW_2010 = " %20.6f f47
* f48 = WY_COW_2010; expected 31519754.72
quietly summarize value if role == "WY_COW_2010"
scalar f48 = r(sum)
display "WY_COW_2010 = " %20.6f f48
* f49 = US_COW_2010; expected 1412577311.91
quietly summarize value if role == "US_COW_2010"
scalar f49 = r(sum)
display "US_COW_2010 = " %20.6f f49
* f50 = AK_COW_2026; expected 577092.49
quietly summarize value if role == "AK_COW_2026"
scalar f50 = r(sum)
display "AK_COW_2026 = " %20.6f f50
* f51 = AL_COW_2026; expected 15802311.33
quietly summarize value if role == "AL_COW_2026"
scalar f51 = r(sum)
display "AL_COW_2026 = " %20.6f f51
* f52 = AR_COW_2026; expected 13681301.78
quietly summarize value if role == "AR_COW_2026"
scalar f52 = r(sum)
display "AR_COW_2026 = " %20.6f f52
* f53 = AZ_COW_2026; expected 5853824.81
quietly summarize value if role == "AZ_COW_2026"
scalar f53 = r(sum)
display "AZ_COW_2026 = " %20.6f f53
* f54 = CA_COW_2026; expected 13728.460000000001
quietly summarize value if role == "CA_COW_2026"
scalar f54 = r(sum)
display "CA_COW_2026 = " %20.6f f54
* f55 = CO_COW_2026; expected 6380203.05
quietly summarize value if role == "CO_COW_2026"
scalar f55 = r(sum)
display "CO_COW_2026 = " %20.6f f55
* f56 = CT_COW_2026; expected 0.0
quietly summarize value if role == "CT_COW_2026"
scalar f56 = r(sum)
display "CT_COW_2026 = " %20.6f f56
* f57 = DE_COW_2026; expected 0.0
quietly summarize value if role == "DE_COW_2026"
scalar f57 = r(sum)
display "DE_COW_2026 = " %20.6f f57
* f58 = FL_COW_2026; expected 9709076.73
quietly summarize value if role == "FL_COW_2026"
scalar f58 = r(sum)
display "FL_COW_2026 = " %20.6f f58
* f59 = GA_COW_2026; expected 17531831.59
quietly summarize value if role == "GA_COW_2026"
scalar f59 = r(sum)
display "GA_COW_2026 = " %20.6f f59
* f60 = IA_COW_2026; expected 16060272.46
quietly summarize value if role == "IA_COW_2026"
scalar f60 = r(sum)
display "IA_COW_2026 = " %20.6f f60
* f61 = ID_COW_2026; expected 0.0
quietly summarize value if role == "ID_COW_2026"
scalar f61 = r(sum)
display "ID_COW_2026 = " %20.6f f61
* f62 = IL_COW_2026; expected 21824156.79
quietly summarize value if role == "IL_COW_2026"
scalar f62 = r(sum)
display "IL_COW_2026 = " %20.6f f62
* f63 = IN_COW_2026; expected 34929481.18
quietly summarize value if role == "IN_COW_2026"
scalar f63 = r(sum)
display "IN_COW_2026 = " %20.6f f63
* f64 = KS_COW_2026; expected 13968072.32
quietly summarize value if role == "KS_COW_2026"
scalar f64 = r(sum)
display "KS_COW_2026 = " %20.6f f64
* f65 = KY_COW_2026; expected 34838052.56
quietly summarize value if role == "KY_COW_2026"
scalar f65 = r(sum)
display "KY_COW_2026 = " %20.6f f65
* f66 = LA_COW_2026; expected 4382000.91
quietly summarize value if role == "LA_COW_2026"
scalar f66 = r(sum)
display "LA_COW_2026 = " %20.6f f66
* f67 = MA_COW_2026; expected 0.0
quietly summarize value if role == "MA_COW_2026"
scalar f67 = r(sum)
display "MA_COW_2026 = " %20.6f f67
* f68 = MD_COW_2026; expected 2931892.59
quietly summarize value if role == "MD_COW_2026"
scalar f68 = r(sum)
display "MD_COW_2026 = " %20.6f f68
* f69 = ME_COW_2026; expected 16270.64
quietly summarize value if role == "ME_COW_2026"
scalar f69 = r(sum)
display "ME_COW_2026 = " %20.6f f69
* f70 = MI_COW_2026; expected 16528922.45
quietly summarize value if role == "MI_COW_2026"
scalar f70 = r(sum)
display "MI_COW_2026 = " %20.6f f70
* f71 = MN_COW_2026; expected 9448473.83
quietly summarize value if role == "MN_COW_2026"
scalar f71 = r(sum)
display "MN_COW_2026 = " %20.6f f71
* f72 = MO_COW_2026; expected 29690912.37
quietly summarize value if role == "MO_COW_2026"
scalar f72 = r(sum)
display "MO_COW_2026 = " %20.6f f72
* f73 = MS_COW_2026; expected 2490972.61
quietly summarize value if role == "MS_COW_2026"
scalar f73 = r(sum)
display "MS_COW_2026 = " %20.6f f73
* f74 = MT_COW_2026; expected 5930481.17
quietly summarize value if role == "MT_COW_2026"
scalar f74 = r(sum)
display "MT_COW_2026 = " %20.6f f74
* f75 = NC_COW_2026; expected 15827274.61
quietly summarize value if role == "NC_COW_2026"
scalar f75 = r(sum)
display "NC_COW_2026 = " %20.6f f75
* f76 = ND_COW_2026; expected 17872650.32
quietly summarize value if role == "ND_COW_2026"
scalar f76 = r(sum)
display "ND_COW_2026 = " %20.6f f76
* f77 = NE_COW_2026; expected 13667576.62
quietly summarize value if role == "NE_COW_2026"
scalar f77 = r(sum)
display "NE_COW_2026 = " %20.6f f77
* f78 = NH_COW_2026; expected 0.0
quietly summarize value if role == "NH_COW_2026"
scalar f78 = r(sum)
display "NH_COW_2026 = " %20.6f f78
* f79 = NJ_COW_2026; expected 0.0
quietly summarize value if role == "NJ_COW_2026"
scalar f79 = r(sum)
display "NJ_COW_2026 = " %20.6f f79
* f80 = NM_COW_2026; expected 6942138.19
quietly summarize value if role == "NM_COW_2026"
scalar f80 = r(sum)
display "NM_COW_2026 = " %20.6f f80
* f81 = NV_COW_2026; expected 801202.38
quietly summarize value if role == "NV_COW_2026"
scalar f81 = r(sum)
display "NV_COW_2026 = " %20.6f f81
* f82 = NY_COW_2026; expected 0.0
quietly summarize value if role == "NY_COW_2026"
scalar f82 = r(sum)
display "NY_COW_2026 = " %20.6f f82
* f83 = OH_COW_2026; expected 25570683.57
quietly summarize value if role == "OH_COW_2026"
scalar f83 = r(sum)
display "OH_COW_2026 = " %20.6f f83
* f84 = OK_COW_2026; expected 5053157.07
quietly summarize value if role == "OK_COW_2026"
scalar f84 = r(sum)
display "OK_COW_2026 = " %20.6f f84
* f85 = PA_COW_2026; expected 12981566.92
quietly summarize value if role == "PA_COW_2026"
scalar f85 = r(sum)
display "PA_COW_2026 = " %20.6f f85
* f86 = RI_COW_2026; expected 0.0
quietly summarize value if role == "RI_COW_2026"
scalar f86 = r(sum)
display "RI_COW_2026 = " %20.6f f86
* f87 = SC_COW_2026; expected 14388846.32
quietly summarize value if role == "SC_COW_2026"
scalar f87 = r(sum)
display "SC_COW_2026 = " %20.6f f87
* f88 = SD_COW_2026; expected 1179610.73
quietly summarize value if role == "SD_COW_2026"
scalar f88 = r(sum)
display "SD_COW_2026 = " %20.6f f88
* f89 = TN_COW_2026; expected 14651449.64
quietly summarize value if role == "TN_COW_2026"
scalar f89 = r(sum)
display "TN_COW_2026 = " %20.6f f89
* f90 = TX_COW_2026; expected 50219721.67
quietly summarize value if role == "TX_COW_2026"
scalar f90 = r(sum)
display "TX_COW_2026 = " %20.6f f90
* f91 = UT_COW_2026; expected 9594045.86
quietly summarize value if role == "UT_COW_2026"
scalar f91 = r(sum)
display "UT_COW_2026 = " %20.6f f91
* f92 = VA_COW_2026; expected 2283119.77
quietly summarize value if role == "VA_COW_2026"
scalar f92 = r(sum)
display "VA_COW_2026 = " %20.6f f92
* f93 = WA_COW_2026; expected 7129.83
quietly summarize value if role == "WA_COW_2026"
scalar f93 = r(sum)
display "WA_COW_2026 = " %20.6f f93
* f94 = WI_COW_2026; expected 16343959.84
quietly summarize value if role == "WI_COW_2026"
scalar f94 = r(sum)
display "WI_COW_2026 = " %20.6f f94
* f95 = WV_COW_2026; expected 37333429.31
quietly summarize value if role == "WV_COW_2026"
scalar f95 = r(sum)
display "WV_COW_2026 = " %20.6f f95
* f96 = WY_COW_2026; expected 15586834.08
quietly summarize value if role == "WY_COW_2026"
scalar f96 = r(sum)
display "WY_COW_2026 = " %20.6f f96
* f97 = US_COW_2026; expected 522893728.67
quietly summarize value if role == "US_COW_2026"
scalar f97 = r(sum)
display "US_COW_2026 = " %20.6f f97
* f98 = US_pct; expected -62.983001053374174
scalar f98 = (f97/f49-1)*100
display "US_pct = " %20.6f f98
