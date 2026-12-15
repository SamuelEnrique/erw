* Reprint the figures of question q165 of chain 920 from q165.csv (Stata; not run here).
* In which states do homes use more electricity in winter than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q165.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_ws; expected 614530.48
quietly summarize value if role == "AK_ws"
scalar f1 = r(sum)
display "AK_ws = " %20.6f f1
* f2 = AK_wc; expected 299433.0
quietly summarize value if role == "AK_wc"
scalar f2 = r(mean)
display "AK_wc = " %20.6f f2
* f3 = AK_wpc; expected 2.052313806427481
scalar f3 = f1/f2
display "AK_wpc = " %20.6f f3
* f4 = AK_ss; expected 431245.42000000004
quietly summarize value if role == "AK_ss"
scalar f4 = r(sum)
display "AK_ss = " %20.6f f4
* f5 = AK_sc; expected 301735.3333333333
quietly summarize value if role == "AK_sc"
scalar f5 = r(mean)
display "AK_sc = " %20.6f f5
* f6 = AK_spc; expected 1.429217504081944
scalar f6 = f4/f5
display "AK_spc = " %20.6f f6
* f7 = AK_w_over_s; expected 43.597024285382105
scalar f7 = (f3/f6-1)*100
display "AK_w_over_s = " %20.6f f7
* f8 = AL_ws; expected 9198778.83
quietly summarize value if role == "AL_ws"
scalar f8 = r(sum)
display "AL_ws = " %20.6f f8
* f9 = AL_wc; expected 2403950.0
quietly summarize value if role == "AL_wc"
scalar f9 = r(mean)
display "AL_wc = " %20.6f f9
* f10 = AL_wpc; expected 3.8265266873271075
scalar f10 = f8/f9
display "AL_wpc = " %20.6f f10
* f11 = AL_ss; expected 10034783.45
quietly summarize value if role == "AL_ss"
scalar f11 = r(sum)
display "AL_ss = " %20.6f f11
* f12 = AL_sc; expected 2428695.3333333335
quietly summarize value if role == "AL_sc"
scalar f12 = r(mean)
display "AL_sc = " %20.6f f12
* f13 = AL_spc; expected 4.1317588551658595
scalar f13 = f11/f12
display "AL_spc = " %20.6f f13
* f14 = AL_w_over_s; expected -7.387463270203343
scalar f14 = (f10/f13-1)*100
display "AL_w_over_s = " %20.6f f14
* f15 = AR_ws; expected 5411443.02
quietly summarize value if role == "AR_ws"
scalar f15 = r(sum)
display "AR_ws = " %20.6f f15
* f16 = AR_wc; expected 1483640.0
quietly summarize value if role == "AR_wc"
scalar f16 = r(mean)
display "AR_wc = " %20.6f f16
* f17 = AR_wpc; expected 3.647409762476072
scalar f17 = f15/f16
display "AR_wpc = " %20.6f f17
* f18 = AR_ss; expected 5812571.0
quietly summarize value if role == "AR_ss"
scalar f18 = r(sum)
display "AR_ss = " %20.6f f18
* f19 = AR_sc; expected 1492761.0
quietly summarize value if role == "AR_sc"
scalar f19 = r(mean)
display "AR_sc = " %20.6f f19
* f20 = AR_spc; expected 3.8938390003490175
scalar f20 = f18/f19
display "AR_spc = " %20.6f f20
* f21 = AR_w_over_s; expected -6.328696123564869
scalar f21 = (f17/f20-1)*100
display "AR_w_over_s = " %20.6f f21
* f22 = AZ_ws; expected 7123875.68
quietly summarize value if role == "AZ_ws"
scalar f22 = r(sum)
display "AZ_ws = " %20.6f f22
* f23 = AZ_wc; expected 3175647.3333333335
quietly summarize value if role == "AZ_wc"
scalar f23 = r(mean)
display "AZ_wc = " %20.6f f23
* f24 = AZ_wpc; expected 2.2432830009881446
scalar f24 = f22/f23
display "AZ_wpc = " %20.6f f24
* f25 = AZ_ss; expected 15285781.149999999
quietly summarize value if role == "AZ_ss"
scalar f25 = r(sum)
display "AZ_ss = " %20.6f f25
* f26 = AZ_sc; expected 3194076.0
quietly summarize value if role == "AZ_sc"
scalar f26 = r(mean)
display "AZ_sc = " %20.6f f26
* f27 = AZ_spc; expected 4.785666073693926
scalar f27 = f25/f26
display "AZ_spc = " %20.6f f27
* f28 = AZ_w_over_s; expected -53.124957603725676
scalar f28 = (f24/f27-1)*100
display "AZ_w_over_s = " %20.6f f28
* f29 = CA_ws; expected 21377914.71
quietly summarize value if role == "CA_ws"
scalar f29 = r(sum)
display "CA_ws = " %20.6f f29
* f30 = CA_wc; expected 14229500.666666666
quietly summarize value if role == "CA_wc"
scalar f30 = r(mean)
display "CA_wc = " %20.6f f30
* f31 = CA_wpc; expected 1.5023657688901804
scalar f31 = f29/f30
display "CA_wpc = " %20.6f f31
* f32 = CA_ss; expected 24636919.96
quietly summarize value if role == "CA_ss"
scalar f32 = r(sum)
display "CA_ss = " %20.6f f32
* f33 = CA_sc; expected 14325884.666666666
quietly summarize value if role == "CA_sc"
scalar f33 = r(mean)
display "CA_sc = " %20.6f f33
* f34 = CA_spc; expected 1.7197485902790322
scalar f34 = f32/f33
display "CA_spc = " %20.6f f34
* f35 = CA_w_over_s; expected -12.640383752463558
scalar f35 = (f31/f34-1)*100
display "CA_w_over_s = " %20.6f f35
* f36 = CO_ws; expected 5188333.08
quietly summarize value if role == "CO_ws"
scalar f36 = r(sum)
display "CO_ws = " %20.6f f36
* f37 = CO_wc; expected 2583967.6666666665
quietly summarize value if role == "CO_wc"
scalar f37 = r(mean)
display "CO_wc = " %20.6f f37
* f38 = CO_wpc; expected 2.007893963585458
scalar f38 = f36/f37
display "CO_wpc = " %20.6f f38
* f39 = CO_ss; expected 6324413.66
quietly summarize value if role == "CO_ss"
scalar f39 = r(sum)
display "CO_ss = " %20.6f f39
* f40 = CO_sc; expected 2599250.6666666665
quietly summarize value if role == "CO_sc"
scalar f40 = r(mean)
display "CO_sc = " %20.6f f40
* f41 = CO_spc; expected 2.433168043815705
scalar f41 = f39/f40
display "CO_spc = " %20.6f f41
* f42 = CO_w_over_s; expected -17.478204241221682
scalar f42 = (f38/f41-1)*100
display "CO_w_over_s = " %20.6f f42
* f43 = CT_ws; expected 3794382.4400000004
quietly summarize value if role == "CT_ws"
scalar f43 = r(sum)
display "CT_ws = " %20.6f f43
* f44 = CT_wc; expected 1565652.3333333333
quietly summarize value if role == "CT_wc"
scalar f44 = r(mean)
display "CT_wc = " %20.6f f44
* f45 = CT_wpc; expected 2.4235153355672625
scalar f45 = f43/f44
display "CT_wpc = " %20.6f f45
* f46 = CT_ss; expected 4025160.91
quietly summarize value if role == "CT_ss"
scalar f46 = r(sum)
display "CT_ss = " %20.6f f46
* f47 = CT_sc; expected 1576052.3333333333
quietly summarize value if role == "CT_sc"
scalar f47 = r(mean)
display "CT_sc = " %20.6f f47
* f48 = CT_spc; expected 2.5539513028014933
scalar f48 = f46/f47
display "CT_spc = " %20.6f f48
* f49 = CT_w_over_s; expected -5.107222173388825
scalar f49 = (f45/f48-1)*100
display "CT_w_over_s = " %20.6f f49
* f50 = DC_ws; expected 728601.8600000001
quietly summarize value if role == "DC_ws"
scalar f50 = r(sum)
display "DC_ws = " %20.6f f50
* f51 = DC_wc; expected 322410.3333333333
quietly summarize value if role == "DC_wc"
scalar f51 = r(mean)
display "DC_wc = " %20.6f f51
* f52 = DC_wpc; expected 2.2598588961685477
scalar f52 = f50/f51
display "DC_wpc = " %20.6f f52
* f53 = DC_ss; expected 729146.01
quietly summarize value if role == "DC_ss"
scalar f53 = r(sum)
display "DC_ss = " %20.6f f53
* f54 = DC_sc; expected 325117.0
quietly summarize value if role == "DC_sc"
scalar f54 = r(mean)
display "DC_sc = " %20.6f f54
* f55 = DC_spc; expected 2.2427188058452803
scalar f55 = f53/f54
display "DC_spc = " %20.6f f55
* f56 = DC_w_over_s; expected 0.7642549872322268
scalar f56 = (f52/f55-1)*100
display "DC_w_over_s = " %20.6f f56
* f57 = DE_ws; expected 1590885.3800000001
quietly summarize value if role == "DE_ws"
scalar f57 = r(sum)
display "DE_ws = " %20.6f f57
* f58 = DE_wc; expected 478169.3333333333
quietly summarize value if role == "DE_wc"
scalar f58 = r(mean)
display "DE_wc = " %20.6f f58
* f59 = DE_wpc; expected 3.327033477680153
scalar f59 = f57/f58
display "DE_wpc = " %20.6f f59
* f60 = DE_ss; expected 1525693.7999999998
quietly summarize value if role == "DE_ss"
scalar f60 = r(sum)
display "DE_ss = " %20.6f f60
* f61 = DE_sc; expected 481978.6666666667
quietly summarize value if role == "DE_sc"
scalar f61 = r(mean)
display "DE_sc = " %20.6f f61
* f62 = DE_spc; expected 3.1654799382545282
scalar f62 = f60/f61
display "DE_spc = " %20.6f f62
* f63 = DE_w_over_s; expected 5.103603326410799
scalar f63 = (f59/f62-1)*100
display "DE_w_over_s = " %20.6f f63
* f64 = FL_ws; expected 30542733.99
quietly summarize value if role == "FL_ws"
scalar f64 = r(sum)
display "FL_ws = " %20.6f f64
* f65 = FL_wc; expected 10553480.333333334
quietly summarize value if role == "FL_wc"
scalar f65 = r(mean)
display "FL_wc = " %20.6f f65
* f66 = FL_wpc; expected 2.8940911457929466
scalar f66 = f64/f65
display "FL_wpc = " %20.6f f66
* f67 = FL_ss; expected 44687342.78
quietly summarize value if role == "FL_ss"
scalar f67 = r(sum)
display "FL_ss = " %20.6f f67
* f68 = FL_sc; expected 10653067.0
quietly summarize value if role == "FL_sc"
scalar f68 = r(mean)
display "FL_sc = " %20.6f f68
* f69 = FL_spc; expected 4.194786607462433
scalar f69 = f67/f68
display "FL_spc = " %20.6f f69
* f70 = FL_w_over_s; expected -31.007428586607432
scalar f70 = (f66/f69-1)*100
display "FL_w_over_s = " %20.6f f70
* f71 = GA_ws; expected 17102349.38
quietly summarize value if role == "GA_ws"
scalar f71 = r(sum)
display "GA_ws = " %20.6f f71
* f72 = GA_wc; expected 4841908.0
quietly summarize value if role == "GA_wc"
scalar f72 = r(mean)
display "GA_wc = " %20.6f f72
* f73 = GA_wpc; expected 3.5321508339274517
scalar f73 = f71/f72
display "GA_wpc = " %20.6f f73
* f74 = GA_ss; expected 19408703.47
quietly summarize value if role == "GA_ss"
scalar f74 = r(sum)
display "GA_ss = " %20.6f f74
* f75 = GA_sc; expected 4880269.333333333
quietly summarize value if role == "GA_sc"
scalar f75 = r(mean)
display "GA_sc = " %20.6f f75
* f76 = GA_spc; expected 3.976973839831791
scalar f76 = f74/f75
display "GA_spc = " %20.6f f76
* f77 = GA_w_over_s; expected -11.18496182824158
scalar f77 = (f73/f76-1)*100
display "GA_w_over_s = " %20.6f f77
* f78 = HI_ws; expected 657062.86
quietly summarize value if role == "HI_ws"
scalar f78 = r(sum)
display "HI_ws = " %20.6f f78
* f79 = HI_wc; expected 447457.3333333333
quietly summarize value if role == "HI_wc"
scalar f79 = r(mean)
display "HI_wc = " %20.6f f79
* f80 = HI_wpc; expected 1.4684369012464504
scalar f80 = f78/f79
display "HI_wpc = " %20.6f f80
* f81 = HI_ss; expected 722410.15
quietly summarize value if role == "HI_ss"
scalar f81 = r(sum)
display "HI_ss = " %20.6f f81
* f82 = HI_sc; expected 448469.6666666667
quietly summarize value if role == "HI_sc"
scalar f82 = r(mean)
display "HI_sc = " %20.6f f82
* f83 = HI_spc; expected 1.6108339174184207
scalar f83 = f81/f82
display "HI_spc = " %20.6f f83
* f84 = HI_w_over_s; expected -8.839956412153327
scalar f84 = (f80/f83-1)*100
display "HI_w_over_s = " %20.6f f84
* f85 = IA_ws; expected 4457227.03
quietly summarize value if role == "IA_ws"
scalar f85 = r(sum)
display "IA_ws = " %20.6f f85
* f86 = IA_wc; expected 1457284.3333333333
quietly summarize value if role == "IA_wc"
scalar f86 = r(mean)
display "IA_wc = " %20.6f f86
* f87 = IA_wpc; expected 3.0585843325473205
scalar f87 = f85/f86
display "IA_wpc = " %20.6f f87
* f88 = IA_ss; expected 4358216.67
quietly summarize value if role == "IA_ss"
scalar f88 = r(sum)
display "IA_ss = " %20.6f f88
* f89 = IA_sc; expected 1455503.3333333333
quietly summarize value if role == "IA_sc"
scalar f89 = r(mean)
display "IA_sc = " %20.6f f89
* f90 = IA_spc; expected 2.9943020879375064
scalar f90 = f88/f89
display "IA_spc = " %20.6f f90
* f91 = IA_w_over_s; expected 2.1468189488553557
scalar f91 = (f87/f90-1)*100
display "IA_w_over_s = " %20.6f f91
* f92 = ID_ws; expected 3147260.67
quietly summarize value if role == "ID_ws"
scalar f92 = r(sum)
display "ID_ws = " %20.6f f92
* f93 = ID_wc; expected 879327.3333333334
quietly summarize value if role == "ID_wc"
scalar f93 = r(mean)
display "ID_wc = " %20.6f f93
* f94 = ID_wpc; expected 3.5791684742352294
scalar f94 = f92/f93
display "ID_wpc = " %20.6f f94
* f95 = ID_ss; expected 2574468.26
quietly summarize value if role == "ID_ss"
scalar f95 = r(sum)
display "ID_ss = " %20.6f f95
* f96 = ID_sc; expected 888030.6666666666
quietly summarize value if role == "ID_sc"
scalar f96 = r(mean)
display "ID_sc = " %20.6f f96
* f97 = ID_spc; expected 2.8990758502334004
scalar f97 = f95/f96
display "ID_spc = " %20.6f f97
* f98 = ID_w_over_s; expected 23.458945510069217
scalar f98 = (f94/f97-1)*100
display "ID_w_over_s = " %20.6f f98
* f99 = IL_ws; expected 12053554.11
quietly summarize value if role == "IL_ws"
scalar f99 = r(sum)
display "IL_ws = " %20.6f f99
* f100 = IL_wc; expected 5401570.333333333
quietly summarize value if role == "IL_wc"
scalar f100 = r(mean)
display "IL_wc = " %20.6f f100
* f101 = IL_wpc; expected 2.231490726986739
scalar f101 = f99/f100
display "IL_wpc = " %20.6f f101
* f102 = IL_ss; expected 15406141.870000001
quietly summarize value if role == "IL_ss"
scalar f102 = r(sum)
display "IL_ss = " %20.6f f102
* f103 = IL_sc; expected 5426011.0
quietly summarize value if role == "IL_sc"
scalar f103 = r(mean)
display "IL_sc = " %20.6f f103
* f104 = IL_spc; expected 2.8393126866126885
scalar f104 = f102/f103
display "IL_spc = " %20.6f f104
* f105 = IL_w_over_s; expected -21.40736251036457
scalar f105 = (f101/f104-1)*100
display "IL_w_over_s = " %20.6f f105
* f106 = IN_ws; expected 10209949.8
quietly summarize value if role == "IN_ws"
scalar f106 = r(sum)
display "IN_ws = " %20.6f f106
* f107 = IN_wc; expected 3072251.0
quietly summarize value if role == "IN_wc"
scalar f107 = r(mean)
display "IN_wc = " %20.6f f107
* f108 = IN_wpc; expected 3.32327983618526
scalar f108 = f106/f107
display "IN_wpc = " %20.6f f108
* f109 = IN_ss; expected 10327126.26
quietly summarize value if role == "IN_ss"
scalar f109 = r(sum)
display "IN_ss = " %20.6f f109
* f110 = IN_sc; expected 3084687.0
quietly summarize value if role == "IN_sc"
scalar f110 = r(mean)
display "IN_sc = " %20.6f f110
* f111 = IN_spc; expected 3.347868441757624
scalar f111 = f109/f110
display "IN_spc = " %20.6f f111
* f112 = IN_w_over_s; expected -0.734455549855928
scalar f112 = (f108/f111-1)*100
display "IN_w_over_s = " %20.6f f112
* f113 = KS_ws; expected 3641661.2800000003
quietly summarize value if role == "KS_ws"
scalar f113 = r(sum)
display "KS_ws = " %20.6f f113
* f114 = KS_wc; expected 1320529.0
quietly summarize value if role == "KS_wc"
scalar f114 = r(mean)
display "KS_wc = " %20.6f f114
* f115 = KS_wpc; expected 2.757729122192697
scalar f115 = f113/f114
display "KS_wpc = " %20.6f f115
* f116 = KS_ss; expected 4686544.0
quietly summarize value if role == "KS_ss"
scalar f116 = r(sum)
display "KS_ss = " %20.6f f116
* f117 = KS_sc; expected 1327663.6666666667
quietly summarize value if role == "KS_sc"
scalar f117 = r(mean)
display "KS_sc = " %20.6f f117
* f118 = KS_spc; expected 3.5299180942161303
scalar f118 = f116/f117
display "KS_spc = " %20.6f f118
* f119 = KS_w_over_s; expected -21.875549273754725
scalar f119 = (f115/f118-1)*100
display "KS_w_over_s = " %20.6f f119
* f120 = KY_ws; expected 8143148.76
quietly summarize value if role == "KY_ws"
scalar f120 = r(sum)
display "KY_ws = " %20.6f f120
* f121 = KY_wc; expected 2083365.6666666667
quietly summarize value if role == "KY_wc"
scalar f121 = r(mean)
display "KY_wc = " %20.6f f121
* f122 = KY_wpc; expected 3.9086507425404755
scalar f122 = f120/f121
display "KY_wpc = " %20.6f f122
* f123 = KY_ss; expected 8017962.25
quietly summarize value if role == "KY_ss"
scalar f123 = r(sum)
display "KY_ss = " %20.6f f123
* f124 = KY_sc; expected 2089747.6666666667
quietly summarize value if role == "KY_sc"
scalar f124 = r(mean)
display "KY_sc = " %20.6f f124
* f125 = KY_spc; expected 3.836808806103065
scalar f125 = f123/f124
display "KY_spc = " %20.6f f125
* f126 = KY_w_over_s; expected 1.87243983393528
scalar f126 = (f122/f125-1)*100
display "KY_w_over_s = " %20.6f f126
* f127 = LA_ws; expected 7732394.800000001
quietly summarize value if role == "LA_ws"
scalar f127 = r(sum)
display "LA_ws = " %20.6f f127
* f128 = LA_wc; expected 2149529.6666666665
quietly summarize value if role == "LA_wc"
scalar f128 = r(mean)
display "LA_wc = " %20.6f f128
* f129 = LA_wpc; expected 3.5972496308882462
scalar f129 = f127/f128
display "LA_wpc = " %20.6f f129
* f130 = LA_ss; expected 10082577.58
quietly summarize value if role == "LA_ss"
scalar f130 = r(sum)
display "LA_ss = " %20.6f f130
* f131 = LA_sc; expected 2159581.3333333335
quietly summarize value if role == "LA_sc"
scalar f131 = r(mean)
display "LA_sc = " %20.6f f131
* f132 = LA_spc; expected 4.668764924189009
scalar f132 = f130/f131
display "LA_spc = " %20.6f f132
* f133 = LA_w_over_s; expected -22.95072274359351
scalar f133 = (f129/f132-1)*100
display "LA_w_over_s = " %20.6f f133
* f134 = MA_ws; expected 5668768.91
quietly summarize value if role == "MA_ws"
scalar f134 = r(sum)
display "MA_ws = " %20.6f f134
* f135 = MA_wc; expected 2944245.3333333335
quietly summarize value if role == "MA_wc"
scalar f135 = r(mean)
display "MA_wc = " %20.6f f135
* f136 = MA_wpc; expected 1.9253724700930719
scalar f136 = f134/f135
display "MA_wpc = " %20.6f f136
* f137 = MA_ss; expected 6011425.68
quietly summarize value if role == "MA_ss"
scalar f137 = r(sum)
display "MA_ss = " %20.6f f137
* f138 = MA_sc; expected 2918410.6666666665
quietly summarize value if role == "MA_sc"
scalar f138 = r(mean)
display "MA_sc = " %20.6f f138
* f139 = MA_spc; expected 2.0598285733604773
scalar f139 = f137/f138
display "MA_spc = " %20.6f f139
* f140 = MA_w_over_s; expected -6.527538505209152
scalar f140 = (f136/f139-1)*100
display "MA_w_over_s = " %20.6f f140
* f141 = MD_ws; expected 8837788.65
quietly summarize value if role == "MD_ws"
scalar f141 = r(sum)
display "MD_ws = " %20.6f f141
* f142 = MD_wc; expected 2462326.6666666665
quietly summarize value if role == "MD_wc"
scalar f142 = r(mean)
display "MD_wc = " %20.6f f142
* f143 = MD_wpc; expected 3.589202346561112
scalar f143 = f141/f142
display "MD_wpc = " %20.6f f143
* f144 = MD_ss; expected 7793146.960000001
quietly summarize value if role == "MD_ss"
scalar f144 = r(sum)
display "MD_ss = " %20.6f f144
* f145 = MD_sc; expected 2471062.3333333335
quietly summarize value if role == "MD_sc"
scalar f145 = r(mean)
display "MD_sc = " %20.6f f145
* f146 = MD_spc; expected 3.1537638103557892
scalar f146 = f144/f145
display "MD_spc = " %20.6f f146
* f147 = MD_w_over_s; expected 13.806948217729698
scalar f147 = (f143/f146-1)*100
display "MD_w_over_s = " %20.6f f147
* f148 = ME_ws; expected 1365680.8599999999
quietly summarize value if role == "ME_ws"
scalar f148 = r(sum)
display "ME_ws = " %20.6f f148
* f149 = ME_wc; expected 749162.0
quietly summarize value if role == "ME_wc"
scalar f149 = r(mean)
display "ME_wc = " %20.6f f149
* f150 = ME_wpc; expected 1.8229446501557738
scalar f150 = f148/f149
display "ME_wpc = " %20.6f f150
* f151 = ME_ss; expected 1135540.13
quietly summarize value if role == "ME_ss"
scalar f151 = r(sum)
display "ME_ss = " %20.6f f151
* f152 = ME_sc; expected 758235.3333333334
quietly summarize value if role == "ME_sc"
scalar f152 = r(mean)
display "ME_sc = " %20.6f f152
* f153 = ME_spc; expected 1.4976090932190795
scalar f153 = f151/f152
display "ME_spc = " %20.6f f153
* f154 = ME_w_over_s; expected 21.72366329837063
scalar f154 = (f150/f153-1)*100
display "ME_w_over_s = " %20.6f f154
* f155 = MI_ws; expected 9118118.4
quietly summarize value if role == "MI_ws"
scalar f155 = r(sum)
display "MI_ws = " %20.6f f155
* f156 = MI_wc; expected 4533525.333333333
quietly summarize value if role == "MI_wc"
scalar f156 = r(mean)
display "MI_wc = " %20.6f f156
* f157 = MI_wpc; expected 2.0112644640932857
scalar f157 = f155/f156
display "MI_wpc = " %20.6f f157
* f158 = MI_ss; expected 10784774.690000001
quietly summarize value if role == "MI_ss"
scalar f158 = r(sum)
display "MI_ss = " %20.6f f158
* f159 = MI_sc; expected 4535812.0
quietly summarize value if role == "MI_sc"
scalar f159 = r(mean)
display "MI_sc = " %20.6f f159
* f160 = MI_spc; expected 2.3776943775447488
scalar f160 = f158/f159
display "MI_spc = " %20.6f f160
* f161 = MI_w_over_s; expected -15.411144380542519
scalar f161 = (f157/f160-1)*100
display "MI_w_over_s = " %20.6f f161
* f162 = MN_ws; expected 6653463.58
quietly summarize value if role == "MN_ws"
scalar f162 = r(sum)
display "MN_ws = " %20.6f f162
* f163 = MN_wc; expected 2594557.0
quietly summarize value if role == "MN_wc"
scalar f163 = r(mean)
display "MN_wc = " %20.6f f163
* f164 = MN_wpc; expected 2.5643929117764612
scalar f164 = f162/f163
display "MN_wpc = " %20.6f f164
* f165 = MN_ss; expected 6363968.08
quietly summarize value if role == "MN_ss"
scalar f165 = r(sum)
display "MN_ss = " %20.6f f165
* f166 = MN_sc; expected 2606662.3333333335
quietly summarize value if role == "MN_sc"
scalar f166 = r(mean)
display "MN_sc = " %20.6f f166
* f167 = MN_spc; expected 2.4414240381729533
scalar f167 = f165/f166
display "MN_spc = " %20.6f f167
* f168 = MN_w_over_s; expected 5.036768364725863
scalar f168 = (f164/f167-1)*100
display "MN_w_over_s = " %20.6f f168
* f169 = MO_ws; expected 10851642.02
quietly summarize value if role == "MO_ws"
scalar f169 = r(sum)
display "MO_ws = " %20.6f f169
* f170 = MO_wc; expected 2951743.6666666665
quietly summarize value if role == "MO_wc"
scalar f170 = r(mean)
display "MO_wc = " %20.6f f170
* f171 = MO_wpc; expected 3.6763497259416495
scalar f171 = f169/f170
display "MO_wpc = " %20.6f f171
* f172 = MO_ss; expected 11126685.13
quietly summarize value if role == "MO_ss"
scalar f172 = r(sum)
display "MO_ss = " %20.6f f172
* f173 = MO_sc; expected 2954114.6666666665
quietly summarize value if role == "MO_sc"
scalar f173 = r(mean)
display "MO_sc = " %20.6f f173
* f174 = MO_spc; expected 3.7665041426963346
scalar f174 = f172/f173
display "MO_spc = " %20.6f f174
* f175 = MO_w_over_s; expected -2.3935833690639785
scalar f175 = (f171/f174-1)*100
display "MO_w_over_s = " %20.6f f175
* f176 = MS_ws; expected 4943424.82
quietly summarize value if role == "MS_ws"
scalar f176 = r(sum)
display "MS_ws = " %20.6f f176
* f177 = MS_wc; expected 1341904.0
quietly summarize value if role == "MS_wc"
scalar f177 = r(mean)
display "MS_wc = " %20.6f f177
* f178 = MS_wpc; expected 3.6838885792128204
scalar f178 = f176/f177
display "MS_wpc = " %20.6f f178
* f179 = MS_ss; expected 5938073.13
quietly summarize value if role == "MS_ss"
scalar f179 = r(sum)
display "MS_ss = " %20.6f f179
* f180 = MS_sc; expected 1350272.0
quietly summarize value if role == "MS_sc"
scalar f180 = r(mean)
display "MS_sc = " %20.6f f180
* f181 = MS_spc; expected 4.397686636470281
scalar f181 = f179/f180
display "MS_spc = " %20.6f f181
* f182 = MS_w_over_s; expected -16.231216916137004
scalar f182 = (f178/f181-1)*100
display "MS_w_over_s = " %20.6f f182
* f183 = MT_ws; expected 1919803.35
quietly summarize value if role == "MT_ws"
scalar f183 = r(sum)
display "MT_ws = " %20.6f f183
* f184 = MT_wc; expected 562734.0
quietly summarize value if role == "MT_wc"
scalar f184 = r(mean)
display "MT_wc = " %20.6f f184
* f185 = MT_wpc; expected 3.411564522491977
scalar f185 = f183/f184
display "MT_wpc = " %20.6f f185
* f186 = MT_ss; expected 1310078.56
quietly summarize value if role == "MT_ss"
scalar f186 = r(sum)
display "MT_ss = " %20.6f f186
* f187 = MT_sc; expected 565906.3333333334
quietly summarize value if role == "MT_sc"
scalar f187 = r(mean)
display "MT_sc = " %20.6f f187
* f188 = MT_spc; expected 2.315009539270044
scalar f188 = f186/f187
display "MT_spc = " %20.6f f188
* f189 = MT_w_over_s; expected 47.36719070141251
scalar f189 = (f185/f188-1)*100
display "MT_w_over_s = " %20.6f f189
* f190 = NC_ws; expected 19066517.740000002
quietly summarize value if role == "NC_ws"
scalar f190 = r(sum)
display "NC_ws = " %20.6f f190
* f191 = NC_wc; expected 5116842.333333333
quietly summarize value if role == "NC_wc"
scalar f191 = r(mean)
display "NC_wc = " %20.6f f191
* f192 = NC_wpc; expected 3.726227328872814
scalar f192 = f190/f191
display "NC_wpc = " %20.6f f192
* f193 = NC_ss; expected 19100944.08
quietly summarize value if role == "NC_ss"
scalar f193 = r(sum)
display "NC_ss = " %20.6f f193
* f194 = NC_sc; expected 5171706.333333333
quietly summarize value if role == "NC_sc"
scalar f194 = r(mean)
display "NC_sc = " %20.6f f194
* f195 = NC_spc; expected 3.6933543493930014
scalar f195 = f193/f194
display "NC_spc = " %20.6f f195
* f196 = NC_w_over_s; expected 0.8900575566277658
scalar f196 = (f192/f195-1)*100
display "NC_w_over_s = " %20.6f f196
* f197 = ND_ws; expected 1815984.77
quietly summarize value if role == "ND_ws"
scalar f197 = r(sum)
display "ND_ws = " %20.6f f197
* f198 = ND_wc; expected 399343.6666666667
quietly summarize value if role == "ND_wc"
scalar f198 = r(mean)
display "ND_wc = " %20.6f f198
* f199 = ND_wpc; expected 4.547423489041602
scalar f199 = f197/f198
display "ND_wpc = " %20.6f f199
* f200 = ND_ss; expected 1067723.06
quietly summarize value if role == "ND_ss"
scalar f200 = r(sum)
display "ND_ss = " %20.6f f200
* f201 = ND_sc; expected 399911.0
quietly summarize value if role == "ND_sc"
scalar f201 = r(mean)
display "ND_sc = " %20.6f f201
* f202 = ND_spc; expected 2.6699017031289465
scalar f202 = f200/f201
display "ND_spc = " %20.6f f202
* f203 = ND_w_over_s; expected 70.32175692881597
scalar f203 = (f199/f202-1)*100
display "ND_w_over_s = " %20.6f f203
* f204 = NE_ws; expected 3208721.81
quietly summarize value if role == "NE_ws"
scalar f204 = r(sum)
display "NE_ws = " %20.6f f204
* f205 = NE_wc; expected 912140.3333333334
quietly summarize value if role == "NE_wc"
scalar f205 = r(mean)
display "NE_wc = " %20.6f f205
* f206 = NE_wpc; expected 3.5177940199991156
scalar f206 = f204/f205
display "NE_wpc = " %20.6f f206
* f207 = NE_ss; expected 3044590.48
quietly summarize value if role == "NE_ss"
scalar f207 = r(sum)
display "NE_ss = " %20.6f f207
* f208 = NE_sc; expected 915725.6666666666
quietly summarize value if role == "NE_sc"
scalar f208 = r(mean)
display "NE_sc = " %20.6f f208
* f209 = NE_spc; expected 3.324784475117548
scalar f209 = f207/f208
display "NE_spc = " %20.6f f209
* f210 = NE_w_over_s; expected 5.805174630898247
scalar f210 = (f206/f209-1)*100
display "NE_w_over_s = " %20.6f f210
* f211 = NH_ws; expected 1455935.29
quietly summarize value if role == "NH_ws"
scalar f211 = r(sum)
display "NH_ws = " %20.6f f211
* f212 = NH_wc; expected 655471.0
quietly summarize value if role == "NH_wc"
scalar f212 = r(mean)
display "NH_wc = " %20.6f f212
* f213 = NH_wpc; expected 2.2212047367465533
scalar f213 = f211/f212
display "NH_wpc = " %20.6f f213
* f214 = NH_ss; expected 1401971.62
quietly summarize value if role == "NH_ss"
scalar f214 = r(sum)
display "NH_ss = " %20.6f f214
* f215 = NH_sc; expected 658311.3333333334
quietly summarize value if role == "NH_sc"
scalar f215 = r(mean)
display "NH_sc = " %20.6f f215
* f216 = NH_spc; expected 2.1296483122980314
scalar f216 = f214/f215
display "NH_spc = " %20.6f f216
* f217 = NH_w_over_s; expected 4.299133519831089
scalar f217 = (f213/f216-1)*100
display "NH_w_over_s = " %20.6f f217
* f218 = NJ_ws; expected 7342695.22
quietly summarize value if role == "NJ_ws"
scalar f218 = r(sum)
display "NJ_ws = " %20.6f f218
* f219 = NJ_wc; expected 3750431.6666666665
quietly summarize value if role == "NJ_wc"
scalar f219 = r(mean)
display "NJ_wc = " %20.6f f219
* f220 = NJ_wpc; expected 1.9578266910608957
scalar f220 = f218/f219
display "NJ_wpc = " %20.6f f220
* f221 = NJ_ss; expected 10696373.04
quietly summarize value if role == "NJ_ss"
scalar f221 = r(sum)
display "NJ_ss = " %20.6f f221
* f222 = NJ_sc; expected 3769138.6666666665
quietly summarize value if role == "NJ_sc"
scalar f222 = r(mean)
display "NJ_sc = " %20.6f f222
* f223 = NJ_spc; expected 2.8378826002333333
scalar f223 = f221/f222
display "NJ_spc = " %20.6f f223
* f224 = NJ_w_over_s; expected -31.011004792801454
scalar f224 = (f220/f223-1)*100
display "NJ_w_over_s = " %20.6f f224
* f225 = NM_ws; expected 1797931.54
quietly summarize value if role == "NM_ws"
scalar f225 = r(sum)
display "NM_ws = " %20.6f f225
* f226 = NM_wc; expected 941556.6666666666
quietly summarize value if role == "NM_wc"
scalar f226 = r(mean)
display "NM_wc = " %20.6f f226
* f227 = NM_wpc; expected 1.9095308903340922
scalar f227 = f225/f226
display "NM_wpc = " %20.6f f227
* f228 = NM_ss; expected 2349470.9
quietly summarize value if role == "NM_ss"
scalar f228 = r(sum)
display "NM_ss = " %20.6f f228
* f229 = NM_sc; expected 945172.6666666666
quietly summarize value if role == "NM_sc"
scalar f229 = r(mean)
display "NM_sc = " %20.6f f229
* f230 = NM_spc; expected 2.4857584046371772
scalar f230 = f228/f229
display "NM_spc = " %20.6f f230
* f231 = NM_w_over_s; expected -23.18115522522759
scalar f231 = (f227/f230-1)*100
display "NM_w_over_s = " %20.6f f231
* f232 = NV_ws; expected 2663685.18
quietly summarize value if role == "NV_ws"
scalar f232 = r(sum)
display "NV_ws = " %20.6f f232
* f233 = NV_wc; expected 1324647.6666666667
quietly summarize value if role == "NV_wc"
scalar f233 = r(mean)
display "NV_wc = " %20.6f f233
* f234 = NV_wpc; expected 2.01086315027669
scalar f234 = f232/f233
display "NV_wpc = " %20.6f f234
* f235 = NV_ss; expected 5486764.3
quietly summarize value if role == "NV_ss"
scalar f235 = r(sum)
display "NV_ss = " %20.6f f235
* f236 = NV_sc; expected 1336436.3333333333
quietly summarize value if role == "NV_sc"
scalar f236 = r(mean)
display "NV_sc = " %20.6f f236
* f237 = NV_spc; expected 4.105518656706181
scalar f237 = f235/f236
display "NV_spc = " %20.6f f237
* f238 = NV_w_over_s; expected -51.020484415725775
scalar f238 = (f234/f237-1)*100
display "NV_w_over_s = " %20.6f f238
* f239 = NY_ws; expected 14043717.280000001
quietly summarize value if role == "NY_ws"
scalar f239 = r(sum)
display "NY_ws = " %20.6f f239
* f240 = NY_wc; expected 7443157.666666667
quietly summarize value if role == "NY_wc"
scalar f240 = r(mean)
display "NY_wc = " %20.6f f240
* f241 = NY_wpc; expected 1.8867956194040048
scalar f241 = f239/f240
display "NY_wpc = " %20.6f f241
* f242 = NY_ss; expected 16027221.52
quietly summarize value if role == "NY_ss"
scalar f242 = r(sum)
display "NY_ss = " %20.6f f242
* f243 = NY_sc; expected 7455144.0
quietly summarize value if role == "NY_sc"
scalar f243 = r(mean)
display "NY_sc = " %20.6f f243
* f244 = NY_spc; expected 2.1498205158746764
scalar f244 = f242/f243
display "NY_spc = " %20.6f f244
* f245 = NY_w_over_s; expected -12.234737482894342
scalar f245 = (f241/f244-1)*100
display "NY_w_over_s = " %20.6f f245
* f246 = OH_ws; expected 15603422.44
quietly summarize value if role == "OH_ws"
scalar f246 = r(sum)
display "OH_ws = " %20.6f f246
* f247 = OH_wc; expected 5149821.666666667
quietly summarize value if role == "OH_wc"
scalar f247 = r(mean)
display "OH_wc = " %20.6f f247
* f248 = OH_wpc; expected 3.0298956837663957
scalar f248 = f246/f247
display "OH_wpc = " %20.6f f248
* f249 = OH_ss; expected 16201669.61
quietly summarize value if role == "OH_ss"
scalar f249 = r(sum)
display "OH_ss = " %20.6f f249
* f250 = OH_sc; expected 5144679.666666667
quietly summarize value if role == "OH_sc"
scalar f250 = r(mean)
display "OH_sc = " %20.6f f250
* f251 = OH_spc; expected 3.149208631000608
scalar f251 = f249/f250
display "OH_spc = " %20.6f f251
* f252 = OH_w_over_s; expected -3.788664430158839
scalar f252 = (f248/f251-1)*100
display "OH_w_over_s = " %20.6f f252
* f253 = OK_ws; expected 6583997.83
quietly summarize value if role == "OK_ws"
scalar f253 = r(sum)
display "OK_ws = " %20.6f f253
* f254 = OK_wc; expected 1898705.6666666667
quietly summarize value if role == "OK_wc"
scalar f254 = r(mean)
display "OK_wc = " %20.6f f254
* f255 = OK_wpc; expected 3.46762425877137
scalar f255 = f253/f254
display "OK_wpc = " %20.6f f255
* f256 = OK_ss; expected 7798967.74
quietly summarize value if role == "OK_ss"
scalar f256 = r(sum)
display "OK_ss = " %20.6f f256
* f257 = OK_sc; expected 1894640.3333333333
quietly summarize value if role == "OK_sc"
scalar f257 = r(mean)
display "OK_sc = " %20.6f f257
* f258 = OK_spc; expected 4.1163315288864855
scalar f258 = f256/f257
display "OK_spc = " %20.6f f258
* f259 = OK_w_over_s; expected -15.759354307659423
scalar f259 = (f255/f258-1)*100
display "OK_w_over_s = " %20.6f f259
* f260 = OR_ws; expected 6361892.140000001
quietly summarize value if role == "OR_ws"
scalar f260 = r(sum)
display "OR_ws = " %20.6f f260
* f261 = OR_wc; expected 1883241.0
quietly summarize value if role == "OR_wc"
scalar f261 = r(mean)
display "OR_wc = " %20.6f f261
* f262 = OR_wpc; expected 3.3781614461452363
scalar f262 = f260/f261
display "OR_wpc = " %20.6f f262
* f263 = OR_ss; expected 4741569.91
quietly summarize value if role == "OR_ss"
scalar f263 = r(sum)
display "OR_ss = " %20.6f f263
* f264 = OR_sc; expected 1885477.0
quietly summarize value if role == "OR_sc"
scalar f264 = r(mean)
display "OR_sc = " %20.6f f264
* f265 = OR_spc; expected 2.514785335488049
scalar f265 = f263/f264
display "OR_spc = " %20.6f f265
* f266 = OR_w_over_s; expected 34.332000368915395
scalar f266 = (f262/f265-1)*100
display "OR_w_over_s = " %20.6f f266
* f267 = PA_ws; expected 16986819.7
quietly summarize value if role == "PA_ws"
scalar f267 = r(sum)
display "PA_ws = " %20.6f f267
* f268 = PA_wc; expected 5545503.0
quietly summarize value if role == "PA_wc"
scalar f268 = r(mean)
display "PA_wc = " %20.6f f268
* f269 = PA_wpc; expected 3.0631702300043835
scalar f269 = f267/f268
display "PA_wpc = " %20.6f f269
* f270 = PA_ss; expected 15516376.469999999
quietly summarize value if role == "PA_ss"
scalar f270 = r(sum)
display "PA_ss = " %20.6f f270
* f271 = PA_sc; expected 5579377.666666667
quietly summarize value if role == "PA_sc"
scalar f271 = r(mean)
display "PA_sc = " %20.6f f271
* f272 = PA_spc; expected 2.781022794477735
scalar f272 = f270/f271
display "PA_spc = " %20.6f f272
* f273 = PA_w_over_s; expected 10.145455696620242
scalar f273 = (f269/f272-1)*100
display "PA_w_over_s = " %20.6f f273
* f274 = RI_ws; expected 800791.74
quietly summarize value if role == "RI_ws"
scalar f274 = r(sum)
display "RI_ws = " %20.6f f274
* f275 = RI_wc; expected 462389.6666666667
quietly summarize value if role == "RI_wc"
scalar f275 = r(mean)
display "RI_wc = " %20.6f f275
* f276 = RI_wpc; expected 1.7318547487724998
scalar f276 = f274/f275
display "RI_wpc = " %20.6f f276
* f277 = RI_ss; expected 991854.0700000001
quietly summarize value if role == "RI_ss"
scalar f277 = r(sum)
display "RI_ss = " %20.6f f277
* f278 = RI_sc; expected 465076.6666666667
quietly summarize value if role == "RI_sc"
scalar f278 = r(mean)
display "RI_sc = " %20.6f f278
* f279 = RI_spc; expected 2.132667882714678
scalar f279 = f277/f278
display "RI_spc = " %20.6f f279
* f280 = RI_w_over_s; expected -18.793978058692485
scalar f280 = (f276/f279-1)*100
display "RI_w_over_s = " %20.6f f280
* f281 = SC_ws; expected 9448864.89
quietly summarize value if role == "SC_ws"
scalar f281 = r(sum)
display "SC_ws = " %20.6f f281
* f282 = SC_wc; expected 2603391.0
quietly summarize value if role == "SC_wc"
scalar f282 = r(mean)
display "SC_wc = " %20.6f f282
* f283 = SC_wpc; expected 3.6294451697804906
scalar f283 = f281/f282
display "SC_wpc = " %20.6f f283
* f284 = SC_ss; expected 10464757.08
quietly summarize value if role == "SC_ss"
scalar f284 = r(sum)
display "SC_ss = " %20.6f f284
* f285 = SC_sc; expected 2631561.3333333335
quietly summarize value if role == "SC_sc"
scalar f285 = r(mean)
display "SC_sc = " %20.6f f285
* f286 = SC_spc; expected 3.9766343073389634
scalar f286 = f284/f285
display "SC_spc = " %20.6f f286
* f287 = SC_w_over_s; expected -8.730728317605863
scalar f287 = (f283/f286-1)*100
display "SC_w_over_s = " %20.6f f287
* f288 = SD_ws; expected 1668411.1600000001
quietly summarize value if role == "SD_ws"
scalar f288 = r(sum)
display "SD_ws = " %20.6f f288
* f289 = SD_wc; expected 441260.3333333333
quietly summarize value if role == "SD_wc"
scalar f289 = r(mean)
display "SD_wc = " %20.6f f289
* f290 = SD_wpc; expected 3.7810132340621303
scalar f290 = f288/f289
display "SD_wpc = " %20.6f f290
* f291 = SD_ss; expected 1301634.43
quietly summarize value if role == "SD_ss"
scalar f291 = r(sum)
display "SD_ss = " %20.6f f291
* f292 = SD_sc; expected 446349.6666666667
quietly summarize value if role == "SD_sc"
scalar f292 = r(mean)
display "SD_sc = " %20.6f f292
* f293 = SD_spc; expected 2.9161765476842145
scalar f293 = f291/f292
display "SD_spc = " %20.6f f293
* f294 = SD_w_over_s; expected 29.65652703930759
scalar f294 = (f290/f293-1)*100
display "SD_w_over_s = " %20.6f f294
* f295 = TN_ws; expected 12962500.530000001
quietly summarize value if role == "TN_ws"
scalar f295 = r(sum)
display "TN_ws = " %20.6f f295
* f296 = TN_wc; expected 3177629.0
quietly summarize value if role == "TN_wc"
scalar f296 = r(mean)
display "TN_wc = " %20.6f f296
* f297 = TN_wpc; expected 4.0792995437793405
scalar f297 = f295/f296
display "TN_wpc = " %20.6f f297
* f298 = TN_ss; expected 13258509.86
quietly summarize value if role == "TN_ss"
scalar f298 = r(sum)
display "TN_ss = " %20.6f f298
* f299 = TN_sc; expected 3205722.3333333335
quietly summarize value if role == "TN_sc"
scalar f299 = r(mean)
display "TN_sc = " %20.6f f299
* f300 = TN_spc; expected 4.1358884149562956
scalar f300 = f298/f299
display "TN_spc = " %20.6f f300
* f301 = TN_w_over_s; expected -1.3682397951626846
scalar f301 = (f297/f300-1)*100
display "TN_w_over_s = " %20.6f f301
* f302 = TX_ws; expected 39272838.69
quietly summarize value if role == "TX_ws"
scalar f302 = r(sum)
display "TX_ws = " %20.6f f302
* f303 = TX_wc; expected 12654296.333333334
quietly summarize value if role == "TX_wc"
scalar f303 = r(mean)
display "TX_wc = " %20.6f f303
* f304 = TX_wpc; expected 3.103518177186146
scalar f304 = f302/f303
display "TX_wpc = " %20.6f f304
* f305 = TX_ss; expected 54801401.04
quietly summarize value if role == "TX_ss"
scalar f305 = r(sum)
display "TX_ss = " %20.6f f305
* f306 = TX_sc; expected 12827374.333333334
quietly summarize value if role == "TX_sc"
scalar f306 = r(mean)
display "TX_sc = " %20.6f f306
* f307 = TX_spc; expected 4.272222796024013
scalar f307 = f305/f306
display "TX_spc = " %20.6f f307
* f308 = TX_w_over_s; expected -27.35589117509353
scalar f308 = (f304/f307-1)*100
display "TX_w_over_s = " %20.6f f308
* f309 = UT_ws; expected 2805966.7800000003
quietly summarize value if role == "UT_ws"
scalar f309 = r(sum)
display "UT_ws = " %20.6f f309
* f310 = UT_wc; expected 1292853.6666666667
quietly summarize value if role == "UT_wc"
scalar f310 = r(mean)
display "UT_wc = " %20.6f f310
* f311 = UT_wpc; expected 2.170366880912792
scalar f311 = f309/f310
display "UT_wpc = " %20.6f f311
* f312 = UT_ss; expected 4017299.84
quietly summarize value if role == "UT_ss"
scalar f312 = r(sum)
display "UT_ss = " %20.6f f312
* f313 = UT_sc; expected 1306144.0
quietly summarize value if role == "UT_sc"
scalar f313 = r(mean)
display "UT_sc = " %20.6f f313
* f314 = UT_spc; expected 3.0756944410417226
scalar f314 = f312/f313
display "UT_spc = " %20.6f f314
* f315 = UT_w_over_s; expected -29.4348992555418
scalar f315 = (f311/f314-1)*100
display "UT_w_over_s = " %20.6f f315
* f316 = VA_ws; expected 14991350.07
quietly summarize value if role == "VA_ws"
scalar f316 = r(sum)
display "VA_ws = " %20.6f f316
* f317 = VA_wc; expected 3670269.3333333335
quietly summarize value if role == "VA_wc"
scalar f317 = r(mean)
display "VA_wc = " %20.6f f317
* f318 = VA_wpc; expected 4.084536776047679
scalar f318 = f316/f317
display "VA_wpc = " %20.6f f318
* f319 = VA_ss; expected 13210065.05
quietly summarize value if role == "VA_ss"
scalar f319 = r(sum)
display "VA_ss = " %20.6f f319
* f320 = VA_sc; expected 3686647.3333333335
quietly summarize value if role == "VA_sc"
scalar f320 = r(mean)
display "VA_sc = " %20.6f f320
* f321 = VA_spc; expected 3.5832190756515723
scalar f321 = f319/f320
display "VA_spc = " %20.6f f321
* f322 = VA_w_over_s; expected 13.990707512209477
scalar f322 = (f318/f321-1)*100
display "VA_w_over_s = " %20.6f f322
* f323 = VT_ws; expected 683714.7
quietly summarize value if role == "VT_ws"
scalar f323 = r(sum)
display "VT_ws = " %20.6f f323
* f324 = VT_wc; expected 316321.6666666667
quietly summarize value if role == "VT_wc"
scalar f324 = r(mean)
display "VT_wc = " %20.6f f324
* f325 = VT_wpc; expected 2.161453899775018
scalar f325 = f323/f324
display "VT_wpc = " %20.6f f325
* f326 = VT_ss; expected 561055.85
quietly summarize value if role == "VT_ss"
scalar f326 = r(sum)
display "VT_ss = " %20.6f f326
* f327 = VT_sc; expected 314697.6666666667
quietly summarize value if role == "VT_sc"
scalar f327 = r(mean)
display "VT_sc = " %20.6f f327
* f328 = VT_spc; expected 1.7828408324179925
scalar f328 = f326/f327
display "VT_spc = " %20.6f f328
* f329 = VT_w_over_s; expected 21.236504149589642
scalar f329 = (f325/f328-1)*100
display "VT_w_over_s = " %20.6f f329
* f330 = WA_ws; expected 12984492.11
quietly summarize value if role == "WA_ws"
scalar f330 = r(sum)
display "WA_ws = " %20.6f f330
* f331 = WA_wc; expected 3392732.6666666665
quietly summarize value if role == "WA_wc"
scalar f331 = r(mean)
display "WA_wc = " %20.6f f331
* f332 = WA_wpc; expected 3.8271486101960286
scalar f332 = f330/f331
display "WA_wpc = " %20.6f f332
* f333 = WA_ss; expected 8342083.35
quietly summarize value if role == "WA_ss"
scalar f333 = r(sum)
display "WA_ss = " %20.6f f333
* f334 = WA_sc; expected 3405980.6666666665
quietly summarize value if role == "WA_sc"
scalar f334 = r(mean)
display "WA_sc = " %20.6f f334
* f335 = WA_spc; expected 2.4492456553384234
scalar f335 = f333/f334
display "WA_spc = " %20.6f f335
* f336 = WA_w_over_s; expected 56.25825861339393
scalar f336 = (f332/f335-1)*100
display "WA_w_over_s = " %20.6f f336
* f337 = WI_ws; expected 6348230.09
quietly summarize value if role == "WI_ws"
scalar f337 = r(sum)
display "WI_ws = " %20.6f f337
* f338 = WI_wc; expected 2864222.3333333335
quietly summarize value if role == "WI_wc"
scalar f338 = r(mean)
display "WI_wc = " %20.6f f338
* f339 = WI_wpc; expected 2.216388726573484
scalar f339 = f337/f338
display "WI_wpc = " %20.6f f339
* f340 = WI_ss; expected 6594171.12
quietly summarize value if role == "WI_ss"
scalar f340 = r(sum)
display "WI_ss = " %20.6f f340
* f341 = WI_sc; expected 2861912.6666666665
quietly summarize value if role == "WI_sc"
scalar f341 = r(mean)
display "WI_sc = " %20.6f f341
* f342 = WI_spc; expected 2.3041133284057818
scalar f342 = f340/f341
display "WI_spc = " %20.6f f342
* f343 = WI_w_over_s; expected -3.8073041265289986
scalar f343 = (f339/f342-1)*100
display "WI_w_over_s = " %20.6f f343
* f344 = WV_ws; expected 3855322.42
quietly summarize value if role == "WV_ws"
scalar f344 = r(sum)
display "WV_ws = " %20.6f f344
* f345 = WV_wc; expected 867980.0
quietly summarize value if role == "WV_wc"
scalar f345 = r(mean)
display "WV_wc = " %20.6f f345
* f346 = WV_wpc; expected 4.4417180349777645
scalar f346 = f344/f345
display "WV_wpc = " %20.6f f346
* f347 = WV_ss; expected 2852189.73
quietly summarize value if role == "WV_ss"
scalar f347 = r(sum)
display "WV_ss = " %20.6f f347
* f348 = WV_sc; expected 865688.6666666666
quietly summarize value if role == "WV_sc"
scalar f348 = r(mean)
display "WV_sc = " %20.6f f348
* f349 = WV_spc; expected 3.2947060991133843
scalar f349 = f347/f348
display "WV_spc = " %20.6f f349
* f350 = WV_w_over_s; expected 34.81378615752844
scalar f350 = (f346/f349-1)*100
display "WV_w_over_s = " %20.6f f350
* f351 = WY_ws; expected 986990.5700000001
quietly summarize value if role == "WY_ws"
scalar f351 = r(sum)
display "WY_ws = " %20.6f f351
* f352 = WY_wc; expected 290282.0
quietly summarize value if role == "WY_wc"
scalar f352 = r(mean)
display "WY_wc = " %20.6f f352
* f353 = WY_wpc; expected 3.4001094452980207
scalar f353 = f351/f352
display "WY_wpc = " %20.6f f353
* f354 = WY_ss; expected 656727.22
quietly summarize value if role == "WY_ss"
scalar f354 = r(sum)
display "WY_ss = " %20.6f f354
* f355 = WY_sc; expected 292470.6666666667
quietly summarize value if role == "WY_sc"
scalar f355 = r(mean)
display "WY_sc = " %20.6f f355
* f356 = WY_spc; expected 2.245446449330531
scalar f356 = f354/f355
display "WY_spc = " %20.6f f356
* f357 = WY_w_over_s; expected 51.422424093513655
scalar f357 = (f353/f356-1)*100
display "WY_w_over_s = " %20.6f f357
* f358 = US_ws; expected 405815573.41999996
quietly summarize value if role == "US_ws"
scalar f358 = r(sum)
display "US_ws = " %20.6f f358
* f359 = US_wc; expected 143943762.0
quietly summarize value if role == "US_wc"
scalar f359 = r(mean)
display "US_wc = " %20.6f f359
* f360 = US_wpc; expected 2.8192647446577084
scalar f360 = f358/f359
display "US_wpc = " %20.6f f360
* f361 = US_ss; expected 460026292.32
quietly summarize value if role == "US_ss"
scalar f361 = r(sum)
display "US_ss = " %20.6f f361
* f362 = US_sc; expected 144764404.0
quietly summarize value if role == "US_sc"
scalar f362 = r(mean)
display "US_sc = " %20.6f f362
* f363 = US_spc; expected 3.1777583412010593
scalar f363 = f361/f362
display "US_spc = " %20.6f f363
* f364 = US_w_over_s; expected -11.28133602531448
scalar f364 = (f360/f363-1)*100
display "US_w_over_s = " %20.6f f364
