* Reprint the figures of question q224 of chain 920 from q224.csv (Stata; not run here).
* How much more does a home pay for a kilowatt-hour than a factory does?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q224.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_RES_mwh; expected 1204880777.0
quietly summarize value if role == "US_RES_mwh"
scalar f1 = r(sum)
display "US_RES_mwh = " %20.6f f1
* f2 = US_RES_pmean; expected 182.2111111111111
quietly summarize value if role == "US_RES_p"
scalar f2 = r(mean)
display "US_RES_pmean = " %20.6f f2
* f3 = US_COM_mwh; expected 1184249966.17
quietly summarize value if role == "US_COM_mwh"
scalar f3 = r(sum)
display "US_COM_mwh = " %20.6f f3
* f4 = US_COM_pmean; expected 140.44444444444446
quietly summarize value if role == "US_COM_p"
scalar f4 = r(mean)
display "US_COM_pmean = " %20.6f f4
* f5 = US_IND_mwh; expected 794629421.12
quietly summarize value if role == "US_IND_mwh"
scalar f5 = r(sum)
display "US_IND_mwh = " %20.6f f5
* f6 = US_IND_pmean; expected 91.28888888888889
quietly summarize value if role == "US_IND_p"
scalar f6 = r(mean)
display "US_IND_pmean = " %20.6f f6
* f7 = US_res_over_ind_plain; expected 1.995983446932814
scalar f7 = f2/f6
display "US_res_over_ind_plain = " %20.6f f7
* f8 = AK_RES_mwh; expected 1580359.69
quietly summarize value if role == "AK_RES_mwh"
scalar f8 = r(sum)
display "AK_RES_mwh = " %20.6f f8
* f9 = AK_RES_pmean; expected 276.05555555555554
quietly summarize value if role == "AK_RES_p"
scalar f9 = r(mean)
display "AK_RES_pmean = " %20.6f f9
* f10 = AK_COM_mwh; expected 1997084.13
quietly summarize value if role == "AK_COM_mwh"
scalar f10 = r(sum)
display "AK_COM_mwh = " %20.6f f10
* f11 = AK_COM_pmean; expected 230.9111111111111
quietly summarize value if role == "AK_COM_p"
scalar f11 = r(mean)
display "AK_COM_pmean = " %20.6f f11
* f12 = AK_IND_mwh; expected 1104949.12
quietly summarize value if role == "AK_IND_mwh"
scalar f12 = r(sum)
display "AK_IND_mwh = " %20.6f f12
* f13 = AK_IND_pmean; expected 234.46666666666664
quietly summarize value if role == "AK_IND_p"
scalar f13 = r(mean)
display "AK_IND_pmean = " %20.6f f13
* f14 = AK_res_over_ind_plain; expected 1.1773765519855939
scalar f14 = f9/f13
display "AK_res_over_ind_plain = " %20.6f f14
* f15 = AL_RES_mwh; expected 26725274.15
quietly summarize value if role == "AL_RES_mwh"
scalar f15 = r(sum)
display "AL_RES_mwh = " %20.6f f15
* f16 = AL_RES_pmean; expected 165.93333333333334
quietly summarize value if role == "AL_RES_p"
scalar f16 = r(mean)
display "AL_RES_pmean = " %20.6f f16
* f17 = AL_COM_mwh; expected 18082569.42
quietly summarize value if role == "AL_COM_mwh"
scalar f17 = r(sum)
display "AL_COM_mwh = " %20.6f f17
* f18 = AL_COM_pmean; expected 148.07777777777778
quietly summarize value if role == "AL_COM_p"
scalar f18 = r(mean)
display "AL_COM_pmean = " %20.6f f18
* f19 = AL_IND_mwh; expected 25692570.28
quietly summarize value if role == "AL_IND_mwh"
scalar f19 = r(sum)
display "AL_IND_mwh = " %20.6f f19
* f20 = AL_IND_pmean; expected 79.71111111111111
quietly summarize value if role == "AL_IND_p"
scalar f20 = r(mean)
display "AL_IND_pmean = " %20.6f f20
* f21 = AL_res_over_ind_plain; expected 2.0816838583774744
scalar f21 = f16/f20
display "AL_res_over_ind_plain = " %20.6f f21
* f22 = AR_RES_mwh; expected 15509023.62
quietly summarize value if role == "AR_RES_mwh"
scalar f22 = r(sum)
display "AR_RES_mwh = " %20.6f f22
* f23 = AR_RES_pmean; expected 138.43333333333334
quietly summarize value if role == "AR_RES_p"
scalar f23 = r(mean)
display "AR_RES_pmean = " %20.6f f23
* f24 = AR_COM_mwh; expected 9361753.74
quietly summarize value if role == "AR_COM_mwh"
scalar f24 = r(sum)
display "AR_COM_mwh = " %20.6f f24
* f25 = AR_COM_pmean; expected 115.06666666666666
quietly summarize value if role == "AR_COM_p"
scalar f25 = r(mean)
display "AR_COM_pmean = " %20.6f f25
* f26 = AR_IND_mwh; expected 17450689.23
quietly summarize value if role == "AR_IND_mwh"
scalar f26 = r(sum)
display "AR_IND_mwh = " %20.6f f26
* f27 = AR_IND_pmean; expected 70.28888888888889
quietly summarize value if role == "AR_IND_p"
scalar f27 = r(mean)
display "AR_IND_pmean = " %20.6f f27
* f28 = AR_res_over_ind_plain; expected 1.9694909895668669
scalar f28 = f23/f27
display "AR_res_over_ind_plain = " %20.6f f28
* f29 = AZ_RES_mwh; expected 33505709.09
quietly summarize value if role == "AZ_RES_mwh"
scalar f29 = r(sum)
display "AZ_RES_mwh = " %20.6f f29
* f30 = AZ_RES_pmean; expected 153.8777777777778
quietly summarize value if role == "AZ_RES_p"
scalar f30 = r(mean)
display "AZ_RES_pmean = " %20.6f f30
* f31 = AZ_COM_mwh; expected 32637610.75
quietly summarize value if role == "AZ_COM_mwh"
scalar f31 = r(sum)
display "AZ_COM_mwh = " %20.6f f31
* f32 = AZ_COM_pmean; expected 121.6222222222222
quietly summarize value if role == "AZ_COM_p"
scalar f32 = r(mean)
display "AZ_COM_pmean = " %20.6f f32
* f33 = AZ_IND_mwh; expected 11700910.68
quietly summarize value if role == "AZ_IND_mwh"
scalar f33 = r(sum)
display "AZ_IND_mwh = " %20.6f f33
* f34 = AZ_IND_pmean; expected 78.87777777777778
quietly summarize value if role == "AZ_IND_p"
scalar f34 = r(mean)
display "AZ_IND_pmean = " %20.6f f34
* f35 = AZ_res_over_ind_plain; expected 1.9508381462177773
scalar f35 = f30/f34
display "AZ_res_over_ind_plain = " %20.6f f35
* f36 = CA_RES_mwh; expected 67971743.2
quietly summarize value if role == "CA_RES_mwh"
scalar f36 = r(sum)
display "CA_RES_mwh = " %20.6f f36
* f37 = CA_RES_pmean; expected 326.9888888888889
quietly summarize value if role == "CA_RES_p"
scalar f37 = r(mean)
display "CA_RES_pmean = " %20.6f f37
* f38 = CA_COM_mwh; expected 85292590.87
quietly summarize value if role == "CA_COM_mwh"
scalar f38 = r(sum)
display "CA_COM_mwh = " %20.6f f38
* f39 = CA_COM_pmean; expected 271.27777777777777
quietly summarize value if role == "CA_COM_p"
scalar f39 = r(mean)
display "CA_COM_pmean = " %20.6f f39
* f40 = CA_IND_mwh; expected 31968202.68
quietly summarize value if role == "CA_IND_mwh"
scalar f40 = r(sum)
display "CA_IND_mwh = " %20.6f f40
* f41 = CA_IND_pmean; expected 212.76666666666668
quietly summarize value if role == "CA_IND_p"
scalar f41 = r(mean)
display "CA_IND_pmean = " %20.6f f41
* f42 = CA_res_over_ind_plain; expected 1.5368426549689278
scalar f42 = f37/f41
display "CA_res_over_ind_plain = " %20.6f f42
* f43 = CT_RES_mwh; expected 10382082.6
quietly summarize value if role == "CT_RES_mwh"
scalar f43 = r(sum)
display "CT_RES_mwh = " %20.6f f43
* f44 = CT_RES_pmean; expected 276.9
quietly summarize value if role == "CT_RES_p"
scalar f44 = r(mean)
display "CT_RES_pmean = " %20.6f f44
* f45 = CT_COM_mwh; expected 8836859.38
quietly summarize value if role == "CT_COM_mwh"
scalar f45 = r(sum)
display "CT_COM_mwh = " %20.6f f45
* f46 = CT_COM_pmean; expected 217.24444444444444
quietly summarize value if role == "CT_COM_p"
scalar f46 = r(mean)
display "CT_COM_pmean = " %20.6f f46
* f47 = CT_IND_mwh; expected 1892369.64
quietly summarize value if role == "CT_IND_mwh"
scalar f47 = r(sum)
display "CT_IND_mwh = " %20.6f f47
* f48 = CT_IND_pmean; expected 179.53333333333333
quietly summarize value if role == "CT_IND_p"
scalar f48 = r(mean)
display "CT_IND_pmean = " %20.6f f48
* f49 = CT_res_over_ind_plain; expected 1.5423319717786854
scalar f49 = f44/f48
display "CT_res_over_ind_plain = " %20.6f f49
* f50 = DC_RES_mwh; expected 1957448.96
quietly summarize value if role == "DC_RES_mwh"
scalar f50 = r(sum)
display "DC_RES_mwh = " %20.6f f50
* f51 = DC_RES_pmean; expected 249.8777777777778
quietly summarize value if role == "DC_RES_p"
scalar f51 = r(mean)
display "DC_RES_pmean = " %20.6f f51
* f52 = DC_COM_mwh; expected 5404135.37
quietly summarize value if role == "DC_COM_mwh"
scalar f52 = r(sum)
display "DC_COM_mwh = " %20.6f f52
* f53 = DC_COM_pmean; expected 236.2111111111111
quietly summarize value if role == "DC_COM_p"
scalar f53 = r(mean)
display "DC_COM_pmean = " %20.6f f53
* f54 = DC_IND_mwh; expected 141532.35
quietly summarize value if role == "DC_IND_mwh"
scalar f54 = r(sum)
display "DC_IND_mwh = " %20.6f f54
* f55 = DC_IND_pmean; expected 194.8
quietly summarize value if role == "DC_IND_p"
scalar f55 = r(mean)
display "DC_IND_pmean = " %20.6f f55
* f56 = DC_res_over_ind_plain; expected 1.2827401323294547
scalar f56 = f51/f55
display "DC_res_over_ind_plain = " %20.6f f56
* f57 = DE_RES_mwh; expected 4265258.97
quietly summarize value if role == "DE_RES_mwh"
scalar f57 = r(sum)
display "DE_RES_mwh = " %20.6f f57
* f58 = DE_RES_pmean; expected 182.16666666666666
quietly summarize value if role == "DE_RES_p"
scalar f58 = r(mean)
display "DE_RES_pmean = " %20.6f f58
* f59 = DE_COM_mwh; expected 3258683.29
quietly summarize value if role == "DE_COM_mwh"
scalar f59 = r(sum)
display "DE_COM_mwh = " %20.6f f59
* f60 = DE_COM_pmean; expected 139.17777777777778
quietly summarize value if role == "DE_COM_p"
scalar f60 = r(mean)
display "DE_COM_pmean = " %20.6f f60
* f61 = DE_IND_mwh; expected 1445821.6199999999
quietly summarize value if role == "DE_IND_mwh"
scalar f61 = r(sum)
display "DE_IND_mwh = " %20.6f f61
* f62 = DE_IND_pmean; expected 114.5111111111111
quietly summarize value if role == "DE_IND_p"
scalar f62 = r(mean)
display "DE_IND_pmean = " %20.6f f62
* f63 = DE_res_over_ind_plain; expected 1.5908208810401707
scalar f63 = f58/f62
display "DE_res_over_ind_plain = " %20.6f f63
* f64 = FL_RES_mwh; expected 112216289.08
quietly summarize value if role == "FL_RES_mwh"
scalar f64 = r(sum)
display "FL_RES_mwh = " %20.6f f64
* f65 = FL_RES_pmean; expected 153.03333333333333
quietly summarize value if role == "FL_RES_p"
scalar f65 = r(mean)
display "FL_RES_pmean = " %20.6f f65
* f66 = FL_COM_mwh; expected 78237005.34
quietly summarize value if role == "FL_COM_mwh"
scalar f66 = r(sum)
display "FL_COM_mwh = " %20.6f f66
* f67 = FL_COM_pmean; expected 117.83333333333333
quietly summarize value if role == "FL_COM_p"
scalar f67 = r(mean)
display "FL_COM_pmean = " %20.6f f67
* f68 = FL_IND_mwh; expected 12815921.1
quietly summarize value if role == "FL_IND_mwh"
scalar f68 = r(sum)
display "FL_IND_mwh = " %20.6f f68
* f69 = FL_IND_pmean; expected 92.08888888888889
quietly summarize value if role == "FL_IND_p"
scalar f69 = r(mean)
display "FL_IND_pmean = " %20.6f f69
* f70 = FL_res_over_ind_plain; expected 1.661800193050193
scalar f70 = f65/f69
display "FL_res_over_ind_plain = " %20.6f f70
* f71 = GA_RES_mwh; expected 50853846.22
quietly summarize value if role == "GA_RES_mwh"
scalar f71 = r(sum)
display "GA_RES_mwh = " %20.6f f71
* f72 = GA_RES_pmean; expected 155.11111111111111
quietly summarize value if role == "GA_RES_p"
scalar f72 = r(mean)
display "GA_RES_pmean = " %20.6f f72
* f73 = GA_COM_mwh; expected 46708833.94
quietly summarize value if role == "GA_COM_mwh"
scalar f73 = r(sum)
display "GA_COM_mwh = " %20.6f f73
* f74 = GA_COM_pmean; expected 119.63333333333334
quietly summarize value if role == "GA_COM_p"
scalar f74 = r(mean)
display "GA_COM_pmean = " %20.6f f74
* f75 = GA_IND_mwh; expected 25000510.97
quietly summarize value if role == "GA_IND_mwh"
scalar f75 = r(sum)
display "GA_IND_mwh = " %20.6f f75
* f76 = GA_IND_pmean; expected 86.12222222222222
quietly summarize value if role == "GA_IND_p"
scalar f76 = r(mean)
display "GA_IND_pmean = " %20.6f f76
* f77 = GA_res_over_ind_plain; expected 1.801057928009289
scalar f77 = f72/f76
display "GA_res_over_ind_plain = " %20.6f f77
* f78 = HI_RES_mwh; expected 2063896.42
quietly summarize value if role == "HI_RES_mwh"
scalar f78 = r(sum)
display "HI_RES_mwh = " %20.6f f78
* f79 = HI_RES_pmean; expected 466.5
quietly summarize value if role == "HI_RES_p"
scalar f79 = r(mean)
display "HI_RES_pmean = " %20.6f f79
* f80 = HI_COM_mwh; expected 2051418.91
quietly summarize value if role == "HI_COM_mwh"
scalar f80 = r(sum)
display "HI_COM_mwh = " %20.6f f80
* f81 = HI_COM_pmean; expected 425.96666666666664
quietly summarize value if role == "HI_COM_p"
scalar f81 = r(mean)
display "HI_COM_pmean = " %20.6f f81
* f82 = HI_IND_mwh; expected 2651677.49
quietly summarize value if role == "HI_IND_mwh"
scalar f82 = r(sum)
display "HI_IND_mwh = " %20.6f f82
* f83 = HI_IND_pmean; expected 380.31111111111113
quietly summarize value if role == "HI_IND_p"
scalar f83 = r(mean)
display "HI_IND_pmean = " %20.6f f83
* f84 = HI_res_over_ind_plain; expected 1.2266273226598106
scalar f84 = f79/f83
display "HI_res_over_ind_plain = " %20.6f f84
* f85 = IA_RES_mwh; expected 11742063.69
quietly summarize value if role == "IA_RES_mwh"
scalar f85 = r(sum)
display "IA_RES_mwh = " %20.6f f85
* f86 = IA_RES_pmean; expected 145.46666666666667
quietly summarize value if role == "IA_RES_p"
scalar f86 = r(mean)
display "IA_RES_pmean = " %20.6f f86
* f87 = IA_COM_mwh; expected 10341144.67
quietly summarize value if role == "IA_COM_mwh"
scalar f87 = r(sum)
display "IA_COM_mwh = " %20.6f f87
* f88 = IA_COM_pmean; expected 115.8111111111111
quietly summarize value if role == "IA_COM_p"
scalar f88 = r(mean)
display "IA_COM_pmean = " %20.6f f88
* f89 = IA_IND_mwh; expected 24077180.57
quietly summarize value if role == "IA_IND_mwh"
scalar f89 = r(sum)
display "IA_IND_mwh = " %20.6f f89
* f90 = IA_IND_pmean; expected 77.3111111111111
quietly summarize value if role == "IA_IND_p"
scalar f90 = r(mean)
display "IA_IND_pmean = " %20.6f f90
* f91 = IA_res_over_ind_plain; expected 1.881575165277379
scalar f91 = f86/f90
display "IA_res_over_ind_plain = " %20.6f f91
* f92 = ID_RES_mwh; expected 7373157.22
quietly summarize value if role == "ID_RES_mwh"
scalar f92 = r(sum)
display "ID_RES_mwh = " %20.6f f92
* f93 = ID_RES_pmean; expected 131.77777777777777
quietly summarize value if role == "ID_RES_p"
scalar f93 = r(mean)
display "ID_RES_pmean = " %20.6f f93
* f94 = ID_COM_mwh; expected 5508306.9399999995
quietly summarize value if role == "ID_COM_mwh"
scalar f94 = r(sum)
display "ID_COM_mwh = " %20.6f f94
* f95 = ID_COM_pmean; expected 97.82222222222222
quietly summarize value if role == "ID_COM_p"
scalar f95 = r(mean)
display "ID_COM_pmean = " %20.6f f95
* f96 = ID_IND_mwh; expected 7975471.1
quietly summarize value if role == "ID_IND_mwh"
scalar f96 = r(sum)
display "ID_IND_mwh = " %20.6f f96
* f97 = ID_IND_pmean; expected 81.22222222222223
quietly summarize value if role == "ID_IND_p"
scalar f97 = r(mean)
display "ID_IND_pmean = " %20.6f f97
* f98 = ID_res_over_ind_plain; expected 1.6224350205198357
scalar f98 = f93/f97
display "ID_res_over_ind_plain = " %20.6f f98
* f99 = IL_RES_mwh; expected 36227983.480000004
quietly summarize value if role == "IL_RES_mwh"
scalar f99 = r(sum)
display "IL_RES_mwh = " %20.6f f99
* f100 = IL_RES_pmean; expected 194.36666666666667
quietly summarize value if role == "IL_RES_p"
scalar f100 = r(mean)
display "IL_RES_pmean = " %20.6f f100
* f101 = IL_COM_mwh; expected 35181218.19
quietly summarize value if role == "IL_COM_mwh"
scalar f101 = r(sum)
display "IL_COM_mwh = " %20.6f f101
* f102 = IL_COM_pmean; expected 141.07777777777778
quietly summarize value if role == "IL_COM_p"
scalar f102 = r(mean)
display "IL_COM_pmean = " %20.6f f102
* f103 = IL_IND_mwh; expected 32015623.52
quietly summarize value if role == "IL_IND_mwh"
scalar f103 = r(sum)
display "IL_IND_mwh = " %20.6f f103
* f104 = IL_IND_pmean; expected 105.71111111111111
quietly summarize value if role == "IL_IND_p"
scalar f104 = r(mean)
display "IL_IND_pmean = " %20.6f f104
* f105 = IL_res_over_ind_plain; expected 1.8386588185831407
scalar f105 = f100/f104
display "IL_res_over_ind_plain = " %20.6f f105
* f106 = IN_RES_mwh; expected 26668394.93
quietly summarize value if role == "IN_RES_mwh"
scalar f106 = r(sum)
display "IN_RES_mwh = " %20.6f f106
* f107 = IN_RES_pmean; expected 171.6222222222222
quietly summarize value if role == "IN_RES_p"
scalar f107 = r(mean)
display "IN_RES_pmean = " %20.6f f107
* f108 = IN_COM_mwh; expected 21870876.8
quietly summarize value if role == "IN_COM_mwh"
scalar f108 = r(sum)
display "IN_COM_mwh = " %20.6f f108
* f109 = IN_COM_pmean; expected 139.25555555555556
quietly summarize value if role == "IN_COM_p"
scalar f109 = r(mean)
display "IN_COM_pmean = " %20.6f f109
* f110 = IN_IND_mwh; expected 33684609.27
quietly summarize value if role == "IN_IND_mwh"
scalar f110 = r(sum)
display "IN_IND_mwh = " %20.6f f110
* f111 = IN_IND_pmean; expected 92.01111111111112
quietly summarize value if role == "IN_IND_p"
scalar f111 = r(mean)
display "IN_IND_pmean = " %20.6f f111
* f112 = IN_res_over_ind_plain; expected 1.8652336674314693
scalar f112 = f107/f111
display "IN_res_over_ind_plain = " %20.6f f112
* f113 = KS_RES_mwh; expected 11827857.21
quietly summarize value if role == "KS_RES_mwh"
scalar f113 = r(sum)
display "KS_RES_mwh = " %20.6f f113
* f114 = KS_RES_pmean; expected 153.25555555555556
quietly summarize value if role == "KS_RES_p"
scalar f114 = r(mean)
display "KS_RES_pmean = " %20.6f f114
* f115 = KS_COM_mwh; expected 13081920.66
quietly summarize value if role == "KS_COM_mwh"
scalar f115 = r(sum)
display "KS_COM_mwh = " %20.6f f115
* f116 = KS_COM_pmean; expected 117.63333333333334
quietly summarize value if role == "KS_COM_p"
scalar f116 = r(mean)
display "KS_COM_pmean = " %20.6f f116
* f117 = KS_IND_mwh; expected 8967667.14
quietly summarize value if role == "KS_IND_mwh"
scalar f117 = r(sum)
display "KS_IND_mwh = " %20.6f f117
* f118 = KS_IND_pmean; expected 83.37777777777778
quietly summarize value if role == "KS_IND_p"
scalar f118 = r(mean)
display "KS_IND_pmean = " %20.6f f118
* f119 = KS_res_over_ind_plain; expected 1.8380863539445629
scalar f119 = f114/f118
display "KS_res_over_ind_plain = " %20.6f f119
* f120 = KY_RES_mwh; expected 21439255.75
quietly summarize value if role == "KY_RES_mwh"
scalar f120 = r(sum)
display "KY_RES_mwh = " %20.6f f120
* f121 = KY_RES_pmean; expected 142.2111111111111
quietly summarize value if role == "KY_RES_p"
scalar f121 = r(mean)
display "KY_RES_pmean = " %20.6f f121
* f122 = KY_COM_mwh; expected 15984906.99
quietly summarize value if role == "KY_COM_mwh"
scalar f122 = r(sum)
display "KY_COM_mwh = " %20.6f f122
* f123 = KY_COM_pmean; expected 126.19999999999999
quietly summarize value if role == "KY_COM_p"
scalar f123 = r(mean)
display "KY_COM_pmean = " %20.6f f123
* f124 = KY_IND_mwh; expected 21141607.08
quietly summarize value if role == "KY_IND_mwh"
scalar f124 = r(sum)
display "KY_IND_mwh = " %20.6f f124
* f125 = KY_IND_pmean; expected 74.62222222222222
quietly summarize value if role == "KY_IND_p"
scalar f125 = r(mean)
display "KY_IND_pmean = " %20.6f f125
* f126 = KY_res_over_ind_plain; expected 1.9057474687313878
scalar f126 = f121/f125
display "KY_res_over_ind_plain = " %20.6f f126
* f127 = LA_RES_mwh; expected 25356337.0
quietly summarize value if role == "LA_RES_mwh"
scalar f127 = r(sum)
display "LA_RES_mwh = " %20.6f f127
* f128 = LA_RES_pmean; expected 133.8777777777778
quietly summarize value if role == "LA_RES_p"
scalar f128 = r(mean)
display "LA_RES_pmean = " %20.6f f128
* f129 = LA_COM_mwh; expected 18524704.08
quietly summarize value if role == "LA_COM_mwh"
scalar f129 = r(sum)
display "LA_COM_mwh = " %20.6f f129
* f130 = LA_COM_pmean; expected 117.78888888888888
quietly summarize value if role == "LA_COM_p"
scalar f130 = r(mean)
display "LA_COM_pmean = " %20.6f f130
* f131 = LA_IND_mwh; expected 32694669.53
quietly summarize value if role == "LA_IND_mwh"
scalar f131 = r(sum)
display "LA_IND_mwh = " %20.6f f131
* f132 = LA_IND_pmean; expected 65.83333333333333
quietly summarize value if role == "LA_IND_p"
scalar f132 = r(mean)
display "LA_IND_pmean = " %20.6f f132
* f133 = LA_res_over_ind_plain; expected 2.0335864978902958
scalar f133 = f128/f132
display "LA_res_over_ind_plain = " %20.6f f133
* f134 = MA_RES_mwh; expected 16737355.28
quietly summarize value if role == "MA_RES_mwh"
scalar f134 = r(sum)
display "MA_RES_mwh = " %20.6f f134
* f135 = MA_RES_pmean; expected 301.8333333333333
quietly summarize value if role == "MA_RES_p"
scalar f135 = r(mean)
display "MA_RES_pmean = " %20.6f f135
* f136 = MA_COM_mwh; expected 18602356.52
quietly summarize value if role == "MA_COM_mwh"
scalar f136 = r(sum)
display "MA_COM_mwh = " %20.6f f136
* f137 = MA_COM_pmean; expected 245.55555555555554
quietly summarize value if role == "MA_COM_p"
scalar f137 = r(mean)
display "MA_COM_pmean = " %20.6f f137
* f138 = MA_IND_mwh; expected 4664272.89
quietly summarize value if role == "MA_IND_mwh"
scalar f138 = r(sum)
display "MA_IND_mwh = " %20.6f f138
* f139 = MA_IND_pmean; expected 198.41111111111113
quietly summarize value if role == "MA_IND_p"
scalar f139 = r(mean)
display "MA_IND_pmean = " %20.6f f139
* f140 = MA_res_over_ind_plain; expected 1.52125217001736
scalar f140 = f135/f139
display "MA_res_over_ind_plain = " %20.6f f140
* f141 = MD_RES_mwh; expected 22006676.37
quietly summarize value if role == "MD_RES_mwh"
scalar f141 = r(sum)
display "MD_RES_mwh = " %20.6f f141
* f142 = MD_RES_pmean; expected 214.36666666666667
quietly summarize value if role == "MD_RES_p"
scalar f142 = r(mean)
display "MD_RES_pmean = " %20.6f f142
* f143 = MD_COM_mwh; expected 21222694.84
quietly summarize value if role == "MD_COM_mwh"
scalar f143 = r(sum)
display "MD_COM_mwh = " %20.6f f143
* f144 = MD_COM_pmean; expected 170.83333333333334
quietly summarize value if role == "MD_COM_p"
scalar f144 = r(mean)
display "MD_COM_pmean = " %20.6f f144
* f145 = MD_IND_mwh; expected 2649257.46
quietly summarize value if role == "MD_IND_mwh"
scalar f145 = r(sum)
display "MD_IND_mwh = " %20.6f f145
* f146 = MD_IND_pmean; expected 147.89999999999998
quietly summarize value if role == "MD_IND_p"
scalar f146 = r(mean)
display "MD_IND_pmean = " %20.6f f146
* f147 = MD_res_over_ind_plain; expected 1.4494027496055897
scalar f147 = f142/f146
display "MD_res_over_ind_plain = " %20.6f f147
* f148 = ME_RES_mwh; expected 3624203.0
quietly summarize value if role == "ME_RES_mwh"
scalar f148 = r(sum)
display "ME_RES_mwh = " %20.6f f148
* f149 = ME_RES_pmean; expected 304.06666666666666
quietly summarize value if role == "ME_RES_p"
scalar f149 = r(mean)
display "ME_RES_pmean = " %20.6f f149
* f150 = ME_COM_mwh; expected 3052565.31
quietly summarize value if role == "ME_COM_mwh"
scalar f150 = r(sum)
display "ME_COM_mwh = " %20.6f f150
* f151 = ME_COM_pmean; expected 225.82222222222222
quietly summarize value if role == "ME_COM_p"
scalar f151 = r(mean)
display "ME_COM_pmean = " %20.6f f151
* f152 = ME_IND_mwh; expected 1813713.2
quietly summarize value if role == "ME_IND_mwh"
scalar f152 = r(sum)
display "ME_IND_mwh = " %20.6f f152
* f153 = ME_IND_pmean; expected 154.2
quietly summarize value if role == "ME_IND_p"
scalar f153 = r(mean)
display "ME_IND_pmean = " %20.6f f153
* f154 = ME_res_over_ind_plain; expected 1.9718979680069175
scalar f154 = f149/f153
display "ME_res_over_ind_plain = " %20.6f f154
* f155 = MI_RES_mwh; expected 26568824.21
quietly summarize value if role == "MI_RES_mwh"
scalar f155 = r(sum)
display "MI_RES_mwh = " %20.6f f155
* f156 = MI_RES_pmean; expected 218.11111111111111
quietly summarize value if role == "MI_RES_p"
scalar f156 = r(mean)
display "MI_RES_pmean = " %20.6f f156
* f157 = MI_COM_mwh; expected 28580360.89
quietly summarize value if role == "MI_COM_mwh"
scalar f157 = r(sum)
display "MI_COM_mwh = " %20.6f f157
* f158 = MI_COM_pmean; expected 157.60000000000002
quietly summarize value if role == "MI_COM_p"
scalar f158 = r(mean)
display "MI_COM_pmean = " %20.6f f158
* f159 = MI_IND_mwh; expected 21523181.16
quietly summarize value if role == "MI_IND_mwh"
scalar f159 = r(sum)
display "MI_IND_mwh = " %20.6f f159
* f160 = MI_IND_pmean; expected 93.03333333333333
quietly summarize value if role == "MI_IND_p"
scalar f160 = r(mean)
display "MI_IND_pmean = " %20.6f f160
* f161 = MI_res_over_ind_plain; expected 2.3444404633942435
scalar f161 = f156/f160
display "MI_res_over_ind_plain = " %20.6f f161
* f162 = MN_RES_mwh; expected 18041782.31
quietly summarize value if role == "MN_RES_mwh"
scalar f162 = r(sum)
display "MN_RES_mwh = " %20.6f f162
* f163 = MN_RES_pmean; expected 165.44444444444446
quietly summarize value if role == "MN_RES_p"
scalar f163 = r(mean)
display "MN_RES_pmean = " %20.6f f163
* f164 = MN_COM_mwh; expected 17990414.47
quietly summarize value if role == "MN_COM_mwh"
scalar f164 = r(sum)
display "MN_COM_mwh = " %20.6f f164
* f165 = MN_COM_pmean; expected 127.25555555555555
quietly summarize value if role == "MN_COM_p"
scalar f165 = r(mean)
display "MN_COM_pmean = " %20.6f f165
* f166 = MN_IND_mwh; expected 14875215.71
quietly summarize value if role == "MN_IND_mwh"
scalar f166 = r(sum)
display "MN_IND_mwh = " %20.6f f166
* f167 = MN_IND_pmean; expected 97.77777777777777
quietly summarize value if role == "MN_IND_p"
scalar f167 = r(mean)
display "MN_IND_pmean = " %20.6f f167
* f168 = MN_res_over_ind_plain; expected 1.6920454545454549
scalar f168 = f163/f167
display "MN_res_over_ind_plain = " %20.6f f168
* f169 = MO_RES_mwh; expected 29104654.45
quietly summarize value if role == "MO_RES_mwh"
scalar f169 = r(sum)
display "MO_RES_mwh = " %20.6f f169
* f170 = MO_RES_pmean; expected 143.82222222222222
quietly summarize value if role == "MO_RES_p"
scalar f170 = r(mean)
display "MO_RES_pmean = " %20.6f f170
* f171 = MO_COM_mwh; expected 24306402.88
quietly summarize value if role == "MO_COM_mwh"
scalar f171 = r(sum)
display "MO_COM_mwh = " %20.6f f171
* f172 = MO_COM_pmean; expected 112.02222222222223
quietly summarize value if role == "MO_COM_p"
scalar f172 = r(mean)
display "MO_COM_pmean = " %20.6f f172
* f173 = MO_IND_mwh; expected 10036685.41
quietly summarize value if role == "MO_IND_mwh"
scalar f173 = r(sum)
display "MO_IND_mwh = " %20.6f f173
* f174 = MO_IND_pmean; expected 89.17777777777778
quietly summarize value if role == "MO_IND_p"
scalar f174 = r(mean)
display "MO_IND_pmean = " %20.6f f174
* f175 = MO_res_over_ind_plain; expected 1.6127585347620235
scalar f175 = f170/f174
display "MO_res_over_ind_plain = " %20.6f f175
* f176 = MS_RES_mwh; expected 15323555.52
quietly summarize value if role == "MS_RES_mwh"
scalar f176 = r(sum)
display "MS_RES_mwh = " %20.6f f176
* f177 = MS_RES_pmean; expected 151.66666666666666
quietly summarize value if role == "MS_RES_p"
scalar f177 = r(mean)
display "MS_RES_pmean = " %20.6f f177
* f178 = MS_COM_mwh; expected 11246692.58
quietly summarize value if role == "MS_COM_mwh"
scalar f178 = r(sum)
display "MS_COM_mwh = " %20.6f f178
* f179 = MS_COM_pmean; expected 139.85555555555555
quietly summarize value if role == "MS_COM_p"
scalar f179 = r(mean)
display "MS_COM_pmean = " %20.6f f179
* f180 = MS_IND_mwh; expected 13224868.79
quietly summarize value if role == "MS_IND_mwh"
scalar f180 = r(sum)
display "MS_IND_mwh = " %20.6f f180
* f181 = MS_IND_pmean; expected 75.97777777777777
quietly summarize value if role == "MS_IND_p"
scalar f181 = r(mean)
display "MS_IND_pmean = " %20.6f f181
* f182 = MS_res_over_ind_plain; expected 1.9961977186311786
scalar f182 = f177/f181
display "MS_res_over_ind_plain = " %20.6f f182
* f183 = MT_RES_mwh; expected 4274520.13
quietly summarize value if role == "MT_RES_mwh"
scalar f183 = r(sum)
display "MT_RES_mwh = " %20.6f f183
* f184 = MT_RES_pmean; expected 144.0
quietly summarize value if role == "MT_RES_p"
scalar f184 = r(mean)
display "MT_RES_pmean = " %20.6f f184
* f185 = MT_COM_mwh; expected 3882494.93
quietly summarize value if role == "MT_COM_mwh"
scalar f185 = r(sum)
display "MT_COM_mwh = " %20.6f f185
* f186 = MT_COM_pmean; expected 129.92222222222222
quietly summarize value if role == "MT_COM_p"
scalar f186 = r(mean)
display "MT_COM_pmean = " %20.6f f186
* f187 = MT_IND_mwh; expected 3301635.93
quietly summarize value if role == "MT_IND_mwh"
scalar f187 = r(sum)
display "MT_IND_mwh = " %20.6f f187
* f188 = MT_IND_pmean; expected 69.92222222222222
quietly summarize value if role == "MT_IND_p"
scalar f188 = r(mean)
display "MT_IND_pmean = " %20.6f f188
* f189 = MT_res_over_ind_plain; expected 2.0594311139361197
scalar f189 = f184/f188
display "MT_res_over_ind_plain = " %20.6f f189
* f190 = NC_RES_mwh; expected 51829787.78
quietly summarize value if role == "NC_RES_mwh"
scalar f190 = r(sum)
display "NC_RES_mwh = " %20.6f f190
* f191 = NC_RES_pmean; expected 151.02222222222224
quietly summarize value if role == "NC_RES_p"
scalar f191 = r(mean)
display "NC_RES_pmean = " %20.6f f191
* f192 = NC_COM_mwh; expected 39748501.019999996
quietly summarize value if role == "NC_COM_mwh"
scalar f192 = r(sum)
display "NC_COM_mwh = " %20.6f f192
* f193 = NC_COM_pmean; expected 106.48888888888888
quietly summarize value if role == "NC_COM_p"
scalar f193 = r(mean)
display "NC_COM_pmean = " %20.6f f193
* f194 = NC_IND_mwh; expected 19512955.15
quietly summarize value if role == "NC_IND_mwh"
scalar f194 = r(sum)
display "NC_IND_mwh = " %20.6f f194
* f195 = NC_IND_pmean; expected 80.04444444444444
quietly summarize value if role == "NC_IND_p"
scalar f195 = r(mean)
display "NC_IND_pmean = " %20.6f f195
* f196 = NC_res_over_ind_plain; expected 1.8867295946696283
scalar f196 = f191/f195
display "NC_res_over_ind_plain = " %20.6f f196
* f197 = ND_RES_mwh; expected 3816111.7800000003
quietly summarize value if role == "ND_RES_mwh"
scalar f197 = r(sum)
display "ND_RES_mwh = " %20.6f f197
* f198 = ND_RES_pmean; expected 128.43333333333334
quietly summarize value if role == "ND_RES_p"
scalar f198 = r(mean)
display "ND_RES_pmean = " %20.6f f198
* f199 = ND_COM_mwh; expected 8557541.96
quietly summarize value if role == "ND_COM_mwh"
scalar f199 = r(sum)
display "ND_COM_mwh = " %20.6f f199
* f200 = ND_COM_pmean; expected 77.3111111111111
quietly summarize value if role == "ND_COM_p"
scalar f200 = r(mean)
display "ND_COM_pmean = " %20.6f f200
* f201 = ND_IND_mwh; expected 10241033.53
quietly summarize value if role == "ND_IND_mwh"
scalar f201 = r(sum)
display "ND_IND_mwh = " %20.6f f201
* f202 = ND_IND_pmean; expected 81.97777777777777
quietly summarize value if role == "ND_IND_p"
scalar f202 = r(mean)
display "ND_IND_pmean = " %20.6f f202
* f203 = ND_res_over_ind_plain; expected 1.5666847384114937
scalar f203 = f198/f202
display "ND_res_over_ind_plain = " %20.6f f203
* f204 = NE_RES_mwh; expected 8311969.65
quietly summarize value if role == "NE_RES_mwh"
scalar f204 = r(sum)
display "NE_RES_mwh = " %20.6f f204
* f205 = NE_RES_pmean; expected 130.46666666666667
quietly summarize value if role == "NE_RES_p"
scalar f205 = r(mean)
display "NE_RES_pmean = " %20.6f f205
* f206 = NE_COM_mwh; expected 13326159.96
quietly summarize value if role == "NE_COM_mwh"
scalar f206 = r(sum)
display "NE_COM_mwh = " %20.6f f206
* f207 = NE_COM_pmean; expected 90.28888888888889
quietly summarize value if role == "NE_COM_p"
scalar f207 = r(mean)
display "NE_COM_pmean = " %20.6f f207
* f208 = NE_IND_mwh; expected 9326668.46
quietly summarize value if role == "NE_IND_mwh"
scalar f208 = r(sum)
display "NE_IND_mwh = " %20.6f f208
* f209 = NE_IND_pmean; expected 85.92222222222223
quietly summarize value if role == "NE_IND_p"
scalar f209 = r(mean)
display "NE_IND_pmean = " %20.6f f209
* f210 = NE_res_over_ind_plain; expected 1.5184275184275182
scalar f210 = f205/f209
display "NE_res_over_ind_plain = " %20.6f f210
* f211 = NH_RES_mwh; expected 3917766.66
quietly summarize value if role == "NH_RES_mwh"
scalar f211 = r(sum)
display "NH_RES_mwh = " %20.6f f211
* f212 = NH_RES_pmean; expected 271.94444444444446
quietly summarize value if role == "NH_RES_p"
scalar f212 = r(mean)
display "NH_RES_pmean = " %20.6f f212
* f213 = NH_COM_mwh; expected 3262315.03
quietly summarize value if role == "NH_COM_mwh"
scalar f213 = r(sum)
display "NH_COM_mwh = " %20.6f f213
* f214 = NH_COM_pmean; expected 213.5
quietly summarize value if role == "NH_COM_p"
scalar f214 = r(mean)
display "NH_COM_pmean = " %20.6f f214
* f215 = NH_IND_mwh; expected 1359866.13
quietly summarize value if role == "NH_IND_mwh"
scalar f215 = r(sum)
display "NH_IND_mwh = " %20.6f f215
* f216 = NH_IND_pmean; expected 179.38888888888889
quietly summarize value if role == "NH_IND_p"
scalar f216 = r(mean)
display "NH_IND_pmean = " %20.6f f216
* f217 = NH_res_over_ind_plain; expected 1.515949210281821
scalar f217 = f212/f216
display "NH_res_over_ind_plain = " %20.6f f217
* f218 = NJ_RES_mwh; expected 24487093.68
quietly summarize value if role == "NJ_RES_mwh"
scalar f218 = r(sum)
display "NJ_RES_mwh = " %20.6f f218
* f219 = NJ_RES_pmean; expected 239.9111111111111
quietly summarize value if role == "NJ_RES_p"
scalar f219 = r(mean)
display "NJ_RES_pmean = " %20.6f f219
* f220 = NJ_COM_mwh; expected 28352907.75
quietly summarize value if role == "NJ_COM_mwh"
scalar f220 = r(sum)
display "NJ_COM_mwh = " %20.6f f220
* f221 = NJ_COM_pmean; expected 178.5
quietly summarize value if role == "NJ_COM_p"
scalar f221 = r(mean)
display "NJ_COM_pmean = " %20.6f f221
* f222 = NJ_IND_mwh; expected 4554564.21
quietly summarize value if role == "NJ_IND_mwh"
scalar f222 = r(sum)
display "NJ_IND_mwh = " %20.6f f222
* f223 = NJ_IND_pmean; expected 152.1222222222222
quietly summarize value if role == "NJ_IND_p"
scalar f223 = r(mean)
display "NJ_IND_pmean = " %20.6f f223
* f224 = NJ_res_over_ind_plain; expected 1.5770944416039734
scalar f224 = f219/f223
display "NJ_res_over_ind_plain = " %20.6f f224
* f225 = NV_RES_mwh; expected 12230290.48
quietly summarize value if role == "NV_RES_mwh"
scalar f225 = r(sum)
display "NV_RES_mwh = " %20.6f f225
* f226 = NV_RES_pmean; expected 135.84444444444443
quietly summarize value if role == "NV_RES_p"
scalar f226 = r(mean)
display "NV_RES_pmean = " %20.6f f226
* f227 = NV_COM_mwh; expected 11728965.23
quietly summarize value if role == "NV_COM_mwh"
scalar f227 = r(sum)
display "NV_COM_mwh = " %20.6f f227
* f228 = NV_COM_pmean; expected 93.77777777777777
quietly summarize value if role == "NV_COM_p"
scalar f228 = r(mean)
display "NV_COM_pmean = " %20.6f f228
* f229 = NV_IND_mwh; expected 9131733.77
quietly summarize value if role == "NV_IND_mwh"
scalar f229 = r(sum)
display "NV_IND_mwh = " %20.6f f229
* f230 = NV_IND_pmean; expected 87.23333333333333
quietly summarize value if role == "NV_IND_p"
scalar f230 = r(mean)
display "NV_IND_pmean = " %20.6f f230
* f231 = NV_res_over_ind_plain; expected 1.557253853012355
scalar f231 = f226/f230
display "NV_res_over_ind_plain = " %20.6f f231
* f232 = NY_RES_mwh; expected 41366994.68
quietly summarize value if role == "NY_RES_mwh"
scalar f232 = r(sum)
display "NY_RES_mwh = " %20.6f f232
* f233 = NY_RES_pmean; expected 291.85555555555555
quietly summarize value if role == "NY_RES_p"
scalar f233 = r(mean)
display "NY_RES_pmean = " %20.6f f233
* f234 = NY_COM_mwh; expected 55100387.74
quietly summarize value if role == "NY_COM_mwh"
scalar f234 = r(sum)
display "NY_COM_mwh = " %20.6f f234
* f235 = NY_COM_pmean; expected 229.0111111111111
quietly summarize value if role == "NY_COM_p"
scalar f235 = r(mean)
display "NY_COM_pmean = " %20.6f f235
* f236 = NY_IND_mwh; expected 11013495.8
quietly summarize value if role == "NY_IND_mwh"
scalar f236 = r(sum)
display "NY_IND_mwh = " %20.6f f236
* f237 = NY_IND_pmean; expected 103.1888888888889
quietly summarize value if role == "NY_IND_p"
scalar f237 = r(mean)
display "NY_IND_pmean = " %20.6f f237
* f238 = NY_res_over_ind_plain; expected 2.828362226768601
scalar f238 = f233/f237
display "NY_res_over_ind_plain = " %20.6f f238
* f239 = OH_RES_mwh; expected 41553351.57
quietly summarize value if role == "OH_RES_mwh"
scalar f239 = r(sum)
display "OH_RES_mwh = " %20.6f f239
* f240 = OH_RES_pmean; expected 189.0
quietly summarize value if role == "OH_RES_p"
scalar f240 = r(mean)
display "OH_RES_pmean = " %20.6f f240
* f241 = OH_COM_mwh; expected 49198964.7
quietly summarize value if role == "OH_COM_mwh"
scalar f241 = r(sum)
display "OH_COM_mwh = " %20.6f f241
* f242 = OH_COM_pmean; expected 135.45555555555555
quietly summarize value if role == "OH_COM_p"
scalar f242 = r(mean)
display "OH_COM_pmean = " %20.6f f242
* f243 = OH_IND_mwh; expected 38530921.6
quietly summarize value if role == "OH_IND_mwh"
scalar f243 = r(sum)
display "OH_IND_mwh = " %20.6f f243
* f244 = OH_IND_pmean; expected 102.28888888888889
quietly summarize value if role == "OH_IND_p"
scalar f244 = r(mean)
display "OH_IND_pmean = " %20.6f f244
* f245 = OH_res_over_ind_plain; expected 1.8477080165109712
scalar f245 = f240/f244
display "OH_res_over_ind_plain = " %20.6f f245
* f246 = OK_RES_mwh; expected 20371802.64
quietly summarize value if role == "OK_RES_mwh"
scalar f246 = r(sum)
display "OK_RES_mwh = " %20.6f f246
* f247 = OK_RES_pmean; expected 138.32222222222222
quietly summarize value if role == "OK_RES_p"
scalar f247 = r(mean)
display "OK_RES_pmean = " %20.6f f247
* f248 = OK_COM_mwh; expected 21820246.59
quietly summarize value if role == "OK_COM_mwh"
scalar f248 = r(sum)
display "OK_COM_mwh = " %20.6f f248
* f249 = OK_COM_pmean; expected 94.41111111111111
quietly summarize value if role == "OK_COM_p"
scalar f249 = r(mean)
display "OK_COM_pmean = " %20.6f f249
* f250 = OK_IND_mwh; expected 16684792.98
quietly summarize value if role == "OK_IND_mwh"
scalar f250 = r(sum)
display "OK_IND_mwh = " %20.6f f250
* f251 = OK_IND_pmean; expected 70.4
quietly summarize value if role == "OK_IND_p"
scalar f251 = r(mean)
display "OK_IND_pmean = " %20.6f f251
* f252 = OK_res_over_ind_plain; expected 1.9648042929292928
scalar f252 = f247/f251
display "OK_res_over_ind_plain = " %20.6f f252
* f253 = OR_RES_mwh; expected 14213509.29
quietly summarize value if role == "OR_RES_mwh"
scalar f253 = r(sum)
display "OR_RES_mwh = " %20.6f f253
* f254 = OR_RES_pmean; expected 155.72222222222223
quietly summarize value if role == "OR_RES_p"
scalar f254 = r(mean)
display "OR_RES_pmean = " %20.6f f254
* f255 = OR_COM_mwh; expected 21573613.06
quietly summarize value if role == "OR_COM_mwh"
scalar f255 = r(sum)
display "OR_COM_mwh = " %20.6f f255
* f256 = OR_COM_pmean; expected 104.92222222222222
quietly summarize value if role == "OR_COM_p"
scalar f256 = r(mean)
display "OR_COM_pmean = " %20.6f f256
* f257 = OR_IND_mwh; expected 11834689.37
quietly summarize value if role == "OR_IND_mwh"
scalar f257 = r(sum)
display "OR_IND_mwh = " %20.6f f257
* f258 = OR_IND_pmean; expected 83.94444444444444
quietly summarize value if role == "OR_IND_p"
scalar f258 = r(mean)
display "OR_IND_pmean = " %20.6f f258
* f259 = OR_res_over_ind_plain; expected 1.85506287227002
scalar f259 = f254/f258
display "OR_res_over_ind_plain = " %20.6f f259
* f260 = PA_RES_mwh; expected 42982470.0
quietly summarize value if role == "PA_RES_mwh"
scalar f260 = r(sum)
display "PA_RES_mwh = " %20.6f f260
* f261 = PA_RES_pmean; expected 213.15555555555557
quietly summarize value if role == "PA_RES_p"
scalar f261 = r(mean)
display "PA_RES_pmean = " %20.6f f261
* f262 = PA_COM_mwh; expected 30799046.54
quietly summarize value if role == "PA_COM_mwh"
scalar f262 = r(sum)
display "PA_COM_mwh = " %20.6f f262
* f263 = PA_COM_pmean; expected 138.67777777777778
quietly summarize value if role == "PA_COM_p"
scalar f263 = r(mean)
display "PA_COM_pmean = " %20.6f f263
* f264 = PA_IND_mwh; expected 35173685.96
quietly summarize value if role == "PA_IND_mwh"
scalar f264 = r(sum)
display "PA_IND_mwh = " %20.6f f264
* f265 = PA_IND_pmean; expected 107.76666666666667
quietly summarize value if role == "PA_IND_p"
scalar f265 = r(mean)
display "PA_IND_pmean = " %20.6f f265
* f266 = PA_res_over_ind_plain; expected 1.9779358696772864
scalar f266 = f261/f265
display "PA_res_over_ind_plain = " %20.6f f266
* f267 = RI_RES_mwh; expected 2500618.65
quietly summarize value if role == "RI_RES_mwh"
scalar f267 = r(sum)
display "RI_RES_mwh = " %20.6f f267
* f268 = RI_RES_pmean; expected 292.1
quietly summarize value if role == "RI_RES_p"
scalar f268 = r(mean)
display "RI_RES_pmean = " %20.6f f268
* f269 = RI_COM_mwh; expected 2801277.57
quietly summarize value if role == "RI_COM_mwh"
scalar f269 = r(sum)
display "RI_COM_mwh = " %20.6f f269
* f270 = RI_COM_pmean; expected 235.95555555555555
quietly summarize value if role == "RI_COM_p"
scalar f270 = r(mean)
display "RI_COM_pmean = " %20.6f f270
* f271 = RI_IND_mwh; expected 462133.32
quietly summarize value if role == "RI_IND_mwh"
scalar f271 = r(sum)
display "RI_IND_mwh = " %20.6f f271
* f272 = RI_IND_pmean; expected 214.07777777777778
quietly summarize value if role == "RI_IND_p"
scalar f272 = r(mean)
display "RI_IND_pmean = " %20.6f f272
* f273 = RI_res_over_ind_plain; expected 1.3644573623293716
scalar f273 = f268/f272
display "RI_res_over_ind_plain = " %20.6f f273
* f274 = SC_RES_mwh; expected 27375595.89
quietly summarize value if role == "SC_RES_mwh"
scalar f274 = r(sum)
display "SC_RES_mwh = " %20.6f f274
* f275 = SC_RES_pmean; expected 160.60000000000002
quietly summarize value if role == "SC_RES_p"
scalar f275 = r(mean)
display "SC_RES_pmean = " %20.6f f275
* f276 = SC_COM_mwh; expected 21468272.650000002
quietly summarize value if role == "SC_COM_mwh"
scalar f276 = r(sum)
display "SC_COM_mwh = " %20.6f f276
* f277 = SC_COM_pmean; expected 118.95555555555555
quietly summarize value if role == "SC_COM_p"
scalar f277 = r(mean)
display "SC_COM_pmean = " %20.6f f277
* f278 = SC_IND_mwh; expected 19289912.29
quietly summarize value if role == "SC_IND_mwh"
scalar f278 = r(sum)
display "SC_IND_mwh = " %20.6f f278
* f279 = SC_IND_pmean; expected 79.03333333333333
quietly summarize value if role == "SC_IND_p"
scalar f279 = r(mean)
display "SC_IND_pmean = " %20.6f f279
* f280 = SC_res_over_ind_plain; expected 2.0320539856600592
scalar f280 = f275/f279
display "SC_res_over_ind_plain = " %20.6f f280
* f281 = SD_RES_mwh; expected 4056695.75
quietly summarize value if role == "SD_RES_mwh"
scalar f281 = r(sum)
display "SD_RES_mwh = " %20.6f f281
* f282 = SD_RES_pmean; expected 148.35555555555555
quietly summarize value if role == "SD_RES_p"
scalar f282 = r(mean)
display "SD_RES_pmean = " %20.6f f282
* f283 = SD_COM_mwh; expected 4122673.77
quietly summarize value if role == "SD_COM_mwh"
scalar f283 = r(sum)
display "SD_COM_mwh = " %20.6f f283
* f284 = SD_COM_pmean; expected 117.21111111111112
quietly summarize value if role == "SD_COM_p"
scalar f284 = r(mean)
display "SD_COM_pmean = " %20.6f f284
* f285 = SD_IND_mwh; expected 2520837.0
quietly summarize value if role == "SD_IND_mwh"
scalar f285 = r(sum)
display "SD_IND_mwh = " %20.6f f285
* f286 = SD_IND_pmean; expected 94.87777777777778
quietly summarize value if role == "SD_IND_p"
scalar f286 = r(mean)
display "SD_IND_pmean = " %20.6f f286
* f287 = SD_res_over_ind_plain; expected 1.563649139243471
scalar f287 = f282/f286
display "SD_res_over_ind_plain = " %20.6f f287
* f288 = TN_RES_mwh; expected 36307236.58
quietly summarize value if role == "TN_RES_mwh"
scalar f288 = r(sum)
display "TN_RES_mwh = " %20.6f f288
* f289 = TN_RES_pmean; expected 138.77777777777777
quietly summarize value if role == "TN_RES_p"
scalar f289 = r(mean)
display "TN_RES_pmean = " %20.6f f289
* f290 = TN_COM_mwh; expected 28561826.91
quietly summarize value if role == "TN_COM_mwh"
scalar f290 = r(sum)
display "TN_COM_mwh = " %20.6f f290
* f291 = TN_COM_pmean; expected 135.47777777777776
quietly summarize value if role == "TN_COM_p"
scalar f291 = r(mean)
display "TN_COM_pmean = " %20.6f f291
* f292 = TN_IND_mwh; expected 19729445.06
quietly summarize value if role == "TN_IND_mwh"
scalar f292 = r(sum)
display "TN_IND_mwh = " %20.6f f292
* f293 = TN_IND_pmean; expected 68.32222222222222
quietly summarize value if role == "TN_IND_p"
scalar f293 = r(mean)
display "TN_IND_pmean = " %20.6f f293
* f294 = TN_res_over_ind_plain; expected 2.031224589364124
scalar f294 = f289/f293
display "TN_res_over_ind_plain = " %20.6f f294
* f295 = TX_RES_mwh; expected 138964799.19
quietly summarize value if role == "TX_RES_mwh"
scalar f295 = r(sum)
display "TX_RES_mwh = " %20.6f f295
* f296 = TX_RES_pmean; expected 160.6222222222222
quietly summarize value if role == "TX_RES_p"
scalar f296 = r(mean)
display "TX_RES_pmean = " %20.6f f296
* f297 = TX_COM_mwh; expected 142668598.49
quietly summarize value if role == "TX_COM_mwh"
scalar f297 = r(sum)
display "TX_COM_mwh = " %20.6f f297
* f298 = TX_COM_pmean; expected 86.41111111111111
quietly summarize value if role == "TX_COM_p"
scalar f298 = r(mean)
display "TX_COM_pmean = " %20.6f f298
* f299 = TX_IND_mwh; expected 129836513.41
quietly summarize value if role == "TX_IND_mwh"
scalar f299 = r(sum)
display "TX_IND_mwh = " %20.6f f299
* f300 = TX_IND_pmean; expected 67.92222222222222
quietly summarize value if role == "TX_IND_p"
scalar f300 = r(mean)
display "TX_IND_pmean = " %20.6f f300
* f301 = TX_res_over_ind_plain; expected 2.3647963356780632
scalar f301 = f296/f300
display "TX_res_over_ind_plain = " %20.6f f301
* f302 = UT_RES_mwh; expected 9729479.02
quietly summarize value if role == "UT_RES_mwh"
scalar f302 = r(sum)
display "UT_RES_mwh = " %20.6f f302
* f303 = UT_RES_pmean; expected 132.04444444444445
quietly summarize value if role == "UT_RES_p"
scalar f303 = r(mean)
display "UT_RES_pmean = " %20.6f f303
* f304 = UT_COM_mwh; expected 12072990.47
quietly summarize value if role == "UT_COM_mwh"
scalar f304 = r(sum)
display "UT_COM_mwh = " %20.6f f304
* f305 = UT_COM_pmean; expected 103.74444444444445
quietly summarize value if role == "UT_COM_p"
scalar f305 = r(mean)
display "UT_COM_pmean = " %20.6f f305
* f306 = UT_IND_mwh; expected 6446853.71
quietly summarize value if role == "UT_IND_mwh"
scalar f306 = r(sum)
display "UT_IND_mwh = " %20.6f f306
* f307 = UT_IND_pmean; expected 85.69999999999999
quietly summarize value if role == "UT_IND_p"
scalar f307 = r(mean)
display "UT_IND_pmean = " %20.6f f307
* f308 = UT_res_over_ind_plain; expected 1.5407753144042529
scalar f308 = f303/f307
display "UT_res_over_ind_plain = " %20.6f f308
* f309 = VA_RES_mwh; expected 36987917.48
quietly summarize value if role == "VA_RES_mwh"
scalar f309 = r(sum)
display "VA_RES_mwh = " %20.6f f309
* f310 = VA_RES_pmean; expected 171.13333333333333
quietly summarize value if role == "VA_RES_p"
scalar f310 = r(mean)
display "VA_RES_pmean = " %20.6f f310
* f311 = VA_COM_mwh; expected 67870712.75999999
quietly summarize value if role == "VA_COM_mwh"
scalar f311 = r(sum)
display "VA_COM_mwh = " %20.6f f311
* f312 = VA_COM_pmean; expected 112.3111111111111
quietly summarize value if role == "VA_COM_p"
scalar f312 = r(mean)
display "VA_COM_pmean = " %20.6f f312
* f313 = VA_IND_mwh; expected 10047644.71
quietly summarize value if role == "VA_IND_mwh"
scalar f313 = r(sum)
display "VA_IND_mwh = " %20.6f f313
* f314 = VA_IND_pmean; expected 100.5
quietly summarize value if role == "VA_IND_p"
scalar f314 = r(mean)
display "VA_IND_pmean = " %20.6f f314
* f315 = VA_res_over_ind_plain; expected 1.7028192371475952
scalar f315 = f310/f314
display "VA_res_over_ind_plain = " %20.6f f315
* f316 = VT_RES_mwh; expected 1661314.69
quietly summarize value if role == "VT_RES_mwh"
scalar f316 = r(sum)
display "VT_RES_mwh = " %20.6f f316
* f317 = VT_RES_pmean; expected 241.10000000000002
quietly summarize value if role == "VT_RES_p"
scalar f317 = r(mean)
display "VT_RES_pmean = " %20.6f f317
* f318 = VT_COM_mwh; expected 1503419.71
quietly summarize value if role == "VT_COM_mwh"
scalar f318 = r(sum)
display "VT_COM_mwh = " %20.6f f318
* f319 = VT_COM_pmean; expected 209.35555555555555
quietly summarize value if role == "VT_COM_p"
scalar f319 = r(mean)
display "VT_COM_pmean = " %20.6f f319
* f320 = VT_IND_mwh; expected 953463.11
quietly summarize value if role == "VT_IND_mwh"
scalar f320 = r(sum)
display "VT_IND_mwh = " %20.6f f320
* f321 = VT_IND_pmean; expected 129.17777777777778
quietly summarize value if role == "VT_IND_p"
scalar f321 = r(mean)
display "VT_IND_pmean = " %20.6f f321
* f322 = VT_res_over_ind_plain; expected 1.866420092895235
scalar f322 = f317/f321
display "VT_res_over_ind_plain = " %20.6f f322
* f323 = WA_RES_mwh; expected 28372061.32
quietly summarize value if role == "WA_RES_mwh"
scalar f323 = r(sum)
display "WA_RES_mwh = " %20.6f f323
* f324 = WA_RES_pmean; expected 145.38888888888889
quietly summarize value if role == "WA_RES_p"
scalar f324 = r(mean)
display "WA_RES_pmean = " %20.6f f324
* f325 = WA_COM_mwh; expected 25673192.32
quietly summarize value if role == "WA_COM_mwh"
scalar f325 = r(sum)
display "WA_COM_mwh = " %20.6f f325
* f326 = WA_COM_pmean; expected 118.27777777777777
quietly summarize value if role == "WA_COM_p"
scalar f326 = r(mean)
display "WA_COM_pmean = " %20.6f f326
* f327 = WA_IND_mwh; expected 13375007.93
quietly summarize value if role == "WA_IND_mwh"
scalar f327 = r(sum)
display "WA_IND_mwh = " %20.6f f327
* f328 = WA_IND_pmean; expected 72.12222222222222
quietly summarize value if role == "WA_IND_p"
scalar f328 = r(mean)
display "WA_IND_pmean = " %20.6f f328
* f329 = WA_res_over_ind_plain; expected 2.0158681250962873
scalar f329 = f324/f328
display "WA_res_over_ind_plain = " %20.6f f329
* f330 = WI_RES_mwh; expected 17661087.17
quietly summarize value if role == "WI_RES_mwh"
scalar f330 = r(sum)
display "WI_RES_mwh = " %20.6f f330
* f331 = WI_RES_pmean; expected 191.2111111111111
quietly summarize value if role == "WI_RES_p"
scalar f331 = r(mean)
display "WI_RES_pmean = " %20.6f f331
* f332 = WI_COM_mwh; expected 18432609.29
quietly summarize value if role == "WI_COM_mwh"
scalar f332 = r(sum)
display "WI_COM_mwh = " %20.6f f332
* f333 = WI_COM_pmean; expected 137.23333333333335
quietly summarize value if role == "WI_COM_p"
scalar f333 = r(mean)
display "WI_COM_pmean = " %20.6f f333
* f334 = WI_IND_mwh; expected 18610431.82
quietly summarize value if role == "WI_IND_mwh"
scalar f334 = r(sum)
display "WI_IND_mwh = " %20.6f f334
* f335 = WI_IND_pmean; expected 96.42222222222222
quietly summarize value if role == "WI_IND_p"
scalar f335 = r(mean)
display "WI_IND_pmean = " %20.6f f335
* f336 = WI_res_over_ind_plain; expected 1.9830606130444803
scalar f336 = f331/f335
display "WI_res_over_ind_plain = " %20.6f f336
* f337 = WV_RES_mwh; expected 8354956.13
quietly summarize value if role == "WV_RES_mwh"
scalar f337 = r(sum)
display "WV_RES_mwh = " %20.6f f337
* f338 = WV_RES_pmean; expected 157.97777777777776
quietly summarize value if role == "WV_RES_p"
scalar f338 = r(mean)
display "WV_RES_pmean = " %20.6f f338
* f339 = WV_COM_mwh; expected 6291376.1
quietly summarize value if role == "WV_COM_mwh"
scalar f339 = r(sum)
display "WV_COM_mwh = " %20.6f f339
* f340 = WV_COM_pmean; expected 116.56666666666666
quietly summarize value if role == "WV_COM_p"
scalar f340 = r(mean)
display "WV_COM_pmean = " %20.6f f340
* f341 = WV_IND_mwh; expected 10786076.47
quietly summarize value if role == "WV_IND_mwh"
scalar f341 = r(sum)
display "WV_IND_mwh = " %20.6f f341
* f342 = WV_IND_pmean; expected 82.53333333333333
quietly summarize value if role == "WV_IND_p"
scalar f342 = r(mean)
display "WV_IND_pmean = " %20.6f f342
* f343 = WV_res_over_ind_plain; expected 1.9141087775982766
scalar f343 = f338/f342
display "WV_res_over_ind_plain = " %20.6f f343
* f344 = WY_RES_mwh; expected 2182671.67
quietly summarize value if role == "WY_RES_mwh"
scalar f344 = r(sum)
display "WY_RES_mwh = " %20.6f f344
* f345 = WY_RES_pmean; expected 142.14444444444445
quietly summarize value if role == "WY_RES_p"
scalar f345 = r(mean)
display "WY_RES_pmean = " %20.6f f345
* f346 = WY_COM_mwh; expected 4504605.23
quietly summarize value if role == "WY_COM_mwh"
scalar f346 = r(sum)
display "WY_COM_mwh = " %20.6f f346
* f347 = WY_COM_pmean; expected 98.16666666666667
quietly summarize value if role == "WY_COM_p"
scalar f347 = r(mean)
display "WY_COM_pmean = " %20.6f f347
* f348 = WY_IND_mwh; expected 6679700.2
quietly summarize value if role == "WY_IND_mwh"
scalar f348 = r(sum)
display "WY_IND_mwh = " %20.6f f348
* f349 = WY_IND_pmean; expected 87.30000000000001
quietly summarize value if role == "WY_IND_p"
scalar f349 = r(mean)
display "WY_IND_pmean = " %20.6f f349
* f350 = WY_res_over_ind_plain; expected 1.6282296041746211
scalar f350 = f345/f349
display "WY_res_over_ind_plain = " %20.6f f350
