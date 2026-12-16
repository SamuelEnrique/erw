* Reprint the figures of question q311 of chain 920 from q311.csv (Stata; not run here).
* Which state's power plants cut their CO2 the most since 2010, and did any put out more?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q311.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = t_AK_2010; expected 4125000.0
quietly summarize value if role == "AK_2010"
assert r(N) == 1
scalar f1 = r(mean)
display "t_AK_2010 = " %20.6f f1
* f2 = t_AK_2024; expected 3636000.0
quietly summarize value if role == "AK_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "t_AK_2024 = " %20.6f f2
* f3 = pct_AK; expected -11.854545454545452
scalar f3 = (f2/f1-1)*100
display "pct_AK = " %20.6f f3
* f4 = chg_AK; expected -489000.0
scalar f4 = f2-f1
display "chg_AK = " %20.6f f4
* f5 = t_AL_2010; expected 79375000.0
quietly summarize value if role == "AL_2010"
assert r(N) == 1
scalar f5 = r(mean)
display "t_AL_2010 = " %20.6f f5
* f6 = t_AL_2024; expected 48517000.0
quietly summarize value if role == "AL_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "t_AL_2024 = " %20.6f f6
* f7 = pct_AL; expected -38.87622047244095
scalar f7 = (f6/f5-1)*100
display "pct_AL = " %20.6f f7
* f8 = chg_AL; expected -30858000.0
scalar f8 = f6-f5
display "chg_AL = " %20.6f f8
* f9 = t_AR_2010; expected 34018000.0
quietly summarize value if role == "AR_2010"
assert r(N) == 1
scalar f9 = r(mean)
display "t_AR_2010 = " %20.6f f9
* f10 = t_AR_2024; expected 26858000.0
quietly summarize value if role == "AR_2024"
assert r(N) == 1
scalar f10 = r(mean)
display "t_AR_2024 = " %20.6f f10
* f11 = pct_AR; expected -21.04768063966136
scalar f11 = (f10/f9-1)*100
display "pct_AR = " %20.6f f11
* f12 = chg_AR; expected -7160000.0
scalar f12 = f10-f9
display "chg_AR = " %20.6f f12
* f13 = t_AZ_2010; expected 55683000.0
quietly summarize value if role == "AZ_2010"
assert r(N) == 1
scalar f13 = r(mean)
display "t_AZ_2010 = " %20.6f f13
* f14 = t_AZ_2024; expected 33418000.0
quietly summarize value if role == "AZ_2024"
assert r(N) == 1
scalar f14 = r(mean)
display "t_AZ_2024 = " %20.6f f14
* f15 = pct_AZ; expected -39.98527378194422
scalar f15 = (f14/f13-1)*100
display "pct_AZ = " %20.6f f15
* f16 = chg_AZ; expected -22265000.0
scalar f16 = f14-f13
display "chg_AZ = " %20.6f f16
* f17 = t_CA_2010; expected 55406000.0
quietly summarize value if role == "CA_2010"
assert r(N) == 1
scalar f17 = r(mean)
display "t_CA_2010 = " %20.6f f17
* f18 = t_CA_2024; expected 39594000.0
quietly summarize value if role == "CA_2024"
assert r(N) == 1
scalar f18 = r(mean)
display "t_CA_2024 = " %20.6f f18
* f19 = pct_CA; expected -28.538425441287952
scalar f19 = (f18/f17-1)*100
display "pct_CA = " %20.6f f19
* f20 = chg_CA; expected -15812000.0
scalar f20 = f18-f17
display "chg_CA = " %20.6f f20
* f21 = t_CO_2010; expected 40499000.0
quietly summarize value if role == "CO_2010"
assert r(N) == 1
scalar f21 = r(mean)
display "t_CO_2010 = " %20.6f f21
* f22 = t_CO_2024; expected 25602000.0
quietly summarize value if role == "CO_2024"
assert r(N) == 1
scalar f22 = r(mean)
display "t_CO_2024 = " %20.6f f22
* f23 = pct_CO; expected -36.783624287019435
scalar f23 = (f22/f21-1)*100
display "pct_CO = " %20.6f f23
* f24 = chg_CO; expected -14897000.0
scalar f24 = f22-f21
display "chg_CO = " %20.6f f24
* f25 = t_CT_2010; expected 9201000.0
quietly summarize value if role == "CT_2010"
assert r(N) == 1
scalar f25 = r(mean)
display "t_CT_2010 = " %20.6f f25
* f26 = t_CT_2024; expected 11002000.0
quietly summarize value if role == "CT_2024"
assert r(N) == 1
scalar f26 = r(mean)
display "t_CT_2024 = " %20.6f f26
* f27 = pct_CT; expected 19.57395935224433
scalar f27 = (f26/f25-1)*100
display "pct_CT = " %20.6f f27
* f28 = chg_CT; expected 1801000.0
scalar f28 = f26-f25
display "chg_CT = " %20.6f f28
* f29 = t_DC_2010; expected 191000.0
quietly summarize value if role == "DC_2010"
assert r(N) == 1
scalar f29 = r(mean)
display "t_DC_2010 = " %20.6f f29
* f30 = t_DC_2024; expected 80000.0
quietly summarize value if role == "DC_2024"
assert r(N) == 1
scalar f30 = r(mean)
display "t_DC_2024 = " %20.6f f30
* f31 = pct_DC; expected -58.1151832460733
scalar f31 = (f30/f29-1)*100
display "pct_DC = " %20.6f f31
* f32 = chg_DC; expected -111000.0
scalar f32 = f30-f29
display "chg_DC = " %20.6f f32
* f33 = t_DE_2010; expected 4187000.0
quietly summarize value if role == "DE_2010"
assert r(N) == 1
scalar f33 = r(mean)
display "t_DE_2010 = " %20.6f f33
* f34 = t_DE_2024; expected 2456000.0
quietly summarize value if role == "DE_2024"
assert r(N) == 1
scalar f34 = r(mean)
display "t_DE_2024 = " %20.6f f34
* f35 = pct_DE; expected -41.34224982087413
scalar f35 = (f34/f33-1)*100
display "pct_DE = " %20.6f f35
* f36 = chg_DE; expected -1731000.0
scalar f36 = f34-f33
display "chg_DE = " %20.6f f36
* f37 = t_FL_2010; expected 123811000.0
quietly summarize value if role == "FL_2010"
assert r(N) == 1
scalar f37 = r(mean)
display "t_FL_2010 = " %20.6f f37
* f38 = t_FL_2024; expected 92505000.0
quietly summarize value if role == "FL_2024"
assert r(N) == 1
scalar f38 = r(mean)
display "t_FL_2024 = " %20.6f f38
* f39 = pct_FL; expected -25.285313905872663
scalar f39 = (f38/f37-1)*100
display "pct_FL = " %20.6f f39
* f40 = chg_FL; expected -31306000.0
scalar f40 = f38-f37
display "chg_FL = " %20.6f f40
* f41 = t_GA_2010; expected 82592000.0
quietly summarize value if role == "GA_2010"
assert r(N) == 1
scalar f41 = r(mean)
display "t_GA_2010 = " %20.6f f41
* f42 = t_GA_2024; expected 42718000.0
quietly summarize value if role == "GA_2024"
assert r(N) == 1
scalar f42 = r(mean)
display "t_GA_2024 = " %20.6f f42
* f43 = pct_GA; expected -48.278283611003495
scalar f43 = (f42/f41-1)*100
display "pct_GA = " %20.6f f43
* f44 = chg_GA; expected -39874000.0
scalar f44 = f42-f41
display "chg_GA = " %20.6f f44
* f45 = t_HI_2010; expected 8287000.0
quietly summarize value if role == "HI_2010"
assert r(N) == 1
scalar f45 = r(mean)
display "t_HI_2010 = " %20.6f f45
* f46 = t_HI_2024; expected 5938000.0
quietly summarize value if role == "HI_2024"
assert r(N) == 1
scalar f46 = r(mean)
display "t_HI_2024 = " %20.6f f46
* f47 = pct_HI; expected -28.345601544587907
scalar f47 = (f46/f45-1)*100
display "pct_HI = " %20.6f f47
* f48 = chg_HI; expected -2349000.0
scalar f48 = f46-f45
display "chg_HI = " %20.6f f48
* f49 = t_IA_2010; expected 47211000.0
quietly summarize value if role == "IA_2010"
assert r(N) == 1
scalar f49 = r(mean)
display "t_IA_2010 = " %20.6f f49
* f50 = t_IA_2024; expected 22400000.0
quietly summarize value if role == "IA_2024"
assert r(N) == 1
scalar f50 = r(mean)
display "t_IA_2024 = " %20.6f f50
* f51 = pct_IA; expected -52.553430344623074
scalar f51 = (f50/f49-1)*100
display "pct_IA = " %20.6f f51
* f52 = chg_IA; expected -24811000.0
scalar f52 = f50-f49
display "chg_IA = " %20.6f f52
* f53 = t_ID_2010; expected 1213000.0
quietly summarize value if role == "ID_2010"
assert r(N) == 1
scalar f53 = r(mean)
display "t_ID_2010 = " %20.6f f53
* f54 = t_ID_2024; expected 3482000.0
quietly summarize value if role == "ID_2024"
assert r(N) == 1
scalar f54 = r(mean)
display "t_ID_2024 = " %20.6f f54
* f55 = pct_ID; expected 187.05688375927454
scalar f55 = (f54/f53-1)*100
display "pct_ID = " %20.6f f55
* f56 = chg_ID; expected 2269000.0
scalar f56 = f54-f53
display "chg_ID = " %20.6f f56
* f57 = t_IL_2010; expected 103128000.0
quietly summarize value if role == "IL_2010"
assert r(N) == 1
scalar f57 = r(mean)
display "t_IL_2010 = " %20.6f f57
* f58 = t_IL_2024; expected 42894000.0
quietly summarize value if role == "IL_2024"
assert r(N) == 1
scalar f58 = r(mean)
display "t_IL_2024 = " %20.6f f58
* f59 = pct_IL; expected -58.40702815918082
scalar f59 = (f58/f57-1)*100
display "pct_IL = " %20.6f f59
* f60 = chg_IL; expected -60234000.0
scalar f60 = f58-f57
display "chg_IL = " %20.6f f60
* f61 = t_IN_2010; expected 116283000.0
quietly summarize value if role == "IN_2010"
assert r(N) == 1
scalar f61 = r(mean)
display "t_IN_2010 = " %20.6f f61
* f62 = t_IN_2024; expected 61437000.0
quietly summarize value if role == "IN_2024"
assert r(N) == 1
scalar f62 = r(mean)
display "t_IN_2024 = " %20.6f f62
* f63 = pct_IN; expected -47.16596579035629
scalar f63 = (f62/f61-1)*100
display "pct_IN = " %20.6f f63
* f64 = chg_IN; expected -54846000.0
scalar f64 = f62-f61
display "chg_IN = " %20.6f f64
* f65 = t_KS_2010; expected 36321000.0
quietly summarize value if role == "KS_2010"
assert r(N) == 1
scalar f65 = r(mean)
display "t_KS_2010 = " %20.6f f65
* f66 = t_KS_2024; expected 17842000.0
quietly summarize value if role == "KS_2024"
assert r(N) == 1
scalar f66 = r(mean)
display "t_KS_2024 = " %20.6f f66
* f67 = pct_KS; expected -50.87690316896561
scalar f67 = (f66/f65-1)*100
display "pct_KS = " %20.6f f67
* f68 = chg_KS; expected -18479000.0
scalar f68 = f66-f65
display "chg_KS = " %20.6f f68
* f69 = t_KY_2010; expected 93160000.0
quietly summarize value if role == "KY_2010"
assert r(N) == 1
scalar f69 = r(mean)
display "t_KY_2010 = " %20.6f f69
* f70 = t_KY_2024; expected 53086000.0
quietly summarize value if role == "KY_2024"
assert r(N) == 1
scalar f70 = r(mean)
display "t_KY_2024 = " %20.6f f70
* f71 = pct_KY; expected -43.01631601545728
scalar f71 = (f70/f69-1)*100
display "pct_KY = " %20.6f f71
* f72 = chg_KY; expected -40074000.0
scalar f72 = f70-f69
display "chg_KY = " %20.6f f72
* f73 = t_LA_2010; expected 58706000.0
quietly summarize value if role == "LA_2010"
assert r(N) == 1
scalar f73 = r(mean)
display "t_LA_2010 = " %20.6f f73
* f74 = t_LA_2024; expected 41958000.0
quietly summarize value if role == "LA_2024"
assert r(N) == 1
scalar f74 = r(mean)
display "t_LA_2024 = " %20.6f f74
* f75 = pct_LA; expected -28.52860014308588
scalar f75 = (f74/f73-1)*100
display "pct_LA = " %20.6f f75
* f76 = chg_LA; expected -16748000.0
scalar f76 = f74-f73
display "chg_LA = " %20.6f f76
* f77 = t_MA_2010; expected 20291000.0
quietly summarize value if role == "MA_2010"
assert r(N) == 1
scalar f77 = r(mean)
display "t_MA_2010 = " %20.6f f77
* f78 = t_MA_2024; expected 8895000.0
quietly summarize value if role == "MA_2024"
assert r(N) == 1
scalar f78 = r(mean)
display "t_MA_2024 = " %20.6f f78
* f79 = pct_MA; expected -56.162830811689915
scalar f79 = (f78/f77-1)*100
display "pct_MA = " %20.6f f79
* f80 = chg_MA; expected -11396000.0
scalar f80 = f78-f77
display "chg_MA = " %20.6f f80
* f81 = t_MD_2010; expected 26369000.0
quietly summarize value if role == "MD_2010"
assert r(N) == 1
scalar f81 = r(mean)
display "t_MD_2010 = " %20.6f f81
* f82 = t_MD_2024; expected 9718000.0
quietly summarize value if role == "MD_2024"
assert r(N) == 1
scalar f82 = r(mean)
display "t_MD_2024 = " %20.6f f82
* f83 = pct_MD; expected -63.14611854829535
scalar f83 = (f82/f81-1)*100
display "pct_MD = " %20.6f f83
* f84 = chg_MD; expected -16651000.0
scalar f84 = f82-f81
display "chg_MD = " %20.6f f84
* f85 = t_ME_2010; expected 4948000.0
quietly summarize value if role == "ME_2010"
assert r(N) == 1
scalar f85 = r(mean)
display "t_ME_2010 = " %20.6f f85
* f86 = t_ME_2024; expected 3245000.0
quietly summarize value if role == "ME_2024"
assert r(N) == 1
scalar f86 = r(mean)
display "t_ME_2024 = " %20.6f f86
* f87 = pct_ME; expected -34.41794664510913
scalar f87 = (f86/f85-1)*100
display "pct_ME = " %20.6f f87
* f88 = chg_ME; expected -1703000.0
scalar f88 = f86-f85
display "chg_ME = " %20.6f f88
* f89 = t_MI_2010; expected 74480000.0
quietly summarize value if role == "MI_2010"
assert r(N) == 1
scalar f89 = r(mean)
display "t_MI_2010 = " %20.6f f89
* f90 = t_MI_2024; expected 54012000.0
quietly summarize value if role == "MI_2024"
assert r(N) == 1
scalar f90 = r(mean)
display "t_MI_2024 = " %20.6f f90
* f91 = pct_MI; expected -27.481203007518793
scalar f91 = (f90/f89-1)*100
display "pct_MI = " %20.6f f91
* f92 = chg_MI; expected -20468000.0
scalar f92 = f90-f89
display "chg_MI = " %20.6f f92
* f93 = t_MN_2010; expected 32946000.0
quietly summarize value if role == "MN_2010"
assert r(N) == 1
scalar f93 = r(mean)
display "t_MN_2010 = " %20.6f f93
* f94 = t_MN_2024; expected 20391000.0
quietly summarize value if role == "MN_2024"
assert r(N) == 1
scalar f94 = r(mean)
display "t_MN_2024 = " %20.6f f94
* f95 = pct_MN; expected -38.10781278455655
scalar f95 = (f94/f93-1)*100
display "pct_MN = " %20.6f f95
* f96 = chg_MN; expected -12555000.0
scalar f96 = f94-f93
display "chg_MN = " %20.6f f96
* f97 = t_MO_2010; expected 78815000.0
quietly summarize value if role == "MO_2010"
assert r(N) == 1
scalar f97 = r(mean)
display "t_MO_2010 = " %20.6f f97
* f98 = t_MO_2024; expected 44270000.0
quietly summarize value if role == "MO_2024"
assert r(N) == 1
scalar f98 = r(mean)
display "t_MO_2024 = " %20.6f f98
* f99 = pct_MO; expected -43.83048912009136
scalar f99 = (f98/f97-1)*100
display "pct_MO = " %20.6f f99
* f100 = chg_MO; expected -34545000.0
scalar f100 = f98-f97
display "chg_MO = " %20.6f f100
* f101 = t_MS_2010; expected 26845000.0
quietly summarize value if role == "MS_2010"
assert r(N) == 1
scalar f101 = r(mean)
display "t_MS_2010 = " %20.6f f101
* f102 = t_MS_2024; expected 27914000.0
quietly summarize value if role == "MS_2024"
assert r(N) == 1
scalar f102 = r(mean)
display "t_MS_2024 = " %20.6f f102
* f103 = pct_MS; expected 3.9821195753399152
scalar f103 = (f102/f101-1)*100
display "pct_MS = " %20.6f f103
* f104 = chg_MS; expected 1069000.0
scalar f104 = f102-f101
display "chg_MS = " %20.6f f104
* f105 = t_MT_2010; expected 20370000.0
quietly summarize value if role == "MT_2010"
assert r(N) == 1
scalar f105 = r(mean)
display "t_MT_2010 = " %20.6f f105
* f106 = t_MT_2024; expected 11839000.0
quietly summarize value if role == "MT_2024"
assert r(N) == 1
scalar f106 = r(mean)
display "t_MT_2024 = " %20.6f f106
* f107 = pct_MT; expected -41.88021600392734
scalar f107 = (f106/f105-1)*100
display "pct_MT = " %20.6f f107
* f108 = chg_MT; expected -8531000.0
scalar f108 = f106-f105
display "chg_MT = " %20.6f f108
* f109 = t_NC_2010; expected 73241000.0
quietly summarize value if role == "NC_2010"
assert r(N) == 1
scalar f109 = r(mean)
display "t_NC_2010 = " %20.6f f109
* f110 = t_NC_2024; expected 41129000.0
quietly summarize value if role == "NC_2024"
assert r(N) == 1
scalar f110 = r(mean)
display "t_NC_2024 = " %20.6f f110
* f111 = pct_NC; expected -43.84429486216737
scalar f111 = (f110/f109-1)*100
display "pct_NC = " %20.6f f111
* f112 = chg_NC; expected -32112000.0
scalar f112 = f110-f109
display "chg_NC = " %20.6f f112
* f113 = t_ND_2010; expected 31064000.0
quietly summarize value if role == "ND_2010"
assert r(N) == 1
scalar f113 = r(mean)
display "t_ND_2010 = " %20.6f f113
* f114 = t_ND_2024; expected 27555000.0
quietly summarize value if role == "ND_2024"
assert r(N) == 1
scalar f114 = r(mean)
display "t_ND_2024 = " %20.6f f114
* f115 = pct_ND; expected -11.296033994334277
scalar f115 = (f114/f113-1)*100
display "pct_ND = " %20.6f f115
* f116 = chg_ND; expected -3509000.0
scalar f116 = f114-f113
display "chg_ND = " %20.6f f116
* f117 = t_NE_2010; expected 24461000.0
quietly summarize value if role == "NE_2010"
assert r(N) == 1
scalar f117 = r(mean)
display "t_NE_2010 = " %20.6f f117
* f118 = t_NE_2024; expected 18303000.0
quietly summarize value if role == "NE_2024"
assert r(N) == 1
scalar f118 = r(mean)
display "t_NE_2024 = " %20.6f f118
* f119 = pct_NE; expected -25.174767998037694
scalar f119 = (f118/f117-1)*100
display "pct_NE = " %20.6f f119
* f120 = chg_NE; expected -6158000.0
scalar f120 = f118-f117
display "chg_NE = " %20.6f f120
* f121 = t_NH_2010; expected 5551000.0
quietly summarize value if role == "NH_2010"
assert r(N) == 1
scalar f121 = r(mean)
display "t_NH_2010 = " %20.6f f121
* f122 = t_NH_2024; expected 2159000.0
quietly summarize value if role == "NH_2024"
assert r(N) == 1
scalar f122 = r(mean)
display "t_NH_2024 = " %20.6f f122
* f123 = pct_NH; expected -61.106107007746346
scalar f123 = (f122/f121-1)*100
display "pct_NH = " %20.6f f123
* f124 = chg_NH; expected -3392000.0
scalar f124 = f122-f121
display "chg_NH = " %20.6f f124
* f125 = t_NJ_2010; expected 19160000.0
quietly summarize value if role == "NJ_2010"
assert r(N) == 1
scalar f125 = r(mean)
display "t_NJ_2010 = " %20.6f f125
* f126 = t_NJ_2024; expected 13861000.0
quietly summarize value if role == "NJ_2024"
assert r(N) == 1
scalar f126 = r(mean)
display "t_NJ_2024 = " %20.6f f126
* f127 = pct_NJ; expected -27.656576200417536
scalar f127 = (f126/f125-1)*100
display "pct_NJ = " %20.6f f127
* f128 = chg_NJ; expected -5299000.0
scalar f128 = f126-f125
display "chg_NJ = " %20.6f f128
* f129 = t_NM_2010; expected 29379000.0
quietly summarize value if role == "NM_2010"
assert r(N) == 1
scalar f129 = r(mean)
display "t_NM_2010 = " %20.6f f129
* f130 = t_NM_2024; expected 13402000.0
quietly summarize value if role == "NM_2024"
assert r(N) == 1
scalar f130 = r(mean)
display "t_NM_2024 = " %20.6f f130
* f131 = pct_NM; expected -54.3823819735185
scalar f131 = (f130/f129-1)*100
display "pct_NM = " %20.6f f131
* f132 = chg_NM; expected -15977000.0
scalar f132 = f130-f129
display "chg_NM = " %20.6f f132
* f133 = t_NV_2010; expected 17020000.0
quietly summarize value if role == "NV_2010"
assert r(N) == 1
scalar f133 = r(mean)
display "t_NV_2010 = " %20.6f f133
* f134 = t_NV_2024; expected 13068000.0
quietly summarize value if role == "NV_2024"
assert r(N) == 1
scalar f134 = r(mean)
display "t_NV_2024 = " %20.6f f134
* f135 = pct_NV; expected -23.219741480611045
scalar f135 = (f134/f133-1)*100
display "pct_NV = " %20.6f f135
* f136 = chg_NV; expected -3952000.0
scalar f136 = f134-f133
display "chg_NV = " %20.6f f136
* f137 = t_NY_2010; expected 41584000.0
quietly summarize value if role == "NY_2010"
assert r(N) == 1
scalar f137 = r(mean)
display "t_NY_2010 = " %20.6f f137
* f138 = t_NY_2024; expected 31513000.0
quietly summarize value if role == "NY_2024"
assert r(N) == 1
scalar f138 = r(mean)
display "t_NY_2024 = " %20.6f f138
* f139 = pct_NY; expected -24.21844940361677
scalar f139 = (f138/f137-1)*100
display "pct_NY = " %20.6f f139
* f140 = chg_NY; expected -10071000.0
scalar f140 = f138-f137
display "chg_NY = " %20.6f f140
* f141 = t_OH_2010; expected 121964000.0
quietly summarize value if role == "OH_2010"
assert r(N) == 1
scalar f141 = r(mean)
display "t_OH_2010 = " %20.6f f141
* f142 = t_OH_2024; expected 65214000.0
quietly summarize value if role == "OH_2024"
assert r(N) == 1
scalar f142 = r(mean)
display "t_OH_2024 = " %20.6f f142
* f143 = pct_OH; expected -46.53012364304221
scalar f143 = (f142/f141-1)*100
display "pct_OH = " %20.6f f143
* f144 = chg_OH; expected -56750000.0
scalar f144 = f142-f141
display "chg_OH = " %20.6f f144
* f145 = t_OK_2010; expected 49536000.0
quietly summarize value if role == "OK_2010"
assert r(N) == 1
scalar f145 = r(mean)
display "t_OK_2010 = " %20.6f f145
* f146 = t_OK_2024; expected 28769000.0
quietly summarize value if role == "OK_2024"
assert r(N) == 1
scalar f146 = r(mean)
display "t_OK_2024 = " %20.6f f146
* f147 = pct_OK; expected -41.92304586563308
scalar f147 = (f146/f145-1)*100
display "pct_OK = " %20.6f f147
* f148 = chg_OK; expected -20767000.0
scalar f148 = f146-f145
display "chg_OK = " %20.6f f148
* f149 = t_OR_2010; expected 10094000.0
quietly summarize value if role == "OR_2010"
assert r(N) == 1
scalar f149 = r(mean)
display "t_OR_2010 = " %20.6f f149
* f150 = t_OR_2024; expected 10351000.0
quietly summarize value if role == "OR_2024"
assert r(N) == 1
scalar f150 = r(mean)
display "t_OR_2024 = " %20.6f f150
* f151 = pct_OR; expected 2.5460669704775007
scalar f151 = (f150/f149-1)*100
display "pct_OR = " %20.6f f151
* f152 = chg_OR; expected 257000.0
scalar f152 = f150-f149
display "chg_OR = " %20.6f f152
* f153 = t_PA_2010; expected 122830000.0
quietly summarize value if role == "PA_2010"
assert r(N) == 1
scalar f153 = r(mean)
display "t_PA_2010 = " %20.6f f153
* f154 = t_PA_2024; expected 72323000.0
quietly summarize value if role == "PA_2024"
assert r(N) == 1
scalar f154 = r(mean)
display "t_PA_2024 = " %20.6f f154
* f155 = pct_PA; expected -41.11943336318489
scalar f155 = (f154/f153-1)*100
display "pct_PA = " %20.6f f155
* f156 = chg_PA; expected -50507000.0
scalar f156 = f154-f153
display "chg_PA = " %20.6f f156
* f157 = t_RI_2010; expected 3217000.0
quietly summarize value if role == "RI_2010"
assert r(N) == 1
scalar f157 = r(mean)
display "t_RI_2010 = " %20.6f f157
* f158 = t_RI_2024; expected 3680000.0
quietly summarize value if role == "RI_2024"
assert r(N) == 1
scalar f158 = r(mean)
display "t_RI_2024 = " %20.6f f158
* f159 = pct_RI; expected 14.392290954305253
scalar f159 = (f158/f157-1)*100
display "pct_RI = " %20.6f f159
* f160 = chg_RI; expected 463000.0
scalar f160 = f158-f157
display "chg_RI = " %20.6f f160
* f161 = t_SC_2010; expected 41364000.0
quietly summarize value if role == "SC_2010"
assert r(N) == 1
scalar f161 = r(mean)
display "t_SC_2010 = " %20.6f f161
* f162 = t_SC_2024; expected 26896000.0
quietly summarize value if role == "SC_2024"
assert r(N) == 1
scalar f162 = r(mean)
display "t_SC_2024 = " %20.6f f162
* f163 = pct_SC; expected -34.9772749250556
scalar f163 = (f162/f161-1)*100
display "pct_SC = " %20.6f f163
* f164 = chg_SC; expected -14468000.0
scalar f164 = f162-f161
display "chg_SC = " %20.6f f164
* f165 = t_SD_2010; expected 3611000.0
quietly summarize value if role == "SD_2010"
assert r(N) == 1
scalar f165 = r(mean)
display "t_SD_2010 = " %20.6f f165
* f166 = t_SD_2024; expected 3016000.0
quietly summarize value if role == "SD_2024"
assert r(N) == 1
scalar f166 = r(mean)
display "t_SD_2024 = " %20.6f f166
* f167 = pct_SD; expected -16.477430074771526
scalar f167 = (f166/f165-1)*100
display "pct_SD = " %20.6f f167
* f168 = chg_SD; expected -595000.0
scalar f168 = f166-f165
display "chg_SD = " %20.6f f168
* f169 = t_TN_2010; expected 48196000.0
quietly summarize value if role == "TN_2010"
assert r(N) == 1
scalar f169 = r(mean)
display "t_TN_2010 = " %20.6f f169
* f170 = t_TN_2024; expected 27840000.0
quietly summarize value if role == "TN_2024"
assert r(N) == 1
scalar f170 = r(mean)
display "t_TN_2024 = " %20.6f f170
* f171 = pct_TN; expected -42.23587019669682
scalar f171 = (f170/f169-1)*100
display "pct_TN = " %20.6f f171
* f172 = chg_TN; expected -20356000.0
scalar f172 = f170-f169
display "chg_TN = " %20.6f f172
* f173 = t_TX_2010; expected 251409000.0
quietly summarize value if role == "TX_2010"
assert r(N) == 1
scalar f173 = r(mean)
display "t_TX_2010 = " %20.6f f173
* f174 = t_TX_2024; expected 211902000.0
quietly summarize value if role == "TX_2024"
assert r(N) == 1
scalar f174 = r(mean)
display "t_TX_2024 = " %20.6f f174
* f175 = pct_TX; expected -15.714234573941265
scalar f175 = (f174/f173-1)*100
display "pct_TX = " %20.6f f175
* f176 = chg_TX; expected -39507000.0
scalar f176 = f174-f173
display "chg_TX = " %20.6f f176
* f177 = t_UT_2010; expected 35519000.0
quietly summarize value if role == "UT_2010"
assert r(N) == 1
scalar f177 = r(mean)
display "t_UT_2010 = " %20.6f f177
* f178 = t_UT_2024; expected 21120000.0
quietly summarize value if role == "UT_2024"
assert r(N) == 1
scalar f178 = r(mean)
display "t_UT_2024 = " %20.6f f178
* f179 = pct_UT; expected -40.53886652214308
scalar f179 = (f178/f177-1)*100
display "pct_UT = " %20.6f f179
* f180 = chg_UT; expected -14399000.0
scalar f180 = f178-f177
display "chg_UT = " %20.6f f180
* f181 = t_VA_2010; expected 39719000.0
quietly summarize value if role == "VA_2010"
assert r(N) == 1
scalar f181 = r(mean)
display "t_VA_2010 = " %20.6f f181
* f182 = t_VA_2024; expected 29439000.0
quietly summarize value if role == "VA_2024"
assert r(N) == 1
scalar f182 = r(mean)
display "t_VA_2024 = " %20.6f f182
* f183 = pct_VA; expected -25.881819783982472
scalar f183 = (f182/f181-1)*100
display "pct_VA = " %20.6f f183
* f184 = chg_VA; expected -10280000.0
scalar f184 = f182-f181
display "chg_VA = " %20.6f f184
* f185 = t_VT_2010; expected 8000.0
quietly summarize value if role == "VT_2010"
assert r(N) == 1
scalar f185 = r(mean)
display "t_VT_2010 = " %20.6f f185
* f186 = t_VT_2024; expected 8000.0
quietly summarize value if role == "VT_2024"
assert r(N) == 1
scalar f186 = r(mean)
display "t_VT_2024 = " %20.6f f186
* f187 = pct_VT; expected 0.0
scalar f187 = (f186/f185-1)*100
display "pct_VT = " %20.6f f187
* f188 = chg_VT; expected 0.0
scalar f188 = f186-f185
display "chg_VT = " %20.6f f188
* f189 = t_WA_2010; expected 13984000.0
quietly summarize value if role == "WA_2010"
assert r(N) == 1
scalar f189 = r(mean)
display "t_WA_2010 = " %20.6f f189
* f190 = t_WA_2024; expected 11610000.0
quietly summarize value if role == "WA_2024"
assert r(N) == 1
scalar f190 = r(mean)
display "t_WA_2024 = " %20.6f f190
* f191 = pct_WA; expected -16.976544622425628
scalar f191 = (f190/f189-1)*100
display "pct_WA = " %20.6f f191
* f192 = chg_WA; expected -2374000.0
scalar f192 = f190-f189
display "chg_WA = " %20.6f f192
* f193 = t_WI_2010; expected 47238000.0
quietly summarize value if role == "WI_2010"
assert r(N) == 1
scalar f193 = r(mean)
display "t_WI_2010 = " %20.6f f193
* f194 = t_WI_2024; expected 32335000.0
quietly summarize value if role == "WI_2024"
assert r(N) == 1
scalar f194 = r(mean)
display "t_WI_2024 = " %20.6f f194
* f195 = pct_WI; expected -31.54875312248614
scalar f195 = (f194/f193-1)*100
display "pct_WI = " %20.6f f195
* f196 = chg_WI; expected -14903000.0
scalar f196 = f194-f193
display "chg_WI = " %20.6f f196
* f197 = t_WV_2010; expected 74283000.0
quietly summarize value if role == "WV_2010"
assert r(N) == 1
scalar f197 = r(mean)
display "t_WV_2010 = " %20.6f f197
* f198 = t_WV_2024; expected 43967000.0
quietly summarize value if role == "WV_2024"
assert r(N) == 1
scalar f198 = r(mean)
display "t_WV_2024 = " %20.6f f198
* f199 = pct_WV; expected -40.81149118910115
scalar f199 = (f198/f197-1)*100
display "pct_WV = " %20.6f f199
* f200 = chg_WV; expected -30316000.0
scalar f200 = f198-f197
display "chg_WV = " %20.6f f200
* f201 = t_WY_2010; expected 45703000.0
quietly summarize value if role == "WY_2010"
assert r(N) == 1
scalar f201 = r(mean)
display "t_WY_2010 = " %20.6f f201
* f202 = t_WY_2024; expected 31905000.0
quietly summarize value if role == "WY_2024"
assert r(N) == 1
scalar f202 = r(mean)
display "t_WY_2024 = " %20.6f f202
* f203 = pct_WY; expected -30.190578299017567
scalar f203 = (f202/f201-1)*100
display "pct_WY = " %20.6f f203
* f204 = chg_WY; expected -13798000.0
scalar f204 = f202-f201
display "chg_WY = " %20.6f f204
* f205 = t_US_2010; expected 2388596000.0
quietly summarize value if role == "US_2010"
assert r(N) == 1
scalar f205 = r(mean)
display "t_US_2010 = " %20.6f f205
* f206 = t_US_2024; expected 1537073000.0
quietly summarize value if role == "US_2024"
assert r(N) == 1
scalar f206 = r(mean)
display "t_US_2024 = " %20.6f f206
* f207 = pct_US; expected -35.64951963412817
scalar f207 = (f206/f205-1)*100
display "pct_US = " %20.6f f207
* f208 = chg_US; expected -851523000.0
scalar f208 = f206-f205
display "chg_US = " %20.6f f208
