* Reprint the figures of question q166 of chain 920 from q166.csv (Stata; not run here).
* In which states does the average home use less electricity than ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q166.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_s15; expected 2044184.01
quietly summarize value if role == "AK_s15"
scalar f1 = r(sum)
display "AK_s15 = " %20.6f f1
* f2 = AK_c15; expected 282282.8333333333
quietly summarize value if role == "AK_c15"
scalar f2 = r(mean)
display "AK_c15 = " %20.6f f2
* f3 = AK_pc15; expected 7.2416164520572455
scalar f3 = f1/f2
display "AK_pc15 = " %20.6f f3
* f4 = AK_s25; expected 2039337.02
quietly summarize value if role == "AK_s25"
scalar f4 = r(sum)
display "AK_s25 = " %20.6f f4
* f5 = AK_c25; expected 301472.5833333333
quietly summarize value if role == "AK_c25"
scalar f5 = r(mean)
display "AK_c25 = " %20.6f f5
* f6 = AK_pc25; expected 6.764585347866072
scalar f6 = f4/f5
display "AK_pc25 = " %20.6f f6
* f7 = AK_pct; expected -6.587356667524902
scalar f7 = (f6/f3-1)*100
display "AK_pct = " %20.6f f7
* f8 = AL_s15; expected 31908530.01
quietly summarize value if role == "AL_s15"
scalar f8 = r(sum)
display "AL_s15 = " %20.6f f8
* f9 = AL_c15; expected 2182614.0833333335
quietly summarize value if role == "AL_c15"
scalar f9 = r(mean)
display "AL_c15 = " %20.6f f9
* f10 = AL_pc15; expected 14.619409933096662
scalar f10 = f8/f9
display "AL_pc15 = " %20.6f f10
* f11 = AL_s25; expected 33304290.0
quietly summarize value if role == "AL_s25"
scalar f11 = r(sum)
display "AL_s25 = " %20.6f f11
* f12 = AL_c25; expected 2422978.9166666665
quietly summarize value if role == "AL_c25"
scalar f12 = r(mean)
display "AL_c25 = " %20.6f f12
* f13 = AL_pc25; expected 13.745183571723885
scalar f13 = f11/f12
display "AL_pc25 = " %20.6f f13
* f14 = AL_pct; expected -5.979901824858402
scalar f14 = (f13/f10-1)*100
display "AL_pct = " %20.6f f14
* f15 = AR_s15; expected 18273389.0
quietly summarize value if role == "AR_s15"
scalar f15 = r(sum)
display "AR_s15 = " %20.6f f15
* f16 = AR_c15; expected 1356658.0
quietly summarize value if role == "AR_c15"
scalar f16 = r(mean)
display "AR_c15 = " %20.6f f16
* f17 = AR_pc15; expected 13.469414546628553
scalar f17 = f15/f16
display "AR_pc15 = " %20.6f f17
* f18 = AR_s25; expected 19246458.01
quietly summarize value if role == "AR_s25"
scalar f18 = r(sum)
display "AR_s25 = " %20.6f f18
* f19 = AR_c25; expected 1491029.0833333333
quietly summarize value if role == "AR_c25"
scalar f19 = r(mean)
display "AR_c25 = " %20.6f f19
* f20 = AR_pc25; expected 12.908170756114808
scalar f20 = f18/f19
display "AR_pc25 = " %20.6f f20
* f21 = AR_pct; expected -4.166801671823417
scalar f21 = (f20/f17-1)*100
display "AR_pct = " %20.6f f21
* f22 = AZ_s15; expected 33167204.98
quietly summarize value if role == "AZ_s15"
scalar f22 = r(sum)
display "AZ_s15 = " %20.6f f22
* f23 = AZ_c15; expected 2689225.3333333335
quietly summarize value if role == "AZ_c15"
scalar f23 = r(mean)
display "AZ_c15 = " %20.6f f23
* f24 = AZ_pc15; expected 12.333367743077435
scalar f24 = f22/f23
display "AZ_pc15 = " %20.6f f24
* f25 = AZ_s25; expected 39595028.01
quietly summarize value if role == "AZ_s25"
scalar f25 = r(sum)
display "AZ_s25 = " %20.6f f25
* f26 = AZ_c25; expected 3203579.75
quietly summarize value if role == "AZ_c25"
scalar f26 = r(mean)
display "AZ_c25 = " %20.6f f26
* f27 = AZ_pc25; expected 12.35961989396393
scalar f27 = f25/f26
display "AZ_pc25 = " %20.6f f27
* f28 = AZ_pct; expected 0.21285468359792947
scalar f28 = (f27/f24-1)*100
display "AZ_pct = " %20.6f f28
* f29 = CA_s15; expected 89386373.01
quietly summarize value if role == "CA_s15"
scalar f29 = r(sum)
display "CA_s15 = " %20.6f f29
* f30 = CA_c15; expected 13380682.416666666
quietly summarize value if role == "CA_c15"
scalar f30 = r(mean)
display "CA_c15 = " %20.6f f30
* f31 = CA_pc15; expected 6.680255178813781
scalar f31 = f29/f30
display "CA_pc15 = " %20.6f f31
* f32 = CA_s25; expected 85113825.0
quietly summarize value if role == "CA_s25"
scalar f32 = r(sum)
display "CA_s25 = " %20.6f f32
* f33 = CA_c25; expected 14371584.333333334
quietly summarize value if role == "CA_c25"
scalar f33 = r(mean)
display "CA_c25 = " %20.6f f33
* f34 = CA_pc25; expected 5.9223689626611105
scalar f34 = f32/f33
display "CA_pc25 = " %20.6f f34
* f35 = CA_pct; expected -11.34516864799242
scalar f35 = (f34/f31-1)*100
display "CA_pct = " %20.6f f35
* f36 = CO_s15; expected 18384936.0
quietly summarize value if role == "CO_s15"
scalar f36 = r(sum)
display "CO_s15 = " %20.6f f36
* f37 = CO_c15; expected 2225723.0833333335
quietly summarize value if role == "CO_c15"
scalar f37 = r(mean)
display "CO_c15 = " %20.6f f37
* f38 = CO_pc15; expected 8.260208171299537
scalar f38 = f36/f37
display "CO_pc15 = " %20.6f f38
* f39 = CO_s25; expected 20548680.990000002
quietly summarize value if role == "CO_s25"
scalar f39 = r(sum)
display "CO_s25 = " %20.6f f39
* f40 = CO_c25; expected 2601457.3333333335
quietly summarize value if role == "CO_c25"
scalar f40 = r(mean)
display "CO_c25 = " %20.6f f40
* f41 = CO_pc25; expected 7.898911401199226
scalar f41 = f39/f40
display "CO_pc25 = " %20.6f f41
* f42 = CO_pct; expected -4.37394267320832
scalar f42 = (f41/f38-1)*100
display "CO_pct = " %20.6f f42
* f43 = CT_s15; expected 12892862.0
quietly summarize value if role == "CT_s15"
scalar f43 = r(sum)
display "CT_s15 = " %20.6f f43
* f44 = CT_c15; expected 1468956.5833333333
quietly summarize value if role == "CT_c15"
scalar f44 = r(mean)
display "CT_c15 = " %20.6f f44
* f45 = CT_pc15; expected 8.776884317944727
scalar f45 = f43/f44
display "CT_pc15 = " %20.6f f45
* f46 = CT_s25; expected 13367238.02
quietly summarize value if role == "CT_s25"
scalar f46 = r(sum)
display "CT_s25 = " %20.6f f46
* f47 = CT_c25; expected 1581524.1666666667
quietly summarize value if role == "CT_c25"
scalar f47 = r(mean)
display "CT_c25 = " %20.6f f47
* f48 = CT_pc25; expected 8.452123781436578
scalar f48 = f46/f47
display "CT_pc25 = " %20.6f f48
* f49 = CT_pct; expected -3.700180209099513
scalar f49 = (f48/f45-1)*100
display "CT_pct = " %20.6f f49
* f50 = DC_s15; expected 2497559.02
quietly summarize value if role == "DC_s15"
scalar f50 = r(sum)
display "DC_s15 = " %20.6f f50
* f51 = DC_c15; expected 247468.75
quietly summarize value if role == "DC_c15"
scalar f51 = r(mean)
display "DC_c15 = " %20.6f f51
* f52 = DC_pc15; expected 10.092421851243843
scalar f52 = f50/f51
display "DC_pc15 = " %20.6f f52
* f53 = DC_s25; expected 2489890.02
quietly summarize value if role == "DC_s25"
scalar f53 = r(sum)
display "DC_s25 = " %20.6f f53
* f54 = DC_c25; expected 324762.25
quietly summarize value if role == "DC_c25"
scalar f54 = r(mean)
display "DC_c25 = " %20.6f f54
* f55 = DC_pc25; expected 7.666808626926313
scalar f55 = f53/f54
display "DC_pc25 = " %20.6f f55
* f56 = DC_pct; expected -24.034005514925884
scalar f56 = (f55/f52-1)*100
display "DC_pct = " %20.6f f56
* f57 = DE_s15; expected 4848997.98
quietly summarize value if role == "DE_s15"
scalar f57 = r(sum)
display "DE_s15 = " %20.6f f57
* f58 = DE_c15; expected 413444.3333333333
quietly summarize value if role == "DE_c15"
scalar f58 = r(mean)
display "DE_c15 = " %20.6f f58
* f59 = DE_pc15; expected 11.728297110534028
scalar f59 = f57/f58
display "DE_pc15 = " %20.6f f59
* f60 = DE_s25; expected 5320069.01
quietly summarize value if role == "DE_s25"
scalar f60 = r(sum)
display "DE_s25 = " %20.6f f60
* f61 = DE_c25; expected 481800.8333333333
quietly summarize value if role == "DE_c25"
scalar f61 = r(mean)
display "DE_c25 = " %20.6f f61
* f62 = DE_pc25; expected 11.042050245519846
scalar f62 = f60/f61
display "DE_pc25 = " %20.6f f62
* f63 = DE_pct; expected -5.851206347746885
scalar f63 = (f62/f59-1)*100
display "DE_pct = " %20.6f f63
* f64 = FL_s15; expected 122759472.01
quietly summarize value if role == "FL_s15"
scalar f64 = r(sum)
display "FL_s15 = " %20.6f f64
* f65 = FL_c15; expected 8963967.333333334
quietly summarize value if role == "FL_c15"
scalar f65 = r(mean)
display "FL_c15 = " %20.6f f65
* f66 = FL_pc15; expected 13.69477012187535
scalar f66 = f64/f65
display "FL_pc15 = " %20.6f f66
* f67 = FL_s25; expected 141435638.99
quietly summarize value if role == "FL_s25"
scalar f67 = r(sum)
display "FL_s25 = " %20.6f f67
* f68 = FL_c25; expected 10682968.5
quietly summarize value if role == "FL_c25"
scalar f68 = r(mean)
display "FL_c25 = " %20.6f f68
* f69 = FL_pc25; expected 13.239357486638664
scalar f69 = f67/f68
display "FL_pc25 = " %20.6f f69
* f70 = FL_pct; expected -3.3254492859959295
scalar f70 = (f69/f66-1)*100
display "FL_pct = " %20.6f f70
* f71 = GA_s15; expected 56421650.0
quietly summarize value if role == "GA_s15"
scalar f71 = r(sum)
display "GA_s15 = " %20.6f f71
* f72 = GA_c15; expected 4191206.25
quietly summarize value if role == "GA_c15"
scalar f72 = r(mean)
display "GA_c15 = " %20.6f f72
* f73 = GA_pc15; expected 13.461912068870388
scalar f73 = f71/f72
display "GA_pc15 = " %20.6f f73
* f74 = GA_s25; expected 62917702.99
quietly summarize value if role == "GA_s25"
scalar f74 = r(sum)
display "GA_s25 = " %20.6f f74
* f75 = GA_c25; expected 4870225.583333333
quietly summarize value if role == "GA_c25"
scalar f75 = r(mean)
display "GA_c25 = " %20.6f f75
* f76 = GA_pc25; expected 12.918847785062388
scalar f76 = f74/f75
display "GA_pc25 = " %20.6f f76
* f77 = GA_pct; expected -4.034079861981821
scalar f77 = (f76/f73-1)*100
display "GA_pct = " %20.6f f77
* f78 = HI_s15; expected 2641336.02
quietly summarize value if role == "HI_s15"
scalar f78 = r(sum)
display "HI_s15 = " %20.6f f78
* f79 = HI_c15; expected 428339.6666666667
quietly summarize value if role == "HI_c15"
scalar f79 = r(mean)
display "HI_c15 = " %20.6f f79
* f80 = HI_pc15; expected 6.166452060241911
scalar f80 = f78/f79
display "HI_pc15 = " %20.6f f80
* f81 = HI_s25; expected 2772081.0
quietly summarize value if role == "HI_s25"
scalar f81 = r(sum)
display "HI_s25 = " %20.6f f81
* f82 = HI_c25; expected 448868.9166666667
quietly summarize value if role == "HI_c25"
scalar f82 = r(mean)
display "HI_c25 = " %20.6f f82
* f83 = HI_pc25; expected 6.175702743209923
scalar f83 = f81/f82
display "HI_pc25 = " %20.6f f83
* f84 = HI_pct; expected 0.15001629588036192
scalar f84 = (f83/f80-1)*100
display "HI_pct = " %20.6f f84
* f85 = IA_s15; expected 13786327.92
quietly summarize value if role == "IA_s15"
scalar f85 = r(sum)
display "IA_s15 = " %20.6f f85
* f86 = IA_c15; expected 1356597.9166666667
quietly summarize value if role == "IA_c15"
scalar f86 = r(mean)
display "IA_c15 = " %20.6f f86
* f87 = IA_pc15; expected 10.162427459622492
scalar f87 = f85/f86
display "IA_pc15 = " %20.6f f87
* f88 = IA_s25; expected 15089329.0
quietly summarize value if role == "IA_s25"
scalar f88 = r(sum)
display "IA_s25 = " %20.6f f88
* f89 = IA_c25; expected 1460587.1666666667
quietly summarize value if role == "IA_c25"
scalar f89 = r(mean)
display "IA_c25 = " %20.6f f89
* f90 = IA_pc25; expected 10.33100204107412
scalar f90 = f88/f89
display "IA_pc25 = " %20.6f f90
* f91 = IA_pct; expected 1.658802309993468
scalar f91 = (f90/f87-1)*100
display "IA_pct = " %20.6f f91
* f92 = ID_s15; expected 8054693.0200000005
quietly summarize value if role == "ID_s15"
scalar f92 = r(sum)
display "ID_s15 = " %20.6f f92
* f93 = ID_c15; expected 701447.5833333334
quietly summarize value if role == "ID_c15"
scalar f93 = r(mean)
display "ID_c15 = " %20.6f f93
* f94 = ID_pc15; expected 11.482957830895181
scalar f94 = f92/f93
display "ID_pc15 = " %20.6f f94
* f95 = ID_s25; expected 9936216.01
quietly summarize value if role == "ID_s25"
scalar f95 = r(sum)
display "ID_s25 = " %20.6f f95
* f96 = ID_c25; expected 887744.6666666666
quietly summarize value if role == "ID_c25"
scalar f96 = r(mean)
display "ID_c25 = " %20.6f f96
* f97 = ID_pc25; expected 11.192650750929134
scalar f97 = f95/f96
display "ID_pc25 = " %20.6f f97
* f98 = ID_pct; expected -2.5281559354417227
scalar f98 = (f97/f94-1)*100
display "ID_pct = " %20.6f f98
* f99 = IL_s15; expected 44645638.0
quietly summarize value if role == "IL_s15"
scalar f99 = r(sum)
display "IL_s15 = " %20.6f f99
* f100 = IL_c15; expected 5172652.666666667
quietly summarize value if role == "IL_c15"
scalar f100 = r(mean)
display "IL_c15 = " %20.6f f100
* f101 = IL_pc15; expected 8.6310914103518
scalar f101 = f99/f100
display "IL_pc15 = " %20.6f f101
* f102 = IL_s25; expected 46625606.0
quietly summarize value if role == "IL_s25"
scalar f102 = r(sum)
display "IL_s25 = " %20.6f f102
* f103 = IL_c25; expected 5423182.416666667
quietly summarize value if role == "IL_c25"
scalar f103 = r(mean)
display "IL_c25 = " %20.6f f103
* f104 = IL_pc25; expected 8.597462231163194
scalar f104 = f102/f103
display "IL_pc25 = " %20.6f f104
* f105 = IL_pct; expected -0.38962835161580056
scalar f105 = (f104/f101-1)*100
display "IL_pct = " %20.6f f105
* f106 = IN_s15; expected 32441693.009999998
quietly summarize value if role == "IN_s15"
scalar f106 = r(sum)
display "IN_s15 = " %20.6f f106
* f107 = IN_c15; expected 2804860.75
quietly summarize value if role == "IN_c15"
scalar f107 = r(mean)
display "IN_c15 = " %20.6f f107
* f108 = IN_pc15; expected 11.566240145789768
scalar f108 = f106/f107
display "IN_pc15 = " %20.6f f108
* f109 = IN_s25; expected 34713250.0
quietly summarize value if role == "IN_s25"
scalar f109 = r(sum)
display "IN_s25 = " %20.6f f109
* f110 = IN_c25; expected 3084068.5
quietly summarize value if role == "IN_c25"
scalar f110 = r(mean)
display "IN_c25 = " %20.6f f110
* f111 = IN_pc25; expected 11.255667635138455
scalar f111 = f109/f110
display "IN_pc25 = " %20.6f f111
* f112 = IN_pct; expected -2.6851639490155788
scalar f112 = (f111/f108-1)*100
display "IN_pct = " %20.6f f112
* f113 = KS_s15; expected 13241682.02
quietly summarize value if role == "KS_s15"
scalar f113 = r(sum)
display "KS_s15 = " %20.6f f113
* f114 = KS_c15; expected 1231825.25
quietly summarize value if role == "KS_c15"
scalar f114 = r(mean)
display "KS_c15 = " %20.6f f114
* f115 = KS_pc15; expected 10.749643279353139
scalar f115 = f113/f114
display "KS_pc15 = " %20.6f f115
* f116 = KS_s25; expected 13943811.98
quietly summarize value if role == "KS_s25"
scalar f116 = r(sum)
display "KS_s25 = " %20.6f f116
* f117 = KS_c25; expected 1326775.5
quietly summarize value if role == "KS_c25"
scalar f117 = r(mean)
display "KS_c25 = " %20.6f f117
* f118 = KS_pc25; expected 10.509548887509606
scalar f118 = f116/f117
display "KS_pc25 = " %20.6f f118
* f119 = KS_pct; expected -2.2335103184743077
scalar f119 = (f118/f115-1)*100
display "KS_pct = " %20.6f f119
* f120 = KY_s15; expected 26168093.0
quietly summarize value if role == "KY_s15"
scalar f120 = r(sum)
display "KY_s15 = " %20.6f f120
* f121 = KY_c15; expected 1947068.0
quietly summarize value if role == "KY_c15"
scalar f121 = r(mean)
display "KY_c15 = " %20.6f f121
* f122 = KY_pc15; expected 13.439742731121871
scalar f122 = f120/f121
display "KY_pc15 = " %20.6f f122
* f123 = KY_s25; expected 27428973.0
quietly summarize value if role == "KY_s25"
scalar f123 = r(sum)
display "KY_s25 = " %20.6f f123
* f124 = KY_c25; expected 2088932.3333333333
quietly summarize value if role == "KY_c25"
scalar f124 = r(mean)
display "KY_c25 = " %20.6f f124
* f125 = KY_pc25; expected 13.13061824086531
scalar f125 = f123/f124
display "KY_pc25 = " %20.6f f125
* f126 = KY_pct; expected -2.3000774377974875
scalar f126 = (f125/f122-1)*100
display "KY_pct = " %20.6f f126
* f127 = LA_s15; expected 31545313.009999998
quietly summarize value if role == "LA_s15"
scalar f127 = r(sum)
display "LA_s15 = " %20.6f f127
* f128 = LA_c15; expected 2043759.4166666667
quietly summarize value if role == "LA_c15"
scalar f128 = r(mean)
display "LA_c15 = " %20.6f f128
* f129 = LA_pc15; expected 15.434944422886042
scalar f129 = f127/f128
display "LA_pc15 = " %20.6f f129
* f130 = LA_s25; expected 31699833.03
quietly summarize value if role == "LA_s25"
scalar f130 = r(sum)
display "LA_s25 = " %20.6f f130
* f131 = LA_c25; expected 2156710.75
quietly summarize value if role == "LA_c25"
scalar f131 = r(mean)
display "LA_c25 = " %20.6f f131
* f132 = LA_pc25; expected 14.69823110493607
scalar f132 = f130/f131
display "LA_pc25 = " %20.6f f132
* f133 = LA_pct; expected -4.773022161697038
scalar f133 = (f132/f129-1)*100
display "LA_pct = " %20.6f f133
* f134 = MA_s15; expected 20175317.02
quietly summarize value if role == "MA_s15"
scalar f134 = r(sum)
display "MA_s15 = " %20.6f f134
* f135 = MA_c15; expected 2794918.0
quietly summarize value if role == "MA_c15"
scalar f135 = r(mean)
display "MA_c15 = " %20.6f f135
* f136 = MA_pc15; expected 7.218572072597478
scalar f136 = f134/f135
display "MA_pc15 = " %20.6f f136
* f137 = MA_s25; expected 20861216.0
quietly summarize value if role == "MA_s25"
scalar f137 = r(sum)
display "MA_s25 = " %20.6f f137
* f138 = MA_c25; expected 2919186.5833333335
quietly summarize value if role == "MA_c25"
scalar f138 = r(mean)
display "MA_c25 = " %20.6f f138
* f139 = MA_pc25; expected 7.146242764715365
scalar f139 = f137/f138
display "MA_pc25 = " %20.6f f139
* f140 = MA_pct; expected -1.001989135173753
scalar f140 = (f139/f136-1)*100
display "MA_pct = " %20.6f f140
* f141 = MD_s15; expected 27403336.009999998
quietly summarize value if role == "MD_s15"
scalar f141 = r(sum)
display "MD_s15 = " %20.6f f141
* f142 = MD_c15; expected 2255557.3333333335
quietly summarize value if role == "MD_c15"
scalar f142 = r(mean)
display "MD_c15 = " %20.6f f142
* f143 = MD_pc15; expected 12.149252694677678
scalar f143 = f141/f142
display "MD_pc15 = " %20.6f f143
* f144 = MD_s25; expected 28008354.01
quietly summarize value if role == "MD_s25"
scalar f144 = r(sum)
display "MD_s25 = " %20.6f f144
* f145 = MD_c25; expected 2471218.5
quietly summarize value if role == "MD_c25"
scalar f145 = r(mean)
display "MD_c25 = " %20.6f f145
* f146 = MD_pc25; expected 11.333823379033461
scalar f146 = f144/f145
display "MD_pc25 = " %20.6f f146
* f147 = MD_pct; expected -6.711765210064636
scalar f147 = (f146/f143-1)*100
display "MD_pct = " %20.6f f147
* f148 = ME_s15; expected 4662300.99
quietly summarize value if role == "ME_s15"
scalar f148 = r(sum)
display "ME_s15 = " %20.6f f148
* f149 = ME_c15; expected 699241.0
quietly summarize value if role == "ME_c15"
scalar f149 = r(mean)
display "ME_c15 = " %20.6f f149
* f150 = ME_pc15; expected 6.667659633802938
scalar f150 = f148/f149
display "ME_pc15 = " %20.6f f150
* f151 = ME_s25; expected 4793977.02
quietly summarize value if role == "ME_s25"
scalar f151 = r(sum)
display "ME_s25 = " %20.6f f151
* f152 = ME_c25; expected 749230.1666666666
quietly summarize value if role == "ME_c25"
scalar f152 = r(mean)
display "ME_c25 = " %20.6f f152
* f153 = ME_pc25; expected 6.398537102861804
scalar f153 = f151/f152
display "ME_pc25 = " %20.6f f153
* f154 = ME_pct; expected -4.036236786544523
scalar f154 = (f153/f150-1)*100
display "ME_pct = " %20.6f f154
* f155 = MI_s15; expected 33357875.99
quietly summarize value if role == "MI_s15"
scalar f155 = r(sum)
display "MI_s15 = " %20.6f f155
* f156 = MI_c15; expected 4282857.166666667
quietly summarize value if role == "MI_c15"
scalar f156 = r(mean)
display "MI_c15 = " %20.6f f156
* f157 = MI_pc15; expected 7.788696818942089
scalar f157 = f155/f156
display "MI_pc15 = " %20.6f f157
* f158 = MI_s25; expected 34574788.01
quietly summarize value if role == "MI_s25"
scalar f158 = r(sum)
display "MI_s25 = " %20.6f f158
* f159 = MI_c25; expected 4538578.916666667
quietly summarize value if role == "MI_c25"
scalar f159 = r(mean)
display "MI_c25 = " %20.6f f159
* f160 = MI_pc25; expected 7.6179766056361204
scalar f160 = f158/f159
display "MI_pc25 = " %20.6f f160
* f161 = MI_pct; expected -2.1918970178782304
scalar f161 = (f160/f157-1)*100
display "MI_pct = " %20.6f f161
* f162 = MN_s15; expected 21713969.96
quietly summarize value if role == "MN_s15"
scalar f162 = r(sum)
display "MN_s15 = " %20.6f f162
* f163 = MN_c15; expected 2374674.0833333335
quietly summarize value if role == "MN_c15"
scalar f163 = r(mean)
display "MN_c15 = " %20.6f f163
* f164 = MN_pc15; expected 9.143979004276693
scalar f164 = f162/f163
display "MN_pc15 = " %20.6f f164
* f165 = MN_s25; expected 23246776.0
quietly summarize value if role == "MN_s25"
scalar f165 = r(sum)
display "MN_s25 = " %20.6f f165
* f166 = MN_c25; expected 2605550.75
quietly summarize value if role == "MN_c25"
scalar f166 = r(mean)
display "MN_c25 = " %20.6f f166
* f167 = MN_pc25; expected 8.922020037414354
scalar f167 = f165/f166
display "MN_pc25 = " %20.6f f167
* f168 = MN_pct; expected -2.427378352012044
scalar f168 = (f167/f164-1)*100
display "MN_pct = " %20.6f f168
* f169 = MO_s15; expected 33911760.0
quietly summarize value if role == "MO_s15"
scalar f169 = r(sum)
display "MO_s15 = " %20.6f f169
* f170 = MO_c15; expected 2734548.4166666665
quietly summarize value if role == "MO_c15"
scalar f170 = r(mean)
display "MO_c15 = " %20.6f f170
* f171 = MO_pc15; expected 12.401228587986543
scalar f171 = f169/f170
display "MO_pc15 = " %20.6f f171
* f172 = MO_s25; expected 36770042.02
quietly summarize value if role == "MO_s25"
scalar f172 = r(sum)
display "MO_s25 = " %20.6f f172
* f173 = MO_c25; expected 2953505.1666666665
quietly summarize value if role == "MO_c25"
scalar f173 = r(mean)
display "MO_c25 = " %20.6f f173
* f174 = MO_pc25; expected 12.449628473648064
scalar f174 = f172/f173
display "MO_pc25 = " %20.6f f174
* f175 = MO_pct; expected 0.39028298944838724
scalar f175 = (f174/f171-1)*100
display "MO_pct = " %20.6f f175
* f176 = MS_s15; expected 18561101.01
quietly summarize value if role == "MS_s15"
scalar f176 = r(sum)
display "MS_s15 = " %20.6f f176
* f177 = MS_c15; expected 1270397.8333333333
quietly summarize value if role == "MS_c15"
scalar f177 = r(mean)
display "MS_c15 = " %20.6f f177
* f178 = MS_pc15; expected 14.610463370595067
scalar f178 = f176/f177
display "MS_pc15 = " %20.6f f178
* f179 = MS_s25; expected 19147827.009999998
quietly summarize value if role == "MS_s25"
scalar f179 = r(sum)
display "MS_s25 = " %20.6f f179
* f180 = MS_c25; expected 1347949.25
quietly summarize value if role == "MS_c25"
scalar f180 = r(mean)
display "MS_c25 = " %20.6f f180
* f181 = MS_pc25; expected 14.205154244493995
scalar f181 = f179/f180
display "MS_pc25 = " %20.6f f181
* f182 = MS_pct; expected -2.7741017914380106
scalar f182 = (f181/f178-1)*100
display "MS_pct = " %20.6f f182
* f183 = MT_s15; expected 4825213.02
quietly summarize value if role == "MT_s15"
scalar f183 = r(sum)
display "MT_s15 = " %20.6f f183
* f184 = MT_c15; expected 491420.9166666667
quietly summarize value if role == "MT_c15"
scalar f184 = r(mean)
display "MT_c15 = " %20.6f f184
* f185 = MT_pc15; expected 9.818900369014951
scalar f185 = f183/f184
display "MT_pc15 = " %20.6f f185
* f186 = MT_s25; expected 5790124.99
quietly summarize value if role == "MT_s25"
scalar f186 = r(sum)
display "MT_s25 = " %20.6f f186
* f187 = MT_c25; expected 565902.6666666666
quietly summarize value if role == "MT_c25"
scalar f187 = r(mean)
display "MT_c25 = " %20.6f f187
* f188 = MT_pc25; expected 10.231662317665936
scalar f188 = f186/f187
display "MT_pc25 = " %20.6f f188
* f189 = MT_pct; expected 4.203749229939424
scalar f189 = (f188/f185-1)*100
display "MT_pct = " %20.6f f189
* f190 = NC_s15; expected 57901556.99
quietly summarize value if role == "NC_s15"
scalar f190 = r(sum)
display "NC_s15 = " %20.6f f190
* f191 = NC_c15; expected 4336694.25
quietly summarize value if role == "NC_c15"
scalar f191 = r(mean)
display "NC_c15 = " %20.6f f191
* f192 = NC_pc15; expected 13.351542362019181
scalar f192 = f190/f191
display "NC_pc15 = " %20.6f f192
* f193 = NC_s25; expected 64684660.03
quietly summarize value if role == "NC_s25"
scalar f193 = r(sum)
display "NC_s25 = " %20.6f f193
* f194 = NC_c25; expected 5162891.416666667
quietly summarize value if role == "NC_c25"
scalar f194 = r(mean)
display "NC_c25 = " %20.6f f194
* f195 = NC_pc25; expected 12.528766307419758
scalar f195 = f193/f194
display "NC_pc25 = " %20.6f f195
* f196 = NC_pct; expected -6.1624045543978045
scalar f196 = (f195/f192-1)*100
display "NC_pct = " %20.6f f196
* f197 = ND_s15; expected 4862542.0
quietly summarize value if role == "ND_s15"
scalar f197 = r(sum)
display "ND_s15 = " %20.6f f197
* f198 = ND_c15; expected 371502.6666666667
quietly summarize value if role == "ND_c15"
scalar f198 = r(mean)
display "ND_c15 = " %20.6f f198
* f199 = ND_pc15; expected 13.08884817336439
scalar f199 = f197/f198
display "ND_pc15 = " %20.6f f199
* f200 = ND_s25; expected 5137259.02
quietly summarize value if role == "ND_s25"
scalar f200 = r(sum)
display "ND_s25 = " %20.6f f200
* f201 = ND_c25; expected 400160.3333333333
quietly summarize value if role == "ND_c25"
scalar f201 = r(mean)
display "ND_c25 = " %20.6f f201
* f202 = ND_pc25; expected 12.838001651004888
scalar f202 = f200/f201
display "ND_pc25 = " %20.6f f202
* f203 = ND_pct; expected -1.916490427858819
scalar f203 = (f202/f199-1)*100
display "ND_pct = " %20.6f f203
* f204 = NE_s15; expected 9532131.94
quietly summarize value if role == "NE_s15"
scalar f204 = r(sum)
display "NE_s15 = " %20.6f f204
* f205 = NE_c15; expected 825941.9166666666
quietly summarize value if role == "NE_c15"
scalar f205 = r(mean)
display "NE_c15 = " %20.6f f205
* f206 = NE_pc15; expected 11.540922851415198
scalar f206 = f204/f205
display "NE_pc15 = " %20.6f f206
* f207 = NE_s25; expected 10687424.02
quietly summarize value if role == "NE_s25"
scalar f207 = r(sum)
display "NE_s25 = " %20.6f f207
* f208 = NE_c25; expected 915753.6666666666
quietly summarize value if role == "NE_c25"
scalar f208 = r(mean)
display "NE_c25 = " %20.6f f208
* f209 = NE_pc25; expected 11.670631971261558
scalar f209 = f207/f208
display "NE_pc25 = " %20.6f f209
* f210 = NE_pct; expected 1.1239059606958035
scalar f210 = (f209/f206-1)*100
display "NE_pct = " %20.6f f210
* f211 = NH_s15; expected 4526948.0
quietly summarize value if role == "NH_s15"
scalar f211 = r(sum)
display "NH_s15 = " %20.6f f211
* f212 = NH_c15; expected 607463.4166666666
quietly summarize value if role == "NH_c15"
scalar f212 = r(mean)
display "NH_c15 = " %20.6f f212
* f213 = NH_pc15; expected 7.4522150236482005
scalar f213 = f211/f212
display "NH_pc15 = " %20.6f f213
* f214 = NH_s25; expected 5053198.02
quietly summarize value if role == "NH_s25"
scalar f214 = r(sum)
display "NH_s25 = " %20.6f f214
* f215 = NH_c25; expected 658104.0833333334
quietly summarize value if role == "NH_c25"
scalar f215 = r(mean)
display "NH_c25 = " %20.6f f215
* f216 = NH_pc25; expected 7.678417666709001
scalar f216 = f214/f215
display "NH_pc25 = " %20.6f f216
* f217 = NH_pct; expected 3.035374614701669
scalar f217 = (f216/f213-1)*100
display "NH_pct = " %20.6f f217
* f218 = NJ_s15; expected 29142283.0
quietly summarize value if role == "NJ_s15"
scalar f218 = r(sum)
display "NJ_s15 = " %20.6f f218
* f219 = NJ_c15; expected 3489108.0
quietly summarize value if role == "NJ_c15"
scalar f219 = r(mean)
display "NJ_c15 = " %20.6f f219
* f220 = NJ_pc15; expected 8.352359112988191
scalar f220 = f218/f219
display "NJ_pc15 = " %20.6f f220
* f221 = NJ_s25; expected 30403688.0
quietly summarize value if role == "NJ_s25"
scalar f221 = r(sum)
display "NJ_s25 = " %20.6f f221
* f222 = NJ_c25; expected 3782912.25
quietly summarize value if role == "NJ_c25"
scalar f222 = r(mean)
display "NJ_c25 = " %20.6f f222
* f223 = NJ_pc25; expected 8.037111619493684
scalar f223 = f221/f222
display "NJ_pc25 = " %20.6f f223
* f224 = NJ_pct; expected -3.7743527215477024
scalar f224 = (f223/f220-1)*100
display "NJ_pct = " %20.6f f224
* f225 = NM_s15; expected 6641724.01
quietly summarize value if role == "NM_s15"
scalar f225 = r(sum)
display "NM_s15 = " %20.6f f225
* f226 = NM_c15; expected 871044.0833333334
quietly summarize value if role == "NM_c15"
scalar f226 = r(mean)
display "NM_c15 = " %20.6f f226
* f227 = NM_pc15; expected 7.625014780633471
scalar f227 = f225/f226
display "NM_pc15 = " %20.6f f227
* f228 = NM_s25; expected 7239364.01
quietly summarize value if role == "NM_s25"
scalar f228 = r(sum)
display "NM_s25 = " %20.6f f228
* f229 = NM_c25; expected 946306.25
quietly summarize value if role == "NM_c25"
scalar f229 = r(mean)
display "NM_c25 = " %20.6f f229
* f230 = NM_pc25; expected 7.650128074288847
scalar f230 = f228/f229
display "NM_pc25 = " %20.6f f230
* f231 = NM_pct; expected 0.32935403245590855
scalar f231 = (f230/f227-1)*100
display "NM_pct = " %20.6f f231
* f232 = NV_s15; expected 12338538.01
quietly summarize value if role == "NV_s15"
scalar f232 = r(sum)
display "NV_s15 = " %20.6f f232
* f233 = NV_c15; expected 1126219.25
quietly summarize value if role == "NV_c15"
scalar f233 = r(mean)
display "NV_c15 = " %20.6f f233
* f234 = NV_pc15; expected 10.955715780919212
scalar f234 = f232/f233
display "NV_pc15 = " %20.6f f234
* f235 = NV_s25; expected 13905209.02
quietly summarize value if role == "NV_s25"
scalar f235 = r(sum)
display "NV_s25 = " %20.6f f235
* f236 = NV_c25; expected 1335578.1666666667
quietly summarize value if role == "NV_c25"
scalar f236 = r(mean)
display "NV_c25 = " %20.6f f236
* f237 = NV_pc25; expected 10.41137790886818
scalar f237 = f235/f236
display "NV_pc25 = " %20.6f f237
* f238 = NV_pct; expected -4.968528601290167
scalar f238 = (f237/f234-1)*100
display "NV_pct = " %20.6f f238
* f239 = NY_s15; expected 51012745.01
quietly summarize value if role == "NY_s15"
scalar f239 = r(sum)
display "NY_s15 = " %20.6f f239
* f240 = NY_c15; expected 7079094.583333333
quietly summarize value if role == "NY_c15"
scalar f240 = r(mean)
display "NY_c15 = " %20.6f f240
* f241 = NY_pc15; expected 7.20611151743923
scalar f241 = f239/f240
display "NY_pc15 = " %20.6f f241
* f242 = NY_s25; expected 52505369.04
quietly summarize value if role == "NY_s25"
scalar f242 = r(sum)
display "NY_s25 = " %20.6f f242
* f243 = NY_c25; expected 7462706.916666667
quietly summarize value if role == "NY_c25"
scalar f243 = r(mean)
display "NY_c25 = " %20.6f f243
* f244 = NY_pc25; expected 7.03570026617799
scalar f244 = f242/f243
display "NY_pc25 = " %20.6f f244
* f245 = NY_pct; expected -2.36481562696933
scalar f245 = (f244/f241-1)*100
display "NY_pct = " %20.6f f245
* f246 = OH_s15; expected 51492953.98
quietly summarize value if role == "OH_s15"
scalar f246 = r(sum)
display "OH_s15 = " %20.6f f246
* f247 = OH_c15; expected 4892912.166666667
quietly summarize value if role == "OH_c15"
scalar f247 = r(mean)
display "OH_c15 = " %20.6f f247
* f248 = OH_pc15; expected 10.523989032707275
scalar f248 = f246/f247
display "OH_pc15 = " %20.6f f248
* f249 = OH_s25; expected 54014836.019999996
quietly summarize value if role == "OH_s25"
scalar f249 = r(sum)
display "OH_s25 = " %20.6f f249
* f250 = OH_c25; expected 5149875.583333333
quietly summarize value if role == "OH_c25"
scalar f250 = r(mean)
display "OH_c25 = " %20.6f f250
* f251 = OH_pc25; expected 10.4885710627281
scalar f251 = f249/f250
display "OH_pc25 = " %20.6f f251
* f252 = OH_pct; expected -0.33654510536926807
scalar f252 = (f251/f248-1)*100
display "OH_pct = " %20.6f f252
* f253 = OK_s15; expected 22615823.97
quietly summarize value if role == "OK_s15"
scalar f253 = r(sum)
display "OK_s15 = " %20.6f f253
* f254 = OK_c15; expected 1723936.5
quietly summarize value if role == "OK_c15"
scalar f254 = r(mean)
display "OK_c15 = " %20.6f f254
* f255 = OK_pc15; expected 13.118710561554906
scalar f255 = f253/f254
display "OK_pc15 = " %20.6f f255
* f256 = OK_s25; expected 24229540.03
quietly summarize value if role == "OK_s25"
scalar f256 = r(sum)
display "OK_s25 = " %20.6f f256
* f257 = OK_c25; expected 1897460.3333333333
quietly summarize value if role == "OK_c25"
scalar f257 = r(mean)
display "OK_c25 = " %20.6f f257
* f258 = OK_pc25; expected 12.769457998331456
scalar f258 = f256/f257
display "OK_pc25 = " %20.6f f258
* f259 = OK_pct; expected -2.662247646860616
scalar f259 = (f258/f255-1)*100
display "OK_pct = " %20.6f f259
* f260 = OR_s15; expected 18269006.98
quietly summarize value if role == "OR_s15"
scalar f260 = r(sum)
display "OR_s15 = " %20.6f f260
* f261 = OR_c15; expected 1686973.5833333333
quietly summarize value if role == "OR_c15"
scalar f261 = r(mean)
display "OR_c15 = " %20.6f f261
* f262 = OR_pc15; expected 10.82945646599979
scalar f262 = f260/f261
display "OR_pc15 = " %20.6f f262
* f263 = OR_s25; expected 19630147.990000002
quietly summarize value if role == "OR_s25"
scalar f263 = r(sum)
display "OR_s25 = " %20.6f f263
* f264 = OR_c25; expected 1889289.0833333333
quietly summarize value if role == "OR_c25"
scalar f264 = r(mean)
display "OR_c25 = " %20.6f f264
* f265 = OR_pc25; expected 10.390229935254748
scalar f265 = f263/f264
display "OR_pc25 = " %20.6f f265
* f266 = OR_pct; expected -4.055850190857124
scalar f266 = (f265/f262-1)*100
display "OR_pct = " %20.6f f266
* f267 = PA_s15; expected 54418663.01
quietly summarize value if role == "PA_s15"
scalar f267 = r(sum)
display "PA_s15 = " %20.6f f267
* f268 = PA_c15; expected 5304275.25
quietly summarize value if role == "PA_c15"
scalar f268 = r(mean)
display "PA_c15 = " %20.6f f268
* f269 = PA_pc15; expected 10.259396514160912
scalar f269 = f267/f268
display "PA_pc15 = " %20.6f f269
* f270 = PA_s25; expected 56056917.019999996
quietly summarize value if role == "PA_s25"
scalar f270 = r(sum)
display "PA_s25 = " %20.6f f270
* f271 = PA_c25; expected 5565990.0
quietly summarize value if role == "PA_c25"
scalar f271 = r(mean)
display "PA_c25 = " %20.6f f271
* f272 = PA_pc25; expected 10.071329093296969
scalar f272 = f270/f271
display "PA_pc25 = " %20.6f f272
* f273 = PA_pct; expected -1.8331236209104151
scalar f273 = (f272/f269-1)*100
display "PA_pct = " %20.6f f273
* f274 = RI_s15; expected 3135506.01
quietly summarize value if role == "RI_s15"
scalar f274 = r(sum)
display "RI_s15 = " %20.6f f274
* f275 = RI_c15; expected 440190.25
quietly summarize value if role == "RI_c15"
scalar f275 = r(mean)
display "RI_c15 = " %20.6f f275
* f276 = RI_pc15; expected 7.123070104346927
scalar f276 = f274/f275
display "RI_pc15 = " %20.6f f276
* f277 = RI_s25; expected 3134178.0100000002
quietly summarize value if role == "RI_s25"
scalar f277 = r(sum)
display "RI_s25 = " %20.6f f277
* f278 = RI_c25; expected 464880.0
quietly summarize value if role == "RI_c25"
scalar f278 = r(mean)
display "RI_c25 = " %20.6f f278
* f279 = RI_pc25; expected 6.741907610566168
scalar f279 = f277/f278
display "RI_pc25 = " %20.6f f279
* f280 = RI_pct; expected -5.351098447678493
scalar f280 = (f279/f276-1)*100
display "RI_pct = " %20.6f f280
* f281 = SC_s15; expected 30059188.01
quietly summarize value if role == "SC_s15"
scalar f281 = r(sum)
display "SC_s15 = " %20.6f f281
* f282 = SC_c15; expected 2185965.6666666665
quietly summarize value if role == "SC_c15"
scalar f282 = r(mean)
display "SC_c15 = " %20.6f f282
* f283 = SC_pc15; expected 13.75098816434598
scalar f283 = f281/f282
display "SC_pc15 = " %20.6f f283
* f284 = SC_s25; expected 33649192.01
quietly summarize value if role == "SC_s25"
scalar f284 = r(sum)
display "SC_s25 = " %20.6f f284
* f285 = SC_c25; expected 2629290.0
quietly summarize value if role == "SC_c25"
scalar f285 = r(mean)
display "SC_c25 = " %20.6f f285
* f286 = SC_pc25; expected 12.797824511560155
scalar f286 = f284/f285
display "SC_pc25 = " %20.6f f286
* f287 = SC_pct; expected -6.931601143088906
scalar f287 = (f286/f283-1)*100
display "SC_pct = " %20.6f f287
* f288 = SD_s15; expected 4571324.99
quietly summarize value if role == "SD_s15"
scalar f288 = r(sum)
display "SD_s15 = " %20.6f f288
* f289 = SD_c15; expected 388374.3333333333
quietly summarize value if role == "SD_c15"
scalar f289 = r(mean)
display "SD_c15 = " %20.6f f289
* f290 = SD_pc15; expected 11.77040962198841
scalar f290 = f288/f289
display "SD_pc15 = " %20.6f f290
* f291 = SD_s25; expected 5266829.01
quietly summarize value if role == "SD_s25"
scalar f291 = r(sum)
display "SD_s25 = " %20.6f f291
* f292 = SD_c25; expected 446015.0
quietly summarize value if role == "SD_c25"
scalar f292 = r(mean)
display "SD_c25 = " %20.6f f292
* f293 = SD_pc25; expected 11.808636503256617
scalar f293 = f291/f292
display "SD_pc25 = " %20.6f f293
* f294 = SD_pct; expected 0.32477103597816637
scalar f294 = (f293/f290-1)*100
display "SD_pct = " %20.6f f294
* f295 = TN_s15; expected 41667411.0
quietly summarize value if role == "TN_s15"
scalar f295 = r(sum)
display "TN_s15 = " %20.6f f295
* f296 = TN_c15; expected 2783056.9166666665
quietly summarize value if role == "TN_c15"
scalar f296 = r(mean)
display "TN_c15 = " %20.6f f296
* f297 = TN_pc15; expected 14.971814176874991
scalar f297 = f295/f296
display "TN_pc15 = " %20.6f f297
* f298 = TN_s25; expected 45320108.0
quietly summarize value if role == "TN_s25"
scalar f298 = r(sum)
display "TN_s25 = " %20.6f f298
* f299 = TN_c25; expected 3199487.6666666665
quietly summarize value if role == "TN_c25"
scalar f299 = r(mean)
display "TN_c25 = " %20.6f f299
* f300 = TN_pc25; expected 14.164801593755168
scalar f300 = f298/f299
display "TN_pc25 = " %20.6f f300
* f301 = TN_pct; expected -5.390212392338601
scalar f301 = (f300/f297-1)*100
display "TN_pct = " %20.6f f301
* f302 = TX_s15; expected 145651913.01
quietly summarize value if role == "TX_s15"
scalar f302 = r(sum)
display "TX_s15 = " %20.6f f302
* f303 = TX_c15; expected 10317999.416666666
quietly summarize value if role == "TX_c15"
scalar f303 = r(mean)
display "TX_c15 = " %20.6f f303
* f304 = TX_pc15; expected 14.11629397601326
scalar f304 = f302/f303
display "TX_pc15 = " %20.6f f304
* f305 = TX_s25; expected 170458129.01
quietly summarize value if role == "TX_s25"
scalar f305 = r(sum)
display "TX_s25 = " %20.6f f305
* f306 = TX_c25; expected 12794150.333333334
quietly summarize value if role == "TX_c25"
scalar f306 = r(mean)
display "TX_c25 = " %20.6f f306
* f307 = TX_pc25; expected 13.323130068738966
scalar f307 = f305/f306
display "TX_pc25 = " %20.6f f307
* f308 = TX_pct; expected -5.618782866254113
scalar f308 = (f307/f304-1)*100
display "TX_pct = " %20.6f f308
* f309 = UT_s15; expected 9117152.99
quietly summarize value if role == "UT_s15"
scalar f309 = r(sum)
display "UT_s15 = " %20.6f f309
* f310 = UT_c15; expected 1021839.3333333334
quietly summarize value if role == "UT_c15"
scalar f310 = r(mean)
display "UT_c15 = " %20.6f f310
* f311 = UT_pc15; expected 8.92229599369503
scalar f311 = f309/f310
display "UT_pc15 = " %20.6f f311
* f312 = UT_s25; expected 11922485.01
quietly summarize value if role == "UT_s25"
scalar f312 = r(sum)
display "UT_s25 = " %20.6f f312
* f313 = UT_c25; expected 1305509.9166666667
quietly summarize value if role == "UT_c25"
scalar f313 = r(mean)
display "UT_c25 = " %20.6f f313
* f314 = UT_pc25; expected 9.132435424497924
scalar f314 = f312/f313
display "UT_pc25 = " %20.6f f314
* f315 = UT_pct; expected 2.3552169862038896
scalar f315 = (f314/f311-1)*100
display "UT_pct = " %20.6f f315
* f316 = VA_s15; expected 45928411.0
quietly summarize value if role == "VA_s15"
scalar f316 = r(sum)
display "VA_s15 = " %20.6f f316
* f317 = VA_c15; expected 3332081.5833333335
quietly summarize value if role == "VA_c15"
scalar f317 = r(mean)
display "VA_c15 = " %20.6f f317
* f318 = VA_pc15; expected 13.783699423726095
scalar f318 = f316/f317
display "VA_pc15 = " %20.6f f318
* f319 = VA_s25; expected 47172714.01
quietly summarize value if role == "VA_s25"
scalar f319 = r(sum)
display "VA_s25 = " %20.6f f319
* f320 = VA_c25; expected 3684498.5
quietly summarize value if role == "VA_c25"
scalar f320 = r(mean)
display "VA_c25 = " %20.6f f320
* f321 = VA_pc25; expected 12.803021635101764
scalar f321 = f319/f320
display "VA_pc25 = " %20.6f f321
* f322 = VA_pct; expected -7.114764755652425
scalar f322 = (f321/f318-1)*100
display "VA_pct = " %20.6f f322
* f323 = VT_s15; expected 2088939.99
quietly summarize value if role == "VT_s15"
scalar f323 = r(sum)
display "VT_s15 = " %20.6f f323
* f324 = VT_c15; expected 312058.9166666667
quietly summarize value if role == "VT_c15"
scalar f324 = r(mean)
display "VT_c15 = " %20.6f f324
* f325 = VT_pc15; expected 6.694056405481122
scalar f325 = f323/f324
display "VT_pc15 = " %20.6f f325
* f326 = VT_s25; expected 2228407.0
quietly summarize value if role == "VT_s25"
scalar f326 = r(sum)
display "VT_s25 = " %20.6f f326
* f327 = VT_c25; expected 313954.25
quietly summarize value if role == "VT_c25"
scalar f327 = r(mean)
display "VT_c25 = " %20.6f f327
* f328 = VT_pc25; expected 7.09787174405188
scalar f328 = f326/f327
display "VT_pc25 = " %20.6f f328
* f329 = VT_pct; expected 6.032446010465531
scalar f329 = (f328/f325-1)*100
display "VT_pct = " %20.6f f329
* f330 = WA_s15; expected 34071987.0
quietly summarize value if role == "WA_s15"
scalar f330 = r(sum)
display "WA_s15 = " %20.6f f330
* f331 = WA_c15; expected 2945759.3333333335
quietly summarize value if role == "WA_c15"
scalar f331 = r(mean)
display "WA_c15 = " %20.6f f331
* f332 = WA_pc15; expected 11.566453041309778
scalar f332 = f330/f331
display "WA_pc15 = " %20.6f f332
* f333 = WA_s25; expected 38623803.99
quietly summarize value if role == "WA_s25"
scalar f333 = r(sum)
display "WA_s25 = " %20.6f f333
* f334 = WA_c25; expected 3407720.5833333335
quietly summarize value if role == "WA_c25"
scalar f334 = r(mean)
display "WA_c25 = " %20.6f f334
* f335 = WA_pc25; expected 11.33420509266617
scalar f335 = f333/f334
display "WA_pc25 = " %20.6f f335
* f336 = WA_pct; expected -2.0079444218044196
scalar f336 = (f335/f332-1)*100
display "WA_pct = " %20.6f f336
* f337 = WI_s15; expected 21214786.97
quietly summarize value if role == "WI_s15"
scalar f337 = r(sum)
display "WI_s15 = " %20.6f f337
* f338 = WI_c15; expected 2647222.9166666665
quietly summarize value if role == "WI_c15"
scalar f338 = r(mean)
display "WI_c15 = " %20.6f f338
* f339 = WI_pc15; expected 8.013978285105381
scalar f339 = f337/f338
display "WI_pc15 = " %20.6f f339
* f340 = WI_s25; expected 22954686.0
quietly summarize value if role == "WI_s25"
scalar f340 = r(sum)
display "WI_s25 = " %20.6f f340
* f341 = WI_c25; expected 2867569.25
quietly summarize value if role == "WI_c25"
scalar f341 = r(mean)
display "WI_c25 = " %20.6f f341
* f342 = WI_pc25; expected 8.004928215770203
scalar f342 = f340/f341
display "WI_pc25 = " %20.6f f342
* f343 = WI_pct; expected -0.11292854825920573
scalar f343 = (f342/f339-1)*100
display "WI_pct = " %20.6f f343
* f344 = WV_s15; expected 11437451.0
quietly summarize value if role == "WV_s15"
scalar f344 = r(sum)
display "WV_s15 = " %20.6f f344
* f345 = WV_c15; expected 861332.3333333334
quietly summarize value if role == "WV_c15"
scalar f345 = r(mean)
display "WV_c15 = " %20.6f f345
* f346 = WV_pc15; expected 13.278789797356575
scalar f346 = f344/f345
display "WV_pc15 = " %20.6f f346
* f347 = WV_s25; expected 11161711.01
quietly summarize value if role == "WV_s25"
scalar f347 = r(sum)
display "WV_s25 = " %20.6f f347
* f348 = WV_c25; expected 866816.6666666666
quietly summarize value if role == "WV_c25"
scalar f348 = r(mean)
display "WV_c25 = " %20.6f f348
* f349 = WV_pc25; expected 12.876668665038743
scalar f349 = f347/f348
display "WV_pc25 = " %20.6f f349
* f350 = WV_pct; expected -3.028296542489761
scalar f350 = (f349/f346-1)*100
display "WV_pct = " %20.6f f350
* f351 = WY_s15; expected 2676702.0
quietly summarize value if role == "WY_s15"
scalar f351 = r(sum)
display "WY_s15 = " %20.6f f351
* f352 = WY_c15; expected 268225.75
quietly summarize value if role == "WY_c15"
scalar f352 = r(mean)
display "WY_c15 = " %20.6f f352
* f353 = WY_pc15; expected 9.979287969182675
scalar f353 = f351/f352
display "WY_pc15 = " %20.6f f353
* f354 = WY_s25; expected 2930750.99
quietly summarize value if role == "WY_s25"
scalar f354 = r(sum)
display "WY_s25 = " %20.6f f354
* f355 = WY_c25; expected 292566.1666666667
quietly summarize value if role == "WY_c25"
scalar f355 = r(mean)
display "WY_c25 = " %20.6f f355
* f356 = WY_pc25; expected 10.017395460969798
scalar f356 = f354/f355
display "WY_pc25 = " %20.6f f356
* f357 = WY_pct; expected 0.38186583957495746
scalar f357 = (f356/f353-1)*100
display "WY_pct = " %20.6f f357
* f358 = US_s15; expected 1404096498.74
quietly summarize value if role == "US_s15"
scalar f358 = r(sum)
display "US_s15 = " %20.6f f358
* f359 = US_c15; expected 129811667.41666667
quietly summarize value if role == "US_c15"
scalar f359 = r(mean)
display "US_c15 = " %20.6f f359
* f360 = US_pc15; expected 10.8164121660433
scalar f360 = f358/f359
display "US_pc15 = " %20.6f f360
* f361 = US_s25; expected 1519150969.1
quietly summarize value if role == "US_s25"
scalar f361 = r(sum)
display "US_s25 = " %20.6f f361
* f362 = US_c25; expected 144800862.0
quietly summarize value if role == "US_c25"
scalar f362 = r(mean)
display "US_c25 = " %20.6f f362
* f363 = US_pc25; expected 10.491311640810535
scalar f363 = f361/f362
display "US_pc25 = " %20.6f f363
* f364 = US_pct; expected -3.005622569130406
scalar f364 = (f363/f360-1)*100
display "US_pct = " %20.6f f364
