* Reprint the figures of question q15 of chain 920 from q15.csv (Stata; not run here).
* Which state gets the largest share of its electricity from the sun, and which grew that share most this year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q15.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AL_s25; expected 1066554.0
quietly summarize value if role == "AL_2025_solar"
scalar f1 = r(sum)
display "AL_s25 = " %20.6f f1
* f2 = AL_t25; expected 107920994.52
quietly summarize value if role == "AL_2025_total"
scalar f2 = r(sum)
display "AL_t25 = " %20.6f f2
* f3 = AL_s26; expected 1496503.06
quietly summarize value if role == "AL_2026_solar"
scalar f3 = r(sum)
display "AL_s26 = " %20.6f f3
* f4 = AL_t26; expected 109818869.25
quietly summarize value if role == "AL_2026_total"
scalar f4 = r(sum)
display "AL_t26 = " %20.6f f4
* f5 = AL_sh25; expected 0.9882729535098432
scalar f5 = f1/f2*100
display "AL_sh25 = " %20.6f f5
* f6 = AL_sh26; expected 1.3627012099289122
scalar f6 = f3/f4*100
display "AL_sh26 = " %20.6f f6
* f7 = AL_pts; expected 0.37442825641906896
scalar f7 = f6-f5
display "AL_pts = " %20.6f f7
* f8 = AR_s25; expected 3873357.74
quietly summarize value if role == "AR_2025_solar"
scalar f8 = r(sum)
display "AR_s25 = " %20.6f f8
* f9 = AR_t25; expected 52732571.16
quietly summarize value if role == "AR_2025_total"
scalar f9 = r(sum)
display "AR_t25 = " %20.6f f9
* f10 = AR_s26; expected 4843712.49
quietly summarize value if role == "AR_2026_solar"
scalar f10 = r(sum)
display "AR_s26 = " %20.6f f10
* f11 = AR_t26; expected 52308597.74
quietly summarize value if role == "AR_2026_total"
scalar f11 = r(sum)
display "AR_t26 = " %20.6f f11
* f12 = AR_sh25; expected 7.345285190527775
scalar f12 = f8/f9*100
display "AR_sh25 = " %20.6f f12
* f13 = AR_sh26; expected 9.25987829778134
scalar f13 = f10/f11*100
display "AR_sh26 = " %20.6f f13
* f14 = AR_pts; expected 1.9145931072535642
scalar f14 = f13-f12
display "AR_pts = " %20.6f f14
* f15 = AZ_s25; expected 12420556.26
quietly summarize value if role == "AZ_2025_solar"
scalar f15 = r(sum)
display "AZ_s25 = " %20.6f f15
* f16 = AZ_t25; expected 90097775.83
quietly summarize value if role == "AZ_2025_total"
scalar f16 = r(sum)
display "AZ_t25 = " %20.6f f16
* f17 = AZ_s26; expected 15400322.69
quietly summarize value if role == "AZ_2026_solar"
scalar f17 = r(sum)
display "AZ_s26 = " %20.6f f17
* f18 = AZ_t26; expected 92637375.33
quietly summarize value if role == "AZ_2026_total"
scalar f18 = r(sum)
display "AZ_t26 = " %20.6f f18
* f19 = AZ_sh25; expected 13.785641371919757
scalar f19 = f15/f16*100
display "AZ_sh25 = " %20.6f f19
* f20 = AZ_sh26; expected 16.62430809933872
scalar f20 = f17/f18*100
display "AZ_sh26 = " %20.6f f20
* f21 = AZ_pts; expected 2.8386667274189623
scalar f21 = f20-f19
display "AZ_pts = " %20.6f f21
* f22 = CA_s25; expected 44989443.64
quietly summarize value if role == "CA_2025_solar"
scalar f22 = r(sum)
display "CA_s25 = " %20.6f f22
* f23 = CA_t25; expected 160456000.58
quietly summarize value if role == "CA_2025_total"
scalar f23 = r(sum)
display "CA_t25 = " %20.6f f23
* f24 = CA_s26; expected 46929003.14
quietly summarize value if role == "CA_2026_solar"
scalar f24 = r(sum)
display "CA_s26 = " %20.6f f24
* f25 = CA_t26; expected 153205688.22
quietly summarize value if role == "CA_2026_total"
scalar f25 = r(sum)
display "CA_t26 = " %20.6f f25
* f26 = CA_sh25; expected 28.038492469821474
scalar f26 = f22/f23*100
display "CA_sh25 = " %20.6f f26
* f27 = CA_sh26; expected 30.631371253403454
scalar f27 = f24/f25*100
display "CA_sh26 = " %20.6f f27
* f28 = CA_pts; expected 2.5928787835819804
scalar f28 = f27-f26
display "CA_pts = " %20.6f f28
* f29 = CO_s25; expected 4462434.02
quietly summarize value if role == "CO_2025_solar"
scalar f29 = r(sum)
display "CO_s25 = " %20.6f f29
* f30 = CO_t25; expected 43576028.95
quietly summarize value if role == "CO_2025_total"
scalar f30 = r(sum)
display "CO_t25 = " %20.6f f30
* f31 = CO_s26; expected 5738089.84
quietly summarize value if role == "CO_2026_solar"
scalar f31 = r(sum)
display "CO_s26 = " %20.6f f31
* f32 = CO_t26; expected 41968103.72
quietly summarize value if role == "CO_2026_total"
scalar f32 = r(sum)
display "CO_t26 = " %20.6f f32
* f33 = CO_sh25; expected 10.240570624552054
scalar f33 = f29/f30*100
display "CO_sh25 = " %20.6f f33
* f34 = CO_sh26; expected 13.672502046513719
scalar f34 = f31/f32*100
display "CO_sh26 = " %20.6f f34
* f35 = CO_pts; expected 3.4319314219616643
scalar f35 = f34-f33
display "CO_pts = " %20.6f f35
* f36 = CT_s25; expected 547370.96
quietly summarize value if role == "CT_2025_solar"
scalar f36 = r(sum)
display "CT_s25 = " %20.6f f36
* f37 = CT_t25; expected 32832483.22
quietly summarize value if role == "CT_2025_total"
scalar f37 = r(sum)
display "CT_t25 = " %20.6f f37
* f38 = CT_s26; expected 662134.3
quietly summarize value if role == "CT_2026_solar"
scalar f38 = r(sum)
display "CT_s26 = " %20.6f f38
* f39 = CT_t26; expected 34841480.4
quietly summarize value if role == "CT_2026_total"
scalar f39 = r(sum)
display "CT_t26 = " %20.6f f39
* f40 = CT_sh25; expected 1.6671628409348198
scalar f40 = f36/f37*100
display "CT_sh25 = " %20.6f f40
* f41 = CT_sh26; expected 1.9004195355602629
scalar f41 = f38/f39*100
display "CT_sh26 = " %20.6f f41
* f42 = CT_pts; expected 0.23325669462544307
scalar f42 = f41-f40
display "CT_pts = " %20.6f f42
* f43 = DC_s25; expected 29197.0
quietly summarize value if role == "DC_2025_solar"
scalar f43 = r(sum)
display "DC_s25 = " %20.6f f43
* f44 = DC_t25; expected 152793.45
quietly summarize value if role == "DC_2025_total"
scalar f44 = r(sum)
display "DC_t25 = " %20.6f f44
* f45 = DC_s26; expected 44249.78
quietly summarize value if role == "DC_2026_solar"
scalar f45 = r(sum)
display "DC_s26 = " %20.6f f45
* f46 = DC_t26; expected 140911.55
quietly summarize value if role == "DC_2026_total"
scalar f46 = r(sum)
display "DC_t26 = " %20.6f f46
* f47 = DC_sh25; expected 19.108803420565472
scalar f47 = f43/f44*100
display "DC_sh25 = " %20.6f f47
* f48 = DC_sh26; expected 31.402521652767284
scalar f48 = f45/f46*100
display "DC_sh26 = " %20.6f f48
* f49 = DC_pts; expected 12.293718232201812
scalar f49 = f48-f47
display "DC_pts = " %20.6f f49
* f50 = DE_s25; expected 138032.2
quietly summarize value if role == "DE_2025_solar"
scalar f50 = r(sum)
display "DE_s25 = " %20.6f f50
* f51 = DE_t25; expected 4001654.22
quietly summarize value if role == "DE_2025_total"
scalar f51 = r(sum)
display "DE_t25 = " %20.6f f51
* f52 = DE_s26; expected 197586.43
quietly summarize value if role == "DE_2026_solar"
scalar f52 = r(sum)
display "DE_s26 = " %20.6f f52
* f53 = DE_t26; expected 3703074.66
quietly summarize value if role == "DE_2026_total"
scalar f53 = r(sum)
display "DE_t26 = " %20.6f f53
* f54 = DE_sh25; expected 3.4493784922776265
scalar f54 = f50/f51*100
display "DE_sh25 = " %20.6f f54
* f55 = DE_sh26; expected 5.335739841659039
scalar f55 = f52/f53*100
display "DE_sh26 = " %20.6f f55
* f56 = DE_pts; expected 1.8863613493814122
scalar f56 = f55-f54
display "DE_pts = " %20.6f f56
* f57 = FL_s25; expected 19341063.67
quietly summarize value if role == "FL_2025_solar"
scalar f57 = r(sum)
display "FL_s25 = " %20.6f f57
* f58 = FL_t25; expected 207950006.27
quietly summarize value if role == "FL_2025_total"
scalar f58 = r(sum)
display "FL_t25 = " %20.6f f58
* f59 = FL_s26; expected 21946840.55
quietly summarize value if role == "FL_2026_solar"
scalar f59 = r(sum)
display "FL_s26 = " %20.6f f59
* f60 = FL_t26; expected 211787902.58
quietly summarize value if role == "FL_2026_total"
scalar f60 = r(sum)
display "FL_t26 = " %20.6f f60
* f61 = FL_sh25; expected 9.300823797469752
scalar f61 = f57/f58*100
display "FL_sh25 = " %20.6f f61
* f62 = FL_sh26; expected 10.362650690924086
scalar f62 = f59/f60*100
display "FL_sh26 = " %20.6f f62
* f63 = FL_pts; expected 1.0618268934543345
scalar f63 = f62-f61
display "FL_pts = " %20.6f f63
* f64 = GA_s25; expected 9029704.91
quietly summarize value if role == "GA_2025_solar"
scalar f64 = r(sum)
display "GA_s25 = " %20.6f f64
* f65 = GA_t25; expected 110932098.53
quietly summarize value if role == "GA_2025_total"
scalar f65 = r(sum)
display "GA_t25 = " %20.6f f65
* f66 = GA_s26; expected 9254736.8
quietly summarize value if role == "GA_2026_solar"
scalar f66 = r(sum)
display "GA_s26 = " %20.6f f66
* f67 = GA_t26; expected 114918849.29
quietly summarize value if role == "GA_2026_total"
scalar f67 = r(sum)
display "GA_t26 = " %20.6f f67
* f68 = GA_sh25; expected 8.139848636828994
scalar f68 = f64/f65*100
display "GA_sh25 = " %20.6f f68
* f69 = GA_sh26; expected 8.053280081708342
scalar f69 = f66/f67*100
display "GA_sh26 = " %20.6f f69
* f70 = GA_pts; expected -0.08656855512065142
scalar f70 = f69-f68
display "GA_pts = " %20.6f f70
* f71 = HI_s25; expected 746373.79
quietly summarize value if role == "HI_2025_solar"
scalar f71 = r(sum)
display "HI_s25 = " %20.6f f71
* f72 = HI_t25; expected 6882002.71
quietly summarize value if role == "HI_2025_total"
scalar f72 = r(sum)
display "HI_t25 = " %20.6f f72
* f73 = HI_s26; expected 706004.3
quietly summarize value if role == "HI_2026_solar"
scalar f73 = r(sum)
display "HI_s26 = " %20.6f f73
* f74 = HI_t26; expected 6980787.43
quietly summarize value if role == "HI_2026_total"
scalar f74 = r(sum)
display "HI_t26 = " %20.6f f74
* f75 = HI_sh25; expected 10.845299274809499
scalar f75 = f71/f72*100
display "HI_sh25 = " %20.6f f75
* f76 = HI_sh26; expected 10.11353385387356
scalar f76 = f73/f74*100
display "HI_sh26 = " %20.6f f76
* f77 = HI_pts; expected -0.7317654209359379
scalar f77 = f76-f75
display "HI_pts = " %20.6f f77
* f78 = IA_s25; expected 1101421.92
quietly summarize value if role == "IA_2025_solar"
scalar f78 = r(sum)
display "IA_s25 = " %20.6f f78
* f79 = IA_t25; expected 54197280.36
quietly summarize value if role == "IA_2025_total"
scalar f79 = r(sum)
display "IA_t25 = " %20.6f f79
* f80 = IA_s26; expected 1105443.26
quietly summarize value if role == "IA_2026_solar"
scalar f80 = r(sum)
display "IA_s26 = " %20.6f f80
* f81 = IA_t26; expected 55709683.86
quietly summarize value if role == "IA_2026_total"
scalar f81 = r(sum)
display "IA_t26 = " %20.6f f81
* f82 = IA_sh25; expected 2.032245737579294
scalar f82 = f78/f79*100
display "IA_sh25 = " %20.6f f82
* f83 = IA_sh26; expected 1.984292825602834
scalar f83 = f80/f81*100
display "IA_sh26 = " %20.6f f83
* f84 = IA_pts; expected -0.04795291197646012
scalar f84 = f83-f82
display "IA_pts = " %20.6f f84
* f85 = ID_s25; expected 1399068.0
quietly summarize value if role == "ID_2025_solar"
scalar f85 = r(sum)
display "ID_s25 = " %20.6f f85
* f86 = ID_t25; expected 16089143.94
quietly summarize value if role == "ID_2025_total"
scalar f86 = r(sum)
display "ID_t25 = " %20.6f f86
* f87 = ID_s26; expected 1628741.41
quietly summarize value if role == "ID_2026_solar"
scalar f87 = r(sum)
display "ID_s26 = " %20.6f f87
* f88 = ID_t26; expected 16355971.44
quietly summarize value if role == "ID_2026_total"
scalar f88 = r(sum)
display "ID_t26 = " %20.6f f88
* f89 = ID_sh25; expected 8.695726790794067
scalar f89 = f85/f86*100
display "ID_sh25 = " %20.6f f89
* f90 = ID_sh26; expected 9.95808421392059
scalar f90 = f87/f88*100
display "ID_sh26 = " %20.6f f90
* f91 = ID_pts; expected 1.262357423126522
scalar f91 = f90-f89
display "ID_pts = " %20.6f f91
* f92 = IL_s25; expected 5510318.28
quietly summarize value if role == "IL_2025_solar"
scalar f92 = r(sum)
display "IL_s25 = " %20.6f f92
* f93 = IL_t25; expected 143856392.34
quietly summarize value if role == "IL_2025_total"
scalar f93 = r(sum)
display "IL_t25 = " %20.6f f93
* f94 = IL_s26; expected 8595158.22
quietly summarize value if role == "IL_2026_solar"
scalar f94 = r(sum)
display "IL_s26 = " %20.6f f94
* f95 = IL_t26; expected 149877638.69
quietly summarize value if role == "IL_2026_total"
scalar f95 = r(sum)
display "IL_t26 = " %20.6f f95
* f96 = IL_sh25; expected 3.8304299102514254
scalar f96 = f92/f93*100
display "IL_sh25 = " %20.6f f96
* f97 = IL_sh26; expected 5.734783584212873
scalar f97 = f94/f95*100
display "IL_sh26 = " %20.6f f97
* f98 = IL_pts; expected 1.9043536739614475
scalar f98 = f97-f96
display "IL_pts = " %20.6f f98
* f99 = IN_s25; expected 5374975.07
quietly summarize value if role == "IN_2025_solar"
scalar f99 = r(sum)
display "IN_s25 = " %20.6f f99
* f100 = IN_t25; expected 80927632.97
quietly summarize value if role == "IN_2025_total"
scalar f100 = r(sum)
display "IN_t25 = " %20.6f f100
* f101 = IN_s26; expected 7781625.399999999
quietly summarize value if role == "IN_2026_solar"
scalar f101 = r(sum)
display "IN_s26 = " %20.6f f101
* f102 = IN_t26; expected 83379040.11
quietly summarize value if role == "IN_2026_total"
scalar f102 = r(sum)
display "IN_t26 = " %20.6f f102
* f103 = IN_sh25; expected 6.64170552472789
scalar f103 = f99/f100*100
display "IN_sh25 = " %20.6f f103
* f104 = IN_sh26; expected 9.332831596206773
scalar f104 = f101/f102*100
display "IN_sh26 = " %20.6f f104
* f105 = IN_pts; expected 2.691126071478883
scalar f105 = f104-f103
display "IN_pts = " %20.6f f105
* f106 = KS_s25; expected 327573.07
quietly summarize value if role == "KS_2025_solar"
scalar f106 = r(sum)
display "KS_s25 = " %20.6f f106
* f107 = KS_t25; expected 48266077.64
quietly summarize value if role == "KS_2025_total"
scalar f107 = r(sum)
display "KS_t25 = " %20.6f f107
* f108 = KS_s26; expected 713778.47
quietly summarize value if role == "KS_2026_solar"
scalar f108 = r(sum)
display "KS_s26 = " %20.6f f108
* f109 = KS_t26; expected 50201477.74
quietly summarize value if role == "KS_2026_total"
scalar f109 = r(sum)
display "KS_t26 = " %20.6f f109
* f110 = KS_sh25; expected 0.6786817699239088
scalar f110 = f106/f107*100
display "KS_sh25 = " %20.6f f110
* f111 = KS_sh26; expected 1.4218276077384648
scalar f111 = f108/f109*100
display "KS_sh26 = " %20.6f f111
* f112 = KS_pts; expected 0.743145837814556
scalar f112 = f111-f110
display "KS_pts = " %20.6f f112
* f113 = KY_s25; expected 1237879.32
quietly summarize value if role == "KY_2025_solar"
scalar f113 = r(sum)
display "KY_s25 = " %20.6f f113
* f114 = KY_t25; expected 57189247.93
quietly summarize value if role == "KY_2025_total"
scalar f114 = r(sum)
display "KY_t25 = " %20.6f f114
* f115 = KY_s26; expected 2028527.13
quietly summarize value if role == "KY_2026_solar"
scalar f115 = r(sum)
display "KY_s26 = " %20.6f f115
* f116 = KY_t26; expected 56333920.67
quietly summarize value if role == "KY_2026_total"
scalar f116 = r(sum)
display "KY_t26 = " %20.6f f116
* f117 = KY_sh25; expected 2.164531559350408
scalar f117 = f113/f114*100
display "KY_sh25 = " %20.6f f117
* f118 = KY_sh26; expected 3.6008981904223636
scalar f118 = f115/f116*100
display "KY_sh26 = " %20.6f f118
* f119 = KY_pts; expected 1.4363666310719556
scalar f119 = f118-f117
display "KY_pts = " %20.6f f119
* f120 = LA_s25; expected 1886768.1099999999
quietly summarize value if role == "LA_2025_solar"
scalar f120 = r(sum)
display "LA_s25 = " %20.6f f120
* f121 = LA_t25; expected 77122752.77
quietly summarize value if role == "LA_2025_total"
scalar f121 = r(sum)
display "LA_t25 = " %20.6f f121
* f122 = LA_s26; expected 2396403.33
quietly summarize value if role == "LA_2026_solar"
scalar f122 = r(sum)
display "LA_s26 = " %20.6f f122
* f123 = LA_t26; expected 83324686.32000001
quietly summarize value if role == "LA_2026_total"
scalar f123 = r(sum)
display "LA_t26 = " %20.6f f123
* f124 = LA_sh25; expected 2.446448087280845
scalar f124 = f120/f121*100
display "LA_sh25 = " %20.6f f124
* f125 = LA_sh26; expected 2.8759824198999753
scalar f125 = f122/f123*100
display "LA_sh26 = " %20.6f f125
* f126 = LA_pts; expected 0.4295343326191303
scalar f126 = f125-f124
display "LA_pts = " %20.6f f126
* f127 = MA_s25; expected 1751261.15
quietly summarize value if role == "MA_2025_solar"
scalar f127 = r(sum)
display "MA_s25 = " %20.6f f127
* f128 = MA_t25; expected 16590968.4
quietly summarize value if role == "MA_2025_total"
scalar f128 = r(sum)
display "MA_t25 = " %20.6f f128
* f129 = MA_s26; expected 1897455.97
quietly summarize value if role == "MA_2026_solar"
scalar f129 = r(sum)
display "MA_s26 = " %20.6f f129
* f130 = MA_t26; expected 14361346.83
quietly summarize value if role == "MA_2026_total"
scalar f130 = r(sum)
display "MA_t26 = " %20.6f f130
* f131 = MA_sh25; expected 10.555508923758783
scalar f131 = f127/f128*100
display "MA_sh25 = " %20.6f f131
* f132 = MA_sh26; expected 13.212242503859924
scalar f132 = f129/f130*100
display "MA_sh26 = " %20.6f f132
* f133 = MA_pts; expected 2.6567335801011414
scalar f133 = f132-f131
display "MA_pts = " %20.6f f133
* f134 = MD_s25; expected 1023512.1
quietly summarize value if role == "MD_2025_solar"
scalar f134 = r(sum)
display "MD_s25 = " %20.6f f134
* f135 = MD_t25; expected 28347172.15
quietly summarize value if role == "MD_2025_total"
scalar f135 = r(sum)
display "MD_t25 = " %20.6f f135
* f136 = MD_s26; expected 1757975.53
quietly summarize value if role == "MD_2026_solar"
scalar f136 = r(sum)
display "MD_s26 = " %20.6f f136
* f137 = MD_t26; expected 31174244.79
quietly summarize value if role == "MD_2026_total"
scalar f137 = r(sum)
display "MD_t26 = " %20.6f f137
* f138 = MD_sh25; expected 3.6106321102650094
scalar f138 = f134/f135*100
display "MD_sh25 = " %20.6f f138
* f139 = MD_sh26; expected 5.6391920376653975
scalar f139 = f136/f137*100
display "MD_sh26 = " %20.6f f139
* f140 = MD_pts; expected 2.028559927400388
scalar f140 = f139-f138
display "MD_pts = " %20.6f f140
* f141 = ME_s25; expected 1248975.49
quietly summarize value if role == "ME_2025_solar"
scalar f141 = r(sum)
display "ME_s25 = " %20.6f f141
* f142 = ME_t25; expected 11064304.92
quietly summarize value if role == "ME_2025_total"
scalar f142 = r(sum)
display "ME_t25 = " %20.6f f142
* f143 = ME_s26; expected 1341816.04
quietly summarize value if role == "ME_2026_solar"
scalar f143 = r(sum)
display "ME_s26 = " %20.6f f143
* f144 = ME_t26; expected 10961639.61
quietly summarize value if role == "ME_2026_total"
scalar f144 = r(sum)
display "ME_t26 = " %20.6f f144
* f145 = ME_sh25; expected 11.288332154895095
scalar f145 = f141/f142*100
display "ME_sh25 = " %20.6f f145
* f146 = ME_sh26; expected 12.241015831024935
scalar f146 = f143/f144*100
display "ME_sh26 = " %20.6f f146
* f147 = ME_pts; expected 0.9526836761298405
scalar f147 = f146-f145
display "ME_pts = " %20.6f f147
* f148 = MI_s25; expected 2326409.0
quietly summarize value if role == "MI_2025_solar"
scalar f148 = r(sum)
display "MI_s25 = " %20.6f f148
* f149 = MI_t25; expected 95637201.68
quietly summarize value if role == "MI_2025_total"
scalar f149 = r(sum)
display "MI_t25 = " %20.6f f149
* f150 = MI_s26; expected 3932037.44
quietly summarize value if role == "MI_2026_solar"
scalar f150 = r(sum)
display "MI_s26 = " %20.6f f150
* f151 = MI_t26; expected 93343501.56
quietly summarize value if role == "MI_2026_total"
scalar f151 = r(sum)
display "MI_t26 = " %20.6f f151
* f152 = MI_sh25; expected 2.4325356233070408
scalar f152 = f148/f149*100
display "MI_sh25 = " %20.6f f152
* f153 = MI_sh26; expected 4.212438331845241
scalar f153 = f150/f151*100
display "MI_sh26 = " %20.6f f153
* f154 = MI_pts; expected 1.7799027085382
scalar f154 = f153-f152
display "MI_pts = " %20.6f f154
* f155 = MN_s25; expected 2513432.41
quietly summarize value if role == "MN_2025_solar"
scalar f155 = r(sum)
display "MN_s25 = " %20.6f f155
* f156 = MN_t25; expected 44608094.24
quietly summarize value if role == "MN_2025_total"
scalar f156 = r(sum)
display "MN_t25 = " %20.6f f156
* f157 = MN_s26; expected 3008979.11
quietly summarize value if role == "MN_2026_solar"
scalar f157 = r(sum)
display "MN_s26 = " %20.6f f157
* f158 = MN_t26; expected 43209863.61
quietly summarize value if role == "MN_2026_total"
scalar f158 = r(sum)
display "MN_t26 = " %20.6f f158
* f159 = MN_sh25; expected 5.634476103097472
scalar f159 = f155/f156*100
display "MN_sh25 = " %20.6f f159
* f160 = MN_sh26; expected 6.963639453154015
scalar f160 = f157/f158*100
display "MN_sh26 = " %20.6f f160
* f161 = MN_pts; expected 1.3291633500565432
scalar f161 = f160-f159
display "MN_pts = " %20.6f f161
* f162 = MO_s25; expected 1214235.6300000001
quietly summarize value if role == "MO_2025_solar"
scalar f162 = r(sum)
display "MO_s25 = " %20.6f f162
* f163 = MO_t25; expected 54472266.18
quietly summarize value if role == "MO_2025_total"
scalar f163 = r(sum)
display "MO_t25 = " %20.6f f163
* f164 = MO_s26; expected 2915014.16
quietly summarize value if role == "MO_2026_solar"
scalar f164 = r(sum)
display "MO_s26 = " %20.6f f164
* f165 = MO_t26; expected 55289039.15
quietly summarize value if role == "MO_2026_total"
scalar f165 = r(sum)
display "MO_t26 = " %20.6f f165
* f166 = MO_sh25; expected 2.229089617802275
scalar f166 = f162/f163*100
display "MO_sh25 = " %20.6f f166
* f167 = MO_sh26; expected 5.272318356069677
scalar f167 = f164/f165*100
display "MO_sh26 = " %20.6f f167
* f168 = MO_pts; expected 3.043228738267402
scalar f168 = f167-f166
display "MO_pts = " %20.6f f168
* f169 = MS_s25; expected 2310161.0
quietly summarize value if role == "MS_2025_solar"
scalar f169 = r(sum)
display "MS_s25 = " %20.6f f169
* f170 = MS_t25; expected 60725585.02
quietly summarize value if role == "MS_2025_total"
scalar f170 = r(sum)
display "MS_t25 = " %20.6f f170
* f171 = MS_s26; expected 2896138.02
quietly summarize value if role == "MS_2026_solar"
scalar f171 = r(sum)
display "MS_s26 = " %20.6f f171
* f172 = MS_t26; expected 61386560.86
quietly summarize value if role == "MS_2026_total"
scalar f172 = r(sum)
display "MS_t26 = " %20.6f f172
* f173 = MS_sh25; expected 3.8042630618365347
scalar f173 = f169/f170*100
display "MS_sh25 = " %20.6f f173
* f174 = MS_sh26; expected 4.717869806397882
scalar f174 = f171/f172*100
display "MS_sh26 = " %20.6f f174
* f175 = MS_pts; expected 0.9136067445613474
scalar f175 = f174-f173
display "MS_pts = " %20.6f f175
* f176 = MT_s25; expected 301864.0
quietly summarize value if role == "MT_2025_solar"
scalar f176 = r(sum)
display "MT_s25 = " %20.6f f176
* f177 = MT_t25; expected 19645858.41
quietly summarize value if role == "MT_2025_total"
scalar f177 = r(sum)
display "MT_t25 = " %20.6f f177
* f178 = MT_s26; expected 250739.63999999998
quietly summarize value if role == "MT_2026_solar"
scalar f178 = r(sum)
display "MT_s26 = " %20.6f f178
* f179 = MT_t26; expected 19850768.23
quietly summarize value if role == "MT_2026_total"
scalar f179 = r(sum)
display "MT_t26 = " %20.6f f179
* f180 = MT_sh25; expected 1.5365274130569282
scalar f180 = f176/f177*100
display "MT_sh25 = " %20.6f f180
* f181 = MT_sh26; expected 1.263123104833107
scalar f181 = f178/f179*100
display "MT_sh26 = " %20.6f f181
* f182 = MT_pts; expected -0.2734043082238211
scalar f182 = f181-f180
display "MT_pts = " %20.6f f182
* f183 = NC_s25; expected 9566908.61
quietly summarize value if role == "NC_2025_solar"
scalar f183 = r(sum)
display "NC_s25 = " %20.6f f183
* f184 = NC_t25; expected 103742210.62
quietly summarize value if role == "NC_2025_total"
scalar f184 = r(sum)
display "NC_t25 = " %20.6f f184
* f185 = NC_s26; expected 10332225.47
quietly summarize value if role == "NC_2026_solar"
scalar f185 = r(sum)
display "NC_s26 = " %20.6f f185
* f186 = NC_t26; expected 108111482.34
quietly summarize value if role == "NC_2026_total"
scalar f186 = r(sum)
display "NC_t26 = " %20.6f f186
* f187 = NC_sh25; expected 9.221809090846227
scalar f187 = f183/f184*100
display "NC_sh25 = " %20.6f f187
* f188 = NC_sh26; expected 9.5570102697382
scalar f188 = f185/f186*100
display "NC_sh26 = " %20.6f f188
* f189 = NC_pts; expected 0.3352011788919729
scalar f189 = f188-f187
display "NC_pts = " %20.6f f189
* f190 = NE_s25; expected 219474.61
quietly summarize value if role == "NE_2025_solar"
scalar f190 = r(sum)
display "NE_s25 = " %20.6f f190
* f191 = NE_t25; expected 29556801.330000002
quietly summarize value if role == "NE_2025_total"
scalar f191 = r(sum)
display "NE_t25 = " %20.6f f191
* f192 = NE_s26; expected 246752.74
quietly summarize value if role == "NE_2026_solar"
scalar f192 = r(sum)
display "NE_s26 = " %20.6f f192
* f193 = NE_t26; expected 29490635.34
quietly summarize value if role == "NE_2026_total"
scalar f193 = r(sum)
display "NE_t26 = " %20.6f f193
* f194 = NE_sh25; expected 0.742551968156427
scalar f194 = f190/f191*100
display "NE_sh25 = " %20.6f f194
* f195 = NE_sh26; expected 0.8367155782002219
scalar f195 = f192/f193*100
display "NE_sh26 = " %20.6f f195
* f196 = NE_pts; expected 0.09416361004379492
scalar f196 = f195-f194
display "NE_pts = " %20.6f f196
* f197 = NJ_s25; expected 1315012.97
quietly summarize value if role == "NJ_2025_solar"
scalar f197 = r(sum)
display "NJ_s25 = " %20.6f f197
* f198 = NJ_t25; expected 45882515.19
quietly summarize value if role == "NJ_2025_total"
scalar f198 = r(sum)
display "NJ_t25 = " %20.6f f198
* f199 = NJ_s26; expected 1570250.17
quietly summarize value if role == "NJ_2026_solar"
scalar f199 = r(sum)
display "NJ_s26 = " %20.6f f199
* f200 = NJ_t26; expected 46591999.42
quietly summarize value if role == "NJ_2026_total"
scalar f200 = r(sum)
display "NJ_t26 = " %20.6f f200
* f201 = NJ_sh25; expected 2.866043774092412
scalar f201 = f197/f198*100
display "NJ_sh25 = " %20.6f f201
* f202 = NJ_sh26; expected 3.370214177427975
scalar f202 = f199/f200*100
display "NJ_sh26 = " %20.6f f202
* f203 = NJ_pts; expected 0.504170403335563
scalar f203 = f202-f201
display "NJ_pts = " %20.6f f203
* f204 = NM_s25; expected 4890224.7
quietly summarize value if role == "NM_2025_solar"
scalar f204 = r(sum)
display "NM_s25 = " %20.6f f204
* f205 = NM_t25; expected 28767675.87
quietly summarize value if role == "NM_2025_total"
scalar f205 = r(sum)
display "NM_t25 = " %20.6f f205
* f206 = NM_s26; expected 6464531.63
quietly summarize value if role == "NM_2026_solar"
scalar f206 = r(sum)
display "NM_s26 = " %20.6f f206
* f207 = NM_t26; expected 36346574.19
quietly summarize value if role == "NM_2026_total"
scalar f207 = r(sum)
display "NM_t26 = " %20.6f f207
* f208 = NM_sh25; expected 16.999025997438004
scalar f208 = f204/f205*100
display "NM_sh25 = " %20.6f f208
* f209 = NM_sh26; expected 17.78580725712131
scalar f209 = f206/f207*100
display "NM_sh26 = " %20.6f f209
* f210 = NM_pts; expected 0.7867812596833055
scalar f210 = f209-f208
display "NM_pts = " %20.6f f210
* f211 = NV_s25; expected 11400813.03
quietly summarize value if role == "NV_2025_solar"
scalar f211 = r(sum)
display "NV_s25 = " %20.6f f211
* f212 = NV_t25; expected 35250511.68
quietly summarize value if role == "NV_2025_total"
scalar f212 = r(sum)
display "NV_t25 = " %20.6f f212
* f213 = NV_s26; expected 11598953.51
quietly summarize value if role == "NV_2026_solar"
scalar f213 = r(sum)
display "NV_s26 = " %20.6f f213
* f214 = NV_t26; expected 37322780.02
quietly summarize value if role == "NV_2026_total"
scalar f214 = r(sum)
display "NV_t26 = " %20.6f f214
* f215 = NV_sh25; expected 32.34226252797474
scalar f215 = f211/f212*100
display "NV_sh25 = " %20.6f f215
* f216 = NV_sh26; expected 31.077410374534043
scalar f216 = f213/f214*100
display "NV_sh26 = " %20.6f f216
* f217 = NV_pts; expected -1.264852153440696
scalar f217 = f216-f215
display "NV_pts = " %20.6f f217
* f218 = NY_s25; expected 3616330.09
quietly summarize value if role == "NY_2025_solar"
scalar f218 = r(sum)
display "NY_s25 = " %20.6f f218
* f219 = NY_t25; expected 99048052.88
quietly summarize value if role == "NY_2025_total"
scalar f219 = r(sum)
display "NY_t25 = " %20.6f f219
* f220 = NY_s26; expected 4292421.22
quietly summarize value if role == "NY_2026_solar"
scalar f220 = r(sum)
display "NY_s26 = " %20.6f f220
* f221 = NY_t26; expected 102627391.98
quietly summarize value if role == "NY_2026_total"
scalar f221 = r(sum)
display "NY_t26 = " %20.6f f221
* f222 = NY_sh25; expected 3.65108650281223
scalar f222 = f218/f219*100
display "NY_sh25 = " %20.6f f222
* f223 = NY_sh26; expected 4.182529768306405
scalar f223 = f220/f221*100
display "NY_sh26 = " %20.6f f223
* f224 = NY_pts; expected 0.531443265494175
scalar f224 = f223-f222
display "NY_pts = " %20.6f f224
* f225 = OH_s25; expected 6717253.97
quietly summarize value if role == "OH_2025_solar"
scalar f225 = r(sum)
display "OH_s25 = " %20.6f f225
* f226 = OH_t25; expected 110830487.67
quietly summarize value if role == "OH_2025_total"
scalar f226 = r(sum)
display "OH_t25 = " %20.6f f226
* f227 = OH_s26; expected 8082002.37
quietly summarize value if role == "OH_2026_solar"
scalar f227 = r(sum)
display "OH_s26 = " %20.6f f227
* f228 = OH_t26; expected 119844179.37
quietly summarize value if role == "OH_2026_total"
scalar f228 = r(sum)
display "OH_t26 = " %20.6f f228
* f229 = OH_sh25; expected 6.0608358866025736
scalar f229 = f225/f226*100
display "OH_sh25 = " %20.6f f229
* f230 = OH_sh26; expected 6.743758781182098
scalar f230 = f227/f228*100
display "OH_sh26 = " %20.6f f230
* f231 = OH_pts; expected 0.6829228945795247
scalar f231 = f230-f229
display "OH_pts = " %20.6f f231
* f232 = OK_s25; expected 486753.0
quietly summarize value if role == "OK_2025_solar"
scalar f232 = r(sum)
display "OK_s25 = " %20.6f f232
* f233 = OK_t25; expected 68611528.52
quietly summarize value if role == "OK_2025_total"
scalar f233 = r(sum)
display "OK_t25 = " %20.6f f233
* f234 = OK_s26; expected 1660421.18
quietly summarize value if role == "OK_2026_solar"
scalar f234 = r(sum)
display "OK_s26 = " %20.6f f234
* f235 = OK_t26; expected 76561325.11
quietly summarize value if role == "OK_2026_total"
scalar f235 = r(sum)
display "OK_t26 = " %20.6f f235
* f236 = OK_sh25; expected 0.7094332548765669
scalar f236 = f232/f233*100
display "OK_sh25 = " %20.6f f236
* f237 = OK_sh26; expected 2.168746658465457
scalar f237 = f234/f235*100
display "OK_sh26 = " %20.6f f237
* f238 = OK_pts; expected 1.45931340358889
scalar f238 = f237-f236
display "OK_pts = " %20.6f f238
* f239 = OR_s25; expected 2327627.07
quietly summarize value if role == "OR_2025_solar"
scalar f239 = r(sum)
display "OR_s25 = " %20.6f f239
* f240 = OR_t25; expected 48187000.33
quietly summarize value if role == "OR_2025_total"
scalar f240 = r(sum)
display "OR_t25 = " %20.6f f240
* f241 = OR_s26; expected 2456710.79
quietly summarize value if role == "OR_2026_solar"
scalar f241 = r(sum)
display "OR_s26 = " %20.6f f241
* f242 = OR_t26; expected 50071689.63
quietly summarize value if role == "OR_2026_total"
scalar f242 = r(sum)
display "OR_t26 = " %20.6f f242
* f243 = OR_sh25; expected 4.830404578122035
scalar f243 = f239/f240*100
display "OR_sh25 = " %20.6f f243
* f244 = OR_sh26; expected 4.906386838857708
scalar f244 = f241/f242*100
display "OR_sh26 = " %20.6f f244
* f245 = OR_pts; expected 0.07598226073567282
scalar f245 = f244-f243
display "OR_pts = " %20.6f f245
* f246 = PA_s25; expected 1379373.84
quietly summarize value if role == "PA_2025_solar"
scalar f246 = r(sum)
display "PA_s25 = " %20.6f f246
* f247 = PA_t25; expected 189661664.24
quietly summarize value if role == "PA_2025_total"
scalar f247 = r(sum)
display "PA_t25 = " %20.6f f247
* f248 = PA_s26; expected 1681234.66
quietly summarize value if role == "PA_2026_solar"
scalar f248 = r(sum)
display "PA_s26 = " %20.6f f248
* f249 = PA_t26; expected 188429597.41
quietly summarize value if role == "PA_2026_total"
scalar f249 = r(sum)
display "PA_t26 = " %20.6f f249
* f250 = PA_sh25; expected 0.7272813119759008
scalar f250 = f246/f247*100
display "PA_sh25 = " %20.6f f250
* f251 = PA_sh26; expected 0.892234915909647
scalar f251 = f248/f249*100
display "PA_sh26 = " %20.6f f251
* f252 = PA_pts; expected 0.16495360393374614
scalar f252 = f251-f250
display "PA_pts = " %20.6f f252
* f253 = PR_s25; expected 210231.63
quietly summarize value if role == "PR_2025_solar"
scalar f253 = r(sum)
display "PR_s25 = " %20.6f f253
* f254 = PR_t25; expected 11999498.18
quietly summarize value if role == "PR_2025_total"
scalar f254 = r(sum)
display "PR_t25 = " %20.6f f254
* f255 = PR_s26; expected 155500.66
quietly summarize value if role == "PR_2026_solar"
scalar f255 = r(sum)
display "PR_s26 = " %20.6f f255
* f256 = PR_t26; expected 12536998.67
quietly summarize value if role == "PR_2026_total"
scalar f256 = r(sum)
display "PR_t26 = " %20.6f f256
* f257 = PR_sh25; expected 1.7520035158670277
scalar f257 = f253/f254*100
display "PR_sh25 = " %20.6f f257
* f258 = PR_sh26; expected 1.2403340232626827
scalar f258 = f255/f256*100
display "PR_sh26 = " %20.6f f258
* f259 = PR_pts; expected -0.511669492604345
scalar f259 = f258-f257
display "PR_pts = " %20.6f f259
* f260 = RI_s25; expected 570483.22
quietly summarize value if role == "RI_2025_solar"
scalar f260 = r(sum)
display "RI_s25 = " %20.6f f260
* f261 = RI_t25; expected 7142369.79
quietly summarize value if role == "RI_2025_total"
scalar f261 = r(sum)
display "RI_t25 = " %20.6f f261
* f262 = RI_s26; expected 593525.55
quietly summarize value if role == "RI_2026_solar"
scalar f262 = r(sum)
display "RI_s26 = " %20.6f f262
* f263 = RI_t26; expected 6731876.11
quietly summarize value if role == "RI_2026_total"
scalar f263 = r(sum)
display "RI_t26 = " %20.6f f263
* f264 = RI_sh25; expected 7.987310049372283
scalar f264 = f260/f261*100
display "RI_sh25 = " %20.6f f264
* f265 = RI_sh26; expected 8.81664398306938
scalar f265 = f262/f263*100
display "RI_sh26 = " %20.6f f265
* f266 = RI_pts; expected 0.8293339336970966
scalar f266 = f265-f264
display "RI_pts = " %20.6f f266
* f267 = SC_s25; expected 2570249.83
quietly summarize value if role == "SC_2025_solar"
scalar f267 = r(sum)
display "SC_s25 = " %20.6f f267
* f268 = SC_t25; expected 79494632.79
quietly summarize value if role == "SC_2025_total"
scalar f268 = r(sum)
display "SC_t25 = " %20.6f f268
* f269 = SC_s26; expected 3245359.47
quietly summarize value if role == "SC_2026_solar"
scalar f269 = r(sum)
display "SC_s26 = " %20.6f f269
* f270 = SC_t26; expected 78958364.25
quietly summarize value if role == "SC_2026_total"
scalar f270 = r(sum)
display "SC_t26 = " %20.6f f270
* f271 = SC_sh25; expected 3.2332369366241336
scalar f271 = f267/f268*100
display "SC_sh25 = " %20.6f f271
* f272 = SC_sh26; expected 4.110216189034084
scalar f272 = f269/f270*100
display "SC_sh26 = " %20.6f f272
* f273 = SC_pts; expected 0.8769792524099502
scalar f273 = f272-f271
display "SC_pts = " %20.6f f273
* f274 = SD_s25; expected 383677.0
quietly summarize value if role == "SD_2025_solar"
scalar f274 = r(sum)
display "SD_s25 = " %20.6f f274
* f275 = SD_t25; expected 16511606.23
quietly summarize value if role == "SD_2025_total"
scalar f275 = r(sum)
display "SD_t25 = " %20.6f f275
* f276 = SD_s26; expected 384680.39
quietly summarize value if role == "SD_2026_solar"
scalar f276 = r(sum)
display "SD_s26 = " %20.6f f276
* f277 = SD_t26; expected 15856090.19
quietly summarize value if role == "SD_2026_total"
scalar f277 = r(sum)
display "SD_t26 = " %20.6f f277
* f278 = SD_sh25; expected 2.3236806562337695
scalar f278 = f274/f275*100
display "SD_sh25 = " %20.6f f278
* f279 = SD_sh26; expected 2.4260734228328706
scalar f279 = f276/f277*100
display "SD_sh26 = " %20.6f f279
* f280 = SD_pts; expected 0.10239276659910113
scalar f280 = f279-f278
display "SD_pts = " %20.6f f280
* f281 = TN_s25; expected 992360.0
quietly summarize value if role == "TN_2025_solar"
scalar f281 = r(sum)
display "TN_s25 = " %20.6f f281
* f282 = TN_t25; expected 57971008.77
quietly summarize value if role == "TN_2025_total"
scalar f282 = r(sum)
display "TN_t25 = " %20.6f f282
* f283 = TN_s26; expected 1869044.5
quietly summarize value if role == "TN_2026_solar"
scalar f283 = r(sum)
display "TN_s26 = " %20.6f f283
* f284 = TN_t26; expected 66675166.7
quietly summarize value if role == "TN_2026_total"
scalar f284 = r(sum)
display "TN_t26 = " %20.6f f284
* f285 = TN_sh25; expected 1.711821168986706
scalar f285 = f281/f282*100
display "TN_sh25 = " %20.6f f285
* f286 = TN_sh26; expected 2.8032093394076205
scalar f286 = f283/f284*100
display "TN_sh26 = " %20.6f f286
* f287 = TN_pts; expected 1.0913881704209145
scalar f287 = f286-f285
display "TN_pts = " %20.6f f287
* f288 = TX_s25; expected 51385738.78
quietly summarize value if role == "TX_2025_solar"
scalar f288 = r(sum)
display "TX_s25 = " %20.6f f288
* f289 = TX_t25; expected 459592695.87
quietly summarize value if role == "TX_2025_total"
scalar f289 = r(sum)
display "TX_t25 = " %20.6f f289
* f290 = TX_s26; expected 64844653.83
quietly summarize value if role == "TX_2026_solar"
scalar f290 = r(sum)
display "TX_s26 = " %20.6f f290
* f291 = TX_t26; expected 483913084.62
quietly summarize value if role == "TX_2026_total"
scalar f291 = r(sum)
display "TX_t26 = " %20.6f f291
* f292 = TX_sh25; expected 11.180712670537073
scalar f292 = f288/f289*100
display "TX_sh25 = " %20.6f f292
* f293 = TX_sh26; expected 13.400062096051862
scalar f293 = f290/f291*100
display "TX_sh26 = " %20.6f f293
* f294 = TX_pts; expected 2.219349425514789
scalar f294 = f293-f292
display "TX_pts = " %20.6f f294
* f295 = US_s25; expected 241315773.67
quietly summarize value if role == "US_2025_solar"
scalar f295 = r(sum)
display "US_s25 = " %20.6f f295
* f296 = US_t25; expected 3370880290.55
quietly summarize value if role == "US_2025_total"
scalar f296 = r(sum)
display "US_t25 = " %20.6f f296
* f297 = US_s26; expected 288377155.65999997
quietly summarize value if role == "US_2026_solar"
scalar f297 = r(sum)
display "US_s26 = " %20.6f f297
* f298 = US_t26; expected 3468022969.23
quietly summarize value if role == "US_2026_total"
scalar f298 = r(sum)
display "US_t26 = " %20.6f f298
* f299 = US_sh25; expected 7.158835463439919
scalar f299 = f295/f296*100
display "US_sh25 = " %20.6f f299
* f300 = US_sh26; expected 8.315318503326635
scalar f300 = f297/f298*100
display "US_sh26 = " %20.6f f300
* f301 = US_pts; expected 1.1564830398867159
scalar f301 = f300-f299
display "US_pts = " %20.6f f301
* f302 = UT_s25; expected 5309517.37
quietly summarize value if role == "UT_2025_solar"
scalar f302 = r(sum)
display "UT_s25 = " %20.6f f302
* f303 = UT_t25; expected 28969482.24
quietly summarize value if role == "UT_2025_total"
scalar f303 = r(sum)
display "UT_t25 = " %20.6f f303
* f304 = UT_s26; expected 6346715.0
quietly summarize value if role == "UT_2026_solar"
scalar f304 = r(sum)
display "UT_s26 = " %20.6f f304
* f305 = UT_t26; expected 29835314.04
quietly summarize value if role == "UT_2026_total"
scalar f305 = r(sum)
display "UT_t26 = " %20.6f f305
* f306 = UT_sh25; expected 18.327967776617054
scalar f306 = f302/f303*100
display "UT_sh25 = " %20.6f f306
* f307 = UT_sh26; expected 21.272492696041354
scalar f307 = f304/f305*100
display "UT_sh26 = " %20.6f f307
* f308 = UT_pts; expected 2.9445249194242997
scalar f308 = f307-f306
display "UT_pts = " %20.6f f308
* f309 = VA_s25; expected 7264467.36
quietly summarize value if role == "VA_2025_solar"
scalar f309 = r(sum)
display "VA_s25 = " %20.6f f309
* f310 = VA_t25; expected 83366702.28
quietly summarize value if role == "VA_2025_total"
scalar f310 = r(sum)
display "VA_t25 = " %20.6f f310
* f311 = VA_s26; expected 8162217.93
quietly summarize value if role == "VA_2026_solar"
scalar f311 = r(sum)
display "VA_s26 = " %20.6f f311
* f312 = VA_t26; expected 80984898.16
quietly summarize value if role == "VA_2026_total"
scalar f312 = r(sum)
display "VA_t26 = " %20.6f f312
* f313 = VA_sh25; expected 8.713871559416084
scalar f313 = f309/f310*100
display "VA_sh25 = " %20.6f f313
* f314 = VA_sh26; expected 10.07869135536121
scalar f314 = f311/f312*100
display "VA_sh26 = " %20.6f f314
* f315 = VA_pts; expected 1.3648197959451256
scalar f315 = f314-f313
display "VA_pts = " %20.6f f315
* f316 = VT_s25; expected 179225.11
quietly summarize value if role == "VT_2025_solar"
scalar f316 = r(sum)
display "VT_s25 = " %20.6f f316
* f317 = VT_t25; expected 1618490.3
quietly summarize value if role == "VT_2025_total"
scalar f317 = r(sum)
display "VT_t25 = " %20.6f f317
* f318 = VT_s26; expected 182851.73
quietly summarize value if role == "VT_2026_solar"
scalar f318 = r(sum)
display "VT_s26 = " %20.6f f318
* f319 = VT_t26; expected 1514330.47
quietly summarize value if role == "VT_2026_total"
scalar f319 = r(sum)
display "VT_t26 = " %20.6f f319
* f320 = VT_sh25; expected 11.07359803144943
scalar f320 = f316/f317*100
display "VT_sh25 = " %20.6f f320
* f321 = VT_sh26; expected 12.074757367855117
scalar f321 = f318/f319*100
display "VT_sh26 = " %20.6f f321
* f322 = VT_pts; expected 1.0011593364056868
scalar f322 = f321-f320
display "VT_pts = " %20.6f f322
* f323 = WA_s25; expected 556150.17
quietly summarize value if role == "WA_2025_solar"
scalar f323 = r(sum)
display "WA_s25 = " %20.6f f323
* f324 = WA_t25; expected 75260892.73
quietly summarize value if role == "WA_2025_total"
scalar f324 = r(sum)
display "WA_t25 = " %20.6f f324
* f325 = WA_s26; expected 634178.11
quietly summarize value if role == "WA_2026_solar"
scalar f325 = r(sum)
display "WA_s26 = " %20.6f f325
* f326 = WA_t26; expected 82544749.49
quietly summarize value if role == "WA_2026_total"
scalar f326 = r(sum)
display "WA_t26 = " %20.6f f326
* f327 = WA_sh25; expected 0.738963025585147
scalar f327 = f323/f324*100
display "WA_sh25 = " %20.6f f327
* f328 = WA_sh26; expected 0.7682840082721778
scalar f328 = f325/f326*100
display "WA_sh26 = " %20.6f f328
* f329 = WA_pts; expected 0.02932098268703076
scalar f329 = f328-f327
display "WA_pts = " %20.6f f329
* f330 = WI_s25; expected 3392015.41
quietly summarize value if role == "WI_2025_solar"
scalar f330 = r(sum)
display "WI_s25 = " %20.6f f330
* f331 = WI_t25; expected 50906814.29
quietly summarize value if role == "WI_2025_total"
scalar f331 = r(sum)
display "WI_t25 = " %20.6f f331
* f332 = WI_s26; expected 3620352.06
quietly summarize value if role == "WI_2026_solar"
scalar f332 = r(sum)
display "WI_s26 = " %20.6f f332
* f333 = WI_t26; expected 48677891.21
quietly summarize value if role == "WI_2026_total"
scalar f333 = r(sum)
display "WI_t26 = " %20.6f f333
* f334 = WI_sh25; expected 6.663185385510008
scalar f334 = f330/f331*100
display "WI_sh25 = " %20.6f f334
* f335 = WI_sh26; expected 7.437364211981852
scalar f335 = f332/f333*100
display "WI_sh26 = " %20.6f f335
* f336 = WI_pts; expected 0.7741788264718439
scalar f336 = f335-f334
display "WI_pts = " %20.6f f336
* f337 = WV_s25; expected 193495.0
quietly summarize value if role == "WV_2025_solar"
scalar f337 = r(sum)
display "WV_s25 = " %20.6f f337
* f338 = WV_t25; expected 39406167.43
quietly summarize value if role == "WV_2025_total"
scalar f338 = r(sum)
display "WV_t25 = " %20.6f f338
* f339 = WV_s26; expected 212121.03
quietly summarize value if role == "WV_2026_solar"
scalar f339 = r(sum)
display "WV_s26 = " %20.6f f339
* f340 = WV_t26; expected 42766921.42
quietly summarize value if role == "WV_2026_total"
scalar f340 = r(sum)
display "WV_t26 = " %20.6f f340
* f341 = WV_sh25; expected 0.4910271985818439
scalar f341 = f337/f338*100
display "WV_sh25 = " %20.6f f341
* f342 = WV_sh26; expected 0.4959932184896558
scalar f342 = f339/f340*100
display "WV_sh26 = " %20.6f f342
* f343 = WV_pts; expected 0.004966019907811869
scalar f343 = f342-f341
display "WV_pts = " %20.6f f343
* f344 = WY_s25; expected 416318.0
quietly summarize value if role == "WY_2025_solar"
scalar f344 = r(sum)
display "WY_s25 = " %20.6f f344
* f345 = WY_t25; expected 33432451.02
quietly summarize value if role == "WY_2025_total"
scalar f345 = r(sum)
display "WY_t25 = " %20.6f f345
* f346 = WY_s26; expected 412234.0
quietly summarize value if role == "WY_2026_solar"
scalar f346 = r(sum)
display "WY_s26 = " %20.6f f346
* f347 = WY_t26; expected 32086056.91
quietly summarize value if role == "WY_2026_total"
scalar f347 = r(sum)
display "WY_t26 = " %20.6f f347
* f348 = WY_sh25; expected 1.24525120743002
scalar f348 = f344/f345*100
display "WY_sh25 = " %20.6f f348
* f349 = WY_sh26; expected 1.2847761292585702
scalar f349 = f346/f347*100
display "WY_sh26 = " %20.6f f349
* f350 = WY_pts; expected 0.039524921828550275
scalar f350 = f349-f348
display "WY_pts = " %20.6f f350
