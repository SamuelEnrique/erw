* Reprint the figures of question q275 of chain 920 from q275.csv (Stata; not run here).
* Which state's power plants burn the most natural gas, and how much more than in 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q275.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AL_2010; expected 281723.0
quietly summarize value if role == "AL2010"
scalar f1 = r(sum)
display "AL_2010 = " %20.6f f1
* f2 = AL_2025; expected 462065.0
quietly summarize value if role == "AL2025"
scalar f2 = r(sum)
display "AL_2025 = " %20.6f f2
* f3 = AL_more; expected 180342.0
scalar f3 = f2-f1
display "AL_more = " %20.6f f3
* f4 = AR_2010; expected 96554.0
quietly summarize value if role == "AR2010"
scalar f4 = r(sum)
display "AR_2010 = " %20.6f f4
* f5 = AR_2025; expected 175690.0
quietly summarize value if role == "AR2025"
scalar f5 = r(sum)
display "AR_2025 = " %20.6f f5
* f6 = AR_more; expected 79136.0
scalar f6 = f5-f4
display "AR_more = " %20.6f f6
* f7 = AZ_2010; expected 224430.0
quietly summarize value if role == "AZ2010"
scalar f7 = r(sum)
display "AZ_2010 = " %20.6f f7
* f8 = AZ_2025; expected 398467.0
quietly summarize value if role == "AZ2025"
scalar f8 = r(sum)
display "AZ_2025 = " %20.6f f8
* f9 = AZ_more; expected 174037.0
scalar f9 = f8-f7
display "AZ_more = " %20.6f f9
* f10 = CA_2010; expected 736092.0
quietly summarize value if role == "CA2010"
scalar f10 = r(sum)
display "CA_2010 = " %20.6f f10
* f11 = CA_2025; expected 473610.0
quietly summarize value if role == "CA2025"
scalar f11 = r(sum)
display "CA_2025 = " %20.6f f11
* f12 = CA_more; expected -262482.0
scalar f12 = f11-f10
display "CA_more = " %20.6f f12
* f13 = CO_2010; expected 92657.0
quietly summarize value if role == "CO2010"
scalar f13 = r(sum)
display "CO_2010 = " %20.6f f13
* f14 = CO_2025; expected 141757.0
quietly summarize value if role == "CO2025"
scalar f14 = r(sum)
display "CO_2025 = " %20.6f f14
* f15 = CO_more; expected 49100.0
scalar f15 = f14-f13
display "CO_more = " %20.6f f15
* f16 = CT_2010; expected 85144.0
quietly summarize value if role == "CT2010"
scalar f16 = r(sum)
display "CT_2010 = " %20.6f f16
* f17 = CT_2025; expected 164495.0
quietly summarize value if role == "CT2025"
scalar f17 = r(sum)
display "CT_2025 = " %20.6f f17
* f18 = CT_more; expected 79351.0
scalar f18 = f17-f16
display "CT_more = " %20.6f f18
* f19 = DE_2010; expected 24382.0
quietly summarize value if role == "DE2010"
scalar f19 = r(sum)
display "DE_2010 = " %20.6f f19
* f20 = DE_2025; expected 29569.0
quietly summarize value if role == "DE2025"
scalar f20 = r(sum)
display "DE_2025 = " %20.6f f20
* f21 = DE_more; expected 5187.0
scalar f21 = f20-f19
display "DE_more = " %20.6f f21
* f22 = FL_2010; expected 981751.0
quietly summarize value if role == "FL2010"
scalar f22 = r(sum)
display "FL_2010 = " %20.6f f22
* f23 = FL_2025; expected 1396732.0
quietly summarize value if role == "FL2025"
scalar f23 = r(sum)
display "FL_2025 = " %20.6f f23
* f24 = FL_more; expected 414981.0
scalar f24 = f23-f22
display "FL_more = " %20.6f f24
* f25 = GA_2010; expected 175080.0
quietly summarize value if role == "GA2010"
scalar f25 = r(sum)
display "GA_2010 = " %20.6f f25
* f26 = GA_2025; expected 401349.0
quietly summarize value if role == "GA2025"
scalar f26 = r(sum)
display "GA_2025 = " %20.6f f26
* f27 = GA_more; expected 226269.0
scalar f27 = f26-f25
display "GA_more = " %20.6f f27
* f28 = IA_2010; expected 12558.0
quietly summarize value if role == "IA2010"
scalar f28 = r(sum)
display "IA_2010 = " %20.6f f28
* f29 = IA_2025; expected 61478.0
quietly summarize value if role == "IA2025"
scalar f29 = r(sum)
display "IA_2025 = " %20.6f f29
* f30 = IA_more; expected 48920.0
scalar f30 = f29-f28
display "IA_more = " %20.6f f30
* f31 = ID_2010; expected 12374.0
quietly summarize value if role == "ID2010"
scalar f31 = r(sum)
display "ID_2010 = " %20.6f f31
* f32 = ID_2025; expected 49329.0
quietly summarize value if role == "ID2025"
scalar f32 = r(sum)
display "ID_2025 = " %20.6f f32
* f33 = ID_more; expected 36955.0
scalar f33 = f32-f31
display "ID_more = " %20.6f f33
* f34 = IL_2010; expected 45899.0
quietly summarize value if role == "IL2010"
scalar f34 = r(sum)
display "IL_2010 = " %20.6f f34
* f35 = IL_2025; expected 227045.0
quietly summarize value if role == "IL2025"
scalar f35 = r(sum)
display "IL_2025 = " %20.6f f35
* f36 = IL_more; expected 181146.0
scalar f36 = f35-f34
display "IL_more = " %20.6f f36
* f37 = IN_2010; expected 61243.0
quietly summarize value if role == "IN2010"
scalar f37 = r(sum)
display "IN_2010 = " %20.6f f37
* f38 = IN_2025; expected 288397.0
quietly summarize value if role == "IN2025"
scalar f38 = r(sum)
display "IN_2025 = " %20.6f f38
* f39 = IN_more; expected 227154.0
scalar f39 = f38-f37
display "IN_more = " %20.6f f39
* f40 = KS_2010; expected 27907.0
quietly summarize value if role == "KS2010"
scalar f40 = r(sum)
display "KS_2010 = " %20.6f f40
* f41 = KS_2025; expected 35403.0
quietly summarize value if role == "KS2025"
scalar f41 = r(sum)
display "KS_2025 = " %20.6f f41
* f42 = KS_more; expected 7496.0
scalar f42 = f41-f40
display "KS_more = " %20.6f f42
* f43 = KY_2010; expected 19284.0
quietly summarize value if role == "KY2010"
scalar f43 = r(sum)
display "KY_2010 = " %20.6f f43
* f44 = KY_2025; expected 153415.0
quietly summarize value if role == "KY2025"
scalar f44 = r(sum)
display "KY_2025 = " %20.6f f44
* f45 = KY_more; expected 134131.0
scalar f45 = f44-f43
display "KY_more = " %20.6f f45
* f46 = LA_2010; expected 270527.0
quietly summarize value if role == "LA2010"
scalar f46 = r(sum)
display "LA_2010 = " %20.6f f46
* f47 = LA_2025; expected 384692.0
quietly summarize value if role == "LA2025"
scalar f47 = r(sum)
display "LA_2025 = " %20.6f f47
* f48 = LA_more; expected 114165.0
scalar f48 = f47-f46
display "LA_more = " %20.6f f48
* f49 = MA_2010; expected 185843.0
quietly summarize value if role == "MA2010"
scalar f49 = r(sum)
display "MA_2010 = " %20.6f f49
* f50 = MA_2025; expected 131819.0
quietly summarize value if role == "MA2025"
scalar f50 = r(sum)
display "MA_2025 = " %20.6f f50
* f51 = MA_more; expected -54024.0
scalar f51 = f50-f49
display "MA_more = " %20.6f f51
* f52 = MD_2010; expected 30728.0
quietly summarize value if role == "MD2010"
scalar f52 = r(sum)
display "MD_2010 = " %20.6f f52
* f53 = MD_2025; expected 117619.0
quietly summarize value if role == "MD2025"
scalar f53 = r(sum)
display "MD_2025 = " %20.6f f53
* f54 = MD_more; expected 86891.0
scalar f54 = f53-f52
display "MD_more = " %20.6f f54
* f55 = ME_2010; expected 40392.0
quietly summarize value if role == "ME2010"
scalar f55 = r(sum)
display "ME_2010 = " %20.6f f55
* f56 = ME_2025; expected 44764.0
quietly summarize value if role == "ME2025"
scalar f56 = r(sum)
display "ME_2025 = " %20.6f f56
* f57 = ME_more; expected 4372.0
scalar f57 = f56-f55
display "ME_more = " %20.6f f57
* f58 = MI_2010; expected 113245.0
quietly summarize value if role == "MI2010"
scalar f58 = r(sum)
display "MI_2010 = " %20.6f f58
* f59 = MI_2025; expected 405449.0
quietly summarize value if role == "MI2025"
scalar f59 = r(sum)
display "MI_2025 = " %20.6f f59
* f60 = MI_more; expected 292204.0
scalar f60 = f59-f58
display "MI_more = " %20.6f f60
* f61 = MN_2010; expected 36077.0
quietly summarize value if role == "MN2010"
scalar f61 = r(sum)
display "MN_2010 = " %20.6f f61
* f62 = MN_2025; expected 98306.0
quietly summarize value if role == "MN2025"
scalar f62 = r(sum)
display "MN_2025 = " %20.6f f62
* f63 = MN_more; expected 62229.0
scalar f63 = f62-f61
display "MN_more = " %20.6f f63
* f64 = MO_2010; expected 40216.0
quietly summarize value if role == "MO2010"
scalar f64 = r(sum)
display "MO_2010 = " %20.6f f64
* f65 = MO_2025; expected 81292.0
quietly summarize value if role == "MO2025"
scalar f65 = r(sum)
display "MO_2025 = " %20.6f f65
* f66 = MO_more; expected 41076.0
scalar f66 = f65-f64
display "MO_more = " %20.6f f66
* f67 = MS_2010; expected 235249.0
quietly summarize value if role == "MS2010"
scalar f67 = r(sum)
display "MS_2010 = " %20.6f f67
* f68 = MS_2025; expected 422045.0
quietly summarize value if role == "MS2025"
scalar f68 = r(sum)
display "MS_2025 = " %20.6f f68
* f69 = MS_more; expected 186796.0
scalar f69 = f68-f67
display "MS_more = " %20.6f f69
* f70 = MT_2010; expected 705.0
quietly summarize value if role == "MT2010"
scalar f70 = r(sum)
display "MT_2010 = " %20.6f f70
* f71 = MT_2025; expected 12539.0
quietly summarize value if role == "MT2025"
scalar f71 = r(sum)
display "MT_2025 = " %20.6f f71
* f72 = MT_more; expected 11834.0
scalar f72 = f71-f70
display "MT_more = " %20.6f f72
* f73 = NC_2010; expected 73072.0
quietly summarize value if role == "NC2010"
scalar f73 = r(sum)
display "NC_2010 = " %20.6f f73
* f74 = NC_2025; expected 417715.0
quietly summarize value if role == "NC2025"
scalar f74 = r(sum)
display "NC_2025 = " %20.6f f74
* f75 = NC_more; expected 344643.0
scalar f75 = f74-f73
display "NC_more = " %20.6f f75
* f76 = ND_2010; expected 0.0
quietly summarize value if role == "ND2010"
scalar f76 = r(sum)
display "ND_2010 = " %20.6f f76
* f77 = ND_2025; expected 25051.0
quietly summarize value if role == "ND2025"
scalar f77 = r(sum)
display "ND_2025 = " %20.6f f77
* f78 = ND_more; expected 25051.0
scalar f78 = f77-f76
display "ND_more = " %20.6f f78
* f79 = NH_2010; expected 38935.0
quietly summarize value if role == "NH2010"
scalar f79 = r(sum)
display "NH_2010 = " %20.6f f79
* f80 = NH_2025; expected 38325.0
quietly summarize value if role == "NH2025"
scalar f80 = r(sum)
display "NH_2025 = " %20.6f f80
* f81 = NH_more; expected -610.0
scalar f81 = f80-f79
display "NH_more = " %20.6f f81
* f82 = NJ_2010; expected 199058.0
quietly summarize value if role == "NJ2010"
scalar f82 = r(sum)
display "NJ_2010 = " %20.6f f82
* f83 = NJ_2025; expected 226749.0
quietly summarize value if role == "NJ2025"
scalar f83 = r(sum)
display "NJ_2025 = " %20.6f f83
* f84 = NJ_more; expected 27691.0
scalar f84 = f83-f82
display "NJ_more = " %20.6f f84
* f85 = NM_2010; expected 70694.0
quietly summarize value if role == "NM2010"
scalar f85 = r(sum)
display "NM_2010 = " %20.6f f85
* f86 = NM_2025; expected 94965.0
quietly summarize value if role == "NM2025"
scalar f86 = r(sum)
display "NM_2025 = " %20.6f f86
* f87 = NM_more; expected 24271.0
scalar f87 = f86-f85
display "NM_more = " %20.6f f87
* f88 = NV_2010; expected 175838.0
quietly summarize value if role == "NV2010"
scalar f88 = r(sum)
display "NV_2010 = " %20.6f f88
* f89 = NV_2025; expected 167701.0
quietly summarize value if role == "NV2025"
scalar f89 = r(sum)
display "NV_2025 = " %20.6f f89
* f90 = NV_more; expected -8137.0
scalar f90 = f89-f88
display "NV_more = " %20.6f f90
* f91 = NY_2010; expected 425488.0
quietly summarize value if role == "NY2010"
scalar f91 = r(sum)
display "NY_2010 = " %20.6f f91
* f92 = NY_2025; expected 507500.0
quietly summarize value if role == "NY2025"
scalar f92 = r(sum)
display "NY_2025 = " %20.6f f92
* f93 = NY_more; expected 82012.0
scalar f93 = f92-f91
display "NY_more = " %20.6f f93
* f94 = OH_2010; expected 58161.0
quietly summarize value if role == "OH2010"
scalar f94 = r(sum)
display "OH_2010 = " %20.6f f94
* f95 = OH_2025; expected 564571.0
quietly summarize value if role == "OH2025"
scalar f95 = r(sum)
display "OH_2025 = " %20.6f f95
* f96 = OH_more; expected 506410.0
scalar f96 = f95-f94
display "OH_more = " %20.6f f96
* f97 = OK_2010; expected 288986.0
quietly summarize value if role == "OK2010"
scalar f97 = r(sum)
display "OK_2010 = " %20.6f f97
* f98 = OK_2025; expected 323059.0
quietly summarize value if role == "OK2025"
scalar f98 = r(sum)
display "OK_2025 = " %20.6f f98
* f99 = OK_more; expected 34073.0
scalar f99 = f98-f97
display "OK_more = " %20.6f f99
* f100 = OR_2010; expected 108827.0
quietly summarize value if role == "OR2010"
scalar f100 = r(sum)
display "OR_2010 = " %20.6f f100
* f101 = OR_2025; expected 158296.0
quietly summarize value if role == "OR2025"
scalar f101 = r(sum)
display "OR_2025 = " %20.6f f101
* f102 = OR_more; expected 49469.0
scalar f102 = f101-f100
display "OR_more = " %20.6f f102
* f103 = PA_2010; expected 245559.0
quietly summarize value if role == "PA2010"
scalar f103 = r(sum)
display "PA_2010 = " %20.6f f103
* f104 = PA_2025; expected 999090.0
quietly summarize value if role == "PA2025"
scalar f104 = r(sum)
display "PA_2025 = " %20.6f f104
* f105 = PA_more; expected 753531.0
scalar f105 = f104-f103
display "PA_more = " %20.6f f105
* f106 = RI_2010; expected 57121.0
quietly summarize value if role == "RI2010"
scalar f106 = r(sum)
display "RI_2010 = " %20.6f f106
* f107 = RI_2025; expected 68547.0
quietly summarize value if role == "RI2025"
scalar f107 = r(sum)
display "RI_2025 = " %20.6f f107
* f108 = RI_more; expected 11426.0
scalar f108 = f107-f106
display "RI_more = " %20.6f f108
* f109 = SC_2010; expected 86830.0
quietly summarize value if role == "SC2010"
scalar f109 = r(sum)
display "SC_2010 = " %20.6f f109
* f110 = SC_2025; expected 172011.0
quietly summarize value if role == "SC2025"
scalar f110 = r(sum)
display "SC_2025 = " %20.6f f110
* f111 = SC_more; expected 85181.0
scalar f111 = f110-f109
display "SC_more = " %20.6f f111
* f112 = TN_2010; expected 22156.0
quietly summarize value if role == "TN2010"
scalar f112 = r(sum)
display "TN_2010 = " %20.6f f112
* f113 = TN_2025; expected 124503.0
quietly summarize value if role == "TN2025"
scalar f113 = r(sum)
display "TN_2025 = " %20.6f f113
* f114 = TN_more; expected 102347.0
scalar f114 = f113-f112
display "TN_more = " %20.6f f114
* f115 = TX_2010; expected 1348657.0
quietly summarize value if role == "TX2010"
scalar f115 = r(sum)
display "TX_2010 = " %20.6f f115
* f116 = TX_2025; expected 2077381.0
quietly summarize value if role == "TX2025"
scalar f116 = r(sum)
display "TX_2025 = " %20.6f f116
* f117 = TX_more; expected 728724.0
scalar f117 = f116-f115
display "TX_more = " %20.6f f117
* f118 = UT_2010; expected 48400.0
quietly summarize value if role == "UT2010"
scalar f118 = r(sum)
display "UT_2010 = " %20.6f f118
* f119 = UT_2025; expected 83374.0
quietly summarize value if role == "UT2025"
scalar f119 = r(sum)
display "UT_2025 = " %20.6f f119
* f120 = UT_more; expected 34974.0
scalar f120 = f119-f118
display "UT_more = " %20.6f f120
* f121 = VA_2010; expected 139756.0
quietly summarize value if role == "VA2010"
scalar f121 = r(sum)
display "VA_2010 = " %20.6f f121
* f122 = VA_2025; expected 434763.0
quietly summarize value if role == "VA2025"
scalar f122 = r(sum)
display "VA_2025 = " %20.6f f122
* f123 = VA_more; expected 295007.0
scalar f123 = f122-f121
display "VA_more = " %20.6f f123
* f124 = WA_2010; expected 79535.0
quietly summarize value if role == "WA2010"
scalar f124 = r(sum)
display "WA_2010 = " %20.6f f124
* f125 = WA_2025; expected 111962.0
quietly summarize value if role == "WA2025"
scalar f125 = r(sum)
display "WA_2025 = " %20.6f f125
* f126 = WA_more; expected 32427.0
scalar f126 = f125-f124
display "WA_more = " %20.6f f126
* f127 = WI_2010; expected 42639.0
quietly summarize value if role == "WI2010"
scalar f127 = r(sum)
display "WI_2010 = " %20.6f f127
* f128 = WI_2025; expected 172494.0
quietly summarize value if role == "WI2025"
scalar f128 = r(sum)
display "WI_2025 = " %20.6f f128
* f129 = WI_more; expected 129855.0
scalar f129 = f128-f127
display "WI_more = " %20.6f f129
* f130 = WV_2010; expected 1482.0
quietly summarize value if role == "WV2010"
scalar f130 = r(sum)
display "WV_2010 = " %20.6f f130
* f131 = WV_2025; expected 27575.0
quietly summarize value if role == "WV2025"
scalar f131 = r(sum)
display "WV_2025 = " %20.6f f131
* f132 = WV_more; expected 26093.0
scalar f132 = f131-f130
display "WV_more = " %20.6f f132
* f133 = WY_2010; expected 593.0
quietly summarize value if role == "WY2010"
scalar f133 = r(sum)
display "WY_2010 = " %20.6f f133
* f134 = WY_2025; expected 40894.0
quietly summarize value if role == "WY2025"
scalar f134 = r(sum)
display "WY_2025 = " %20.6f f134
* f135 = WY_more; expected 40301.0
scalar f135 = f134-f133
display "WY_more = " %20.6f f135
* f136 = US_2010; expected 7387184.0
quietly summarize value if role == "US2010"
scalar f136 = r(sum)
display "US_2010 = " %20.6f f136
* f137 = US_2025; expected 13054265.0
quietly summarize value if role == "US2025"
scalar f137 = r(sum)
display "US_2025 = " %20.6f f137
* f138 = US_pct; expected 76.71503782767562
scalar f138 = (f137/f136-1)*100
display "US_pct = " %20.6f f138
