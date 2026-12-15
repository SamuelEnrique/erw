* Reprint the figures of question q110 of chain 920 from q110.csv (Stata; not run here).
* How many hours without power did the average customer have in a year, state by state?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q110.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_cm; expected 35325799498.2937
quietly summarize value if role == "us_cm"
scalar f1 = r(sum)
display "us_cm = " %20.6f f1
* f2 = us_cu; expected 131245265.1
quietly summarize value if role == "us_cu"
scalar f2 = r(sum)
display "us_cu = " %20.6f f2
* f3 = us_min; expected 269.1586585723899
scalar f3 = f1/f2
display "us_min = " %20.6f f3
* f4 = us_hours; expected 4.4859776428731655
scalar f4 = f3*0.016666666666666666
display "us_hours = " %20.6f f4
* f5 = us15_w_cm; expected 23800911313.1581
quietly summarize value if role == "us15_w_cm"
scalar f5 = r(sum)
display "us15_w_cm = " %20.6f f5
* f6 = us15_w_cu; expected 113892608.1
quietly summarize value if role == "us15_w_cu"
scalar f6 = r(sum)
display "us15_w_cu = " %20.6f f6
* f7 = us15_w_min; expected 208.97678708226985
scalar f7 = f5/f6
display "us15_w_min = " %20.6f f7
* f8 = us15_w_hours; expected 3.482946451371164
scalar f8 = f7*0.016666666666666666
display "us15_w_hours = " %20.6f f8
* f9 = OH15_w_cm; expected 880317863.375
quietly summarize value if role == "OH15_w_cm"
scalar f9 = r(sum)
display "OH15_w_cm = " %20.6f f9
* f10 = OH15_w_cu; expected 5255564.0
quietly summarize value if role == "OH15_w_cu"
scalar f10 = r(sum)
display "OH15_w_cu = " %20.6f f10
* f11 = OH15_w_min; expected 167.50207273187044
scalar f11 = f9/f10
display "OH15_w_min = " %20.6f f11
* f12 = OH15_w_hours; expected 2.791701212197841
scalar f12 = f11*0.016666666666666666
display "OH15_w_hours = " %20.6f f12
* f13 = us16_w_cm; expected 31267795908.2873
quietly summarize value if role == "us16_w_cm"
scalar f13 = r(sum)
display "us16_w_cm = " %20.6f f13
* f14 = us16_w_cu; expected 116479489.5
quietly summarize value if role == "us16_w_cu"
scalar f14 = r(sum)
display "us16_w_cu = " %20.6f f14
* f15 = us16_w_min; expected 268.4403584056513
scalar f15 = f13/f14
display "us16_w_min = " %20.6f f15
* f16 = us16_w_hours; expected 4.474005973427522
scalar f16 = f15*0.016666666666666666
display "us16_w_hours = " %20.6f f16
* f17 = OH16_w_cm; expected 903368053.0960001
quietly summarize value if role == "OH16_w_cm"
scalar f17 = r(sum)
display "OH16_w_cm = " %20.6f f17
* f18 = OH16_w_cu; expected 5330164.0
quietly summarize value if role == "OH16_w_cu"
scalar f18 = r(sum)
display "OH16_w_cu = " %20.6f f18
* f19 = OH16_w_min; expected 169.48222476756814
scalar f19 = f17/f18
display "OH16_w_min = " %20.6f f19
* f20 = OH16_w_hours; expected 2.8247037461261355
scalar f20 = f19*0.016666666666666666
display "OH16_w_hours = " %20.6f f20
* f21 = us17_w_cm; expected 59843488835.8101
quietly summarize value if role == "us17_w_cm"
scalar f21 = r(sum)
display "us17_w_cm = " %20.6f f21
* f22 = us17_w_cu; expected 118298066.3
quietly summarize value if role == "us17_w_cu"
scalar f22 = r(sum)
display "us17_w_cu = " %20.6f f22
* f23 = us17_w_min; expected 505.87038915791726
scalar f23 = f21/f22
display "us17_w_min = " %20.6f f23
* f24 = us17_w_hours; expected 8.431173152631954
scalar f24 = f23*0.016666666666666666
display "us17_w_hours = " %20.6f f24
* f25 = OH17_w_cm; expected 1334272614.599
quietly summarize value if role == "OH17_w_cm"
scalar f25 = r(sum)
display "OH17_w_cm = " %20.6f f25
* f26 = OH17_w_cu; expected 5406505.0
quietly summarize value if role == "OH17_w_cu"
scalar f26 = r(sum)
display "OH17_w_cu = " %20.6f f26
* f27 = OH17_w_min; expected 246.79023039819623
scalar f27 = f25/f26
display "OH17_w_min = " %20.6f f27
* f28 = OH17_w_hours; expected 4.113170506636604
scalar f28 = f27*0.016666666666666666
display "OH17_w_hours = " %20.6f f28
* f29 = us18_w_cm; expected 40909534184.1815
quietly summarize value if role == "us18_w_cm"
scalar f29 = r(sum)
display "us18_w_cm = " %20.6f f29
* f30 = us18_w_cu; expected 117151563.3
quietly summarize value if role == "us18_w_cu"
scalar f30 = r(sum)
display "us18_w_cu = " %20.6f f30
* f31 = us18_w_min; expected 349.2017778663437
scalar f31 = f29/f30
display "us18_w_min = " %20.6f f31
* f32 = us18_w_hours; expected 5.8200296311057285
scalar f32 = f31*0.016666666666666666
display "us18_w_hours = " %20.6f f32
* f33 = OH18_w_cm; expected 1305434452.611
quietly summarize value if role == "OH18_w_cm"
scalar f33 = r(sum)
display "OH18_w_cm = " %20.6f f33
* f34 = OH18_w_cu; expected 5431535.0
quietly summarize value if role == "OH18_w_cu"
scalar f34 = r(sum)
display "OH18_w_cu = " %20.6f f34
* f35 = OH18_w_min; expected 240.3435589775266
scalar f35 = f33/f34
display "OH18_w_min = " %20.6f f35
* f36 = OH18_w_hours; expected 4.005725982958777
scalar f36 = f35*0.016666666666666666
display "OH18_w_hours = " %20.6f f36
* f37 = us19_w_cm; expected 35490890649.7143
quietly summarize value if role == "us19_w_cm"
scalar f37 = r(sum)
display "us19_w_cm = " %20.6f f37
* f38 = us19_w_cu; expected 120088215.3
quietly summarize value if role == "us19_w_cu"
scalar f38 = r(sum)
display "us19_w_cu = " %20.6f f38
* f39 = us19_w_min; expected 295.54016238023235
scalar f39 = f37/f38
display "us19_w_min = " %20.6f f39
* f40 = us19_w_hours; expected 4.925669373003872
scalar f40 = f39*0.016666666666666666
display "us19_w_hours = " %20.6f f40
* f41 = OH19_w_cm; expected 1665560580.6759999
quietly summarize value if role == "OH19_w_cm"
scalar f41 = r(sum)
display "OH19_w_cm = " %20.6f f41
* f42 = OH19_w_cu; expected 5481565.0
quietly summarize value if role == "OH19_w_cu"
scalar f42 = r(sum)
display "OH19_w_cu = " %20.6f f42
* f43 = OH19_w_min; expected 303.84763852585894
scalar f43 = f41/f42
display "OH19_w_min = " %20.6f f43
* f44 = OH19_w_hours; expected 5.0641273087643155
scalar f44 = f43*0.016666666666666666
display "OH19_w_hours = " %20.6f f44
* f45 = us20_w_cm; expected 55221483044.0324
quietly summarize value if role == "us20_w_cm"
scalar f45 = r(sum)
display "us20_w_cm = " %20.6f f45
* f46 = us20_w_cu; expected 121075914.3
quietly summarize value if role == "us20_w_cu"
scalar f46 = r(sum)
display "us20_w_cu = " %20.6f f46
* f47 = us20_w_min; expected 456.0897463652885
scalar f47 = f45/f46
display "us20_w_min = " %20.6f f47
* f48 = us20_w_hours; expected 7.601495772754808
scalar f48 = f47*0.016666666666666666
display "us20_w_hours = " %20.6f f48
* f49 = OH20_w_cm; expected 1551879295.844
quietly summarize value if role == "OH20_w_cm"
scalar f49 = r(sum)
display "OH20_w_cm = " %20.6f f49
* f50 = OH20_w_cu; expected 5471711.8
quietly summarize value if role == "OH20_w_cu"
scalar f50 = r(sum)
display "OH20_w_cu = " %20.6f f50
* f51 = OH20_w_min; expected 283.6186101475593
scalar f51 = f49/f50
display "OH20_w_min = " %20.6f f51
* f52 = OH20_w_hours; expected 4.726976835792655
scalar f52 = f51*0.016666666666666666
display "OH20_w_hours = " %20.6f f52
* f53 = us21_w_cm; expected 58835422026.3427
quietly summarize value if role == "us21_w_cm"
scalar f53 = r(sum)
display "us21_w_cm = " %20.6f f53
* f54 = us21_w_cu; expected 123493051.8
quietly summarize value if role == "us21_w_cu"
scalar f54 = r(sum)
display "us21_w_cu = " %20.6f f54
* f55 = us21_w_min; expected 476.4269824801811
scalar f55 = f53/f54
display "us21_w_min = " %20.6f f55
* f56 = us21_w_hours; expected 7.940449708003018
scalar f56 = f55*0.016666666666666666
display "us21_w_hours = " %20.6f f56
* f57 = OH21_w_cm; expected 1341307048.235
quietly summarize value if role == "OH21_w_cm"
scalar f57 = r(sum)
display "OH21_w_cm = " %20.6f f57
* f58 = OH21_w_cu; expected 5476582.0
quietly summarize value if role == "OH21_w_cu"
scalar f58 = r(sum)
display "OH21_w_cu = " %20.6f f58
* f59 = OH21_w_min; expected 244.91682005948235
scalar f59 = f57/f58
display "OH21_w_min = " %20.6f f59
* f60 = OH21_w_hours; expected 4.081947000991373
scalar f60 = f59*0.016666666666666666
display "OH21_w_hours = " %20.6f f60
* f61 = us22_w_cm; expected 41641842257.2607
quietly summarize value if role == "us22_w_cm"
scalar f61 = r(sum)
display "us22_w_cm = " %20.6f f61
* f62 = us22_w_cu; expected 125039487.3
quietly summarize value if role == "us22_w_cu"
scalar f62 = r(sum)
display "us22_w_cu = " %20.6f f62
* f63 = us22_w_min; expected 333.02953456096503
scalar f63 = f61/f62
display "us22_w_min = " %20.6f f63
* f64 = us22_w_hours; expected 5.5504922426827505
scalar f64 = f63*0.016666666666666666
display "us22_w_hours = " %20.6f f64
* f65 = OH22_w_cm; expected 2279996195.074
quietly summarize value if role == "OH22_w_cm"
scalar f65 = r(sum)
display "OH22_w_cm = " %20.6f f65
* f66 = OH22_w_cu; expected 5512995.0
quietly summarize value if role == "OH22_w_cu"
scalar f66 = r(sum)
display "OH22_w_cu = " %20.6f f66
* f67 = OH22_w_min; expected 413.56761525704263
scalar f67 = f65/f66
display "OH22_w_min = " %20.6f f67
* f68 = OH22_w_hours; expected 6.892793587617377
scalar f68 = f67*0.016666666666666666
display "OH22_w_hours = " %20.6f f68
* f69 = us23_w_cm; expected 46482478114.202
quietly summarize value if role == "us23_w_cm"
scalar f69 = r(sum)
display "us23_w_cm = " %20.6f f69
* f70 = us23_w_cu; expected 126810313.3
quietly summarize value if role == "us23_w_cu"
scalar f70 = r(sum)
display "us23_w_cu = " %20.6f f70
* f71 = us23_w_min; expected 366.551244173939
scalar f71 = f69/f70
display "us23_w_min = " %20.6f f71
* f72 = us23_w_hours; expected 6.109187402898983
scalar f72 = f71*0.016666666666666666
display "us23_w_hours = " %20.6f f72
* f73 = OH23_w_cm; expected 2033702617.584
quietly summarize value if role == "OH23_w_cm"
scalar f73 = r(sum)
display "OH23_w_cm = " %20.6f f73
* f74 = OH23_w_cu; expected 5547554.0
quietly summarize value if role == "OH23_w_cu"
scalar f74 = r(sum)
display "OH23_w_cu = " %20.6f f74
* f75 = OH23_w_min; expected 366.5944698481529
scalar f75 = f73/f74
display "OH23_w_min = " %20.6f f75
* f76 = OH23_w_hours; expected 6.109907830802548
scalar f76 = f75*0.016666666666666666
display "OH23_w_hours = " %20.6f f76
* f77 = us24_w_cm; expected 86024303922.40869
quietly summarize value if role == "us24_w_cm"
scalar f77 = r(sum)
display "us24_w_cm = " %20.6f f77
* f78 = us24_w_cu; expected 129828354.3
quietly summarize value if role == "us24_w_cu"
scalar f78 = r(sum)
display "us24_w_cu = " %20.6f f78
* f79 = us24_w_min; expected 662.600280086957
scalar f79 = f77/f78
display "us24_w_min = " %20.6f f79
* f80 = us24_w_hours; expected 11.043338001449284
scalar f80 = f79*0.016666666666666666
display "us24_w_hours = " %20.6f f80
* f81 = OH24_w_cm; expected 2852928902.803
quietly summarize value if role == "OH24_w_cm"
scalar f81 = r(sum)
display "OH24_w_cm = " %20.6f f81
* f82 = OH24_w_cu; expected 5582977.0
quietly summarize value if role == "OH24_w_cu"
scalar f82 = r(sum)
display "OH24_w_cu = " %20.6f f82
* f83 = OH24_w_min; expected 511.0049535942921
scalar f83 = f81/f82
display "OH24_w_min = " %20.6f f83
* f84 = OH24_w_hours; expected 8.516749226571534
scalar f84 = f83*0.016666666666666666
display "OH24_w_hours = " %20.6f f84
* f85 = us25_w_cm; expected 35325799498.2937
quietly summarize value if role == "us25_w_cm"
scalar f85 = r(sum)
display "us25_w_cm = " %20.6f f85
* f86 = us25_w_cu; expected 131245265.1
quietly summarize value if role == "us25_w_cu"
scalar f86 = r(sum)
display "us25_w_cu = " %20.6f f86
* f87 = us25_w_min; expected 269.1586585723899
scalar f87 = f85/f86
display "us25_w_min = " %20.6f f87
* f88 = us25_w_hours; expected 4.4859776428731655
scalar f88 = f87*0.016666666666666666
display "us25_w_hours = " %20.6f f88
* f89 = OH25_w_cm; expected 1150872122.2089999
quietly summarize value if role == "OH25_w_cm"
scalar f89 = r(sum)
display "OH25_w_cm = " %20.6f f89
* f90 = OH25_w_cu; expected 5601440.0
quietly summarize value if role == "OH25_w_cu"
scalar f90 = r(sum)
display "OH25_w_cu = " %20.6f f90
* f91 = OH25_w_min; expected 205.4600463825373
scalar f91 = f89/f90
display "OH25_w_min = " %20.6f f91
* f92 = OH25_w_hours; expected 3.4243341063756216
scalar f92 = f91*0.016666666666666666
display "OH25_w_hours = " %20.6f f92
* f93 = AK_wo_cm; expected 69606297.75999999
quietly summarize value if role == "AK_wo_cm"
scalar f93 = r(sum)
display "AK_wo_cm = " %20.6f f93
* f94 = AK_wo_cu; expected 286815.0
quietly summarize value if role == "AK_wo_cu"
scalar f94 = r(sum)
display "AK_wo_cu = " %20.6f f94
* f95 = AK_wo_min; expected 242.68709014521554
scalar f95 = f93/f94
display "AK_wo_min = " %20.6f f95
* f96 = AK_wo_hours; expected 4.0447848357535925
scalar f96 = f95*0.016666666666666666
display "AK_wo_hours = " %20.6f f96
* f97 = AL_wo_cm; expected 56523680.7276
quietly summarize value if role == "AL_wo_cm"
scalar f97 = r(sum)
display "AL_wo_cm = " %20.6f f97
* f98 = AL_wo_cu; expected 444191.0
quietly summarize value if role == "AL_wo_cu"
scalar f98 = r(sum)
display "AL_wo_cu = " %20.6f f98
* f99 = AL_wo_min; expected 127.25084643227801
scalar f99 = f97/f98
display "AL_wo_min = " %20.6f f99
* f100 = AL_wo_hours; expected 2.120847440537967
scalar f100 = f99*0.016666666666666666
display "AL_wo_hours = " %20.6f f100
* f101 = AR_wo_cm; expected 302569765.66400003
quietly summarize value if role == "AR_wo_cm"
scalar f101 = r(sum)
display "AR_wo_cm = " %20.6f f101
* f102 = AR_wo_cu; expected 1429225.0
quietly summarize value if role == "AR_wo_cu"
scalar f102 = r(sum)
display "AR_wo_cu = " %20.6f f102
* f103 = AR_wo_min; expected 211.70198230789416
scalar f103 = f101/f102
display "AR_wo_min = " %20.6f f103
* f104 = AR_wo_hours; expected 3.528366371798236
scalar f104 = f103*0.016666666666666666
display "AR_wo_hours = " %20.6f f104
* f105 = AZ_wo_cm; expected 207591951.132
quietly summarize value if role == "AZ_wo_cm"
scalar f105 = r(sum)
display "AZ_wo_cm = " %20.6f f105
* f106 = AZ_wo_cu; expected 3384796.0
quietly summarize value if role == "AZ_wo_cu"
scalar f106 = r(sum)
display "AZ_wo_cu = " %20.6f f106
* f107 = AZ_wo_min; expected 61.330712731875124
scalar f107 = f105/f106
display "AZ_wo_min = " %20.6f f107
* f108 = AZ_wo_hours; expected 1.022178545531252
scalar f108 = f107*0.016666666666666666
display "AZ_wo_hours = " %20.6f f108
* f109 = CA_wo_cm; expected 2118354729.3140001
quietly summarize value if role == "CA_wo_cm"
scalar f109 = r(sum)
display "CA_wo_cm = " %20.6f f109
* f110 = CA_wo_cu; expected 15173734.0
quietly summarize value if role == "CA_wo_cu"
scalar f110 = r(sum)
display "CA_wo_cu = " %20.6f f110
* f111 = CA_wo_min; expected 139.6066867465846
scalar f111 = f109/f110
display "CA_wo_min = " %20.6f f111
* f112 = CA_wo_hours; expected 2.326778112443076
scalar f112 = f111*0.016666666666666666
display "CA_wo_hours = " %20.6f f112
* f113 = CO_wo_cm; expected 327714712.435
quietly summarize value if role == "CO_wo_cm"
scalar f113 = r(sum)
display "CO_wo_cm = " %20.6f f113
* f114 = CO_wo_cu; expected 2798517.0
quietly summarize value if role == "CO_wo_cu"
scalar f114 = r(sum)
display "CO_wo_cu = " %20.6f f114
* f115 = CO_wo_min; expected 117.10299148977833
scalar f115 = f113/f114
display "CO_wo_min = " %20.6f f115
* f116 = CO_wo_hours; expected 1.9517165248296389
scalar f116 = f115*0.016666666666666666
display "CO_wo_hours = " %20.6f f116
* f117 = CT_wo_cm; expected 133430849.22000001
quietly summarize value if role == "CT_wo_cm"
scalar f117 = r(sum)
display "CT_wo_cm = " %20.6f f117
* f118 = CT_wo_cu; expected 1732728.0
quietly summarize value if role == "CT_wo_cu"
scalar f118 = r(sum)
display "CT_wo_cu = " %20.6f f118
* f119 = CT_wo_min; expected 77.00622903306233
scalar f119 = f117/f118
display "CT_wo_min = " %20.6f f119
* f120 = CT_wo_hours; expected 1.2834371505510387
scalar f120 = f119*0.016666666666666666
display "CT_wo_hours = " %20.6f f120
* f121 = DC_wo_cm; expected 11810992.896
quietly summarize value if role == "DC_wo_cm"
scalar f121 = r(sum)
display "DC_wo_cm = " %20.6f f121
* f122 = DC_wo_cu; expected 347904.0
quietly summarize value if role == "DC_wo_cu"
scalar f122 = r(sum)
display "DC_wo_cu = " %20.6f f122
* f123 = DC_wo_min; expected 33.949
scalar f123 = f121/f122
display "DC_wo_min = " %20.6f f123
* f124 = DC_wo_hours; expected 0.5658166666666666
scalar f124 = f123*0.016666666666666666
display "DC_wo_hours = " %20.6f f124
* f125 = DE_wo_cm; expected 35417661.148
quietly summarize value if role == "DE_wo_cm"
scalar f125 = r(sum)
display "DE_wo_cm = " %20.6f f125
* f126 = DE_wo_cu; expected 474613.0
quietly summarize value if role == "DE_wo_cu"
scalar f126 = r(sum)
display "DE_wo_cu = " %20.6f f126
* f127 = DE_wo_min; expected 74.62429631721002
scalar f127 = f125/f126
display "DE_wo_min = " %20.6f f127
* f128 = DE_wo_hours; expected 1.2437382719535004
scalar f128 = f127*0.016666666666666666
display "DE_wo_hours = " %20.6f f128
* f129 = FL_wo_cm; expected 653697506.7720001
quietly summarize value if role == "FL_wo_cm"
scalar f129 = r(sum)
display "FL_wo_cm = " %20.6f f129
* f130 = FL_wo_cu; expected 10001968.4
quietly summarize value if role == "FL_wo_cu"
scalar f130 = r(sum)
display "FL_wo_cu = " %20.6f f130
* f131 = FL_wo_min; expected 65.35688582779366
scalar f131 = f129/f130
display "FL_wo_min = " %20.6f f131
* f132 = FL_wo_hours; expected 1.0892814304632277
scalar f132 = f131*0.016666666666666666
display "FL_wo_hours = " %20.6f f132
* f133 = GA_wo_cm; expected 707926559.8534001
quietly summarize value if role == "GA_wo_cm"
scalar f133 = r(sum)
display "GA_wo_cm = " %20.6f f133
* f134 = GA_wo_cu; expected 4866140.3
quietly summarize value if role == "GA_wo_cu"
scalar f134 = r(sum)
display "GA_wo_cu = " %20.6f f134
* f135 = GA_wo_min; expected 145.48009638221902
scalar f135 = f133/f134
display "GA_wo_min = " %20.6f f135
* f136 = GA_wo_hours; expected 2.4246682730369837
scalar f136 = f135*0.016666666666666666
display "GA_wo_hours = " %20.6f f136
* f137 = HI_wo_cm; expected 7165294.699999999
quietly summarize value if role == "HI_wo_cm"
scalar f137 = r(sum)
display "HI_wo_cm = " %20.6f f137
* f138 = HI_wo_cu; expected 35470.0
quietly summarize value if role == "HI_wo_cu"
scalar f138 = r(sum)
display "HI_wo_cu = " %20.6f f138
* f139 = HI_wo_min; expected 202.01
scalar f139 = f137/f138
display "HI_wo_min = " %20.6f f139
* f140 = HI_wo_hours; expected 3.366833333333333
scalar f140 = f139*0.016666666666666666
display "HI_wo_hours = " %20.6f f140
* f141 = IA_wo_cm; expected 73176754.001
quietly summarize value if role == "IA_wo_cm"
scalar f141 = r(sum)
display "IA_wo_cm = " %20.6f f141
* f142 = IA_wo_cu; expected 915285.0
quietly summarize value if role == "IA_wo_cu"
scalar f142 = r(sum)
display "IA_wo_cu = " %20.6f f142
* f143 = IA_wo_min; expected 79.94969217347602
scalar f143 = f141/f142
display "IA_wo_min = " %20.6f f143
* f144 = IA_wo_hours; expected 1.3324948695579337
scalar f144 = f143*0.016666666666666666
display "IA_wo_hours = " %20.6f f144
* f145 = ID_wo_cm; expected 139968475.165
quietly summarize value if role == "ID_wo_cm"
scalar f145 = r(sum)
display "ID_wo_cm = " %20.6f f145
* f146 = ID_wo_cu; expected 974392.0
quietly summarize value if role == "ID_wo_cu"
scalar f146 = r(sum)
display "ID_wo_cu = " %20.6f f146
* f147 = ID_wo_min; expected 143.64698721356496
scalar f147 = f145/f146
display "ID_wo_min = " %20.6f f147
* f148 = ID_wo_hours; expected 2.3941164535594157
scalar f148 = f147*0.016666666666666666
display "ID_wo_hours = " %20.6f f148
* f149 = IL_wo_cm; expected 356026495.388
quietly summarize value if role == "IL_wo_cm"
scalar f149 = r(sum)
display "IL_wo_cm = " %20.6f f149
* f150 = IL_wo_cu; expected 5729061.9
quietly summarize value if role == "IL_wo_cu"
scalar f150 = r(sum)
display "IL_wo_cu = " %20.6f f150
* f151 = IL_wo_min; expected 62.14394286575958
scalar f151 = f149/f150
display "IL_wo_min = " %20.6f f151
* f152 = IL_wo_hours; expected 1.0357323810959929
scalar f152 = f151*0.016666666666666666
display "IL_wo_hours = " %20.6f f152
* f153 = IN_wo_cm; expected 375511971.115
quietly summarize value if role == "IN_wo_cm"
scalar f153 = r(sum)
display "IN_wo_cm = " %20.6f f153
* f154 = IN_wo_cu; expected 3108154.0
quietly summarize value if role == "IN_wo_cu"
scalar f154 = r(sum)
display "IN_wo_cu = " %20.6f f154
* f155 = IN_wo_min; expected 120.81511119301038
scalar f155 = f153/f154
display "IN_wo_min = " %20.6f f155
* f156 = IN_wo_hours; expected 2.013585186550173
scalar f156 = f155*0.016666666666666666
display "IN_wo_hours = " %20.6f f156
* f157 = KS_wo_cm; expected 123003169.502
quietly summarize value if role == "KS_wo_cm"
scalar f157 = r(sum)
display "KS_wo_cm = " %20.6f f157
* f158 = KS_wo_cu; expected 1276721.0
quietly summarize value if role == "KS_wo_cu"
scalar f158 = r(sum)
display "KS_wo_cu = " %20.6f f158
* f159 = KS_wo_min; expected 96.3430299196144
scalar f159 = f157/f158
display "KS_wo_min = " %20.6f f159
* f160 = KS_wo_hours; expected 1.6057171653269064
scalar f160 = f159*0.016666666666666666
display "KS_wo_hours = " %20.6f f160
* f161 = KY_wo_cm; expected 387824163.34
quietly summarize value if role == "KY_wo_cm"
scalar f161 = r(sum)
display "KY_wo_cm = " %20.6f f161
* f162 = KY_wo_cu; expected 2266515.0
quietly summarize value if role == "KY_wo_cu"
scalar f162 = r(sum)
display "KY_wo_cu = " %20.6f f162
* f163 = KY_wo_min; expected 171.11034488631225
scalar f163 = f161/f162
display "KY_wo_min = " %20.6f f163
* f164 = KY_wo_hours; expected 2.8518390814385373
scalar f164 = f163*0.016666666666666666
display "KY_wo_hours = " %20.6f f164
* f165 = LA_wo_cm; expected 412268651.804
quietly summarize value if role == "LA_wo_cm"
scalar f165 = r(sum)
display "LA_wo_cm = " %20.6f f165
* f166 = LA_wo_cu; expected 1795076.0
quietly summarize value if role == "LA_wo_cu"
scalar f166 = r(sum)
display "LA_wo_cu = " %20.6f f166
* f167 = LA_wo_min; expected 229.66640510151103
scalar f167 = f165/f166
display "LA_wo_min = " %20.6f f167
* f168 = LA_wo_hours; expected 3.8277734183585173
scalar f168 = f167*0.016666666666666666
display "LA_wo_hours = " %20.6f f168
* f169 = MA_wo_cm; expected 230269825.24499997
quietly summarize value if role == "MA_wo_cm"
scalar f169 = r(sum)
display "MA_wo_cm = " %20.6f f169
* f170 = MA_wo_cu; expected 3050099.0
quietly summarize value if role == "MA_wo_cu"
scalar f170 = r(sum)
display "MA_wo_cu = " %20.6f f170
* f171 = MA_wo_min; expected 75.49585283789148
scalar f171 = f169/f170
display "MA_wo_min = " %20.6f f171
* f172 = MA_wo_hours; expected 1.2582642139648579
scalar f172 = f171*0.016666666666666666
display "MA_wo_hours = " %20.6f f172
* f173 = MD_wo_cm; expected 213189829.874
quietly summarize value if role == "MD_wo_cm"
scalar f173 = r(sum)
display "MD_wo_cm = " %20.6f f173
* f174 = MD_wo_cu; expected 2702635.0
quietly summarize value if role == "MD_wo_cu"
scalar f174 = r(sum)
display "MD_wo_cu = " %20.6f f174
* f175 = MD_wo_min; expected 78.88221305281698
scalar f175 = f173/f174
display "MD_wo_min = " %20.6f f175
* f176 = MD_wo_hours; expected 1.314703550880283
scalar f176 = f175*0.016666666666666666
display "MD_wo_hours = " %20.6f f176
* f177 = ME_wo_cm; expected 165712368.075
quietly summarize value if role == "ME_wo_cm"
scalar f177 = r(sum)
display "ME_wo_cm = " %20.6f f177
* f178 = ME_wo_cu; expected 864575.0
quietly summarize value if role == "ME_wo_cu"
scalar f178 = r(sum)
display "ME_wo_cu = " %20.6f f178
* f179 = ME_wo_min; expected 191.66916470520195
scalar f179 = f177/f178
display "ME_wo_min = " %20.6f f179
* f180 = ME_wo_hours; expected 3.1944860784200326
scalar f180 = f179*0.016666666666666666
display "ME_wo_hours = " %20.6f f180
* f181 = MI_wo_cm; expected 777057518.726
quietly summarize value if role == "MI_wo_cm"
scalar f181 = r(sum)
display "MI_wo_cm = " %20.6f f181
* f182 = MI_wo_cu; expected 4826558.0
quietly summarize value if role == "MI_wo_cu"
scalar f182 = r(sum)
display "MI_wo_cu = " %20.6f f182
* f183 = MI_wo_min; expected 160.99620448485234
scalar f183 = f181/f182
display "MI_wo_min = " %20.6f f183
* f184 = MI_wo_hours; expected 2.683270074747539
scalar f184 = f183*0.016666666666666666
display "MI_wo_hours = " %20.6f f184
* f185 = MN_wo_cm; expected 234295438.5653
quietly summarize value if role == "MN_wo_cm"
scalar f185 = r(sum)
display "MN_wo_cm = " %20.6f f185
* f186 = MN_wo_cu; expected 2514260.3
quietly summarize value if role == "MN_wo_cu"
scalar f186 = r(sum)
display "MN_wo_cu = " %20.6f f186
* f187 = MN_wo_min; expected 93.18662771921427
scalar f187 = f185/f186
display "MN_wo_min = " %20.6f f187
* f188 = MN_wo_hours; expected 1.5531104619869045
scalar f188 = f187*0.016666666666666666
display "MN_wo_hours = " %20.6f f188
* f189 = MO_wo_cm; expected 322366360.8508
quietly summarize value if role == "MO_wo_cm"
scalar f189 = r(sum)
display "MO_wo_cm = " %20.6f f189
* f190 = MO_wo_cu; expected 2780992.6
quietly summarize value if role == "MO_wo_cu"
scalar f190 = r(sum)
display "MO_wo_cu = " %20.6f f190
* f191 = MO_wo_min; expected 115.91773413952988
scalar f191 = f189/f190
display "MO_wo_min = " %20.6f f191
* f192 = MO_wo_hours; expected 1.9319622356588313
scalar f192 = f191*0.016666666666666666
display "MO_wo_hours = " %20.6f f192
* f193 = MS_wo_cm; expected 343131575.3312
quietly summarize value if role == "MS_wo_cm"
scalar f193 = r(sum)
display "MS_wo_cm = " %20.6f f193
* f194 = MS_wo_cu; expected 1076830.2
quietly summarize value if role == "MS_wo_cu"
scalar f194 = r(sum)
display "MS_wo_cu = " %20.6f f194
* f195 = MS_wo_min; expected 318.6496583502209
scalar f195 = f193/f194
display "MS_wo_min = " %20.6f f195
* f196 = MS_wo_hours; expected 5.3108276391703475
scalar f196 = f195*0.016666666666666666
display "MS_wo_hours = " %20.6f f196
* f197 = MT_wo_cm; expected 69138036.712
quietly summarize value if role == "MT_wo_cm"
scalar f197 = r(sum)
display "MT_wo_cm = " %20.6f f197
* f198 = MT_wo_cu; expected 510555.0
quietly summarize value if role == "MT_wo_cu"
scalar f198 = r(sum)
display "MT_wo_cu = " %20.6f f198
* f199 = MT_wo_min; expected 135.41741185964293
scalar f199 = f197/f198
display "MT_wo_min = " %20.6f f199
* f200 = MT_wo_hours; expected 2.256956864327382
scalar f200 = f199*0.016666666666666666
display "MT_wo_hours = " %20.6f f200
* f201 = NC_wo_cm; expected 760445101.394
quietly summarize value if role == "NC_wo_cm"
scalar f201 = r(sum)
display "NC_wo_cm = " %20.6f f201
* f202 = NC_wo_cu; expected 5352738.7
quietly summarize value if role == "NC_wo_cu"
scalar f202 = r(sum)
display "NC_wo_cu = " %20.6f f202
* f203 = NC_wo_min; expected 142.06654649404052
scalar f203 = f201/f202
display "NC_wo_min = " %20.6f f203
* f204 = NC_wo_hours; expected 2.367775774900675
scalar f204 = f203*0.016666666666666666
display "NC_wo_hours = " %20.6f f204
* f205 = ND_wo_cm; expected 30965460.07
quietly summarize value if role == "ND_wo_cm"
scalar f205 = r(sum)
display "ND_wo_cm = " %20.6f f205
* f206 = ND_wo_cu; expected 412043.0
quietly summarize value if role == "ND_wo_cu"
scalar f206 = r(sum)
display "ND_wo_cu = " %20.6f f206
* f207 = ND_wo_min; expected 75.151040231238
scalar f207 = f205/f206
display "ND_wo_min = " %20.6f f207
* f208 = ND_wo_hours; expected 1.2525173371873
scalar f208 = f207*0.016666666666666666
display "ND_wo_hours = " %20.6f f208
* f209 = NE_wo_cm; expected 65278521.34199999
quietly summarize value if role == "NE_wo_cm"
scalar f209 = r(sum)
display "NE_wo_cm = " %20.6f f209
* f210 = NE_wo_cu; expected 757833.0
quietly summarize value if role == "NE_wo_cu"
scalar f210 = r(sum)
display "NE_wo_cu = " %20.6f f210
* f211 = NE_wo_min; expected 86.1383990166699
scalar f211 = f209/f210
display "NE_wo_min = " %20.6f f211
* f212 = NE_wo_hours; expected 1.4356399836111648
scalar f212 = f211*0.016666666666666666
display "NE_wo_hours = " %20.6f f212
* f213 = NH_wo_cm; expected 58844046.88
quietly summarize value if role == "NH_wo_cm"
scalar f213 = r(sum)
display "NH_wo_cm = " %20.6f f213
* f214 = NH_wo_cu; expected 683695.0
quietly summarize value if role == "NH_wo_cu"
scalar f214 = r(sum)
display "NH_wo_cu = " %20.6f f214
* f215 = NH_wo_min; expected 86.06768643912856
scalar f215 = f213/f214
display "NH_wo_min = " %20.6f f215
* f216 = NH_wo_hours; expected 1.4344614406521428
scalar f216 = f215*0.016666666666666666
display "NH_wo_hours = " %20.6f f216
* f217 = NJ_wo_cm; expected 411214483.21999997
quietly summarize value if role == "NJ_wo_cm"
scalar f217 = r(sum)
display "NJ_wo_cm = " %20.6f f217
* f218 = NJ_wo_cu; expected 4301741.0
quietly summarize value if role == "NJ_wo_cu"
scalar f218 = r(sum)
display "NJ_wo_cu = " %20.6f f218
* f219 = NJ_wo_min; expected 95.59257129148406
scalar f219 = f217/f218
display "NJ_wo_min = " %20.6f f219
* f220 = NJ_wo_hours; expected 1.5932095215247344
scalar f220 = f219*0.016666666666666666
display "NJ_wo_hours = " %20.6f f220
* f221 = NM_wo_cm; expected 130909978.999
quietly summarize value if role == "NM_wo_cm"
scalar f221 = r(sum)
display "NM_wo_cm = " %20.6f f221
* f222 = NM_wo_cu; expected 915444.0
quietly summarize value if role == "NM_wo_cu"
scalar f222 = r(sum)
display "NM_wo_cu = " %20.6f f222
* f223 = NM_wo_min; expected 143.00162434731124
scalar f223 = f221/f222
display "NM_wo_min = " %20.6f f223
* f224 = NM_wo_hours; expected 2.3833604057885207
scalar f224 = f223*0.016666666666666666
display "NM_wo_hours = " %20.6f f224
* f225 = NV_wo_cm; expected 157679537.94
quietly summarize value if role == "NV_wo_cm"
scalar f225 = r(sum)
display "NV_wo_cm = " %20.6f f225
* f226 = NV_wo_cu; expected 1565800.0
quietly summarize value if role == "NV_wo_cu"
scalar f226 = r(sum)
display "NV_wo_cu = " %20.6f f226
* f227 = NV_wo_min; expected 100.70222119044578
scalar f227 = f225/f226
display "NV_wo_min = " %20.6f f227
* f228 = NV_wo_hours; expected 1.6783703531740963
scalar f228 = f227*0.016666666666666666
display "NV_wo_hours = " %20.6f f228
* f229 = NY_wo_cm; expected 296333836.874
quietly summarize value if role == "NY_wo_cm"
scalar f229 = r(sum)
display "NY_wo_cm = " %20.6f f229
* f230 = NY_wo_cu; expected 2045998.0
quietly summarize value if role == "NY_wo_cu"
scalar f230 = r(sum)
display "NY_wo_cu = " %20.6f f230
* f231 = NY_wo_min; expected 144.8358389763822
scalar f231 = f229/f230
display "NY_wo_min = " %20.6f f231
* f232 = NY_wo_hours; expected 2.41393064960637
scalar f232 = f231*0.016666666666666666
display "NY_wo_hours = " %20.6f f232
* f233 = OH_wo_cm; expected 728827467.9829999
quietly summarize value if role == "OH_wo_cm"
scalar f233 = r(sum)
display "OH_wo_cm = " %20.6f f233
* f234 = OH_wo_cu; expected 5601440.0
quietly summarize value if role == "OH_wo_cu"
scalar f234 = r(sum)
display "OH_wo_cu = " %20.6f f234
* f235 = OH_wo_min; expected 130.11430417589048
scalar f235 = f233/f234
display "OH_wo_min = " %20.6f f235
* f236 = OH_wo_hours; expected 2.168571736264841
scalar f236 = f235*0.016666666666666666
display "OH_wo_hours = " %20.6f f236
* f237 = OK_wo_cm; expected 130072478.371
quietly summarize value if role == "OK_wo_cm"
scalar f237 = r(sum)
display "OK_wo_cm = " %20.6f f237
* f238 = OK_wo_cu; expected 1022350.0
quietly summarize value if role == "OK_wo_cu"
scalar f238 = r(sum)
display "OK_wo_cu = " %20.6f f238
* f239 = OK_wo_min; expected 127.22891218369443
scalar f239 = f237/f238
display "OK_wo_min = " %20.6f f239
* f240 = OK_wo_hours; expected 2.1204818697282404
scalar f240 = f239*0.016666666666666666
display "OK_wo_hours = " %20.6f f240
* f241 = OR_wo_cm; expected 185342223.991
quietly summarize value if role == "OR_wo_cm"
scalar f241 = r(sum)
display "OR_wo_cm = " %20.6f f241
* f242 = OR_wo_cu; expected 1850471.0
quietly summarize value if role == "OR_wo_cu"
scalar f242 = r(sum)
display "OR_wo_cu = " %20.6f f242
* f243 = OR_wo_min; expected 100.15948587737932
scalar f243 = f241/f242
display "OR_wo_min = " %20.6f f243
* f244 = OR_wo_hours; expected 1.6693247646229887
scalar f244 = f243*0.016666666666666666
display "OR_wo_hours = " %20.6f f244
* f245 = PA_wo_cm; expected 727367609.98
quietly summarize value if role == "PA_wo_cm"
scalar f245 = r(sum)
display "PA_wo_cm = " %20.6f f245
* f246 = PA_wo_cu; expected 5335766.0
quietly summarize value if role == "PA_wo_cu"
scalar f246 = r(sum)
display "PA_wo_cu = " %20.6f f246
* f247 = PA_wo_min; expected 136.3192482541401
scalar f247 = f245/f246
display "PA_wo_min = " %20.6f f247
* f248 = PA_wo_hours; expected 2.2719874709023347
scalar f248 = f247*0.016666666666666666
display "PA_wo_hours = " %20.6f f248
* f249 = RI_wo_cm; expected 30909939.060000002
quietly summarize value if role == "RI_wo_cm"
scalar f249 = r(sum)
display "RI_wo_cm = " %20.6f f249
* f250 = RI_wo_cu; expected 514651.0
quietly summarize value if role == "RI_wo_cu"
scalar f250 = r(sum)
display "RI_wo_cu = " %20.6f f250
* f251 = RI_wo_min; expected 60.06
scalar f251 = f249/f250
display "RI_wo_min = " %20.6f f251
* f252 = RI_wo_hours; expected 1.0010000000000001
scalar f252 = f251*0.016666666666666666
display "RI_wo_hours = " %20.6f f252
* f253 = SC_wo_cm; expected 300263163.797
quietly summarize value if role == "SC_wo_cm"
scalar f253 = r(sum)
display "SC_wo_cm = " %20.6f f253
* f254 = SC_wo_cu; expected 2905071.0
quietly summarize value if role == "SC_wo_cu"
scalar f254 = r(sum)
display "SC_wo_cu = " %20.6f f254
* f255 = SC_wo_min; expected 103.35828755889271
scalar f255 = f253/f254
display "SC_wo_min = " %20.6f f255
* f256 = SC_wo_hours; expected 1.722638125981545
scalar f256 = f255*0.016666666666666666
display "SC_wo_hours = " %20.6f f256
* f257 = SD_wo_cm; expected 24364024.46
quietly summarize value if role == "SD_wo_cm"
scalar f257 = r(sum)
display "SD_wo_cm = " %20.6f f257
* f258 = SD_wo_cu; expected 381659.0
quietly summarize value if role == "SD_wo_cu"
scalar f258 = r(sum)
display "SD_wo_cu = " %20.6f f258
* f259 = SD_wo_min; expected 63.83715426598089
scalar f259 = f257/f258
display "SD_wo_min = " %20.6f f259
* f260 = SD_wo_hours; expected 1.0639525710996816
scalar f260 = f259*0.016666666666666666
display "SD_wo_hours = " %20.6f f260
* f261 = TN_wo_cm; expected 380080276.28
quietly summarize value if role == "TN_wo_cm"
scalar f261 = r(sum)
display "TN_wo_cm = " %20.6f f261
* f262 = TN_wo_cu; expected 2588109.0
quietly summarize value if role == "TN_wo_cu"
scalar f262 = r(sum)
display "TN_wo_cu = " %20.6f f262
* f263 = TN_wo_min; expected 146.85636357664995
scalar f263 = f261/f262
display "TN_wo_min = " %20.6f f263
* f264 = TN_wo_hours; expected 2.4476060596108327
scalar f264 = f263*0.016666666666666666
display "TN_wo_hours = " %20.6f f264
* f265 = TX_wo_cm; expected 1450469042.5379
quietly summarize value if role == "TX_wo_cm"
scalar f265 = r(sum)
display "TX_wo_cm = " %20.6f f265
* f266 = TX_wo_cu; expected 9670374.7
quietly summarize value if role == "TX_wo_cu"
scalar f266 = r(sum)
display "TX_wo_cu = " %20.6f f266
* f267 = TX_wo_min; expected 149.9909866510033
scalar f267 = f265/f266
display "TX_wo_min = " %20.6f f267
* f268 = TX_wo_hours; expected 2.499849777516722
scalar f268 = f267*0.016666666666666666
display "TX_wo_hours = " %20.6f f268
* f269 = UT_wo_cm; expected 122451630.57499999
quietly summarize value if role == "UT_wo_cm"
scalar f269 = r(sum)
display "UT_wo_cm = " %20.6f f269
* f270 = UT_wo_cu; expected 1250242.0
quietly summarize value if role == "UT_wo_cu"
scalar f270 = r(sum)
display "UT_wo_cu = " %20.6f f270
* f271 = UT_wo_min; expected 97.94234282242957
scalar f271 = f269/f270
display "UT_wo_min = " %20.6f f271
* f272 = UT_wo_hours; expected 1.6323723803738261
scalar f272 = f271*0.016666666666666666
display "UT_wo_hours = " %20.6f f272
* f273 = VA_wo_cm; expected 316217897.816
quietly summarize value if role == "VA_wo_cm"
scalar f273 = r(sum)
display "VA_wo_cm = " %20.6f f273
* f274 = VA_wo_cu; expected 1267008.0
quietly summarize value if role == "VA_wo_cu"
scalar f274 = r(sum)
display "VA_wo_cu = " %20.6f f274
* f275 = VA_wo_min; expected 249.5784539766126
scalar f275 = f273/f274
display "VA_wo_min = " %20.6f f275
* f276 = VA_wo_hours; expected 4.15964089961021
scalar f276 = f275*0.016666666666666666
display "VA_wo_hours = " %20.6f f276
* f277 = VT_wo_cm; expected 6167371.2
quietly summarize value if role == "VT_wo_cm"
scalar f277 = r(sum)
display "VT_wo_cm = " %20.6f f277
* f278 = VT_wo_cu; expected 40952.0
quietly summarize value if role == "VT_wo_cu"
scalar f278 = r(sum)
display "VT_wo_cu = " %20.6f f278
* f279 = VT_wo_min; expected 150.6
scalar f279 = f277/f278
display "VT_wo_min = " %20.6f f279
* f280 = VT_wo_hours; expected 2.51
scalar f280 = f279*0.016666666666666666
display "VT_wo_hours = " %20.6f f280
* f281 = WA_wo_cm; expected 493353679.809
quietly summarize value if role == "WA_wo_cm"
scalar f281 = r(sum)
display "WA_wo_cm = " %20.6f f281
* f282 = WA_wo_cu; expected 3417659.0
quietly summarize value if role == "WA_wo_cu"
scalar f282 = r(sum)
display "WA_wo_cu = " %20.6f f282
* f283 = WA_wo_min; expected 144.35427285431345
scalar f283 = f281/f282
display "WA_wo_min = " %20.6f f283
* f284 = WA_wo_hours; expected 2.405904547571891
scalar f284 = f283*0.016666666666666666
display "WA_wo_hours = " %20.6f f284
* f285 = WI_wo_cm; expected 211074866.306
quietly summarize value if role == "WI_wo_cm"
scalar f285 = r(sum)
display "WI_wo_cm = " %20.6f f285
* f286 = WI_wo_cu; expected 2414692.0
quietly summarize value if role == "WI_wo_cu"
scalar f286 = r(sum)
display "WI_wo_cu = " %20.6f f286
* f287 = WI_wo_min; expected 87.41274924752308
scalar f287 = f285/f286
display "WI_wo_min = " %20.6f f287
* f288 = WI_wo_hours; expected 1.4568791541253847
scalar f288 = f287*0.016666666666666666
display "WI_wo_hours = " %20.6f f288
* f289 = WV_wo_cm; expected 500709636.90999997
quietly summarize value if role == "WV_wo_cm"
scalar f289 = r(sum)
display "WV_wo_cm = " %20.6f f289
* f290 = WV_wo_cu; expected 1005288.0
quietly summarize value if role == "WV_wo_cu"
scalar f290 = r(sum)
display "WV_wo_cu = " %20.6f f290
* f291 = WV_wo_min; expected 498.07581201605905
scalar f291 = f289/f290
display "WV_wo_min = " %20.6f f291
* f292 = WV_wo_hours; expected 8.301263533600984
scalar f292 = f291*0.016666666666666666
display "WV_wo_hours = " %20.6f f292
* f293 = WY_wo_cm; expected 29149756.542
quietly summarize value if role == "WY_wo_cm"
scalar f293 = r(sum)
display "WY_wo_cm = " %20.6f f293
* f294 = WY_wo_cu; expected 261849.0
quietly summarize value if role == "WY_wo_cu"
scalar f294 = r(sum)
display "WY_wo_cu = " %20.6f f294
* f295 = WY_wo_min; expected 111.32277206328838
scalar f295 = f293/f294
display "WY_wo_min = " %20.6f f295
* f296 = WY_wo_hours; expected 1.8553795343881396
scalar f296 = f295*0.016666666666666666
display "WY_wo_hours = " %20.6f f296
* f297 = us15_wo_cm; expected 13207348488.3315
quietly summarize value if role == "us15_wo_cm"
scalar f297 = r(sum)
display "us15_wo_cm = " %20.6f f297
* f298 = us15_wo_cu; expected 112836381.1
quietly summarize value if role == "us15_wo_cu"
scalar f298 = r(sum)
display "us15_wo_cu = " %20.6f f298
* f299 = us15_wo_min; expected 117.04867135562095
scalar f299 = f297/f298
display "us15_wo_min = " %20.6f f299
* f300 = us15_wo_hours; expected 1.9508111892603492
scalar f300 = f299*0.016666666666666666
display "us15_wo_hours = " %20.6f f300
* f301 = OH15_wo_cm; expected 713536756.646
quietly summarize value if role == "OH15_wo_cm"
scalar f301 = r(sum)
display "OH15_wo_cm = " %20.6f f301
* f302 = OH15_wo_cu; expected 5117365.0
quietly summarize value if role == "OH15_wo_cu"
scalar f302 = r(sum)
display "OH15_wo_cu = " %20.6f f302
* f303 = OH15_wo_min; expected 139.43440748236642
scalar f303 = f301/f302
display "OH15_wo_min = " %20.6f f303
* f304 = OH15_wo_hours; expected 2.3239067913727736
scalar f304 = f303*0.016666666666666666
display "OH15_wo_hours = " %20.6f f304
* f305 = us16_wo_cm; expected 13831903412.7868
quietly summarize value if role == "us16_wo_cm"
scalar f305 = r(sum)
display "us16_wo_cm = " %20.6f f305
* f306 = us16_wo_cu; expected 115494037.5
quietly summarize value if role == "us16_wo_cu"
scalar f306 = r(sum)
display "us16_wo_cu = " %20.6f f306
* f307 = us16_wo_min; expected 119.76292207107922
scalar f307 = f305/f306
display "us16_wo_min = " %20.6f f307
* f308 = us16_wo_hours; expected 1.9960487011846535
scalar f308 = f307*0.016666666666666666
display "us16_wo_hours = " %20.6f f308
* f309 = OH16_wo_cm; expected 660018480.693
quietly summarize value if role == "OH16_wo_cm"
scalar f309 = r(sum)
display "OH16_wo_cm = " %20.6f f309
* f310 = OH16_wo_cu; expected 5192884.0
quietly summarize value if role == "OH16_wo_cu"
scalar f310 = r(sum)
display "OH16_wo_cu = " %20.6f f310
* f311 = OH16_wo_min; expected 127.10056313466659
scalar f311 = f309/f310
display "OH16_wo_min = " %20.6f f311
* f312 = OH16_wo_hours; expected 2.11834271891111
scalar f312 = f311*0.016666666666666666
display "OH16_wo_hours = " %20.6f f312
* f313 = us17_wo_cm; expected 13706229755.1858
quietly summarize value if role == "us17_wo_cm"
scalar f313 = r(sum)
display "us17_wo_cm = " %20.6f f313
* f314 = us17_wo_cu; expected 117190102.3
quietly summarize value if role == "us17_wo_cu"
scalar f314 = r(sum)
display "us17_wo_cu = " %20.6f f314
* f315 = us17_wo_min; expected 116.95723005769405
scalar f315 = f313/f314
display "us17_wo_min = " %20.6f f315
* f316 = us17_wo_hours; expected 1.9492871676282342
scalar f316 = f315*0.016666666666666666
display "us17_wo_hours = " %20.6f f316
* f317 = OH17_wo_cm; expected 746992496.118
quietly summarize value if role == "OH17_wo_cm"
scalar f317 = r(sum)
display "OH17_wo_cm = " %20.6f f317
* f318 = OH17_wo_cu; expected 5269483.0
quietly summarize value if role == "OH17_wo_cu"
scalar f318 = r(sum)
display "OH17_wo_cu = " %20.6f f318
* f319 = OH17_wo_min; expected 141.7582134941891
scalar f319 = f317/f318
display "OH17_wo_min = " %20.6f f319
* f320 = OH17_wo_hours; expected 2.3626368915698186
scalar f320 = f319*0.016666666666666666
display "OH17_wo_hours = " %20.6f f320
* f321 = us18_wo_cm; expected 14112244118.6699
quietly summarize value if role == "us18_wo_cm"
scalar f321 = r(sum)
display "us18_wo_cm = " %20.6f f321
* f322 = us18_wo_cu; expected 116272879.3
quietly summarize value if role == "us18_wo_cu"
scalar f322 = r(sum)
display "us18_wo_cu = " %20.6f f322
* f323 = us18_wo_min; expected 121.37176101280139
scalar f323 = f321/f322
display "us18_wo_min = " %20.6f f323
* f324 = us18_wo_hours; expected 2.02286268354669
scalar f324 = f323*0.016666666666666666
display "us18_wo_hours = " %20.6f f324
* f325 = OH18_wo_cm; expected 809705040.831
quietly summarize value if role == "OH18_wo_cm"
scalar f325 = r(sum)
display "OH18_wo_cm = " %20.6f f325
* f326 = OH18_wo_cu; expected 5394088.0
quietly summarize value if role == "OH18_wo_cu"
scalar f326 = r(sum)
display "OH18_wo_cu = " %20.6f f326
* f327 = OH18_wo_min; expected 150.10972027727394
scalar f327 = f325/f326
display "OH18_wo_min = " %20.6f f327
* f328 = OH18_wo_hours; expected 2.5018286712878988
scalar f328 = f327*0.016666666666666666
display "OH18_wo_hours = " %20.6f f328
* f329 = us19_wo_cm; expected 14538754567.608
quietly summarize value if role == "us19_wo_cm"
scalar f329 = r(sum)
display "us19_wo_cm = " %20.6f f329
* f330 = us19_wo_cu; expected 118929247.3
quietly summarize value if role == "us19_wo_cu"
scalar f330 = r(sum)
display "us19_wo_cu = " %20.6f f330
* f331 = us19_wo_min; expected 122.24709142347359
scalar f331 = f329/f330
display "us19_wo_min = " %20.6f f331
* f332 = us19_wo_hours; expected 2.0374515237245596
scalar f332 = f331*0.016666666666666666
display "us19_wo_hours = " %20.6f f332
* f333 = OH19_wo_cm; expected 791620166.428
quietly summarize value if role == "OH19_wo_cm"
scalar f333 = r(sum)
display "OH19_wo_cm = " %20.6f f333
* f334 = OH19_wo_cu; expected 5451132.0
quietly summarize value if role == "OH19_wo_cu"
scalar f334 = r(sum)
display "OH19_wo_cu = " %20.6f f334
* f335 = OH19_wo_min; expected 145.22124329918995
scalar f335 = f333/f334
display "OH19_wo_min = " %20.6f f335
* f336 = OH19_wo_hours; expected 2.420354054986499
scalar f336 = f335*0.016666666666666666
display "OH19_wo_hours = " %20.6f f336
* f337 = us20_wo_cm; expected 13944640872.876299
quietly summarize value if role == "us20_wo_cm"
scalar f337 = r(sum)
display "us20_wo_cm = " %20.6f f337
* f338 = us20_wo_cu; expected 120251647.3
quietly summarize value if role == "us20_wo_cu"
scalar f338 = r(sum)
display "us20_wo_cu = " %20.6f f338
* f339 = us20_wo_min; expected 115.9621609015272
scalar f339 = f337/f338
display "us20_wo_min = " %20.6f f339
* f340 = us20_wo_hours; expected 1.93270268169212
scalar f340 = f339*0.016666666666666666
display "us20_wo_hours = " %20.6f f340
* f341 = OH20_wo_cm; expected 703970960.876
quietly summarize value if role == "OH20_wo_cm"
scalar f341 = r(sum)
display "OH20_wo_cm = " %20.6f f341
* f342 = OH20_wo_cu; expected 5447404.8
quietly summarize value if role == "OH20_wo_cu"
scalar f342 = r(sum)
display "OH20_wo_cu = " %20.6f f342
* f343 = OH20_wo_min; expected 129.23052108703214
scalar f343 = f341/f342
display "OH20_wo_min = " %20.6f f343
* f344 = OH20_wo_hours; expected 2.1538420181172024
scalar f344 = f343*0.016666666666666666
display "OH20_wo_hours = " %20.6f f344
* f345 = us21_wo_cm; expected 15442092116.8624
quietly summarize value if role == "us21_wo_cm"
scalar f345 = r(sum)
display "us21_wo_cm = " %20.6f f345
* f346 = us21_wo_cu; expected 122893408.8
quietly summarize value if role == "us21_wo_cu"
scalar f346 = r(sum)
display "us21_wo_cu = " %20.6f f346
* f347 = us21_wo_min; expected 125.6543558165375
scalar f347 = f345/f346
display "us21_wo_min = " %20.6f f347
* f348 = us21_wo_hours; expected 2.094239263608958
scalar f348 = f347*0.016666666666666666
display "us21_wo_hours = " %20.6f f348
* f349 = OH21_wo_cm; expected 744817652.121
quietly summarize value if role == "OH21_wo_cm"
scalar f349 = r(sum)
display "OH21_wo_cm = " %20.6f f349
* f350 = OH21_wo_cu; expected 5476582.0
quietly summarize value if role == "OH21_wo_cu"
scalar f350 = r(sum)
display "OH21_wo_cu = " %20.6f f350
* f351 = OH21_wo_min; expected 136.00045651119623
scalar f351 = f349/f350
display "OH21_wo_min = " %20.6f f351
* f352 = OH21_wo_hours; expected 2.266674275186604
scalar f352 = f351*0.016666666666666666
display "OH21_wo_hours = " %20.6f f352
* f353 = us22_wo_cm; expected 16285580808.7087
quietly summarize value if role == "us22_wo_cm"
scalar f353 = r(sum)
display "us22_wo_cm = " %20.6f f353
* f354 = us22_wo_cu; expected 124255116.3
quietly summarize value if role == "us22_wo_cu"
scalar f354 = r(sum)
display "us22_wo_cu = " %20.6f f354
* f355 = us22_wo_min; expected 131.06567595485564
scalar f355 = f353/f354
display "us22_wo_min = " %20.6f f355
* f356 = us22_wo_hours; expected 2.184427932580927
scalar f356 = f355*0.016666666666666666
display "us22_wo_hours = " %20.6f f356
* f357 = OH22_wo_cm; expected 794583810.795
quietly summarize value if role == "OH22_wo_cm"
scalar f357 = r(sum)
display "OH22_wo_cm = " %20.6f f357
* f358 = OH22_wo_cu; expected 5512995.0
quietly summarize value if role == "OH22_wo_cu"
scalar f358 = r(sum)
display "OH22_wo_cu = " %20.6f f358
* f359 = OH22_wo_min; expected 144.12924568134017
scalar f359 = f357/f358
display "OH22_wo_min = " %20.6f f359
* f360 = OH22_wo_hours; expected 2.4021540946890028
scalar f360 = f359*0.016666666666666666
display "OH22_wo_hours = " %20.6f f360
* f361 = us23_wo_cm; expected 15639939736.9495
quietly summarize value if role == "us23_wo_cm"
scalar f361 = r(sum)
display "us23_wo_cm = " %20.6f f361
* f362 = us23_wo_cu; expected 126184495.9
quietly summarize value if role == "us23_wo_cu"
scalar f362 = r(sum)
display "us23_wo_cu = " %20.6f f362
* f363 = us23_wo_min; expected 123.94501896131518
scalar f363 = f361/f362
display "us23_wo_min = " %20.6f f363
* f364 = us23_wo_hours; expected 2.0657503160219197
scalar f364 = f363*0.016666666666666666
display "us23_wo_hours = " %20.6f f364
* f365 = OH23_wo_cm; expected 705224489.643
quietly summarize value if role == "OH23_wo_cm"
scalar f365 = r(sum)
display "OH23_wo_cm = " %20.6f f365
* f366 = OH23_wo_cu; expected 5547554.0
quietly summarize value if role == "OH23_wo_cu"
scalar f366 = r(sum)
display "OH23_wo_cu = " %20.6f f366
* f367 = OH23_wo_min; expected 127.12350157258497
scalar f367 = f365/f366
display "OH23_wo_min = " %20.6f f367
* f368 = OH23_wo_hours; expected 2.1187250262097495
scalar f368 = f367*0.016666666666666666
display "OH23_wo_hours = " %20.6f f368
* f369 = us24_wo_cm; expected 17038903968.6336
quietly summarize value if role == "us24_wo_cm"
scalar f369 = r(sum)
display "us24_wo_cm = " %20.6f f369
* f370 = us24_wo_cu; expected 129441329.3
quietly summarize value if role == "us24_wo_cu"
scalar f370 = r(sum)
display "us24_wo_cu = " %20.6f f370
* f371 = us24_wo_min; expected 131.63418562508227
scalar f371 = f369/f370
display "us24_wo_min = " %20.6f f371
* f372 = us24_wo_hours; expected 2.1939030937513713
scalar f372 = f371*0.016666666666666666
display "us24_wo_hours = " %20.6f f372
* f373 = OH24_wo_cm; expected 744417516.808
quietly summarize value if role == "OH24_wo_cm"
scalar f373 = r(sum)
display "OH24_wo_cm = " %20.6f f373
* f374 = OH24_wo_cu; expected 5582977.0
quietly summarize value if role == "OH24_wo_cu"
scalar f374 = r(sum)
display "OH24_wo_cu = " %20.6f f374
* f375 = OH24_wo_min; expected 133.3370201611076
scalar f375 = f373/f374
display "OH24_wo_min = " %20.6f f375
* f376 = OH24_wo_hours; expected 2.2222836693517936
scalar f376 = f375*0.016666666666666666
display "OH24_wo_hours = " %20.6f f376
* f377 = us25_wo_cm; expected 16403242667.6532
quietly summarize value if role == "us25_wo_cm"
scalar f377 = r(sum)
display "us25_wo_cm = " %20.6f f377
* f378 = us25_wo_cu; expected 130930686.1
quietly summarize value if role == "us25_wo_cu"
scalar f378 = r(sum)
display "us25_wo_cu = " %20.6f f378
* f379 = us25_wo_min; expected 125.28188124764742
scalar f379 = f377/f378
display "us25_wo_min = " %20.6f f379
* f380 = us25_wo_hours; expected 2.088031354127457
scalar f380 = f379*0.016666666666666666
display "us25_wo_hours = " %20.6f f380
* f381 = OH25_wo_cm; expected 728827467.9829999
quietly summarize value if role == "OH25_wo_cm"
scalar f381 = r(sum)
display "OH25_wo_cm = " %20.6f f381
* f382 = OH25_wo_cu; expected 5601440.0
quietly summarize value if role == "OH25_wo_cu"
scalar f382 = r(sum)
display "OH25_wo_cu = " %20.6f f382
* f383 = OH25_wo_min; expected 130.11430417589048
scalar f383 = f381/f382
display "OH25_wo_min = " %20.6f f383
* f384 = OH25_wo_hours; expected 2.168571736264841
scalar f384 = f383*0.016666666666666666
display "OH25_wo_hours = " %20.6f f384
* f385 = AK_cm; expected 161616183.78599998
quietly summarize value if role == "AK_cm"
scalar f385 = r(sum)
display "AK_cm = " %20.6f f385
* f386 = AK_cu; expected 286815.0
quietly summarize value if role == "AK_cu"
scalar f386 = r(sum)
display "AK_cu = " %20.6f f386
* f387 = AK_min; expected 563.4858141519794
scalar f387 = f385/f386
display "AK_min = " %20.6f f387
* f388 = AK_hours; expected 9.391430235866324
scalar f388 = f387*0.016666666666666666
display "AK_hours = " %20.6f f388
* f389 = AL_cm; expected 115679490.9466
quietly summarize value if role == "AL_cm"
scalar f389 = r(sum)
display "AL_cm = " %20.6f f389
* f390 = AL_cu; expected 428051.0
quietly summarize value if role == "AL_cu"
scalar f390 = r(sum)
display "AL_cu = " %20.6f f390
* f391 = AL_min; expected 270.24698212736337
scalar f391 = f389/f390
display "AL_min = " %20.6f f391
* f392 = AL_hours; expected 4.504116368789389
scalar f392 = f391*0.016666666666666666
display "AL_hours = " %20.6f f392
* f393 = AR_cm; expected 678212866.481
quietly summarize value if role == "AR_cm"
scalar f393 = r(sum)
display "AR_cm = " %20.6f f393
* f394 = AR_cu; expected 1429225.0
quietly summarize value if role == "AR_cu"
scalar f394 = r(sum)
display "AR_cu = " %20.6f f394
* f395 = AR_min; expected 474.53190818870365
scalar f395 = f393/f394
display "AR_min = " %20.6f f395
* f396 = AR_hours; expected 7.908865136478394
scalar f396 = f395*0.016666666666666666
display "AR_hours = " %20.6f f396
* f397 = AZ_cm; expected 232459239.463
quietly summarize value if role == "AZ_cm"
scalar f397 = r(sum)
display "AZ_cm = " %20.6f f397
* f398 = AZ_cu; expected 3384796.0
quietly summarize value if role == "AZ_cu"
scalar f398 = r(sum)
display "AZ_cu = " %20.6f f398
* f399 = AZ_min; expected 68.67747405249828
scalar f399 = f397/f398
display "AZ_min = " %20.6f f399
* f400 = AZ_hours; expected 1.144624567541638
scalar f400 = f399*0.016666666666666666
display "AZ_hours = " %20.6f f400
* f401 = CA_cm; expected 5430294410.592999
quietly summarize value if role == "CA_cm"
scalar f401 = r(sum)
display "CA_cm = " %20.6f f401
* f402 = CA_cu; expected 15156099.0
quietly summarize value if role == "CA_cu"
scalar f402 = r(sum)
display "CA_cu = " %20.6f f402
* f403 = CA_min; expected 358.2910358788894
scalar f403 = f401/f402
display "CA_min = " %20.6f f403
* f404 = CA_hours; expected 5.971517264648156
scalar f404 = f403*0.016666666666666666
display "CA_hours = " %20.6f f404
* f405 = CO_cm; expected 762118630.926
quietly summarize value if role == "CO_cm"
scalar f405 = r(sum)
display "CO_cm = " %20.6f f405
* f406 = CO_cu; expected 2796602.0
quietly summarize value if role == "CO_cu"
scalar f406 = r(sum)
display "CO_cu = " %20.6f f406
* f407 = CO_min; expected 272.51594289283923
scalar f407 = f405/f406
display "CO_min = " %20.6f f407
* f408 = CO_hours; expected 4.541932381547321
scalar f408 = f407*0.016666666666666666
display "CO_hours = " %20.6f f408
* f409 = CT_cm; expected 321906479.5
quietly summarize value if role == "CT_cm"
scalar f409 = r(sum)
display "CT_cm = " %20.6f f409
* f410 = CT_cu; expected 1732728.0
quietly summarize value if role == "CT_cu"
scalar f410 = r(sum)
display "CT_cu = " %20.6f f410
* f411 = CT_min; expected 185.78015678167606
scalar f411 = f409/f410
display "CT_min = " %20.6f f411
* f412 = CT_hours; expected 3.0963359463612674
scalar f412 = f411*0.016666666666666666
display "CT_hours = " %20.6f f412
* f413 = DC_cm; expected 17497831.68
quietly summarize value if role == "DC_cm"
scalar f413 = r(sum)
display "DC_cm = " %20.6f f413
* f414 = DC_cu; expected 347904.0
quietly summarize value if role == "DC_cu"
scalar f414 = r(sum)
display "DC_cu = " %20.6f f414
* f415 = DC_min; expected 50.295
scalar f415 = f413/f414
display "DC_min = " %20.6f f415
* f416 = DC_hours; expected 0.83825
scalar f416 = f415*0.016666666666666666
display "DC_hours = " %20.6f f416
* f417 = DE_cm; expected 49334949.598
quietly summarize value if role == "DE_cm"
scalar f417 = r(sum)
display "DE_cm = " %20.6f f417
* f418 = DE_cu; expected 474613.0
quietly summarize value if role == "DE_cu"
scalar f418 = r(sum)
display "DE_cu = " %20.6f f418
* f419 = DE_min; expected 103.947741840194
scalar f419 = f417/f418
display "DE_min = " %20.6f f419
* f420 = DE_hours; expected 1.7324623640032333
scalar f420 = f419*0.016666666666666666
display "DE_hours = " %20.6f f420
* f421 = FL_cm; expected 731764034.986
quietly summarize value if role == "FL_cm"
scalar f421 = r(sum)
display "FL_cm = " %20.6f f421
* f422 = FL_cu; expected 10070491.4
quietly summarize value if role == "FL_cu"
scalar f422 = r(sum)
display "FL_cu = " %20.6f f422
* f423 = FL_min; expected 72.66418349614995
scalar f423 = f421/f422
display "FL_min = " %20.6f f423
* f424 = FL_hours; expected 1.2110697249358324
scalar f424 = f423*0.016666666666666666
display "FL_hours = " %20.6f f424
* f425 = GA_cm; expected 1308474355.0876
quietly summarize value if role == "GA_cm"
scalar f425 = r(sum)
display "GA_cm = " %20.6f f425
* f426 = GA_cu; expected 4866140.3
quietly summarize value if role == "GA_cu"
scalar f426 = r(sum)
display "GA_cu = " %20.6f f426
* f427 = GA_min; expected 268.8936763881633
scalar f427 = f425/f426
display "GA_min = " %20.6f f427
* f428 = GA_hours; expected 4.481561273136055
scalar f428 = f427*0.016666666666666666
display "GA_hours = " %20.6f f428
* f429 = HI_cm; expected 11897347.4
quietly summarize value if role == "HI_cm"
scalar f429 = r(sum)
display "HI_cm = " %20.6f f429
* f430 = HI_cu; expected 35470.0
quietly summarize value if role == "HI_cu"
scalar f430 = r(sum)
display "HI_cu = " %20.6f f430
* f431 = HI_min; expected 335.42
scalar f431 = f429/f430
display "HI_min = " %20.6f f431
* f432 = HI_hours; expected 5.590333333333334
scalar f432 = f431*0.016666666666666666
display "HI_hours = " %20.6f f432
* f433 = IA_cm; expected 167676980.926
quietly summarize value if role == "IA_cm"
scalar f433 = r(sum)
display "IA_cm = " %20.6f f433
* f434 = IA_cu; expected 915285.0
quietly summarize value if role == "IA_cu"
scalar f434 = r(sum)
display "IA_cu = " %20.6f f434
* f435 = IA_min; expected 183.19646987113305
scalar f435 = f433/f434
display "IA_min = " %20.6f f435
* f436 = IA_hours; expected 3.0532744978522173
scalar f436 = f435*0.016666666666666666
display "IA_hours = " %20.6f f436
* f437 = ID_cm; expected 283922737.27
quietly summarize value if role == "ID_cm"
scalar f437 = r(sum)
display "ID_cm = " %20.6f f437
* f438 = ID_cu; expected 974392.0
quietly summarize value if role == "ID_cu"
scalar f438 = r(sum)
display "ID_cu = " %20.6f f438
* f439 = ID_min; expected 291.38451184944046
scalar f439 = f437/f438
display "ID_min = " %20.6f f439
* f440 = ID_hours; expected 4.856408530824008
scalar f440 = f439*0.016666666666666666
display "ID_hours = " %20.6f f440
* f441 = IL_cm; expected 845508669.665
quietly summarize value if role == "IL_cm"
scalar f441 = r(sum)
display "IL_cm = " %20.6f f441
* f442 = IL_cu; expected 5800427.9
quietly summarize value if role == "IL_cu"
scalar f442 = r(sum)
display "IL_cu = " %20.6f f442
* f443 = IL_min; expected 145.76660278201197
scalar f443 = f441/f442
display "IL_min = " %20.6f f443
* f444 = IL_hours; expected 2.4294433797001993
scalar f444 = f443*0.016666666666666666
display "IL_hours = " %20.6f f444
* f445 = IN_cm; expected 1181059277.808
quietly summarize value if role == "IN_cm"
scalar f445 = r(sum)
display "IN_cm = " %20.6f f445
* f446 = IN_cu; expected 3116110.0
quietly summarize value if role == "IN_cu"
scalar f446 = r(sum)
display "IN_cu = " %20.6f f446
* f447 = IN_min; expected 379.01719702064435
scalar f447 = f445/f446
display "IN_min = " %20.6f f447
* f448 = IN_hours; expected 6.316953283677406
scalar f448 = f447*0.016666666666666666
display "IN_hours = " %20.6f f448
* f449 = KS_cm; expected 246125696.683
quietly summarize value if role == "KS_cm"
scalar f449 = r(sum)
display "KS_cm = " %20.6f f449
* f450 = KS_cu; expected 1276721.0
quietly summarize value if role == "KS_cu"
scalar f450 = r(sum)
display "KS_cu = " %20.6f f450
* f451 = KS_min; expected 192.77954751507966
scalar f451 = f449/f450
display "KS_min = " %20.6f f451
* f452 = KS_hours; expected 3.2129924585846608
scalar f452 = f451*0.016666666666666666
display "KS_hours = " %20.6f f452
* f453 = KY_cm; expected 901285686.641
quietly summarize value if role == "KY_cm"
scalar f453 = r(sum)
display "KY_cm = " %20.6f f453
* f454 = KY_cu; expected 2274187.0
quietly summarize value if role == "KY_cu"
scalar f454 = r(sum)
display "KY_cu = " %20.6f f454
* f455 = KY_min; expected 396.3111593905866
scalar f455 = f453/f454
display "KY_min = " %20.6f f455
* f456 = KY_hours; expected 6.60518598984311
scalar f456 = f455*0.016666666666666666
display "KY_hours = " %20.6f f456
* f457 = LA_cm; expected 490864483.714
quietly summarize value if role == "LA_cm"
scalar f457 = r(sum)
display "LA_cm = " %20.6f f457
* f458 = LA_cu; expected 1807077.0
quietly summarize value if role == "LA_cu"
scalar f458 = r(sum)
display "LA_cu = " %20.6f f458
* f459 = LA_min; expected 271.6345145857094
scalar f459 = f457/f458
display "LA_min = " %20.6f f459
* f460 = LA_hours; expected 4.527241909761823
scalar f460 = f459*0.016666666666666666
display "LA_hours = " %20.6f f460
* f461 = MA_cm; expected 375843218.34400004
quietly summarize value if role == "MA_cm"
scalar f461 = r(sum)
display "MA_cm = " %20.6f f461
* f462 = MA_cu; expected 3076191.0
quietly summarize value if role == "MA_cu"
scalar f462 = r(sum)
display "MA_cu = " %20.6f f462
* f463 = MA_min; expected 122.17811518985656
scalar f463 = f461/f462
display "MA_min = " %20.6f f463
* f464 = MA_hours; expected 2.0363019198309424
scalar f464 = f463*0.016666666666666666
display "MA_hours = " %20.6f f464
* f465 = MD_cm; expected 481864617.92200005
quietly summarize value if role == "MD_cm"
scalar f465 = r(sum)
display "MD_cm = " %20.6f f465
* f466 = MD_cu; expected 2702635.0
quietly summarize value if role == "MD_cu"
scalar f466 = r(sum)
display "MD_cu = " %20.6f f466
* f467 = MD_min; expected 178.2943749052314
scalar f467 = f465/f466
display "MD_min = " %20.6f f467
* f468 = MD_hours; expected 2.9715729150871897
scalar f468 = f467*0.016666666666666666
display "MD_hours = " %20.6f f468
* f469 = ME_cm; expected 314180055.985
quietly summarize value if role == "ME_cm"
scalar f469 = r(sum)
display "ME_cm = " %20.6f f469
* f470 = ME_cu; expected 864575.0
quietly summarize value if role == "ME_cu"
scalar f470 = r(sum)
display "ME_cu = " %20.6f f470
* f471 = ME_min; expected 363.39248299453493
scalar f471 = f469/f470
display "ME_min = " %20.6f f471
* f472 = ME_hours; expected 6.056541383242249
scalar f472 = f471*0.016666666666666666
display "ME_hours = " %20.6f f472
* f473 = MI_cm; expected 2937565622.35
quietly summarize value if role == "MI_cm"
scalar f473 = r(sum)
display "MI_cm = " %20.6f f473
* f474 = MI_cu; expected 4826558.0
quietly summarize value if role == "MI_cu"
scalar f474 = r(sum)
display "MI_cu = " %20.6f f474
* f475 = MI_min; expected 608.6253645662188
scalar f475 = f473/f474
display "MI_min = " %20.6f f475
* f476 = MI_hours; expected 10.143756076103646
scalar f476 = f475*0.016666666666666666
display "MI_hours = " %20.6f f476
* f477 = MN_cm; expected 459279950.3166
quietly summarize value if role == "MN_cm"
scalar f477 = r(sum)
display "MN_cm = " %20.6f f477
* f478 = MN_cu; expected 2523977.3
quietly summarize value if role == "MN_cu"
scalar f478 = r(sum)
display "MN_cu = " %20.6f f478
* f479 = MN_min; expected 181.96675156967538
scalar f479 = f477/f478
display "MN_min = " %20.6f f479
* f480 = MN_hours; expected 3.032779192827923
scalar f480 = f479*0.016666666666666666
display "MN_hours = " %20.6f f480
* f481 = MO_cm; expected 1295929570.24
quietly summarize value if role == "MO_cm"
scalar f481 = r(sum)
display "MO_cm = " %20.6f f481
* f482 = MO_cu; expected 2780992.6
quietly summarize value if role == "MO_cu"
scalar f482 = r(sum)
display "MO_cu = " %20.6f f482
* f483 = MO_min; expected 465.995332112714
scalar f483 = f481/f482
display "MO_min = " %20.6f f483
* f484 = MO_hours; expected 7.766588868545233
scalar f484 = f483*0.016666666666666666
display "MO_hours = " %20.6f f484
* f485 = MS_cm; expected 582247346.6452
quietly summarize value if role == "MS_cm"
scalar f485 = r(sum)
display "MS_cm = " %20.6f f485
* f486 = MS_cu; expected 1110277.2
quietly summarize value if role == "MS_cu"
scalar f486 = r(sum)
display "MS_cu = " %20.6f f486
* f487 = MS_min; expected 524.4161968247209
scalar f487 = f485/f486
display "MS_min = " %20.6f f487
* f488 = MS_hours; expected 8.740269947078682
scalar f488 = f487*0.016666666666666666
display "MS_hours = " %20.6f f488
* f489 = MT_cm; expected 146207717.247
quietly summarize value if role == "MT_cm"
scalar f489 = r(sum)
display "MT_cm = " %20.6f f489
* f490 = MT_cu; expected 510555.0
quietly summarize value if role == "MT_cu"
scalar f490 = r(sum)
display "MT_cu = " %20.6f f490
* f491 = MT_min; expected 286.37016040779156
scalar f491 = f489/f490
display "MT_min = " %20.6f f491
* f492 = MT_hours; expected 4.772836006796526
scalar f492 = f491*0.016666666666666666
display "MT_hours = " %20.6f f492
* f493 = NC_cm; expected 1024793913.3149999
quietly summarize value if role == "NC_cm"
scalar f493 = r(sum)
display "NC_cm = " %20.6f f493
* f494 = NC_cu; expected 5352738.7
quietly summarize value if role == "NC_cu"
scalar f494 = r(sum)
display "NC_cu = " %20.6f f494
* f495 = NC_min; expected 191.45225850740667
scalar f495 = f493/f494
display "NC_min = " %20.6f f495
* f496 = NC_hours; expected 3.1908709751234445
scalar f496 = f495*0.016666666666666666
display "NC_hours = " %20.6f f496
* f497 = ND_cm; expected 87390055.454
quietly summarize value if role == "ND_cm"
scalar f497 = r(sum)
display "ND_cm = " %20.6f f497
* f498 = ND_cu; expected 412043.0
quietly summarize value if role == "ND_cu"
scalar f498 = r(sum)
display "ND_cu = " %20.6f f498
* f499 = ND_min; expected 212.08964951230817
scalar f499 = f497/f498
display "ND_min = " %20.6f f499
* f500 = ND_hours; expected 3.534827491871803
scalar f500 = f499*0.016666666666666666
display "ND_hours = " %20.6f f500
* f501 = NE_cm; expected 411340319.549
quietly summarize value if role == "NE_cm"
scalar f501 = r(sum)
display "NE_cm = " %20.6f f501
* f502 = NE_cu; expected 757833.0
quietly summarize value if role == "NE_cu"
scalar f502 = r(sum)
display "NE_cu = " %20.6f f502
* f503 = NE_min; expected 542.7849137593639
scalar f503 = f501/f502
display "NE_min = " %20.6f f503
* f504 = NE_hours; expected 9.046415229322731
scalar f504 = f503*0.016666666666666666
display "NE_hours = " %20.6f f504
* f505 = NH_cm; expected 103036907.02
quietly summarize value if role == "NH_cm"
scalar f505 = r(sum)
display "NH_cm = " %20.6f f505
* f506 = NH_cu; expected 683695.0
quietly summarize value if role == "NH_cu"
scalar f506 = r(sum)
display "NH_cu = " %20.6f f506
* f507 = NH_min; expected 150.70595370742802
scalar f507 = f505/f506
display "NH_min = " %20.6f f507
* f508 = NH_hours; expected 2.5117658951238004
scalar f508 = f507*0.016666666666666666
display "NH_hours = " %20.6f f508
* f509 = NJ_cm; expected 667120305.94
quietly summarize value if role == "NJ_cm"
scalar f509 = r(sum)
display "NJ_cm = " %20.6f f509
* f510 = NJ_cu; expected 4301741.0
quietly summarize value if role == "NJ_cu"
scalar f510 = r(sum)
display "NJ_cu = " %20.6f f510
* f511 = NJ_min; expected 155.0814672338479
scalar f511 = f509/f510
display "NJ_min = " %20.6f f511
* f512 = NJ_hours; expected 2.5846911205641314
scalar f512 = f511*0.016666666666666666
display "NJ_hours = " %20.6f f512
* f513 = NM_cm; expected 155566160.394
quietly summarize value if role == "NM_cm"
scalar f513 = r(sum)
display "NM_cm = " %20.6f f513
* f514 = NM_cu; expected 960611.0
quietly summarize value if role == "NM_cu"
scalar f514 = r(sum)
display "NM_cu = " %20.6f f514
* f515 = NM_min; expected 161.94501249100833
scalar f515 = f513/f514
display "NM_min = " %20.6f f515
* f516 = NM_hours; expected 2.6990835415168055
scalar f516 = f515*0.016666666666666666
display "NM_hours = " %20.6f f516
* f517 = NV_cm; expected 200103886.62
quietly summarize value if role == "NV_cm"
scalar f517 = r(sum)
display "NV_cm = " %20.6f f517
* f518 = NV_cu; expected 1565800.0
quietly summarize value if role == "NV_cu"
scalar f518 = r(sum)
display "NV_cu = " %20.6f f518
* f519 = NV_min; expected 127.79658105760633
scalar f519 = f517/f518
display "NV_min = " %20.6f f519
* f520 = NV_hours; expected 2.129943017626772
scalar f520 = f519*0.016666666666666666
display "NV_hours = " %20.6f f520
* f521 = NY_cm; expected 505034046.051
quietly summarize value if role == "NY_cm"
scalar f521 = r(sum)
display "NY_cm = " %20.6f f521
* f522 = NY_cu; expected 2045998.0
quietly summarize value if role == "NY_cu"
scalar f522 = r(sum)
display "NY_cu = " %20.6f f522
* f523 = NY_min; expected 246.83995099262071
scalar f523 = f521/f522
display "NY_min = " %20.6f f523
* f524 = NY_hours; expected 4.113999183210345
scalar f524 = f523*0.016666666666666666
display "NY_hours = " %20.6f f524
* f525 = OH_cm; expected 1150872122.2089999
quietly summarize value if role == "OH_cm"
scalar f525 = r(sum)
display "OH_cm = " %20.6f f525
* f526 = OH_cu; expected 5601440.0
quietly summarize value if role == "OH_cu"
scalar f526 = r(sum)
display "OH_cu = " %20.6f f526
* f527 = OH_min; expected 205.4600463825373
scalar f527 = f525/f526
display "OH_min = " %20.6f f527
* f528 = OH_hours; expected 3.4243341063756216
scalar f528 = f527*0.016666666666666666
display "OH_hours = " %20.6f f528
* f529 = OK_cm; expected 303676065.87
quietly summarize value if role == "OK_cm"
scalar f529 = r(sum)
display "OK_cm = " %20.6f f529
* f530 = OK_cu; expected 1022350.0
quietly summarize value if role == "OK_cu"
scalar f530 = r(sum)
display "OK_cu = " %20.6f f530
* f531 = OK_min; expected 297.03728260380495
scalar f531 = f529/f530
display "OK_min = " %20.6f f531
* f532 = OK_hours; expected 4.950621376730083
scalar f532 = f531*0.016666666666666666
display "OK_hours = " %20.6f f532
* f533 = OR_cm; expected 572082924.713
quietly summarize value if role == "OR_cm"
scalar f533 = r(sum)
display "OR_cm = " %20.6f f533
* f534 = OR_cu; expected 1891922.0
quietly summarize value if role == "OR_cu"
scalar f534 = r(sum)
display "OR_cu = " %20.6f f534
* f535 = OR_min; expected 302.3818765852927
scalar f535 = f533/f534
display "OR_min = " %20.6f f535
* f536 = OR_hours; expected 5.039697943088211
scalar f536 = f535*0.016666666666666666
display "OR_hours = " %20.6f f536
* f537 = PA_cm; expected 2203924282.2999997
quietly summarize value if role == "PA_cm"
scalar f537 = r(sum)
display "PA_cm = " %20.6f f537
* f538 = PA_cu; expected 5335766.0
quietly summarize value if role == "PA_cu"
scalar f538 = r(sum)
display "PA_cu = " %20.6f f538
* f539 = PA_min; expected 413.04740168515633
scalar f539 = f537/f538
display "PA_min = " %20.6f f539
* f540 = PA_hours; expected 6.884123361419272
scalar f540 = f539*0.016666666666666666
display "PA_hours = " %20.6f f540
* f541 = RI_cm; expected 94155400.44999999
quietly summarize value if role == "RI_cm"
scalar f541 = r(sum)
display "RI_cm = " %20.6f f541
* f542 = RI_cu; expected 514651.0
quietly summarize value if role == "RI_cu"
scalar f542 = r(sum)
display "RI_cu = " %20.6f f542
* f543 = RI_min; expected 182.95
scalar f543 = f541/f542
display "RI_min = " %20.6f f543
* f544 = RI_hours; expected 3.0491666666666664
scalar f544 = f543*0.016666666666666666
display "RI_hours = " %20.6f f544
* f545 = SC_cm; expected 444354259.486
quietly summarize value if role == "SC_cm"
scalar f545 = r(sum)
display "SC_cm = " %20.6f f545
* f546 = SC_cu; expected 2905071.0
quietly summarize value if role == "SC_cu"
scalar f546 = r(sum)
display "SC_cu = " %20.6f f546
* f547 = SC_min; expected 152.95814094939504
scalar f547 = f545/f546
display "SC_min = " %20.6f f547
* f548 = SC_hours; expected 2.549302349156584
scalar f548 = f547*0.016666666666666666
display "SC_hours = " %20.6f f548
* f549 = SD_cm; expected 108483040.76
quietly summarize value if role == "SD_cm"
scalar f549 = r(sum)
display "SD_cm = " %20.6f f549
* f550 = SD_cu; expected 381659.0
quietly summarize value if role == "SD_cu"
scalar f550 = r(sum)
display "SD_cu = " %20.6f f550
* f551 = SD_min; expected 284.2407509321148
scalar f551 = f549/f550
display "SD_min = " %20.6f f551
* f552 = SD_hours; expected 4.73734584886858
scalar f552 = f551*0.016666666666666666
display "SD_hours = " %20.6f f552
* f553 = TN_cm; expected 591366671.969
quietly summarize value if role == "TN_cm"
scalar f553 = r(sum)
display "TN_cm = " %20.6f f553
* f554 = TN_cu; expected 2596644.0
quietly summarize value if role == "TN_cu"
scalar f554 = r(sum)
display "TN_cu = " %20.6f f554
* f555 = TN_min; expected 227.74268323613094
scalar f555 = f553/f554
display "TN_min = " %20.6f f555
* f556 = TN_hours; expected 3.795711387268849
scalar f556 = f555*0.016666666666666666
display "TN_hours = " %20.6f f556
* f557 = TX_cm; expected 2046518851.9137
quietly summarize value if role == "TX_cm"
scalar f557 = r(sum)
display "TX_cm = " %20.6f f557
* f558 = TX_cu; expected 9696326.7
quietly summarize value if role == "TX_cu"
scalar f558 = r(sum)
display "TX_cu = " %20.6f f558
* f559 = TX_min; expected 211.06125187734241
scalar f559 = f557/f558
display "TX_min = " %20.6f f559
* f560 = TX_hours; expected 3.5176875312890403
scalar f560 = f559*0.016666666666666666
display "TX_hours = " %20.6f f560
* f561 = UT_cm; expected 147793367.96
quietly summarize value if role == "UT_cm"
scalar f561 = r(sum)
display "UT_cm = " %20.6f f561
* f562 = UT_cu; expected 1263711.0
quietly summarize value if role == "UT_cu"
scalar f562 = r(sum)
display "UT_cu = " %20.6f f562
* f563 = UT_min; expected 116.95187266708923
scalar f563 = f561/f562
display "UT_min = " %20.6f f563
* f564 = UT_hours; expected 1.9491978777848205
scalar f564 = f563*0.016666666666666666
display "UT_hours = " %20.6f f564
* f565 = VA_cm; expected 950738433.919
quietly summarize value if role == "VA_cm"
scalar f565 = r(sum)
display "VA_cm = " %20.6f f565
* f566 = VA_cu; expected 1245929.0
quietly summarize value if role == "VA_cu"
scalar f566 = r(sum)
display "VA_cu = " %20.6f f566
* f567 = VA_min; expected 763.0759328332514
scalar f567 = f565/f566
display "VA_min = " %20.6f f567
* f568 = VA_hours; expected 12.717932213887522
scalar f568 = f567*0.016666666666666666
display "VA_hours = " %20.6f f568
* f569 = VT_cm; expected 10291237.6
quietly summarize value if role == "VT_cm"
scalar f569 = r(sum)
display "VT_cm = " %20.6f f569
* f570 = VT_cu; expected 40952.0
quietly summarize value if role == "VT_cu"
scalar f570 = r(sum)
display "VT_cu = " %20.6f f570
* f571 = VT_min; expected 251.29999999999998
scalar f571 = f569/f570
display "VT_min = " %20.6f f571
* f572 = VT_hours; expected 4.188333333333333
scalar f572 = f571*0.016666666666666666
display "VT_hours = " %20.6f f572
* f573 = WA_cm; expected 1301329564.619
quietly summarize value if role == "WA_cm"
scalar f573 = r(sum)
display "WA_cm = " %20.6f f573
* f574 = WA_cu; expected 3417659.0
quietly summarize value if role == "WA_cu"
scalar f574 = r(sum)
display "WA_cu = " %20.6f f574
* f575 = WA_min; expected 380.7663563330923
scalar f575 = f573/f574
display "WA_min = " %20.6f f575
* f576 = WA_hours; expected 6.346105938884872
scalar f576 = f575*0.016666666666666666
display "WA_hours = " %20.6f f576
* f577 = WI_cm; expected 637786822.036
quietly summarize value if role == "WI_cm"
scalar f577 = r(sum)
display "WI_cm = " %20.6f f577
* f578 = WI_cu; expected 2414692.0
quietly summarize value if role == "WI_cu"
scalar f578 = r(sum)
display "WI_cu = " %20.6f f578
* f579 = WI_min; expected 264.1276080079778
scalar f579 = f577/f578
display "WI_min = " %20.6f f579
* f580 = WI_hours; expected 4.402126800132963
scalar f580 = f579*0.016666666666666666
display "WI_hours = " %20.6f f580
* f581 = WV_cm; expected 1018523099.0699999
quietly summarize value if role == "WV_cm"
scalar f581 = r(sum)
display "WV_cm = " %20.6f f581
* f582 = WV_cu; expected 1005288.0
quietly summarize value if role == "WV_cu"
scalar f582 = r(sum)
display "WV_cu = " %20.6f f582
* f583 = WV_min; expected 1013.165480011698
scalar f583 = f581/f582
display "WV_min = " %20.6f f583
* f584 = WV_hours; expected 16.8860913335283
scalar f584 = f583*0.016666666666666666
display "WV_hours = " %20.6f f584
* f585 = WY_cm; expected 58700306.871999994
quietly summarize value if role == "WY_cm"
scalar f585 = r(sum)
display "WY_cm = " %20.6f f585
* f586 = WY_cu; expected 261849.0
quietly summarize value if role == "WY_cu"
scalar f586 = r(sum)
display "WY_cu = " %20.6f f586
* f587 = WY_min; expected 224.17617356568095
scalar f587 = f585/f586
display "WY_min = " %20.6f f587
* f588 = WY_hours; expected 3.736269559428016
scalar f588 = f587*0.016666666666666666
display "WY_hours = " %20.6f f588
