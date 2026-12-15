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
* f5 = AK_summer_max_usd; expected 133.460303163721
quietly summarize value if role == "AK_sum"
scalar f5 = r(max)
display "AK_summer_max_usd = " %20.6f f5
* f6 = AK_winter_max_usd; expected 195.3215229881083
quietly summarize value if role == "AK_win"
scalar f6 = r(max)
display "AK_winter_max_usd = " %20.6f f6
* f7 = AK_summer_over_winter_pct; expected -31.671481400518054
scalar f7 = (f5/f6-1)*100
display "AK_summer_over_winter_pct = " %20.6f f7
* f8 = AL_peak_month; expected 2025-07
quietly summarize value if role == "AL_bill"
levelsof label if role == "AL_bill" & value == r(max), local(f8) clean
display "AL_peak_month = `f8'"
* f9 = AL_peak_usd; expected 243.8775018295127
quietly summarize value if role == "AL_bill"
scalar f9 = r(max)
display "AL_peak_usd = " %20.6f f9
* f10 = AL_low_month; expected 2025-11
quietly summarize value if role == "AL_bill"
levelsof label if role == "AL_bill" & value == r(min), local(f10) clean
display "AL_low_month = `f10'"
* f11 = AL_low_usd; expected 142.98589614642464
quietly summarize value if role == "AL_bill"
scalar f11 = r(min)
display "AL_low_usd = " %20.6f f11
* f12 = AL_summer_max_usd; expected 243.8775018295127
quietly summarize value if role == "AL_sum"
scalar f12 = r(max)
display "AL_summer_max_usd = " %20.6f f12
* f13 = AL_winter_max_usd; expected 234.34586753667915
quietly summarize value if role == "AL_win"
scalar f13 = r(max)
display "AL_winter_max_usd = " %20.6f f13
* f14 = AL_summer_over_winter_pct; expected 4.067336195438442
scalar f14 = (f12/f13-1)*100
display "AL_summer_over_winter_pct = " %20.6f f14
* f15 = AR_peak_month; expected 2025-08
quietly summarize value if role == "AR_bill"
levelsof label if role == "AR_bill" & value == r(max), local(f15) clean
display "AR_peak_month = `f15'"
* f16 = AR_peak_usd; expected 190.9296043278985
quietly summarize value if role == "AR_bill"
scalar f16 = r(max)
display "AR_peak_usd = " %20.6f f16
* f17 = AR_low_month; expected 2025-11
quietly summarize value if role == "AR_bill"
levelsof label if role == "AR_bill" & value == r(min), local(f17) clean
display "AR_low_month = `f17'"
* f18 = AR_low_usd; expected 101.99387647773843
quietly summarize value if role == "AR_bill"
scalar f18 = r(min)
display "AR_low_usd = " %20.6f f18
* f19 = AR_summer_max_usd; expected 190.9296043278985
quietly summarize value if role == "AR_sum"
scalar f19 = r(max)
display "AR_summer_max_usd = " %20.6f f19
* f20 = AR_winter_max_usd; expected 159.30989502091322
quietly summarize value if role == "AR_win"
scalar f20 = r(max)
display "AR_winter_max_usd = " %20.6f f20
* f21 = AR_summer_over_winter_pct; expected 19.84792551827017
scalar f21 = (f19/f20-1)*100
display "AR_summer_over_winter_pct = " %20.6f f21
* f22 = AZ_peak_month; expected 2025-08
quietly summarize value if role == "AZ_bill"
levelsof label if role == "AZ_bill" & value == r(max), local(f22) clean
display "AZ_peak_month = `f22'"
* f23 = AZ_peak_usd; expected 261.65310285382355
quietly summarize value if role == "AZ_bill"
scalar f23 = r(max)
display "AZ_peak_usd = " %20.6f f23
* f24 = AZ_low_month; expected 2025-02
quietly summarize value if role == "AZ_bill"
levelsof label if role == "AZ_bill" & value == r(min), local(f24) clean
display "AZ_low_month = `f24'"
* f25 = AZ_low_usd; expected 99.00463436828765
quietly summarize value if role == "AZ_bill"
scalar f25 = r(min)
display "AZ_low_usd = " %20.6f f25
* f26 = AZ_summer_max_usd; expected 261.65310285382355
quietly summarize value if role == "AZ_sum"
scalar f26 = r(max)
display "AZ_summer_max_usd = " %20.6f f26
* f27 = AZ_winter_max_usd; expected 125.6136531204393
quietly summarize value if role == "AZ_win"
scalar f27 = r(max)
display "AZ_winter_max_usd = " %20.6f f27
* f28 = AZ_summer_over_winter_pct; expected 108.29989125700266
scalar f28 = (f26/f27-1)*100
display "AZ_summer_over_winter_pct = " %20.6f f28
* f29 = CA_peak_month; expected 2025-09
quietly summarize value if role == "CA_bill"
levelsof label if role == "CA_bill" & value == r(max), local(f29) clean
display "CA_peak_month = `f29'"
* f30 = CA_peak_usd; expected 200.05420736574825
quietly summarize value if role == "CA_bill"
scalar f30 = r(max)
display "CA_peak_usd = " %20.6f f30
* f31 = CA_low_month; expected 2025-04
quietly summarize value if role == "CA_bill"
levelsof label if role == "CA_bill" & value == r(min), local(f31) clean
display "CA_low_month = `f31'"
* f32 = CA_low_usd; expected 110.07332014864596
quietly summarize value if role == "CA_bill"
scalar f32 = r(min)
display "CA_low_usd = " %20.6f f32
* f33 = CA_summer_max_usd; expected 200.05420736574825
quietly summarize value if role == "CA_sum"
scalar f33 = r(max)
display "CA_summer_max_usd = " %20.6f f33
* f34 = CA_winter_max_usd; expected 166.20758698393982
quietly summarize value if role == "CA_win"
scalar f34 = r(max)
display "CA_winter_max_usd = " %20.6f f34
* f35 = CA_summer_over_winter_pct; expected 20.364064598975816
scalar f35 = (f33/f34-1)*100
display "CA_summer_over_winter_pct = " %20.6f f35
* f36 = CO_peak_month; expected 2025-07
quietly summarize value if role == "CO_bill"
levelsof label if role == "CO_bill" & value == r(max), local(f36) clean
display "CO_peak_month = `f36'"
* f37 = CO_peak_usd; expected 140.6014630522201
quietly summarize value if role == "CO_bill"
scalar f37 = r(max)
display "CO_peak_usd = " %20.6f f37
* f38 = CO_low_month; expected 2025-04
quietly summarize value if role == "CO_bill"
levelsof label if role == "CO_bill" & value == r(min), local(f38) clean
display "CO_low_month = `f38'"
* f39 = CO_low_usd; expected 83.00320447669245
quietly summarize value if role == "CO_bill"
scalar f39 = r(min)
display "CO_low_usd = " %20.6f f39
* f40 = CO_summer_max_usd; expected 140.6014630522201
quietly summarize value if role == "CO_sum"
scalar f40 = r(max)
display "CO_summer_max_usd = " %20.6f f40
* f41 = CO_winter_max_usd; expected 108.48554780115536
quietly summarize value if role == "CO_win"
scalar f41 = r(max)
display "CO_winter_max_usd = " %20.6f f41
* f42 = CO_summer_over_winter_pct; expected 29.603865124901652
scalar f42 = (f40/f41-1)*100
display "CO_summer_over_winter_pct = " %20.6f f42
* f43 = CT_peak_month; expected 2025-07
quietly summarize value if role == "CT_bill"
levelsof label if role == "CT_bill" & value == r(max), local(f43) clean
display "CT_peak_month = `f43'"
* f44 = CT_peak_usd; expected 280.64436604284657
quietly summarize value if role == "CT_bill"
scalar f44 = r(max)
display "CT_peak_usd = " %20.6f f44
* f45 = CT_low_month; expected 2025-10
quietly summarize value if role == "CT_bill"
levelsof label if role == "CT_bill" & value == r(min), local(f45) clean
display "CT_low_month = `f45'"
* f46 = CT_low_usd; expected 145.07434633968697
quietly summarize value if role == "CT_bill"
scalar f46 = r(min)
display "CT_low_usd = " %20.6f f46
* f47 = CT_summer_max_usd; expected 280.64436604284657
quietly summarize value if role == "CT_sum"
scalar f47 = r(max)
display "CT_summer_max_usd = " %20.6f f47
* f48 = CT_winter_max_usd; expected 264.66620567327425
quietly summarize value if role == "CT_win"
scalar f48 = r(max)
display "CT_winter_max_usd = " %20.6f f48
* f49 = CT_summer_over_winter_pct; expected 6.037098816196074
scalar f49 = (f47/f48-1)*100
display "CT_summer_over_winter_pct = " %20.6f f49
* f50 = DC_peak_month; expected 2025-07
quietly summarize value if role == "DC_bill"
levelsof label if role == "DC_bill" & value == r(max), local(f50) clean
display "DC_peak_month = `f50'"
* f51 = DC_peak_usd; expected 199.4127912542269
quietly summarize value if role == "DC_bill"
scalar f51 = r(max)
display "DC_peak_usd = " %20.6f f51
* f52 = DC_low_month; expected 2025-05
quietly summarize value if role == "DC_bill"
levelsof label if role == "DC_bill" & value == r(min), local(f52) clean
display "DC_low_month = `f52'"
* f53 = DC_low_usd; expected 103.55428209423567
quietly summarize value if role == "DC_bill"
scalar f53 = r(min)
display "DC_low_usd = " %20.6f f53
* f54 = DC_summer_max_usd; expected 199.4127912542269
quietly summarize value if role == "DC_sum"
scalar f54 = r(max)
display "DC_summer_max_usd = " %20.6f f54
* f55 = DC_winter_max_usd; expected 181.7468559748775
quietly summarize value if role == "DC_win"
scalar f55 = r(max)
display "DC_winter_max_usd = " %20.6f f55
* f56 = DC_summer_over_winter_pct; expected 9.720077513633218
scalar f56 = (f54/f55-1)*100
display "DC_summer_over_winter_pct = " %20.6f f56
* f57 = DE_peak_month; expected 2025-07
quietly summarize value if role == "DE_bill"
levelsof label if role == "DE_bill" & value == r(max), local(f57) clean
display "DE_peak_month = `f57'"
* f58 = DE_peak_usd; expected 205.30883746012518
quietly summarize value if role == "DE_bill"
scalar f58 = r(max)
display "DE_peak_usd = " %20.6f f58
* f59 = DE_low_month; expected 2025-10
quietly summarize value if role == "DE_bill"
levelsof label if role == "DE_bill" & value == r(min), local(f59) clean
display "DE_low_month = `f59'"
* f60 = DE_low_usd; expected 118.00166172202518
quietly summarize value if role == "DE_bill"
scalar f60 = r(min)
display "DE_low_usd = " %20.6f f60
* f61 = DE_summer_max_usd; expected 205.30883746012518
quietly summarize value if role == "DE_sum"
scalar f61 = r(max)
display "DE_summer_max_usd = " %20.6f f61
* f62 = DE_winter_max_usd; expected 191.7668113917736
quietly summarize value if role == "DE_win"
scalar f62 = r(max)
display "DE_winter_max_usd = " %20.6f f62
* f63 = DE_summer_over_winter_pct; expected 7.061715199866181
scalar f63 = (f61/f62-1)*100
display "DE_summer_over_winter_pct = " %20.6f f63
* f64 = FL_peak_month; expected 2025-08
quietly summarize value if role == "FL_bill"
levelsof label if role == "FL_bill" & value == r(max), local(f64) clean
display "FL_peak_month = `f64'"
* f65 = FL_peak_usd; expected 222.51276087264347
quietly summarize value if role == "FL_bill"
scalar f65 = r(max)
display "FL_peak_usd = " %20.6f f65
* f66 = FL_low_month; expected 2025-03
quietly summarize value if role == "FL_bill"
levelsof label if role == "FL_bill" & value == r(min), local(f66) clean
display "FL_low_month = `f66'"
* f67 = FL_low_usd; expected 131.20536373466524
quietly summarize value if role == "FL_bill"
scalar f67 = r(min)
display "FL_low_usd = " %20.6f f67
* f68 = FL_summer_max_usd; expected 222.51276087264347
quietly summarize value if role == "FL_sum"
scalar f68 = r(max)
display "FL_summer_max_usd = " %20.6f f68
* f69 = FL_winter_max_usd; expected 153.0271872818665
quietly summarize value if role == "FL_win"
scalar f69 = r(max)
display "FL_winter_max_usd = " %20.6f f69
* f70 = FL_summer_over_winter_pct; expected 45.40733893434823
scalar f70 = (f68/f69-1)*100
display "FL_summer_over_winter_pct = " %20.6f f70
* f71 = GA_peak_month; expected 2025-07
quietly summarize value if role == "GA_bill"
levelsof label if role == "GA_bill" & value == r(max), local(f71) clean
display "GA_peak_month = `f71'"
* f72 = GA_peak_usd; expected 231.59595886303342
quietly summarize value if role == "GA_bill"
scalar f72 = r(max)
display "GA_peak_usd = " %20.6f f72
* f73 = GA_low_month; expected 2025-04
quietly summarize value if role == "GA_bill"
levelsof label if role == "GA_bill" & value == r(min), local(f73) clean
display "GA_low_month = `f73'"
* f74 = GA_low_usd; expected 121.02886236956545
quietly summarize value if role == "GA_bill"
scalar f74 = r(min)
display "GA_low_usd = " %20.6f f74
* f75 = GA_summer_max_usd; expected 231.59595886303342
quietly summarize value if role == "GA_sum"
scalar f75 = r(max)
display "GA_summer_max_usd = " %20.6f f75
* f76 = GA_winter_max_usd; expected 191.8286819430899
quietly summarize value if role == "GA_win"
scalar f76 = r(max)
display "GA_winter_max_usd = " %20.6f f76
* f77 = GA_summer_over_winter_pct; expected 20.730620946319878
scalar f77 = (f75/f76-1)*100
display "GA_summer_over_winter_pct = " %20.6f f77
* f78 = HI_peak_month; expected 2025-08
quietly summarize value if role == "HI_bill"
levelsof label if role == "HI_bill" & value == r(max), local(f78) clean
display "HI_peak_month = `f78'"
* f79 = HI_peak_usd; expected 223.45878130830292
quietly summarize value if role == "HI_bill"
scalar f79 = r(max)
display "HI_peak_usd = " %20.6f f79
* f80 = HI_low_month; expected 2025-02
quietly summarize value if role == "HI_bill"
levelsof label if role == "HI_bill" & value == r(min), local(f80) clean
display "HI_low_month = `f80'"
* f81 = HI_low_usd; expected 182.19291796296258
quietly summarize value if role == "HI_bill"
scalar f81 = r(min)
display "HI_low_usd = " %20.6f f81
* f82 = HI_summer_max_usd; expected 223.45878130830292
quietly summarize value if role == "HI_sum"
scalar f82 = r(max)
display "HI_summer_max_usd = " %20.6f f82
* f83 = HI_winter_max_usd; expected 222.02459336562717
quietly summarize value if role == "HI_win"
scalar f83 = r(max)
display "HI_winter_max_usd = " %20.6f f83
* f84 = HI_summer_over_winter_pct; expected 0.6459590448675945
scalar f84 = (f82/f83-1)*100
display "HI_summer_over_winter_pct = " %20.6f f84
* f85 = IA_peak_month; expected 2025-07
quietly summarize value if role == "IA_bill"
levelsof label if role == "IA_bill" & value == r(max), local(f85) clean
display "IA_peak_month = `f85'"
* f86 = IA_peak_usd; expected 173.26214141784635
quietly summarize value if role == "IA_bill"
scalar f86 = r(max)
display "IA_peak_usd = " %20.6f f86
* f87 = IA_low_month; expected 2025-04
quietly summarize value if role == "IA_bill"
levelsof label if role == "IA_bill" & value == r(min), local(f87) clean
display "IA_low_month = `f87'"
* f88 = IA_low_usd; expected 85.77185063461572
quietly summarize value if role == "IA_bill"
scalar f88 = r(min)
display "IA_low_usd = " %20.6f f88
* f89 = IA_summer_max_usd; expected 173.26214141784635
quietly summarize value if role == "IA_sum"
scalar f89 = r(max)
display "IA_summer_max_usd = " %20.6f f89
* f90 = IA_winter_max_usd; expected 131.7153472533338
quietly summarize value if role == "IA_win"
scalar f90 = r(max)
display "IA_winter_max_usd = " %20.6f f90
* f91 = IA_summer_over_winter_pct; expected 31.54286499704839
scalar f91 = (f89/f90-1)*100
display "IA_summer_over_winter_pct = " %20.6f f91
* f92 = ID_peak_month; expected 2025-01
quietly summarize value if role == "ID_bill"
levelsof label if role == "ID_bill" & value == r(max), local(f92) clean
display "ID_peak_month = `f92'"
* f93 = ID_peak_usd; expected 138.1994850412062
quietly summarize value if role == "ID_bill"
scalar f93 = r(max)
display "ID_peak_usd = " %20.6f f93
* f94 = ID_low_month; expected 2025-05
quietly summarize value if role == "ID_bill"
levelsof label if role == "ID_bill" & value == r(min), local(f94) clean
display "ID_low_month = `f94'"
* f95 = ID_low_usd; expected 88.66283387123943
quietly summarize value if role == "ID_bill"
scalar f95 = r(min)
display "ID_low_usd = " %20.6f f95
* f96 = ID_summer_max_usd; expected 129.98395537931523
quietly summarize value if role == "ID_sum"
scalar f96 = r(max)
display "ID_summer_max_usd = " %20.6f f96
* f97 = ID_winter_max_usd; expected 138.1994850412062
quietly summarize value if role == "ID_win"
scalar f97 = r(max)
display "ID_winter_max_usd = " %20.6f f97
* f98 = ID_summer_over_winter_pct; expected -5.944689055419694
scalar f98 = (f96/f97-1)*100
display "ID_summer_over_winter_pct = " %20.6f f98
* f99 = IL_peak_month; expected 2025-07
quietly summarize value if role == "IL_bill"
levelsof label if role == "IL_bill" & value == r(max), local(f99) clean
display "IL_peak_month = `f99'"
* f100 = IL_peak_usd; expected 182.82527218563214
quietly summarize value if role == "IL_bill"
scalar f100 = r(max)
display "IL_peak_usd = " %20.6f f100
* f101 = IL_low_month; expected 2025-04
quietly summarize value if role == "IL_bill"
levelsof label if role == "IL_bill" & value == r(min), local(f101) clean
display "IL_low_month = `f101'"
* f102 = IL_low_usd; expected 95.3592150705635
quietly summarize value if role == "IL_bill"
scalar f102 = r(min)
display "IL_low_usd = " %20.6f f102
* f103 = IL_summer_max_usd; expected 182.82527218563214
quietly summarize value if role == "IL_sum"
scalar f103 = r(max)
display "IL_summer_max_usd = " %20.6f f103
* f104 = IL_winter_max_usd; expected 130.32644256224185
quietly summarize value if role == "IL_win"
scalar f104 = r(max)
display "IL_winter_max_usd = " %20.6f f104
* f105 = IL_summer_over_winter_pct; expected 40.28256168990241
scalar f105 = (f103/f104-1)*100
display "IL_summer_over_winter_pct = " %20.6f f105
* f106 = IN_peak_month; expected 2025-07
quietly summarize value if role == "IN_bill"
levelsof label if role == "IN_bill" & value == r(max), local(f106) clean
display "IN_peak_month = `f106'"
* f107 = IN_peak_usd; expected 203.5647296685378
quietly summarize value if role == "IN_bill"
scalar f107 = r(max)
display "IN_peak_usd = " %20.6f f107
* f108 = IN_low_month; expected 2025-04
quietly summarize value if role == "IN_bill"
levelsof label if role == "IN_bill" & value == r(min), local(f108) clean
display "IN_low_month = `f108'"
* f109 = IN_low_usd; expected 114.72557994123322
quietly summarize value if role == "IN_bill"
scalar f109 = r(min)
display "IN_low_usd = " %20.6f f109
* f110 = IN_summer_max_usd; expected 203.5647296685378
quietly summarize value if role == "IN_sum"
scalar f110 = r(max)
display "IN_summer_max_usd = " %20.6f f110
* f111 = IN_winter_max_usd; expected 177.2553894568713
quietly summarize value if role == "IN_win"
scalar f111 = r(max)
display "IN_winter_max_usd = " %20.6f f111
* f112 = IN_summer_over_winter_pct; expected 14.842617926755853
scalar f112 = (f110/f111-1)*100
display "IN_summer_over_winter_pct = " %20.6f f112
* f113 = KS_peak_month; expected 2025-07
quietly summarize value if role == "KS_bill"
levelsof label if role == "KS_bill" & value == r(max), local(f113) clean
display "KS_peak_month = `f113'"
* f114 = KS_peak_usd; expected 186.4827006027142
quietly summarize value if role == "KS_bill"
scalar f114 = r(max)
display "KS_peak_usd = " %20.6f f114
* f115 = KS_low_month; expected 2025-04
quietly summarize value if role == "KS_bill"
levelsof label if role == "KS_bill" & value == r(min), local(f115) clean
display "KS_low_month = `f115'"
* f116 = KS_low_usd; expected 90.73729857350017
quietly summarize value if role == "KS_bill"
scalar f116 = r(min)
display "KS_low_usd = " %20.6f f116
* f117 = KS_summer_max_usd; expected 186.4827006027142
quietly summarize value if role == "KS_sum"
scalar f117 = r(max)
display "KS_summer_max_usd = " %20.6f f117
* f118 = KS_winter_max_usd; expected 136.08573715612715
quietly summarize value if role == "KS_win"
scalar f118 = r(max)
display "KS_winter_max_usd = " %20.6f f118
* f119 = KS_summer_over_winter_pct; expected 37.033244261864205
scalar f119 = (f117/f118-1)*100
display "KS_summer_over_winter_pct = " %20.6f f119
* f120 = KY_peak_month; expected 2025-07
quietly summarize value if role == "KY_bill"
levelsof label if role == "KY_bill" & value == r(max), local(f120) clean
display "KY_peak_month = `f120'"
* f121 = KY_peak_usd; expected 189.23382373430118
quietly summarize value if role == "KY_bill"
scalar f121 = r(max)
display "KY_peak_usd = " %20.6f f121
* f122 = KY_low_month; expected 2025-05
quietly summarize value if role == "KY_bill"
levelsof label if role == "KY_bill" & value == r(min), local(f122) clean
display "KY_low_month = `f122'"
* f123 = KY_low_usd; expected 108.86703621564527
quietly summarize value if role == "KY_bill"
scalar f123 = r(min)
display "KY_low_usd = " %20.6f f123
* f124 = KY_summer_max_usd; expected 189.23382373430118
quietly summarize value if role == "KY_sum"
scalar f124 = r(max)
display "KY_summer_max_usd = " %20.6f f124
* f125 = KY_winter_max_usd; expected 189.0750051543072
quietly summarize value if role == "KY_win"
scalar f125 = r(max)
display "KY_winter_max_usd = " %20.6f f125
* f126 = KY_summer_over_winter_pct; expected 0.08399766001030429
scalar f126 = (f124/f125-1)*100
display "KY_summer_over_winter_pct = " %20.6f f126
* f127 = LA_peak_month; expected 2025-07
quietly summarize value if role == "LA_bill"
levelsof label if role == "LA_bill" & value == r(max), local(f127) clean
display "LA_peak_month = `f127'"
* f128 = LA_peak_usd; expected 212.53808390623186
quietly summarize value if role == "LA_bill"
scalar f128 = r(max)
display "LA_peak_usd = " %20.6f f128
* f129 = LA_low_month; expected 2025-11
quietly summarize value if role == "LA_bill"
levelsof label if role == "LA_bill" & value == r(min), local(f129) clean
display "LA_low_month = `f129'"
* f130 = LA_low_usd; expected 113.02170245021959
quietly summarize value if role == "LA_bill"
scalar f130 = r(min)
display "LA_low_usd = " %20.6f f130
* f131 = LA_summer_max_usd; expected 212.53808390623186
quietly summarize value if role == "LA_sum"
scalar f131 = r(max)
display "LA_summer_max_usd = " %20.6f f131
* f132 = LA_winter_max_usd; expected 153.45754743326185
quietly summarize value if role == "LA_win"
scalar f132 = r(max)
display "LA_winter_max_usd = " %20.6f f132
* f133 = LA_summer_over_winter_pct; expected 38.499596442895026
scalar f133 = (f131/f132-1)*100
display "LA_summer_over_winter_pct = " %20.6f f133
* f134 = MA_peak_month; expected 2025-07
quietly summarize value if role == "MA_bill"
levelsof label if role == "MA_bill" & value == r(max), local(f134) clean
display "MA_peak_month = `f134'"
* f135 = MA_peak_usd; expected 237.61110519310873
quietly summarize value if role == "MA_bill"
scalar f135 = r(max)
display "MA_peak_usd = " %20.6f f135
* f136 = MA_low_month; expected 2025-05
quietly summarize value if role == "MA_bill"
levelsof label if role == "MA_bill" & value == r(min), local(f136) clean
display "MA_low_month = `f136'"
* f137 = MA_low_usd; expected 144.5092916772124
quietly summarize value if role == "MA_bill"
scalar f137 = r(min)
display "MA_low_usd = " %20.6f f137
* f138 = MA_summer_max_usd; expected 237.61110519310873
quietly summarize value if role == "MA_sum"
scalar f138 = r(max)
display "MA_summer_max_usd = " %20.6f f138
* f139 = MA_winter_max_usd; expected 206.05627718757088
quietly summarize value if role == "MA_win"
scalar f139 = r(max)
display "MA_winter_max_usd = " %20.6f f139
* f140 = MA_summer_over_winter_pct; expected 15.313694120957933
scalar f140 = (f138/f139-1)*100
display "MA_summer_over_winter_pct = " %20.6f f140
* f141 = MD_peak_month; expected 2025-01
quietly summarize value if role == "MD_bill"
levelsof label if role == "MD_bill" & value == r(max), local(f141) clean
display "MD_peak_month = `f141'"
* f142 = MD_peak_usd; expected 251.10195448559176
quietly summarize value if role == "MD_bill"
scalar f142 = r(max)
display "MD_peak_usd = " %20.6f f142
* f143 = MD_low_month; expected 2025-05
quietly summarize value if role == "MD_bill"
levelsof label if role == "MD_bill" & value == r(min), local(f143) clean
display "MD_low_month = `f143'"
* f144 = MD_low_usd; expected 132.99960637027635
quietly summarize value if role == "MD_bill"
scalar f144 = r(min)
display "MD_low_usd = " %20.6f f144
* f145 = MD_summer_max_usd; expected 236.3110274996936
quietly summarize value if role == "MD_sum"
scalar f145 = r(max)
display "MD_summer_max_usd = " %20.6f f145
* f146 = MD_winter_max_usd; expected 251.10195448559176
quietly summarize value if role == "MD_win"
scalar f146 = r(max)
display "MD_winter_max_usd = " %20.6f f146
* f147 = MD_summer_over_winter_pct; expected -5.890406952904403
scalar f147 = (f145/f146-1)*100
display "MD_summer_over_winter_pct = " %20.6f f147
* f148 = ME_peak_month; expected 2025-03
quietly summarize value if role == "ME_bill"
levelsof label if role == "ME_bill" & value == r(max), local(f148) clean
display "ME_peak_month = `f148'"
* f149 = ME_peak_usd; expected 176.92675905028804
quietly summarize value if role == "ME_bill"
scalar f149 = r(max)
display "ME_peak_usd = " %20.6f f149
* f150 = ME_low_month; expected 2025-06
quietly summarize value if role == "ME_bill"
levelsof label if role == "ME_bill" & value == r(min), local(f150) clean
display "ME_low_month = `f150'"
* f151 = ME_low_usd; expected 122.94392671910308
quietly summarize value if role == "ME_bill"
scalar f151 = r(min)
display "ME_low_usd = " %20.6f f151
* f152 = ME_summer_max_usd; expected 154.75151184884234
quietly summarize value if role == "ME_sum"
scalar f152 = r(max)
display "ME_summer_max_usd = " %20.6f f152
* f153 = ME_winter_max_usd; expected 175.23597183841733
quietly summarize value if role == "ME_win"
scalar f153 = r(max)
display "ME_winter_max_usd = " %20.6f f153
* f154 = ME_summer_over_winter_pct; expected -11.68964327054004
scalar f154 = (f152/f153-1)*100
display "ME_summer_over_winter_pct = " %20.6f f154
* f155 = MI_peak_month; expected 2025-07
quietly summarize value if role == "MI_bill"
levelsof label if role == "MI_bill" & value == r(max), local(f155) clean
display "MI_peak_month = `f155'"
* f156 = MI_peak_usd; expected 185.75013365151133
quietly summarize value if role == "MI_bill"
scalar f156 = r(max)
display "MI_peak_usd = " %20.6f f156
* f157 = MI_low_month; expected 2025-05
quietly summarize value if role == "MI_bill"
levelsof label if role == "MI_bill" & value == r(min), local(f157) clean
display "MI_low_month = `f157'"
* f158 = MI_low_usd; expected 100.3929468195145
quietly summarize value if role == "MI_bill"
scalar f158 = r(min)
display "MI_low_usd = " %20.6f f158
* f159 = MI_summer_max_usd; expected 185.75013365151133
quietly summarize value if role == "MI_sum"
scalar f159 = r(max)
display "MI_summer_max_usd = " %20.6f f159
* f160 = MI_winter_max_usd; expected 136.44691796966165
quietly summarize value if role == "MI_win"
scalar f160 = r(max)
display "MI_winter_max_usd = " %20.6f f160
* f161 = MI_summer_over_winter_pct; expected 36.1336235478855
scalar f161 = (f159/f160-1)*100
display "MI_summer_over_winter_pct = " %20.6f f161
* f162 = MN_peak_month; expected 2025-07
quietly summarize value if role == "MN_bill"
levelsof label if role == "MN_bill" & value == r(max), local(f162) clean
display "MN_peak_month = `f162'"
* f163 = MN_peak_usd; expected 156.1041859122557
quietly summarize value if role == "MN_bill"
scalar f163 = r(max)
display "MN_peak_usd = " %20.6f f163
* f164 = MN_low_month; expected 2025-04
quietly summarize value if role == "MN_bill"
levelsof label if role == "MN_bill" & value == r(min), local(f164) clean
display "MN_low_month = `f164'"
* f165 = MN_low_usd; expected 92.09125746416264
quietly summarize value if role == "MN_bill"
scalar f165 = r(min)
display "MN_low_usd = " %20.6f f165
* f166 = MN_summer_max_usd; expected 156.1041859122557
quietly summarize value if role == "MN_sum"
scalar f166 = r(max)
display "MN_summer_max_usd = " %20.6f f166
* f167 = MN_winter_max_usd; expected 132.5631948090793
quietly summarize value if role == "MN_win"
scalar f167 = r(max)
display "MN_winter_max_usd = " %20.6f f167
* f168 = MN_summer_over_winter_pct; expected 17.758316052265254
scalar f168 = (f166/f167-1)*100
display "MN_summer_over_winter_pct = " %20.6f f168
* f169 = MO_peak_month; expected 2025-07
quietly summarize value if role == "MO_bill"
levelsof label if role == "MO_bill" & value == r(max), local(f169) clean
display "MO_peak_month = `f169'"
* f170 = MO_peak_usd; expected 217.6327491304335
quietly summarize value if role == "MO_bill"
scalar f170 = r(max)
display "MO_peak_usd = " %20.6f f170
* f171 = MO_low_month; expected 2025-04
quietly summarize value if role == "MO_bill"
levelsof label if role == "MO_bill" & value == r(min), local(f171) clean
display "MO_low_month = `f171'"
* f172 = MO_low_usd; expected 93.63599057868925
quietly summarize value if role == "MO_bill"
scalar f172 = r(min)
display "MO_low_usd = " %20.6f f172
* f173 = MO_summer_max_usd; expected 217.6327491304335
quietly summarize value if role == "MO_sum"
scalar f173 = r(max)
display "MO_summer_max_usd = " %20.6f f173
* f174 = MO_winter_max_usd; expected 149.67706688348238
quietly summarize value if role == "MO_win"
scalar f174 = r(max)
display "MO_winter_max_usd = " %20.6f f174
* f175 = MO_summer_over_winter_pct; expected 45.40153255398296
scalar f175 = (f173/f174-1)*100
display "MO_summer_over_winter_pct = " %20.6f f175
* f176 = MS_peak_month; expected 2025-07
quietly summarize value if role == "MS_bill"
levelsof label if role == "MS_bill" & value == r(max), local(f176) clean
display "MS_peak_month = `f176'"
* f177 = MS_peak_usd; expected 212.22567154415412
quietly summarize value if role == "MS_bill"
scalar f177 = r(max)
display "MS_peak_usd = " %20.6f f177
* f178 = MS_low_month; expected 2025-04
quietly summarize value if role == "MS_bill"
levelsof label if role == "MS_bill" & value == r(min), local(f178) clean
display "MS_low_month = `f178'"
* f179 = MS_low_usd; expected 130.8155888879463
quietly summarize value if role == "MS_bill"
scalar f179 = r(min)
display "MS_low_usd = " %20.6f f179
* f180 = MS_summer_max_usd; expected 212.22567154415412
quietly summarize value if role == "MS_sum"
scalar f180 = r(max)
display "MS_summer_max_usd = " %20.6f f180
* f181 = MS_winter_max_usd; expected 180.2840956244249
quietly summarize value if role == "MS_win"
scalar f181 = r(max)
display "MS_winter_max_usd = " %20.6f f181
* f182 = MS_summer_over_winter_pct; expected 17.717356491762427
scalar f182 = (f180/f181-1)*100
display "MS_summer_over_winter_pct = " %20.6f f182
* f183 = MT_peak_month; expected 2025-02
quietly summarize value if role == "MT_bill"
levelsof label if role == "MT_bill" & value == r(max), local(f183) clean
display "MT_peak_month = `f183'"
* f184 = MT_peak_usd; expected 140.7509649227427
quietly summarize value if role == "MT_bill"
scalar f184 = r(max)
display "MT_peak_usd = " %20.6f f184
* f185 = MT_low_month; expected 2025-05
quietly summarize value if role == "MT_bill"
levelsof label if role == "MT_bill" & value == r(min), local(f185) clean
display "MT_low_month = `f185'"
* f186 = MT_low_usd; expected 88.19262629215275
quietly summarize value if role == "MT_bill"
scalar f186 = r(min)
display "MT_low_usd = " %20.6f f186
* f187 = MT_summer_max_usd; expected 117.58128884279488
quietly summarize value if role == "MT_sum"
scalar f187 = r(max)
display "MT_summer_max_usd = " %20.6f f187
* f188 = MT_winter_max_usd; expected 140.7509649227427
quietly summarize value if role == "MT_win"
scalar f188 = r(max)
display "MT_winter_max_usd = " %20.6f f188
* f189 = MT_summer_over_winter_pct; expected -16.461468731433214
scalar f189 = (f187/f188-1)*100
display "MT_summer_over_winter_pct = " %20.6f f189
* f190 = NC_peak_month; expected 2025-01
quietly summarize value if role == "NC_bill"
levelsof label if role == "NC_bill" & value == r(max), local(f190) clean
display "NC_peak_month = `f190'"
* f191 = NC_peak_usd; expected 187.67764170458682
quietly summarize value if role == "NC_bill"
scalar f191 = r(max)
display "NC_peak_usd = " %20.6f f191
* f192 = NC_low_month; expected 2025-04
quietly summarize value if role == "NC_bill"
levelsof label if role == "NC_bill" & value == r(min), local(f192) clean
display "NC_low_month = `f192'"
* f193 = NC_low_usd; expected 112.29040477752547
quietly summarize value if role == "NC_bill"
scalar f193 = r(min)
display "NC_low_usd = " %20.6f f193
* f194 = NC_summer_max_usd; expected 185.70287617275264
quietly summarize value if role == "NC_sum"
scalar f194 = r(max)
display "NC_summer_max_usd = " %20.6f f194
* f195 = NC_winter_max_usd; expected 187.67764170458682
quietly summarize value if role == "NC_win"
scalar f195 = r(max)
display "NC_winter_max_usd = " %20.6f f195
* f196 = NC_summer_over_winter_pct; expected -1.052211394974023
scalar f196 = (f194/f195-1)*100
display "NC_summer_over_winter_pct = " %20.6f f196
* f197 = ND_peak_month; expected 2025-12
quietly summarize value if role == "ND_bill"
levelsof label if role == "ND_bill" & value == r(max), local(f197) clean
display "ND_peak_month = `f197'"
* f198 = ND_peak_usd; expected 163.7933794280762
quietly summarize value if role == "ND_bill"
scalar f198 = r(max)
display "ND_peak_usd = " %20.6f f198
* f199 = ND_low_month; expected 2025-04
quietly summarize value if role == "ND_bill"
levelsof label if role == "ND_bill" & value == r(min), local(f199) clean
display "ND_low_month = `f199'"
* f200 = ND_low_usd; expected 104.05456670452102
quietly summarize value if role == "ND_bill"
scalar f200 = r(min)
display "ND_low_usd = " %20.6f f200
* f201 = ND_summer_max_usd; expected 125.58697223083773
quietly summarize value if role == "ND_sum"
scalar f201 = r(max)
display "ND_summer_max_usd = " %20.6f f201
* f202 = ND_winter_max_usd; expected 163.7933794280762
quietly summarize value if role == "ND_win"
scalar f202 = r(max)
display "ND_winter_max_usd = " %20.6f f202
* f203 = ND_summer_over_winter_pct; expected -23.325977723058955
scalar f203 = (f201/f202-1)*100
display "ND_summer_over_winter_pct = " %20.6f f203
* f204 = NE_peak_month; expected 2025-07
quietly summarize value if role == "NE_bill"
levelsof label if role == "NE_bill" & value == r(max), local(f204) clean
display "NE_peak_month = `f204'"
* f205 = NE_peak_usd; expected 160.93347173818847
quietly summarize value if role == "NE_bill"
scalar f205 = r(max)
display "NE_peak_usd = " %20.6f f205
* f206 = NE_low_month; expected 2025-04
quietly summarize value if role == "NE_bill"
levelsof label if role == "NE_bill" & value == r(min), local(f206) clean
display "NE_low_month = `f206'"
* f207 = NE_low_usd; expected 87.28712386988127
quietly summarize value if role == "NE_bill"
scalar f207 = r(min)
display "NE_low_usd = " %20.6f f207
* f208 = NE_summer_max_usd; expected 160.93347173818847
quietly summarize value if role == "NE_sum"
scalar f208 = r(max)
display "NE_summer_max_usd = " %20.6f f208
* f209 = NE_winter_max_usd; expected 133.65874217080994
quietly summarize value if role == "NE_win"
scalar f209 = r(max)
display "NE_winter_max_usd = " %20.6f f209
* f210 = NE_summer_over_winter_pct; expected 20.406244383567994
scalar f210 = (f208/f209-1)*100
display "NE_summer_over_winter_pct = " %20.6f f210
* f211 = NH_peak_month; expected 2025-12
quietly summarize value if role == "NH_bill"
levelsof label if role == "NH_bill" & value == r(max), local(f211) clean
display "NH_peak_month = `f211'"
* f212 = NH_peak_usd; expected 198.13149258985092
quietly summarize value if role == "NH_bill"
scalar f212 = r(max)
display "NH_peak_usd = " %20.6f f212
* f213 = NH_low_month; expected 2025-05
quietly summarize value if role == "NH_bill"
levelsof label if role == "NH_bill" & value == r(min), local(f213) clean
display "NH_low_month = `f213'"
* f214 = NH_low_usd; expected 119.08813759190183
quietly summarize value if role == "NH_bill"
scalar f214 = r(min)
display "NH_low_usd = " %20.6f f214
* f215 = NH_summer_max_usd; expected 186.54605409954863
quietly summarize value if role == "NH_sum"
scalar f215 = r(max)
display "NH_summer_max_usd = " %20.6f f215
* f216 = NH_winter_max_usd; expected 198.13149258985092
quietly summarize value if role == "NH_win"
scalar f216 = r(max)
display "NH_winter_max_usd = " %20.6f f216
* f217 = NH_summer_over_winter_pct; expected -5.847348313417866
scalar f217 = (f215/f216-1)*100
display "NH_summer_over_winter_pct = " %20.6f f217
* f218 = NJ_peak_month; expected 2025-07
quietly summarize value if role == "NJ_bill"
levelsof label if role == "NJ_bill" & value == r(max), local(f218) clean
display "NJ_peak_month = `f218'"
* f219 = NJ_peak_usd; expected 287.5261525182198
quietly summarize value if role == "NJ_bill"
scalar f219 = r(max)
display "NJ_peak_usd = " %20.6f f219
* f220 = NJ_low_month; expected 2025-04
quietly summarize value if role == "NJ_bill"
levelsof label if role == "NJ_bill" & value == r(min), local(f220) clean
display "NJ_low_month = `f220'"
* f221 = NJ_low_usd; expected 97.0590124544958
quietly summarize value if role == "NJ_bill"
scalar f221 = r(min)
display "NJ_low_usd = " %20.6f f221
* f222 = NJ_summer_max_usd; expected 287.5261525182198
quietly summarize value if role == "NJ_sum"
scalar f222 = r(max)
display "NJ_summer_max_usd = " %20.6f f222
* f223 = NJ_winter_max_usd; expected 160.2323065899607
quietly summarize value if role == "NJ_win"
scalar f223 = r(max)
display "NJ_winter_max_usd = " %20.6f f223
* f224 = NJ_summer_over_winter_pct; expected 79.44330867932139
scalar f224 = (f222/f223-1)*100
display "NJ_summer_over_winter_pct = " %20.6f f224
* f225 = NM_peak_month; expected 2025-07
quietly summarize value if role == "NM_bill"
levelsof label if role == "NM_bill" & value == r(max), local(f225) clean
display "NM_peak_month = `f225'"
* f226 = NM_peak_usd; expected 135.7999374955063
quietly summarize value if role == "NM_bill"
scalar f226 = r(max)
display "NM_peak_usd = " %20.6f f226
* f227 = NM_low_month; expected 2025-04
quietly summarize value if role == "NM_bill"
levelsof label if role == "NM_bill" & value == r(min), local(f227) clean
display "NM_low_month = `f227'"
* f228 = NM_low_usd; expected 70.3736064390062
quietly summarize value if role == "NM_bill"
scalar f228 = r(min)
display "NM_low_usd = " %20.6f f228
* f229 = NM_summer_max_usd; expected 135.7999374955063
quietly summarize value if role == "NM_sum"
scalar f229 = r(max)
display "NM_summer_max_usd = " %20.6f f229
* f230 = NM_winter_max_usd; expected 98.33059816978339
quietly summarize value if role == "NM_win"
scalar f230 = r(max)
display "NM_winter_max_usd = " %20.6f f230
* f231 = NM_summer_over_winter_pct; expected 38.10547278582212
scalar f231 = (f229/f230-1)*100
display "NM_summer_over_winter_pct = " %20.6f f231
* f232 = NV_peak_month; expected 2025-08
quietly summarize value if role == "NV_bill"
levelsof label if role == "NV_bill" & value == r(max), local(f232) clean
display "NV_peak_month = `f232'"
* f233 = NV_peak_usd; expected 182.69170705259563
quietly summarize value if role == "NV_bill"
scalar f233 = r(max)
display "NV_peak_usd = " %20.6f f233
* f234 = NV_low_month; expected 2025-11
quietly summarize value if role == "NV_bill"
levelsof label if role == "NV_bill" & value == r(min), local(f234) clean
display "NV_low_month = `f234'"
* f235 = NV_low_usd; expected 82.63585079115148
quietly summarize value if role == "NV_bill"
scalar f235 = r(min)
display "NV_low_usd = " %20.6f f235
* f236 = NV_summer_max_usd; expected 182.69170705259563
quietly summarize value if role == "NV_sum"
scalar f236 = r(max)
display "NV_summer_max_usd = " %20.6f f236
* f237 = NV_winter_max_usd; expected 102.15168255492269
quietly summarize value if role == "NV_win"
scalar f237 = r(max)
display "NV_winter_max_usd = " %20.6f f237
* f238 = NV_summer_over_winter_pct; expected 78.84356134258479
scalar f238 = (f236/f237-1)*100
display "NV_summer_over_winter_pct = " %20.6f f238
* f239 = NY_peak_month; expected 2025-07
quietly summarize value if role == "NY_bill"
levelsof label if role == "NY_bill" & value == r(max), local(f239) clean
display "NY_peak_month = `f239'"
* f240 = NY_peak_usd; expected 219.08805005303722
quietly summarize value if role == "NY_bill"
scalar f240 = r(max)
display "NY_peak_usd = " %20.6f f240
* f241 = NY_low_month; expected 2025-04
quietly summarize value if role == "NY_bill"
levelsof label if role == "NY_bill" & value == r(min), local(f241) clean
display "NY_low_month = `f241'"
* f242 = NY_low_usd; expected 120.02578157152251
quietly summarize value if role == "NY_bill"
scalar f242 = r(min)
display "NY_low_usd = " %20.6f f242
* f243 = NY_summer_max_usd; expected 219.08805005303722
quietly summarize value if role == "NY_sum"
scalar f243 = r(max)
display "NY_summer_max_usd = " %20.6f f243
* f244 = NY_winter_max_usd; expected 172.0742219507501
quietly summarize value if role == "NY_win"
scalar f244 = r(max)
display "NY_winter_max_usd = " %20.6f f244
* f245 = NY_summer_over_winter_pct; expected 27.32183099206058
scalar f245 = (f243/f244-1)*100
display "NY_summer_over_winter_pct = " %20.6f f245
* f246 = OH_peak_month; expected 2025-07
quietly summarize value if role == "OH_bill"
levelsof label if role == "OH_bill" & value == r(max), local(f246) clean
display "OH_peak_month = `f246'"
* f247 = OH_peak_usd; expected 210.85736301319093
quietly summarize value if role == "OH_bill"
scalar f247 = r(max)
display "OH_peak_usd = " %20.6f f247
* f248 = OH_low_month; expected 2025-04
quietly summarize value if role == "OH_bill"
levelsof label if role == "OH_bill" & value == r(min), local(f248) clean
display "OH_low_month = `f248'"
* f249 = OH_low_usd; expected 107.41840276363509
quietly summarize value if role == "OH_bill"
scalar f249 = r(min)
display "OH_low_usd = " %20.6f f249
* f250 = OH_summer_max_usd; expected 210.85736301319093
quietly summarize value if role == "OH_sum"
scalar f250 = r(max)
display "OH_summer_max_usd = " %20.6f f250
* f251 = OH_winter_max_usd; expected 178.04709109586338
quietly summarize value if role == "OH_win"
scalar f251 = r(max)
display "OH_winter_max_usd = " %20.6f f251
* f252 = OH_summer_over_winter_pct; expected 18.42786181755813
scalar f252 = (f250/f251-1)*100
display "OH_summer_over_winter_pct = " %20.6f f252
* f253 = OK_peak_month; expected 2025-07
quietly summarize value if role == "OK_bill"
levelsof label if role == "OK_bill" & value == r(max), local(f253) clean
display "OK_peak_month = `f253'"
* f254 = OK_peak_usd; expected 206.45172763328375
quietly summarize value if role == "OK_bill"
scalar f254 = r(max)
display "OK_peak_usd = " %20.6f f254
* f255 = OK_low_month; expected 2025-04
quietly summarize value if role == "OK_bill"
levelsof label if role == "OK_bill" & value == r(min), local(f255) clean
display "OK_low_month = `f255'"
* f256 = OK_low_usd; expected 96.65352047715719
quietly summarize value if role == "OK_bill"
scalar f256 = r(min)
display "OK_low_usd = " %20.6f f256
* f257 = OK_summer_max_usd; expected 206.45172763328375
quietly summarize value if role == "OK_sum"
scalar f257 = r(max)
display "OK_summer_max_usd = " %20.6f f257
* f258 = OK_winter_max_usd; expected 150.29982305547247
quietly summarize value if role == "OK_win"
scalar f258 = r(max)
display "OK_winter_max_usd = " %20.6f f258
* f259 = OK_summer_over_winter_pct; expected 37.35992726823558
scalar f259 = (f257/f258-1)*100
display "OK_summer_over_winter_pct = " %20.6f f259
* f260 = OR_peak_month; expected 2025-01
quietly summarize value if role == "OR_bill"
levelsof label if role == "OR_bill" & value == r(max), local(f260) clean
display "OR_peak_month = `f260'"
* f261 = OR_peak_usd; expected 173.51882885083887
quietly summarize value if role == "OR_bill"
scalar f261 = r(max)
display "OR_peak_usd = " %20.6f f261
* f262 = OR_low_month; expected 2025-05
quietly summarize value if role == "OR_bill"
levelsof label if role == "OR_bill" & value == r(min), local(f262) clean
display "OR_low_month = `f262'"
* f263 = OR_low_usd; expected 107.63045629886861
quietly summarize value if role == "OR_bill"
scalar f263 = r(min)
display "OR_low_usd = " %20.6f f263
* f264 = OR_summer_max_usd; expected 141.4707214742573
quietly summarize value if role == "OR_sum"
scalar f264 = r(max)
display "OR_summer_max_usd = " %20.6f f264
* f265 = OR_winter_max_usd; expected 173.51882885083887
quietly summarize value if role == "OR_win"
scalar f265 = r(max)
display "OR_winter_max_usd = " %20.6f f265
* f266 = OR_summer_over_winter_pct; expected -18.46952724890216
scalar f266 = (f264/f265-1)*100
display "OR_summer_over_winter_pct = " %20.6f f266
* f267 = PA_peak_month; expected 2025-07
quietly summarize value if role == "PA_bill"
levelsof label if role == "PA_bill" & value == r(max), local(f267) clean
display "PA_peak_month = `f267'"
* f268 = PA_peak_usd; expected 210.68254724679653
quietly summarize value if role == "PA_bill"
scalar f268 = r(max)
display "PA_peak_usd = " %20.6f f268
* f269 = PA_low_month; expected 2025-05
quietly summarize value if role == "PA_bill"
levelsof label if role == "PA_bill" & value == r(min), local(f269) clean
display "PA_low_month = `f269'"
* f270 = PA_low_usd; expected 117.57988557231687
quietly summarize value if role == "PA_bill"
scalar f270 = r(min)
display "PA_low_usd = " %20.6f f270
* f271 = PA_summer_max_usd; expected 210.68254724679653
quietly summarize value if role == "PA_sum"
scalar f271 = r(max)
display "PA_summer_max_usd = " %20.6f f271
* f272 = PA_winter_max_usd; expected 207.8196126901991
quietly summarize value if role == "PA_win"
scalar f272 = r(max)
display "PA_winter_max_usd = " %20.6f f272
* f273 = PA_summer_over_winter_pct; expected 1.3776055683758948
scalar f273 = (f271/f272-1)*100
display "PA_summer_over_winter_pct = " %20.6f f273
* f274 = RI_peak_month; expected 2025-07
quietly summarize value if role == "RI_bill"
levelsof label if role == "RI_bill" & value == r(max), local(f274) clean
display "RI_peak_month = `f274'"
* f275 = RI_peak_usd; expected 213.36566116722665
quietly summarize value if role == "RI_bill"
scalar f275 = r(max)
display "RI_peak_usd = " %20.6f f275
* f276 = RI_low_month; expected 2025-05
quietly summarize value if role == "RI_bill"
levelsof label if role == "RI_bill" & value == r(min), local(f276) clean
display "RI_low_month = `f276'"
* f277 = RI_low_usd; expected 130.9148755583121
quietly summarize value if role == "RI_bill"
scalar f277 = r(min)
display "RI_low_usd = " %20.6f f277
* f278 = RI_summer_max_usd; expected 213.36566116722665
quietly summarize value if role == "RI_sum"
scalar f278 = r(max)
display "RI_summer_max_usd = " %20.6f f278
* f279 = RI_winter_max_usd; expected 207.73879974593962
quietly summarize value if role == "RI_win"
scalar f279 = r(max)
display "RI_winter_max_usd = " %20.6f f279
* f280 = RI_summer_over_winter_pct; expected 2.7086232461959847
scalar f280 = (f278/f279-1)*100
display "RI_summer_over_winter_pct = " %20.6f f280
* f281 = SC_peak_month; expected 2025-07
quietly summarize value if role == "SC_bill"
levelsof label if role == "SC_bill" & value == r(max), local(f281) clean
display "SC_peak_month = `f281'"
* f282 = SC_peak_usd; expected 222.4858745275871
quietly summarize value if role == "SC_bill"
scalar f282 = r(max)
display "SC_peak_usd = " %20.6f f282
* f283 = SC_low_month; expected 2025-04
quietly summarize value if role == "SC_bill"
levelsof label if role == "SC_bill" & value == r(min), local(f283) clean
display "SC_low_month = `f283'"
* f284 = SC_low_usd; expected 124.68816651884234
quietly summarize value if role == "SC_bill"
scalar f284 = r(min)
display "SC_low_usd = " %20.6f f284
* f285 = SC_summer_max_usd; expected 222.4858745275871
quietly summarize value if role == "SC_sum"
scalar f285 = r(max)
display "SC_summer_max_usd = " %20.6f f285
* f286 = SC_winter_max_usd; expected 204.68671453765106
quietly summarize value if role == "SC_win"
scalar f286 = r(max)
display "SC_winter_max_usd = " %20.6f f286
* f287 = SC_summer_over_winter_pct; expected 8.695806188565292
scalar f287 = (f285/f286-1)*100
display "SC_summer_over_winter_pct = " %20.6f f287
* f288 = SD_peak_month; expected 2025-01
quietly summarize value if role == "SD_bill"
levelsof label if role == "SD_bill" & value == r(max), local(f288) clean
display "SD_peak_month = `f288'"
* f289 = SD_peak_usd; expected 159.33919384884257
quietly summarize value if role == "SD_bill"
scalar f289 = r(max)
display "SD_peak_usd = " %20.6f f289
* f290 = SD_low_month; expected 2025-05
quietly summarize value if role == "SD_bill"
levelsof label if role == "SD_bill" & value == r(min), local(f290) clean
display "SD_low_month = `f290'"
* f291 = SD_low_usd; expected 108.85469080275709
quietly summarize value if role == "SD_bill"
scalar f291 = r(min)
display "SD_low_usd = " %20.6f f291
* f292 = SD_summer_max_usd; expected 153.53687727989745
quietly summarize value if role == "SD_sum"
scalar f292 = r(max)
display "SD_summer_max_usd = " %20.6f f292
* f293 = SD_winter_max_usd; expected 159.33919384884257
quietly summarize value if role == "SD_win"
scalar f293 = r(max)
display "SD_winter_max_usd = " %20.6f f293
* f294 = SD_summer_over_winter_pct; expected -3.6414873382938584
scalar f294 = (f292/f293-1)*100
display "SD_summer_over_winter_pct = " %20.6f f294
* f295 = TN_peak_month; expected 2025-07
quietly summarize value if role == "TN_bill"
levelsof label if role == "TN_bill" & value == r(max), local(f295) clean
display "TN_peak_month = `f295'"
* f296 = TN_peak_usd; expected 201.63523807921445
quietly summarize value if role == "TN_bill"
scalar f296 = r(max)
display "TN_peak_usd = " %20.6f f296
* f297 = TN_low_month; expected 2025-11
quietly summarize value if role == "TN_bill"
levelsof label if role == "TN_bill" & value == r(min), local(f297) clean
display "TN_low_month = `f297'"
* f298 = TN_low_usd; expected 117.64130272105034
quietly summarize value if role == "TN_bill"
scalar f298 = r(min)
display "TN_low_usd = " %20.6f f298
* f299 = TN_summer_max_usd; expected 201.63523807921445
quietly summarize value if role == "TN_sum"
scalar f299 = r(max)
display "TN_summer_max_usd = " %20.6f f299
* f300 = TN_winter_max_usd; expected 186.43721852375936
quietly summarize value if role == "TN_win"
scalar f300 = r(max)
display "TN_winter_max_usd = " %20.6f f300
* f301 = TN_summer_over_winter_pct; expected 8.151816292795777
scalar f301 = (f299/f300-1)*100
display "TN_summer_over_winter_pct = " %20.6f f301
* f302 = TX_peak_month; expected 2025-08
quietly summarize value if role == "TX_bill"
levelsof label if role == "TX_bill" & value == r(max), local(f302) clean
display "TX_peak_month = `f302'"
* f303 = TX_peak_usd; expected 232.2311824965748
quietly summarize value if role == "TX_bill"
scalar f303 = r(max)
display "TX_peak_usd = " %20.6f f303
* f304 = TX_low_month; expected 2025-04
quietly summarize value if role == "TX_bill"
levelsof label if role == "TX_bill" & value == r(min), local(f304) clean
display "TX_low_month = `f304'"
* f305 = TX_low_usd; expected 127.88400478108694
quietly summarize value if role == "TX_bill"
scalar f305 = r(min)
display "TX_low_usd = " %20.6f f305
* f306 = TX_summer_max_usd; expected 232.2311824965748
quietly summarize value if role == "TX_sum"
scalar f306 = r(max)
display "TX_summer_max_usd = " %20.6f f306
* f307 = TX_winter_max_usd; expected 173.5418891396333
quietly summarize value if role == "TX_win"
scalar f307 = r(max)
display "TX_winter_max_usd = " %20.6f f307
* f308 = TX_summer_over_winter_pct; expected 33.81851704387038
scalar f308 = (f306/f307-1)*100
display "TX_summer_over_winter_pct = " %20.6f f308
* f309 = UT_peak_month; expected 2025-07
quietly summarize value if role == "UT_bill"
levelsof label if role == "UT_bill" & value == r(max), local(f309) clean
display "UT_peak_month = `f309'"
* f310 = UT_peak_usd; expected 146.2927932631579
quietly summarize value if role == "UT_bill"
scalar f310 = r(max)
display "UT_peak_usd = " %20.6f f310
* f311 = UT_low_month; expected 2025-04
quietly summarize value if role == "UT_bill"
levelsof label if role == "UT_bill" & value == r(min), local(f311) clean
display "UT_low_month = `f311'"
* f312 = UT_low_usd; expected 72.43027531459141
quietly summarize value if role == "UT_bill"
scalar f312 = r(min)
display "UT_low_usd = " %20.6f f312
* f313 = UT_summer_max_usd; expected 146.2927932631579
quietly summarize value if role == "UT_sum"
scalar f313 = r(max)
display "UT_summer_max_usd = " %20.6f f313
* f314 = UT_winter_max_usd; expected 94.29043100743353
quietly summarize value if role == "UT_win"
scalar f314 = r(max)
display "UT_winter_max_usd = " %20.6f f314
* f315 = UT_summer_over_winter_pct; expected 55.15126158626287
scalar f315 = (f313/f314-1)*100
display "UT_summer_over_winter_pct = " %20.6f f315
* f316 = VA_peak_month; expected 2025-01
quietly summarize value if role == "VA_bill"
levelsof label if role == "VA_bill" & value == r(max), local(f316) clean
display "VA_peak_month = `f316'"
* f317 = VA_peak_usd; expected 227.05643843617196
quietly summarize value if role == "VA_bill"
scalar f317 = r(max)
display "VA_peak_usd = " %20.6f f317
* f318 = VA_low_month; expected 2025-04
quietly summarize value if role == "VA_bill"
levelsof label if role == "VA_bill" & value == r(min), local(f318) clean
display "VA_low_month = `f318'"
* f319 = VA_low_usd; expected 118.42694755451757
quietly summarize value if role == "VA_bill"
scalar f319 = r(min)
display "VA_low_usd = " %20.6f f319
* f320 = VA_summer_max_usd; expected 216.3812549910041
quietly summarize value if role == "VA_sum"
scalar f320 = r(max)
display "VA_summer_max_usd = " %20.6f f320
* f321 = VA_winter_max_usd; expected 227.05643843617196
quietly summarize value if role == "VA_win"
scalar f321 = r(max)
display "VA_winter_max_usd = " %20.6f f321
* f322 = VA_summer_over_winter_pct; expected -4.701555048908579
scalar f322 = (f320/f321-1)*100
display "VA_summer_over_winter_pct = " %20.6f f322
* f323 = VT_peak_month; expected 2025-12
quietly summarize value if role == "VT_bill"
levelsof label if role == "VT_bill" & value == r(max), local(f323) clean
display "VT_peak_month = `f323'"
* f324 = VT_peak_usd; expected 172.34538056067635
quietly summarize value if role == "VT_bill"
scalar f324 = r(max)
display "VT_peak_usd = " %20.6f f324
* f325 = VT_low_month; expected 2025-05
quietly summarize value if role == "VT_bill"
levelsof label if role == "VT_bill" & value == r(min), local(f325) clean
display "VT_low_month = `f325'"
* f326 = VT_low_usd; expected 110.68423497205102
quietly summarize value if role == "VT_bill"
scalar f326 = r(min)
display "VT_low_usd = " %20.6f f326
* f327 = VT_summer_max_usd; expected 145.72939472001983
quietly summarize value if role == "VT_sum"
scalar f327 = r(max)
display "VT_summer_max_usd = " %20.6f f327
* f328 = VT_winter_max_usd; expected 172.34538056067635
quietly summarize value if role == "VT_win"
scalar f328 = r(max)
display "VT_winter_max_usd = " %20.6f f328
* f329 = VT_summer_over_winter_pct; expected -15.443399616554288
scalar f329 = (f327/f328-1)*100
display "VT_summer_over_winter_pct = " %20.6f f329
* f330 = WA_peak_month; expected 2025-01
quietly summarize value if role == "WA_bill"
levelsof label if role == "WA_bill" & value == r(max), local(f330) clean
display "WA_peak_month = `f330'"
* f331 = WA_peak_usd; expected 158.71079215239288
quietly summarize value if role == "WA_bill"
scalar f331 = r(max)
display "WA_peak_usd = " %20.6f f331
* f332 = WA_low_month; expected 2025-06
quietly summarize value if role == "WA_bill"
levelsof label if role == "WA_bill" & value == r(min), local(f332) clean
display "WA_low_month = `f332'"
* f333 = WA_low_usd; expected 101.50174199469214
quietly summarize value if role == "WA_bill"
scalar f333 = r(min)
display "WA_low_usd = " %20.6f f333
* f334 = WA_summer_max_usd; expected 116.51407616583589
quietly summarize value if role == "WA_sum"
scalar f334 = r(max)
display "WA_summer_max_usd = " %20.6f f334
* f335 = WA_winter_max_usd; expected 158.71079215239288
quietly summarize value if role == "WA_win"
scalar f335 = r(max)
display "WA_winter_max_usd = " %20.6f f335
* f336 = WA_summer_over_winter_pct; expected -26.587174957856696
scalar f336 = (f334/f335-1)*100
display "WA_summer_over_winter_pct = " %20.6f f336
* f337 = WI_peak_month; expected 2025-07
quietly summarize value if role == "WI_bill"
levelsof label if role == "WI_bill" & value == r(max), local(f337) clean
display "WI_peak_month = `f337'"
* f338 = WI_peak_usd; expected 155.2064906974556
quietly summarize value if role == "WI_bill"
scalar f338 = r(max)
display "WI_peak_usd = " %20.6f f338
* f339 = WI_low_month; expected 2025-04
quietly summarize value if role == "WI_bill"
levelsof label if role == "WI_bill" & value == r(min), local(f339) clean
display "WI_low_month = `f339'"
* f340 = WI_low_usd; expected 99.22479701773001
quietly summarize value if role == "WI_bill"
scalar f340 = r(min)
display "WI_low_usd = " %20.6f f340
* f341 = WI_summer_max_usd; expected 155.2064906974556
quietly summarize value if role == "WI_sum"
scalar f341 = r(max)
display "WI_summer_max_usd = " %20.6f f341
* f342 = WI_winter_max_usd; expected 135.9402851749216
quietly summarize value if role == "WI_win"
scalar f342 = r(max)
display "WI_winter_max_usd = " %20.6f f342
* f343 = WI_summer_over_winter_pct; expected 14.172550467834565
scalar f343 = (f341/f342-1)*100
display "WI_summer_over_winter_pct = " %20.6f f343
* f344 = WV_peak_month; expected 2025-01
quietly summarize value if role == "WV_bill"
levelsof label if role == "WV_bill" & value == r(max), local(f344) clean
display "WV_peak_month = `f344'"
* f345 = WV_peak_usd; expected 251.73046486122826
quietly summarize value if role == "WV_bill"
scalar f345 = r(max)
display "WV_peak_usd = " %20.6f f345
* f346 = WV_low_month; expected 2025-05
quietly summarize value if role == "WV_bill"
levelsof label if role == "WV_bill" & value == r(min), local(f346) clean
display "WV_low_month = `f346'"
* f347 = WV_low_usd; expected 114.50395548170839
quietly summarize value if role == "WV_bill"
scalar f347 = r(min)
display "WV_low_usd = " %20.6f f347
* f348 = WV_summer_max_usd; expected 198.29425787179184
quietly summarize value if role == "WV_sum"
scalar f348 = r(max)
display "WV_summer_max_usd = " %20.6f f348
* f349 = WV_winter_max_usd; expected 251.73046486122826
quietly summarize value if role == "WV_win"
scalar f349 = r(max)
display "WV_winter_max_usd = " %20.6f f349
* f350 = WV_summer_over_winter_pct; expected -21.227548687400333
scalar f350 = (f348/f349-1)*100
display "WV_summer_over_winter_pct = " %20.6f f350
* f351 = WY_peak_month; expected 2025-01
quietly summarize value if role == "WY_bill"
levelsof label if role == "WY_bill" & value == r(max), local(f351) clean
display "WY_peak_month = `f351'"
* f352 = WY_peak_usd; expected 143.94138362380932
quietly summarize value if role == "WY_bill"
scalar f352 = r(max)
display "WY_peak_usd = " %20.6f f352
* f353 = WY_low_month; expected 2025-09
quietly summarize value if role == "WY_bill"
levelsof label if role == "WY_bill" & value == r(min), local(f353) clean
display "WY_low_month = `f353'"
* f354 = WY_low_usd; expected 93.38310629825884
quietly summarize value if role == "WY_bill"
scalar f354 = r(min)
display "WY_low_usd = " %20.6f f354
* f355 = WY_summer_max_usd; expected 118.34306214179524
quietly summarize value if role == "WY_sum"
scalar f355 = r(max)
display "WY_summer_max_usd = " %20.6f f355
* f356 = WY_winter_max_usd; expected 143.94138362380932
quietly summarize value if role == "WY_win"
scalar f356 = r(max)
display "WY_winter_max_usd = " %20.6f f356
* f357 = WY_summer_over_winter_pct; expected -17.783851202177726
scalar f357 = (f355/f356-1)*100
display "WY_summer_over_winter_pct = " %20.6f f357
* f358 = US_peak_month; expected 2025-07
quietly summarize value if role == "US_bill"
levelsof label if role == "US_bill" & value == r(max), local(f358) clean
display "US_peak_month = `f358'"
* f359 = US_peak_usd; expected 202.10108478953816
quietly summarize value if role == "US_bill"
scalar f359 = r(max)
display "US_peak_usd = " %20.6f f359
* f360 = US_low_month; expected 2025-04
quietly summarize value if role == "US_bill"
levelsof label if role == "US_bill" & value == r(min), local(f360) clean
display "US_low_month = `f360'"
* f361 = US_low_usd; expected 116.34701448246548
quietly summarize value if role == "US_bill"
scalar f361 = r(min)
display "US_low_usd = " %20.6f f361
* f362 = US_summer_max_usd; expected 202.10108478953816
quietly summarize value if role == "US_sum"
scalar f362 = r(max)
display "US_summer_max_usd = " %20.6f f362
* f363 = US_winter_max_usd; expected 168.4954537167633
quietly summarize value if role == "US_win"
scalar f363 = r(max)
display "US_winter_max_usd = " %20.6f f363
* f364 = US_summer_over_winter_pct; expected 19.944532823577
scalar f364 = (f362/f363-1)*100
display "US_summer_over_winter_pct = " %20.6f f364
