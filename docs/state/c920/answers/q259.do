* Reprint the figures of question q259 of chain 920 from q259.csv (Stata; not run here).
* Which state added the most power plant capacity in 2026, and of what kind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q259.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_2025; expected 13.9
quietly summarize value if role == "AK_2025"
scalar f1 = r(sum)
display "AK_2025 = " %20.6f f1
* f2 = AK_2026; expected 0.4
quietly summarize value if role == "AK_2026"
scalar f2 = r(sum)
display "AK_2026 = " %20.6f f2
* f3 = AL_2026; expected 240.0
quietly summarize value if role == "AL_2026"
scalar f3 = r(sum)
display "AL_2026 = " %20.6f f3
* f4 = AR_2025; expected 682.0
quietly summarize value if role == "AR_2025"
scalar f4 = r(sum)
display "AR_2025 = " %20.6f f4
* f5 = AR_2026; expected 508.4
quietly summarize value if role == "AR_2026"
scalar f5 = r(sum)
display "AR_2026 = " %20.6f f5
* f6 = AZ_2025; expected 4048.1
quietly summarize value if role == "AZ_2025"
scalar f6 = r(sum)
display "AZ_2025 = " %20.6f f6
* f7 = AZ_2026; expected 5560.5
quietly summarize value if role == "AZ_2026"
scalar f7 = r(sum)
display "AZ_2026 = " %20.6f f7
* f8 = CA_2025; expected 4213.5
quietly summarize value if role == "CA_2025"
scalar f8 = r(sum)
display "CA_2025 = " %20.6f f8
* f9 = CA_2026; expected 2928.4
quietly summarize value if role == "CA_2026"
scalar f9 = r(sum)
display "CA_2026 = " %20.6f f9
* f10 = CO_2025; expected 698.9
quietly summarize value if role == "CO_2025"
scalar f10 = r(sum)
display "CO_2025 = " %20.6f f10
* f11 = CO_2026; expected 1407.3
quietly summarize value if role == "CO_2026"
scalar f11 = r(sum)
display "CO_2026 = " %20.6f f11
* f12 = CT_2025; expected 158.7
quietly summarize value if role == "CT_2025"
scalar f12 = r(sum)
display "CT_2025 = " %20.6f f12
* f13 = CT_2026; expected 8.8
quietly summarize value if role == "CT_2026"
scalar f13 = r(sum)
display "CT_2026 = " %20.6f f13
* f14 = DC_2025; expected 3.3
quietly summarize value if role == "DC_2025"
scalar f14 = r(sum)
display "DC_2025 = " %20.6f f14
* f15 = DE_2025; expected 4.0
quietly summarize value if role == "DE_2025"
scalar f15 = r(sum)
display "DE_2025 = " %20.6f f15
* f16 = DE_2026; expected 20.3
quietly summarize value if role == "DE_2026"
scalar f16 = r(sum)
display "DE_2026 = " %20.6f f16
* f17 = FL_2025; expected 1227.0
quietly summarize value if role == "FL_2025"
scalar f17 = r(sum)
display "FL_2025 = " %20.6f f17
* f18 = FL_2026; expected 1213.6
quietly summarize value if role == "FL_2026"
scalar f18 = r(sum)
display "FL_2026 = " %20.6f f18
* f19 = GA_2025; expected 653.8
quietly summarize value if role == "GA_2025"
scalar f19 = r(sum)
display "GA_2025 = " %20.6f f19
* f20 = GA_2026; expected 857.2
quietly summarize value if role == "GA_2026"
scalar f20 = r(sum)
display "GA_2026 = " %20.6f f20
* f21 = HI_2025; expected 191.3
quietly summarize value if role == "HI_2025"
scalar f21 = r(sum)
display "HI_2025 = " %20.6f f21
* f22 = IA_2025; expected 3.9
quietly summarize value if role == "IA_2025"
scalar f22 = r(sum)
display "IA_2025 = " %20.6f f22
* f23 = IA_2026; expected 249.0
quietly summarize value if role == "IA_2026"
scalar f23 = r(sum)
display "IA_2026 = " %20.6f f23
* f24 = ID_2025; expected 637.5
quietly summarize value if role == "ID_2025"
scalar f24 = r(sum)
display "ID_2025 = " %20.6f f24
* f25 = ID_2026; expected 342.5
quietly summarize value if role == "ID_2026"
scalar f25 = r(sum)
display "ID_2026 = " %20.6f f25
* f26 = IL_2025; expected 944.2
quietly summarize value if role == "IL_2025"
scalar f26 = r(sum)
display "IL_2025 = " %20.6f f26
* f27 = IL_2026; expected 1843.8999999999999
quietly summarize value if role == "IL_2026"
scalar f27 = r(sum)
display "IL_2026 = " %20.6f f27
* f28 = IN_2025; expected 2419.5
quietly summarize value if role == "IN_2025"
scalar f28 = r(sum)
display "IN_2025 = " %20.6f f28
* f29 = IN_2026; expected 951.0
quietly summarize value if role == "IN_2026"
scalar f29 = r(sum)
display "IN_2026 = " %20.6f f29
* f30 = KS_2025; expected 811.1
quietly summarize value if role == "KS_2025"
scalar f30 = r(sum)
display "KS_2025 = " %20.6f f30
* f31 = KS_2026; expected 373.6
quietly summarize value if role == "KS_2026"
scalar f31 = r(sum)
display "KS_2026 = " %20.6f f31
* f32 = KY_2025; expected 710.0
quietly summarize value if role == "KY_2025"
scalar f32 = r(sum)
display "KY_2025 = " %20.6f f32
* f33 = KY_2026; expected 236.0
quietly summarize value if role == "KY_2026"
scalar f33 = r(sum)
display "KY_2026 = " %20.6f f33
* f34 = LA_2025; expected 172.5
quietly summarize value if role == "LA_2025"
scalar f34 = r(sum)
display "LA_2025 = " %20.6f f34
* f35 = LA_2026; expected 203.5
quietly summarize value if role == "LA_2026"
scalar f35 = r(sum)
display "LA_2026 = " %20.6f f35
* f36 = MA_2025; expected 206.7
quietly summarize value if role == "MA_2025"
scalar f36 = r(sum)
display "MA_2025 = " %20.6f f36
* f37 = MA_2026; expected 1062.0
quietly summarize value if role == "MA_2026"
scalar f37 = r(sum)
display "MA_2026 = " %20.6f f37
* f38 = MD_2025; expected 171.6
quietly summarize value if role == "MD_2025"
scalar f38 = r(sum)
display "MD_2025 = " %20.6f f38
* f39 = MD_2026; expected 249.9
quietly summarize value if role == "MD_2026"
scalar f39 = r(sum)
display "MD_2026 = " %20.6f f39
* f40 = ME_2025; expected 193.8
quietly summarize value if role == "ME_2025"
scalar f40 = r(sum)
display "ME_2025 = " %20.6f f40
* f41 = ME_2026; expected 1.0
quietly summarize value if role == "ME_2026"
scalar f41 = r(sum)
display "ME_2026 = " %20.6f f41
* f42 = MI_2025; expected 725.9
quietly summarize value if role == "MI_2025"
scalar f42 = r(sum)
display "MI_2025 = " %20.6f f42
* f43 = MI_2026; expected 1513.2
quietly summarize value if role == "MI_2026"
scalar f43 = r(sum)
display "MI_2026 = " %20.6f f43
* f44 = MN_2025; expected 256.7
quietly summarize value if role == "MN_2025"
scalar f44 = r(sum)
display "MN_2025 = " %20.6f f44
* f45 = MN_2026; expected 258.9
quietly summarize value if role == "MN_2026"
scalar f45 = r(sum)
display "MN_2026 = " %20.6f f45
* f46 = MO_2025; expected 500.0
quietly summarize value if role == "MO_2025"
scalar f46 = r(sum)
display "MO_2025 = " %20.6f f46
* f47 = MO_2026; expected 485.9
quietly summarize value if role == "MO_2026"
scalar f47 = r(sum)
display "MO_2026 = " %20.6f f47
* f48 = MS_2025; expected 250.0
quietly summarize value if role == "MS_2025"
scalar f48 = r(sum)
display "MS_2025 = " %20.6f f48
* f49 = MS_2026; expected 254.8
quietly summarize value if role == "MS_2026"
scalar f49 = r(sum)
display "MS_2026 = " %20.6f f49
* f50 = MT_2025; expected 253.5
quietly summarize value if role == "MT_2025"
scalar f50 = r(sum)
display "MT_2025 = " %20.6f f50
* f51 = NC_2025; expected 104.3
quietly summarize value if role == "NC_2025"
scalar f51 = r(sum)
display "NC_2025 = " %20.6f f51
* f52 = NC_2026; expected 317.2
quietly summarize value if role == "NC_2026"
scalar f52 = r(sum)
display "NC_2026 = " %20.6f f52
* f53 = ND_2025; expected 604.1999999999999
quietly summarize value if role == "ND_2025"
scalar f53 = r(sum)
display "ND_2025 = " %20.6f f53
* f54 = ND_2026; expected 250.0
quietly summarize value if role == "ND_2026"
scalar f54 = r(sum)
display "ND_2026 = " %20.6f f54
* f55 = NE_2025; expected 555.2
quietly summarize value if role == "NE_2025"
scalar f55 = r(sum)
display "NE_2025 = " %20.6f f55
* f56 = NE_2026; expected 3.0
quietly summarize value if role == "NE_2026"
scalar f56 = r(sum)
display "NE_2026 = " %20.6f f56
* f57 = NH_2026; expected 4.0
quietly summarize value if role == "NH_2026"
scalar f57 = r(sum)
display "NH_2026 = " %20.6f f57
* f58 = NJ_2025; expected 58.800000000000004
quietly summarize value if role == "NJ_2025"
scalar f58 = r(sum)
display "NJ_2025 = " %20.6f f58
* f59 = NJ_2026; expected 91.7
quietly summarize value if role == "NJ_2026"
scalar f59 = r(sum)
display "NJ_2026 = " %20.6f f59
* f60 = NM_2025; expected 617.8
quietly summarize value if role == "NM_2025"
scalar f60 = r(sum)
display "NM_2025 = " %20.6f f60
* f61 = NM_2026; expected 4514.2
quietly summarize value if role == "NM_2026"
scalar f61 = r(sum)
display "NM_2026 = " %20.6f f61
* f62 = NV_2025; expected 672.8
quietly summarize value if role == "NV_2025"
scalar f62 = r(sum)
display "NV_2025 = " %20.6f f62
* f63 = NV_2026; expected 400.0
quietly summarize value if role == "NV_2026"
scalar f63 = r(sum)
display "NV_2026 = " %20.6f f63
* f64 = NY_2025; expected 370.7
quietly summarize value if role == "NY_2025"
scalar f64 = r(sum)
display "NY_2025 = " %20.6f f64
* f65 = NY_2026; expected 226.0
quietly summarize value if role == "NY_2026"
scalar f65 = r(sum)
display "NY_2026 = " %20.6f f65
* f66 = OH_2025; expected 1077.6
quietly summarize value if role == "OH_2025"
scalar f66 = r(sum)
display "OH_2025 = " %20.6f f66
* f67 = OH_2026; expected 1727.1
quietly summarize value if role == "OH_2026"
scalar f67 = r(sum)
display "OH_2026 = " %20.6f f67
* f68 = OK_2025; expected 270.0
quietly summarize value if role == "OK_2025"
scalar f68 = r(sum)
display "OK_2025 = " %20.6f f68
* f69 = OK_2026; expected 1749.1
quietly summarize value if role == "OK_2026"
scalar f69 = r(sum)
display "OK_2026 = " %20.6f f69
* f70 = OR_2025; expected 573.8
quietly summarize value if role == "OR_2025"
scalar f70 = r(sum)
display "OR_2025 = " %20.6f f70
* f71 = OR_2026; expected 170.5
quietly summarize value if role == "OR_2026"
scalar f71 = r(sum)
display "OR_2026 = " %20.6f f71
* f72 = PA_2025; expected 253.1
quietly summarize value if role == "PA_2025"
scalar f72 = r(sum)
display "PA_2025 = " %20.6f f72
* f73 = PA_2026; expected 234.3
quietly summarize value if role == "PA_2026"
scalar f73 = r(sum)
display "PA_2026 = " %20.6f f73
* f74 = RI_2025; expected 12.8
quietly summarize value if role == "RI_2025"
scalar f74 = r(sum)
display "RI_2025 = " %20.6f f74
* f75 = RI_2026; expected 715.0
quietly summarize value if role == "RI_2026"
scalar f75 = r(sum)
display "RI_2026 = " %20.6f f75
* f76 = SC_2025; expected 101.3
quietly summarize value if role == "SC_2025"
scalar f76 = r(sum)
display "SC_2025 = " %20.6f f76
* f77 = SC_2026; expected 117.7
quietly summarize value if role == "SC_2026"
scalar f77 = r(sum)
display "SC_2026 = " %20.6f f77
* f78 = SD_2026; expected 4.9
quietly summarize value if role == "SD_2026"
scalar f78 = r(sum)
display "SD_2026 = " %20.6f f78
* f79 = TN_2025; expected 869.5
quietly summarize value if role == "TN_2025"
scalar f79 = r(sum)
display "TN_2025 = " %20.6f f79
* f80 = TN_2026; expected 424.2
quietly summarize value if role == "TN_2026"
scalar f80 = r(sum)
display "TN_2026 = " %20.6f f80
* f81 = TX_2025; expected 12094.1
quietly summarize value if role == "TX_2025"
scalar f81 = r(sum)
display "TX_2025 = " %20.6f f81
* f82 = TX_2026; expected 13247.0
quietly summarize value if role == "TX_2026"
scalar f82 = r(sum)
display "TX_2026 = " %20.6f f82
* f83 = UT_2025; expected 1373.1
quietly summarize value if role == "UT_2025"
scalar f83 = r(sum)
display "UT_2025 = " %20.6f f83
* f84 = UT_2026; expected 1341.1
quietly summarize value if role == "UT_2026"
scalar f84 = r(sum)
display "UT_2026 = " %20.6f f84
* f85 = VA_2025; expected 193.8
quietly summarize value if role == "VA_2025"
scalar f85 = r(sum)
display "VA_2025 = " %20.6f f85
* f86 = VA_2026; expected 353.0
quietly summarize value if role == "VA_2026"
scalar f86 = r(sum)
display "VA_2026 = " %20.6f f86
* f87 = WA_2026; expected 80.0
quietly summarize value if role == "WA_2026"
scalar f87 = r(sum)
display "WA_2026 = " %20.6f f87
* f88 = WI_2025; expected 550.6
quietly summarize value if role == "WI_2025"
scalar f88 = r(sum)
display "WI_2025 = " %20.6f f88
* f89 = WI_2026; expected 286.0
quietly summarize value if role == "WI_2026"
scalar f89 = r(sum)
display "WI_2026 = " %20.6f f89
* f90 = WV_2025; expected 5.8
quietly summarize value if role == "WV_2025"
scalar f90 = r(sum)
display "WV_2025 = " %20.6f f90
* f91 = WY_2025; expected 580.4
quietly summarize value if role == "WY_2025"
scalar f91 = r(sum)
display "WY_2025 = " %20.6f f91
* f92 = US_2025; expected 41091.1
quietly summarize value if role == "US_2025"
scalar f92 = r(sum)
display "US_2025 = " %20.6f f92
* f93 = US_2026; expected 47026.1
quietly summarize value if role == "US_2026"
scalar f93 = r(sum)
display "US_2026 = " %20.6f f93
