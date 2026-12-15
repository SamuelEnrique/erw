* Reprint the figures of question q70 of chain 920 from q70.csv (Stata; not run here).
* In which month of the year does a household's electricity bill peak, and is that the same in the North and the South?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q70.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_peak_month; expected 2025-12
quietly summarize value if role == "AK_bill"
levelsof label if role == "AK_bill" & value == r(max), local(f1) clean
display "AK_peak_month = `f1'"
* f2 = AK_peak_usd; expected 195.3215229881083
quietly summarize value if role == "AK_bill"
scalar f2 = r(max)
display "AK_peak_usd = " %20.6f f2
* f3 = AK_low_month; expected 2025-06
quietly summarize value if role == "AK_bill"
levelsof label if role == "AK_bill" & value == r(min), local(f3) clean
display "AK_low_month = `f3'"
* f4 = AK_low_usd; expected 126.16082378150143
quietly summarize value if role == "AK_bill"
scalar f4 = r(min)
display "AK_low_usd = " %20.6f f4
* f5 = AL_peak_month; expected 2025-07
quietly summarize value if role == "AL_bill"
levelsof label if role == "AL_bill" & value == r(max), local(f5) clean
display "AL_peak_month = `f5'"
* f6 = AL_peak_usd; expected 243.8775018295127
quietly summarize value if role == "AL_bill"
scalar f6 = r(max)
display "AL_peak_usd = " %20.6f f6
* f7 = AL_low_month; expected 2025-11
quietly summarize value if role == "AL_bill"
levelsof label if role == "AL_bill" & value == r(min), local(f7) clean
display "AL_low_month = `f7'"
* f8 = AL_low_usd; expected 142.98589614642464
quietly summarize value if role == "AL_bill"
scalar f8 = r(min)
display "AL_low_usd = " %20.6f f8
* f9 = AR_peak_month; expected 2025-08
quietly summarize value if role == "AR_bill"
levelsof label if role == "AR_bill" & value == r(max), local(f9) clean
display "AR_peak_month = `f9'"
* f10 = AR_peak_usd; expected 190.9296043278985
quietly summarize value if role == "AR_bill"
scalar f10 = r(max)
display "AR_peak_usd = " %20.6f f10
* f11 = AR_low_month; expected 2025-11
quietly summarize value if role == "AR_bill"
levelsof label if role == "AR_bill" & value == r(min), local(f11) clean
display "AR_low_month = `f11'"
* f12 = AR_low_usd; expected 101.99387647773843
quietly summarize value if role == "AR_bill"
scalar f12 = r(min)
display "AR_low_usd = " %20.6f f12
* f13 = AZ_peak_month; expected 2025-08
quietly summarize value if role == "AZ_bill"
levelsof label if role == "AZ_bill" & value == r(max), local(f13) clean
display "AZ_peak_month = `f13'"
* f14 = AZ_peak_usd; expected 261.65310285382355
quietly summarize value if role == "AZ_bill"
scalar f14 = r(max)
display "AZ_peak_usd = " %20.6f f14
* f15 = AZ_low_month; expected 2025-02
quietly summarize value if role == "AZ_bill"
levelsof label if role == "AZ_bill" & value == r(min), local(f15) clean
display "AZ_low_month = `f15'"
* f16 = AZ_low_usd; expected 99.00463436828765
quietly summarize value if role == "AZ_bill"
scalar f16 = r(min)
display "AZ_low_usd = " %20.6f f16
* f17 = CA_peak_month; expected 2025-09
quietly summarize value if role == "CA_bill"
levelsof label if role == "CA_bill" & value == r(max), local(f17) clean
display "CA_peak_month = `f17'"
* f18 = CA_peak_usd; expected 200.05420736574825
quietly summarize value if role == "CA_bill"
scalar f18 = r(max)
display "CA_peak_usd = " %20.6f f18
* f19 = CA_low_month; expected 2025-04
quietly summarize value if role == "CA_bill"
levelsof label if role == "CA_bill" & value == r(min), local(f19) clean
display "CA_low_month = `f19'"
* f20 = CA_low_usd; expected 110.07332014864596
quietly summarize value if role == "CA_bill"
scalar f20 = r(min)
display "CA_low_usd = " %20.6f f20
* f21 = CO_peak_month; expected 2025-07
quietly summarize value if role == "CO_bill"
levelsof label if role == "CO_bill" & value == r(max), local(f21) clean
display "CO_peak_month = `f21'"
* f22 = CO_peak_usd; expected 140.6014630522201
quietly summarize value if role == "CO_bill"
scalar f22 = r(max)
display "CO_peak_usd = " %20.6f f22
* f23 = CO_low_month; expected 2025-04
quietly summarize value if role == "CO_bill"
levelsof label if role == "CO_bill" & value == r(min), local(f23) clean
display "CO_low_month = `f23'"
* f24 = CO_low_usd; expected 83.00320447669245
quietly summarize value if role == "CO_bill"
scalar f24 = r(min)
display "CO_low_usd = " %20.6f f24
* f25 = CT_peak_month; expected 2025-07
quietly summarize value if role == "CT_bill"
levelsof label if role == "CT_bill" & value == r(max), local(f25) clean
display "CT_peak_month = `f25'"
* f26 = CT_peak_usd; expected 280.64436604284657
quietly summarize value if role == "CT_bill"
scalar f26 = r(max)
display "CT_peak_usd = " %20.6f f26
* f27 = CT_low_month; expected 2025-10
quietly summarize value if role == "CT_bill"
levelsof label if role == "CT_bill" & value == r(min), local(f27) clean
display "CT_low_month = `f27'"
* f28 = CT_low_usd; expected 145.07434633968697
quietly summarize value if role == "CT_bill"
scalar f28 = r(min)
display "CT_low_usd = " %20.6f f28
* f29 = DC_peak_month; expected 2025-07
quietly summarize value if role == "DC_bill"
levelsof label if role == "DC_bill" & value == r(max), local(f29) clean
display "DC_peak_month = `f29'"
* f30 = DC_peak_usd; expected 199.4127912542269
quietly summarize value if role == "DC_bill"
scalar f30 = r(max)
display "DC_peak_usd = " %20.6f f30
* f31 = DC_low_month; expected 2025-05
quietly summarize value if role == "DC_bill"
levelsof label if role == "DC_bill" & value == r(min), local(f31) clean
display "DC_low_month = `f31'"
* f32 = DC_low_usd; expected 103.55428209423567
quietly summarize value if role == "DC_bill"
scalar f32 = r(min)
display "DC_low_usd = " %20.6f f32
* f33 = DE_peak_month; expected 2025-07
quietly summarize value if role == "DE_bill"
levelsof label if role == "DE_bill" & value == r(max), local(f33) clean
display "DE_peak_month = `f33'"
* f34 = DE_peak_usd; expected 205.30883746012518
quietly summarize value if role == "DE_bill"
scalar f34 = r(max)
display "DE_peak_usd = " %20.6f f34
* f35 = DE_low_month; expected 2025-10
quietly summarize value if role == "DE_bill"
levelsof label if role == "DE_bill" & value == r(min), local(f35) clean
display "DE_low_month = `f35'"
* f36 = DE_low_usd; expected 118.00166172202518
quietly summarize value if role == "DE_bill"
scalar f36 = r(min)
display "DE_low_usd = " %20.6f f36
* f37 = FL_peak_month; expected 2025-08
quietly summarize value if role == "FL_bill"
levelsof label if role == "FL_bill" & value == r(max), local(f37) clean
display "FL_peak_month = `f37'"
* f38 = FL_peak_usd; expected 222.51276087264347
quietly summarize value if role == "FL_bill"
scalar f38 = r(max)
display "FL_peak_usd = " %20.6f f38
* f39 = FL_low_month; expected 2025-03
quietly summarize value if role == "FL_bill"
levelsof label if role == "FL_bill" & value == r(min), local(f39) clean
display "FL_low_month = `f39'"
* f40 = FL_low_usd; expected 131.20536373466524
quietly summarize value if role == "FL_bill"
scalar f40 = r(min)
display "FL_low_usd = " %20.6f f40
* f41 = GA_peak_month; expected 2025-07
quietly summarize value if role == "GA_bill"
levelsof label if role == "GA_bill" & value == r(max), local(f41) clean
display "GA_peak_month = `f41'"
* f42 = GA_peak_usd; expected 231.59595886303342
quietly summarize value if role == "GA_bill"
scalar f42 = r(max)
display "GA_peak_usd = " %20.6f f42
* f43 = GA_low_month; expected 2025-04
quietly summarize value if role == "GA_bill"
levelsof label if role == "GA_bill" & value == r(min), local(f43) clean
display "GA_low_month = `f43'"
* f44 = GA_low_usd; expected 121.02886236956545
quietly summarize value if role == "GA_bill"
scalar f44 = r(min)
display "GA_low_usd = " %20.6f f44
* f45 = HI_peak_month; expected 2025-08
quietly summarize value if role == "HI_bill"
levelsof label if role == "HI_bill" & value == r(max), local(f45) clean
display "HI_peak_month = `f45'"
* f46 = HI_peak_usd; expected 223.45878130830292
quietly summarize value if role == "HI_bill"
scalar f46 = r(max)
display "HI_peak_usd = " %20.6f f46
* f47 = HI_low_month; expected 2025-02
quietly summarize value if role == "HI_bill"
levelsof label if role == "HI_bill" & value == r(min), local(f47) clean
display "HI_low_month = `f47'"
* f48 = HI_low_usd; expected 182.19291796296258
quietly summarize value if role == "HI_bill"
scalar f48 = r(min)
display "HI_low_usd = " %20.6f f48
* f49 = IA_peak_month; expected 2025-07
quietly summarize value if role == "IA_bill"
levelsof label if role == "IA_bill" & value == r(max), local(f49) clean
display "IA_peak_month = `f49'"
* f50 = IA_peak_usd; expected 173.26214141784635
quietly summarize value if role == "IA_bill"
scalar f50 = r(max)
display "IA_peak_usd = " %20.6f f50
* f51 = IA_low_month; expected 2025-04
quietly summarize value if role == "IA_bill"
levelsof label if role == "IA_bill" & value == r(min), local(f51) clean
display "IA_low_month = `f51'"
* f52 = IA_low_usd; expected 85.77185063461572
quietly summarize value if role == "IA_bill"
scalar f52 = r(min)
display "IA_low_usd = " %20.6f f52
* f53 = ID_peak_month; expected 2025-01
quietly summarize value if role == "ID_bill"
levelsof label if role == "ID_bill" & value == r(max), local(f53) clean
display "ID_peak_month = `f53'"
* f54 = ID_peak_usd; expected 138.1994850412062
quietly summarize value if role == "ID_bill"
scalar f54 = r(max)
display "ID_peak_usd = " %20.6f f54
* f55 = ID_low_month; expected 2025-05
quietly summarize value if role == "ID_bill"
levelsof label if role == "ID_bill" & value == r(min), local(f55) clean
display "ID_low_month = `f55'"
* f56 = ID_low_usd; expected 88.66283387123943
quietly summarize value if role == "ID_bill"
scalar f56 = r(min)
display "ID_low_usd = " %20.6f f56
* f57 = IL_peak_month; expected 2025-07
quietly summarize value if role == "IL_bill"
levelsof label if role == "IL_bill" & value == r(max), local(f57) clean
display "IL_peak_month = `f57'"
* f58 = IL_peak_usd; expected 182.82527218563214
quietly summarize value if role == "IL_bill"
scalar f58 = r(max)
display "IL_peak_usd = " %20.6f f58
* f59 = IL_low_month; expected 2025-04
quietly summarize value if role == "IL_bill"
levelsof label if role == "IL_bill" & value == r(min), local(f59) clean
display "IL_low_month = `f59'"
* f60 = IL_low_usd; expected 95.3592150705635
quietly summarize value if role == "IL_bill"
scalar f60 = r(min)
display "IL_low_usd = " %20.6f f60
* f61 = IN_peak_month; expected 2025-07
quietly summarize value if role == "IN_bill"
levelsof label if role == "IN_bill" & value == r(max), local(f61) clean
display "IN_peak_month = `f61'"
* f62 = IN_peak_usd; expected 203.5647296685378
quietly summarize value if role == "IN_bill"
scalar f62 = r(max)
display "IN_peak_usd = " %20.6f f62
* f63 = IN_low_month; expected 2025-04
quietly summarize value if role == "IN_bill"
levelsof label if role == "IN_bill" & value == r(min), local(f63) clean
display "IN_low_month = `f63'"
* f64 = IN_low_usd; expected 114.72557994123322
quietly summarize value if role == "IN_bill"
scalar f64 = r(min)
display "IN_low_usd = " %20.6f f64
* f65 = KS_peak_month; expected 2025-07
quietly summarize value if role == "KS_bill"
levelsof label if role == "KS_bill" & value == r(max), local(f65) clean
display "KS_peak_month = `f65'"
* f66 = KS_peak_usd; expected 186.4827006027142
quietly summarize value if role == "KS_bill"
scalar f66 = r(max)
display "KS_peak_usd = " %20.6f f66
* f67 = KS_low_month; expected 2025-04
quietly summarize value if role == "KS_bill"
levelsof label if role == "KS_bill" & value == r(min), local(f67) clean
display "KS_low_month = `f67'"
* f68 = KS_low_usd; expected 90.73729857350017
quietly summarize value if role == "KS_bill"
scalar f68 = r(min)
display "KS_low_usd = " %20.6f f68
* f69 = KY_peak_month; expected 2025-07
quietly summarize value if role == "KY_bill"
levelsof label if role == "KY_bill" & value == r(max), local(f69) clean
display "KY_peak_month = `f69'"
* f70 = KY_peak_usd; expected 189.23382373430118
quietly summarize value if role == "KY_bill"
scalar f70 = r(max)
display "KY_peak_usd = " %20.6f f70
* f71 = KY_low_month; expected 2025-05
quietly summarize value if role == "KY_bill"
levelsof label if role == "KY_bill" & value == r(min), local(f71) clean
display "KY_low_month = `f71'"
* f72 = KY_low_usd; expected 108.86703621564527
quietly summarize value if role == "KY_bill"
scalar f72 = r(min)
display "KY_low_usd = " %20.6f f72
* f73 = LA_peak_month; expected 2025-07
quietly summarize value if role == "LA_bill"
levelsof label if role == "LA_bill" & value == r(max), local(f73) clean
display "LA_peak_month = `f73'"
* f74 = LA_peak_usd; expected 212.53808390623186
quietly summarize value if role == "LA_bill"
scalar f74 = r(max)
display "LA_peak_usd = " %20.6f f74
* f75 = LA_low_month; expected 2025-11
quietly summarize value if role == "LA_bill"
levelsof label if role == "LA_bill" & value == r(min), local(f75) clean
display "LA_low_month = `f75'"
* f76 = LA_low_usd; expected 113.02170245021959
quietly summarize value if role == "LA_bill"
scalar f76 = r(min)
display "LA_low_usd = " %20.6f f76
* f77 = MA_peak_month; expected 2025-07
quietly summarize value if role == "MA_bill"
levelsof label if role == "MA_bill" & value == r(max), local(f77) clean
display "MA_peak_month = `f77'"
* f78 = MA_peak_usd; expected 237.61110519310873
quietly summarize value if role == "MA_bill"
scalar f78 = r(max)
display "MA_peak_usd = " %20.6f f78
* f79 = MA_low_month; expected 2025-05
quietly summarize value if role == "MA_bill"
levelsof label if role == "MA_bill" & value == r(min), local(f79) clean
display "MA_low_month = `f79'"
* f80 = MA_low_usd; expected 144.5092916772124
quietly summarize value if role == "MA_bill"
scalar f80 = r(min)
display "MA_low_usd = " %20.6f f80
* f81 = MD_peak_month; expected 2025-01
quietly summarize value if role == "MD_bill"
levelsof label if role == "MD_bill" & value == r(max), local(f81) clean
display "MD_peak_month = `f81'"
* f82 = MD_peak_usd; expected 251.10195448559176
quietly summarize value if role == "MD_bill"
scalar f82 = r(max)
display "MD_peak_usd = " %20.6f f82
* f83 = MD_low_month; expected 2025-05
quietly summarize value if role == "MD_bill"
levelsof label if role == "MD_bill" & value == r(min), local(f83) clean
display "MD_low_month = `f83'"
* f84 = MD_low_usd; expected 132.99960637027635
quietly summarize value if role == "MD_bill"
scalar f84 = r(min)
display "MD_low_usd = " %20.6f f84
* f85 = ME_peak_month; expected 2025-03
quietly summarize value if role == "ME_bill"
levelsof label if role == "ME_bill" & value == r(max), local(f85) clean
display "ME_peak_month = `f85'"
* f86 = ME_peak_usd; expected 176.92675905028804
quietly summarize value if role == "ME_bill"
scalar f86 = r(max)
display "ME_peak_usd = " %20.6f f86
* f87 = ME_low_month; expected 2025-06
quietly summarize value if role == "ME_bill"
levelsof label if role == "ME_bill" & value == r(min), local(f87) clean
display "ME_low_month = `f87'"
* f88 = ME_low_usd; expected 122.94392671910308
quietly summarize value if role == "ME_bill"
scalar f88 = r(min)
display "ME_low_usd = " %20.6f f88
* f89 = MI_peak_month; expected 2025-07
quietly summarize value if role == "MI_bill"
levelsof label if role == "MI_bill" & value == r(max), local(f89) clean
display "MI_peak_month = `f89'"
* f90 = MI_peak_usd; expected 185.75013365151133
quietly summarize value if role == "MI_bill"
scalar f90 = r(max)
display "MI_peak_usd = " %20.6f f90
* f91 = MI_low_month; expected 2025-05
quietly summarize value if role == "MI_bill"
levelsof label if role == "MI_bill" & value == r(min), local(f91) clean
display "MI_low_month = `f91'"
* f92 = MI_low_usd; expected 100.3929468195145
quietly summarize value if role == "MI_bill"
scalar f92 = r(min)
display "MI_low_usd = " %20.6f f92
* f93 = MN_peak_month; expected 2025-07
quietly summarize value if role == "MN_bill"
levelsof label if role == "MN_bill" & value == r(max), local(f93) clean
display "MN_peak_month = `f93'"
* f94 = MN_peak_usd; expected 156.1041859122557
quietly summarize value if role == "MN_bill"
scalar f94 = r(max)
display "MN_peak_usd = " %20.6f f94
* f95 = MN_low_month; expected 2025-04
quietly summarize value if role == "MN_bill"
levelsof label if role == "MN_bill" & value == r(min), local(f95) clean
display "MN_low_month = `f95'"
* f96 = MN_low_usd; expected 92.09125746416264
quietly summarize value if role == "MN_bill"
scalar f96 = r(min)
display "MN_low_usd = " %20.6f f96
* f97 = MO_peak_month; expected 2025-07
quietly summarize value if role == "MO_bill"
levelsof label if role == "MO_bill" & value == r(max), local(f97) clean
display "MO_peak_month = `f97'"
* f98 = MO_peak_usd; expected 217.6327491304335
quietly summarize value if role == "MO_bill"
scalar f98 = r(max)
display "MO_peak_usd = " %20.6f f98
* f99 = MO_low_month; expected 2025-04
quietly summarize value if role == "MO_bill"
levelsof label if role == "MO_bill" & value == r(min), local(f99) clean
display "MO_low_month = `f99'"
* f100 = MO_low_usd; expected 93.63599057868925
quietly summarize value if role == "MO_bill"
scalar f100 = r(min)
display "MO_low_usd = " %20.6f f100
* f101 = MS_peak_month; expected 2025-07
quietly summarize value if role == "MS_bill"
levelsof label if role == "MS_bill" & value == r(max), local(f101) clean
display "MS_peak_month = `f101'"
* f102 = MS_peak_usd; expected 212.22567154415412
quietly summarize value if role == "MS_bill"
scalar f102 = r(max)
display "MS_peak_usd = " %20.6f f102
* f103 = MS_low_month; expected 2025-04
quietly summarize value if role == "MS_bill"
levelsof label if role == "MS_bill" & value == r(min), local(f103) clean
display "MS_low_month = `f103'"
* f104 = MS_low_usd; expected 130.8155888879463
quietly summarize value if role == "MS_bill"
scalar f104 = r(min)
display "MS_low_usd = " %20.6f f104
* f105 = MT_peak_month; expected 2025-02
quietly summarize value if role == "MT_bill"
levelsof label if role == "MT_bill" & value == r(max), local(f105) clean
display "MT_peak_month = `f105'"
* f106 = MT_peak_usd; expected 140.7509649227427
quietly summarize value if role == "MT_bill"
scalar f106 = r(max)
display "MT_peak_usd = " %20.6f f106
* f107 = MT_low_month; expected 2025-05
quietly summarize value if role == "MT_bill"
levelsof label if role == "MT_bill" & value == r(min), local(f107) clean
display "MT_low_month = `f107'"
* f108 = MT_low_usd; expected 88.19262629215275
quietly summarize value if role == "MT_bill"
scalar f108 = r(min)
display "MT_low_usd = " %20.6f f108
* f109 = NC_peak_month; expected 2025-01
quietly summarize value if role == "NC_bill"
levelsof label if role == "NC_bill" & value == r(max), local(f109) clean
display "NC_peak_month = `f109'"
* f110 = NC_peak_usd; expected 187.67764170458682
quietly summarize value if role == "NC_bill"
scalar f110 = r(max)
display "NC_peak_usd = " %20.6f f110
* f111 = NC_low_month; expected 2025-04
quietly summarize value if role == "NC_bill"
levelsof label if role == "NC_bill" & value == r(min), local(f111) clean
display "NC_low_month = `f111'"
* f112 = NC_low_usd; expected 112.29040477752547
quietly summarize value if role == "NC_bill"
scalar f112 = r(min)
display "NC_low_usd = " %20.6f f112
* f113 = ND_peak_month; expected 2025-12
quietly summarize value if role == "ND_bill"
levelsof label if role == "ND_bill" & value == r(max), local(f113) clean
display "ND_peak_month = `f113'"
* f114 = ND_peak_usd; expected 163.7933794280762
quietly summarize value if role == "ND_bill"
scalar f114 = r(max)
display "ND_peak_usd = " %20.6f f114
* f115 = ND_low_month; expected 2025-04
quietly summarize value if role == "ND_bill"
levelsof label if role == "ND_bill" & value == r(min), local(f115) clean
display "ND_low_month = `f115'"
* f116 = ND_low_usd; expected 104.05456670452102
quietly summarize value if role == "ND_bill"
scalar f116 = r(min)
display "ND_low_usd = " %20.6f f116
* f117 = NE_peak_month; expected 2025-07
quietly summarize value if role == "NE_bill"
levelsof label if role == "NE_bill" & value == r(max), local(f117) clean
display "NE_peak_month = `f117'"
* f118 = NE_peak_usd; expected 160.93347173818847
quietly summarize value if role == "NE_bill"
scalar f118 = r(max)
display "NE_peak_usd = " %20.6f f118
* f119 = NE_low_month; expected 2025-04
quietly summarize value if role == "NE_bill"
levelsof label if role == "NE_bill" & value == r(min), local(f119) clean
display "NE_low_month = `f119'"
* f120 = NE_low_usd; expected 87.28712386988127
quietly summarize value if role == "NE_bill"
scalar f120 = r(min)
display "NE_low_usd = " %20.6f f120
* f121 = NH_peak_month; expected 2025-12
quietly summarize value if role == "NH_bill"
levelsof label if role == "NH_bill" & value == r(max), local(f121) clean
display "NH_peak_month = `f121'"
* f122 = NH_peak_usd; expected 198.13149258985092
quietly summarize value if role == "NH_bill"
scalar f122 = r(max)
display "NH_peak_usd = " %20.6f f122
* f123 = NH_low_month; expected 2025-05
quietly summarize value if role == "NH_bill"
levelsof label if role == "NH_bill" & value == r(min), local(f123) clean
display "NH_low_month = `f123'"
* f124 = NH_low_usd; expected 119.08813759190183
quietly summarize value if role == "NH_bill"
scalar f124 = r(min)
display "NH_low_usd = " %20.6f f124
* f125 = NJ_peak_month; expected 2025-07
quietly summarize value if role == "NJ_bill"
levelsof label if role == "NJ_bill" & value == r(max), local(f125) clean
display "NJ_peak_month = `f125'"
* f126 = NJ_peak_usd; expected 287.5261525182198
quietly summarize value if role == "NJ_bill"
scalar f126 = r(max)
display "NJ_peak_usd = " %20.6f f126
* f127 = NJ_low_month; expected 2025-04
quietly summarize value if role == "NJ_bill"
levelsof label if role == "NJ_bill" & value == r(min), local(f127) clean
display "NJ_low_month = `f127'"
* f128 = NJ_low_usd; expected 97.0590124544958
quietly summarize value if role == "NJ_bill"
scalar f128 = r(min)
display "NJ_low_usd = " %20.6f f128
* f129 = NM_peak_month; expected 2025-07
quietly summarize value if role == "NM_bill"
levelsof label if role == "NM_bill" & value == r(max), local(f129) clean
display "NM_peak_month = `f129'"
* f130 = NM_peak_usd; expected 135.7999374955063
quietly summarize value if role == "NM_bill"
scalar f130 = r(max)
display "NM_peak_usd = " %20.6f f130
* f131 = NM_low_month; expected 2025-04
quietly summarize value if role == "NM_bill"
levelsof label if role == "NM_bill" & value == r(min), local(f131) clean
display "NM_low_month = `f131'"
* f132 = NM_low_usd; expected 70.3736064390062
quietly summarize value if role == "NM_bill"
scalar f132 = r(min)
display "NM_low_usd = " %20.6f f132
* f133 = NV_peak_month; expected 2025-08
quietly summarize value if role == "NV_bill"
levelsof label if role == "NV_bill" & value == r(max), local(f133) clean
display "NV_peak_month = `f133'"
* f134 = NV_peak_usd; expected 182.69170705259563
quietly summarize value if role == "NV_bill"
scalar f134 = r(max)
display "NV_peak_usd = " %20.6f f134
* f135 = NV_low_month; expected 2025-11
quietly summarize value if role == "NV_bill"
levelsof label if role == "NV_bill" & value == r(min), local(f135) clean
display "NV_low_month = `f135'"
* f136 = NV_low_usd; expected 82.63585079115148
quietly summarize value if role == "NV_bill"
scalar f136 = r(min)
display "NV_low_usd = " %20.6f f136
* f137 = NY_peak_month; expected 2025-07
quietly summarize value if role == "NY_bill"
levelsof label if role == "NY_bill" & value == r(max), local(f137) clean
display "NY_peak_month = `f137'"
* f138 = NY_peak_usd; expected 219.08805005303722
quietly summarize value if role == "NY_bill"
scalar f138 = r(max)
display "NY_peak_usd = " %20.6f f138
* f139 = NY_low_month; expected 2025-04
quietly summarize value if role == "NY_bill"
levelsof label if role == "NY_bill" & value == r(min), local(f139) clean
display "NY_low_month = `f139'"
* f140 = NY_low_usd; expected 120.02578157152251
quietly summarize value if role == "NY_bill"
scalar f140 = r(min)
display "NY_low_usd = " %20.6f f140
* f141 = OH_peak_month; expected 2025-07
quietly summarize value if role == "OH_bill"
levelsof label if role == "OH_bill" & value == r(max), local(f141) clean
display "OH_peak_month = `f141'"
* f142 = OH_peak_usd; expected 210.85736301319093
quietly summarize value if role == "OH_bill"
scalar f142 = r(max)
display "OH_peak_usd = " %20.6f f142
* f143 = OH_low_month; expected 2025-04
quietly summarize value if role == "OH_bill"
levelsof label if role == "OH_bill" & value == r(min), local(f143) clean
display "OH_low_month = `f143'"
* f144 = OH_low_usd; expected 107.41840276363509
quietly summarize value if role == "OH_bill"
scalar f144 = r(min)
display "OH_low_usd = " %20.6f f144
* f145 = OK_peak_month; expected 2025-07
quietly summarize value if role == "OK_bill"
levelsof label if role == "OK_bill" & value == r(max), local(f145) clean
display "OK_peak_month = `f145'"
* f146 = OK_peak_usd; expected 206.45172763328375
quietly summarize value if role == "OK_bill"
scalar f146 = r(max)
display "OK_peak_usd = " %20.6f f146
* f147 = OK_low_month; expected 2025-04
quietly summarize value if role == "OK_bill"
levelsof label if role == "OK_bill" & value == r(min), local(f147) clean
display "OK_low_month = `f147'"
* f148 = OK_low_usd; expected 96.65352047715719
quietly summarize value if role == "OK_bill"
scalar f148 = r(min)
display "OK_low_usd = " %20.6f f148
* f149 = OR_peak_month; expected 2025-01
quietly summarize value if role == "OR_bill"
levelsof label if role == "OR_bill" & value == r(max), local(f149) clean
display "OR_peak_month = `f149'"
* f150 = OR_peak_usd; expected 173.51882885083887
quietly summarize value if role == "OR_bill"
scalar f150 = r(max)
display "OR_peak_usd = " %20.6f f150
* f151 = OR_low_month; expected 2025-05
quietly summarize value if role == "OR_bill"
levelsof label if role == "OR_bill" & value == r(min), local(f151) clean
display "OR_low_month = `f151'"
* f152 = OR_low_usd; expected 107.63045629886861
quietly summarize value if role == "OR_bill"
scalar f152 = r(min)
display "OR_low_usd = " %20.6f f152
* f153 = PA_peak_month; expected 2025-07
quietly summarize value if role == "PA_bill"
levelsof label if role == "PA_bill" & value == r(max), local(f153) clean
display "PA_peak_month = `f153'"
* f154 = PA_peak_usd; expected 210.68254724679653
quietly summarize value if role == "PA_bill"
scalar f154 = r(max)
display "PA_peak_usd = " %20.6f f154
* f155 = PA_low_month; expected 2025-05
quietly summarize value if role == "PA_bill"
levelsof label if role == "PA_bill" & value == r(min), local(f155) clean
display "PA_low_month = `f155'"
* f156 = PA_low_usd; expected 117.57988557231687
quietly summarize value if role == "PA_bill"
scalar f156 = r(min)
display "PA_low_usd = " %20.6f f156
* f157 = RI_peak_month; expected 2025-07
quietly summarize value if role == "RI_bill"
levelsof label if role == "RI_bill" & value == r(max), local(f157) clean
display "RI_peak_month = `f157'"
* f158 = RI_peak_usd; expected 213.36566116722665
quietly summarize value if role == "RI_bill"
scalar f158 = r(max)
display "RI_peak_usd = " %20.6f f158
* f159 = RI_low_month; expected 2025-05
quietly summarize value if role == "RI_bill"
levelsof label if role == "RI_bill" & value == r(min), local(f159) clean
display "RI_low_month = `f159'"
* f160 = RI_low_usd; expected 130.9148755583121
quietly summarize value if role == "RI_bill"
scalar f160 = r(min)
display "RI_low_usd = " %20.6f f160
* f161 = SC_peak_month; expected 2025-07
quietly summarize value if role == "SC_bill"
levelsof label if role == "SC_bill" & value == r(max), local(f161) clean
display "SC_peak_month = `f161'"
* f162 = SC_peak_usd; expected 222.4858745275871
quietly summarize value if role == "SC_bill"
scalar f162 = r(max)
display "SC_peak_usd = " %20.6f f162
* f163 = SC_low_month; expected 2025-04
quietly summarize value if role == "SC_bill"
levelsof label if role == "SC_bill" & value == r(min), local(f163) clean
display "SC_low_month = `f163'"
* f164 = SC_low_usd; expected 124.68816651884234
quietly summarize value if role == "SC_bill"
scalar f164 = r(min)
display "SC_low_usd = " %20.6f f164
* f165 = SD_peak_month; expected 2025-01
quietly summarize value if role == "SD_bill"
levelsof label if role == "SD_bill" & value == r(max), local(f165) clean
display "SD_peak_month = `f165'"
* f166 = SD_peak_usd; expected 159.33919384884257
quietly summarize value if role == "SD_bill"
scalar f166 = r(max)
display "SD_peak_usd = " %20.6f f166
* f167 = SD_low_month; expected 2025-05
quietly summarize value if role == "SD_bill"
levelsof label if role == "SD_bill" & value == r(min), local(f167) clean
display "SD_low_month = `f167'"
* f168 = SD_low_usd; expected 108.85469080275709
quietly summarize value if role == "SD_bill"
scalar f168 = r(min)
display "SD_low_usd = " %20.6f f168
* f169 = TN_peak_month; expected 2025-07
quietly summarize value if role == "TN_bill"
levelsof label if role == "TN_bill" & value == r(max), local(f169) clean
display "TN_peak_month = `f169'"
* f170 = TN_peak_usd; expected 201.63523807921445
quietly summarize value if role == "TN_bill"
scalar f170 = r(max)
display "TN_peak_usd = " %20.6f f170
* f171 = TN_low_month; expected 2025-11
quietly summarize value if role == "TN_bill"
levelsof label if role == "TN_bill" & value == r(min), local(f171) clean
display "TN_low_month = `f171'"
* f172 = TN_low_usd; expected 117.64130272105034
quietly summarize value if role == "TN_bill"
scalar f172 = r(min)
display "TN_low_usd = " %20.6f f172
* f173 = TX_peak_month; expected 2025-08
quietly summarize value if role == "TX_bill"
levelsof label if role == "TX_bill" & value == r(max), local(f173) clean
display "TX_peak_month = `f173'"
* f174 = TX_peak_usd; expected 232.2311824965748
quietly summarize value if role == "TX_bill"
scalar f174 = r(max)
display "TX_peak_usd = " %20.6f f174
* f175 = TX_low_month; expected 2025-04
quietly summarize value if role == "TX_bill"
levelsof label if role == "TX_bill" & value == r(min), local(f175) clean
display "TX_low_month = `f175'"
* f176 = TX_low_usd; expected 127.88400478108694
quietly summarize value if role == "TX_bill"
scalar f176 = r(min)
display "TX_low_usd = " %20.6f f176
* f177 = UT_peak_month; expected 2025-07
quietly summarize value if role == "UT_bill"
levelsof label if role == "UT_bill" & value == r(max), local(f177) clean
display "UT_peak_month = `f177'"
* f178 = UT_peak_usd; expected 146.2927932631579
quietly summarize value if role == "UT_bill"
scalar f178 = r(max)
display "UT_peak_usd = " %20.6f f178
* f179 = UT_low_month; expected 2025-04
quietly summarize value if role == "UT_bill"
levelsof label if role == "UT_bill" & value == r(min), local(f179) clean
display "UT_low_month = `f179'"
* f180 = UT_low_usd; expected 72.43027531459141
quietly summarize value if role == "UT_bill"
scalar f180 = r(min)
display "UT_low_usd = " %20.6f f180
* f181 = VA_peak_month; expected 2025-01
quietly summarize value if role == "VA_bill"
levelsof label if role == "VA_bill" & value == r(max), local(f181) clean
display "VA_peak_month = `f181'"
* f182 = VA_peak_usd; expected 227.05643843617196
quietly summarize value if role == "VA_bill"
scalar f182 = r(max)
display "VA_peak_usd = " %20.6f f182
* f183 = VA_low_month; expected 2025-04
quietly summarize value if role == "VA_bill"
levelsof label if role == "VA_bill" & value == r(min), local(f183) clean
display "VA_low_month = `f183'"
* f184 = VA_low_usd; expected 118.42694755451757
quietly summarize value if role == "VA_bill"
scalar f184 = r(min)
display "VA_low_usd = " %20.6f f184
* f185 = VT_peak_month; expected 2025-12
quietly summarize value if role == "VT_bill"
levelsof label if role == "VT_bill" & value == r(max), local(f185) clean
display "VT_peak_month = `f185'"
* f186 = VT_peak_usd; expected 172.34538056067635
quietly summarize value if role == "VT_bill"
scalar f186 = r(max)
display "VT_peak_usd = " %20.6f f186
* f187 = VT_low_month; expected 2025-05
quietly summarize value if role == "VT_bill"
levelsof label if role == "VT_bill" & value == r(min), local(f187) clean
display "VT_low_month = `f187'"
* f188 = VT_low_usd; expected 110.68423497205102
quietly summarize value if role == "VT_bill"
scalar f188 = r(min)
display "VT_low_usd = " %20.6f f188
* f189 = WA_peak_month; expected 2025-01
quietly summarize value if role == "WA_bill"
levelsof label if role == "WA_bill" & value == r(max), local(f189) clean
display "WA_peak_month = `f189'"
* f190 = WA_peak_usd; expected 158.71079215239288
quietly summarize value if role == "WA_bill"
scalar f190 = r(max)
display "WA_peak_usd = " %20.6f f190
* f191 = WA_low_month; expected 2025-06
quietly summarize value if role == "WA_bill"
levelsof label if role == "WA_bill" & value == r(min), local(f191) clean
display "WA_low_month = `f191'"
* f192 = WA_low_usd; expected 101.50174199469214
quietly summarize value if role == "WA_bill"
scalar f192 = r(min)
display "WA_low_usd = " %20.6f f192
* f193 = WI_peak_month; expected 2025-07
quietly summarize value if role == "WI_bill"
levelsof label if role == "WI_bill" & value == r(max), local(f193) clean
display "WI_peak_month = `f193'"
* f194 = WI_peak_usd; expected 155.2064906974556
quietly summarize value if role == "WI_bill"
scalar f194 = r(max)
display "WI_peak_usd = " %20.6f f194
* f195 = WI_low_month; expected 2025-04
quietly summarize value if role == "WI_bill"
levelsof label if role == "WI_bill" & value == r(min), local(f195) clean
display "WI_low_month = `f195'"
* f196 = WI_low_usd; expected 99.22479701773001
quietly summarize value if role == "WI_bill"
scalar f196 = r(min)
display "WI_low_usd = " %20.6f f196
* f197 = WV_peak_month; expected 2025-01
quietly summarize value if role == "WV_bill"
levelsof label if role == "WV_bill" & value == r(max), local(f197) clean
display "WV_peak_month = `f197'"
* f198 = WV_peak_usd; expected 251.73046486122826
quietly summarize value if role == "WV_bill"
scalar f198 = r(max)
display "WV_peak_usd = " %20.6f f198
* f199 = WV_low_month; expected 2025-05
quietly summarize value if role == "WV_bill"
levelsof label if role == "WV_bill" & value == r(min), local(f199) clean
display "WV_low_month = `f199'"
* f200 = WV_low_usd; expected 114.50395548170839
quietly summarize value if role == "WV_bill"
scalar f200 = r(min)
display "WV_low_usd = " %20.6f f200
* f201 = WY_peak_month; expected 2025-01
quietly summarize value if role == "WY_bill"
levelsof label if role == "WY_bill" & value == r(max), local(f201) clean
display "WY_peak_month = `f201'"
* f202 = WY_peak_usd; expected 143.94138362380932
quietly summarize value if role == "WY_bill"
scalar f202 = r(max)
display "WY_peak_usd = " %20.6f f202
* f203 = WY_low_month; expected 2025-09
quietly summarize value if role == "WY_bill"
levelsof label if role == "WY_bill" & value == r(min), local(f203) clean
display "WY_low_month = `f203'"
* f204 = WY_low_usd; expected 93.38310629825884
quietly summarize value if role == "WY_bill"
scalar f204 = r(min)
display "WY_low_usd = " %20.6f f204
* f205 = US_peak_month; expected 2025-07
quietly summarize value if role == "US_bill"
levelsof label if role == "US_bill" & value == r(max), local(f205) clean
display "US_peak_month = `f205'"
* f206 = US_peak_usd; expected 202.10108478953816
quietly summarize value if role == "US_bill"
scalar f206 = r(max)
display "US_peak_usd = " %20.6f f206
* f207 = US_low_month; expected 2025-04
quietly summarize value if role == "US_bill"
levelsof label if role == "US_bill" & value == r(min), local(f207) clean
display "US_low_month = `f207'"
* f208 = US_low_usd; expected 116.34701448246548
quietly summarize value if role == "US_bill"
scalar f208 = r(min)
display "US_low_usd = " %20.6f f208
