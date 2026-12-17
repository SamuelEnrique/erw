* Reprint the figures of question q13 of chain 920 from q13.csv (Stata; not run here).
* In which state did household electricity get dearest fastest, and did it fall anywhere?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q13.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_pq25; expected 384111692.16400003
quietly summarize value if role == "AK_pq25"
scalar f1 = r(sum)
display "AK_pq25 = " %20.6f f1
* f2 = AK_q25; expected 1467135.28
quietly summarize value if role == "AK_q25"
scalar f2 = r(sum)
display "AK_q25 = " %20.6f f2
* f3 = AK_pq26; expected 432702705.39100003
quietly summarize value if role == "AK_pq26"
scalar f3 = r(sum)
display "AK_pq26 = " %20.6f f3
* f4 = AK_q26; expected 1580359.69
quietly summarize value if role == "AK_q26"
scalar f4 = r(sum)
display "AK_q26 = " %20.6f f4
* f5 = AK_p25; expected 261.8106846725137
scalar f5 = f1/f2
display "AK_p25 = " %20.6f f5
* f6 = AK_p26; expected 273.8001406445643
scalar f6 = f3/f4
display "AK_p26 = " %20.6f f6
* f7 = AK_pct; expected 4.579437232306871
scalar f7 = (f6/f5-1)*100
display "AK_pct = " %20.6f f7
* f8 = AL_pq25; expected 4178789526.92
quietly summarize value if role == "AL_pq25"
scalar f8 = r(sum)
display "AL_pq25 = " %20.6f f8
* f9 = AL_q25; expected 26035144.81
quietly summarize value if role == "AL_q25"
scalar f9 = r(sum)
display "AL_q25 = " %20.6f f9
* f10 = AL_pq26; expected 4416717887.8619995
quietly summarize value if role == "AL_pq26"
scalar f10 = r(sum)
display "AL_pq26 = " %20.6f f10
* f11 = AL_q26; expected 26725274.15
quietly summarize value if role == "AL_q26"
scalar f11 = r(sum)
display "AL_q26 = " %20.6f f11
* f12 = AL_p25; expected 160.50571477193947
scalar f12 = f8/f9
display "AL_p25 = " %20.6f f12
* f13 = AL_p26; expected 165.26370742064023
scalar f13 = f10/f11
display "AL_p26 = " %20.6f f13
* f14 = AL_pct; expected 2.964375851328005
scalar f14 = (f13/f12-1)*100
display "AL_pct = " %20.6f f14
* f15 = AR_pq25; expected 1947414264.8730001
quietly summarize value if role == "AR_pq25"
scalar f15 = r(sum)
display "AR_pq25 = " %20.6f f15
* f16 = AR_q25; expected 15147303.23
quietly summarize value if role == "AR_q25"
scalar f16 = r(sum)
display "AR_q25 = " %20.6f f16
* f17 = AR_pq26; expected 2148366471.587
quietly summarize value if role == "AR_pq26"
scalar f17 = r(sum)
display "AR_pq26 = " %20.6f f17
* f18 = AR_q26; expected 15509023.62
quietly summarize value if role == "AR_q26"
scalar f18 = r(sum)
display "AR_q26 = " %20.6f f18
* f19 = AR_p25; expected 128.56508087961478
scalar f19 = f15/f16
display "AR_p25 = " %20.6f f19
* f20 = AR_p26; expected 138.523644313529
scalar f20 = f17/f18
display "AR_p26 = " %20.6f f20
* f21 = AR_pct; expected 7.7459317613926215
scalar f21 = (f20/f19-1)*100
display "AR_pct = " %20.6f f21
* f22 = AZ_pq25; expected 4894720131.389
quietly summarize value if role == "AZ_pq25"
scalar f22 = r(sum)
display "AZ_pq25 = " %20.6f f22
* f23 = AZ_q25; expected 32219683.78
quietly summarize value if role == "AZ_q25"
scalar f23 = r(sum)
display "AZ_q25 = " %20.6f f23
* f24 = AZ_pq26; expected 5127358356.64
quietly summarize value if role == "AZ_pq26"
scalar f24 = r(sum)
display "AZ_pq26 = " %20.6f f24
* f25 = AZ_q26; expected 33505709.09
quietly summarize value if role == "AZ_q26"
scalar f25 = r(sum)
display "AZ_q26 = " %20.6f f25
* f26 = AZ_p25; expected 151.91707543782107
scalar f26 = f22/f23
display "AZ_p25 = " %20.6f f26
* f27 = AZ_p26; expected 153.0293939718558
scalar f27 = f24/f25
display "AZ_p26 = " %20.6f f27
* f28 = AZ_pct; expected 0.732187959009245
scalar f28 = (f27/f26-1)*100
display "AZ_pct = " %20.6f f28
* f29 = CA_pq25; expected 20500303860.478
quietly summarize value if role == "CA_pq25"
scalar f29 = r(sum)
display "CA_pq25 = " %20.6f f29
* f30 = CA_q25; expected 65676762.14
quietly summarize value if role == "CA_q25"
scalar f30 = r(sum)
display "CA_q25 = " %20.6f f30
* f31 = CA_pq26; expected 21989440018.179
quietly summarize value if role == "CA_pq26"
scalar f31 = r(sum)
display "CA_pq26 = " %20.6f f31
* f32 = CA_q26; expected 67971743.2
quietly summarize value if role == "CA_q26"
scalar f32 = r(sum)
display "CA_q26 = " %20.6f f32
* f33 = CA_p25; expected 312.13938069569394
scalar f33 = f29/f30
display "CA_p25 = " %20.6f f33
* f34 = CA_p26; expected 323.5085490374624
scalar f34 = f31/f32
display "CA_p26 = " %20.6f f34
* f35 = CA_pct; expected 3.6423370599470317
scalar f35 = (f34/f33-1)*100
display "CA_pct = " %20.6f f35
* f36 = CT_pq25; expected 3071554824.0499997
quietly summarize value if role == "CT_pq25"
scalar f36 = r(sum)
display "CT_pq25 = " %20.6f f36
* f37 = CT_q25; expected 10161233.3
quietly summarize value if role == "CT_q25"
scalar f37 = r(sum)
display "CT_q25 = " %20.6f f37
* f38 = CT_pq26; expected 2848482754.578
quietly summarize value if role == "CT_pq26"
scalar f38 = r(sum)
display "CT_pq26 = " %20.6f f38
* f39 = CT_q26; expected 10382082.6
quietly summarize value if role == "CT_q26"
scalar f39 = r(sum)
display "CT_q26 = " %20.6f f39
* f40 = CT_p25; expected 302.2816948854033
scalar f40 = f36/f37
display "CT_p25 = " %20.6f f40
* f41 = CT_p26; expected 274.3652564060702
scalar f41 = f38/f39
display "CT_p26 = " %20.6f f41
* f42 = CT_pct; expected -9.235239497355717
scalar f42 = (f41/f40-1)*100
display "CT_pct = " %20.6f f42
* f43 = DC_pq25; expected 413719224.449
quietly summarize value if role == "DC_pq25"
scalar f43 = r(sum)
display "DC_pq25 = " %20.6f f43
* f44 = DC_q25; expected 1929689.42
quietly summarize value if role == "DC_q25"
scalar f44 = r(sum)
display "DC_q25 = " %20.6f f44
* f45 = DC_pq26; expected 488553436.47
quietly summarize value if role == "DC_pq26"
scalar f45 = r(sum)
display "DC_pq26 = " %20.6f f45
* f46 = DC_q26; expected 1957448.96
quietly summarize value if role == "DC_q26"
scalar f46 = r(sum)
display "DC_q26 = " %20.6f f46
* f47 = DC_p25; expected 214.39679368144124
scalar f47 = f43/f44
display "DC_p25 = " %20.6f f47
* f48 = DC_p26; expected 249.58680734643525
scalar f48 = f45/f46
display "DC_p26 = " %20.6f f48
* f49 = DC_pct; expected 16.413498103558698
scalar f49 = (f48/f47-1)*100
display "DC_pct = " %20.6f f49
* f50 = DE_pq25; expected 698503737.254
quietly summarize value if role == "DE_pq25"
scalar f50 = r(sum)
display "DE_pq25 = " %20.6f f50
* f51 = DE_q25; expected 4127862.78
quietly summarize value if role == "DE_q25"
scalar f51 = r(sum)
display "DE_q25 = " %20.6f f51
* f52 = DE_pq26; expected 771198531.858
quietly summarize value if role == "DE_pq26"
scalar f52 = r(sum)
display "DE_pq26 = " %20.6f f52
* f53 = DE_q26; expected 4265258.97
quietly summarize value if role == "DE_q26"
scalar f53 = r(sum)
display "DE_q26 = " %20.6f f53
* f54 = DE_p25; expected 169.21680164329493
scalar f54 = f50/f51
display "DE_p25 = " %20.6f f54
* f55 = DE_p26; expected 180.8093101221472
scalar f55 = f52/f53
display "DE_p26 = " %20.6f f55
* f56 = DE_pct; expected 6.850684072902524
scalar f56 = (f55/f54-1)*100
display "DE_pct = " %20.6f f56
* f57 = FL_pq25; expected 16765195352.588001
quietly summarize value if role == "FL_pq25"
scalar f57 = r(sum)
display "FL_pq25 = " %20.6f f57
* f58 = FL_q25; expected 110829877.07
quietly summarize value if role == "FL_q25"
scalar f58 = r(sum)
display "FL_q25 = " %20.6f f58
* f59 = FL_pq26; expected 17110254307.556
quietly summarize value if role == "FL_pq26"
scalar f59 = r(sum)
display "FL_pq26 = " %20.6f f59
* f60 = FL_q26; expected 112216289.08
quietly summarize value if role == "FL_q26"
scalar f60 = r(sum)
display "FL_q26 = " %20.6f f60
* f61 = FL_p25; expected 151.26963771690487
scalar f61 = f57/f58
display "FL_p25 = " %20.6f f61
* f62 = FL_p26; expected 152.47567396706503
scalar f62 = f59/f60
display "FL_p26 = " %20.6f f62
* f63 = FL_pct; expected 0.7972758237295485
scalar f63 = (f62/f61-1)*100
display "FL_pct = " %20.6f f63
* f64 = GA_pq25; expected 7333595648.89
quietly summarize value if role == "GA_pq25"
scalar f64 = r(sum)
display "GA_pq25 = " %20.6f f64
* f65 = GA_q25; expected 49196331.48
quietly summarize value if role == "GA_q25"
scalar f65 = r(sum)
display "GA_q25 = " %20.6f f65
* f66 = GA_pq26; expected 7920987984.4
quietly summarize value if role == "GA_pq26"
scalar f66 = r(sum)
display "GA_pq26 = " %20.6f f66
* f67 = GA_q26; expected 50853846.22
quietly summarize value if role == "GA_q26"
scalar f67 = r(sum)
display "GA_q26 = " %20.6f f67
* f68 = GA_p25; expected 149.0679371463167
scalar f68 = f64/f65
display "GA_p25 = " %20.6f f68
* f69 = GA_p26; expected 155.7598603286137
scalar f69 = f66/f67
display "GA_p26 = " %20.6f f69
* f70 = GA_pct; expected 4.489176754172575
scalar f70 = (f69/f68-1)*100
display "GA_pct = " %20.6f f70
* f71 = HI_pq25; expected 826340450.954
quietly summarize value if role == "HI_pq25"
scalar f71 = r(sum)
display "HI_pq25 = " %20.6f f71
* f72 = HI_q25; expected 2047711.67
quietly summarize value if role == "HI_q25"
scalar f72 = r(sum)
display "HI_q25 = " %20.6f f72
* f73 = HI_pq26; expected 962502431.973
quietly summarize value if role == "HI_pq26"
scalar f73 = r(sum)
display "HI_pq26 = " %20.6f f73
* f74 = HI_q26; expected 2063896.42
quietly summarize value if role == "HI_q26"
scalar f74 = r(sum)
display "HI_q26 = " %20.6f f74
* f75 = HI_p25; expected 403.5433616266884
scalar f75 = f71/f72
display "HI_p25 = " %20.6f f75
* f76 = HI_p26; expected 466.352101125792
scalar f76 = f73/f74
display "HI_p26 = " %20.6f f76
* f77 = HI_pct; expected 15.564309928410358
scalar f77 = (f76/f75-1)*100
display "HI_pct = " %20.6f f77
* f78 = IA_pq25; expected 1605417482.304
quietly summarize value if role == "IA_pq25"
scalar f78 = r(sum)
display "IA_pq25 = " %20.6f f78
* f79 = IA_q25; expected 11626563.19
quietly summarize value if role == "IA_q25"
scalar f79 = r(sum)
display "IA_q25 = " %20.6f f79
* f80 = IA_pq26; expected 1713972542.049
quietly summarize value if role == "IA_pq26"
scalar f80 = r(sum)
display "IA_pq26 = " %20.6f f80
* f81 = IA_q26; expected 11742063.69
quietly summarize value if role == "IA_q26"
scalar f81 = r(sum)
display "IA_q26 = " %20.6f f81
* f82 = IA_p25; expected 138.08186099954443
scalar f82 = f78/f79
display "IA_p25 = " %20.6f f82
* f83 = IA_p26; expected 145.96859524009275
scalar f83 = f80/f81
display "IA_p26 = " %20.6f f83
* f84 = IA_pct; expected 5.711636693956734
scalar f84 = (f83/f82-1)*100
display "IA_pct = " %20.6f f84
* f85 = ID_pq25; expected 886129214.543
quietly summarize value if role == "ID_pq25"
scalar f85 = r(sum)
display "ID_pq25 = " %20.6f f85
* f86 = ID_q25; expected 7556106.1899999995
quietly summarize value if role == "ID_q25"
scalar f86 = r(sum)
display "ID_q25 = " %20.6f f86
* f87 = ID_pq26; expected 968673343.58
quietly summarize value if role == "ID_pq26"
scalar f87 = r(sum)
display "ID_pq26 = " %20.6f f87
* f88 = ID_q26; expected 7373157.22
quietly summarize value if role == "ID_q26"
scalar f88 = r(sum)
display "ID_q26 = " %20.6f f88
* f89 = ID_p25; expected 117.2732611560876
scalar f89 = f85/f86
display "ID_p25 = " %20.6f f89
* f90 = ID_p26; expected 131.37836542430327
scalar f90 = f87/f88
display "ID_p26 = " %20.6f f90
* f91 = ID_pct; expected 12.027553535364
scalar f91 = (f90/f89-1)*100
display "ID_pct = " %20.6f f91
* f92 = IL_pq25; expected 6375726470.308
quietly summarize value if role == "IL_pq25"
scalar f92 = r(sum)
display "IL_pq25 = " %20.6f f92
* f93 = IL_q25; expected 36229932.57
quietly summarize value if role == "IL_q25"
scalar f93 = r(sum)
display "IL_q25 = " %20.6f f93
* f94 = IL_pq26; expected 6963081300.46
quietly summarize value if role == "IL_pq26"
scalar f94 = r(sum)
display "IL_pq26 = " %20.6f f94
* f95 = IL_q26; expected 36227983.480000004
quietly summarize value if role == "IL_q26"
scalar f95 = r(sum)
display "IL_q26 = " %20.6f f95
* f96 = IL_p25; expected 175.97952902588025
scalar f96 = f92/f93
display "IL_p25 = " %20.6f f96
* f97 = IL_p26; expected 192.20173555351303
scalar f97 = f94/f95
display "IL_p26 = " %20.6f f97
* f98 = IL_pct; expected 9.218234994393626
scalar f98 = (f97/f96-1)*100
display "IL_pct = " %20.6f f98
* f99 = IN_pq25; expected 4238768561.922
quietly summarize value if role == "IN_pq25"
scalar f99 = r(sum)
display "IN_pq25 = " %20.6f f99
* f100 = IN_q25; expected 26807133.29
quietly summarize value if role == "IN_q25"
scalar f100 = r(sum)
display "IN_q25 = " %20.6f f100
* f101 = IN_pq26; expected 4544636709.544
quietly summarize value if role == "IN_pq26"
scalar f101 = r(sum)
display "IN_pq26 = " %20.6f f101
* f102 = IN_q26; expected 26668394.93
quietly summarize value if role == "IN_q26"
scalar f102 = r(sum)
display "IN_q26 = " %20.6f f102
* f103 = IN_p25; expected 158.12091938615492
scalar f103 = f99/f100
display "IN_p25 = " %20.6f f103
* f104 = IN_p26; expected 170.41283217354842
scalar f104 = f101/f102
display "IN_p26 = " %20.6f f104
* f105 = IN_pct; expected 7.773742294891939
scalar f105 = (f104/f103-1)*100
display "IN_pct = " %20.6f f105
* f106 = KS_pq25; expected 1580646085.045
quietly summarize value if role == "KS_pq25"
scalar f106 = r(sum)
display "KS_pq25 = " %20.6f f106
* f107 = KS_q25; expected 11011615.879999999
quietly summarize value if role == "KS_q25"
scalar f107 = r(sum)
display "KS_q25 = " %20.6f f107
* f108 = KS_pq26; expected 1813404324.766
quietly summarize value if role == "KS_pq26"
scalar f108 = r(sum)
display "KS_pq26 = " %20.6f f108
* f109 = KS_q26; expected 11827857.21
quietly summarize value if role == "KS_q26"
scalar f109 = r(sum)
display "KS_q26 = " %20.6f f109
* f110 = KS_p25; expected 143.5435182511107
scalar f110 = f106/f107
display "KS_p25 = " %20.6f f110
* f111 = KS_p26; expected 153.31638627094992
scalar f111 = f108/f109
display "KS_p26 = " %20.6f f111
* f112 = KS_pct; expected 6.808296284575421
scalar f112 = (f111/f110-1)*100
display "KS_pct = " %20.6f f112
* f113 = KY_pq25; expected 2778190025.565
quietly summarize value if role == "KY_pq25"
scalar f113 = r(sum)
display "KY_pq25 = " %20.6f f113
* f114 = KY_q25; expected 21250366.93
quietly summarize value if role == "KY_q25"
scalar f114 = r(sum)
display "KY_q25 = " %20.6f f114
* f115 = KY_pq26; expected 3027544142.075
quietly summarize value if role == "KY_pq26"
scalar f115 = r(sum)
display "KY_pq26 = " %20.6f f115
* f116 = KY_q26; expected 21439255.75
quietly summarize value if role == "KY_q26"
scalar f116 = r(sum)
display "KY_q26 = " %20.6f f116
* f117 = KY_p25; expected 130.73609668560204
scalar f117 = f113/f114
display "KY_p25 = " %20.6f f117
* f118 = KY_p26; expected 141.2149832708162
scalar f118 = f115/f116
display "KY_p26 = " %20.6f f118
* f119 = KY_pct; expected 8.01529711447182
scalar f119 = (f118/f117-1)*100
display "KY_pct = " %20.6f f119
* f120 = LA_pq25; expected 3121927866.9309998
quietly summarize value if role == "LA_pq25"
scalar f120 = r(sum)
display "LA_pq25 = " %20.6f f120
* f121 = LA_q25; expected 24946111.990000002
quietly summarize value if role == "LA_q25"
scalar f121 = r(sum)
display "LA_q25 = " %20.6f f121
* f122 = LA_pq26; expected 3366322397.133
quietly summarize value if role == "LA_pq26"
scalar f122 = r(sum)
display "LA_pq26 = " %20.6f f122
* f123 = LA_q26; expected 25356337.0
quietly summarize value if role == "LA_q26"
scalar f123 = r(sum)
display "LA_q26 = " %20.6f f123
* f124 = LA_p25; expected 125.14687131134777
scalar f124 = f120/f121
display "LA_p25 = " %20.6f f124
* f125 = LA_p26; expected 132.76059539408234
scalar f125 = f122/f123
display "LA_p26 = " %20.6f f125
* f126 = LA_pct; expected 6.083830944357138
scalar f126 = (f125/f124-1)*100
display "LA_pct = " %20.6f f126
* f127 = MA_pq25; expected 4870524170.656
quietly summarize value if role == "MA_pq25"
scalar f127 = r(sum)
display "MA_pq25 = " %20.6f f127
* f128 = MA_q25; expected 16118419.76
quietly summarize value if role == "MA_q25"
scalar f128 = r(sum)
display "MA_q25 = " %20.6f f128
* f129 = MA_pq26; expected 5067326912.608
quietly summarize value if role == "MA_pq26"
scalar f129 = r(sum)
display "MA_pq26 = " %20.6f f129
* f130 = MA_q26; expected 16737355.28
quietly summarize value if role == "MA_q26"
scalar f130 = r(sum)
display "MA_q26 = " %20.6f f130
* f131 = MA_p25; expected 302.17131971850324
scalar f131 = f127/f128
display "MA_p25 = " %20.6f f131
* f132 = MA_p26; expected 302.75553262964496
scalar f132 = f129/f130
display "MA_p26 = " %20.6f f132
* f133 = MA_pct; expected 0.19333830612580094
scalar f133 = (f132/f131-1)*100
display "MA_pct = " %20.6f f133
* f134 = MD_pq25; expected 4104089974.325
quietly summarize value if role == "MD_pq25"
scalar f134 = r(sum)
display "MD_pq25 = " %20.6f f134
* f135 = MD_q25; expected 21449036.52
quietly summarize value if role == "MD_q25"
scalar f135 = r(sum)
display "MD_q25 = " %20.6f f135
* f136 = MD_pq26; expected 4694781830.337
quietly summarize value if role == "MD_pq26"
scalar f136 = r(sum)
display "MD_pq26 = " %20.6f f136
* f137 = MD_q26; expected 22006676.37
quietly summarize value if role == "MD_q26"
scalar f137 = r(sum)
display "MD_q26 = " %20.6f f137
* f138 = MD_p25; expected 191.34146051260487
scalar f138 = f134/f135
display "MD_p25 = " %20.6f f138
* f139 = MD_p26; expected 213.33443321486894
scalar f139 = f136/f137
display "MD_p26 = " %20.6f f139
* f140 = MD_pct; expected 11.494096806486564
scalar f140 = (f139/f138-1)*100
display "MD_pct = " %20.6f f140
* f141 = ME_pq25; expected 1011226805.135
quietly summarize value if role == "ME_pq25"
scalar f141 = r(sum)
display "ME_pq25 = " %20.6f f141
* f142 = ME_q25; expected 3676116.9899999998
quietly summarize value if role == "ME_q25"
scalar f142 = r(sum)
display "ME_q25 = " %20.6f f142
* f143 = ME_pq26; expected 1099196204.242
quietly summarize value if role == "ME_pq26"
scalar f143 = r(sum)
display "ME_pq26 = " %20.6f f143
* f144 = ME_q26; expected 3624203.0
quietly summarize value if role == "ME_q26"
scalar f144 = r(sum)
display "ME_q26 = " %20.6f f144
* f145 = ME_p25; expected 275.080147853238
scalar f145 = f141/f142
display "ME_p25 = " %20.6f f145
* f146 = ME_p26; expected 303.2932217764844
scalar f146 = f143/f144
display "ME_p26 = " %20.6f f146
* f147 = ME_pct; expected 10.256310440220794
scalar f147 = (f146/f145-1)*100
display "ME_pct = " %20.6f f147
* f148 = MI_pq25; expected 5317445578.667
quietly summarize value if role == "MI_pq25"
scalar f148 = r(sum)
display "MI_pq25 = " %20.6f f148
* f149 = MI_q25; expected 26508842.34
quietly summarize value if role == "MI_q25"
scalar f149 = r(sum)
display "MI_q25 = " %20.6f f149
* f150 = MI_pq26; expected 5812571699.65
quietly summarize value if role == "MI_pq26"
scalar f150 = r(sum)
display "MI_pq26 = " %20.6f f150
* f151 = MI_q26; expected 26568824.21
quietly summarize value if role == "MI_q26"
scalar f151 = r(sum)
display "MI_q26 = " %20.6f f151
* f152 = MI_p25; expected 200.59139175019138
scalar f152 = f148/f149
display "MI_p25 = " %20.6f f152
* f153 = MI_p26; expected 218.77414121556265
scalar f153 = f150/f151
display "MI_p26 = " %20.6f f153
* f154 = MI_pct; expected 9.0645711696419
scalar f154 = (f153/f152-1)*100
display "MI_pct = " %20.6f f154
* f155 = MN_pq25; expected 2812525142.645
quietly summarize value if role == "MN_pq25"
scalar f155 = r(sum)
display "MN_pq25 = " %20.6f f155
* f156 = MN_q25; expected 17681723.5
quietly summarize value if role == "MN_q25"
scalar f156 = r(sum)
display "MN_q25 = " %20.6f f156
* f157 = MN_pq26; expected 2983706983.277
quietly summarize value if role == "MN_pq26"
scalar f157 = r(sum)
display "MN_pq26 = " %20.6f f157
* f158 = MN_q26; expected 18041782.31
quietly summarize value if role == "MN_q26"
scalar f158 = r(sum)
display "MN_q26 = " %20.6f f158
* f159 = MN_p25; expected 159.06397035588753
scalar f159 = f155/f156
display "MN_p25 = " %20.6f f159
* f160 = MN_p26; expected 165.3776180207664
scalar f160 = f157/f158
display "MN_p26 = " %20.6f f160
* f161 = MN_pct; expected 3.969250642211919
scalar f161 = (f160/f159-1)*100
display "MN_pct = " %20.6f f161
* f162 = MO_pq25; expected 3882893884.388
quietly summarize value if role == "MO_pq25"
scalar f162 = r(sum)
display "MO_pq25 = " %20.6f f162
* f163 = MO_q25; expected 28650958.39
quietly summarize value if role == "MO_q25"
scalar f163 = r(sum)
display "MO_q25 = " %20.6f f163
* f164 = MO_pq26; expected 4218100799.956
quietly summarize value if role == "MO_pq26"
scalar f164 = r(sum)
display "MO_pq26 = " %20.6f f164
* f165 = MO_q26; expected 29104654.45
quietly summarize value if role == "MO_q26"
scalar f165 = r(sum)
display "MO_q26 = " %20.6f f165
* f166 = MO_p25; expected 135.5240488479869
scalar f166 = f162/f163
display "MO_p25 = " %20.6f f166
* f167 = MO_p26; expected 144.9287366459697
scalar f167 = f164/f165
display "MO_p26 = " %20.6f f167
* f168 = MO_pct; expected 6.939497364435843
scalar f168 = (f167/f166-1)*100
display "MO_pct = " %20.6f f168
* f169 = MS_pq25; expected 2087895392.5619998
quietly summarize value if role == "MS_pq25"
scalar f169 = r(sum)
display "MS_pq25 = " %20.6f f169
* f170 = MS_q25; expected 15045389.53
quietly summarize value if role == "MS_q25"
scalar f170 = r(sum)
display "MS_q25 = " %20.6f f170
* f171 = MS_pq26; expected 2295186663.009
quietly summarize value if role == "MS_pq26"
scalar f171 = r(sum)
display "MS_pq26 = " %20.6f f171
* f172 = MS_q26; expected 15323555.52
quietly summarize value if role == "MS_q26"
scalar f172 = r(sum)
display "MS_q26 = " %20.6f f172
* f173 = MS_p25; expected 138.773103109016
scalar f173 = f169/f170
display "MS_p25 = " %20.6f f173
* f174 = MS_p26; expected 149.78159996962637
scalar f174 = f171/f172
display "MS_p26 = " %20.6f f174
* f175 = MS_pct; expected 7.93273092118032
scalar f175 = (f174/f173-1)*100
display "MS_pct = " %20.6f f175
* f176 = MT_pq25; expected 570268333.622
quietly summarize value if role == "MT_pq25"
scalar f176 = r(sum)
display "MT_pq25 = " %20.6f f176
* f177 = MT_q25; expected 4410353.37
quietly summarize value if role == "MT_q25"
scalar f177 = r(sum)
display "MT_q25 = " %20.6f f177
* f178 = MT_pq26; expected 610170008.775
quietly summarize value if role == "MT_pq26"
scalar f178 = r(sum)
display "MT_pq26 = " %20.6f f178
* f179 = MT_q26; expected 4274520.13
quietly summarize value if role == "MT_q26"
scalar f179 = r(sum)
display "MT_q26 = " %20.6f f179
* f180 = MT_p25; expected 129.30218641913493
scalar f180 = f176/f177
display "MT_p25 = " %20.6f f180
* f181 = MT_p26; expected 142.7458498774224
scalar f181 = f178/f179
display "MT_p26 = " %20.6f f181
* f182 = MT_pct; expected 10.397089044348885
scalar f182 = (f181/f180-1)*100
display "MT_pct = " %20.6f f182
* f183 = NC_pq25; expected 6949661409.223001
quietly summarize value if role == "NC_pq25"
scalar f183 = r(sum)
display "NC_pq25 = " %20.6f f183
* f184 = NC_q25; expected 49898966.45
quietly summarize value if role == "NC_q25"
scalar f184 = r(sum)
display "NC_q25 = " %20.6f f184
* f185 = NC_pq26; expected 7773377518.072
quietly summarize value if role == "NC_pq26"
scalar f185 = r(sum)
display "NC_pq26 = " %20.6f f185
* f186 = NC_q26; expected 51829787.78
quietly summarize value if role == "NC_q26"
scalar f186 = r(sum)
display "NC_q26 = " %20.6f f186
* f187 = NC_p25; expected 139.27465644377088
scalar f187 = f183/f184
display "NC_p25 = " %20.6f f187
* f188 = NC_p26; expected 149.97895710218552
scalar f188 = f185/f186
display "NC_p26 = " %20.6f f188
* f189 = NC_pct; expected 7.685749103058281
scalar f189 = (f188/f187-1)*100
display "NC_pct = " %20.6f f189
* f190 = ND_pq25; expected 446418636.864
quietly summarize value if role == "ND_pq25"
scalar f190 = r(sum)
display "ND_pq25 = " %20.6f f190
* f191 = ND_q25; expected 3769784.18
quietly summarize value if role == "ND_q25"
scalar f191 = r(sum)
display "ND_q25 = " %20.6f f191
* f192 = ND_pq26; expected 481503506.852
quietly summarize value if role == "ND_pq26"
scalar f192 = r(sum)
display "ND_pq26 = " %20.6f f192
* f193 = ND_q26; expected 3816111.7800000003
quietly summarize value if role == "ND_q26"
scalar f193 = r(sum)
display "ND_q26 = " %20.6f f193
* f194 = ND_p25; expected 118.42021069333471
scalar f194 = f190/f191
display "ND_p25 = " %20.6f f194
* f195 = ND_p26; expected 126.1764682511475
scalar f195 = f192/f193
display "ND_p26 = " %20.6f f195
* f196 = ND_pct; expected 6.549775171316563
scalar f196 = (f195/f194-1)*100
display "ND_pct = " %20.6f f196
* f197 = NE_pq25; expected 998815701.033
quietly summarize value if role == "NE_pq25"
scalar f197 = r(sum)
display "NE_pq25 = " %20.6f f197
* f198 = NE_q25; expected 8261285.9
quietly summarize value if role == "NE_q25"
scalar f198 = r(sum)
display "NE_q25 = " %20.6f f198
* f199 = NE_pq26; expected 1082996445.323
quietly summarize value if role == "NE_pq26"
scalar f199 = r(sum)
display "NE_pq26 = " %20.6f f199
* f200 = NE_q26; expected 8311969.65
quietly summarize value if role == "NE_q26"
scalar f200 = r(sum)
display "NE_q26 = " %20.6f f200
* f201 = NE_p25; expected 120.90317574325807
scalar f201 = f197/f198
display "NE_p25 = " %20.6f f201
* f202 = NE_p26; expected 130.2935995829821
scalar f202 = f199/f200
display "NE_p26 = " %20.6f f202
* f203 = NE_pct; expected 7.766895933043894
scalar f203 = (f202/f201-1)*100
display "NE_pct = " %20.6f f203
* f204 = NH_pq25; expected 910010890.29
quietly summarize value if role == "NH_pq25"
scalar f204 = r(sum)
display "NH_pq25 = " %20.6f f204
* f205 = NH_q25; expected 3826800.62
quietly summarize value if role == "NH_q25"
scalar f205 = r(sum)
display "NH_q25 = " %20.6f f205
* f206 = NH_pq26; expected 1062597847.6489999
quietly summarize value if role == "NH_pq26"
scalar f206 = r(sum)
display "NH_pq26 = " %20.6f f206
* f207 = NH_q26; expected 3917766.66
quietly summarize value if role == "NH_q26"
scalar f207 = r(sum)
display "NH_q26 = " %20.6f f207
* f208 = NH_p25; expected 237.7993997215355
scalar f208 = f204/f205
display "NH_p25 = " %20.6f f208
* f209 = NH_p26; expected 271.22540464137796
scalar f209 = f206/f207
display "NH_p26 = " %20.6f f209
* f210 = NH_pct; expected 14.056387425277151
scalar f210 = (f209/f208-1)*100
display "NH_pct = " %20.6f f210
* f211 = NJ_pq25; expected 5358116159.955
quietly summarize value if role == "NJ_pq25"
scalar f211 = r(sum)
display "NJ_pq25 = " %20.6f f211
* f212 = NJ_q25; expected 23898895.8
quietly summarize value if role == "NJ_q25"
scalar f212 = r(sum)
display "NJ_q25 = " %20.6f f212
* f213 = NJ_pq26; expected 5911472779.273001
quietly summarize value if role == "NJ_pq26"
scalar f213 = r(sum)
display "NJ_pq26 = " %20.6f f213
* f214 = NJ_q26; expected 24487093.68
quietly summarize value if role == "NJ_q26"
scalar f214 = r(sum)
display "NJ_q26 = " %20.6f f214
* f215 = NJ_p25; expected 224.1993188637192
scalar f215 = f211/f212
display "NJ_p25 = " %20.6f f215
* f216 = NJ_p26; expected 241.4117762003433
scalar f216 = f213/f214
display "NJ_p26 = " %20.6f f216
* f217 = NJ_pct; expected 7.677301351252885
scalar f217 = (f216/f215-1)*100
display "NJ_pct = " %20.6f f217
* f218 = NV_pq25; expected 1486391319.446
quietly summarize value if role == "NV_pq25"
scalar f218 = r(sum)
display "NV_pq25 = " %20.6f f218
* f219 = NV_q25; expected 11329025.08
quietly summarize value if role == "NV_q25"
scalar f219 = r(sum)
display "NV_q25 = " %20.6f f219
* f220 = NV_pq26; expected 1632477195.993
quietly summarize value if role == "NV_pq26"
scalar f220 = r(sum)
display "NV_pq26 = " %20.6f f220
* f221 = NV_q26; expected 12230290.48
quietly summarize value if role == "NV_q26"
scalar f221 = r(sum)
display "NV_q26 = " %20.6f f221
* f222 = NV_p25; expected 131.20205039267157
scalar f222 = f218/f219
display "NV_p25 = " %20.6f f222
* f223 = NV_p26; expected 133.47820304534582
scalar f223 = f220/f221
display "NV_p26 = " %20.6f f223
* f224 = NV_pct; expected 1.7348453365340077
scalar f224 = (f223/f222-1)*100
display "NV_pct = " %20.6f f224
* f225 = NY_pq25; expected 10684151805.007
quietly summarize value if role == "NY_pq25"
scalar f225 = r(sum)
display "NY_pq25 = " %20.6f f225
* f226 = NY_q25; expected 40751981.75
quietly summarize value if role == "NY_q25"
scalar f226 = r(sum)
display "NY_q25 = " %20.6f f226
* f227 = NY_pq26; expected 12066350196.5
quietly summarize value if role == "NY_pq26"
scalar f227 = r(sum)
display "NY_pq26 = " %20.6f f227
* f228 = NY_q26; expected 41366994.68
quietly summarize value if role == "NY_q26"
scalar f228 = r(sum)
display "NY_q26 = " %20.6f f228
* f229 = NY_p25; expected 262.1750242859539
scalar f229 = f225/f226
display "NY_p25 = " %20.6f f229
* f230 = NY_p26; expected 291.6902784415665
scalar f230 = f227/f228
display "NY_p26 = " %20.6f f230
* f231 = NY_pct; expected 11.257843585978012
scalar f231 = (f230/f229-1)*100
display "NY_pct = " %20.6f f231
* f232 = OH_pq25; expected 6958307082.916
quietly summarize value if role == "OH_pq25"
scalar f232 = r(sum)
display "OH_pq25 = " %20.6f f232
* f233 = OH_q25; expected 41604412.26
quietly summarize value if role == "OH_q25"
scalar f233 = r(sum)
display "OH_q25 = " %20.6f f233
* f234 = OH_pq26; expected 7829786096.889
quietly summarize value if role == "OH_pq26"
scalar f234 = r(sum)
display "OH_pq26 = " %20.6f f234
* f235 = OH_q26; expected 41553351.57
quietly summarize value if role == "OH_q26"
scalar f235 = r(sum)
display "OH_q26 = " %20.6f f235
* f236 = OH_p25; expected 167.24925806982188
scalar f236 = f232/f233
display "OH_p25 = " %20.6f f236
* f237 = OH_p26; expected 188.42730612713848
scalar f237 = f234/f235
display "OH_p26 = " %20.6f f237
* f238 = OH_pct; expected 12.662566221056327
scalar f238 = (f237/f236-1)*100
display "OH_pct = " %20.6f f238
* f239 = OK_pq25; expected 2516890902.303
quietly summarize value if role == "OK_pq25"
scalar f239 = r(sum)
display "OK_pq25 = " %20.6f f239
* f240 = OK_q25; expected 19120501.39
quietly summarize value if role == "OK_q25"
scalar f240 = r(sum)
display "OK_q25 = " %20.6f f240
* f241 = OK_pq26; expected 2853204629.36
quietly summarize value if role == "OK_pq26"
scalar f241 = r(sum)
display "OK_pq26 = " %20.6f f241
* f242 = OK_q26; expected 20371802.64
quietly summarize value if role == "OK_q26"
scalar f242 = r(sum)
display "OK_q26 = " %20.6f f242
* f243 = OK_p25; expected 131.63310160994683
scalar f243 = f239/f240
display "OK_p25 = " %20.6f f243
* f244 = OK_p26; expected 140.05656150220784
scalar f244 = f241/f242
display "OK_p26 = " %20.6f f244
* f245 = OK_pct; expected 6.39919578680237
scalar f245 = (f244/f243-1)*100
display "OK_pct = " %20.6f f245
* f246 = OR_pq25; expected 2270254240.882
quietly summarize value if role == "OR_pq25"
scalar f246 = r(sum)
display "OR_pq25 = " %20.6f f246
* f247 = OR_q25; expected 14715065.01
quietly summarize value if role == "OR_q25"
scalar f247 = r(sum)
display "OR_q25 = " %20.6f f247
* f248 = OR_pq26; expected 2201323515.049
quietly summarize value if role == "OR_pq26"
scalar f248 = r(sum)
display "OR_pq26 = " %20.6f f248
* f249 = OR_q26; expected 14213509.29
quietly summarize value if role == "OR_q26"
scalar f249 = r(sum)
display "OR_q26 = " %20.6f f249
* f250 = OR_p25; expected 154.28095216291538
scalar f250 = f246/f247
display "OR_p25 = " %20.6f f250
* f251 = OR_p26; expected 154.875440690622
scalar f251 = f248/f249
display "OR_p26 = " %20.6f f251
* f252 = OR_pct; expected 0.38532853172883463
scalar f252 = (f251/f250-1)*100
display "OR_pct = " %20.6f f252
* f253 = PA_pq25; expected 8108917481.157
quietly summarize value if role == "PA_pq25"
scalar f253 = r(sum)
display "PA_pq25 = " %20.6f f253
* f254 = PA_q25; expected 42667628.36
quietly summarize value if role == "PA_q25"
scalar f254 = r(sum)
display "PA_q25 = " %20.6f f254
* f255 = PA_pq26; expected 9131065464.712
quietly summarize value if role == "PA_pq26"
scalar f255 = r(sum)
display "PA_pq26 = " %20.6f f255
* f256 = PA_q26; expected 42982470.0
quietly summarize value if role == "PA_q26"
scalar f256 = r(sum)
display "PA_q26 = " %20.6f f256
* f257 = PA_p25; expected 190.04846983149733
scalar f257 = f253/f254
display "PA_p25 = " %20.6f f257
* f258 = PA_p26; expected 212.43696476056402
scalar f258 = f255/f256
display "PA_p26 = " %20.6f f258
* f259 = PA_pct; expected 11.78041314877043
scalar f259 = (f258/f257-1)*100
display "PA_pct = " %20.6f f259
* f260 = RI_pq25; expected 706797260.638
quietly summarize value if role == "RI_pq25"
scalar f260 = r(sum)
display "RI_pq25 = " %20.6f f260
* f261 = RI_q25; expected 2435265.52
quietly summarize value if role == "RI_q25"
scalar f261 = r(sum)
display "RI_q25 = " %20.6f f261
* f262 = RI_pq26; expected 728610020.161
quietly summarize value if role == "RI_pq26"
scalar f262 = r(sum)
display "RI_pq26 = " %20.6f f262
* f263 = RI_q26; expected 2500618.65
quietly summarize value if role == "RI_q26"
scalar f263 = r(sum)
display "RI_q26 = " %20.6f f263
* f264 = RI_p25; expected 290.2341674176046
scalar f264 = f260/f261
display "RI_p25 = " %20.6f f264
* f265 = RI_p26; expected 291.371905172746
scalar f265 = f262/f263
display "RI_p26 = " %20.6f f265
* f266 = RI_pct; expected 0.39200682857725155
scalar f266 = (f265/f264-1)*100
display "RI_pct = " %20.6f f266
* f267 = SC_pq25; expected 3955550937.253
quietly summarize value if role == "SC_pq25"
scalar f267 = r(sum)
display "SC_pq25 = " %20.6f f267
* f268 = SC_q25; expected 26314768.7
quietly summarize value if role == "SC_q25"
scalar f268 = r(sum)
display "SC_q25 = " %20.6f f268
* f269 = SC_pq26; expected 4372340362.316
quietly summarize value if role == "SC_pq26"
scalar f269 = r(sum)
display "SC_pq26 = " %20.6f f269
* f270 = SC_q26; expected 27375595.89
quietly summarize value if role == "SC_q26"
scalar f270 = r(sum)
display "SC_q26 = " %20.6f f270
* f271 = SC_p25; expected 150.3167663127892
scalar f271 = f267/f268
display "SC_p25 = " %20.6f f271
* f272 = SC_p26; expected 159.71671922265506
scalar f272 = f269/f270
display "SC_p26 = " %20.6f f272
* f273 = SC_pct; expected 6.253429434681812
scalar f273 = (f272/f271-1)*100
display "SC_pct = " %20.6f f273
* f274 = SD_pq25; expected 534533787.937
quietly summarize value if role == "SD_pq25"
scalar f274 = r(sum)
display "SD_pq25 = " %20.6f f274
* f275 = SD_q25; expected 4007793.2800000003
quietly summarize value if role == "SD_q25"
scalar f275 = r(sum)
display "SD_q25 = " %20.6f f275
* f276 = SD_pq26; expected 598385289.147
quietly summarize value if role == "SD_pq26"
scalar f276 = r(sum)
display "SD_pq26 = " %20.6f f276
* f277 = SD_q26; expected 4056695.75
quietly summarize value if role == "SD_q26"
scalar f277 = r(sum)
display "SD_q26 = " %20.6f f277
* f278 = SD_p25; expected 133.37359254641996
scalar f278 = f274/f275
display "SD_p25 = " %20.6f f278
* f279 = SD_p26; expected 147.50558731129885
scalar f279 = f276/f277
display "SD_p26 = " %20.6f f279
* f280 = SD_pct; expected 10.595796735369746
scalar f280 = (f279/f278-1)*100
display "SD_pct = " %20.6f f280
* f281 = TN_pq25; expected 4698724994.719
quietly summarize value if role == "TN_pq25"
scalar f281 = r(sum)
display "TN_pq25 = " %20.6f f281
* f282 = TN_q25; expected 35472983.11
quietly summarize value if role == "TN_q25"
scalar f282 = r(sum)
display "TN_q25 = " %20.6f f282
* f283 = TN_pq26; expected 4985341580.976
quietly summarize value if role == "TN_pq26"
scalar f283 = r(sum)
display "TN_pq26 = " %20.6f f283
* f284 = TN_q26; expected 36307236.58
quietly summarize value if role == "TN_q26"
scalar f284 = r(sum)
display "TN_q26 = " %20.6f f284
* f285 = TN_p25; expected 132.45925723665476
scalar f285 = f281/f282
display "TN_p25 = " %20.6f f285
* f286 = TN_p26; expected 137.3098602530989
scalar f286 = f283/f284
display "TN_p26 = " %20.6f f286
* f287 = TN_pct; expected 3.661958490207984
scalar f287 = (f286/f285-1)*100
display "TN_pct = " %20.6f f287
* f288 = TX_pq25; expected 20453189739.537
quietly summarize value if role == "TX_pq25"
scalar f288 = r(sum)
display "TX_pq25 = " %20.6f f288
* f289 = TX_q25; expected 134110983.62
quietly summarize value if role == "TX_q25"
scalar f289 = r(sum)
display "TX_q25 = " %20.6f f289
* f290 = TX_pq26; expected 22254527158.26
quietly summarize value if role == "TX_pq26"
scalar f290 = r(sum)
display "TX_pq26 = " %20.6f f290
* f291 = TX_q26; expected 138964799.19
quietly summarize value if role == "TX_q26"
scalar f291 = r(sum)
display "TX_q26 = " %20.6f f291
* f292 = TX_p25; expected 152.5094305287521
scalar f292 = f288/f289
display "TX_p25 = " %20.6f f292
* f293 = TX_p26; expected 160.1450675852986
scalar f293 = f290/f291
display "TX_p26 = " %20.6f f293
* f294 = TX_pct; expected 5.006665509190911
scalar f294 = (f293/f292-1)*100
display "TX_pct = " %20.6f f294
* f295 = UT_pq25; expected 1216491973.158
quietly summarize value if role == "UT_pq25"
scalar f295 = r(sum)
display "UT_pq25 = " %20.6f f295
* f296 = UT_q25; expected 9379214.23
quietly summarize value if role == "UT_q25"
scalar f296 = r(sum)
display "UT_q25 = " %20.6f f296
* f297 = UT_pq26; expected 1285420902.428
quietly summarize value if role == "UT_pq26"
scalar f297 = r(sum)
display "UT_pq26 = " %20.6f f297
* f298 = UT_q26; expected 9729479.02
quietly summarize value if role == "UT_q26"
scalar f298 = r(sum)
display "UT_q26 = " %20.6f f298
* f299 = UT_p25; expected 129.7008409581876
scalar f299 = f295/f296
display "UT_p25 = " %20.6f f299
* f300 = UT_p26; expected 132.1161081477927
scalar f300 = f297/f298
display "UT_p26 = " %20.6f f300
* f301 = UT_pct; expected 1.86218313756632
scalar f301 = (f300/f299-1)*100
display "UT_pct = " %20.6f f301
* f302 = VA_pq25; expected 5459078930.153
quietly summarize value if role == "VA_pq25"
scalar f302 = r(sum)
display "VA_pq25 = " %20.6f f302
* f303 = VA_q25; expected 36057042.410000004
quietly summarize value if role == "VA_q25"
scalar f303 = r(sum)
display "VA_q25 = " %20.6f f303
* f304 = VA_pq26; expected 6298451703.877
quietly summarize value if role == "VA_pq26"
scalar f304 = r(sum)
display "VA_pq26 = " %20.6f f304
* f305 = VA_q26; expected 36987917.48
quietly summarize value if role == "VA_q26"
scalar f305 = r(sum)
display "VA_q26 = " %20.6f f305
* f306 = VA_p25; expected 151.40118449202
scalar f306 = f302/f303
display "VA_p25 = " %20.6f f306
* f307 = VA_p26; expected 170.2840314619681
scalar f307 = f304/f305
display "VA_p26 = " %20.6f f307
* f308 = VA_pct; expected 12.47206026379759
scalar f308 = (f307/f306-1)*100
display "VA_pct = " %20.6f f308
* f309 = VT_pq25; expected 372299341.15999997
quietly summarize value if role == "VT_pq25"
scalar f309 = r(sum)
display "VT_pq25 = " %20.6f f309
* f310 = VT_q25; expected 1659696.44
quietly summarize value if role == "VT_q25"
scalar f310 = r(sum)
display "VT_q25 = " %20.6f f310
* f311 = VT_pq26; expected 398998515.805
quietly summarize value if role == "VT_pq26"
scalar f311 = r(sum)
display "VT_pq26 = " %20.6f f311
* f312 = VT_q26; expected 1661314.69
quietly summarize value if role == "VT_q26"
scalar f312 = r(sum)
display "VT_q26 = " %20.6f f312
* f313 = VT_p25; expected 224.317731958261
scalar f313 = f309/f310
display "VT_p25 = " %20.6f f313
* f314 = VT_p26; expected 240.17034112001986
scalar f314 = f311/f312
display "VT_p26 = " %20.6f f314
* f315 = VT_pct; expected 7.067033454452254
scalar f315 = (f314/f313-1)*100
display "VT_pct = " %20.6f f315
* f316 = WA_pq25; expected 3756264843.609
quietly summarize value if role == "WA_pq25"
scalar f316 = r(sum)
display "WA_pq25 = " %20.6f f316
* f317 = WA_q25; expected 28914958.64
quietly summarize value if role == "WA_q25"
scalar f317 = r(sum)
display "WA_q25 = " %20.6f f317
* f318 = WA_pq26; expected 4104682045.5950003
quietly summarize value if role == "WA_pq26"
scalar f318 = r(sum)
display "WA_pq26 = " %20.6f f318
* f319 = WA_q26; expected 28372061.32
quietly summarize value if role == "WA_q26"
scalar f319 = r(sum)
display "WA_q26 = " %20.6f f319
* f320 = WA_p25; expected 129.90732203271102
scalar f320 = f316/f317
display "WA_p25 = " %20.6f f320
* f321 = WA_p26; expected 144.67338129928305
scalar f321 = f318/f319
display "WA_p26 = " %20.6f f321
* f322 = WA_pct; expected 11.366610469311267
scalar f322 = (f321/f320-1)*100
display "WA_pct = " %20.6f f322
* f323 = WI_pq25; expected 3158339190.333
quietly summarize value if role == "WI_pq25"
scalar f323 = r(sum)
display "WI_pq25 = " %20.6f f323
* f324 = WI_q25; expected 17464957.25
quietly summarize value if role == "WI_q25"
scalar f324 = r(sum)
display "WI_q25 = " %20.6f f324
* f325 = WI_pq26; expected 3371918743.656
quietly summarize value if role == "WI_pq26"
scalar f325 = r(sum)
display "WI_pq26 = " %20.6f f325
* f326 = WI_q26; expected 17661087.17
quietly summarize value if role == "WI_q26"
scalar f326 = r(sum)
display "WI_q26 = " %20.6f f326
* f327 = WI_p25; expected 180.83864421328602
scalar f327 = f323/f324
display "WI_p25 = " %20.6f f327
* f328 = WI_p26; expected 190.92362271920092
scalar f328 = f325/f326
display "WI_p26 = " %20.6f f328
* f329 = WI_pct; expected 5.57678285511829
scalar f329 = (f328/f327-1)*100
display "WI_pct = " %20.6f f329
* f330 = WV_pq25; expected 1290632866.753
quietly summarize value if role == "WV_pq25"
scalar f330 = r(sum)
display "WV_pq25 = " %20.6f f330
* f331 = WV_q25; expected 8369214.72
quietly summarize value if role == "WV_q25"
scalar f331 = r(sum)
display "WV_q25 = " %20.6f f331
* f332 = WV_pq26; expected 1306549097.453
quietly summarize value if role == "WV_pq26"
scalar f332 = r(sum)
display "WV_pq26 = " %20.6f f332
* f333 = WV_q26; expected 8354956.13
quietly summarize value if role == "WV_q26"
scalar f333 = r(sum)
display "WV_q26 = " %20.6f f333
* f334 = WV_p25; expected 154.2119434059639
scalar f334 = f330/f331
display "WV_p25 = " %20.6f f334
* f335 = WV_p26; expected 156.3801266127055
scalar f335 = f332/f333
display "WV_p26 = " %20.6f f335
* f336 = WV_pct; expected 1.405976190205882
scalar f336 = (f335/f334-1)*100
display "WV_pct = " %20.6f f336
* f337 = WY_pq25; expected 294673159.72
quietly summarize value if role == "WY_pq25"
scalar f337 = r(sum)
display "WY_pq25 = " %20.6f f337
* f338 = WY_q25; expected 2226183.79
quietly summarize value if role == "WY_q25"
scalar f338 = r(sum)
display "WY_q25 = " %20.6f f338
* f339 = WY_pq26; expected 307625758.425
quietly summarize value if role == "WY_pq26"
scalar f339 = r(sum)
display "WY_pq26 = " %20.6f f339
* f340 = WY_q26; expected 2182671.67
quietly summarize value if role == "WY_q26"
scalar f340 = r(sum)
display "WY_q26 = " %20.6f f340
* f341 = WY_p25; expected 132.36695058317716
scalar f341 = f337/f338
display "WY_p25 = " %20.6f f341
* f342 = WY_p26; expected 140.9400060729244
scalar f342 = f339/f340
display "WY_p26 = " %20.6f f342
* f343 = WY_pct; expected 6.476734148498853
scalar f343 = (f342/f341-1)*100
display "WY_pct = " %20.6f f343
* f344 = US_pq25; expected 202180552955.405
quietly summarize value if role == "US_pq25"
scalar f344 = r(sum)
display "US_pq25 = " %20.6f f344
* f345 = US_q25; expected 1179674807.15
quietly summarize value if role == "US_q25"
scalar f345 = r(sum)
display "US_q25 = " %20.6f f345
* f346 = US_pq26; expected 219115898423.23398
quietly summarize value if role == "US_pq26"
scalar f346 = r(sum)
display "US_pq26 = " %20.6f f346
* f347 = US_q26; expected 1204880777.0
quietly summarize value if role == "US_q26"
scalar f347 = r(sum)
display "US_q26 = " %20.6f f347
* f348 = US_p25; expected 171.38668362669966
scalar f348 = f344/f345
display "US_p25 = " %20.6f f348
* f349 = US_p26; expected 181.85691282153635
scalar f349 = f346/f347
display "US_p26 = " %20.6f f349
* f350 = US_pct; expected 6.109126434607992
scalar f350 = (f349/f348-1)*100
display "US_pct = " %20.6f f350
