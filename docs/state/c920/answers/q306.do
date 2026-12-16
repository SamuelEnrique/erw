* Reprint the figures of question q306 of chain 920 from q306.csv (Stata; not run here).
* Are more American homes connecting to natural gas each year, or fewer, and in which states did their number fall?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q306.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_2004; expected 62496134.0
quietly summarize value if role == "us_2004"
assert r(N) == 1
scalar f1 = r(mean)
display "us_2004 = " %20.6f f1
* f2 = us_2005; expected 63616827.0
quietly summarize value if role == "us_2005"
assert r(N) == 1
scalar f2 = r(mean)
display "us_2005 = " %20.6f f2
* f3 = us_2006; expected 64166280.0
quietly summarize value if role == "us_2006"
assert r(N) == 1
scalar f3 = r(mean)
display "us_2006 = " %20.6f f3
* f4 = us_2007; expected 64964769.0
quietly summarize value if role == "us_2007"
assert r(N) == 1
scalar f4 = r(mean)
display "us_2007 = " %20.6f f4
* f5 = us_2008; expected 65073996.0
quietly summarize value if role == "us_2008"
assert r(N) == 1
scalar f5 = r(mean)
display "us_2008 = " %20.6f f5
* f6 = us_2009; expected 65329582.0
quietly summarize value if role == "us_2009"
assert r(N) == 1
scalar f6 = r(mean)
display "us_2009 = " %20.6f f6
* f7 = us_2010; expected 65542345.0
quietly summarize value if role == "us_2010"
assert r(N) == 1
scalar f7 = r(mean)
display "us_2010 = " %20.6f f7
* f8 = us_2011; expected 65940522.0
quietly summarize value if role == "us_2011"
assert r(N) == 1
scalar f8 = r(mean)
display "us_2011 = " %20.6f f8
* f9 = us_2012; expected 66375134.0
quietly summarize value if role == "us_2012"
assert r(N) == 1
scalar f9 = r(mean)
display "us_2012 = " %20.6f f9
* f10 = us_2013; expected 66812393.0
quietly summarize value if role == "us_2013"
assert r(N) == 1
scalar f10 = r(mean)
display "us_2013 = " %20.6f f10
* f11 = us_2014; expected 67196751.0
quietly summarize value if role == "us_2014"
assert r(N) == 1
scalar f11 = r(mean)
display "us_2014 = " %20.6f f11
* f12 = us_2015; expected 67923465.0
quietly summarize value if role == "us_2015"
assert r(N) == 1
scalar f12 = r(mean)
display "us_2015 = " %20.6f f12
* f13 = us_2016; expected 68433125.0
quietly summarize value if role == "us_2016"
assert r(N) == 1
scalar f13 = r(mean)
display "us_2016 = " %20.6f f13
* f14 = us_2017; expected 69067541.0
quietly summarize value if role == "us_2017"
assert r(N) == 1
scalar f14 = r(mean)
display "us_2017 = " %20.6f f14
* f15 = us_2018; expected 69737549.0
quietly summarize value if role == "us_2018"
assert r(N) == 1
scalar f15 = r(mean)
display "us_2018 = " %20.6f f15
* f16 = us_2019; expected 70431299.0
quietly summarize value if role == "us_2019"
assert r(N) == 1
scalar f16 = r(mean)
display "us_2019 = " %20.6f f16
* f17 = us_2020; expected 71540659.0
quietly summarize value if role == "us_2020"
assert r(N) == 1
scalar f17 = r(mean)
display "us_2020 = " %20.6f f17
* f18 = us_2021; expected 71951957.0
quietly summarize value if role == "us_2021"
assert r(N) == 1
scalar f18 = r(mean)
display "us_2021 = " %20.6f f18
* f19 = us_2022; expected 72525043.0
quietly summarize value if role == "us_2022"
assert r(N) == 1
scalar f19 = r(mean)
display "us_2022 = " %20.6f f19
* f20 = us_2023; expected 73275155.0
quietly summarize value if role == "us_2023"
assert r(N) == 1
scalar f20 = r(mean)
display "us_2023 = " %20.6f f20
* f21 = us_2024; expected 73719064.0
quietly summarize value if role == "us_2024"
assert r(N) == 1
scalar f21 = r(mean)
display "us_2024 = " %20.6f f21
* f22 = us_pct_10y; expected 9.706292198561805
scalar f22 = (f21/f11-1)*100
display "us_pct_10y = " %20.6f f22
* f23 = us_add_10y; expected 6522313.0
scalar f23 = f21-f11
display "us_add_10y = " %20.6f f23
* f24 = us_pct_1y; expected 0.6058110692498619
scalar f24 = (f21/f20-1)*100
display "us_pct_1y = " %20.6f f24
* f25 = AK_2014; expected 126416.0
quietly summarize value if role == "AK_2014"
assert r(N) == 1
scalar f25 = r(mean)
display "AK_2014 = " %20.6f f25
* f26 = AK_2024; expected 143614.0
quietly summarize value if role == "AK_2024"
assert r(N) == 1
scalar f26 = r(mean)
display "AK_2024 = " %20.6f f26
* f27 = pct_AK; expected 13.604290596127067
scalar f27 = (f26/f25-1)*100
display "pct_AK = " %20.6f f27
* f28 = AL_2014; expected 769900.0
quietly summarize value if role == "AL_2014"
assert r(N) == 1
scalar f28 = r(mean)
display "AL_2014 = " %20.6f f28
* f29 = AL_2024; expected 799428.0
quietly summarize value if role == "AL_2024"
assert r(N) == 1
scalar f29 = r(mean)
display "AL_2024 = " %20.6f f29
* f30 = pct_AL; expected 3.8353032861410563
scalar f30 = (f29/f28-1)*100
display "pct_AL = " %20.6f f30
* f31 = AR_2014; expected 549034.0
quietly summarize value if role == "AR_2014"
assert r(N) == 1
scalar f31 = r(mean)
display "AR_2014 = " %20.6f f31
* f32 = AR_2024; expected 568727.0
quietly summarize value if role == "AR_2024"
assert r(N) == 1
scalar f32 = r(mean)
display "AR_2024 = " %20.6f f32
* f33 = pct_AR; expected 3.5868452591278466
scalar f33 = (f32/f31-1)*100
display "pct_AR = " %20.6f f33
* f34 = AZ_2014; expected 1186794.0
quietly summarize value if role == "AZ_2014"
assert r(N) == 1
scalar f34 = r(mean)
display "AZ_2014 = " %20.6f f34
* f35 = AZ_2024; expected 1395584.0
quietly summarize value if role == "AZ_2024"
assert r(N) == 1
scalar f35 = r(mean)
display "AZ_2024 = " %20.6f f35
* f36 = pct_AZ; expected 17.592775157272445
scalar f36 = (f35/f34-1)*100
display "pct_AZ = " %20.6f f36
* f37 = CA_2014; expected 10781720.0
quietly summarize value if role == "CA_2014"
assert r(N) == 1
scalar f37 = r(mean)
display "CA_2014 = " %20.6f f37
* f38 = CA_2024; expected 11428636.0
quietly summarize value if role == "CA_2024"
assert r(N) == 1
scalar f38 = r(mean)
display "CA_2024 = " %20.6f f38
* f39 = pct_CA; expected 6.0001187194622
scalar f39 = (f38/f37-1)*100
display "pct_CA = " %20.6f f39
* f40 = CO_2014; expected 1690581.0
quietly summarize value if role == "CO_2014"
assert r(N) == 1
scalar f40 = r(mean)
display "CO_2014 = " %20.6f f40
* f41 = CO_2024; expected 1937980.0
quietly summarize value if role == "CO_2024"
assert r(N) == 1
scalar f41 = r(mean)
display "CO_2024 = " %20.6f f41
* f42 = pct_CO; expected 14.633963116821969
scalar f42 = (f41/f40-1)*100
display "pct_CO = " %20.6f f42
* f43 = CT_2014; expected 522658.0
quietly summarize value if role == "CT_2014"
assert r(N) == 1
scalar f43 = r(mean)
display "CT_2014 = " %20.6f f43
* f44 = CT_2024; expected 597512.0
quietly summarize value if role == "CT_2024"
assert r(N) == 1
scalar f44 = r(mean)
display "CT_2024 = " %20.6f f44
* f45 = pct_CT; expected 14.321793601169407
scalar f45 = (f44/f43-1)*100
display "pct_CT = " %20.6f f45
* f46 = DC_2014; expected 147877.0
quietly summarize value if role == "DC_2014"
assert r(N) == 1
scalar f46 = r(mean)
display "DC_2014 = " %20.6f f46
* f47 = DC_2024; expected 153561.0
quietly summarize value if role == "DC_2024"
assert r(N) == 1
scalar f47 = r(mean)
display "DC_2024 = " %20.6f f47
* f48 = pct_DC; expected 3.843734995976389
scalar f48 = (f47/f46-1)*100
display "pct_DC = " %20.6f f48
* f49 = DE_2014; expected 158502.0
quietly summarize value if role == "DE_2014"
assert r(N) == 1
scalar f49 = r(mean)
display "DE_2014 = " %20.6f f49
* f50 = DE_2024; expected 203443.0
quietly summarize value if role == "DE_2024"
assert r(N) == 1
scalar f50 = r(mean)
display "DE_2024 = " %20.6f f50
* f51 = pct_DE; expected 28.3535854437168
scalar f51 = (f50/f49-1)*100
display "pct_DE = " %20.6f f51
* f52 = FL_2014; expected 703535.0
quietly summarize value if role == "FL_2014"
assert r(N) == 1
scalar f52 = r(mean)
display "FL_2014 = " %20.6f f52
* f53 = FL_2024; expected 945906.0
quietly summarize value if role == "FL_2024"
assert r(N) == 1
scalar f53 = r(mean)
display "FL_2024 = " %20.6f f53
* f54 = pct_FL; expected 34.45045377984037
scalar f54 = (f53/f52-1)*100
display "pct_FL = " %20.6f f54
* f55 = GA_2014; expected 1759394.0
quietly summarize value if role == "GA_2014"
assert r(N) == 1
scalar f55 = r(mean)
display "GA_2014 = " %20.6f f55
* f56 = GA_2024; expected 1915244.0
quietly summarize value if role == "GA_2024"
assert r(N) == 1
scalar f56 = r(mean)
display "GA_2024 = " %20.6f f56
* f57 = pct_GA; expected 8.858163663170382
scalar f57 = (f56/f55-1)*100
display "pct_GA = " %20.6f f57
* f58 = HI_2014; expected 28919.0
quietly summarize value if role == "HI_2014"
assert r(N) == 1
scalar f58 = r(mean)
display "HI_2014 = " %20.6f f58
* f59 = HI_2024; expected 28624.0
quietly summarize value if role == "HI_2024"
assert r(N) == 1
scalar f59 = r(mean)
display "HI_2024 = " %20.6f f59
* f60 = pct_HI; expected -1.0200905978768326
scalar f60 = (f59/f58-1)*100
display "pct_HI = " %20.6f f60
* f61 = IA_2014; expected 900420.0
quietly summarize value if role == "IA_2014"
assert r(N) == 1
scalar f61 = r(mean)
display "IA_2014 = " %20.6f f61
* f62 = IA_2024; expected 969793.0
quietly summarize value if role == "IA_2024"
assert r(N) == 1
scalar f62 = r(mean)
display "IA_2024 = " %20.6f f62
* f63 = pct_IA; expected 7.704515670464884
scalar f63 = (f62/f61-1)*100
display "pct_IA = " %20.6f f63
* f64 = ID_2014; expected 367394.0
quietly summarize value if role == "ID_2014"
assert r(N) == 1
scalar f64 = r(mean)
display "ID_2014 = " %20.6f f64
* f65 = ID_2024; expected 475518.0
quietly summarize value if role == "ID_2024"
assert r(N) == 1
scalar f65 = r(mean)
display "ID_2024 = " %20.6f f65
* f66 = pct_ID; expected 29.42998524744551
scalar f66 = (f65/f64-1)*100
display "pct_ID = " %20.6f f66
* f67 = IL_2014; expected 3870670.0
quietly summarize value if role == "IL_2014"
assert r(N) == 1
scalar f67 = r(mean)
display "IL_2014 = " %20.6f f67
* f68 = IL_2024; expected 4002563.0
quietly summarize value if role == "IL_2024"
assert r(N) == 1
scalar f68 = r(mean)
display "IL_2024 = " %20.6f f68
* f69 = pct_IL; expected 3.4074979267155303
scalar f69 = (f68/f67-1)*100
display "pct_IL = " %20.6f f69
* f70 = IN_2014; expected 1693267.0
quietly summarize value if role == "IN_2014"
assert r(N) == 1
scalar f70 = r(mean)
display "IN_2014 = " %20.6f f70
* f71 = IN_2024; expected 1866080.0
quietly summarize value if role == "IN_2024"
assert r(N) == 1
scalar f71 = r(mean)
display "IN_2024 = " %20.6f f71
* f72 = pct_IN; expected 10.205891923719058
scalar f72 = (f71/f70-1)*100
display "pct_IN = " %20.6f f72
* f73 = KS_2014; expected 860441.0
quietly summarize value if role == "KS_2014"
assert r(N) == 1
scalar f73 = r(mean)
display "KS_2014 = " %20.6f f73
* f74 = KS_2024; expected 892739.0
quietly summarize value if role == "KS_2024"
assert r(N) == 1
scalar f74 = r(mean)
display "KS_2024 = " %20.6f f74
* f75 = pct_KS; expected 3.75365655518507
scalar f75 = (f74/f73-1)*100
display "pct_KS = " %20.6f f75
* f76 = KY_2014; expected 761935.0
quietly summarize value if role == "KY_2014"
assert r(N) == 1
scalar f76 = r(mean)
display "KY_2014 = " %20.6f f76
* f77 = KY_2024; expected 795860.0
quietly summarize value if role == "KY_2024"
assert r(N) == 1
scalar f77 = r(mean)
display "KY_2024 = " %20.6f f77
* f78 = pct_KY; expected 4.452479542218168
scalar f78 = (f77/f76-1)*100
display "pct_KY = " %20.6f f78
* f79 = LA_2014; expected 903686.0
quietly summarize value if role == "LA_2014"
assert r(N) == 1
scalar f79 = r(mean)
display "LA_2014 = " %20.6f f79
* f80 = LA_2024; expected 927737.0
quietly summarize value if role == "LA_2024"
assert r(N) == 1
scalar f80 = r(mean)
display "LA_2024 = " %20.6f f80
* f81 = pct_LA; expected 2.661433285455339
scalar f81 = (f80/f79-1)*100
display "pct_LA = " %20.6f f81
* f82 = MA_2014; expected 1461350.0
quietly summarize value if role == "MA_2014"
assert r(N) == 1
scalar f82 = r(mean)
display "MA_2014 = " %20.6f f82
* f83 = MA_2024; expected 1604279.0
quietly summarize value if role == "MA_2024"
assert r(N) == 1
scalar f83 = r(mean)
display "MA_2024 = " %20.6f f83
* f84 = pct_MA; expected 9.780613815992067
scalar f84 = (f83/f82-1)*100
display "pct_MA = " %20.6f f84
* f85 = MD_2014; expected 1101292.0
quietly summarize value if role == "MD_2014"
assert r(N) == 1
scalar f85 = r(mean)
display "MD_2014 = " %20.6f f85
* f86 = MD_2024; expected 1210355.0
quietly summarize value if role == "MD_2024"
assert r(N) == 1
scalar f86 = r(mean)
display "MD_2024 = " %20.6f f86
* f87 = pct_MD; expected 9.903186439200496
scalar f87 = (f86/f85-1)*100
display "pct_MD = " %20.6f f87
* f88 = ME_2014; expected 27047.0
quietly summarize value if role == "ME_2014"
assert r(N) == 1
scalar f88 = r(mean)
display "ME_2014 = " %20.6f f88
* f89 = ME_2024; expected 42989.0
quietly summarize value if role == "ME_2024"
assert r(N) == 1
scalar f89 = r(mean)
display "ME_2024 = " %20.6f f89
* f90 = pct_ME; expected 58.941841978777674
scalar f90 = (f89/f88-1)*100
display "pct_ME = " %20.6f f90
* f91 = MI_2014; expected 3192807.0
quietly summarize value if role == "MI_2014"
assert r(N) == 1
scalar f91 = r(mean)
display "MI_2014 = " %20.6f f91
* f92 = MI_2024; expected 3441467.0
quietly summarize value if role == "MI_2024"
assert r(N) == 1
scalar f92 = r(mean)
display "MI_2024 = " %20.6f f92
* f93 = pct_MI; expected 7.788131258795161
scalar f93 = (f92/f91-1)*100
display "pct_MI = " %20.6f f93
* f94 = MN_2014; expected 1472663.0
quietly summarize value if role == "MN_2014"
assert r(N) == 1
scalar f94 = r(mean)
display "MN_2014 = " %20.6f f94
* f95 = MN_2024; expected 1663597.0
quietly summarize value if role == "MN_2024"
assert r(N) == 1
scalar f95 = r(mean)
display "MN_2024 = " %20.6f f95
* f96 = pct_MN; expected 12.965220148805257
scalar f96 = (f95/f94-1)*100
display "pct_MN = " %20.6f f96
* f97 = MO_2014; expected 1363286.0
quietly summarize value if role == "MO_2014"
assert r(N) == 1
scalar f97 = r(mean)
display "MO_2014 = " %20.6f f97
* f98 = MO_2024; expected 1461770.0
quietly summarize value if role == "MO_2024"
assert r(N) == 1
scalar f98 = r(mean)
display "MO_2024 = " %20.6f f98
* f99 = pct_MO; expected 7.224016090534202
scalar f99 = (f98/f97-1)*100
display "pct_MO = " %20.6f f99
* f100 = MS_2014; expected 440252.0
quietly summarize value if role == "MS_2014"
assert r(N) == 1
scalar f100 = r(mean)
display "MS_2014 = " %20.6f f100
* f101 = MS_2024; expected 425053.0
quietly summarize value if role == "MS_2024"
assert r(N) == 1
scalar f101 = r(mean)
display "MS_2024 = " %20.6f f101
* f102 = pct_MS; expected -3.452340932011666
scalar f102 = (f101/f100-1)*100
display "pct_MS = " %20.6f f102
* f103 = MT_2014; expected 265849.0
quietly summarize value if role == "MT_2014"
assert r(N) == 1
scalar f103 = r(mean)
display "MT_2014 = " %20.6f f103
* f104 = MT_2024; expected 295415.0
quietly summarize value if role == "MT_2024"
assert r(N) == 1
scalar f104 = r(mean)
display "MT_2024 = " %20.6f f104
* f105 = pct_MT; expected 11.12135084201935
scalar f105 = (f104/f103-1)*100
display "pct_MT = " %20.6f f105
* f106 = NC_2014; expected 1183152.0
quietly summarize value if role == "NC_2014"
assert r(N) == 1
scalar f106 = r(mean)
display "NC_2014 = " %20.6f f106
* f107 = NC_2024; expected 1444353.0
quietly summarize value if role == "NC_2024"
assert r(N) == 1
scalar f107 = r(mean)
display "NC_2024 = " %20.6f f107
* f108 = pct_NC; expected 22.07670696579982
scalar f108 = (f107/f106-1)*100
display "pct_NC = " %20.6f f108
* f109 = ND_2014; expected 137972.0
quietly summarize value if role == "ND_2014"
assert r(N) == 1
scalar f109 = r(mean)
display "ND_2014 = " %20.6f f109
* f110 = ND_2024; expected 158611.0
quietly summarize value if role == "ND_2024"
assert r(N) == 1
scalar f110 = r(mean)
display "ND_2024 = " %20.6f f110
* f111 = pct_ND; expected 14.958832226828633
scalar f111 = (f110/f109-1)*100
display "pct_ND = " %20.6f f111
* f112 = NE_2014; expected 522408.0
quietly summarize value if role == "NE_2014"
assert r(N) == 1
scalar f112 = r(mean)
display "NE_2014 = " %20.6f f112
* f113 = NE_2024; expected 560551.0
quietly summarize value if role == "NE_2024"
assert r(N) == 1
scalar f113 = r(mean)
display "NE_2024 = " %20.6f f113
* f114 = pct_NE; expected 7.301381295845388
scalar f114 = (f113/f112-1)*100
display "pct_NE = " %20.6f f114
* f115 = NH_2014; expected 99146.0
quietly summarize value if role == "NH_2014"
assert r(N) == 1
scalar f115 = r(mean)
display "NH_2014 = " %20.6f f115
* f116 = NH_2024; expected 116692.0
quietly summarize value if role == "NH_2024"
assert r(N) == 1
scalar f116 = r(mean)
display "NH_2024 = " %20.6f f116
* f117 = pct_NH; expected 17.69713352026305
scalar f117 = (f116/f115-1)*100
display "pct_NH = " %20.6f f117
* f118 = NJ_2014; expected 2705274.0
quietly summarize value if role == "NJ_2014"
assert r(N) == 1
scalar f118 = r(mean)
display "NJ_2014 = " %20.6f f118
* f119 = NJ_2024; expected 2839369.0
quietly summarize value if role == "NJ_2024"
assert r(N) == 1
scalar f119 = r(mean)
display "NJ_2024 = " %20.6f f119
* f120 = pct_NJ; expected 4.956799200376749
scalar f120 = (f119/f118-1)*100
display "pct_NJ = " %20.6f f120
* f121 = NM_2014; expected 574578.0
quietly summarize value if role == "NM_2014"
assert r(N) == 1
scalar f121 = r(mean)
display "NM_2014 = " %20.6f f121
* f122 = NM_2024; expected 619406.0
quietly summarize value if role == "NM_2024"
assert r(N) == 1
scalar f122 = r(mean)
display "NM_2024 = " %20.6f f122
* f123 = pct_NM; expected 7.801899829091963
scalar f123 = (f122/f121-1)*100
display "pct_NM = " %20.6f f123
* f124 = NV_2014; expected 808970.0
quietly summarize value if role == "NV_2014"
assert r(N) == 1
scalar f124 = r(mean)
display "NV_2014 = " %20.6f f124
* f125 = NV_2024; expected 966710.0
quietly summarize value if role == "NV_2024"
assert r(N) == 1
scalar f125 = r(mean)
display "NV_2024 = " %20.6f f125
* f126 = pct_NV; expected 19.498868932098844
scalar f126 = (f125/f124-1)*100
display "pct_NV = " %20.6f f126
* f127 = NY_2014; expected 4406039.0
quietly summarize value if role == "NY_2014"
assert r(N) == 1
scalar f127 = r(mean)
display "NY_2014 = " %20.6f f127
* f128 = NY_2024; expected 4617162.0
quietly summarize value if role == "NY_2024"
assert r(N) == 1
scalar f128 = r(mean)
display "NY_2024 = " %20.6f f128
* f129 = pct_NY; expected 4.791673428219778
scalar f129 = (f128/f127-1)*100
display "pct_NY = " %20.6f f129
* f130 = OH_2014; expected 3283968.0
quietly summarize value if role == "OH_2014"
assert r(N) == 1
scalar f130 = r(mean)
display "OH_2014 = " %20.6f f130
* f131 = OH_2024; expected 3501459.0
quietly summarize value if role == "OH_2024"
assert r(N) == 1
scalar f131 = r(mean)
display "OH_2024 = " %20.6f f131
* f132 = pct_OH; expected 6.62281118451824
scalar f132 = (f131/f130-1)*100
display "pct_OH = " %20.6f f132
* f133 = OK_2014; expected 937237.0
quietly summarize value if role == "OK_2014"
assert r(N) == 1
scalar f133 = r(mean)
display "OK_2014 = " %20.6f f133
* f134 = OK_2024; expected 989595.0
quietly summarize value if role == "OK_2024"
assert r(N) == 1
scalar f134 = r(mean)
display "OK_2024 = " %20.6f f134
* f135 = pct_OK; expected 5.586420510500556
scalar f135 = (f134/f133-1)*100
display "pct_OK = " %20.6f f135
* f136 = OR_2014; expected 707010.0
quietly summarize value if role == "OR_2014"
assert r(N) == 1
scalar f136 = r(mean)
display "OR_2014 = " %20.6f f136
* f137 = OR_2024; expected 809918.0
quietly summarize value if role == "OR_2024"
assert r(N) == 1
scalar f137 = r(mean)
display "OR_2024 = " %20.6f f137
* f138 = pct_OR; expected 14.555381112006893
scalar f138 = (f137/f136-1)*100
display "pct_OR = " %20.6f f138
* f139 = PA_2014; expected 2709812.0
quietly summarize value if role == "PA_2014"
assert r(N) == 1
scalar f139 = r(mean)
display "PA_2014 = " %20.6f f139
* f140 = PA_2024; expected 2895337.0
quietly summarize value if role == "PA_2024"
assert r(N) == 1
scalar f140 = r(mean)
display "PA_2024 = " %20.6f f140
* f141 = pct_PA; expected 6.846415913723902
scalar f141 = (f140/f139-1)*100
display "pct_PA = " %20.6f f141
* f142 = RI_2014; expected 233786.0
quietly summarize value if role == "RI_2014"
assert r(N) == 1
scalar f142 = r(mean)
display "RI_2014 = " %20.6f f142
* f143 = RI_2024; expected 253412.0
quietly summarize value if role == "RI_2024"
assert r(N) == 1
scalar f143 = r(mean)
display "RI_2024 = " %20.6f f143
* f144 = pct_RI; expected 8.394856834883191
scalar f144 = (f143/f142-1)*100
display "pct_RI = " %20.6f f144
* f145 = SC_2014; expected 605644.0
quietly summarize value if role == "SC_2014"
assert r(N) == 1
scalar f145 = r(mean)
display "SC_2014 = " %20.6f f145
* f146 = SC_2024; expected 837026.0
quietly summarize value if role == "SC_2024"
assert r(N) == 1
scalar f146 = r(mean)
display "SC_2024 = " %20.6f f146
* f147 = pct_SC; expected 38.204291630066514
scalar f147 = (f146/f145-1)*100
display "pct_SC = " %20.6f f147
* f148 = SD_2014; expected 179042.0
quietly summarize value if role == "SD_2014"
assert r(N) == 1
scalar f148 = r(mean)
display "SD_2014 = " %20.6f f148
* f149 = SD_2024; expected 212508.0
quietly summarize value if role == "SD_2024"
assert r(N) == 1
scalar f149 = r(mean)
display "SD_2024 = " %20.6f f149
* f150 = pct_SD; expected 18.691703622613698
scalar f150 = (f149/f148-1)*100
display "pct_SD = " %20.6f f150
* f151 = TN_2014; expected 1106917.0
quietly summarize value if role == "TN_2014"
assert r(N) == 1
scalar f151 = r(mean)
display "TN_2014 = " %20.6f f151
* f152 = TN_2024; expected 1252232.0
quietly summarize value if role == "TN_2024"
assert r(N) == 1
scalar f152 = r(mean)
display "TN_2024 = " %20.6f f152
* f153 = pct_TN; expected 13.12790389884697
scalar f153 = (f152/f151-1)*100
display "pct_TN = " %20.6f f153
* f154 = TX_2014; expected 4469282.0
quietly summarize value if role == "TX_2014"
assert r(N) == 1
scalar f154 = r(mean)
display "TX_2014 = " %20.6f f154
* f155 = TX_2024; expected 5308705.0
quietly summarize value if role == "TX_2024"
assert r(N) == 1
scalar f155 = r(mean)
display "TX_2024 = " %20.6f f155
* f156 = pct_TX; expected 18.782054925153524
scalar f156 = (f155/f154-1)*100
display "pct_TX = " %20.6f f156
* f157 = UT_2014; expected 869052.0
quietly summarize value if role == "UT_2014"
assert r(N) == 1
scalar f157 = r(mean)
display "UT_2014 = " %20.6f f157
* f158 = UT_2024; expected 1102955.0
quietly summarize value if role == "UT_2024"
assert r(N) == 1
scalar f158 = r(mean)
display "UT_2024 = " %20.6f f158
* f159 = pct_UT; expected 26.914730073689498
scalar f159 = (f158/f157-1)*100
display "pct_UT = " %20.6f f159
* f160 = VA_2014; expected 1183894.0
quietly summarize value if role == "VA_2014"
assert r(N) == 1
scalar f160 = r(mean)
display "VA_2014 = " %20.6f f160
* f161 = VA_2024; expected 1303910.0
quietly summarize value if role == "VA_2024"
assert r(N) == 1
scalar f161 = r(mean)
display "VA_2024 = " %20.6f f161
* f162 = pct_VA; expected 10.137394057238236
scalar f162 = (f161/f160-1)*100
display "pct_VA = " %20.6f f162
* f163 = VT_2014; expected 42231.0
quietly summarize value if role == "VT_2014"
assert r(N) == 1
scalar f163 = r(mean)
display "VT_2014 = " %20.6f f163
* f164 = VT_2024; expected 49358.0
quietly summarize value if role == "VT_2024"
assert r(N) == 1
scalar f164 = r(mean)
display "VT_2024 = " %20.6f f164
* f165 = pct_VT; expected 16.87622836305085
scalar f165 = (f164/f163-1)*100
display "pct_VT = " %20.6f f165
* f166 = WA_2014; expected 1118193.0
quietly summarize value if role == "WA_2014"
assert r(N) == 1
scalar f166 = r(mean)
display "WA_2014 = " %20.6f f166
* f167 = WA_2024; expected 1287447.0
quietly summarize value if role == "WA_2024"
assert r(N) == 1
scalar f167 = r(mean)
display "WA_2024 = " %20.6f f167
* f168 = pct_WA; expected 15.136385221513638
scalar f168 = (f167/f166-1)*100
display "pct_WA = " %20.6f f168
* f169 = WI_2014; expected 1705907.0
quietly summarize value if role == "WI_2014"
assert r(N) == 1
scalar f169 = r(mean)
display "WI_2014 = " %20.6f f169
* f170 = WI_2024; expected 1887729.0
quietly summarize value if role == "WI_2024"
assert r(N) == 1
scalar f170 = r(mean)
display "WI_2024 = " %20.6f f170
* f171 = pct_WI; expected 10.658377039311052
scalar f171 = (f170/f169-1)*100
display "pct_WI = " %20.6f f171
* f172 = WV_2014; expected 338652.0
quietly summarize value if role == "WV_2014"
assert r(N) == 1
scalar f172 = r(mean)
display "WV_2014 = " %20.6f f172
* f173 = WV_2024; expected 336511.0
quietly summarize value if role == "WV_2024"
assert r(N) == 1
scalar f173 = r(mean)
display "WV_2024 = " %20.6f f173
* f174 = pct_WV; expected -0.6322124186480482
scalar f174 = (f173/f172-1)*100
display "pct_WV = " %20.6f f174
* f175 = WY_2014; expected 160896.0
quietly summarize value if role == "WY_2014"
assert r(N) == 1
scalar f175 = r(mean)
display "WY_2014 = " %20.6f f175
* f176 = WY_2024; expected 174634.0
quietly summarize value if role == "WY_2024"
assert r(N) == 1
scalar f176 = r(mean)
display "WY_2024 = " %20.6f f176
* f177 = pct_WY; expected 8.53843476531424
scalar f177 = (f176/f175-1)*100
display "pct_WY = " %20.6f f177
