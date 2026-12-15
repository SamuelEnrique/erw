* Reprint the figures of question q219 of chain 920 from q219.csv (Stata; not run here).
* Did household electricity get dearer faster in the states where businesses' use grew most?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q219.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_c21; expected 1883961.1
quietly summarize value if role == "AK_c21"
scalar f1 = r(sum)
display "AK_c21 = " %20.6f f1
* f2 = AK_c26; expected 1997084.13
quietly summarize value if role == "AK_c26"
scalar f2 = r(sum)
display "AK_c26 = " %20.6f f2
* f3 = AK_cpct; expected 6.004531091432819
scalar f3 = (f2/f1-1)*100
display "AK_cpct = " %20.6f f3
* f4 = AK_p21; expected 226.5111111111111
quietly summarize value if role == "AK_p21"
scalar f4 = r(mean)
display "AK_p21 = " %20.6f f4
* f5 = AK_p26; expected 276.05555555555554
quietly summarize value if role == "AK_p26"
scalar f5 = r(mean)
display "AK_p26 = " %20.6f f5
* f6 = AK_ppct; expected 21.872853919356427
scalar f6 = (f5/f4-1)*100
display "AK_ppct = " %20.6f f6
* f7 = AL_c21; expected 16729108.18
quietly summarize value if role == "AL_c21"
scalar f7 = r(sum)
display "AL_c21 = " %20.6f f7
* f8 = AL_c26; expected 18082569.42
quietly summarize value if role == "AL_c26"
scalar f8 = r(sum)
display "AL_c26 = " %20.6f f8
* f9 = AL_cpct; expected 8.090456618710217
scalar f9 = (f8/f7-1)*100
display "AL_cpct = " %20.6f f9
* f10 = AL_p21; expected 132.04444444444445
quietly summarize value if role == "AL_p21"
scalar f10 = r(mean)
display "AL_p21 = " %20.6f f10
* f11 = AL_p26; expected 165.93333333333334
quietly summarize value if role == "AL_p26"
scalar f11 = r(mean)
display "AL_p26 = " %20.6f f11
* f12 = AL_ppct; expected 25.664759340289468
scalar f12 = (f11/f10-1)*100
display "AL_ppct = " %20.6f f12
* f13 = AR_c21; expected 8804748.870000001
quietly summarize value if role == "AR_c21"
scalar f13 = r(sum)
display "AR_c21 = " %20.6f f13
* f14 = AR_c26; expected 9361753.74
quietly summarize value if role == "AR_c26"
scalar f14 = r(sum)
display "AR_c26 = " %20.6f f14
* f15 = AR_cpct; expected 6.326186904635689
scalar f15 = (f14/f13-1)*100
display "AR_cpct = " %20.6f f15
* f16 = AR_p21; expected 112.28888888888889
quietly summarize value if role == "AR_p21"
scalar f16 = r(mean)
display "AR_p21 = " %20.6f f16
* f17 = AR_p26; expected 138.43333333333334
quietly summarize value if role == "AR_p26"
scalar f17 = r(mean)
display "AR_p26 = " %20.6f f17
* f18 = AR_ppct; expected 23.283198100138524
scalar f18 = (f17/f16-1)*100
display "AR_ppct = " %20.6f f18
* f19 = AZ_c21; expected 23146759.45
quietly summarize value if role == "AZ_c21"
scalar f19 = r(sum)
display "AZ_c21 = " %20.6f f19
* f20 = AZ_c26; expected 32637610.75
quietly summarize value if role == "AZ_c26"
scalar f20 = r(sum)
display "AZ_c26 = " %20.6f f20
* f21 = AZ_cpct; expected 41.00293745438306
scalar f21 = (f20/f19-1)*100
display "AZ_cpct = " %20.6f f21
* f22 = AZ_p21; expected 124.55555555555556
quietly summarize value if role == "AZ_p21"
scalar f22 = r(mean)
display "AZ_p21 = " %20.6f f22
* f23 = AZ_p26; expected 153.8777777777778
quietly summarize value if role == "AZ_p26"
scalar f23 = r(mean)
display "AZ_p26 = " %20.6f f23
* f24 = AZ_ppct; expected 23.541480820695824
scalar f24 = (f23/f22-1)*100
display "AZ_ppct = " %20.6f f24
* f25 = CA_c21; expected 80426684.0
quietly summarize value if role == "CA_c21"
scalar f25 = r(sum)
display "CA_c21 = " %20.6f f25
* f26 = CA_c26; expected 85292590.87
quietly summarize value if role == "CA_c26"
scalar f26 = r(sum)
display "CA_c26 = " %20.6f f26
* f27 = CA_cpct; expected 6.050114996659572
scalar f27 = (f26/f25-1)*100
display "CA_cpct = " %20.6f f27
* f28 = CA_p21; expected 227.33333333333334
quietly summarize value if role == "CA_p21"
scalar f28 = r(mean)
display "CA_p21 = " %20.6f f28
* f29 = CA_p26; expected 326.9888888888889
quietly summarize value if role == "CA_p26"
scalar f29 = r(mean)
display "CA_p26 = " %20.6f f29
* f30 = CA_ppct; expected 43.83675464320624
scalar f30 = (f29/f28-1)*100
display "CA_ppct = " %20.6f f30
* f31 = CO_c21; expected 15627896.31
quietly summarize value if role == "CO_c21"
scalar f31 = r(sum)
display "CO_c21 = " %20.6f f31
* f32 = CO_c26; expected 16399858.61
quietly summarize value if role == "CO_c26"
scalar f32 = r(sum)
display "CO_c26 = " %20.6f f32
* f33 = CO_cpct; expected 4.939643088788825
scalar f33 = (f32/f31-1)*100
display "CO_cpct = " %20.6f f33
* f34 = CO_p21; expected 128.4888888888889
quietly summarize value if role == "CO_p21"
scalar f34 = r(mean)
display "CO_p21 = " %20.6f f34
* f35 = CO_p26; expected 168.72222222222223
quietly summarize value if role == "CO_p26"
scalar f35 = r(mean)
display "CO_p26 = " %20.6f f35
* f36 = CO_ppct; expected 31.312694569353148
scalar f36 = (f35/f34-1)*100
display "CO_ppct = " %20.6f f36
* f37 = CT_c21; expected 8920369.6
quietly summarize value if role == "CT_c21"
scalar f37 = r(sum)
display "CT_c21 = " %20.6f f37
* f38 = CT_c26; expected 8836859.38
quietly summarize value if role == "CT_c26"
scalar f38 = r(sum)
display "CT_c26 = " %20.6f f38
* f39 = CT_cpct; expected -0.9361744383326709
scalar f39 = (f38/f37-1)*100
display "CT_cpct = " %20.6f f39
* f40 = CT_p21; expected 220.92222222222222
quietly summarize value if role == "CT_p21"
scalar f40 = r(mean)
display "CT_p21 = " %20.6f f40
* f41 = CT_p26; expected 276.9
quietly summarize value if role == "CT_p26"
scalar f41 = r(mean)
display "CT_p26 = " %20.6f f41
* f42 = CT_ppct; expected 25.338228637529546
scalar f42 = (f41/f40-1)*100
display "CT_ppct = " %20.6f f42
* f43 = DC_c21; expected 5280909.53
quietly summarize value if role == "DC_c21"
scalar f43 = r(sum)
display "DC_c21 = " %20.6f f43
* f44 = DC_c26; expected 5404135.37
quietly summarize value if role == "DC_c26"
scalar f44 = r(sum)
display "DC_c26 = " %20.6f f44
* f45 = DC_cpct; expected 2.333420773447714
scalar f45 = (f44/f43-1)*100
display "DC_cpct = " %20.6f f45
* f46 = DC_p21; expected 129.36666666666667
quietly summarize value if role == "DC_p21"
scalar f46 = r(mean)
display "DC_p21 = " %20.6f f46
* f47 = DC_p26; expected 249.8777777777778
quietly summarize value if role == "DC_p26"
scalar f47 = r(mean)
display "DC_p26 = " %20.6f f47
* f48 = DC_ppct; expected 93.15468521858628
scalar f48 = (f47/f46-1)*100
display "DC_ppct = " %20.6f f48
* f49 = DE_c21; expected 3193947.29
quietly summarize value if role == "DE_c21"
scalar f49 = r(sum)
display "DE_c21 = " %20.6f f49
* f50 = DE_c26; expected 3258683.29
quietly summarize value if role == "DE_c26"
scalar f50 = r(sum)
display "DE_c26 = " %20.6f f50
* f51 = DE_cpct; expected 2.0268336989368363
scalar f51 = (f50/f49-1)*100
display "DE_cpct = " %20.6f f51
* f52 = DE_p21; expected 123.75555555555555
quietly summarize value if role == "DE_p21"
scalar f52 = r(mean)
display "DE_p21 = " %20.6f f52
* f53 = DE_p26; expected 182.16666666666666
quietly summarize value if role == "DE_p26"
scalar f53 = r(mean)
display "DE_p26 = " %20.6f f53
* f54 = DE_ppct; expected 47.198778954929075
scalar f54 = (f53/f52-1)*100
display "DE_ppct = " %20.6f f54
* f55 = FL_c21; expected 71186392.85
quietly summarize value if role == "FL_c21"
scalar f55 = r(sum)
display "FL_c21 = " %20.6f f55
* f56 = FL_c26; expected 78237005.34
quietly summarize value if role == "FL_c26"
scalar f56 = r(sum)
display "FL_c26 = " %20.6f f56
* f57 = FL_cpct; expected 9.904438485676149
scalar f57 = (f56/f55-1)*100
display "FL_cpct = " %20.6f f57
* f58 = FL_p21; expected 117.85555555555555
quietly summarize value if role == "FL_p21"
scalar f58 = r(mean)
display "FL_p21 = " %20.6f f58
* f59 = FL_p26; expected 153.03333333333333
quietly summarize value if role == "FL_p26"
scalar f59 = r(mean)
display "FL_p26 = " %20.6f f59
* f60 = FL_ppct; expected 29.848213443952098
scalar f60 = (f59/f58-1)*100
display "FL_ppct = " %20.6f f60
* f61 = GA_c21; expected 34940650.44
quietly summarize value if role == "GA_c21"
scalar f61 = r(sum)
display "GA_c21 = " %20.6f f61
* f62 = GA_c26; expected 46708833.94
quietly summarize value if role == "GA_c26"
scalar f62 = r(sum)
display "GA_c26 = " %20.6f f62
* f63 = GA_cpct; expected 33.68049349913591
scalar f63 = (f62/f61-1)*100
display "GA_cpct = " %20.6f f63
* f64 = GA_p21; expected 124.93333333333334
quietly summarize value if role == "GA_p21"
scalar f64 = r(mean)
display "GA_p21 = " %20.6f f64
* f65 = GA_p26; expected 155.11111111111111
quietly summarize value if role == "GA_p26"
scalar f65 = r(mean)
display "GA_p26 = " %20.6f f65
* f66 = GA_ppct; expected 24.155104944859485
scalar f66 = (f65/f64-1)*100
display "GA_ppct = " %20.6f f66
* f67 = HI_c21; expected 2072926.47
quietly summarize value if role == "HI_c21"
scalar f67 = r(sum)
display "HI_c21 = " %20.6f f67
* f68 = HI_c26; expected 2051418.91
quietly summarize value if role == "HI_c26"
scalar f68 = r(sum)
display "HI_c26 = " %20.6f f68
* f69 = HI_cpct; expected -1.0375457263566146
scalar f69 = (f68/f67-1)*100
display "HI_cpct = " %20.6f f69
* f70 = HI_p21; expected 329.46666666666664
quietly summarize value if role == "HI_p21"
scalar f70 = r(mean)
display "HI_p21 = " %20.6f f70
* f71 = HI_p26; expected 466.5
quietly summarize value if role == "HI_p26"
scalar f71 = r(mean)
display "HI_p26 = " %20.6f f71
* f72 = HI_ppct; expected 41.59247268312425
scalar f72 = (f71/f70-1)*100
display "HI_ppct = " %20.6f f72
* f73 = IA_c21; expected 9095529.43
quietly summarize value if role == "IA_c21"
scalar f73 = r(sum)
display "IA_c21 = " %20.6f f73
* f74 = IA_c26; expected 10341144.67
quietly summarize value if role == "IA_c26"
scalar f74 = r(sum)
display "IA_c26 = " %20.6f f74
* f75 = IA_cpct; expected 13.694807428048762
scalar f75 = (f74/f73-1)*100
display "IA_cpct = " %20.6f f75
* f76 = IA_p21; expected 129.1222222222222
quietly summarize value if role == "IA_p21"
scalar f76 = r(mean)
display "IA_p21 = " %20.6f f76
* f77 = IA_p26; expected 145.46666666666667
quietly summarize value if role == "IA_p26"
scalar f77 = r(mean)
display "IA_p26 = " %20.6f f77
* f78 = IA_ppct; expected 12.65811892264006
scalar f78 = (f77/f76-1)*100
display "IA_ppct = " %20.6f f78
* f79 = ID_c21; expected 4977778.1
quietly summarize value if role == "ID_c21"
scalar f79 = r(sum)
display "ID_c21 = " %20.6f f79
* f80 = ID_c26; expected 5508306.9399999995
quietly summarize value if role == "ID_c26"
scalar f80 = r(sum)
display "ID_c26 = " %20.6f f80
* f81 = ID_cpct; expected 10.657944756516958
scalar f81 = (f80/f79-1)*100
display "ID_cpct = " %20.6f f81
* f82 = ID_p21; expected 101.04444444444444
quietly summarize value if role == "ID_p21"
scalar f82 = r(mean)
display "ID_p21 = " %20.6f f82
* f83 = ID_p26; expected 131.77777777777777
quietly summarize value if role == "ID_p26"
scalar f83 = r(mean)
display "ID_p26 = " %20.6f f83
* f84 = ID_ppct; expected 30.41565867605014
scalar f84 = (f83/f82-1)*100
display "ID_ppct = " %20.6f f84
* f85 = IL_c21; expected 35653792.72
quietly summarize value if role == "IL_c21"
scalar f85 = r(sum)
display "IL_c21 = " %20.6f f85
* f86 = IL_c26; expected 35181218.19
quietly summarize value if role == "IL_c26"
scalar f86 = r(sum)
display "IL_c26 = " %20.6f f86
* f87 = IL_cpct; expected -1.3254537426390267
scalar f87 = (f86/f85-1)*100
display "IL_cpct = " %20.6f f87
* f88 = IL_p21; expected 130.86666666666667
quietly summarize value if role == "IL_p21"
scalar f88 = r(mean)
display "IL_p21 = " %20.6f f88
* f89 = IL_p26; expected 194.36666666666667
quietly summarize value if role == "IL_p26"
scalar f89 = r(mean)
display "IL_p26 = " %20.6f f89
* f90 = IL_ppct; expected 48.52266938359653
scalar f90 = (f89/f88-1)*100
display "IL_ppct = " %20.6f f90
* f91 = IN_c21; expected 17486427.95
quietly summarize value if role == "IN_c21"
scalar f91 = r(sum)
display "IN_c21 = " %20.6f f91
* f92 = IN_c26; expected 21870876.8
quietly summarize value if role == "IN_c26"
scalar f92 = r(sum)
display "IN_c26 = " %20.6f f92
* f93 = IN_cpct; expected 25.073439026751032
scalar f93 = (f92/f91-1)*100
display "IN_cpct = " %20.6f f93
* f94 = IN_p21; expected 132.64444444444445
quietly summarize value if role == "IN_p21"
scalar f94 = r(mean)
display "IN_p21 = " %20.6f f94
* f95 = IN_p26; expected 171.6222222222222
quietly summarize value if role == "IN_p26"
scalar f95 = r(mean)
display "IN_p26 = " %20.6f f95
* f96 = IN_ppct; expected 29.385156642653687
scalar f96 = (f95/f94-1)*100
display "IN_ppct = " %20.6f f96
* f97 = KS_c21; expected 11757928.56
quietly summarize value if role == "KS_c21"
scalar f97 = r(sum)
display "KS_c21 = " %20.6f f97
* f98 = KS_c26; expected 13081920.66
quietly summarize value if role == "KS_c26"
scalar f98 = r(sum)
display "KS_c26 = " %20.6f f98
* f99 = KS_cpct; expected 11.260419666982568
scalar f99 = (f98/f97-1)*100
display "KS_cpct = " %20.6f f99
* f100 = KS_p21; expected 129.93333333333334
quietly summarize value if role == "KS_p21"
scalar f100 = r(mean)
display "KS_p21 = " %20.6f f100
* f101 = KS_p26; expected 153.25555555555556
quietly summarize value if role == "KS_p26"
scalar f101 = r(mean)
display "KS_p26 = " %20.6f f101
* f102 = KS_ppct; expected 17.949375748246954
scalar f102 = (f101/f100-1)*100
display "KS_ppct = " %20.6f f102
* f103 = KY_c21; expected 14287916.5
quietly summarize value if role == "KY_c21"
scalar f103 = r(sum)
display "KY_c21 = " %20.6f f103
* f104 = KY_c26; expected 15984906.99
quietly summarize value if role == "KY_c26"
scalar f104 = r(sum)
display "KY_c26 = " %20.6f f104
* f105 = KY_cpct; expected 11.87710251526175
scalar f105 = (f104/f103-1)*100
display "KY_cpct = " %20.6f f105
* f106 = KY_p21; expected 113.48888888888888
quietly summarize value if role == "KY_p21"
scalar f106 = r(mean)
display "KY_p21 = " %20.6f f106
* f107 = KY_p26; expected 142.2111111111111
quietly summarize value if role == "KY_p26"
scalar f107 = r(mean)
display "KY_p26 = " %20.6f f107
* f108 = KY_ppct; expected 25.308400234971607
scalar f108 = (f107/f106-1)*100
display "KY_ppct = " %20.6f f108
* f109 = LA_c21; expected 17062429.79
quietly summarize value if role == "LA_c21"
scalar f109 = r(sum)
display "LA_c21 = " %20.6f f109
* f110 = LA_c26; expected 18524704.08
quietly summarize value if role == "LA_c26"
scalar f110 = r(sum)
display "LA_c26 = " %20.6f f110
* f111 = LA_cpct; expected 8.570140993969178
scalar f111 = (f110/f109-1)*100
display "LA_cpct = " %20.6f f111
* f112 = LA_p21; expected 108.55555555555556
quietly summarize value if role == "LA_p21"
scalar f112 = r(mean)
display "LA_p21 = " %20.6f f112
* f113 = LA_p26; expected 133.8777777777778
quietly summarize value if role == "LA_p26"
scalar f113 = r(mean)
display "LA_p26 = " %20.6f f113
* f114 = LA_ppct; expected 23.32650972364383
scalar f114 = (f113/f112-1)*100
display "LA_ppct = " %20.6f f114
* f115 = MA_c21; expected 18205106.18
quietly summarize value if role == "MA_c21"
scalar f115 = r(sum)
display "MA_c21 = " %20.6f f115
* f116 = MA_c26; expected 18602356.52
quietly summarize value if role == "MA_c26"
scalar f116 = r(sum)
display "MA_c26 = " %20.6f f116
* f117 = MA_cpct; expected 2.1820819723447515
scalar f117 = (f116/f115-1)*100
display "MA_cpct = " %20.6f f117
* f118 = MA_p21; expected 227.66666666666666
quietly summarize value if role == "MA_p21"
scalar f118 = r(mean)
display "MA_p21 = " %20.6f f118
* f119 = MA_p26; expected 301.8333333333333
quietly summarize value if role == "MA_p26"
scalar f119 = r(mean)
display "MA_p26 = " %20.6f f119
* f120 = MA_ppct; expected 32.576866764275245
scalar f120 = (f119/f118-1)*100
display "MA_ppct = " %20.6f f120
* f121 = MD_c21; expected 20867532.1
quietly summarize value if role == "MD_c21"
scalar f121 = r(sum)
display "MD_c21 = " %20.6f f121
* f122 = MD_c26; expected 21222694.84
quietly summarize value if role == "MD_c26"
scalar f122 = r(sum)
display "MD_c26 = " %20.6f f122
* f123 = MD_cpct; expected 1.7019872704544525
scalar f123 = (f122/f121-1)*100
display "MD_cpct = " %20.6f f123
* f124 = MD_p21; expected 128.75555555555556
quietly summarize value if role == "MD_p21"
scalar f124 = r(mean)
display "MD_p21 = " %20.6f f124
* f125 = MD_p26; expected 214.36666666666667
quietly summarize value if role == "MD_p26"
scalar f125 = r(mean)
display "MD_p26 = " %20.6f f125
* f126 = MD_ppct; expected 66.49119779081809
scalar f126 = (f125/f124-1)*100
display "MD_ppct = " %20.6f f126
* f127 = ME_c21; expected 2990905.85
quietly summarize value if role == "ME_c21"
scalar f127 = r(sum)
display "ME_c21 = " %20.6f f127
* f128 = ME_c26; expected 3052565.31
quietly summarize value if role == "ME_c26"
scalar f128 = r(sum)
display "ME_c26 = " %20.6f f128
* f129 = ME_cpct; expected 2.061564726285181
scalar f129 = (f128/f127-1)*100
display "ME_cpct = " %20.6f f129
* f130 = ME_p21; expected 166.93333333333334
quietly summarize value if role == "ME_p21"
scalar f130 = r(mean)
display "ME_p21 = " %20.6f f130
* f131 = ME_p26; expected 304.06666666666666
quietly summarize value if role == "ME_p26"
scalar f131 = r(mean)
display "ME_p26 = " %20.6f f131
* f132 = ME_ppct; expected 82.14856230031948
scalar f132 = (f131/f130-1)*100
display "ME_ppct = " %20.6f f132
* f133 = MI_c21; expected 28084276.9
quietly summarize value if role == "MI_c21"
scalar f133 = r(sum)
display "MI_c21 = " %20.6f f133
* f134 = MI_c26; expected 28580360.89
quietly summarize value if role == "MI_c26"
scalar f134 = r(sum)
display "MI_c26 = " %20.6f f134
* f135 = MI_cpct; expected 1.766411831667991
scalar f135 = (f134/f133-1)*100
display "MI_cpct = " %20.6f f135
* f136 = MI_p21; expected 174.9888888888889
quietly summarize value if role == "MI_p21"
scalar f136 = r(mean)
display "MI_p21 = " %20.6f f136
* f137 = MI_p26; expected 218.11111111111111
quietly summarize value if role == "MI_p26"
scalar f137 = r(mean)
display "MI_p26 = " %20.6f f137
* f138 = MI_ppct; expected 24.64283446568034
scalar f138 = (f137/f136-1)*100
display "MI_ppct = " %20.6f f138
* f139 = MN_c21; expected 16682039.3
quietly summarize value if role == "MN_c21"
scalar f139 = r(sum)
display "MN_c21 = " %20.6f f139
* f140 = MN_c26; expected 17990414.47
quietly summarize value if role == "MN_c26"
scalar f140 = r(sum)
display "MN_c26 = " %20.6f f140
* f141 = MN_cpct; expected 7.843016950571502
scalar f141 = (f140/f139-1)*100
display "MN_cpct = " %20.6f f141
* f142 = MN_p21; expected 135.16666666666666
quietly summarize value if role == "MN_p21"
scalar f142 = r(mean)
display "MN_p21 = " %20.6f f142
* f143 = MN_p26; expected 165.44444444444446
quietly summarize value if role == "MN_p26"
scalar f143 = r(mean)
display "MN_p26 = " %20.6f f143
* f144 = MN_ppct; expected 22.40032881216607
scalar f144 = (f143/f142-1)*100
display "MN_ppct = " %20.6f f144
* f145 = MO_c21; expected 22205498.14
quietly summarize value if role == "MO_c21"
scalar f145 = r(sum)
display "MO_c21 = " %20.6f f145
* f146 = MO_c26; expected 24306402.88
quietly summarize value if role == "MO_c26"
scalar f146 = r(sum)
display "MO_c26 = " %20.6f f146
* f147 = MO_cpct; expected 9.461191668632374
scalar f147 = (f146/f145-1)*100
display "MO_cpct = " %20.6f f147
* f148 = MO_p21; expected 115.43333333333332
quietly summarize value if role == "MO_p21"
scalar f148 = r(mean)
display "MO_p21 = " %20.6f f148
* f149 = MO_p26; expected 143.82222222222222
quietly summarize value if role == "MO_p26"
scalar f149 = r(mean)
display "MO_p26 = " %20.6f f149
* f150 = MO_ppct; expected 24.59331985754165
scalar f150 = (f149/f148-1)*100
display "MO_ppct = " %20.6f f150
* f151 = MS_c21; expected 10432518.07
quietly summarize value if role == "MS_c21"
scalar f151 = r(sum)
display "MS_c21 = " %20.6f f151
* f152 = MS_c26; expected 11246692.58
quietly summarize value if role == "MS_c26"
scalar f152 = r(sum)
display "MS_c26 = " %20.6f f152
* f153 = MS_cpct; expected 7.804199374849485
scalar f153 = (f152/f151-1)*100
display "MS_cpct = " %20.6f f153
* f154 = MS_p21; expected 115.04444444444445
quietly summarize value if role == "MS_p21"
scalar f154 = r(mean)
display "MS_p21 = " %20.6f f154
* f155 = MS_p26; expected 151.66666666666666
quietly summarize value if role == "MS_p26"
scalar f155 = r(mean)
display "MS_p26 = " %20.6f f155
* f156 = MS_ppct; expected 31.83310797759318
scalar f156 = (f155/f154-1)*100
display "MS_ppct = " %20.6f f156
* f157 = MT_c21; expected 3707174.1799999997
quietly summarize value if role == "MT_c21"
scalar f157 = r(sum)
display "MT_c21 = " %20.6f f157
* f158 = MT_c26; expected 3882494.93
quietly summarize value if role == "MT_c26"
scalar f158 = r(sum)
display "MT_c26 = " %20.6f f158
* f159 = MT_cpct; expected 4.729228827332865
scalar f159 = (f158/f157-1)*100
display "MT_cpct = " %20.6f f159
* f160 = MT_p21; expected 112.3111111111111
quietly summarize value if role == "MT_p21"
scalar f160 = r(mean)
display "MT_p21 = " %20.6f f160
* f161 = MT_p26; expected 144.0
quietly summarize value if role == "MT_p26"
scalar f161 = r(mean)
display "MT_p26 = " %20.6f f161
* f162 = MT_ppct; expected 28.215275029679464
scalar f162 = (f161/f160-1)*100
display "MT_ppct = " %20.6f f162
* f163 = NC_c21; expected 36488898.34
quietly summarize value if role == "NC_c21"
scalar f163 = r(sum)
display "NC_c21 = " %20.6f f163
* f164 = NC_c26; expected 39748501.019999996
quietly summarize value if role == "NC_c26"
scalar f164 = r(sum)
display "NC_c26 = " %20.6f f164
* f165 = NC_cpct; expected 8.933135359767054
scalar f165 = (f164/f163-1)*100
display "NC_cpct = " %20.6f f165
* f166 = NC_p21; expected 112.98888888888888
quietly summarize value if role == "NC_p21"
scalar f166 = r(mean)
display "NC_p21 = " %20.6f f166
* f167 = NC_p26; expected 151.02222222222224
quietly summarize value if role == "NC_p26"
scalar f167 = r(mean)
display "NC_p26 = " %20.6f f167
* f168 = NC_ppct; expected 33.6611269544695
scalar f168 = (f167/f166-1)*100
display "NC_ppct = " %20.6f f168
* f169 = ND_c21; expected 5046355.83
quietly summarize value if role == "ND_c21"
scalar f169 = r(sum)
display "ND_c21 = " %20.6f f169
* f170 = ND_c26; expected 8557541.96
quietly summarize value if role == "ND_c26"
scalar f170 = r(sum)
display "ND_c26 = " %20.6f f170
* f171 = ND_cpct; expected 69.57864740980821
scalar f171 = (f170/f169-1)*100
display "ND_cpct = " %20.6f f171
* f172 = ND_p21; expected 112.46666666666667
quietly summarize value if role == "ND_p21"
scalar f172 = r(mean)
display "ND_p21 = " %20.6f f172
* f173 = ND_p26; expected 128.43333333333334
quietly summarize value if role == "ND_p26"
scalar f173 = r(mean)
display "ND_p26 = " %20.6f f173
* f174 = ND_ppct; expected 14.19679905157083
scalar f174 = (f173/f172-1)*100
display "ND_ppct = " %20.6f f174
* f175 = NE_c21; expected 6989625.5200000005
quietly summarize value if role == "NE_c21"
scalar f175 = r(sum)
display "NE_c21 = " %20.6f f175
* f176 = NE_c26; expected 13326159.96
quietly summarize value if role == "NE_c26"
scalar f176 = r(sum)
display "NE_c26 = " %20.6f f176
* f177 = NE_cpct; expected 90.65627939392095
scalar f177 = (f176/f175-1)*100
display "NE_cpct = " %20.6f f177
* f178 = NE_p21; expected 108.25555555555555
quietly summarize value if role == "NE_p21"
scalar f178 = r(mean)
display "NE_p21 = " %20.6f f178
* f179 = NE_p26; expected 130.46666666666667
quietly summarize value if role == "NE_p26"
scalar f179 = r(mean)
display "NE_p26 = " %20.6f f179
* f180 = NE_ppct; expected 20.517294467823067
scalar f180 = (f179/f178-1)*100
display "NE_ppct = " %20.6f f180
* f181 = NH_c21; expected 3106402.04
quietly summarize value if role == "NH_c21"
scalar f181 = r(sum)
display "NH_c21 = " %20.6f f181
* f182 = NH_c26; expected 3262315.03
quietly summarize value if role == "NH_c26"
scalar f182 = r(sum)
display "NH_c26 = " %20.6f f182
* f183 = NH_cpct; expected 5.019086003433082
scalar f183 = (f182/f181-1)*100
display "NH_cpct = " %20.6f f183
* f184 = NH_p21; expected 195.26666666666668
quietly summarize value if role == "NH_p21"
scalar f184 = r(mean)
display "NH_p21 = " %20.6f f184
* f185 = NH_p26; expected 271.94444444444446
quietly summarize value if role == "NH_p26"
scalar f185 = r(mean)
display "NH_p26 = " %20.6f f185
* f186 = NH_ppct; expected 39.26823716854444
scalar f186 = (f185/f184-1)*100
display "NH_ppct = " %20.6f f186
* f187 = NJ_c21; expected 27472282.25
quietly summarize value if role == "NJ_c21"
scalar f187 = r(sum)
display "NJ_c21 = " %20.6f f187
* f188 = NJ_c26; expected 28352907.75
quietly summarize value if role == "NJ_c26"
scalar f188 = r(sum)
display "NJ_c26 = " %20.6f f188
* f189 = NJ_cpct; expected 3.205505432662048
scalar f189 = (f188/f187-1)*100
display "NJ_cpct = " %20.6f f189
* f190 = NJ_p21; expected 163.6222222222222
quietly summarize value if role == "NJ_p21"
scalar f190 = r(mean)
display "NJ_p21 = " %20.6f f190
* f191 = NJ_p26; expected 239.9111111111111
quietly summarize value if role == "NJ_p26"
scalar f191 = r(mean)
display "NJ_p26 = " %20.6f f191
* f192 = NJ_ppct; expected 46.62501697677577
scalar f192 = (f191/f190-1)*100
display "NJ_ppct = " %20.6f f192
* f193 = NM_c21; expected 6606745.45
quietly summarize value if role == "NM_c21"
scalar f193 = r(sum)
display "NM_c21 = " %20.6f f193
* f194 = NM_c26; expected 7164297.03
quietly summarize value if role == "NM_c26"
scalar f194 = r(sum)
display "NM_c26 = " %20.6f f194
* f195 = NM_cpct; expected 8.439126105577444
scalar f195 = (f194/f193-1)*100
display "NM_cpct = " %20.6f f195
* f196 = NM_p21; expected 134.7
quietly summarize value if role == "NM_p21"
scalar f196 = r(mean)
display "NM_p21 = " %20.6f f196
* f197 = NM_p26; expected 153.85555555555555
quietly summarize value if role == "NM_p26"
scalar f197 = r(mean)
display "NM_p26 = " %20.6f f197
* f198 = NM_ppct; expected 14.22090241689351
scalar f198 = (f197/f196-1)*100
display "NM_ppct = " %20.6f f198
* f199 = NV_c21; expected 9534372.28
quietly summarize value if role == "NV_c21"
scalar f199 = r(sum)
display "NV_c21 = " %20.6f f199
* f200 = NV_c26; expected 11728965.23
quietly summarize value if role == "NV_c26"
scalar f200 = r(sum)
display "NV_c26 = " %20.6f f200
* f201 = NV_cpct; expected 23.017697290922246
scalar f201 = (f200/f199-1)*100
display "NV_cpct = " %20.6f f201
* f202 = NV_p21; expected 114.24444444444445
quietly summarize value if role == "NV_p21"
scalar f202 = r(mean)
display "NV_p21 = " %20.6f f202
* f203 = NV_p26; expected 135.84444444444443
quietly summarize value if role == "NV_p26"
scalar f203 = r(mean)
display "NV_p26 = " %20.6f f203
* f204 = NV_ppct; expected 18.90682746547363
scalar f204 = (f203/f202-1)*100
display "NV_ppct = " %20.6f f204
* f205 = NY_c21; expected 52925040.21
quietly summarize value if role == "NY_c21"
scalar f205 = r(sum)
display "NY_c21 = " %20.6f f205
* f206 = NY_c26; expected 55100387.74
quietly summarize value if role == "NY_c26"
scalar f206 = r(sum)
display "NY_c26 = " %20.6f f206
* f207 = NY_cpct; expected 4.110242564518596
scalar f207 = (f206/f205-1)*100
display "NY_cpct = " %20.6f f207
* f208 = NY_p21; expected 192.63333333333333
quietly summarize value if role == "NY_p21"
scalar f208 = r(mean)
display "NY_p21 = " %20.6f f208
* f209 = NY_p26; expected 291.85555555555555
quietly summarize value if role == "NY_p26"
scalar f209 = r(mean)
display "NY_p26 = " %20.6f f209
* f210 = NY_ppct; expected 51.50833477533598
scalar f210 = (f209/f208-1)*100
display "NY_ppct = " %20.6f f210
* f211 = OH_c21; expected 34029646.47
quietly summarize value if role == "OH_c21"
scalar f211 = r(sum)
display "OH_c21 = " %20.6f f211
* f212 = OH_c26; expected 49198964.7
quietly summarize value if role == "OH_c26"
scalar f212 = r(sum)
display "OH_c26 = " %20.6f f212
* f213 = OH_cpct; expected 44.57677291291591
scalar f213 = (f212/f211-1)*100
display "OH_cpct = " %20.6f f213
* f214 = OH_p21; expected 127.21111111111112
quietly summarize value if role == "OH_p21"
scalar f214 = r(mean)
display "OH_p21 = " %20.6f f214
* f215 = OH_p26; expected 189.0
quietly summarize value if role == "OH_p26"
scalar f215 = r(mean)
display "OH_p26 = " %20.6f f215
* f216 = OH_ppct; expected 48.57192767927327
scalar f216 = (f215/f214-1)*100
display "OH_ppct = " %20.6f f216
* f217 = OK_c21; expected 15372647.83
quietly summarize value if role == "OK_c21"
scalar f217 = r(sum)
display "OK_c21 = " %20.6f f217
* f218 = OK_c26; expected 21820246.59
quietly summarize value if role == "OK_c26"
scalar f218 = r(sum)
display "OK_c26 = " %20.6f f218
* f219 = OK_cpct; expected 41.94201826062387
scalar f219 = (f218/f217-1)*100
display "OK_cpct = " %20.6f f219
* f220 = OK_p21; expected 107.57777777777778
quietly summarize value if role == "OK_p21"
scalar f220 = r(mean)
display "OK_p21 = " %20.6f f220
* f221 = OK_p26; expected 138.32222222222222
quietly summarize value if role == "OK_p26"
scalar f221 = r(mean)
display "OK_p26 = " %20.6f f221
* f222 = OK_ppct; expected 28.5788060318116
scalar f222 = (f221/f220-1)*100
display "OK_ppct = " %20.6f f222
* f223 = OR_c21; expected 12363449.83
quietly summarize value if role == "OR_c21"
scalar f223 = r(sum)
display "OR_c21 = " %20.6f f223
* f224 = OR_c26; expected 21573613.06
quietly summarize value if role == "OR_c26"
scalar f224 = r(sum)
display "OR_c26 = " %20.6f f224
* f225 = OR_cpct; expected 74.49509122972677
scalar f225 = (f224/f223-1)*100
display "OR_cpct = " %20.6f f225
* f226 = OR_p21; expected 113.8777777777778
quietly summarize value if role == "OR_p21"
scalar f226 = r(mean)
display "OR_p21 = " %20.6f f226
* f227 = OR_p26; expected 155.72222222222223
quietly summarize value if role == "OR_p26"
scalar f227 = r(mean)
display "OR_p26 = " %20.6f f227
* f228 = OR_ppct; expected 36.745048297394845
scalar f228 = (f227/f226-1)*100
display "OR_ppct = " %20.6f f228
* f229 = PA_c21; expected 28094963.75
quietly summarize value if role == "PA_c21"
scalar f229 = r(sum)
display "PA_c21 = " %20.6f f229
* f230 = PA_c26; expected 30799046.54
quietly summarize value if role == "PA_c26"
scalar f230 = r(sum)
display "PA_c26 = " %20.6f f230
* f231 = PA_cpct; expected 9.624795440428358
scalar f231 = (f230/f229-1)*100
display "PA_cpct = " %20.6f f231
* f232 = PA_p21; expected 136.15555555555557
quietly summarize value if role == "PA_p21"
scalar f232 = r(mean)
display "PA_p21 = " %20.6f f232
* f233 = PA_p26; expected 213.15555555555557
quietly summarize value if role == "PA_p26"
scalar f233 = r(mean)
display "PA_p26 = " %20.6f f233
* f234 = PA_ppct; expected 56.552962298025136
scalar f234 = (f233/f232-1)*100
display "PA_ppct = " %20.6f f234
* f235 = RI_c21; expected 2747616.33
quietly summarize value if role == "RI_c21"
scalar f235 = r(sum)
display "RI_c21 = " %20.6f f235
* f236 = RI_c26; expected 2801277.57
quietly summarize value if role == "RI_c26"
scalar f236 = r(sum)
display "RI_c26 = " %20.6f f236
* f237 = RI_cpct; expected 1.9530106665219815
scalar f237 = (f236/f235-1)*100
display "RI_cpct = " %20.6f f237
* f238 = RI_p21; expected 221.25555555555556
quietly summarize value if role == "RI_p21"
scalar f238 = r(mean)
display "RI_p21 = " %20.6f f238
* f239 = RI_p26; expected 292.1
quietly summarize value if role == "RI_p26"
scalar f239 = r(mean)
display "RI_p26 = " %20.6f f239
* f240 = RI_ppct; expected 32.019283884899316
scalar f240 = (f239/f238-1)*100
display "RI_ppct = " %20.6f f240
* f241 = SC_c21; expected 16258502.540000001
quietly summarize value if role == "SC_c21"
scalar f241 = r(sum)
display "SC_c21 = " %20.6f f241
* f242 = SC_c26; expected 21468272.650000002
quietly summarize value if role == "SC_c26"
scalar f242 = r(sum)
display "SC_c26 = " %20.6f f242
* f243 = SC_cpct; expected 32.04335760432215
scalar f243 = (f242/f241-1)*100
display "SC_cpct = " %20.6f f243
* f244 = SC_p21; expected 127.63333333333334
quietly summarize value if role == "SC_p21"
scalar f244 = r(mean)
display "SC_p21 = " %20.6f f244
* f245 = SC_p26; expected 160.60000000000002
quietly summarize value if role == "SC_p26"
scalar f245 = r(mean)
display "SC_p26 = " %20.6f f245
* f246 = SC_ppct; expected 25.82919822407941
scalar f246 = (f245/f244-1)*100
display "SC_ppct = " %20.6f f246
* f247 = SD_c21; expected 3626622.08
quietly summarize value if role == "SD_c21"
scalar f247 = r(sum)
display "SD_c21 = " %20.6f f247
* f248 = SD_c26; expected 4122673.77
quietly summarize value if role == "SD_c26"
scalar f248 = r(sum)
display "SD_c26 = " %20.6f f248
* f249 = SD_cpct; expected 13.678064023698887
scalar f249 = (f248/f247-1)*100
display "SD_cpct = " %20.6f f249
* f250 = SD_p21; expected 123.57777777777778
quietly summarize value if role == "SD_p21"
scalar f250 = r(mean)
display "SD_p21 = " %20.6f f250
* f251 = SD_p26; expected 148.35555555555555
quietly summarize value if role == "SD_p26"
scalar f251 = r(mean)
display "SD_p26 = " %20.6f f251
* f252 = SD_ppct; expected 20.050350656356763
scalar f252 = (f251/f250-1)*100
display "SD_ppct = " %20.6f f252
* f253 = TN_c21; expected 26683122.06
quietly summarize value if role == "TN_c21"
scalar f253 = r(sum)
display "TN_c21 = " %20.6f f253
* f254 = TN_c26; expected 28561826.91
quietly summarize value if role == "TN_c26"
scalar f254 = r(sum)
display "TN_c26 = " %20.6f f254
* f255 = TN_cpct; expected 7.040798470941745
scalar f255 = (f254/f253-1)*100
display "TN_cpct = " %20.6f f255
* f256 = TN_p21; expected 109.93333333333334
quietly summarize value if role == "TN_p21"
scalar f256 = r(mean)
display "TN_p21 = " %20.6f f256
* f257 = TN_p26; expected 138.77777777777777
quietly summarize value if role == "TN_p26"
scalar f257 = r(mean)
display "TN_p26 = " %20.6f f257
* f258 = TN_ppct; expected 26.238124115625627
scalar f258 = (f257/f256-1)*100
display "TN_ppct = " %20.6f f258
* f259 = TX_c21; expected 111277526.3
quietly summarize value if role == "TX_c21"
scalar f259 = r(sum)
display "TX_c21 = " %20.6f f259
* f260 = TX_c26; expected 142668598.49
quietly summarize value if role == "TX_c26"
scalar f260 = r(sum)
display "TX_c26 = " %20.6f f260
* f261 = TX_cpct; expected 28.209714246676242
scalar f261 = (f260/f259-1)*100
display "TX_cpct = " %20.6f f261
* f262 = TX_p21; expected 119.86666666666666
quietly summarize value if role == "TX_p21"
scalar f262 = r(mean)
display "TX_p21 = " %20.6f f262
* f263 = TX_p26; expected 160.6222222222222
quietly summarize value if role == "TX_p26"
scalar f263 = r(mean)
display "TX_p26 = " %20.6f f263
* f264 = TX_ppct; expected 34.00074156470152
scalar f264 = (f263/f262-1)*100
display "TX_ppct = " %20.6f f264
* f265 = UT_c21; expected 9263067.69
quietly summarize value if role == "UT_c21"
scalar f265 = r(sum)
display "UT_c21 = " %20.6f f265
* f266 = UT_c26; expected 12072990.47
quietly summarize value if role == "UT_c26"
scalar f266 = r(sum)
display "UT_c26 = " %20.6f f266
* f267 = UT_cpct; expected 30.334689047273944
scalar f267 = (f266/f265-1)*100
display "UT_cpct = " %20.6f f267
* f268 = UT_p21; expected 103.87777777777778
quietly summarize value if role == "UT_p21"
scalar f268 = r(mean)
display "UT_p21 = " %20.6f f268
* f269 = UT_p26; expected 132.04444444444445
quietly summarize value if role == "UT_p26"
scalar f269 = r(mean)
display "UT_p26 = " %20.6f f269
* f270 = UT_ppct; expected 27.115199486576103
scalar f270 = (f269/f268-1)*100
display "UT_ppct = " %20.6f f270
* f271 = VA_c21; expected 44143245.49
quietly summarize value if role == "VA_c21"
scalar f271 = r(sum)
display "VA_c21 = " %20.6f f271
* f272 = VA_c26; expected 67870712.75999999
quietly summarize value if role == "VA_c26"
scalar f272 = r(sum)
display "VA_c26 = " %20.6f f272
* f273 = VA_cpct; expected 53.751071101863346
scalar f273 = (f272/f271-1)*100
display "VA_cpct = " %20.6f f273
* f274 = VA_p21; expected 120.42222222222222
quietly summarize value if role == "VA_p21"
scalar f274 = r(mean)
display "VA_p21 = " %20.6f f274
* f275 = VA_p26; expected 171.13333333333333
quietly summarize value if role == "VA_p26"
scalar f275 = r(mean)
display "VA_p26 = " %20.6f f275
* f276 = VA_ppct; expected 42.11109060712308
scalar f276 = (f275/f274-1)*100
display "VA_ppct = " %20.6f f276
* f277 = VT_c21; expected 1414296.89
quietly summarize value if role == "VT_c21"
scalar f277 = r(sum)
display "VT_c21 = " %20.6f f277
* f278 = VT_c26; expected 1503419.71
quietly summarize value if role == "VT_c26"
scalar f278 = r(sum)
display "VT_c26 = " %20.6f f278
* f279 = VT_cpct; expected 6.301563740269556
scalar f279 = (f278/f277-1)*100
display "VT_cpct = " %20.6f f279
* f280 = VT_p21; expected 190.52222222222224
quietly summarize value if role == "VT_p21"
scalar f280 = r(mean)
display "VT_p21 = " %20.6f f280
* f281 = VT_p26; expected 241.10000000000002
quietly summarize value if role == "VT_p26"
scalar f281 = r(mean)
display "VT_p26 = " %20.6f f281
* f282 = VT_ppct; expected 26.546917828191518
scalar f282 = (f281/f280-1)*100
display "VT_ppct = " %20.6f f282
* f283 = WA_c21; expected 21406595.59
quietly summarize value if role == "WA_c21"
scalar f283 = r(sum)
display "WA_c21 = " %20.6f f283
* f284 = WA_c26; expected 25673192.32
quietly summarize value if role == "WA_c26"
scalar f284 = r(sum)
display "WA_c26 = " %20.6f f284
* f285 = WA_cpct; expected 19.931224991203745
scalar f285 = (f284/f283-1)*100
display "WA_cpct = " %20.6f f285
* f286 = WA_p21; expected 101.12222222222222
quietly summarize value if role == "WA_p21"
scalar f286 = r(mean)
display "WA_p21 = " %20.6f f286
* f287 = WA_p26; expected 145.38888888888889
quietly summarize value if role == "WA_p26"
scalar f287 = r(mean)
display "WA_p26 = " %20.6f f287
* f288 = WA_ppct; expected 43.7754092956818
scalar f288 = (f287/f286-1)*100
display "WA_ppct = " %20.6f f288
* f289 = WI_c21; expected 17618176.16
quietly summarize value if role == "WI_c21"
scalar f289 = r(sum)
display "WI_c21 = " %20.6f f289
* f290 = WI_c26; expected 18432609.29
quietly summarize value if role == "WI_c26"
scalar f290 = r(sum)
display "WI_c26 = " %20.6f f290
* f291 = WI_cpct; expected 4.622686948999144
scalar f291 = (f290/f289-1)*100
display "WI_cpct = " %20.6f f291
* f292 = WI_p21; expected 145.3777777777778
quietly summarize value if role == "WI_p21"
scalar f292 = r(mean)
display "WI_p21 = " %20.6f f292
* f293 = WI_p26; expected 191.2111111111111
quietly summarize value if role == "WI_p26"
scalar f293 = r(mean)
display "WI_p26 = " %20.6f f293
* f294 = WI_ppct; expected 31.527055946193805
scalar f294 = (f293/f292-1)*100
display "WI_ppct = " %20.6f f294
* f295 = WV_c21; expected 5412757.84
quietly summarize value if role == "WV_c21"
scalar f295 = r(sum)
display "WV_c21 = " %20.6f f295
* f296 = WV_c26; expected 6291376.1
quietly summarize value if role == "WV_c26"
scalar f296 = r(sum)
display "WV_c26 = " %20.6f f296
* f297 = WV_cpct; expected 16.232358549408143
scalar f297 = (f296/f295-1)*100
display "WV_cpct = " %20.6f f297
* f298 = WV_p21; expected 121.08888888888889
quietly summarize value if role == "WV_p21"
scalar f298 = r(mean)
display "WV_p21 = " %20.6f f298
* f299 = WV_p26; expected 157.97777777777776
quietly summarize value if role == "WV_p26"
scalar f299 = r(mean)
display "WV_p26 = " %20.6f f299
* f300 = WV_ppct; expected 30.464305377133407
scalar f300 = (f299/f298-1)*100
display "WV_ppct = " %20.6f f300
* f301 = WY_c21; expected 2578210.64
quietly summarize value if role == "WY_c21"
scalar f301 = r(sum)
display "WY_c21 = " %20.6f f301
* f302 = WY_c26; expected 4504605.23
quietly summarize value if role == "WY_c26"
scalar f302 = r(sum)
display "WY_c26 = " %20.6f f302
* f303 = WY_cpct; expected 74.71827786731964
scalar f303 = (f302/f301-1)*100
display "WY_cpct = " %20.6f f303
* f304 = WY_p21; expected 113.1888888888889
quietly summarize value if role == "WY_p21"
scalar f304 = r(mean)
display "WY_p21 = " %20.6f f304
* f305 = WY_p26; expected 142.14444444444445
quietly summarize value if role == "WY_p26"
scalar f305 = r(mean)
display "WY_p26 = " %20.6f f305
* f306 = WY_ppct; expected 25.58162363796996
scalar f306 = (f305/f304-1)*100
display "WY_ppct = " %20.6f f306
* f307 = US_c21; expected 1006171376.97
quietly summarize value if role == "US_c21"
scalar f307 = r(sum)
display "US_c21 = " %20.6f f307
* f308 = US_c26; expected 1184249966.17
quietly summarize value if role == "US_c26"
scalar f308 = r(sum)
display "US_c26 = " %20.6f f308
* f309 = US_cpct; expected 17.69863397786853
scalar f309 = (f308/f307-1)*100
display "US_cpct = " %20.6f f309
* f310 = US_p21; expected 135.75555555555556
quietly summarize value if role == "US_p21"
scalar f310 = r(mean)
display "US_p21 = " %20.6f f310
* f311 = US_p26; expected 182.2111111111111
quietly summarize value if role == "US_p26"
scalar f311 = r(mean)
display "US_p26 = " %20.6f f311
* f312 = US_ppct; expected 34.22000327385823
scalar f312 = (f311/f310-1)*100
display "US_ppct = " %20.6f f312
