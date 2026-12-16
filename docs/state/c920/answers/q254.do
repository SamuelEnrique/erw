* Reprint the figures of question q254 of chain 920 from q254.csv (Stata; not run here).
* How many states made no electricity from coal at all in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q254.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_COW_2010; expected 447567.53
quietly summarize value if role == "AK_COW_2010"
scalar f1 = r(sum)
display "AK_COW_2010 = " %20.6f f1
* f2 = AK_ALL_2010; expected 4961090.56
quietly summarize value if role == "AK_ALL_2010"
scalar f2 = r(sum)
display "AK_ALL_2010 = " %20.6f f2
* f3 = AL_COW_2010; expected 49616477.12
quietly summarize value if role == "AL_COW_2010"
scalar f3 = r(sum)
display "AL_COW_2010 = " %20.6f f3
* f4 = AL_ALL_2010; expected 116843265.99
quietly summarize value if role == "AL_ALL_2010"
scalar f4 = r(sum)
display "AL_ALL_2010 = " %20.6f f4
* f5 = AR_COW_2010; expected 21320100.75
quietly summarize value if role == "AR_COW_2010"
scalar f5 = r(sum)
display "AR_COW_2010 = " %20.6f f5
* f6 = AR_ALL_2010; expected 47208167.23
quietly summarize value if role == "AR_ALL_2010"
scalar f6 = r(sum)
display "AR_ALL_2010 = " %20.6f f6
* f7 = AZ_COW_2010; expected 32456286.21
quietly summarize value if role == "AZ_COW_2010"
scalar f7 = r(sum)
display "AZ_COW_2010 = " %20.6f f7
* f8 = AZ_ALL_2010; expected 84772903.0
quietly summarize value if role == "AZ_ALL_2010"
scalar f8 = r(sum)
display "AZ_ALL_2010 = " %20.6f f8
* f9 = CA_COW_2010; expected 1607297.47
quietly summarize value if role == "CA_COW_2010"
scalar f9 = r(sum)
display "CA_COW_2010 = " %20.6f f9
* f10 = CA_ALL_2010; expected 154082986.91
quietly summarize value if role == "CA_ALL_2010"
scalar f10 = r(sum)
display "CA_ALL_2010 = " %20.6f f10
* f11 = CO_COW_2010; expected 25652753.43
quietly summarize value if role == "CO_COW_2010"
scalar f11 = r(sum)
display "CO_COW_2010 = " %20.6f f11
* f12 = CO_ALL_2010; expected 38339793.4
quietly summarize value if role == "CO_ALL_2010"
scalar f12 = r(sum)
display "CO_ALL_2010 = " %20.6f f12
* f13 = CT_COW_2010; expected 2092357.82
quietly summarize value if role == "CT_COW_2010"
scalar f13 = r(sum)
display "CT_COW_2010 = " %20.6f f13
* f14 = CT_ALL_2010; expected 24625365.89
quietly summarize value if role == "CT_ALL_2010"
scalar f14 = r(sum)
display "CT_ALL_2010 = " %20.6f f14
* f15 = DC_ALL_2010; expected 191112.0
quietly summarize value if role == "DC_ALL_2010"
scalar f15 = r(sum)
display "DC_ALL_2010 = " %20.6f f15
* f16 = DE_COW_2010; expected 2183431.71
quietly summarize value if role == "DE_COW_2010"
scalar f16 = r(sum)
display "DE_COW_2010 = " %20.6f f16
* f17 = DE_ALL_2010; expected 4687002.05
quietly summarize value if role == "DE_ALL_2010"
scalar f17 = r(sum)
display "DE_ALL_2010 = " %20.6f f17
* f18 = FL_COW_2010; expected 45722242.75
quietly summarize value if role == "FL_COW_2010"
scalar f18 = r(sum)
display "FL_COW_2010 = " %20.6f f18
* f19 = FL_ALL_2010; expected 176315173.95
quietly summarize value if role == "FL_ALL_2010"
scalar f19 = r(sum)
display "FL_ALL_2010 = " %20.6f f19
* f20 = GA_COW_2010; expected 57683078.9
quietly summarize value if role == "GA_COW_2010"
scalar f20 = r(sum)
display "GA_COW_2010 = " %20.6f f20
* f21 = GA_ALL_2010; expected 106555906.27
quietly summarize value if role == "GA_ALL_2010"
scalar f21 = r(sum)
display "GA_ALL_2010 = " %20.6f f21
* f22 = HI_COW_2010; expected 1143509.42
quietly summarize value if role == "HI_COW_2010"
scalar f22 = r(sum)
display "HI_COW_2010 = " %20.6f f22
* f23 = HI_ALL_2010; expected 8098391.89
quietly summarize value if role == "HI_ALL_2010"
scalar f23 = r(sum)
display "HI_ALL_2010 = " %20.6f f23
* f24 = IA_COW_2010; expected 31234029.63
quietly summarize value if role == "IA_COW_2010"
scalar f24 = r(sum)
display "IA_COW_2010 = " %20.6f f24
* f25 = IA_ALL_2010; expected 43427223.63
quietly summarize value if role == "IA_ALL_2010"
scalar f25 = r(sum)
display "IA_ALL_2010 = " %20.6f f25
* f26 = ID_COW_2010; expected 58490.36
quietly summarize value if role == "ID_COW_2010"
scalar f26 = r(sum)
display "ID_COW_2010 = " %20.6f f26
* f27 = ID_ALL_2010; expected 9678695.03
quietly summarize value if role == "ID_ALL_2010"
scalar f27 = r(sum)
display "ID_ALL_2010 = " %20.6f f27
* f28 = IL_COW_2010; expected 69756580.95
quietly summarize value if role == "IL_COW_2010"
scalar f28 = r(sum)
display "IL_COW_2010 = " %20.6f f28
* f29 = IL_ALL_2010; expected 150838048.6
quietly summarize value if role == "IL_ALL_2010"
scalar f29 = r(sum)
display "IL_ALL_2010 = " %20.6f f29
* f30 = IN_COW_2010; expected 84929885.28999999
quietly summarize value if role == "IN_COW_2010"
scalar f30 = r(sum)
display "IN_COW_2010 = " %20.6f f30
* f31 = IN_ALL_2010; expected 93938826.75
quietly summarize value if role == "IN_ALL_2010"
scalar f31 = r(sum)
display "IN_ALL_2010 = " %20.6f f31
* f32 = KS_COW_2010; expected 25183596.64
quietly summarize value if role == "KS_COW_2010"
scalar f32 = r(sum)
display "KS_COW_2010 = " %20.6f f32
* f33 = KS_ALL_2010; expected 37352547.2
quietly summarize value if role == "KS_ALL_2010"
scalar f33 = r(sum)
display "KS_ALL_2010 = " %20.6f f33
* f34 = KY_COW_2010; expected 68855870.01
quietly summarize value if role == "KY_COW_2010"
scalar f34 = r(sum)
display "KY_COW_2010 = " %20.6f f34
* f35 = KY_ALL_2010; expected 74456944.4
quietly summarize value if role == "KY_ALL_2010"
scalar f35 = r(sum)
display "KY_ALL_2010 = " %20.6f f35
* f36 = LA_COW_2010; expected 17677842.61
quietly summarize value if role == "LA_COW_2010"
scalar f36 = r(sum)
display "LA_COW_2010 = " %20.6f f36
* f37 = LA_ALL_2010; expected 78436344.22
quietly summarize value if role == "LA_ALL_2010"
scalar f37 = r(sum)
display "LA_ALL_2010 = " %20.6f f37
* f38 = MA_COW_2010; expected 6673768.39
quietly summarize value if role == "MA_COW_2010"
scalar f38 = r(sum)
display "MA_COW_2010 = " %20.6f f38
* f39 = MA_ALL_2010; expected 33115549.55
quietly summarize value if role == "MA_ALL_2010"
scalar f39 = r(sum)
display "MA_ALL_2010 = " %20.6f f39
* f40 = MD_COW_2010; expected 18550941.81
quietly summarize value if role == "MD_COW_2010"
scalar f40 = r(sum)
display "MD_COW_2010 = " %20.6f f40
* f41 = MD_ALL_2010; expected 33595294.54
quietly summarize value if role == "MD_ALL_2010"
scalar f41 = r(sum)
display "MD_ALL_2010 = " %20.6f f41
* f42 = ME_COW_2010; expected 68740.46
quietly summarize value if role == "ME_COW_2010"
scalar f42 = r(sum)
display "ME_COW_2010 = " %20.6f f42
* f43 = ME_ALL_2010; expected 12771663.34
quietly summarize value if role == "ME_ALL_2010"
scalar f43 = r(sum)
display "ME_ALL_2010 = " %20.6f f43
* f44 = MI_COW_2010; expected 50342890.93
quietly summarize value if role == "MI_COW_2010"
scalar f44 = r(sum)
display "MI_COW_2010 = " %20.6f f44
* f45 = MI_ALL_2010; expected 87386083.7
quietly summarize value if role == "MI_ALL_2010"
scalar f45 = r(sum)
display "MI_ALL_2010 = " %20.6f f45
* f46 = MN_COW_2010; expected 21942591.85
quietly summarize value if role == "MN_COW_2010"
scalar f46 = r(sum)
display "MN_COW_2010 = " %20.6f f46
* f47 = MN_ALL_2010; expected 41071507.05
quietly summarize value if role == "MN_ALL_2010"
scalar f47 = r(sum)
display "MN_ALL_2010 = " %20.6f f47
* f48 = MO_COW_2010; expected 56396036.16
quietly summarize value if role == "MO_COW_2010"
scalar f48 = r(sum)
display "MO_COW_2010 = " %20.6f f48
* f49 = MO_ALL_2010; expected 69579484.14
quietly summarize value if role == "MO_ALL_2010"
scalar f49 = r(sum)
display "MO_ALL_2010 = " %20.6f f49
* f50 = MS_COW_2010; expected 10646333.39
quietly summarize value if role == "MS_COW_2010"
scalar f50 = r(sum)
display "MS_COW_2010 = " %20.6f f50
* f51 = MS_ALL_2010; expected 42182781.63
quietly summarize value if role == "MS_ALL_2010"
scalar f51 = r(sum)
display "MS_ALL_2010 = " %20.6f f51
* f52 = MT_COW_2010; expected 13826207.62
quietly summarize value if role == "MT_COW_2010"
scalar f52 = r(sum)
display "MT_COW_2010 = " %20.6f f52
* f53 = MT_ALL_2010; expected 22290974.94
quietly summarize value if role == "MT_ALL_2010"
scalar f53 = r(sum)
display "MT_ALL_2010 = " %20.6f f53
* f54 = NC_COW_2010; expected 55728342.19
quietly summarize value if role == "NC_COW_2010"
scalar f54 = r(sum)
display "NC_COW_2010 = " %20.6f f54
* f55 = NC_ALL_2010; expected 98467934.38
quietly summarize value if role == "NC_ALL_2010"
scalar f55 = r(sum)
display "NC_ALL_2010 = " %20.6f f55
* f56 = ND_COW_2010; expected 21563947.83
quietly summarize value if role == "ND_COW_2010"
scalar f56 = r(sum)
display "ND_COW_2010 = " %20.6f f56
* f57 = ND_ALL_2010; expected 25916417.259999998
quietly summarize value if role == "ND_ALL_2010"
scalar f57 = r(sum)
display "ND_ALL_2010 = " %20.6f f57
* f58 = NE_COW_2010; expected 17861977.63
quietly summarize value if role == "NE_COW_2010"
scalar f58 = r(sum)
display "NE_COW_2010 = " %20.6f f58
* f59 = NE_ALL_2010; expected 27738198.52
quietly summarize value if role == "NE_ALL_2010"
scalar f59 = r(sum)
display "NE_ALL_2010 = " %20.6f f59
* f60 = NH_COW_2010; expected 2585185.76
quietly summarize value if role == "NH_COW_2010"
scalar f60 = r(sum)
display "NH_COW_2010 = " %20.6f f60
* f61 = NH_ALL_2010; expected 16313799.09
quietly summarize value if role == "NH_ALL_2010"
scalar f61 = r(sum)
display "NH_ALL_2010 = " %20.6f f61
* f62 = NJ_COW_2010; expected 5373459.2700000005
quietly summarize value if role == "NJ_COW_2010"
scalar f62 = r(sum)
display "NJ_COW_2010 = " %20.6f f62
* f63 = NJ_ALL_2010; expected 51009737.04
quietly summarize value if role == "NJ_ALL_2010"
scalar f63 = r(sum)
display "NJ_ALL_2010 = " %20.6f f63
* f64 = NM_COW_2010; expected 18505039.57
quietly summarize value if role == "NM_COW_2010"
scalar f64 = r(sum)
display "NM_COW_2010 = " %20.6f f64
* f65 = NM_ALL_2010; expected 26693439.67
quietly summarize value if role == "NM_ALL_2010"
scalar f65 = r(sum)
display "NM_ALL_2010 = " %20.6f f65
* f66 = NV_COW_2010; expected 5409089.57
quietly summarize value if role == "NV_COW_2010"
scalar f66 = r(sum)
display "NV_COW_2010 = " %20.6f f66
* f67 = NV_ALL_2010; expected 27661778.45
quietly summarize value if role == "NV_ALL_2010"
scalar f67 = r(sum)
display "NV_ALL_2010 = " %20.6f f67
* f68 = NY_COW_2010; expected 10707162.8
quietly summarize value if role == "NY_COW_2010"
scalar f68 = r(sum)
display "NY_COW_2010 = " %20.6f f68
* f69 = NY_ALL_2010; expected 103703778.84
quietly summarize value if role == "NY_ALL_2010"
scalar f69 = r(sum)
display "NY_ALL_2010 = " %20.6f f69
* f70 = OH_COW_2010; expected 90701828.22
quietly summarize value if role == "OH_COW_2010"
scalar f70 = r(sum)
display "OH_COW_2010 = " %20.6f f70
* f71 = OH_ALL_2010; expected 108595574.72
quietly summarize value if role == "OH_ALL_2010"
scalar f71 = r(sum)
display "OH_ALL_2010 = " %20.6f f71
* f72 = OK_COW_2010; expected 24455114.82
quietly summarize value if role == "OK_COW_2010"
scalar f72 = r(sum)
display "OK_COW_2010 = " %20.6f f72
* f73 = OK_ALL_2010; expected 57496476.11
quietly summarize value if role == "OK_ALL_2010"
scalar f73 = r(sum)
display "OK_ALL_2010 = " %20.6f f73
* f74 = OR_COW_2010; expected 2889463.59
quietly summarize value if role == "OR_COW_2010"
scalar f74 = r(sum)
display "OR_COW_2010 = " %20.6f f74
* f75 = OR_ALL_2010; expected 40512495.0
quietly summarize value if role == "OR_ALL_2010"
scalar f75 = r(sum)
display "OR_ALL_2010 = " %20.6f f75
* f76 = PA_COW_2010; expected 83612038.43
quietly summarize value if role == "PA_COW_2010"
scalar f76 = r(sum)
display "PA_COW_2010 = " %20.6f f76
* f77 = PA_ALL_2010; expected 171406280.33
quietly summarize value if role == "PA_ALL_2010"
scalar f77 = r(sum)
display "PA_ALL_2010 = " %20.6f f77
* f78 = RI_ALL_2010; expected 5937268.82
quietly summarize value if role == "RI_ALL_2010"
scalar f78 = r(sum)
display "RI_ALL_2010 = " %20.6f f78
* f79 = SC_COW_2010; expected 29771808.57
quietly summarize value if role == "SC_COW_2010"
scalar f79 = r(sum)
display "SC_COW_2010 = " %20.6f f79
* f80 = SC_ALL_2010; expected 80128932.75
quietly summarize value if role == "SC_ALL_2010"
scalar f80 = r(sum)
display "SC_ALL_2010 = " %20.6f f80
* f81 = SD_COW_2010; expected 2516368.42
quietly summarize value if role == "SD_COW_2010"
scalar f81 = r(sum)
display "SD_COW_2010 = " %20.6f f81
* f82 = SD_ALL_2010; expected 7173082.65
quietly summarize value if role == "SD_ALL_2010"
scalar f82 = r(sum)
display "SD_ALL_2010 = " %20.6f f82
* f83 = TN_COW_2010; expected 33694438.85
quietly summarize value if role == "TN_COW_2010"
scalar f83 = r(sum)
display "TN_COW_2010 = " %20.6f f83
* f84 = TN_ALL_2010; expected 63030008.97
quietly summarize value if role == "TN_ALL_2010"
scalar f84 = r(sum)
display "TN_ALL_2010 = " %20.6f f84
* f85 = TX_COW_2010; expected 113453786.41
quietly summarize value if role == "TX_COW_2010"
scalar f85 = r(sum)
display "TX_COW_2010 = " %20.6f f85
* f86 = TX_ALL_2010; expected 319141379.9
quietly summarize value if role == "TX_ALL_2010"
scalar f86 = r(sum)
display "TX_ALL_2010 = " %20.6f f86
* f87 = UT_COW_2010; expected 26946648.68
quietly summarize value if role == "UT_COW_2010"
scalar f87 = r(sum)
display "UT_COW_2010 = " %20.6f f87
* f88 = UT_ALL_2010; expected 33162296.66
quietly summarize value if role == "UT_ALL_2010"
scalar f88 = r(sum)
display "UT_ALL_2010 = " %20.6f f88
* f89 = VA_COW_2010; expected 20929480.16
quietly summarize value if role == "VA_COW_2010"
scalar f89 = r(sum)
display "VA_COW_2010 = " %20.6f f89
* f90 = VA_ALL_2010; expected 57233797.980000004
quietly summarize value if role == "VA_ALL_2010"
scalar f90 = r(sum)
display "VA_ALL_2010 = " %20.6f f90
* f91 = VT_ALL_2010; expected 4761779.41
quietly summarize value if role == "VT_ALL_2010"
scalar f91 = r(sum)
display "VT_ALL_2010 = " %20.6f f91
* f92 = WA_COW_2010; expected 6077164.3
quietly summarize value if role == "WA_COW_2010"
scalar f92 = r(sum)
display "WA_COW_2010 = " %20.6f f92
* f93 = WA_ALL_2010; expected 78134995.39
quietly summarize value if role == "WA_ALL_2010"
scalar f93 = r(sum)
display "WA_ALL_2010 = " %20.6f f93
* f94 = WI_COW_2010; expected 30595315.35
quietly summarize value if role == "WI_COW_2010"
scalar f94 = r(sum)
display "WI_COW_2010 = " %20.6f f94
* f95 = WI_ALL_2010; expected 49199488.64
quietly summarize value if role == "WI_ALL_2010"
scalar f95 = r(sum)
display "WI_ALL_2010 = " %20.6f f95
* f96 = WV_COW_2010; expected 61610987.75
quietly summarize value if role == "WV_COW_2010"
scalar f96 = r(sum)
display "WV_COW_2010 = " %20.6f f96
* f97 = WV_ALL_2010; expected 63595078.42
quietly summarize value if role == "WV_ALL_2010"
scalar f97 = r(sum)
display "WV_ALL_2010 = " %20.6f f97
* f98 = WY_COW_2010; expected 31519754.72
quietly summarize value if role == "WY_COW_2010"
scalar f98 = r(sum)
display "WY_COW_2010 = " %20.6f f98
* f99 = WY_ALL_2010; expected 35193351.35
quietly summarize value if role == "WY_ALL_2010"
scalar f99 = r(sum)
display "WY_ALL_2010 = " %20.6f f99
* f100 = US_COW_2010; expected 1412577311.91
quietly summarize value if role == "US_COW_2010"
scalar f100 = r(sum)
display "US_COW_2010 = " %20.6f f100
* f101 = US_ALL_2010; expected 3149010497.9700003
quietly summarize value if role == "US_ALL_2010"
scalar f101 = r(sum)
display "US_ALL_2010 = " %20.6f f101
* f102 = US_COW_pct_2010; expected 44.857815266751686
scalar f102 = f100/f101*100
display "US_COW_pct_2010 = " %20.6f f102
* f103 = AK_COW_2026; expected 577092.49
quietly summarize value if role == "AK_COW_2026"
scalar f103 = r(sum)
display "AK_COW_2026 = " %20.6f f103
* f104 = AK_ALL_2026; expected 5527910.5
quietly summarize value if role == "AK_ALL_2026"
scalar f104 = r(sum)
display "AK_ALL_2026 = " %20.6f f104
* f105 = AL_COW_2026; expected 15802311.33
quietly summarize value if role == "AL_COW_2026"
scalar f105 = r(sum)
display "AL_COW_2026 = " %20.6f f105
* f106 = AL_ALL_2026; expected 109826269.48
quietly summarize value if role == "AL_ALL_2026"
scalar f106 = r(sum)
display "AL_ALL_2026 = " %20.6f f106
* f107 = AR_COW_2026; expected 13681301.78
quietly summarize value if role == "AR_COW_2026"
scalar f107 = r(sum)
display "AR_COW_2026 = " %20.6f f107
* f108 = AR_ALL_2026; expected 52315169.08
quietly summarize value if role == "AR_ALL_2026"
scalar f108 = r(sum)
display "AR_ALL_2026 = " %20.6f f108
* f109 = AZ_COW_2026; expected 5853824.81
quietly summarize value if role == "AZ_COW_2026"
scalar f109 = r(sum)
display "AZ_COW_2026 = " %20.6f f109
* f110 = AZ_ALL_2026; expected 92655686.89
quietly summarize value if role == "AZ_ALL_2026"
scalar f110 = r(sum)
display "AZ_ALL_2026 = " %20.6f f110
* f111 = CA_COW_2026; expected 13728.460000000001
quietly summarize value if role == "CA_COW_2026"
scalar f111 = r(sum)
display "CA_COW_2026 = " %20.6f f111
* f112 = CA_ALL_2026; expected 153208657.44
quietly summarize value if role == "CA_ALL_2026"
scalar f112 = r(sum)
display "CA_ALL_2026 = " %20.6f f112
* f113 = CO_COW_2026; expected 6380203.05
quietly summarize value if role == "CO_COW_2026"
scalar f113 = r(sum)
display "CO_COW_2026 = " %20.6f f113
* f114 = CO_ALL_2026; expected 41972749.37
quietly summarize value if role == "CO_ALL_2026"
scalar f114 = r(sum)
display "CO_ALL_2026 = " %20.6f f114
* f115 = CT_COW_2026; expected 0.0
quietly summarize value if role == "CT_COW_2026"
scalar f115 = r(sum)
display "CT_COW_2026 = " %20.6f f115
* f116 = CT_ALL_2026; expected 34914069.58
quietly summarize value if role == "CT_ALL_2026"
scalar f116 = r(sum)
display "CT_ALL_2026 = " %20.6f f116
* f117 = DC_ALL_2026; expected 163042.64
quietly summarize value if role == "DC_ALL_2026"
scalar f117 = r(sum)
display "DC_ALL_2026 = " %20.6f f117
* f118 = DE_COW_2026; expected 0.0
quietly summarize value if role == "DE_COW_2026"
scalar f118 = r(sum)
display "DE_COW_2026 = " %20.6f f118
* f119 = DE_ALL_2026; expected 3709308.85
quietly summarize value if role == "DE_ALL_2026"
scalar f119 = r(sum)
display "DE_ALL_2026 = " %20.6f f119
* f120 = FL_COW_2026; expected 9709076.73
quietly summarize value if role == "FL_COW_2026"
scalar f120 = r(sum)
display "FL_COW_2026 = " %20.6f f120
* f121 = FL_ALL_2026; expected 211884270.85999998
quietly summarize value if role == "FL_ALL_2026"
scalar f121 = r(sum)
display "FL_ALL_2026 = " %20.6f f121
* f122 = GA_COW_2026; expected 17531831.59
quietly summarize value if role == "GA_COW_2026"
scalar f122 = r(sum)
display "GA_COW_2026 = " %20.6f f122
* f123 = GA_ALL_2026; expected 115056619.31
quietly summarize value if role == "GA_ALL_2026"
scalar f123 = r(sum)
display "GA_ALL_2026 = " %20.6f f123
* f124 = HI_ALL_2026; expected 7042865.79
quietly summarize value if role == "HI_ALL_2026"
scalar f124 = r(sum)
display "HI_ALL_2026 = " %20.6f f124
* f125 = IA_COW_2026; expected 16060272.46
quietly summarize value if role == "IA_COW_2026"
scalar f125 = r(sum)
display "IA_COW_2026 = " %20.6f f125
* f126 = IA_ALL_2026; expected 55723603.23
quietly summarize value if role == "IA_ALL_2026"
scalar f126 = r(sum)
display "IA_ALL_2026 = " %20.6f f126
* f127 = ID_COW_2026; expected 0.0
quietly summarize value if role == "ID_COW_2026"
scalar f127 = r(sum)
display "ID_COW_2026 = " %20.6f f127
* f128 = ID_ALL_2026; expected 16370183.27
quietly summarize value if role == "ID_ALL_2026"
scalar f128 = r(sum)
display "ID_ALL_2026 = " %20.6f f128
* f129 = IL_COW_2026; expected 21824156.79
quietly summarize value if role == "IL_COW_2026"
scalar f129 = r(sum)
display "IL_COW_2026 = " %20.6f f129
* f130 = IL_ALL_2026; expected 149960167.13
quietly summarize value if role == "IL_ALL_2026"
scalar f130 = r(sum)
display "IL_ALL_2026 = " %20.6f f130
* f131 = IN_COW_2026; expected 34929481.18
quietly summarize value if role == "IN_COW_2026"
scalar f131 = r(sum)
display "IN_COW_2026 = " %20.6f f131
* f132 = IN_ALL_2026; expected 83463779.19
quietly summarize value if role == "IN_ALL_2026"
scalar f132 = r(sum)
display "IN_ALL_2026 = " %20.6f f132
* f133 = KS_COW_2026; expected 13968072.32
quietly summarize value if role == "KS_COW_2026"
scalar f133 = r(sum)
display "KS_COW_2026 = " %20.6f f133
* f134 = KS_ALL_2026; expected 50216569.61
quietly summarize value if role == "KS_ALL_2026"
scalar f134 = r(sum)
display "KS_ALL_2026 = " %20.6f f134
* f135 = KY_COW_2026; expected 34838052.56
quietly summarize value if role == "KY_COW_2026"
scalar f135 = r(sum)
display "KY_COW_2026 = " %20.6f f135
* f136 = KY_ALL_2026; expected 56350660.86
quietly summarize value if role == "KY_ALL_2026"
scalar f136 = r(sum)
display "KY_ALL_2026 = " %20.6f f136
* f137 = LA_COW_2026; expected 4382000.91
quietly summarize value if role == "LA_COW_2026"
scalar f137 = r(sum)
display "LA_COW_2026 = " %20.6f f137
* f138 = LA_ALL_2026; expected 83324686.27
quietly summarize value if role == "LA_ALL_2026"
scalar f138 = r(sum)
display "LA_ALL_2026 = " %20.6f f138
* f139 = MA_COW_2026; expected 0.0
quietly summarize value if role == "MA_COW_2026"
scalar f139 = r(sum)
display "MA_COW_2026 = " %20.6f f139
* f140 = MA_ALL_2026; expected 14400477.97
quietly summarize value if role == "MA_ALL_2026"
scalar f140 = r(sum)
display "MA_ALL_2026 = " %20.6f f140
* f141 = MD_COW_2026; expected 2931892.59
quietly summarize value if role == "MD_COW_2026"
scalar f141 = r(sum)
display "MD_COW_2026 = " %20.6f f141
* f142 = MD_ALL_2026; expected 31174244.740000002
quietly summarize value if role == "MD_ALL_2026"
scalar f142 = r(sum)
display "MD_ALL_2026 = " %20.6f f142
* f143 = ME_COW_2026; expected 16270.64
quietly summarize value if role == "ME_COW_2026"
scalar f143 = r(sum)
display "ME_COW_2026 = " %20.6f f143
* f144 = ME_ALL_2026; expected 10962091.34
quietly summarize value if role == "ME_ALL_2026"
scalar f144 = r(sum)
display "ME_ALL_2026 = " %20.6f f144
* f145 = MI_COW_2026; expected 16528922.45
quietly summarize value if role == "MI_COW_2026"
scalar f145 = r(sum)
display "MI_COW_2026 = " %20.6f f145
* f146 = MI_ALL_2026; expected 93343501.56
quietly summarize value if role == "MI_ALL_2026"
scalar f146 = r(sum)
display "MI_ALL_2026 = " %20.6f f146
* f147 = MN_COW_2026; expected 9448473.83
quietly summarize value if role == "MN_COW_2026"
scalar f147 = r(sum)
display "MN_COW_2026 = " %20.6f f147
* f148 = MN_ALL_2026; expected 43227552.1
quietly summarize value if role == "MN_ALL_2026"
scalar f148 = r(sum)
display "MN_ALL_2026 = " %20.6f f148
* f149 = MO_COW_2026; expected 29690912.37
quietly summarize value if role == "MO_COW_2026"
scalar f149 = r(sum)
display "MO_COW_2026 = " %20.6f f149
* f150 = MO_ALL_2026; expected 55366572.79
quietly summarize value if role == "MO_ALL_2026"
scalar f150 = r(sum)
display "MO_ALL_2026 = " %20.6f f150
* f151 = MS_COW_2026; expected 2490972.61
quietly summarize value if role == "MS_COW_2026"
scalar f151 = r(sum)
display "MS_COW_2026 = " %20.6f f151
* f152 = MS_ALL_2026; expected 61388748.49
quietly summarize value if role == "MS_ALL_2026"
scalar f152 = r(sum)
display "MS_ALL_2026 = " %20.6f f152
* f153 = MT_COW_2026; expected 5930481.17
quietly summarize value if role == "MT_COW_2026"
scalar f153 = r(sum)
display "MT_COW_2026 = " %20.6f f153
* f154 = MT_ALL_2026; expected 19851062.05
quietly summarize value if role == "MT_ALL_2026"
scalar f154 = r(sum)
display "MT_ALL_2026 = " %20.6f f154
* f155 = NC_COW_2026; expected 15827274.61
quietly summarize value if role == "NC_COW_2026"
scalar f155 = r(sum)
display "NC_COW_2026 = " %20.6f f155
* f156 = NC_ALL_2026; expected 108362706.45
quietly summarize value if role == "NC_ALL_2026"
scalar f156 = r(sum)
display "NC_ALL_2026 = " %20.6f f156
* f157 = ND_COW_2026; expected 17872650.32
quietly summarize value if role == "ND_COW_2026"
scalar f157 = r(sum)
display "ND_COW_2026 = " %20.6f f157
* f158 = ND_ALL_2026; expected 33731045.2
quietly summarize value if role == "ND_ALL_2026"
scalar f158 = r(sum)
display "ND_ALL_2026 = " %20.6f f158
* f159 = NE_COW_2026; expected 13667576.62
quietly summarize value if role == "NE_COW_2026"
scalar f159 = r(sum)
display "NE_COW_2026 = " %20.6f f159
* f160 = NE_ALL_2026; expected 29672655.88
quietly summarize value if role == "NE_ALL_2026"
scalar f160 = r(sum)
display "NE_ALL_2026 = " %20.6f f160
* f161 = NH_COW_2026; expected 0.0
quietly summarize value if role == "NH_COW_2026"
scalar f161 = r(sum)
display "NH_COW_2026 = " %20.6f f161
* f162 = NH_ALL_2026; expected 13762149.22
quietly summarize value if role == "NH_ALL_2026"
scalar f162 = r(sum)
display "NH_ALL_2026 = " %20.6f f162
* f163 = NJ_COW_2026; expected 0.0
quietly summarize value if role == "NJ_COW_2026"
scalar f163 = r(sum)
display "NJ_COW_2026 = " %20.6f f163
* f164 = NJ_ALL_2026; expected 46608662.58
quietly summarize value if role == "NJ_ALL_2026"
scalar f164 = r(sum)
display "NJ_ALL_2026 = " %20.6f f164
* f165 = NM_COW_2026; expected 6942138.19
quietly summarize value if role == "NM_COW_2026"
scalar f165 = r(sum)
display "NM_COW_2026 = " %20.6f f165
* f166 = NM_ALL_2026; expected 36456452.58
quietly summarize value if role == "NM_ALL_2026"
scalar f166 = r(sum)
display "NM_ALL_2026 = " %20.6f f166
* f167 = NV_COW_2026; expected 801202.38
quietly summarize value if role == "NV_COW_2026"
scalar f167 = r(sum)
display "NV_COW_2026 = " %20.6f f167
* f168 = NV_ALL_2026; expected 37322779.95
quietly summarize value if role == "NV_ALL_2026"
scalar f168 = r(sum)
display "NV_ALL_2026 = " %20.6f f168
* f169 = NY_COW_2026; expected 0.0
quietly summarize value if role == "NY_COW_2026"
scalar f169 = r(sum)
display "NY_COW_2026 = " %20.6f f169
* f170 = NY_ALL_2026; expected 102733129.75
quietly summarize value if role == "NY_ALL_2026"
scalar f170 = r(sum)
display "NY_ALL_2026 = " %20.6f f170
* f171 = OH_COW_2026; expected 25570683.57
quietly summarize value if role == "OH_COW_2026"
scalar f171 = r(sum)
display "OH_COW_2026 = " %20.6f f171
* f172 = OH_ALL_2026; expected 119964672.53
quietly summarize value if role == "OH_ALL_2026"
scalar f172 = r(sum)
display "OH_ALL_2026 = " %20.6f f172
* f173 = OK_COW_2026; expected 5053157.07
quietly summarize value if role == "OK_COW_2026"
scalar f173 = r(sum)
display "OK_COW_2026 = " %20.6f f173
* f174 = OK_ALL_2026; expected 76562785.67
quietly summarize value if role == "OK_ALL_2026"
scalar f174 = r(sum)
display "OK_ALL_2026 = " %20.6f f174
* f175 = OR_ALL_2026; expected 50071812.449999996
quietly summarize value if role == "OR_ALL_2026"
scalar f175 = r(sum)
display "OR_ALL_2026 = " %20.6f f175
* f176 = PA_COW_2026; expected 12981566.92
quietly summarize value if role == "PA_COW_2026"
scalar f176 = r(sum)
display "PA_COW_2026 = " %20.6f f176
* f177 = PA_ALL_2026; expected 188522250.97
quietly summarize value if role == "PA_ALL_2026"
scalar f177 = r(sum)
display "PA_ALL_2026 = " %20.6f f177
* f178 = RI_COW_2026; expected 0.0
quietly summarize value if role == "RI_COW_2026"
scalar f178 = r(sum)
display "RI_COW_2026 = " %20.6f f178
* f179 = RI_ALL_2026; expected 6740001.05
quietly summarize value if role == "RI_ALL_2026"
scalar f179 = r(sum)
display "RI_ALL_2026 = " %20.6f f179
* f180 = SC_COW_2026; expected 14388846.32
quietly summarize value if role == "SC_COW_2026"
scalar f180 = r(sum)
display "SC_COW_2026 = " %20.6f f180
* f181 = SC_ALL_2026; expected 78927031.22
quietly summarize value if role == "SC_ALL_2026"
scalar f181 = r(sum)
display "SC_ALL_2026 = " %20.6f f181
* f182 = SD_COW_2026; expected 1179610.73
quietly summarize value if role == "SD_COW_2026"
scalar f182 = r(sum)
display "SD_COW_2026 = " %20.6f f182
* f183 = SD_ALL_2026; expected 15877403.05
quietly summarize value if role == "SD_ALL_2026"
scalar f183 = r(sum)
display "SD_ALL_2026 = " %20.6f f183
* f184 = TN_COW_2026; expected 14651449.64
quietly summarize value if role == "TN_COW_2026"
scalar f184 = r(sum)
display "TN_COW_2026 = " %20.6f f184
* f185 = TN_ALL_2026; expected 66675166.66
quietly summarize value if role == "TN_ALL_2026"
scalar f185 = r(sum)
display "TN_ALL_2026 = " %20.6f f185
* f186 = TX_COW_2026; expected 50219721.67
quietly summarize value if role == "TX_COW_2026"
scalar f186 = r(sum)
display "TX_COW_2026 = " %20.6f f186
* f187 = TX_ALL_2026; expected 483955885.33
quietly summarize value if role == "TX_ALL_2026"
scalar f187 = r(sum)
display "TX_ALL_2026 = " %20.6f f187
* f188 = UT_COW_2026; expected 9594045.86
quietly summarize value if role == "UT_COW_2026"
scalar f188 = r(sum)
display "UT_COW_2026 = " %20.6f f188
* f189 = UT_ALL_2026; expected 29818647.44
quietly summarize value if role == "UT_ALL_2026"
scalar f189 = r(sum)
display "UT_ALL_2026 = " %20.6f f189
* f190 = VA_COW_2026; expected 2283119.77
quietly summarize value if role == "VA_COW_2026"
scalar f190 = r(sum)
display "VA_COW_2026 = " %20.6f f190
* f191 = VA_ALL_2026; expected 81236153.46
quietly summarize value if role == "VA_ALL_2026"
scalar f191 = r(sum)
display "VA_ALL_2026 = " %20.6f f191
* f192 = VT_ALL_2026; expected 1520586.32
quietly summarize value if role == "VT_ALL_2026"
scalar f192 = r(sum)
display "VT_ALL_2026 = " %20.6f f192
* f193 = WA_COW_2026; expected 7129.83
quietly summarize value if role == "WA_COW_2026"
scalar f193 = r(sum)
display "WA_COW_2026 = " %20.6f f193
* f194 = WA_ALL_2026; expected 82547299.96
quietly summarize value if role == "WA_ALL_2026"
scalar f194 = r(sum)
display "WA_ALL_2026 = " %20.6f f194
* f195 = WI_COW_2026; expected 16343959.84
quietly summarize value if role == "WI_COW_2026"
scalar f195 = r(sum)
display "WI_COW_2026 = " %20.6f f195
* f196 = WI_ALL_2026; expected 48727700.93
quietly summarize value if role == "WI_ALL_2026"
scalar f196 = r(sum)
display "WI_ALL_2026 = " %20.6f f196
* f197 = WV_COW_2026; expected 37333429.31
quietly summarize value if role == "WV_COW_2026"
scalar f197 = r(sum)
display "WV_COW_2026 = " %20.6f f197
* f198 = WV_ALL_2026; expected 42772849.93
quietly summarize value if role == "WV_ALL_2026"
scalar f198 = r(sum)
display "WV_ALL_2026 = " %20.6f f198
* f199 = WY_COW_2026; expected 15586834.08
quietly summarize value if role == "WY_COW_2026"
scalar f199 = r(sum)
display "WY_COW_2026 = " %20.6f f199
* f200 = WY_ALL_2026; expected 32052620.45
quietly summarize value if role == "WY_ALL_2026"
scalar f200 = r(sum)
display "WY_ALL_2026 = " %20.6f f200
* f201 = US_COW_2026; expected 522893728.67
quietly summarize value if role == "US_COW_2026"
scalar f201 = r(sum)
display "US_COW_2026 = " %20.6f f201
* f202 = US_ALL_2026; expected 3468022969.23
quietly summarize value if role == "US_ALL_2026"
scalar f202 = r(sum)
display "US_ALL_2026 = " %20.6f f202
* f203 = US_COW_pct_2026; expected 15.077573975413932
scalar f203 = f201/f202*100
display "US_COW_pct_2026 = " %20.6f f203
* f204 = US_COW_pct_change; expected -62.983001053374174
scalar f204 = (f201/f100-1)*100
display "US_COW_pct_change = " %20.6f f204
