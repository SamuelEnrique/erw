* Reprint the figures of question q280 of chain 920 from q280.csv (Stata; not run here).
* In how many states does one kind of power plant make more than half the electricity, and which kinds?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q280.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_AK; expected 7537732.25
quietly summarize value if role == "ALL_AK"
scalar f1 = r(sum)
display "all_AK = " %20.6f f1
* f2 = months_AK; expected 12.0
quietly summarize value if role == "ALL_AK"
scalar f2 = r(N)
display "months_AK = " %20.6f f2
* f3 = COW_AK; expected 789644.22
quietly summarize value if role == "COW_AK"
scalar f3 = r(sum)
display "COW_AK = " %20.6f f3
* f4 = COW_share_AK; expected 10.475885767897898
scalar f4 = f3/f1*100
display "COW_share_AK = " %20.6f f4
* f5 = NG_AK; expected 3769650.84
quietly summarize value if role == "NG_AK"
scalar f5 = r(sum)
display "NG_AK = " %20.6f f5
* f6 = NG_share_AK; expected 50.01041049182928
scalar f6 = f5/f1*100
display "NG_share_AK = " %20.6f f6
* f7 = HYC_AK; expected 1772606.93
quietly summarize value if role == "HYC_AK"
scalar f7 = r(sum)
display "HYC_AK = " %20.6f f7
* f8 = HYC_share_AK; expected 23.51644859765349
scalar f8 = f7/f1*100
display "HYC_share_AK = " %20.6f f8
* f9 = WND_AK; expected 123812.0
quietly summarize value if role == "WND_AK"
scalar f9 = r(sum)
display "WND_AK = " %20.6f f9
* f10 = WND_share_AK; expected 1.6425629870310134
scalar f10 = f9/f1*100
display "WND_share_AK = " %20.6f f10
* f11 = SUN_AK; expected 8024.0
quietly summarize value if role == "SUN_AK"
scalar f11 = r(sum)
display "SUN_AK = " %20.6f f11
* f12 = SUN_share_AK; expected 0.10645111465719681
scalar f12 = f11/f1*100
display "SUN_share_AK = " %20.6f f12
* f13 = PET_AK; expected 1041274.6699999999
quietly summarize value if role == "PET_AK"
scalar f13 = r(sum)
display "PET_AK = " %20.6f f13
* f14 = PET_share_AK; expected 13.814163669716445
scalar f14 = f13/f1*100
display "PET_share_AK = " %20.6f f14
* f15 = BIO_AK; expected 40472.61
quietly summarize value if role == "BIO_AK"
scalar f15 = r(sum)
display "BIO_AK = " %20.6f f15
* f16 = BIO_share_AK; expected 0.5369335054319554
scalar f16 = f15/f1*100
display "BIO_share_AK = " %20.6f f16
* f17 = OTH_AK; expected -7753.0
quietly summarize value if role == "OTH_AK"
scalar f17 = r(sum)
display "OTH_AK = " %20.6f f17
* f18 = OTH_share_AK; expected -0.10285586888549934
scalar f18 = f17/f1*100
display "OTH_share_AK = " %20.6f f18
* f19 = all_AL; expected 142994795.07
quietly summarize value if role == "ALL_AL"
scalar f19 = r(sum)
display "all_AL = " %20.6f f19
* f20 = months_AL; expected 12.0
quietly summarize value if role == "ALL_AL"
scalar f20 = r(N)
display "months_AL = " %20.6f f20
* f21 = COW_AL; expected 21661512.38
quietly summarize value if role == "COW_AL"
scalar f21 = r(sum)
display "COW_AL = " %20.6f f21
* f22 = COW_share_AL; expected 15.14846213066432
scalar f22 = f21/f19*100
display "COW_share_AL = " %20.6f f22
* f23 = NG_AL; expected 65595154.18
quietly summarize value if role == "NG_AL"
scalar f23 = r(sum)
display "NG_AL = " %20.6f f23
* f24 = NG_share_AL; expected 45.87240685780858
scalar f24 = f23/f19*100
display "NG_share_AL = " %20.6f f24
* f25 = NUC_AL; expected 42672668.0
quietly summarize value if role == "NUC_AL"
scalar f25 = r(sum)
display "NUC_AL = " %20.6f f25
* f26 = NUC_share_AL; expected 29.842112769986155
scalar f26 = f25/f19*100
display "NUC_share_AL = " %20.6f f26
* f27 = HYC_AL; expected 8582855.84
quietly summarize value if role == "HYC_AL"
scalar f27 = r(sum)
display "HYC_AL = " %20.6f f27
* f28 = HYC_share_AL; expected 6.002215560222628
scalar f28 = f27/f19*100
display "HYC_share_AL = " %20.6f f28
* f29 = SUN_AL; expected 1323287.0
quietly summarize value if role == "SUN_AL"
scalar f29 = r(sum)
display "SUN_AL = " %20.6f f29
* f30 = SUN_share_AL; expected 0.925409207623406
scalar f30 = f29/f19*100
display "SUN_share_AL = " %20.6f f30
* f31 = PET_AL; expected 10445.169999999998
quietly summarize value if role == "PET_AL"
scalar f31 = r(sum)
display "PET_AL = " %20.6f f31
* f32 = PET_share_AL; expected 0.00730458055825514
scalar f32 = f31/f19*100
display "PET_share_AL = " %20.6f f32
* f33 = BIO_AL; expected 3142346.59
quietly summarize value if role == "BIO_AL"
scalar f33 = r(sum)
display "BIO_AL = " %20.6f f33
* f34 = BIO_share_AL; expected 2.1975251535985856
scalar f34 = f33/f19*100
display "BIO_share_AL = " %20.6f f34
* f35 = OOG_AL; expected 0.0
quietly summarize value if role == "OOG_AL"
scalar f35 = r(sum)
display "OOG_AL = " %20.6f f35
* f36 = OOG_share_AL; expected 0.0
scalar f36 = f35/f19*100
display "OOG_share_AL = " %20.6f f36
* f37 = OTH_AL; expected 6525.93
quietly summarize value if role == "OTH_AL"
scalar f37 = r(sum)
display "OTH_AL = " %20.6f f37
* f38 = OTH_share_AL; expected 0.004563753524598831
scalar f38 = f37/f19*100
display "OTH_share_AL = " %20.6f f38
* f39 = all_AR; expected 68607241.02
quietly summarize value if role == "ALL_AR"
scalar f39 = r(sum)
display "all_AR = " %20.6f f39
* f40 = months_AR; expected 12.0
quietly summarize value if role == "ALL_AR"
scalar f40 = r(N)
display "months_AR = " %20.6f f40
* f41 = COW_AR; expected 20379592.36
quietly summarize value if role == "COW_AR"
scalar f41 = r(sum)
display "COW_AR = " %20.6f f41
* f42 = COW_share_AR; expected 29.704725123779653
scalar f42 = f41/f39*100
display "COW_share_AR = " %20.6f f42
* f43 = NG_AR; expected 23227484.85
quietly summarize value if role == "NG_AR"
scalar f43 = r(sum)
display "NG_AR = " %20.6f f43
* f44 = NG_share_AR; expected 33.85573374569727
scalar f44 = f43/f39*100
display "NG_share_AR = " %20.6f f44
* f45 = NUC_AR; expected 15193050.0
quietly summarize value if role == "NUC_AR"
scalar f45 = r(sum)
display "NUC_AR = " %20.6f f45
* f46 = NUC_share_AR; expected 22.144965712250414
scalar f46 = f45/f39*100
display "NUC_share_AR = " %20.6f f46
* f47 = HYC_AR; expected 3920304.0
quietly summarize value if role == "HYC_AR"
scalar f47 = r(sum)
display "HYC_AR = " %20.6f f47
* f48 = HYC_share_AR; expected 5.714125712848845
scalar f48 = f47/f39*100
display "HYC_share_AR = " %20.6f f48
* f49 = WND_AR; expected 176213.0
quietly summarize value if role == "WND_AR"
scalar f49 = r(sum)
display "WND_AR = " %20.6f f49
* f50 = WND_share_AR; expected 0.25684315151024856
scalar f50 = f49/f39*100
display "WND_share_AR = " %20.6f f50
* f51 = SUN_AR; expected 4737100.74
quietly summarize value if role == "SUN_AR"
scalar f51 = r(sum)
display "SUN_AR = " %20.6f f51
* f52 = SUN_share_AR; expected 6.904665848053949
scalar f52 = f51/f39*100
display "SUN_share_AR = " %20.6f f52
* f53 = PET_AR; expected 44355.12
quietly summarize value if role == "PET_AR"
scalar f53 = r(sum)
display "PET_AR = " %20.6f f53
* f54 = PET_share_AR; expected 0.06465078516576676
scalar f54 = f53/f39*100
display "PET_share_AR = " %20.6f f54
* f55 = BIO_AR; expected 817955.77
quietly summarize value if role == "BIO_AR"
scalar f55 = r(sum)
display "BIO_AR = " %20.6f f55
* f56 = BIO_share_AR; expected 1.1922295049899385
scalar f56 = f55/f39*100
display "BIO_share_AR = " %20.6f f56
* f57 = OTH_AR; expected 5792.2
quietly summarize value if role == "OTH_AR"
scalar f57 = r(sum)
display "OTH_AR = " %20.6f f57
* f58 = OTH_share_AR; expected 0.008442549086489996
scalar f58 = f57/f39*100
display "OTH_share_AR = " %20.6f f58
* f59 = HPS_AR; expected 105393.0
quietly summarize value if role == "HPS_AR"
scalar f59 = r(sum)
display "HPS_AR = " %20.6f f59
* f60 = HPS_share_AR; expected 0.1536178957688685
scalar f60 = f59/f39*100
display "HPS_share_AR = " %20.6f f60
* f61 = all_AZ; expected 116470875.97
quietly summarize value if role == "ALL_AZ"
scalar f61 = r(sum)
display "all_AZ = " %20.6f f61
* f62 = months_AZ; expected 12.0
quietly summarize value if role == "ALL_AZ"
scalar f62 = r(N)
display "months_AZ = " %20.6f f62
* f63 = COW_AZ; expected 9218820.16
quietly summarize value if role == "COW_AZ"
scalar f63 = r(sum)
display "COW_AZ = " %20.6f f63
* f64 = COW_share_AZ; expected 7.915129068295614
scalar f64 = f63/f61*100
display "COW_share_AZ = " %20.6f f64
* f65 = NG_AZ; expected 52670485.09
quietly summarize value if role == "NG_AZ"
scalar f65 = r(sum)
display "NG_AZ = " %20.6f f65
* f66 = NG_share_AZ; expected 45.222021944410045
scalar f66 = f65/f61*100
display "NG_share_AZ = " %20.6f f66
* f67 = NUC_AZ; expected 31321808.0
quietly summarize value if role == "NUC_AZ"
scalar f67 = r(sum)
display "NUC_AZ = " %20.6f f67
* f68 = NUC_share_AZ; expected 26.892394977837824
scalar f68 = f67/f61*100
display "NUC_share_AZ = " %20.6f f68
* f69 = HYC_AZ; expected 4782575.0
quietly summarize value if role == "HYC_AZ"
scalar f69 = r(sum)
display "HYC_AZ = " %20.6f f69
* f70 = HYC_share_AZ; expected 4.106241118364966
scalar f70 = f69/f61*100
display "HYC_share_AZ = " %20.6f f70
* f71 = WND_AZ; expected 3149873.7199999997
quietly summarize value if role == "WND_AZ"
scalar f71 = r(sum)
display "WND_AZ = " %20.6f f71
* f72 = WND_share_AZ; expected 2.704430351164637
scalar f72 = f71/f61*100
display "WND_share_AZ = " %20.6f f72
* f73 = SUN_AZ; expected 15504450.09
quietly summarize value if role == "SUN_AZ"
scalar f73 = r(sum)
display "SUN_AZ = " %20.6f f73
* f74 = SUN_share_AZ; expected 13.31186870612492
scalar f74 = f73/f61*100
display "SUN_share_AZ = " %20.6f f74
* f75 = PET_AZ; expected 40820.13
quietly summarize value if role == "PET_AZ"
scalar f75 = r(sum)
display "PET_AZ = " %20.6f f75
* f76 = PET_share_AZ; expected 0.035047499780558225
scalar f76 = f75/f61*100
display "PET_share_AZ = " %20.6f f76
* f77 = BIO_AZ; expected 223458.75
quietly summarize value if role == "BIO_AZ"
scalar f77 = r(sum)
display "BIO_AZ = " %20.6f f77
* f78 = BIO_share_AZ; expected 0.19185804875165308
scalar f78 = f77/f61*100
display "BIO_share_AZ = " %20.6f f78
* f79 = OTH_AZ; expected -512808.0
quietly summarize value if role == "OTH_AZ"
scalar f79 = r(sum)
display "OTH_AZ = " %20.6f f79
* f80 = OTH_share_AZ; expected -0.4402886092589246
scalar f80 = f79/f61*100
display "OTH_share_AZ = " %20.6f f80
* f81 = HPS_AZ; expected 71393.0
quietly summarize value if role == "HPS_AZ"
scalar f81 = r(sum)
display "HPS_AZ = " %20.6f f81
* f82 = HPS_share_AZ; expected 0.06129686877120171
scalar f82 = f81/f61*100
display "HPS_share_AZ = " %20.6f f82
* f83 = all_CA; expected 205105814.24
quietly summarize value if role == "ALL_CA"
scalar f83 = r(sum)
display "all_CA = " %20.6f f83
* f84 = months_CA; expected 12.0
quietly summarize value if role == "ALL_CA"
scalar f84 = r(N)
display "months_CA = " %20.6f f84
* f85 = COW_CA; expected 234247.08000000002
quietly summarize value if role == "COW_CA"
scalar f85 = r(sum)
display "COW_CA = " %20.6f f85
* f86 = COW_share_CA; expected 0.11420791793152242
scalar f86 = f85/f83*100
display "COW_share_CA = " %20.6f f86
* f87 = NG_CA; expected 74287239.46
quietly summarize value if role == "NG_CA"
scalar f87 = r(sum)
display "NG_CA = " %20.6f f87
* f88 = NG_share_CA; expected 36.21898274081808
scalar f88 = f87/f83*100
display "NG_share_CA = " %20.6f f88
* f89 = NUC_CA; expected 17558394.0
quietly summarize value if role == "NUC_CA"
scalar f89 = r(sum)
display "NUC_CA = " %20.6f f89
* f90 = NUC_share_CA; expected 8.560651517881613
scalar f90 = f89/f83*100
display "NUC_share_CA = " %20.6f f90
* f91 = HYC_CA; expected 28146479.74
quietly summarize value if role == "HYC_CA"
scalar f91 = r(sum)
display "HYC_CA = " %20.6f f91
* f92 = HYC_share_CA; expected 13.722906805101594
scalar f92 = f91/f83*100
display "HYC_share_CA = " %20.6f f92
* f93 = WND_CA; expected 15094716.290000001
quietly summarize value if role == "WND_CA"
scalar f93 = r(sum)
display "WND_CA = " %20.6f f93
* f94 = WND_share_CA; expected 7.359477519412129
scalar f94 = f93/f83*100
display "WND_share_CA = " %20.6f f94
* f95 = SUN_CA; expected 54887978.4
quietly summarize value if role == "SUN_CA"
scalar f95 = r(sum)
display "SUN_CA = " %20.6f f95
* f96 = SUN_share_CA; expected 26.76081056179814
scalar f96 = f95/f83*100
display "SUN_share_CA = " %20.6f f96
* f97 = PET_CA; expected 54307.22
quietly summarize value if role == "PET_CA"
scalar f97 = r(sum)
display "PET_CA = " %20.6f f97
* f98 = PET_share_CA; expected 0.026477659934327172
scalar f98 = f97/f83*100
display "PET_share_CA = " %20.6f f98
* f99 = BIO_CA; expected 4305539.6
quietly summarize value if role == "BIO_CA"
scalar f99 = r(sum)
display "BIO_CA = " %20.6f f99
* f100 = BIO_share_CA; expected 2.0991796921768233
scalar f100 = f99/f83*100
display "BIO_share_CA = " %20.6f f100
* f101 = GEO_CA; expected 10898667.0
quietly summarize value if role == "GEO_CA"
scalar f101 = r(sum)
display "GEO_CA = " %20.6f f101
* f102 = GEO_share_CA; expected 5.313680180342019
scalar f102 = f101/f83*100
display "GEO_share_CA = " %20.6f f102
* f103 = OOG_CA; expected 1113793.53
quietly summarize value if role == "OOG_CA"
scalar f103 = r(sum)
display "OOG_CA = " %20.6f f103
* f104 = OOG_share_CA; expected 0.5430336210248625
scalar f104 = f103/f83*100
display "OOG_share_CA = " %20.6f f104
* f105 = OTH_CA; expected -1694573.01
quietly summarize value if role == "OTH_CA"
scalar f105 = r(sum)
display "OTH_CA = " %20.6f f105
* f106 = OTH_share_CA; expected -0.8261945261176912
scalar f106 = f105/f83*100
display "OTH_share_CA = " %20.6f f106
* f107 = HPS_CA; expected 219025.0
quietly summarize value if role == "HPS_CA"
scalar f107 = r(sum)
display "HPS_CA = " %20.6f f107
* f108 = HPS_share_CA; expected 0.10678634382529632
scalar f108 = f107/f83*100
display "HPS_share_CA = " %20.6f f108
* f109 = all_CO; expected 56644901.15
quietly summarize value if role == "ALL_CO"
scalar f109 = r(sum)
display "all_CO = " %20.6f f109
* f110 = months_CO; expected 12.0
quietly summarize value if role == "ALL_CO"
scalar f110 = r(N)
display "months_CO = " %20.6f f110
* f111 = COW_CO; expected 14018343.97
quietly summarize value if role == "COW_CO"
scalar f111 = r(sum)
display "COW_CO = " %20.6f f111
* f112 = COW_share_CO; expected 24.747759613664716
scalar f112 = f111/f109*100
display "COW_share_CO = " %20.6f f112
* f113 = NG_CO; expected 18137755.330000002
quietly summarize value if role == "NG_CO"
scalar f113 = r(sum)
display "NG_CO = " %20.6f f113
* f114 = NG_share_CO; expected 32.02010236008683
scalar f114 = f113/f109*100
display "NG_share_CO = " %20.6f f114
* f115 = HYC_CO; expected 1725375.28
quietly summarize value if role == "HYC_CO"
scalar f115 = r(sum)
display "HYC_CO = " %20.6f f115
* f116 = HYC_share_CO; expected 3.0459498471558373
scalar f116 = f115/f109*100
display "HYC_share_CO = " %20.6f f116
* f117 = WND_CO; expected 17017088.0
quietly summarize value if role == "WND_CO"
scalar f117 = r(sum)
display "WND_CO = " %20.6f f117
* f118 = WND_share_CO; expected 30.04169422934901
scalar f118 = f117/f109*100
display "WND_share_CO = " %20.6f f118
* f119 = SUN_CO; expected 5611794.88
quietly summarize value if role == "SUN_CO"
scalar f119 = r(sum)
display "SUN_CO = " %20.6f f119
* f120 = SUN_share_CO; expected 9.90697267727512
scalar f120 = f119/f109*100
display "SUN_share_CO = " %20.6f f120
* f121 = PET_CO; expected 13069.0
quietly summarize value if role == "PET_CO"
scalar f121 = r(sum)
display "PET_CO = " %20.6f f121
* f122 = PET_share_CO; expected 0.023071802994928524
scalar f122 = f121/f109*100
display "PET_share_CO = " %20.6f f122
* f123 = BIO_CO; expected 73971.0
quietly summarize value if role == "BIO_CO"
scalar f123 = r(sum)
display "BIO_CO = " %20.6f f123
* f124 = BIO_share_CO; expected 0.13058721702791778
scalar f124 = f123/f109*100
display "BIO_share_CO = " %20.6f f124
* f125 = OTH_CO; expected -9832.0
quietly summarize value if role == "OTH_CO"
scalar f125 = r(sum)
display "OTH_CO = " %20.6f f125
* f126 = OTH_share_CO; expected -0.01735725511103659
scalar f126 = f125/f109*100
display "OTH_share_CO = " %20.6f f126
* f127 = HPS_CO; expected 56784.0
quietly summarize value if role == "HPS_CO"
scalar f127 = r(sum)
display "HPS_CO = " %20.6f f127
* f128 = HPS_share_CO; expected 0.10024556287887527
scalar f128 = f127/f109*100
display "HPS_share_CO = " %20.6f f128
* f129 = all_CT; expected 43773266.27
quietly summarize value if role == "ALL_CT"
scalar f129 = r(sum)
display "all_CT = " %20.6f f129
* f130 = months_CT; expected 12.0
quietly summarize value if role == "ALL_CT"
scalar f130 = r(N)
display "months_CT = " %20.6f f130
* f131 = COW_CT; expected 0.0
quietly summarize value if role == "COW_CT"
scalar f131 = r(sum)
display "COW_CT = " %20.6f f131
* f132 = COW_share_CT; expected 0.0
scalar f132 = f131/f129*100
display "COW_share_CT = " %20.6f f132
* f133 = NG_CT; expected 24712279.58
quietly summarize value if role == "NG_CT"
scalar f133 = r(sum)
display "NG_CT = " %20.6f f133
* f134 = NG_share_CT; expected 56.455187574011475
scalar f134 = f133/f129*100
display "NG_share_CT = " %20.6f f134
* f135 = NUC_CT; expected 16708717.0
quietly summarize value if role == "NUC_CT"
scalar f135 = r(sum)
display "NUC_CT = " %20.6f f135
* f136 = NUC_share_CT; expected 38.17105375901847
scalar f136 = f135/f129*100
display "NUC_share_CT = " %20.6f f136
* f137 = HYC_CT; expected 292042.66
quietly summarize value if role == "HYC_CT"
scalar f137 = r(sum)
display "HYC_CT = " %20.6f f137
* f138 = HYC_share_CT; expected 0.6671712780093619
scalar f138 = f137/f129*100
display "HYC_share_CT = " %20.6f f138
* f139 = WND_CT; expected 12250.0
quietly summarize value if role == "WND_CT"
scalar f139 = r(sum)
display "WND_CT = " %20.6f f139
* f140 = WND_share_CT; expected 0.02798511750171939
scalar f140 = f139/f129*100
display "WND_share_CT = " %20.6f f140
* f141 = SUN_CT; expected 669732.46
quietly summarize value if role == "SUN_CT"
scalar f141 = r(sum)
display "SUN_CT = " %20.6f f141
* f142 = SUN_share_CT; expected 1.5300033949237206
scalar f142 = f141/f129*100
display "SUN_share_CT = " %20.6f f142
* f143 = PET_CT; expected 334111.77
quietly summarize value if role == "PET_CT"
scalar f143 = r(sum)
display "PET_CT = " %20.6f f143
* f144 = PET_share_CT; expected 0.7632781340536688
scalar f144 = f143/f129*100
display "PET_share_CT = " %20.6f f144
* f145 = BIO_CT; expected 606558.71
quietly summarize value if role == "BIO_CT"
scalar f145 = r(sum)
display "BIO_CT = " %20.6f f145
* f146 = BIO_share_CT; expected 1.38568300171766
scalar f146 = f145/f129*100
display "BIO_share_CT = " %20.6f f146
* f147 = OTH_CT; expected 436891.93
quietly summarize value if role == "OTH_CT"
scalar f147 = r(sum)
display "OTH_CT = " %20.6f f147
* f148 = OTH_share_CT; expected 0.9980793466614661
scalar f148 = f147/f129*100
display "OTH_share_CT = " %20.6f f148
* f149 = HPS_CT; expected -2448.0
quietly summarize value if role == "HPS_CT"
scalar f149 = r(sum)
display "HPS_CT = " %20.6f f149
* f150 = HPS_share_CT; expected -0.005592454501568086
scalar f150 = f149/f129*100
display "HPS_share_CT = " %20.6f f150
* f151 = all_DC; expected 198158.72
quietly summarize value if role == "ALL_DC"
scalar f151 = r(sum)
display "all_DC = " %20.6f f151
* f152 = months_DC; expected 12.0
quietly summarize value if role == "ALL_DC"
scalar f152 = r(N)
display "months_DC = " %20.6f f152
* f153 = NG_DC; expected 111867.75
quietly summarize value if role == "NG_DC"
scalar f153 = r(sum)
display "NG_DC = " %20.6f f153
* f154 = NG_share_DC; expected 56.45360951059837
scalar f154 = f153/f151*100
display "NG_share_DC = " %20.6f f154
* f155 = SUN_DC; expected 36371.0
quietly summarize value if role == "SUN_DC"
scalar f155 = r(sum)
display "SUN_DC = " %20.6f f155
* f156 = SUN_share_DC; expected 18.354478672450046
scalar f156 = f155/f151*100
display "SUN_share_DC = " %20.6f f156
* f157 = PET_DC; expected 772.23
quietly summarize value if role == "PET_DC"
scalar f157 = r(sum)
display "PET_DC = " %20.6f f157
* f158 = PET_share_DC; expected 0.389702759484922
scalar f158 = f157/f151*100
display "PET_share_DC = " %20.6f f158
* f159 = BIO_DC; expected 49147.76
quietly summarize value if role == "BIO_DC"
scalar f159 = r(sum)
display "BIO_DC = " %20.6f f159
* f160 = BIO_share_DC; expected 24.802219150386115
scalar f160 = f159/f151*100
display "BIO_share_DC = " %20.6f f160
* f161 = all_DE; expected 5461634.0200000005
quietly summarize value if role == "ALL_DE"
scalar f161 = r(sum)
display "all_DE = " %20.6f f161
* f162 = months_DE; expected 12.0
quietly summarize value if role == "ALL_DE"
scalar f162 = r(N)
display "months_DE = " %20.6f f162
* f163 = COW_DE; expected 252716.30000000002
quietly summarize value if role == "COW_DE"
scalar f163 = r(sum)
display "COW_DE = " %20.6f f163
* f164 = COW_share_DE; expected 4.627118900215141
scalar f164 = f163/f161*100
display "COW_share_DE = " %20.6f f164
* f165 = NG_DE; expected 4699833.89
quietly summarize value if role == "NG_DE"
scalar f165 = r(sum)
display "NG_DE = " %20.6f f165
* f166 = NG_share_DE; expected 86.05179096200223
scalar f166 = f165/f161*100
display "NG_share_DE = " %20.6f f166
* f167 = WND_DE; expected 4952.0
quietly summarize value if role == "WND_DE"
scalar f167 = r(sum)
display "WND_DE = " %20.6f f167
* f168 = WND_share_DE; expected 0.09066883613706507
scalar f168 = f167/f161*100
display "WND_share_DE = " %20.6f f168
* f169 = SUN_DE; expected 168559.02
quietly summarize value if role == "SUN_DE"
scalar f169 = r(sum)
display "SUN_DE = " %20.6f f169
* f170 = SUN_share_DE; expected 3.0862379167617675
scalar f170 = f169/f161*100
display "SUN_share_DE = " %20.6f f170
* f171 = PET_DE; expected 71442.51000000001
quietly summarize value if role == "PET_DE"
scalar f171 = r(sum)
display "PET_DE = " %20.6f f171
* f172 = PET_share_DE; expected 1.3080794088066707
scalar f172 = f171/f161*100
display "PET_share_DE = " %20.6f f172
* f173 = BIO_DE; expected 57299.0
quietly summarize value if role == "BIO_DE"
scalar f173 = r(sum)
display "BIO_DE = " %20.6f f173
* f174 = BIO_share_DE; expected 1.0491182636950103
scalar f174 = f173/f161*100
display "BIO_share_DE = " %20.6f f174
* f175 = OOG_DE; expected 206831.35
quietly summarize value if role == "OOG_DE"
scalar f175 = r(sum)
display "OOG_DE = " %20.6f f175
* f176 = OOG_share_DE; expected 3.7869866278590374
scalar f176 = f175/f161*100
display "OOG_share_DE = " %20.6f f176
* f177 = all_FL; expected 268262996.45
quietly summarize value if role == "ALL_FL"
scalar f177 = r(sum)
display "all_FL = " %20.6f f177
* f178 = months_FL; expected 12.0
quietly summarize value if role == "ALL_FL"
scalar f178 = r(N)
display "months_FL = " %20.6f f178
* f179 = COW_FL; expected 10184627.43
quietly summarize value if role == "COW_FL"
scalar f179 = r(sum)
display "COW_FL = " %20.6f f179
* f180 = COW_share_FL; expected 3.796508487855594
scalar f180 = f179/f177*100
display "COW_share_FL = " %20.6f f180
* f181 = NG_FL; expected 195704978.39
quietly summarize value if role == "NG_FL"
scalar f181 = r(sum)
display "NG_FL = " %20.6f f181
* f182 = NG_share_FL; expected 72.95265503622164
scalar f182 = f181/f177*100
display "NG_share_FL = " %20.6f f182
* f183 = NUC_FL; expected 30587612.0
quietly summarize value if role == "NUC_FL"
scalar f183 = r(sum)
display "NUC_FL = " %20.6f f183
* f184 = NUC_share_FL; expected 11.402098837623715
scalar f184 = f183/f177*100
display "NUC_share_FL = " %20.6f f184
* f185 = HYC_FL; expected 228459.0
quietly summarize value if role == "HYC_FL"
scalar f185 = r(sum)
display "HYC_FL = " %20.6f f185
* f186 = HYC_share_FL; expected 0.08516232317660746
scalar f186 = f185/f177*100
display "HYC_share_FL = " %20.6f f186
* f187 = SUN_FL; expected 24915796.98
quietly summarize value if role == "SUN_FL"
scalar f187 = r(sum)
display "SUN_FL = " %20.6f f187
* f188 = SUN_share_FL; expected 9.287824750233085
scalar f188 = f187/f177*100
display "SUN_share_FL = " %20.6f f188
* f189 = PET_FL; expected 1223899.13
quietly summarize value if role == "PET_FL"
scalar f189 = r(sum)
display "PET_FL = " %20.6f f189
* f190 = PET_share_FL; expected 0.456231066601135
scalar f190 = f189/f177*100
display "PET_share_FL = " %20.6f f190
* f191 = BIO_FL; expected 3262681.38
quietly summarize value if role == "BIO_FL"
scalar f191 = r(sum)
display "BIO_FL = " %20.6f f191
* f192 = BIO_share_FL; expected 1.2162249073394333
scalar f192 = f191/f177*100
display "BIO_share_FL = " %20.6f f192
* f193 = OOG_FL; expected 22.89
quietly summarize value if role == "OOG_FL"
scalar f193 = r(sum)
display "OOG_FL = " %20.6f f193
* f194 = OOG_share_FL; expected 8.532671409366866e-06
scalar f194 = f193/f177*100
display "OOG_share_FL = " %20.6f f194
* f195 = OTH_FL; expected 2154919.27
quietly summarize value if role == "OTH_FL"
scalar f195 = r(sum)
display "OTH_FL = " %20.6f f195
* f196 = OTH_share_FL; expected 0.8032860657327531
scalar f196 = f195/f177*100
display "OTH_share_FL = " %20.6f f196
* f197 = all_GA; expected 145688390.72
quietly summarize value if role == "ALL_GA"
scalar f197 = r(sum)
display "all_GA = " %20.6f f197
* f198 = months_GA; expected 12.0
quietly summarize value if role == "ALL_GA"
scalar f198 = r(N)
display "months_GA = " %20.6f f198
* f199 = COW_GA; expected 19987317.69
quietly summarize value if role == "COW_GA"
scalar f199 = r(sum)
display "COW_GA = " %20.6f f199
* f200 = COW_share_GA; expected 13.719224703644253
scalar f200 = f199/f197*100
display "COW_share_GA = " %20.6f f200
* f201 = NG_GA; expected 56264002.58
quietly summarize value if role == "NG_GA"
scalar f201 = r(sum)
display "NG_GA = " %20.6f f201
* f202 = NG_share_GA; expected 38.619413875011055
scalar f202 = f201/f197*100
display "NG_share_GA = " %20.6f f202
* f203 = NUC_GA; expected 51224793.0
quietly summarize value if role == "NUC_GA"
scalar f203 = r(sum)
display "NUC_GA = " %20.6f f203
* f204 = NUC_share_GA; expected 35.16051810775331
scalar f204 = f203/f197*100
display "NUC_share_GA = " %20.6f f204
* f205 = HYC_GA; expected 2740445.54
quietly summarize value if role == "HYC_GA"
scalar f205 = r(sum)
display "HYC_GA = " %20.6f f205
* f206 = HYC_share_GA; expected 1.8810321992415238
scalar f206 = f205/f197*100
display "HYC_share_GA = " %20.6f f206
* f207 = SUN_GA; expected 11186760.98
quietly summarize value if role == "SUN_GA"
scalar f207 = r(sum)
display "SUN_GA = " %20.6f f207
* f208 = SUN_share_GA; expected 7.678553469301443
scalar f208 = f207/f197*100
display "SUN_share_GA = " %20.6f f208
* f209 = PET_GA; expected 260938.56
quietly summarize value if role == "PET_GA"
scalar f209 = r(sum)
display "PET_GA = " %20.6f f209
* f210 = PET_share_GA; expected 0.17910731164674643
scalar f210 = f209/f197*100
display "PET_share_GA = " %20.6f f210
* f211 = BIO_GA; expected 4824500.33
quietly summarize value if role == "BIO_GA"
scalar f211 = r(sum)
display "BIO_GA = " %20.6f f211
* f212 = BIO_share_GA; expected 3.3115200917225147
scalar f212 = f211/f197*100
display "BIO_share_GA = " %20.6f f212
* f213 = OTH_GA; expected 47204.12
quietly summarize value if role == "OTH_GA"
scalar f213 = r(sum)
display "OTH_GA = " %20.6f f213
* f214 = OTH_share_GA; expected 0.03240074227377669
scalar f214 = f213/f197*100
display "OTH_share_GA = " %20.6f f214
* f215 = HPS_GA; expected -847572.0
quietly summarize value if role == "HPS_GA"
scalar f215 = r(sum)
display "HPS_GA = " %20.6f f215
* f216 = HPS_share_GA; expected -0.5817704456829077
scalar f216 = f215/f197*100
display "HPS_share_GA = " %20.6f f216
* f217 = all_HI; expected 9323134.87
quietly summarize value if role == "ALL_HI"
scalar f217 = r(sum)
display "all_HI = " %20.6f f217
* f218 = months_HI; expected 12.0
quietly summarize value if role == "ALL_HI"
scalar f218 = r(N)
display "months_HI = " %20.6f f218
* f219 = HYC_HI; expected 70279.0
quietly summarize value if role == "HYC_HI"
scalar f219 = r(sum)
display "HYC_HI = " %20.6f f219
* f220 = HYC_share_HI; expected 0.7538129714946407
scalar f220 = f219/f217*100
display "HYC_share_HI = " %20.6f f220
* f221 = WND_HI; expected 579268.13
quietly summarize value if role == "WND_HI"
scalar f221 = r(sum)
display "WND_HI = " %20.6f f221
* f222 = WND_share_HI; expected 6.2132334035408
scalar f222 = f221/f217*100
display "WND_share_HI = " %20.6f f222
* f223 = SUN_HI; expected 952932.23
quietly summarize value if role == "SUN_HI"
scalar f223 = r(sum)
display "SUN_HI = " %20.6f f223
* f224 = SUN_share_HI; expected 10.221156759904302
scalar f224 = f223/f217*100
display "SUN_share_HI = " %20.6f f224
* f225 = PET_HI; expected 6978740.36
quietly summarize value if role == "PET_HI"
scalar f225 = r(sum)
display "PET_HI = " %20.6f f225
* f226 = PET_share_HI; expected 74.85401055878967
scalar f226 = f225/f217*100
display "PET_share_HI = " %20.6f f226
* f227 = BIO_HI; expected 213970.49
quietly summarize value if role == "BIO_HI"
scalar f227 = r(sum)
display "BIO_HI = " %20.6f f227
* f228 = BIO_share_HI; expected 2.2950487468385194
scalar f228 = f227/f217*100
display "BIO_share_HI = " %20.6f f228
* f229 = GEO_HI; expected 207927.0
quietly summarize value if role == "GEO_HI"
scalar f229 = r(sum)
display "GEO_HI = " %20.6f f229
* f230 = GEO_share_HI; expected 2.230226237196974
scalar f230 = f229/f217*100
display "GEO_share_HI = " %20.6f f230
* f231 = OOG_HI; expected 0.0
quietly summarize value if role == "OOG_HI"
scalar f231 = r(sum)
display "OOG_HI = " %20.6f f231
* f232 = OOG_share_HI; expected 0.0
scalar f232 = f231/f217*100
display "OOG_share_HI = " %20.6f f232
* f233 = OTH_HI; expected 320017.74
quietly summarize value if role == "OTH_HI"
scalar f233 = r(sum)
display "OTH_HI = " %20.6f f233
* f234 = OTH_share_HI; expected 3.4325121803155896
scalar f234 = f233/f217*100
display "OTH_share_HI = " %20.6f f234
* f235 = all_IA; expected 74504731.93
quietly summarize value if role == "ALL_IA"
scalar f235 = r(sum)
display "all_IA = " %20.6f f235
* f236 = months_IA; expected 12.0
quietly summarize value if role == "ALL_IA"
scalar f236 = r(N)
display "months_IA = " %20.6f f236
* f237 = COW_IA; expected 19101694.02
quietly summarize value if role == "COW_IA"
scalar f237 = r(sum)
display "COW_IA = " %20.6f f237
* f238 = COW_share_IA; expected 25.63822931132315
scalar f238 = f237/f235*100
display "COW_share_IA = " %20.6f f238
* f239 = NG_IA; expected 9123951.69
quietly summarize value if role == "NG_IA"
scalar f239 = r(sum)
display "NG_IA = " %20.6f f239
* f240 = NG_share_IA; expected 12.246137196456589
scalar f240 = f239/f235*100
display "NG_share_IA = " %20.6f f240
* f241 = HYC_IA; expected 1149742.0
quietly summarize value if role == "HYC_IA"
scalar f241 = r(sum)
display "HYC_IA = " %20.6f f241
* f242 = HYC_share_IA; expected 1.5431798359870965
scalar f242 = f241/f235*100
display "HYC_share_IA = " %20.6f f242
* f243 = WND_IA; expected 43572980.0
quietly summarize value if role == "WND_IA"
scalar f243 = r(sum)
display "WND_IA = " %20.6f f243
* f244 = WND_share_IA; expected 58.48350684750929
scalar f244 = f243/f235*100
display "WND_share_IA = " %20.6f f244
* f245 = SUN_IA; expected 1285669.11
quietly summarize value if role == "SUN_IA"
scalar f245 = r(sum)
display "SUN_IA = " %20.6f f245
* f246 = SUN_share_IA; expected 1.7256207447440177
scalar f246 = f245/f235*100
display "SUN_share_IA = " %20.6f f246
* f247 = PET_IA; expected 69068.0
quietly summarize value if role == "PET_IA"
scalar f247 = r(sum)
display "PET_IA = " %20.6f f247
* f248 = PET_share_IA; expected 0.09270283673376876
scalar f248 = f247/f235*100
display "PET_share_IA = " %20.6f f248
* f249 = BIO_IA; expected 202219.13999999998
quietly summarize value if role == "BIO_IA"
scalar f249 = r(sum)
display "BIO_IA = " %20.6f f249
* f250 = BIO_share_IA; expected 0.2714178479160122
scalar f250 = f249/f235*100
display "BIO_share_IA = " %20.6f f250
* f251 = OTH_IA; expected -592.0
quietly summarize value if role == "OTH_IA"
scalar f251 = r(sum)
display "OTH_IA = " %20.6f f251
* f252 = OTH_share_IA; expected -0.0007945804040422644
scalar f252 = f251/f235*100
display "OTH_share_IA = " %20.6f f252
* f253 = all_ID; expected 20285349.3
quietly summarize value if role == "ALL_ID"
scalar f253 = r(sum)
display "all_ID = " %20.6f f253
* f254 = months_ID; expected 12.0
quietly summarize value if role == "ALL_ID"
scalar f254 = r(N)
display "months_ID = " %20.6f f254
* f255 = COW_ID; expected 0.0
quietly summarize value if role == "COW_ID"
scalar f255 = r(sum)
display "COW_ID = " %20.6f f255
* f256 = COW_share_ID; expected 0.0
scalar f256 = f255/f253*100
display "COW_share_ID = " %20.6f f256
* f257 = NG_ID; expected 6364797.55
quietly summarize value if role == "NG_ID"
scalar f257 = r(sum)
display "NG_ID = " %20.6f f257
* f258 = NG_share_ID; expected 31.376327101254304
scalar f258 = f257/f253*100
display "NG_share_ID = " %20.6f f258
* f259 = HYC_ID; expected 8850664.959999999
quietly summarize value if role == "HYC_ID"
scalar f259 = r(sum)
display "HYC_ID = " %20.6f f259
* f260 = HYC_share_ID; expected 43.63082355204995
scalar f260 = f259/f253*100
display "HYC_share_ID = " %20.6f f260
* f261 = WND_ID; expected 2825418.0
quietly summarize value if role == "WND_ID"
scalar f261 = r(sum)
display "WND_ID = " %20.6f f261
* f262 = WND_share_ID; expected 13.92836750412772
scalar f262 = f261/f253*100
display "WND_share_ID = " %20.6f f262
* f263 = SUN_ID; expected 1627956.0
quietly summarize value if role == "SUN_ID"
scalar f263 = r(sum)
display "SUN_ID = " %20.6f f263
* f264 = SUN_share_ID; expected 8.025279604132821
scalar f264 = f263/f253*100
display "SUN_share_ID = " %20.6f f264
* f265 = PET_ID; expected 170.64
quietly summarize value if role == "PET_ID"
scalar f265 = r(sum)
display "PET_ID = " %20.6f f265
* f266 = PET_share_ID; expected 0.0008411982336434305
scalar f266 = f265/f253*100
display "PET_share_ID = " %20.6f f266
* f267 = BIO_ID; expected 502320.16
quietly summarize value if role == "BIO_ID"
scalar f267 = r(sum)
display "BIO_ID = " %20.6f f267
* f268 = BIO_share_ID; expected 2.4762706945351933
scalar f268 = f267/f253*100
display "BIO_share_ID = " %20.6f f268
* f269 = GEO_ID; expected 88141.0
quietly summarize value if role == "GEO_ID"
scalar f269 = r(sum)
display "GEO_ID = " %20.6f f269
* f270 = GEO_share_ID; expected 0.4345057050607455
scalar f270 = f269/f253*100
display "GEO_share_ID = " %20.6f f270
* f271 = OTH_ID; expected 25881.0
quietly summarize value if role == "OTH_ID"
scalar f271 = r(sum)
display "OTH_ID = " %20.6f f271
* f272 = OTH_share_ID; expected 0.1275846899022833
scalar f272 = f271/f253*100
display "OTH_share_ID = " %20.6f f272
* f273 = all_IL; expected 191820799.09
quietly summarize value if role == "ALL_IL"
scalar f273 = r(sum)
display "all_IL = " %20.6f f273
* f274 = months_IL; expected 12.0
quietly summarize value if role == "ALL_IL"
scalar f274 = r(N)
display "months_IL = " %20.6f f274
* f275 = COW_IL; expected 30891205.36
quietly summarize value if role == "COW_IL"
scalar f275 = r(sum)
display "COW_IL = " %20.6f f275
* f276 = COW_share_IL; expected 16.10420012144054
scalar f276 = f275/f273*100
display "COW_share_IL = " %20.6f f276
* f277 = NG_IL; expected 30735466.240000002
quietly summarize value if role == "NG_IL"
scalar f277 = r(sum)
display "NG_IL = " %20.6f f277
* f278 = NG_share_IL; expected 16.023010218813287
scalar f278 = f277/f273*100
display "NG_share_IL = " %20.6f f278
* f279 = NUC_IL; expected 97670262.0
quietly summarize value if role == "NUC_IL"
scalar f279 = r(sum)
display "NUC_IL = " %20.6f f279
* f280 = NUC_share_IL; expected 50.91745132089367
scalar f280 = f279/f273*100
display "NUC_share_IL = " %20.6f f280
* f281 = HYC_IL; expected 99231.0
quietly summarize value if role == "HYC_IL"
scalar f281 = r(sum)
display "HYC_IL = " %20.6f f281
* f282 = HYC_share_IL; expected 0.05173109510061108
scalar f282 = f281/f273*100
display "HYC_share_IL = " %20.6f f282
* f283 = WND_IL; expected 25109430.0
quietly summarize value if role == "WND_IL"
scalar f283 = r(sum)
display "WND_IL = " %20.6f f283
* f284 = WND_share_IL; expected 13.090045562900068
scalar f284 = f283/f273*100
display "WND_share_IL = " %20.6f f284
* f285 = SUN_IL; expected 6679726.31
quietly summarize value if role == "SUN_IL"
scalar f285 = r(sum)
display "SUN_IL = " %20.6f f285
* f286 = SUN_share_IL; expected 3.482274258937871
scalar f286 = f285/f273*100
display "SUN_share_IL = " %20.6f f286
* f287 = PET_IL; expected 34232.85
quietly summarize value if role == "PET_IL"
scalar f287 = r(sum)
display "PET_IL = " %20.6f f287
* f288 = PET_share_IL; expected 0.01784626597449339
scalar f288 = f287/f273*100
display "PET_share_IL = " %20.6f f288
* f289 = BIO_IL; expected 206359.77
quietly summarize value if role == "BIO_IL"
scalar f289 = r(sum)
display "BIO_IL = " %20.6f f289
* f290 = BIO_share_IL; expected 0.10757945487609946
scalar f290 = f289/f273*100
display "BIO_share_IL = " %20.6f f290
* f291 = OOG_IL; expected 185264.0
quietly summarize value if role == "OOG_IL"
scalar f291 = r(sum)
display "OOG_IL = " %20.6f f291
* f292 = OOG_share_IL; expected 0.09658181014722829
scalar f292 = f291/f273*100
display "OOG_share_IL = " %20.6f f292
* f293 = OTH_IL; expected 209621.59
quietly summarize value if role == "OTH_IL"
scalar f293 = r(sum)
display "OTH_IL = " %20.6f f293
* f294 = OTH_share_IL; expected 0.10927990655572656
scalar f294 = f293/f273*100
display "OTH_share_IL = " %20.6f f294
* f295 = all_IN; expected 106896527.33
quietly summarize value if role == "ALL_IN"
scalar f295 = r(sum)
display "all_IN = " %20.6f f295
* f296 = months_IN; expected 12.0
quietly summarize value if role == "ALL_IN"
scalar f296 = r(N)
display "months_IN = " %20.6f f296
* f297 = COW_IN; expected 49223258.78
quietly summarize value if role == "COW_IN"
scalar f297 = r(sum)
display "COW_IN = " %20.6f f297
* f298 = COW_share_IN; expected 46.04757517336649
scalar f298 = f297/f295*100
display "COW_share_IN = " %20.6f f298
* f299 = NG_IN; expected 37895427.76
quietly summarize value if role == "NG_IN"
scalar f299 = r(sum)
display "NG_IN = " %20.6f f299
* f300 = NG_share_IN; expected 35.45056954283755
scalar f300 = f299/f295*100
display "NG_share_IN = " %20.6f f300
* f301 = HYC_IN; expected 304997.95
quietly summarize value if role == "HYC_IN"
scalar f301 = r(sum)
display "HYC_IN = " %20.6f f301
* f302 = HYC_share_IN; expected 0.28532072801433633
scalar f302 = f301/f295*100
display "HYC_share_IN = " %20.6f f302
* f303 = WND_IN; expected 10186258.0
quietly summarize value if role == "WND_IN"
scalar f303 = r(sum)
display "WND_IN = " %20.6f f303
* f304 = WND_share_IN; expected 9.529082239083435
scalar f304 = f303/f295*100
display "WND_share_IN = " %20.6f f304
* f305 = SUN_IN; expected 6637361.0
quietly summarize value if role == "SUN_IN"
scalar f305 = r(sum)
display "SUN_IN = " %20.6f f305
* f306 = SUN_share_IN; expected 6.209145578237373
scalar f306 = f305/f295*100
display "SUN_share_IN = " %20.6f f306
* f307 = PET_IN; expected 130045.61
quietly summarize value if role == "PET_IN"
scalar f307 = r(sum)
display "PET_IN = " %20.6f f307
* f308 = PET_share_IN; expected 0.12165559840736127
scalar f308 = f307/f295*100
display "PET_share_IN = " %20.6f f308
* f309 = BIO_IN; expected 172904.01
quietly summarize value if role == "BIO_IN"
scalar f309 = r(sum)
display "BIO_IN = " %20.6f f309
* f310 = BIO_share_IN; expected 0.16174894949227722
scalar f310 = f309/f295*100
display "BIO_share_IN = " %20.6f f310
* f311 = OOG_IN; expected 1955896.26
quietly summarize value if role == "OOG_IN"
scalar f311 = r(sum)
display "OOG_IN = " %20.6f f311
* f312 = OOG_share_IN; expected 1.8297098220618129
scalar f312 = f311/f295*100
display "OOG_share_IN = " %20.6f f312
* f313 = OTH_IN; expected 390378.0
quietly summarize value if role == "OTH_IN"
scalar f313 = r(sum)
display "OTH_IN = " %20.6f f313
* f314 = OTH_share_IN; expected 0.36519240591873026
scalar f314 = f313/f295*100
display "OTH_share_IN = " %20.6f f314
* f315 = all_KS; expected 61984540.02
quietly summarize value if role == "ALL_KS"
scalar f315 = r(sum)
display "all_KS = " %20.6f f315
* f316 = months_KS; expected 12.0
quietly summarize value if role == "ALL_KS"
scalar f316 = r(N)
display "months_KS = " %20.6f f316
* f317 = COW_KS; expected 19341909.74
quietly summarize value if role == "COW_KS"
scalar f317 = r(sum)
display "COW_KS = " %20.6f f317
* f318 = COW_share_KS; expected 31.204409573353477
scalar f318 = f317/f315*100
display "COW_share_KS = " %20.6f f318
* f319 = NG_KS; expected 3560246.66
quietly summarize value if role == "NG_KS"
scalar f319 = r(sum)
display "NG_KS = " %20.6f f319
* f320 = NG_share_KS; expected 5.743765556461735
scalar f320 = f319/f315*100
display "NG_share_KS = " %20.6f f320
* f321 = NUC_KS; expected 9269040.0
quietly summarize value if role == "NUC_KS"
scalar f321 = r(sum)
display "NUC_KS = " %20.6f f321
* f322 = NUC_share_KS; expected 14.953793312024644
scalar f322 = f321/f315*100
display "NUC_share_KS = " %20.6f f322
* f323 = HYC_KS; expected 23330.0
quietly summarize value if role == "HYC_KS"
scalar f323 = r(sum)
display "HYC_KS = " %20.6f f323
* f324 = HYC_share_KS; expected 0.03763841756746491
scalar f324 = f323/f315*100
display "HYC_share_KS = " %20.6f f324
* f325 = WND_KS; expected 29220852.0
quietly summarize value if role == "WND_KS"
scalar f325 = r(sum)
display "WND_KS = " %20.6f f325
* f326 = WND_share_KS; expected 47.1421615624986
scalar f326 = f325/f315*100
display "WND_share_KS = " %20.6f f326
* f327 = SUN_KS; expected 430296.81
quietly summarize value if role == "SUN_KS"
scalar f327 = r(sum)
display "SUN_KS = " %20.6f f327
* f328 = SUN_share_KS; expected 0.6942002148618993
scalar f328 = f327/f315*100
display "SUN_share_KS = " %20.6f f328
* f329 = PET_KS; expected 74864.84
quietly summarize value if role == "PET_KS"
scalar f329 = r(sum)
display "PET_KS = " %20.6f f329
* f330 = PET_share_KS; expected 0.12077985893876766
scalar f330 = f329/f315*100
display "PET_share_KS = " %20.6f f330
* f331 = BIO_KS; expected 59010.0
quietly summarize value if role == "BIO_KS"
scalar f331 = r(sum)
display "BIO_KS = " %20.6f f331
* f332 = BIO_share_KS; expected 0.095201158193575
scalar f332 = f331/f315*100
display "BIO_share_KS = " %20.6f f332
* f333 = OTH_KS; expected 4990.0
quietly summarize value if role == "OTH_KS"
scalar f333 = r(sum)
display "OTH_KS = " %20.6f f333
* f334 = OTH_share_KS; expected 0.00805039449899914
scalar f334 = f333/f315*100
display "OTH_share_KS = " %20.6f f334
* f335 = all_KY; expected 74373406.58
quietly summarize value if role == "ALL_KY"
scalar f335 = r(sum)
display "all_KY = " %20.6f f335
* f336 = months_KY; expected 12.0
quietly summarize value if role == "ALL_KY"
scalar f336 = r(N)
display "months_KY = " %20.6f f336
* f337 = COW_KY; expected 48660318.19
quietly summarize value if role == "COW_KY"
scalar f337 = r(sum)
display "COW_KY = " %20.6f f337
* f338 = COW_share_KY; expected 65.42703962021474
scalar f338 = f337/f335*100
display "COW_share_KY = " %20.6f f338
* f339 = NG_KY; expected 19101469.61
quietly summarize value if role == "NG_KY"
scalar f339 = r(sum)
display "NG_KY = " %20.6f f339
* f340 = NG_share_KY; expected 25.68319845542296
scalar f340 = f339/f335*100
display "NG_share_KY = " %20.6f f340
* f341 = HYC_KY; expected 4441156.83
quietly summarize value if role == "HYC_KY"
scalar f341 = r(sum)
display "HYC_KY = " %20.6f f341
* f342 = HYC_share_KY; expected 5.9714312335859665
scalar f342 = f341/f335*100
display "HYC_share_KY = " %20.6f f342
* f343 = SUN_KY; expected 1623973.16
quietly summarize value if role == "SUN_KY"
scalar f343 = r(sum)
display "SUN_KY = " %20.6f f343
* f344 = SUN_share_KY; expected 2.183540104826539
scalar f344 = f343/f335*100
display "SUN_share_KY = " %20.6f f344
* f345 = PET_KY; expected 76839.39
quietly summarize value if role == "PET_KY"
scalar f345 = r(sum)
display "PET_KY = " %20.6f f345
* f346 = PET_share_KY; expected 0.10331567899521646
scalar f346 = f345/f335*100
display "PET_share_KY = " %20.6f f346
* f347 = BIO_KY; expected 436156.86
quietly summarize value if role == "BIO_KY"
scalar f347 = r(sum)
display "BIO_KY = " %20.6f f347
* f348 = BIO_share_KY; expected 0.5864419556079449
scalar f348 = f347/f335*100
display "BIO_share_KY = " %20.6f f348
* f349 = OTH_KY; expected 33492.54
quietly summarize value if role == "OTH_KY"
scalar f349 = r(sum)
display "OTH_KY = " %20.6f f349
* f350 = OTH_share_KY; expected 0.04503295134662635
scalar f350 = f349/f335*100
display "OTH_share_KY = " %20.6f f350
* f351 = all_LA; expected 102391851.00999999
quietly summarize value if role == "ALL_LA"
scalar f351 = r(sum)
display "all_LA = " %20.6f f351
* f352 = months_LA; expected 12.0
quietly summarize value if role == "ALL_LA"
scalar f352 = r(N)
display "months_LA = " %20.6f f352
* f353 = COW_LA; expected 5531205.5
quietly summarize value if role == "COW_LA"
scalar f353 = r(sum)
display "COW_LA = " %20.6f f353
* f354 = COW_share_LA; expected 5.401997761970141
scalar f354 = f353/f351*100
display "COW_share_LA = " %20.6f f354
* f355 = NG_LA; expected 73947001.26
quietly summarize value if role == "NG_LA"
scalar f355 = r(sum)
display "NG_LA = " %20.6f f355
* f356 = NG_share_LA; expected 72.21961565357194
scalar f356 = f355/f351*100
display "NG_share_LA = " %20.6f f356
* f357 = NUC_LA; expected 15254572.0
quietly summarize value if role == "NUC_LA"
scalar f357 = r(sum)
display "NUC_LA = " %20.6f f357
* f358 = NUC_share_LA; expected 14.89822856948858
scalar f358 = f357/f351*100
display "NUC_share_LA = " %20.6f f358
* f359 = HYC_LA; expected 989487.0
quietly summarize value if role == "HYC_LA"
scalar f359 = r(sum)
display "HYC_LA = " %20.6f f359
* f360 = HYC_share_LA; expected 0.9663728023662379
scalar f360 = f359/f351*100
display "HYC_share_LA = " %20.6f f360
* f361 = SUN_LA; expected 2392192.92
quietly summarize value if role == "SUN_LA"
scalar f361 = r(sum)
display "SUN_LA = " %20.6f f361
* f362 = SUN_share_LA; expected 2.3363118220866705
scalar f362 = f361/f351*100
display "SUN_share_LA = " %20.6f f362
* f363 = PET_LA; expected 450892.82
quietly summarize value if role == "PET_LA"
scalar f363 = r(sum)
display "PET_LA = " %20.6f f363
* f364 = PET_share_LA; expected 0.44036006337649275
scalar f364 = f363/f351*100
display "PET_share_LA = " %20.6f f364
* f365 = BIO_LA; expected 1868139.78
quietly summarize value if role == "BIO_LA"
scalar f365 = r(sum)
display "BIO_LA = " %20.6f f365
* f366 = BIO_share_LA; expected 1.824500447616237
scalar f366 = f365/f351*100
display "BIO_share_LA = " %20.6f f366
* f367 = OOG_LA; expected 1362180.54
quietly summarize value if role == "OOG_LA"
scalar f367 = r(sum)
display "OOG_LA = " %20.6f f367
* f368 = OOG_share_LA; expected 1.3303603036407303
scalar f368 = f367/f351*100
display "OOG_share_LA = " %20.6f f368
* f369 = OTH_LA; expected 595609.52
quietly summarize value if role == "OTH_LA"
scalar f369 = r(sum)
display "OTH_LA = " %20.6f f369
* f370 = OTH_share_LA; expected 0.5816962132482891
scalar f370 = f369/f351*100
display "OTH_share_LA = " %20.6f f370
* f371 = all_MA; expected 22455567.38
quietly summarize value if role == "ALL_MA"
scalar f371 = r(sum)
display "all_MA = " %20.6f f371
* f372 = months_MA; expected 12.0
quietly summarize value if role == "ALL_MA"
scalar f372 = r(N)
display "months_MA = " %20.6f f372
* f373 = COW_MA; expected 0.0
quietly summarize value if role == "COW_MA"
scalar f373 = r(sum)
display "COW_MA = " %20.6f f373
* f374 = COW_share_MA; expected 0.0
scalar f374 = f373/f371*100
display "COW_share_MA = " %20.6f f374
* f375 = NG_MA; expected 17695959.17
quietly summarize value if role == "NG_MA"
scalar f375 = r(sum)
display "NG_MA = " %20.6f f375
* f376 = NG_share_MA; expected 78.80432887997686
scalar f376 = f375/f371*100
display "NG_share_MA = " %20.6f f376
* f377 = HYC_MA; expected 764848.87
quietly summarize value if role == "HYC_MA"
scalar f377 = r(sum)
display "HYC_MA = " %20.6f f377
* f378 = HYC_share_MA; expected 3.406054530072622
scalar f378 = f377/f371*100
display "HYC_share_MA = " %20.6f f378
* f379 = WND_MA; expected 194008.79
quietly summarize value if role == "WND_MA"
scalar f379 = r(sum)
display "WND_MA = " %20.6f f379
* f380 = WND_share_MA; expected 0.8639674371924064
scalar f380 = f379/f371*100
display "WND_share_MA = " %20.6f f380
* f381 = SUN_MA; expected 2115451.15
quietly summarize value if role == "SUN_MA"
scalar f381 = r(sum)
display "SUN_MA = " %20.6f f381
* f382 = SUN_share_MA; expected 9.4206087702069
scalar f382 = f381/f371*100
display "SUN_share_MA = " %20.6f f382
* f383 = PET_MA; expected 430143.0
quietly summarize value if role == "PET_MA"
scalar f383 = r(sum)
display "PET_MA = " %20.6f f383
* f384 = PET_share_MA; expected 1.9155294218177088
scalar f384 = f383/f371*100
display "PET_share_MA = " %20.6f f384
* f385 = BIO_MA; expected 868346.03
quietly summarize value if role == "BIO_MA"
scalar f385 = r(sum)
display "BIO_MA = " %20.6f f385
* f386 = BIO_share_MA; expected 3.866952080549033
scalar f386 = f385/f371*100
display "BIO_share_MA = " %20.6f f386
* f387 = OTH_MA; expected 825816.43
quietly summarize value if role == "OTH_MA"
scalar f387 = r(sum)
display "OTH_MA = " %20.6f f387
* f388 = OTH_share_MA; expected 3.6775576231287377
scalar f388 = f387/f371*100
display "OTH_share_MA = " %20.6f f388
* f389 = HPS_MA; expected -439006.0
quietly summarize value if role == "HPS_MA"
scalar f389 = r(sum)
display "HPS_MA = " %20.6f f389
* f390 = HPS_share_MA; expected -1.9549984757499368
scalar f390 = f389/f371*100
display "HPS_share_MA = " %20.6f f390
* f391 = all_MD; expected 37605845.97
quietly summarize value if role == "ALL_MD"
scalar f391 = r(sum)
display "all_MD = " %20.6f f391
* f392 = months_MD; expected 12.0
quietly summarize value if role == "ALL_MD"
scalar f392 = r(N)
display "months_MD = " %20.6f f392
* f393 = COW_MD; expected 2293558.04
quietly summarize value if role == "COW_MD"
scalar f393 = r(sum)
display "COW_MD = " %20.6f f393
* f394 = COW_share_MD; expected 6.09894015369228
scalar f394 = f393/f391*100
display "COW_share_MD = " %20.6f f394
* f395 = NG_MD; expected 16008687.18
quietly summarize value if role == "NG_MD"
scalar f395 = r(sum)
display "NG_MD = " %20.6f f395
* f396 = NG_share_MD; expected 42.56967704641163
scalar f396 = f395/f391*100
display "NG_share_MD = " %20.6f f396
* f397 = NUC_MD; expected 14795150.0
quietly summarize value if role == "NUC_MD"
scalar f397 = r(sum)
display "NUC_MD = " %20.6f f397
* f398 = NUC_share_MD; expected 39.3426862722429
scalar f398 = f397/f391*100
display "NUC_share_MD = " %20.6f f398
* f399 = HYC_MD; expected 1563346.0
quietly summarize value if role == "HYC_MD"
scalar f399 = r(sum)
display "HYC_MD = " %20.6f f399
* f400 = HYC_share_MD; expected 4.15718875529926
scalar f400 = f399/f391*100
display "HYC_share_MD = " %20.6f f400
* f401 = WND_MD; expected 684996.0
quietly summarize value if role == "WND_MD"
scalar f401 = r(sum)
display "WND_MD = " %20.6f f401
* f402 = WND_share_MD; expected 1.8215146670186717
scalar f402 = f401/f391*100
display "WND_share_MD = " %20.6f f402
* f403 = SUN_MD; expected 1289845.1300000001
quietly summarize value if role == "SUN_MD"
scalar f403 = r(sum)
display "SUN_MD = " %20.6f f403
* f404 = SUN_share_MD; expected 3.429905900877677
scalar f404 = f403/f391*100
display "SUN_share_MD = " %20.6f f404
* f405 = PET_MD; expected 360344.51
quietly summarize value if role == "PET_MD"
scalar f405 = r(sum)
display "PET_MD = " %20.6f f405
* f406 = PET_share_MD; expected 0.9582140773736728
scalar f406 = f405/f391*100
display "PET_share_MD = " %20.6f f406
* f407 = BIO_MD; expected 299760.85
quietly summarize value if role == "BIO_MD"
scalar f407 = r(sum)
display "BIO_MD = " %20.6f f407
* f408 = BIO_share_MD; expected 0.7971123698138148
scalar f408 = f407/f391*100
display "BIO_share_MD = " %20.6f f408
* f409 = OTH_MD; expected 298691.46
quietly summarize value if role == "OTH_MD"
scalar f409 = r(sum)
display "OTH_MD = " %20.6f f409
* f410 = OTH_share_MD; expected 0.7942686896028894
scalar f410 = f409/f391*100
display "OTH_share_MD = " %20.6f f410
* f411 = all_ME; expected 14843055.42
quietly summarize value if role == "ALL_ME"
scalar f411 = r(sum)
display "all_ME = " %20.6f f411
* f412 = months_ME; expected 12.0
quietly summarize value if role == "ALL_ME"
scalar f412 = r(N)
display "months_ME = " %20.6f f412
* f413 = COW_ME; expected 31777.34
quietly summarize value if role == "COW_ME"
scalar f413 = r(sum)
display "COW_ME = " %20.6f f413
* f414 = COW_share_ME; expected 0.21408893991719663
scalar f414 = f413/f411*100
display "COW_share_ME = " %20.6f f414
* f415 = NG_ME; expected 5804684.9
quietly summarize value if role == "NG_ME"
scalar f415 = r(sum)
display "NG_ME = " %20.6f f415
* f416 = NG_share_ME; expected 39.107075570024385
scalar f416 = f415/f411*100
display "NG_share_ME = " %20.6f f416
* f417 = HYC_ME; expected 2548654.0
quietly summarize value if role == "HYC_ME"
scalar f417 = r(sum)
display "HYC_ME = " %20.6f f417
* f418 = HYC_share_ME; expected 17.170683042561866
scalar f418 = f417/f411*100
display "HYC_share_ME = " %20.6f f418
* f419 = WND_ME; expected 2916095.27
quietly summarize value if role == "WND_ME"
scalar f419 = r(sum)
display "WND_ME = " %20.6f f419
* f420 = WND_share_ME; expected 19.646192697433182
scalar f420 = f419/f411*100
display "WND_share_ME = " %20.6f f420
* f421 = SUN_ME; expected 1489075.15
quietly summarize value if role == "SUN_ME"
scalar f421 = r(sum)
display "SUN_ME = " %20.6f f421
* f422 = SUN_share_ME; expected 10.032133599619748
scalar f422 = f421/f411*100
display "SUN_share_ME = " %20.6f f422
* f423 = PET_ME; expected 166848.33
quietly summarize value if role == "PET_ME"
scalar f423 = r(sum)
display "PET_ME = " %20.6f f423
* f424 = PET_share_ME; expected 1.1240834537017446
scalar f424 = f423/f411*100
display "PET_share_ME = " %20.6f f424
* f425 = BIO_ME; expected 1625056.07
quietly summarize value if role == "BIO_ME"
scalar f425 = r(sum)
display "BIO_ME = " %20.6f f425
* f426 = BIO_share_ME; expected 10.948258454996727
scalar f426 = f425/f411*100
display "BIO_share_ME = " %20.6f f426
* f427 = OTH_ME; expected 260864.39
quietly summarize value if role == "OTH_ME"
scalar f427 = r(sum)
display "OTH_ME = " %20.6f f427
* f428 = OTH_share_ME; expected 1.7574844438598751
scalar f428 = f427/f411*100
display "OTH_share_ME = " %20.6f f428
* f429 = all_MI; expected 128531694.39
quietly summarize value if role == "ALL_MI"
scalar f429 = r(sum)
display "all_MI = " %20.6f f429
* f430 = months_MI; expected 12.0
quietly summarize value if role == "ALL_MI"
scalar f430 = r(N)
display "months_MI = " %20.6f f430
* f431 = COW_MI; expected 29291205.330000002
quietly summarize value if role == "COW_MI"
scalar f431 = r(sum)
display "COW_MI = " %20.6f f431
* f432 = COW_share_MI; expected 22.78909141361083
scalar f432 = f431/f429*100
display "COW_share_MI = " %20.6f f432
* f433 = NG_MI; expected 54286714.79
quietly summarize value if role == "NG_MI"
scalar f433 = r(sum)
display "NG_MI = " %20.6f f433
* f434 = NG_share_MI; expected 42.23605317555326
scalar f434 = f433/f429*100
display "NG_share_MI = " %20.6f f434
* f435 = NUC_MI; expected 27533963.0
quietly summarize value if role == "NUC_MI"
scalar f435 = r(sum)
display "NUC_MI = " %20.6f f435
* f436 = NUC_share_MI; expected 21.421924865048844
scalar f436 = f435/f429*100
display "NUC_share_MI = " %20.6f f436
* f437 = HYC_MI; expected 1285683.83
quietly summarize value if role == "HYC_MI"
scalar f437 = r(sum)
display "HYC_MI = " %20.6f f437
* f438 = HYC_share_MI; expected 1.0002854440702282
scalar f438 = f437/f429*100
display "HYC_share_MI = " %20.6f f438
* f439 = WND_MI; expected 10125161.0
quietly summarize value if role == "WND_MI"
scalar f439 = r(sum)
display "WND_MI = " %20.6f f439
* f440 = WND_share_MI; expected 7.87755973190357
scalar f440 = f439/f429*100
display "WND_share_MI = " %20.6f f440
* f441 = SUN_MI; expected 2785776.0
quietly summarize value if role == "SUN_MI"
scalar f441 = r(sum)
display "SUN_MI = " %20.6f f441
* f442 = SUN_share_MI; expected 2.1673844830421363
scalar f442 = f441/f429*100
display "SUN_share_MI = " %20.6f f442
* f443 = PET_MI; expected 1734445.11
quietly summarize value if role == "PET_MI"
scalar f443 = r(sum)
display "PET_MI = " %20.6f f443
* f444 = PET_share_MI; expected 1.3494298960513378
scalar f444 = f443/f429*100
display "PET_share_MI = " %20.6f f444
* f445 = BIO_MI; expected 1968036.44
quietly summarize value if role == "BIO_MI"
scalar f445 = r(sum)
display "BIO_MI = " %20.6f f445
* f446 = BIO_share_MI; expected 1.531168206674724
scalar f446 = f445/f429*100
display "BIO_share_MI = " %20.6f f446
* f447 = OOG_MI; expected 97907.4
quietly summarize value if role == "OOG_MI"
scalar f447 = r(sum)
display "OOG_MI = " %20.6f f447
* f448 = OOG_share_MI; expected 0.07617374100968623
scalar f448 = f447/f429*100
display "OOG_share_MI = " %20.6f f448
* f449 = OTH_MI; expected 60324.520000000004
quietly summarize value if role == "OTH_MI"
scalar f449 = r(sum)
display "OTH_MI = " %20.6f f449
* f450 = OTH_share_MI; expected 0.046933575633850325
scalar f450 = f449/f429*100
display "OTH_share_MI = " %20.6f f450
* f451 = HPS_MI; expected -637523.0
quietly summarize value if role == "HPS_MI"
scalar f451 = r(sum)
display "HPS_MI = " %20.6f f451
* f452 = HPS_share_MI; expected -0.496004509257913
scalar f452 = f451/f429*100
display "HPS_share_MI = " %20.6f f452
* f453 = all_MN; expected 58830394.84
quietly summarize value if role == "ALL_MN"
scalar f453 = r(sum)
display "all_MN = " %20.6f f453
* f454 = months_MN; expected 12.0
quietly summarize value if role == "ALL_MN"
scalar f454 = r(N)
display "months_MN = " %20.6f f454
* f455 = COW_MN; expected 14153495.25
quietly summarize value if role == "COW_MN"
scalar f455 = r(sum)
display "COW_MN = " %20.6f f455
* f456 = COW_share_MN; expected 24.058134045323023
scalar f456 = f455/f453*100
display "COW_share_MN = " %20.6f f456
* f457 = NG_MN; expected 11350249.45
quietly summarize value if role == "NG_MN"
scalar f457 = r(sum)
display "NG_MN = " %20.6f f457
* f458 = NG_share_MN; expected 19.293172314870695
scalar f458 = f457/f453*100
display "NG_share_MN = " %20.6f f458
* f459 = NUC_MN; expected 13213321.0
quietly summarize value if role == "NUC_MN"
scalar f459 = r(sum)
display "NUC_MN = " %20.6f f459
* f460 = NUC_share_MN; expected 22.460024339350497
scalar f460 = f459/f453*100
display "NUC_share_MN = " %20.6f f460
* f461 = HYC_MN; expected 774715.28
quietly summarize value if role == "HYC_MN"
scalar f461 = r(sum)
display "HYC_MN = " %20.6f f461
* f462 = HYC_share_MN; expected 1.3168622820006217
scalar f462 = f461/f453*100
display "HYC_share_MN = " %20.6f f462
* f463 = WND_MN; expected 14973567.49
quietly summarize value if role == "WND_MN"
scalar f463 = r(sum)
display "WND_MN = " %20.6f f463
* f464 = WND_share_MN; expected 25.452094161059684
scalar f464 = f463/f453*100
display "WND_share_MN = " %20.6f f464
* f465 = SUN_MN; expected 2969180.39
quietly summarize value if role == "SUN_MN"
scalar f465 = r(sum)
display "SUN_MN = " %20.6f f465
* f466 = SUN_share_MN; expected 5.047017614067062
scalar f466 = f465/f453*100
display "SUN_share_MN = " %20.6f f466
* f467 = PET_MN; expected 22742.57
quietly summarize value if role == "PET_MN"
scalar f467 = r(sum)
display "PET_MN = " %20.6f f467
* f468 = PET_share_MN; expected 0.03865785715335171
scalar f468 = f467/f453*100
display "PET_share_MN = " %20.6f f468
* f469 = BIO_MN; expected 1085241.47
quietly summarize value if role == "BIO_MN"
scalar f469 = r(sum)
display "BIO_MN = " %20.6f f469
* f470 = BIO_share_MN; expected 1.844695200417254
scalar f470 = f469/f453*100
display "BIO_share_MN = " %20.6f f470
* f471 = OTH_MN; expected 287881.98
quietly summarize value if role == "OTH_MN"
scalar f471 = r(sum)
display "OTH_MN = " %20.6f f471
* f472 = OTH_share_MN; expected 0.4893422537498644
scalar f472 = f471/f453*100
display "OTH_share_MN = " %20.6f f472
* f473 = all_MO; expected 71526875.37
quietly summarize value if role == "ALL_MO"
scalar f473 = r(sum)
display "all_MO = " %20.6f f473
* f474 = months_MO; expected 12.0
quietly summarize value if role == "ALL_MO"
scalar f474 = r(N)
display "months_MO = " %20.6f f474
* f475 = COW_MO; expected 45993177.22
quietly summarize value if role == "COW_MO"
scalar f475 = r(sum)
display "COW_MO = " %20.6f f475
* f476 = COW_share_MO; expected 64.30195221318249
scalar f476 = f475/f473*100
display "COW_share_MO = " %20.6f f476
* f477 = NG_MO; expected 8835618.81
quietly summarize value if role == "NG_MO"
scalar f477 = r(sum)
display "NG_MO = " %20.6f f477
* f478 = NG_share_MO; expected 12.352865638676928
scalar f478 = f477/f473*100
display "NG_share_MO = " %20.6f f478
* f479 = NUC_MO; expected 7116161.0
quietly summarize value if role == "NUC_MO"
scalar f479 = r(sum)
display "NUC_MO = " %20.6f f479
* f480 = NUC_share_MO; expected 9.948933129245402
scalar f480 = f479/f473*100
display "NUC_share_MO = " %20.6f f480
* f481 = HYC_MO; expected 1170100.0
quietly summarize value if role == "HYC_MO"
scalar f481 = r(sum)
display "HYC_MO = " %20.6f f481
* f482 = HYC_share_MO; expected 1.6358885998405663
scalar f482 = f481/f473*100
display "HYC_share_MO = " %20.6f f482
* f483 = WND_MO; expected 6483476.0
quietly summarize value if role == "WND_MO"
scalar f483 = r(sum)
display "WND_MO = " %20.6f f483
* f484 = WND_share_MO; expected 9.064391484266231
scalar f484 = f483/f473*100
display "WND_share_MO = " %20.6f f484
* f485 = SUN_MO; expected 1577059.42
quietly summarize value if role == "SUN_MO"
scalar f485 = r(sum)
display "SUN_MO = " %20.6f f485
* f486 = SUN_share_MO; expected 2.2048487534819037
scalar f486 = f485/f473*100
display "SUN_share_MO = " %20.6f f486
* f487 = PET_MO; expected 133564.87
quietly summarize value if role == "PET_MO"
scalar f487 = r(sum)
display "PET_MO = " %20.6f f487
* f488 = PET_share_MO; expected 0.18673382460660393
scalar f488 = f487/f473*100
display "PET_share_MO = " %20.6f f488
* f489 = BIO_MO; expected 98427.08
quietly summarize value if role == "BIO_MO"
scalar f489 = r(sum)
display "BIO_MO = " %20.6f f489
* f490 = BIO_share_MO; expected 0.13760852755114555
scalar f490 = f489/f473*100
display "BIO_share_MO = " %20.6f f490
* f491 = OTH_MO; expected 0.0
quietly summarize value if role == "OTH_MO"
scalar f491 = r(sum)
display "OTH_MO = " %20.6f f491
* f492 = OTH_share_MO; expected 0.0
scalar f492 = f491/f473*100
display "OTH_share_MO = " %20.6f f492
* f493 = HPS_MO; expected 119291.0
quietly summarize value if role == "HPS_MO"
scalar f493 = r(sum)
display "HPS_MO = " %20.6f f493
* f494 = HPS_share_MO; expected 0.16677787109100162
scalar f494 = f493/f473*100
display "HPS_share_MO = " %20.6f f494
* f495 = all_MS; expected 78429347.65
quietly summarize value if role == "ALL_MS"
scalar f495 = r(sum)
display "all_MS = " %20.6f f495
* f496 = months_MS; expected 12.0
quietly summarize value if role == "ALL_MS"
scalar f496 = r(N)
display "months_MS = " %20.6f f496
* f497 = COW_MS; expected 4181314.56
quietly summarize value if role == "COW_MS"
scalar f497 = r(sum)
display "COW_MS = " %20.6f f497
* f498 = COW_share_MS; expected 5.331313704991654
scalar f498 = f497/f495*100
display "COW_share_MS = " %20.6f f498
* f499 = NG_MS; expected 57699277.910000004
quietly summarize value if role == "NG_MS"
scalar f499 = r(sum)
display "NG_MS = " %20.6f f499
* f500 = NG_share_MS; expected 73.56847868668967
scalar f500 = f499/f495*100
display "NG_share_MS = " %20.6f f500
* f501 = NUC_MS; expected 11807221.0
quietly summarize value if role == "NUC_MS"
scalar f501 = r(sum)
display "NUC_MS = " %20.6f f501
* f502 = NUC_share_MS; expected 15.054595446453389
scalar f502 = f501/f495*100
display "NUC_share_MS = " %20.6f f502
* f503 = WND_MS; expected 500177.0
quietly summarize value if role == "WND_MS"
scalar f503 = r(sum)
display "WND_MS = " %20.6f f503
* f504 = WND_share_MS; expected 0.637742139883781
scalar f504 = f503/f495*100
display "WND_share_MS = " %20.6f f504
* f505 = SUN_MS; expected 2881010.0
quietly summarize value if role == "SUN_MS"
scalar f505 = r(sum)
display "SUN_MS = " %20.6f f505
* f506 = SUN_share_MS; expected 3.673382587417198
scalar f506 = f505/f495*100
display "SUN_share_MS = " %20.6f f506
* f507 = PET_MS; expected 10576.81
quietly summarize value if role == "PET_MS"
scalar f507 = r(sum)
display "PET_MS = " %20.6f f507
* f508 = PET_share_MS; expected 0.013485780918643149
scalar f508 = f507/f495*100
display "PET_share_MS = " %20.6f f508
* f509 = BIO_MS; expected 1362652.41
quietly summarize value if role == "BIO_MS"
scalar f509 = r(sum)
display "BIO_MS = " %20.6f f509
* f510 = BIO_share_MS; expected 1.7374266786981236
scalar f510 = f509/f495*100
display "BIO_share_MS = " %20.6f f510
* f511 = OTH_MS; expected -12882.0
quietly summarize value if role == "OTH_MS"
scalar f511 = r(sum)
display "OTH_MS = " %20.6f f511
* f512 = OTH_share_MS; expected -0.016424974051151627
scalar f512 = f511/f495*100
display "OTH_share_MS = " %20.6f f512
* f513 = all_MT; expected 26725203.009999998
quietly summarize value if role == "ALL_MT"
scalar f513 = r(sum)
display "all_MT = " %20.6f f513
* f514 = months_MT; expected 12.0
quietly summarize value if role == "ALL_MT"
scalar f514 = r(N)
display "months_MT = " %20.6f f514
* f515 = COW_MT; expected 9616550.55
quietly summarize value if role == "COW_MT"
scalar f515 = r(sum)
display "COW_MT = " %20.6f f515
* f516 = COW_share_MT; expected 35.98307764547829
scalar f516 = f515/f513*100
display "COW_share_MT = " %20.6f f516
* f517 = NG_MT; expected 1315853.51
quietly summarize value if role == "NG_MT"
scalar f517 = r(sum)
display "NG_MT = " %20.6f f517
* f518 = NG_share_MT; expected 4.9236427109931995
scalar f518 = f517/f513*100
display "NG_share_MT = " %20.6f f518
* f519 = HYC_MT; expected 8441048.0
quietly summarize value if role == "HYC_MT"
scalar f519 = r(sum)
display "HYC_MT = " %20.6f f519
* f520 = HYC_share_MT; expected 31.58459824174784
scalar f520 = f519/f513*100
display "HYC_share_MT = " %20.6f f520
* f521 = WND_MT; expected 6231948.0
quietly summarize value if role == "WND_MT"
scalar f521 = r(sum)
display "WND_MT = " %20.6f f521
* f522 = WND_share_MT; expected 23.318618001397926
scalar f522 = f521/f513*100
display "WND_share_MT = " %20.6f f522
* f523 = SUN_MT; expected 349747.0
quietly summarize value if role == "SUN_MT"
scalar f523 = r(sum)
display "SUN_MT = " %20.6f f523
* f524 = SUN_share_MT; expected 1.308678552859382
scalar f524 = f523/f513*100
display "SUN_share_MT = " %20.6f f524
* f525 = PET_MT; expected 468033.39
quietly summarize value if role == "PET_MT"
scalar f525 = r(sum)
display "PET_MT = " %20.6f f525
* f526 = PET_share_MT; expected 1.7512809531320377
scalar f526 = f525/f513*100
display "PET_share_MT = " %20.6f f526
* f527 = BIO_MT; expected 38101.01
quietly summarize value if role == "BIO_MT"
scalar f527 = r(sum)
display "BIO_MT = " %20.6f f527
* f528 = BIO_share_MT; expected 0.14256583939041892
scalar f528 = f527/f513*100
display "BIO_share_MT = " %20.6f f528
* f529 = OOG_MT; expected 2914.63
quietly summarize value if role == "OOG_MT"
scalar f529 = r(sum)
display "OOG_MT = " %20.6f f529
* f530 = OOG_share_MT; expected 0.010905922768517075
scalar f530 = f529/f513*100
display "OOG_share_MT = " %20.6f f530
* f531 = OTH_MT; expected 261007.0
quietly summarize value if role == "OTH_MT"
scalar f531 = r(sum)
display "OTH_MT = " %20.6f f531
* f532 = OTH_share_MT; expected 0.9766324315753065
scalar f532 = f531/f513*100
display "OTH_share_MT = " %20.6f f532
* f533 = all_NC; expected 134695641.93
quietly summarize value if role == "ALL_NC"
scalar f533 = r(sum)
display "all_NC = " %20.6f f533
* f534 = months_NC; expected 12.0
quietly summarize value if role == "ALL_NC"
scalar f534 = r(N)
display "months_NC = " %20.6f f534
* f535 = COW_NC; expected 17898860.43
quietly summarize value if role == "COW_NC"
scalar f535 = r(sum)
display "COW_NC = " %20.6f f535
* f536 = COW_share_NC; expected 13.288373828235557
scalar f536 = f535/f533*100
display "COW_share_NC = " %20.6f f536
* f537 = NG_NC; expected 54727031.56
quietly summarize value if role == "NG_NC"
scalar f537 = r(sum)
display "NG_NC = " %20.6f f537
* f538 = NG_share_NC; expected 40.63014272461844
scalar f538 = f537/f533*100
display "NG_share_NC = " %20.6f f538
* f539 = NUC_NC; expected 43046739.0
quietly summarize value if role == "NUC_NC"
scalar f539 = r(sum)
display "NUC_NC = " %20.6f f539
* f540 = NUC_share_NC; expected 31.958523960538354
scalar f540 = f539/f533*100
display "NUC_share_NC = " %20.6f f540
* f541 = HYC_NC; expected 4153183.0100000002
quietly summarize value if role == "HYC_NC"
scalar f541 = r(sum)
display "HYC_NC = " %20.6f f541
* f542 = HYC_share_NC; expected 3.0833833600632516
scalar f542 = f541/f533*100
display "HYC_share_NC = " %20.6f f542
* f543 = WND_NC; expected 936254.0
quietly summarize value if role == "WND_NC"
scalar f543 = r(sum)
display "WND_NC = " %20.6f f543
* f544 = WND_share_NC; expected 0.6950885615783783
scalar f544 = f543/f533*100
display "WND_share_NC = " %20.6f f544
* f545 = SUN_NC; expected 12011705.68
quietly summarize value if role == "SUN_NC"
scalar f545 = r(sum)
display "SUN_NC = " %20.6f f545
* f546 = SUN_share_NC; expected 8.917664675626524
scalar f546 = f545/f533*100
display "SUN_share_NC = " %20.6f f546
* f547 = PET_NC; expected 250772.38
quietly summarize value if role == "PET_NC"
scalar f547 = r(sum)
display "PET_NC = " %20.6f f547
* f548 = PET_share_NC; expected 0.18617705547617044
scalar f548 = f547/f533*100
display "PET_share_NC = " %20.6f f548
* f549 = BIO_NC; expected 1476097.85
quietly summarize value if role == "BIO_NC"
scalar f549 = r(sum)
display "BIO_NC = " %20.6f f549
* f550 = BIO_share_NC; expected 1.0958764729501147
scalar f550 = f549/f533*100
display "BIO_share_NC = " %20.6f f550
* f551 = OTH_NC; expected 194998.0
quietly summarize value if role == "OTH_NC"
scalar f551 = r(sum)
display "OTH_NC = " %20.6f f551
* f552 = OTH_share_NC; expected 0.14476934606491465
scalar f552 = f551/f533*100
display "OTH_share_NC = " %20.6f f552
* f553 = HPS_NC; expected 0.0
quietly summarize value if role == "HPS_NC"
scalar f553 = r(sum)
display "HPS_NC = " %20.6f f553
* f554 = HPS_share_NC; expected 0.0
scalar f554 = f553/f533*100
display "HPS_share_NC = " %20.6f f554
* f555 = all_ND; expected 42873330.01
quietly summarize value if role == "ALL_ND"
scalar f555 = r(sum)
display "all_ND = " %20.6f f555
* f556 = months_ND; expected 12.0
quietly summarize value if role == "ALL_ND"
scalar f556 = r(N)
display "months_ND = " %20.6f f556
* f557 = COW_ND; expected 22598047.58
quietly summarize value if role == "COW_ND"
scalar f557 = r(sum)
display "COW_ND = " %20.6f f557
* f558 = COW_share_ND; expected 52.70886953434481
scalar f558 = f557/f555*100
display "COW_share_ND = " %20.6f f558
* f559 = NG_ND; expected 2777129.23
quietly summarize value if role == "NG_ND"
scalar f559 = r(sum)
display "NG_ND = " %20.6f f559
* f560 = NG_share_ND; expected 6.477521641897767
scalar f560 = f559/f555*100
display "NG_share_ND = " %20.6f f560
* f561 = HYC_ND; expected 2004511.0
quietly summarize value if role == "HYC_ND"
scalar f561 = r(sum)
display "HYC_ND = " %20.6f f561
* f562 = HYC_share_ND; expected 4.675426423682176
scalar f562 = f561/f555*100
display "HYC_share_ND = " %20.6f f562
* f563 = WND_ND; expected 15394895.0
quietly summarize value if role == "WND_ND"
scalar f563 = r(sum)
display "WND_ND = " %20.6f f563
* f564 = WND_share_ND; expected 35.90785925984573
scalar f564 = f563/f555*100
display "WND_share_ND = " %20.6f f564
* f565 = PET_ND; expected 31552.45
quietly summarize value if role == "PET_ND"
scalar f565 = r(sum)
display "PET_ND = " %20.6f f565
* f566 = PET_share_ND; expected 0.07359458664078705
scalar f566 = f565/f555*100
display "PET_share_ND = " %20.6f f566
* f567 = BIO_ND; expected 0.0
quietly summarize value if role == "BIO_ND"
scalar f567 = r(sum)
display "BIO_ND = " %20.6f f567
* f568 = BIO_share_ND; expected 0.0
scalar f568 = f567/f555*100
display "BIO_share_ND = " %20.6f f568
* f569 = OOG_ND; expected 34851.78
quietly summarize value if role == "OOG_ND"
scalar f569 = r(sum)
display "OOG_ND = " %20.6f f569
* f570 = OOG_share_ND; expected 0.08129011670395322
scalar f570 = f569/f555*100
display "OOG_share_ND = " %20.6f f570
* f571 = OTH_ND; expected 32343.010000000002
quietly summarize value if role == "OTH_ND"
scalar f571 = r(sum)
display "OTH_ND = " %20.6f f571
* f572 = OTH_share_ND; expected 0.07543853018288095
scalar f572 = f571/f555*100
display "OTH_share_ND = " %20.6f f572
* f573 = all_NE; expected 39808303.87
quietly summarize value if role == "ALL_NE"
scalar f573 = r(sum)
display "all_NE = " %20.6f f573
* f574 = months_NE; expected 12.0
quietly summarize value if role == "ALL_NE"
scalar f574 = r(N)
display "months_NE = " %20.6f f574
* f575 = COW_NE; expected 18101999.78
quietly summarize value if role == "COW_NE"
scalar f575 = r(sum)
display "COW_NE = " %20.6f f575
* f576 = COW_share_NE; expected 45.47292403895128
scalar f576 = f575/f573*100
display "COW_share_NE = " %20.6f f576
* f577 = NG_NE; expected 1546580.46
quietly summarize value if role == "NG_NE"
scalar f577 = r(sum)
display "NG_NE = " %20.6f f577
* f578 = NG_share_NE; expected 3.885069971960099
scalar f578 = f577/f573*100
display "NG_share_NE = " %20.6f f578
* f579 = NUC_NE; expected 6921979.0
quietly summarize value if role == "NUC_NE"
scalar f579 = r(sum)
display "NUC_NE = " %20.6f f579
* f580 = NUC_share_NE; expected 17.38827914548875
scalar f580 = f579/f573*100
display "NUC_share_NE = " %20.6f f580
* f581 = HYC_NE; expected 1151440.0
quietly summarize value if role == "HYC_NE"
scalar f581 = r(sum)
display "HYC_NE = " %20.6f f581
* f582 = HYC_share_NE; expected 2.89246184353948
scalar f582 = f581/f573*100
display "HYC_share_NE = " %20.6f f582
* f583 = WND_NE; expected 11676802.0
quietly summarize value if role == "WND_NE"
scalar f583 = r(sum)
display "WND_NE = " %20.6f f583
* f584 = WND_share_NE; expected 29.33257854474874
scalar f584 = f583/f573*100
display "WND_share_NE = " %20.6f f584
* f585 = SUN_NE; expected 265541.29
quietly summarize value if role == "SUN_NE"
scalar f585 = r(sum)
display "SUN_NE = " %20.6f f585
* f586 = SUN_share_NE; expected 0.6670499975762971
scalar f586 = f585/f573*100
display "SUN_share_NE = " %20.6f f586
* f587 = PET_NE; expected 76108.95
quietly summarize value if role == "PET_NE"
scalar f587 = r(sum)
display "PET_NE = " %20.6f f587
* f588 = PET_share_NE; expected 0.1911886280022008
scalar f588 = f587/f573*100
display "PET_share_NE = " %20.6f f588
* f589 = BIO_NE; expected 68079.36
quietly summarize value if role == "BIO_NE"
scalar f589 = r(sum)
display "BIO_NE = " %20.6f f589
* f590 = BIO_share_NE; expected 0.1710179871574619
scalar f590 = f589/f573*100
display "BIO_share_NE = " %20.6f f590
* f591 = OTH_NE; expected -227.0
quietly summarize value if role == "OTH_NE"
scalar f591 = r(sum)
display "OTH_NE = " %20.6f f591
* f592 = OTH_share_NE; expected -0.0005702327854542677
scalar f592 = f591/f573*100
display "OTH_share_NE = " %20.6f f592
* f593 = all_NH; expected 19112245.580000002
quietly summarize value if role == "ALL_NH"
scalar f593 = r(sum)
display "all_NH = " %20.6f f593
* f594 = months_NH; expected 12.0
quietly summarize value if role == "ALL_NH"
scalar f594 = r(N)
display "months_NH = " %20.6f f594
* f595 = COW_NH; expected 239427.83
quietly summarize value if role == "COW_NH"
scalar f595 = r(sum)
display "COW_NH = " %20.6f f595
* f596 = COW_share_NH; expected 1.2527456755293531
scalar f596 = f595/f593*100
display "COW_share_NH = " %20.6f f596
* f597 = NG_NH; expected 5319191.47
quietly summarize value if role == "NG_NH"
scalar f597 = r(sum)
display "NG_NH = " %20.6f f597
* f598 = NG_share_NH; expected 27.831326506008615
scalar f598 = f597/f593*100
display "NG_share_NH = " %20.6f f598
* f599 = NUC_NH; expected 10910165.0
quietly summarize value if role == "NUC_NH"
scalar f599 = r(sum)
display "NUC_NH = " %20.6f f599
* f600 = NUC_share_NH; expected 57.08468402800839
scalar f600 = f599/f593*100
display "NUC_share_NH = " %20.6f f600
* f601 = HYC_NH; expected 1097983.0
quietly summarize value if role == "HYC_NH"
scalar f601 = r(sum)
display "HYC_NH = " %20.6f f601
* f602 = HYC_share_NH; expected 5.74491885531747
scalar f602 = f601/f593*100
display "HYC_share_NH = " %20.6f f602
* f603 = WND_NH; expected 476038.0
quietly summarize value if role == "WND_NH"
scalar f603 = r(sum)
display "WND_NH = " %20.6f f603
* f604 = WND_share_NH; expected 2.490748656443331
scalar f604 = f603/f593*100
display "WND_share_NH = " %20.6f f604
* f605 = SUN_NH; expected 3294.0
quietly summarize value if role == "SUN_NH"
scalar f605 = r(sum)
display "SUN_NH = " %20.6f f605
* f606 = SUN_share_NH; expected 0.017235023410577165
scalar f606 = f605/f593*100
display "SUN_share_NH = " %20.6f f606
* f607 = PET_NH; expected 179899.02
quietly summarize value if role == "PET_NH"
scalar f607 = r(sum)
display "PET_NH = " %20.6f f607
* f608 = PET_share_NH; expected 0.9412762055980236
scalar f608 = f607/f593*100
display "PET_share_NH = " %20.6f f608
* f609 = BIO_NH; expected 835836.23
quietly summarize value if role == "BIO_NH"
scalar f609 = r(sum)
display "BIO_NH = " %20.6f f609
* f610 = BIO_share_NH; expected 4.373302061766412
scalar f610 = f609/f593*100
display "BIO_share_NH = " %20.6f f610
* f611 = OTH_NH; expected 50411.03
quietly summarize value if role == "OTH_NH"
scalar f611 = r(sum)
display "OTH_NH = " %20.6f f611
* f612 = OTH_share_NH; expected 0.26376298791782266
scalar f612 = f611/f593*100
display "OTH_share_NH = " %20.6f f612
* f613 = all_NJ; expected 60963388.35
quietly summarize value if role == "ALL_NJ"
scalar f613 = r(sum)
display "all_NJ = " %20.6f f613
* f614 = months_NJ; expected 12.0
quietly summarize value if role == "ALL_NJ"
scalar f614 = r(N)
display "months_NJ = " %20.6f f614
* f615 = COW_NJ; expected 0.0
quietly summarize value if role == "COW_NJ"
scalar f615 = r(sum)
display "COW_NJ = " %20.6f f615
* f616 = COW_share_NJ; expected 0.0
scalar f616 = f615/f613*100
display "COW_share_NJ = " %20.6f f616
* f617 = NG_NJ; expected 30064865.56
quietly summarize value if role == "NG_NJ"
scalar f617 = r(sum)
display "NG_NJ = " %20.6f f617
* f618 = NG_share_NJ; expected 49.31626402947467
scalar f618 = f617/f613*100
display "NG_share_NJ = " %20.6f f618
* f619 = NUC_NJ; expected 27917718.0
quietly summarize value if role == "NUC_NJ"
scalar f619 = r(sum)
display "NUC_NJ = " %20.6f f619
* f620 = NUC_share_NJ; expected 45.794236107284874
scalar f620 = f619/f613*100
display "NUC_share_NJ = " %20.6f f620
* f621 = HYC_NJ; expected 6342.0
quietly summarize value if role == "HYC_NJ"
scalar f621 = r(sum)
display "HYC_NJ = " %20.6f f621
* f622 = HYC_share_NJ; expected 0.01040296507731759
scalar f622 = f621/f613*100
display "HYC_share_NJ = " %20.6f f622
* f623 = WND_NJ; expected 20309.0
quietly summarize value if role == "WND_NJ"
scalar f623 = r(sum)
display "WND_NJ = " %20.6f f623
* f624 = WND_share_NJ; expected 0.03331343704749967
scalar f624 = f623/f613*100
display "WND_share_NJ = " %20.6f f624
* f625 = SUN_NJ; expected 1592694.57
quietly summarize value if role == "SUN_NJ"
scalar f625 = r(sum)
display "SUN_NJ = " %20.6f f625
* f626 = SUN_share_NJ; expected 2.612542729508571
scalar f626 = f625/f613*100
display "SUN_share_NJ = " %20.6f f626
* f627 = PET_NJ; expected 165083.79
quietly summarize value if role == "PET_NJ"
scalar f627 = r(sum)
display "PET_NJ = " %20.6f f627
* f628 = PET_share_NJ; expected 0.2707916906655993
scalar f628 = f627/f613*100
display "PET_share_NJ = " %20.6f f628
* f629 = BIO_NJ; expected 610028.56
quietly summarize value if role == "BIO_NJ"
scalar f629 = r(sum)
display "BIO_NJ = " %20.6f f629
* f630 = BIO_share_NJ; expected 1.0006473992189118
scalar f630 = f629/f613*100
display "BIO_share_NJ = " %20.6f f630
* f631 = OOG_NJ; expected 209727.02000000002
quietly summarize value if role == "OOG_NJ"
scalar f631 = r(sum)
display "OOG_NJ = " %20.6f f631
* f632 = OOG_share_NJ; expected 0.34402126534687605
scalar f632 = f631/f613*100
display "OOG_share_NJ = " %20.6f f632
* f633 = OTH_NJ; expected 611906.88
quietly summarize value if role == "OTH_NJ"
scalar f633 = r(sum)
display "OTH_NJ = " %20.6f f633
* f634 = OTH_share_NJ; expected 1.0037284615595026
scalar f634 = f633/f613*100
display "OTH_share_NJ = " %20.6f f634
* f635 = HPS_NJ; expected -235287.0
quietly summarize value if role == "HPS_NJ"
scalar f635 = r(sum)
display "HPS_NJ = " %20.6f f635
* f636 = HPS_share_NJ; expected -0.38594803597395516
scalar f636 = f635/f613*100
display "HPS_share_NJ = " %20.6f f636
* f637 = all_NM; expected 39439512.81
quietly summarize value if role == "ALL_NM"
scalar f637 = r(sum)
display "all_NM = " %20.6f f637
* f638 = months_NM; expected 12.0
quietly summarize value if role == "ALL_NM"
scalar f638 = r(N)
display "months_NM = " %20.6f f638
* f639 = COW_NM; expected 8181615.72
quietly summarize value if role == "COW_NM"
scalar f639 = r(sum)
display "COW_NM = " %20.6f f639
* f640 = COW_share_NM; expected 20.744718017727457
scalar f640 = f639/f637*100
display "COW_share_NM = " %20.6f f640
* f641 = NG_NM; expected 10505400.45
quietly summarize value if role == "NG_NM"
scalar f641 = r(sum)
display "NG_NM = " %20.6f f641
* f642 = NG_share_NM; expected 26.63673991260948
scalar f642 = f641/f637*100
display "NG_share_NM = " %20.6f f642
* f643 = HYC_NM; expected 125049.0
quietly summarize value if role == "HYC_NM"
scalar f643 = r(sum)
display "HYC_NM = " %20.6f f643
* f644 = HYC_share_NM; expected 0.3170652756346764
scalar f644 = f643/f637*100
display "HYC_share_NM = " %20.6f f644
* f645 = WND_NM; expected 14389284.0
quietly summarize value if role == "WND_NM"
scalar f645 = r(sum)
display "WND_NM = " %20.6f f645
* f646 = WND_share_NM; expected 36.48443648206413
scalar f646 = f645/f637*100
display "WND_share_NM = " %20.6f f646
* f647 = SUN_NM; expected 6264674.8100000005
quietly summarize value if role == "SUN_NM"
scalar f647 = r(sum)
display "SUN_NM = " %20.6f f647
* f648 = SUN_share_NM; expected 15.884260133181904
scalar f648 = f647/f637*100
display "SUN_share_NM = " %20.6f f648
* f649 = PET_NM; expected 423.38
quietly summarize value if role == "PET_NM"
scalar f649 = r(sum)
display "PET_NM = " %20.6f f649
* f650 = PET_share_NM; expected 0.0010734919623364384
scalar f650 = f649/f637*100
display "PET_share_NM = " %20.6f f650
* f651 = BIO_NM; expected 14976.49
quietly summarize value if role == "BIO_NM"
scalar f651 = r(sum)
display "BIO_NM = " %20.6f f651
* f652 = BIO_share_NM; expected 0.037973313900070964
scalar f652 = f651/f637*100
display "BIO_share_NM = " %20.6f f652
* f653 = GEO_NM; expected 58113.0
quietly summarize value if role == "GEO_NM"
scalar f653 = r(sum)
display "GEO_NM = " %20.6f f653
* f654 = GEO_share_NM; expected 0.14734715481897454
scalar f654 = f653/f637*100
display "GEO_share_NM = " %20.6f f654
* f655 = OTH_NM; expected -100024.0
quietly summarize value if role == "OTH_NM"
scalar f655 = r(sum)
display "OTH_NM = " %20.6f f655
* f656 = OTH_share_NM; expected -0.2536136804779156
scalar f656 = f655/f637*100
display "OTH_share_NM = " %20.6f f656
* f657 = all_NV; expected 45192785.01
quietly summarize value if role == "ALL_NV"
scalar f657 = r(sum)
display "all_NV = " %20.6f f657
* f658 = months_NV; expected 12.0
quietly summarize value if role == "ALL_NV"
scalar f658 = r(N)
display "months_NV = " %20.6f f658
* f659 = COW_NV; expected 2588727.93
quietly summarize value if role == "COW_NV"
scalar f659 = r(sum)
display "COW_NV = " %20.6f f659
* f660 = COW_share_NV; expected 5.728188535907184
scalar f660 = f659/f657*100
display "COW_share_NV = " %20.6f f660
* f661 = NG_NV; expected 22876055.21
quietly summarize value if role == "NG_NV"
scalar f661 = r(sum)
display "NG_NV = " %20.6f f661
* f662 = NG_share_NV; expected 50.6188215772454
scalar f662 = f661/f657*100
display "NG_share_NV = " %20.6f f662
* f663 = HYC_NV; expected 1880946.75
quietly summarize value if role == "HYC_NV"
scalar f663 = r(sum)
display "HYC_NV = " %20.6f f663
* f664 = HYC_share_NV; expected 4.16205097690659
scalar f664 = f663/f657*100
display "HYC_share_NV = " %20.6f f664
* f665 = WND_NV; expected 350636.0
quietly summarize value if role == "WND_NV"
scalar f665 = r(sum)
display "WND_NV = " %20.6f f665
* f666 = WND_share_NV; expected 0.7758672096052794
scalar f666 = f665/f657*100
display "WND_share_NV = " %20.6f f666
* f667 = SUN_NV; expected 13913062.27
quietly summarize value if role == "SUN_NV"
scalar f667 = r(sum)
display "SUN_NV = " %20.6f f667
* f668 = SUN_share_NV; expected 30.78602539525147
scalar f668 = f667/f657*100
display "SUN_share_NV = " %20.6f f668
* f669 = PET_NV; expected 7317.88
quietly summarize value if role == "PET_NV"
scalar f669 = r(sum)
display "PET_NV = " %20.6f f669
* f670 = PET_share_NV; expected 0.016192584719841325
scalar f670 = f669/f657*100
display "PET_share_NV = " %20.6f f670
* f671 = BIO_NV; expected 50706.01
quietly summarize value if role == "BIO_NV"
scalar f671 = r(sum)
display "BIO_NV = " %20.6f f671
* f672 = BIO_share_NV; expected 0.11219934772504078
scalar f672 = f671/f657*100
display "BIO_share_NV = " %20.6f f672
* f673 = GEO_NV; expected 3752707.0
quietly summarize value if role == "GEO_NV"
scalar f673 = r(sum)
display "GEO_NV = " %20.6f f673
* f674 = GEO_share_NV; expected 8.303774594041112
scalar f674 = f673/f657*100
display "GEO_share_NV = " %20.6f f674
* f675 = OOG_NV; expected 0.0
quietly summarize value if role == "OOG_NV"
scalar f675 = r(sum)
display "OOG_NV = " %20.6f f675
* f676 = OOG_share_NV; expected 0.0
scalar f676 = f675/f657*100
display "OOG_share_NV = " %20.6f f676
* f677 = OTH_NV; expected -227374.0
quietly summarize value if role == "OTH_NV"
scalar f677 = r(sum)
display "OTH_NV = " %20.6f f677
* f678 = OTH_share_NV; expected -0.5031201328922039
scalar f678 = f677/f657*100
display "OTH_share_NV = " %20.6f f678
* f679 = all_NY; expected 130936043.14
quietly summarize value if role == "ALL_NY"
scalar f679 = r(sum)
display "all_NY = " %20.6f f679
* f680 = months_NY; expected 12.0
quietly summarize value if role == "ALL_NY"
scalar f680 = r(N)
display "months_NY = " %20.6f f680
* f681 = COW_NY; expected 0.0
quietly summarize value if role == "COW_NY"
scalar f681 = r(sum)
display "COW_NY = " %20.6f f681
* f682 = COW_share_NY; expected 0.0
scalar f682 = f681/f679*100
display "COW_share_NY = " %20.6f f682
* f683 = NG_NY; expected 63113325.96
quietly summarize value if role == "NG_NY"
scalar f683 = r(sum)
display "NG_NY = " %20.6f f683
* f684 = NG_share_NY; expected 48.20164444141458
scalar f684 = f683/f679*100
display "NG_share_NY = " %20.6f f684
* f685 = NUC_NY; expected 28407580.0
quietly summarize value if role == "NUC_NY"
scalar f685 = r(sum)
display "NUC_NY = " %20.6f f685
* f686 = NUC_share_NY; expected 21.695767886941507
scalar f686 = f685/f679*100
display "NUC_share_NY = " %20.6f f686
* f687 = HYC_NY; expected 24935141.41
quietly summarize value if role == "HYC_NY"
scalar f687 = r(sum)
display "HYC_NY = " %20.6f f687
* f688 = HYC_share_NY; expected 19.04375664028486
scalar f688 = f687/f679*100
display "HYC_share_NY = " %20.6f f688
* f689 = WND_NY; expected 7068160.1
quietly summarize value if role == "WND_NY"
scalar f689 = r(sum)
display "WND_NY = " %20.6f f689
* f690 = WND_share_NY; expected 5.398177560965816
scalar f690 = f689/f679*100
display "WND_share_NY = " %20.6f f690
* f691 = SUN_NY; expected 4276875.4799999995
quietly summarize value if role == "SUN_NY"
scalar f691 = r(sum)
display "SUN_NY = " %20.6f f691
* f692 = SUN_share_NY; expected 3.26638515830745
scalar f692 = f691/f679*100
display "SUN_share_NY = " %20.6f f692
* f693 = PET_NY; expected 1231205.53
quietly summarize value if role == "PET_NY"
scalar f693 = r(sum)
display "PET_NY = " %20.6f f693
* f694 = PET_share_NY; expected 0.9403106283604166
scalar f694 = f693/f679*100
display "PET_share_NY = " %20.6f f694
* f695 = BIO_NY; expected 1469848.08
quietly summarize value if role == "BIO_NY"
scalar f695 = r(sum)
display "BIO_NY = " %20.6f f695
* f696 = BIO_share_NY; expected 1.1225694963367747
scalar f696 = f695/f679*100
display "BIO_share_NY = " %20.6f f696
* f697 = OOG_NY; expected 0.0
quietly summarize value if role == "OOG_NY"
scalar f697 = r(sum)
display "OOG_NY = " %20.6f f697
* f698 = OOG_share_NY; expected 0.0
scalar f698 = f697/f679*100
display "OOG_share_NY = " %20.6f f698
* f699 = OTH_NY; expected 923953.59
quietly summarize value if role == "OTH_NY"
scalar f699 = r(sum)
display "OTH_NY = " %20.6f f699
* f700 = OTH_share_NY; expected 0.705652597896277
scalar f700 = f699/f679*100
display "OTH_share_NY = " %20.6f f700
* f701 = HPS_NY; expected -490047.0
quietly summarize value if role == "HPS_NY"
scalar f701 = r(sum)
display "HPS_NY = " %20.6f f701
* f702 = HPS_share_NY; expected -0.37426440287036156
scalar f702 = f701/f679*100
display "HPS_share_NY = " %20.6f f702
* f703 = all_OH; expected 145331001.56
quietly summarize value if role == "ALL_OH"
scalar f703 = r(sum)
display "all_OH = " %20.6f f703
* f704 = months_OH; expected 12.0
quietly summarize value if role == "ALL_OH"
scalar f704 = r(N)
display "months_OH = " %20.6f f704
* f705 = COW_OH; expected 35748048.92
quietly summarize value if role == "COW_OH"
scalar f705 = r(sum)
display "COW_OH = " %20.6f f705
* f706 = COW_share_OH; expected 24.59767601975921
scalar f706 = f705/f703*100
display "COW_share_OH = " %20.6f f706
* f707 = NG_OH; expected 78784995.79
quietly summarize value if role == "NG_OH"
scalar f707 = r(sum)
display "NG_OH = " %20.6f f707
* f708 = NG_share_OH; expected 54.21072926238217
scalar f708 = f707/f703*100
display "NG_share_OH = " %20.6f f708
* f709 = NUC_OH; expected 17141858.0
quietly summarize value if role == "NUC_OH"
scalar f709 = r(sum)
display "NUC_OH = " %20.6f f709
* f710 = NUC_share_OH; expected 11.795045665410193
scalar f710 = f709/f703*100
display "NUC_share_OH = " %20.6f f710
* f711 = HYC_OH; expected 482809.94
quietly summarize value if role == "HYC_OH"
scalar f711 = r(sum)
display "HYC_OH = " %20.6f f711
* f712 = HYC_share_OH; expected 0.3322140044570405
scalar f712 = f711/f703*100
display "HYC_share_OH = " %20.6f f712
* f713 = WND_OH; expected 2949851.52
quietly summarize value if role == "WND_OH"
scalar f713 = r(sum)
display "WND_OH = " %20.6f f713
* f714 = WND_share_OH; expected 2.0297469145164815
scalar f714 = f713/f703*100
display "WND_share_OH = " %20.6f f714
* f715 = SUN_OH; expected 8020414.99
quietly summarize value if role == "SUN_OH"
scalar f715 = r(sum)
display "SUN_OH = " %20.6f f715
* f716 = SUN_share_OH; expected 5.518722711539813
scalar f716 = f715/f703*100
display "SUN_share_OH = " %20.6f f716
* f717 = PET_OH; expected 1162109.74
quietly summarize value if role == "PET_OH"
scalar f717 = r(sum)
display "PET_OH = " %20.6f f717
* f718 = PET_share_OH; expected 0.7996296230850802
scalar f718 = f717/f703*100
display "PET_share_OH = " %20.6f f718
* f719 = BIO_OH; expected 286468.35
quietly summarize value if role == "BIO_OH"
scalar f719 = r(sum)
display "BIO_OH = " %20.6f f719
* f720 = BIO_share_OH; expected 0.1971144125651204
scalar f720 = f719/f703*100
display "BIO_share_OH = " %20.6f f720
* f721 = OOG_OH; expected 756306.4
quietly summarize value if role == "OOG_OH"
scalar f721 = r(sum)
display "OOG_OH = " %20.6f f721
* f722 = OOG_share_OH; expected 0.520402661429233
scalar f722 = f721/f703*100
display "OOG_share_OH = " %20.6f f722
* f723 = OTH_OH; expected -1925.5
quietly summarize value if role == "OTH_OH"
scalar f723 = r(sum)
display "OTH_OH = " %20.6f f723
* f724 = OTH_share_OH; expected -0.0013249065783153336
scalar f724 = f723/f703*100
display "OTH_share_OH = " %20.6f f724
* f725 = all_OK; expected 89894620.03
quietly summarize value if role == "ALL_OK"
scalar f725 = r(sum)
display "all_OK = " %20.6f f725
* f726 = months_OK; expected 12.0
quietly summarize value if role == "ALL_OK"
scalar f726 = r(N)
display "months_OK = " %20.6f f726
* f727 = COW_OK; expected 9414089.06
quietly summarize value if role == "COW_OK"
scalar f727 = r(sum)
display "COW_OK = " %20.6f f727
* f728 = COW_share_OK; expected 10.472360923110074
scalar f728 = f727/f725*100
display "COW_share_OK = " %20.6f f728
* f729 = NG_OK; expected 39725100.49
quietly summarize value if role == "NG_OK"
scalar f729 = r(sum)
display "NG_OK = " %20.6f f729
* f730 = NG_share_OK; expected 44.19074297966083
scalar f730 = f729/f725*100
display "NG_share_OK = " %20.6f f730
* f731 = HYC_OK; expected 2455645.0
quietly summarize value if role == "HYC_OK"
scalar f731 = r(sum)
display "HYC_OK = " %20.6f f731
* f732 = HYC_share_OK; expected 2.7316929524597713
scalar f732 = f731/f725*100
display "HYC_share_OK = " %20.6f f732
* f733 = WND_OK; expected 37273075.77
quietly summarize value if role == "WND_OK"
scalar f733 = r(sum)
display "WND_OK = " %20.6f f733
* f734 = WND_share_OK; expected 41.46307727599392
scalar f734 = f733/f725*100
display "WND_share_OK = " %20.6f f734
* f735 = SUN_OK; expected 712388.0
quietly summarize value if role == "SUN_OK"
scalar f735 = r(sum)
display "SUN_OK = " %20.6f f735
* f736 = SUN_share_OK; expected 0.792470116412149
scalar f736 = f735/f725*100
display "SUN_share_OK = " %20.6f f736
* f737 = PET_OK; expected 34911.71
quietly summarize value if role == "PET_OK"
scalar f737 = r(sum)
display "PET_OK = " %20.6f f737
* f738 = PET_share_OK; expected 0.038836261823398464
scalar f738 = f737/f725*100
display "PET_share_OK = " %20.6f f738
* f739 = BIO_OK; expected 314742.22
quietly summarize value if role == "BIO_OK"
scalar f739 = r(sum)
display "BIO_OK = " %20.6f f739
* f740 = BIO_share_OK; expected 0.3501235334160853
scalar f740 = f739/f725*100
display "BIO_share_OK = " %20.6f f740
* f741 = OTH_OK; expected -1580.19
quietly summarize value if role == "OTH_OK"
scalar f741 = r(sum)
display "OTH_OK = " %20.6f f741
* f742 = OTH_share_OK; expected -0.0017578248837056684
scalar f742 = f741/f725*100
display "OTH_share_OK = " %20.6f f742
* f743 = HPS_OK; expected -33752.0
quietly summarize value if role == "HPS_OK"
scalar f743 = r(sum)
display "HPS_OK = " %20.6f f743
* f744 = HPS_share_OK; expected -0.03754618462009867
scalar f744 = f743/f725*100
display "HPS_share_OK = " %20.6f f744
* f745 = all_OR; expected 64282545.17
quietly summarize value if role == "ALL_OR"
scalar f745 = r(sum)
display "all_OR = " %20.6f f745
* f746 = months_OR; expected 12.0
quietly summarize value if role == "ALL_OR"
scalar f746 = r(N)
display "months_OR = " %20.6f f746
* f747 = NG_OR; expected 22903801.83
quietly summarize value if role == "NG_OR"
scalar f747 = r(sum)
display "NG_OR = " %20.6f f747
* f748 = NG_share_OR; expected 35.62989263948585
scalar f748 = f747/f745*100
display "NG_share_OR = " %20.6f f748
* f749 = HYC_OR; expected 28706260.0
quietly summarize value if role == "HYC_OR"
scalar f749 = r(sum)
display "HYC_OR = " %20.6f f749
* f750 = HYC_share_OR; expected 44.656383663845524
scalar f750 = f749/f745*100
display "HYC_share_OR = " %20.6f f750
* f751 = WND_OR; expected 8965309.43
quietly summarize value if role == "WND_OR"
scalar f751 = r(sum)
display "WND_OR = " %20.6f f751
* f752 = WND_share_OR; expected 13.946724427744059
scalar f752 = f751/f745*100
display "WND_share_OR = " %20.6f f752
* f753 = SUN_OR; expected 2682349.38
quietly summarize value if role == "SUN_OR"
scalar f753 = r(sum)
display "SUN_OR = " %20.6f f753
* f754 = SUN_share_OR; expected 4.172749185500241
scalar f754 = f753/f745*100
display "SUN_share_OR = " %20.6f f754
* f755 = PET_OR; expected 156.8
quietly summarize value if role == "PET_OR"
scalar f755 = r(sum)
display "PET_OR = " %20.6f f755
* f756 = PET_share_OR; expected 0.00024392313587666867
scalar f756 = f755/f745*100
display "PET_share_OR = " %20.6f f756
* f757 = BIO_OR; expected 942046.76
quietly summarize value if role == "BIO_OR"
scalar f757 = r(sum)
display "BIO_OR = " %20.6f f757
* f758 = BIO_share_OR; expected 1.4654783153166802
scalar f758 = f757/f745*100
display "BIO_share_OR = " %20.6f f758
* f759 = GEO_OR; expected 152267.0
quietly summarize value if role == "GEO_OR"
scalar f759 = r(sum)
display "GEO_OR = " %20.6f f759
* f760 = GEO_share_OR; expected 0.23687145491411163
scalar f760 = f759/f745*100
display "GEO_share_OR = " %20.6f f760
* f761 = OTH_OR; expected -69646.0
quietly summarize value if role == "OTH_OR"
scalar f761 = r(sum)
display "OTH_OR = " %20.6f f761
* f762 = OTH_share_OR; expected -0.10834356327338306
scalar f762 = f761/f745*100
display "OTH_share_OR = " %20.6f f762
* f763 = all_PA; expected 245720750.91
quietly summarize value if role == "ALL_PA"
scalar f763 = r(sum)
display "all_PA = " %20.6f f763
* f764 = months_PA; expected 12.0
quietly summarize value if role == "ALL_PA"
scalar f764 = r(N)
display "months_PA = " %20.6f f764
* f765 = COW_PA; expected 17283134.3
quietly summarize value if role == "COW_PA"
scalar f765 = r(sum)
display "COW_PA = " %20.6f f765
* f766 = COW_share_PA; expected 7.033648658484804
scalar f766 = f765/f763*100
display "COW_share_PA = " %20.6f f766
* f767 = NG_PA; expected 143124187.87
quietly summarize value if role == "NG_PA"
scalar f767 = r(sum)
display "NG_PA = " %20.6f f767
* f768 = NG_share_PA; expected 58.24668341601399
scalar f768 = f767/f763*100
display "NG_share_PA = " %20.6f f768
* f769 = NUC_PA; expected 75049210.0
quietly summarize value if role == "NUC_PA"
scalar f769 = r(sum)
display "NUC_PA = " %20.6f f769
* f770 = NUC_share_PA; expected 30.542479510608462
scalar f770 = f769/f763*100
display "NUC_share_PA = " %20.6f f770
* f771 = HYC_PA; expected 2532698.0
quietly summarize value if role == "HYC_PA"
scalar f771 = r(sum)
display "HYC_PA = " %20.6f f771
* f772 = HYC_share_PA; expected 1.0307220658493144
scalar f772 = f771/f763*100
display "HYC_share_PA = " %20.6f f772
* f773 = WND_PA; expected 3852325.2199999997
quietly summarize value if role == "WND_PA"
scalar f773 = r(sum)
display "WND_PA = " %20.6f f773
* f774 = WND_share_PA; expected 1.56776552478101
scalar f774 = f773/f763*100
display "WND_share_PA = " %20.6f f774
* f775 = SUN_PA; expected 1669135.37
quietly summarize value if role == "SUN_PA"
scalar f775 = r(sum)
display "SUN_PA = " %20.6f f775
* f776 = SUN_share_PA; expected 0.6792814053426662
scalar f776 = f775/f763*100
display "SUN_share_PA = " %20.6f f776
* f777 = PET_PA; expected 294323.85
quietly summarize value if role == "PET_PA"
scalar f777 = r(sum)
display "PET_PA = " %20.6f f777
* f778 = PET_share_PA; expected 0.11977981058172893
scalar f778 = f777/f763*100
display "PET_share_PA = " %20.6f f778
* f779 = BIO_PA; expected 1447489.63
quietly summarize value if role == "BIO_PA"
scalar f779 = r(sum)
display "BIO_PA = " %20.6f f779
* f780 = BIO_share_PA; expected 0.5890791171032076
scalar f780 = f779/f763*100
display "BIO_share_PA = " %20.6f f780
* f781 = OOG_PA; expected 588154.66
quietly summarize value if role == "OOG_PA"
scalar f781 = r(sum)
display "OOG_PA = " %20.6f f781
* f782 = OOG_share_PA; expected 0.23935897062898978
scalar f782 = f781/f763*100
display "OOG_share_PA = " %20.6f f782
* f783 = OTH_PA; expected 824037.11
quietly summarize value if role == "OTH_PA"
scalar f783 = r(sum)
display "OTH_PA = " %20.6f f783
* f784 = OTH_share_PA; expected 0.33535511630510184
scalar f784 = f783/f763*100
display "OTH_share_PA = " %20.6f f784
* f785 = HPS_PA; expected -943945.0
quietly summarize value if role == "HPS_PA"
scalar f785 = r(sum)
display "HPS_PA = " %20.6f f785
* f786 = HPS_share_PA; expected -0.38415355500266163
scalar f786 = f785/f763*100
display "HPS_share_PA = " %20.6f f786
* f787 = all_RI; expected 9812010.14
quietly summarize value if role == "ALL_RI"
scalar f787 = r(sum)
display "all_RI = " %20.6f f787
* f788 = months_RI; expected 12.0
quietly summarize value if role == "ALL_RI"
scalar f788 = r(N)
display "months_RI = " %20.6f f788
* f789 = COW_RI; expected 0.0
quietly summarize value if role == "COW_RI"
scalar f789 = r(sum)
display "COW_RI = " %20.6f f789
* f790 = COW_share_RI; expected 0.0
scalar f790 = f789/f787*100
display "COW_share_RI = " %20.6f f790
* f791 = NG_RI; expected 8660019.55
quietly summarize value if role == "NG_RI"
scalar f791 = r(sum)
display "NG_RI = " %20.6f f791
* f792 = NG_share_RI; expected 88.25938239399332
scalar f792 = f791/f787*100
display "NG_share_RI = " %20.6f f792
* f793 = WND_RI; expected 192498.0
quietly summarize value if role == "WND_RI"
scalar f793 = r(sum)
display "WND_RI = " %20.6f f793
* f794 = WND_share_RI; expected 1.9618609974245298
scalar f794 = f793/f787*100
display "WND_share_RI = " %20.6f f794
* f795 = SUN_RI; expected 695271.28
quietly summarize value if role == "SUN_RI"
scalar f795 = r(sum)
display "SUN_RI = " %20.6f f795
* f796 = SUN_share_RI; expected 7.085920928328759
scalar f796 = f795/f787*100
display "SUN_share_RI = " %20.6f f796
* f797 = PET_RI; expected 68930.32
quietly summarize value if role == "PET_RI"
scalar f797 = r(sum)
display "PET_RI = " %20.6f f797
* f798 = PET_share_RI; expected 0.70250966944068
scalar f798 = f797/f787*100
display "PET_share_RI = " %20.6f f798
* f799 = BIO_RI; expected 185302.6
quietly summarize value if role == "BIO_RI"
scalar f799 = r(sum)
display "BIO_RI = " %20.6f f799
* f800 = BIO_share_RI; expected 1.8885284193153107
scalar f800 = f799/f787*100
display "BIO_share_RI = " %20.6f f800
* f801 = OTH_RI; expected -336.0
quietly summarize value if role == "OTH_RI"
scalar f801 = r(sum)
display "OTH_RI = " %20.6f f801
* f802 = OTH_share_RI; expected -0.003424374773424357
scalar f802 = f801/f787*100
display "OTH_share_RI = " %20.6f f802
* f803 = all_SC; expected 103942989.53999999
quietly summarize value if role == "ALL_SC"
scalar f803 = r(sum)
display "all_SC = " %20.6f f803
* f804 = months_SC; expected 12.0
quietly summarize value if role == "ALL_SC"
scalar f804 = r(N)
display "months_SC = " %20.6f f804
* f805 = COW_SC; expected 18177808.0
quietly summarize value if role == "COW_SC"
scalar f805 = r(sum)
display "COW_SC = " %20.6f f805
* f806 = COW_share_SC; expected 17.488248202640644
scalar f806 = f805/f803*100
display "COW_share_SC = " %20.6f f806
* f807 = NG_SC; expected 22658666.57
quietly summarize value if role == "NG_SC"
scalar f807 = r(sum)
display "NG_SC = " %20.6f f807
* f808 = NG_share_SC; expected 21.799129186370333
scalar f808 = f807/f803*100
display "NG_share_SC = " %20.6f f808
* f809 = NUC_SC; expected 56670524.0
quietly summarize value if role == "NUC_SC"
scalar f809 = r(sum)
display "NUC_SC = " %20.6f f809
* f810 = NUC_share_SC; expected 54.52077552396325
scalar f810 = f809/f803*100
display "NUC_share_SC = " %20.6f f810
* f811 = HYC_SC; expected 1782578.6
quietly summarize value if role == "HYC_SC"
scalar f811 = r(sum)
display "HYC_SC = " %20.6f f811
* f812 = HYC_share_SC; expected 1.7149579859967536
scalar f812 = f811/f803*100
display "HYC_share_SC = " %20.6f f812
* f813 = SUN_SC; expected 3226354.14
quietly summarize value if role == "SUN_SC"
scalar f813 = r(sum)
display "SUN_SC = " %20.6f f813
* f814 = SUN_share_SC; expected 3.1039651199934117
scalar f814 = f813/f803*100
display "SUN_share_SC = " %20.6f f814
* f815 = PET_SC; expected 115989.15
quietly summarize value if role == "PET_SC"
scalar f815 = r(sum)
display "PET_SC = " %20.6f f815
* f816 = PET_share_SC; expected 0.11158919953458173
scalar f816 = f815/f803*100
display "PET_share_SC = " %20.6f f816
* f817 = BIO_SC; expected 1589179.67
quietly summarize value if role == "BIO_SC"
scalar f817 = r(sum)
display "BIO_SC = " %20.6f f817
* f818 = BIO_share_SC; expected 1.5288954811025923
scalar f818 = f817/f803*100
display "BIO_share_SC = " %20.6f f818
* f819 = OTH_SC; expected 5227.44
quietly summarize value if role == "OTH_SC"
scalar f819 = r(sum)
display "OTH_SC = " %20.6f f819
* f820 = OTH_share_SC; expected 0.005029141477586946
scalar f820 = f819/f803*100
display "OTH_share_SC = " %20.6f f820
* f821 = HPS_SC; expected -283338.0
quietly summarize value if role == "HPS_SC"
scalar f821 = r(sum)
display "HPS_SC = " %20.6f f821
* f822 = HPS_share_SC; expected -0.2725898122171713
scalar f822 = f821/f803*100
display "HPS_share_SC = " %20.6f f822
* f823 = all_SD; expected 21865727.34
quietly summarize value if role == "ALL_SD"
scalar f823 = r(sum)
display "all_SD = " %20.6f f823
* f824 = months_SD; expected 12.0
quietly summarize value if role == "ALL_SD"
scalar f824 = r(N)
display "months_SD = " %20.6f f824
* f825 = COW_SD; expected 2026132.86
quietly summarize value if role == "COW_SD"
scalar f825 = r(sum)
display "COW_SD = " %20.6f f825
* f826 = COW_share_SD; expected 9.266249544297118
scalar f826 = f825/f823*100
display "COW_share_SD = " %20.6f f826
* f827 = NG_SD; expected 2440585.2800000003
quietly summarize value if role == "NG_SD"
scalar f827 = r(sum)
display "NG_SD = " %20.6f f827
* f828 = NG_share_SD; expected 11.161692643698721
scalar f828 = f827/f823*100
display "NG_share_SD = " %20.6f f828
* f829 = HYC_SD; expected 4194374.0
quietly summarize value if role == "HYC_SD"
scalar f829 = r(sum)
display "HYC_SD = " %20.6f f829
* f830 = HYC_share_SD; expected 19.182412433758994
scalar f830 = f829/f823*100
display "HYC_share_SD = " %20.6f f830
* f831 = WND_SD; expected 12727932.0
quietly summarize value if role == "WND_SD"
scalar f831 = r(sum)
display "WND_SD = " %20.6f f831
* f832 = WND_share_SD; expected 58.209506604046034
scalar f832 = f831/f823*100
display "WND_share_SD = " %20.6f f832
* f833 = SUN_SD; expected 448846.0
quietly summarize value if role == "SUN_SD"
scalar f833 = r(sum)
display "SUN_SD = " %20.6f f833
* f834 = SUN_share_SD; expected 2.0527375697167183
scalar f834 = f833/f823*100
display "SUN_share_SD = " %20.6f f834
* f835 = PET_SD; expected 7398.13
quietly summarize value if role == "PET_SD"
scalar f835 = r(sum)
display "PET_SD = " %20.6f f835
* f836 = PET_share_SD; expected 0.03383436500859614
scalar f836 = f835/f823*100
display "PET_share_SD = " %20.6f f836
* f837 = BIO_SD; expected 20459.09
quietly summarize value if role == "BIO_SD"
scalar f837 = r(sum)
display "BIO_SD = " %20.6f f837
* f838 = BIO_share_SD; expected 0.09356693094115935
scalar f838 = f837/f823*100
display "BIO_share_SD = " %20.6f f838
* f839 = OOG_SD; expected 0.0
quietly summarize value if role == "OOG_SD"
scalar f839 = r(sum)
display "OOG_SD = " %20.6f f839
* f840 = OOG_share_SD; expected 0.0
scalar f840 = f839/f823*100
display "OOG_share_SD = " %20.6f f840
* f841 = OTH_SD; expected 0.0
quietly summarize value if role == "OTH_SD"
scalar f841 = r(sum)
display "OTH_SD = " %20.6f f841
* f842 = OTH_share_SD; expected 0.0
scalar f842 = f841/f823*100
display "OTH_share_SD = " %20.6f f842
* f843 = all_TN; expected 75446353.13
quietly summarize value if role == "ALL_TN"
scalar f843 = r(sum)
display "all_TN = " %20.6f f843
* f844 = months_TN; expected 12.0
quietly summarize value if role == "ALL_TN"
scalar f844 = r(N)
display "months_TN = " %20.6f f844
* f845 = COW_TN; expected 18019353.87
quietly summarize value if role == "COW_TN"
scalar f845 = r(sum)
display "COW_TN = " %20.6f f845
* f846 = COW_share_TN; expected 23.88366451450773
scalar f846 = f845/f843*100
display "COW_share_TN = " %20.6f f846
* f847 = NG_TN; expected 17903134.01
quietly summarize value if role == "NG_TN"
scalar f847 = r(sum)
display "NG_TN = " %20.6f f847
* f848 = NG_share_TN; expected 23.729621469113948
scalar f848 = f847/f843*100
display "NG_share_TN = " %20.6f f848
* f849 = NUC_TN; expected 29333225.0
quietly summarize value if role == "NUC_TN"
scalar f849 = r(sum)
display "NUC_TN = " %20.6f f849
* f850 = NUC_share_TN; expected 38.87957970540544
scalar f850 = f849/f843*100
display "NUC_share_TN = " %20.6f f850
* f851 = HYC_TN; expected 8839988.0
quietly summarize value if role == "HYC_TN"
scalar f851 = r(sum)
display "HYC_TN = " %20.6f f851
* f852 = HYC_share_TN; expected 11.716918887740016
scalar f852 = f851/f843*100
display "HYC_share_TN = " %20.6f f852
* f853 = WND_TN; expected 0.0
quietly summarize value if role == "WND_TN"
scalar f853 = r(sum)
display "WND_TN = " %20.6f f853
* f854 = WND_share_TN; expected 0.0
scalar f854 = f853/f843*100
display "WND_share_TN = " %20.6f f854
* f855 = SUN_TN; expected 1274854.0
quietly summarize value if role == "SUN_TN"
scalar f855 = r(sum)
display "SUN_TN = " %20.6f f855
* f856 = SUN_share_TN; expected 1.6897490032464875
scalar f856 = f855/f843*100
display "SUN_share_TN = " %20.6f f856
* f857 = PET_TN; expected 109459.78
quietly summarize value if role == "PET_TN"
scalar f857 = r(sum)
display "PET_TN = " %20.6f f857
* f858 = PET_share_TN; expected 0.14508293039875922
scalar f858 = f857/f843*100
display "PET_share_TN = " %20.6f f858
* f859 = BIO_TN; expected 475806.03
quietly summarize value if role == "BIO_TN"
scalar f859 = r(sum)
display "BIO_TN = " %20.6f f859
* f860 = BIO_share_TN; expected 0.6306547768851714
scalar f860 = f859/f843*100
display "BIO_share_TN = " %20.6f f860
* f861 = OOG_TN; expected 10287.74
quietly summarize value if role == "OOG_TN"
scalar f861 = r(sum)
display "OOG_TN = " %20.6f f861
* f862 = OOG_share_TN; expected 0.013635834700019781
scalar f862 = f861/f843*100
display "OOG_share_TN = " %20.6f f862
* f863 = OTH_TN; expected 209.57
quietly summarize value if role == "OTH_TN"
scalar f863 = r(sum)
display "OTH_TN = " %20.6f f863
* f864 = OTH_share_TN; expected 0.0002777735321929934
scalar f864 = f863/f843*100
display "OTH_share_TN = " %20.6f f864
* f865 = HPS_TN; expected -537505.0
quietly summarize value if role == "HPS_TN"
scalar f865 = r(sum)
display "HPS_TN = " %20.6f f865
* f866 = HPS_share_TN; expected -0.7124333751080542
scalar f866 = f865/f843*100
display "HPS_share_TN = " %20.6f f866
* f867 = all_TX; expected 600981979.53
quietly summarize value if role == "ALL_TX"
scalar f867 = r(sum)
display "all_TX = " %20.6f f867
* f868 = months_TX; expected 12.0
quietly summarize value if role == "ALL_TX"
scalar f868 = r(N)
display "months_TX = " %20.6f f868
* f869 = COW_TX; expected 68889079.05
quietly summarize value if role == "COW_TX"
scalar f869 = r(sum)
display "COW_TX = " %20.6f f869
* f870 = COW_share_TX; expected 11.462752860555808
scalar f870 = f869/f867*100
display "COW_share_TX = " %20.6f f870
* f871 = NG_TX; expected 290245569.47
quietly summarize value if role == "NG_TX"
scalar f871 = r(sum)
display "NG_TX = " %20.6f f871
* f872 = NG_share_TX; expected 48.29522004919142
scalar f872 = f871/f867*100
display "NG_share_TX = " %20.6f f872
* f873 = NUC_TX; expected 41840814.0
quietly summarize value if role == "NUC_TX"
scalar f873 = r(sum)
display "NUC_TX = " %20.6f f873
* f874 = NUC_share_TX; expected 6.962074642025332
scalar f874 = f873/f867*100
display "NUC_share_TX = " %20.6f f874
* f875 = HYC_TX; expected 884889.0
quietly summarize value if role == "HYC_TX"
scalar f875 = r(sum)
display "HYC_TX = " %20.6f f875
* f876 = HYC_share_TX; expected 0.1472405213700468
scalar f876 = f875/f867*100
display "HYC_share_TX = " %20.6f f876
* f877 = WND_TX; expected 130135820.25
quietly summarize value if role == "WND_TX"
scalar f877 = r(sum)
display "WND_TX = " %20.6f f877
* f878 = WND_share_TX; expected 21.65386395641566
scalar f878 = f877/f867*100
display "WND_share_TX = " %20.6f f878
* f879 = SUN_TX; expected 66058270.199999996
quietly summarize value if role == "SUN_TX"
scalar f879 = r(sum)
display "SUN_TX = " %20.6f f879
* f880 = SUN_share_TX; expected 10.99172228952041
scalar f880 = f879/f867*100
display "SUN_share_TX = " %20.6f f880
* f881 = PET_TX; expected 244673.22999999998
quietly summarize value if role == "PET_TX"
scalar f881 = r(sum)
display "PET_TX = " %20.6f f881
* f882 = PET_share_TX; expected 0.04071224068837264
scalar f882 = f881/f867*100
display "PET_share_TX = " %20.6f f882
* f883 = BIO_TX; expected 1038180.4199999999
quietly summarize value if role == "BIO_TX"
scalar f883 = r(sum)
display "BIO_TX = " %20.6f f883
* f884 = BIO_share_TX; expected 0.1727473460704949
scalar f884 = f883/f867*100
display "BIO_share_TX = " %20.6f f884
* f885 = OOG_TX; expected 2361840.94
quietly summarize value if role == "OOG_TX"
scalar f885 = r(sum)
display "OOG_TX = " %20.6f f885
* f886 = OOG_share_TX; expected 0.39299696504162834
scalar f886 = f885/f867*100
display "OOG_share_TX = " %20.6f f886
* f887 = OTH_TX; expected -717157.01
quietly summarize value if role == "OTH_TX"
scalar f887 = r(sum)
display "OTH_TX = " %20.6f f887
* f888 = OTH_share_TX; expected -0.11933086755127918
scalar f888 = f887/f867*100
display "OTH_share_TX = " %20.6f f888
* f889 = all_UT; expected 38144054.78
quietly summarize value if role == "ALL_UT"
scalar f889 = r(sum)
display "all_UT = " %20.6f f889
* f890 = months_UT; expected 12.0
quietly summarize value if role == "ALL_UT"
scalar f890 = r(N)
display "months_UT = " %20.6f f890
* f891 = COW_UT; expected 18006776.3
quietly summarize value if role == "COW_UT"
scalar f891 = r(sum)
display "COW_UT = " %20.6f f891
* f892 = COW_share_UT; expected 47.20729456754414
scalar f892 = f891/f889*100
display "COW_share_UT = " %20.6f f892
* f893 = NG_UT; expected 11518608.74
quietly summarize value if role == "NG_UT"
scalar f893 = r(sum)
display "NG_UT = " %20.6f f893
* f894 = NG_share_UT; expected 30.197651525079944
scalar f894 = f893/f889*100
display "NG_share_UT = " %20.6f f894
* f895 = HYC_UT; expected 527509.4400000001
quietly summarize value if role == "HYC_UT"
scalar f895 = r(sum)
display "HYC_UT = " %20.6f f895
* f896 = HYC_share_UT; expected 1.382940128002826
scalar f896 = f895/f889*100
display "HYC_share_UT = " %20.6f f896
* f897 = WND_UT; expected 793706.0
quietly summarize value if role == "WND_UT"
scalar f897 = r(sum)
display "WND_UT = " %20.6f f897
* f898 = WND_share_UT; expected 2.0808118187166675
scalar f898 = f897/f889*100
display "WND_share_UT = " %20.6f f898
* f899 = SUN_UT; expected 6619357.6
quietly summarize value if role == "SUN_UT"
scalar f899 = r(sum)
display "SUN_UT = " %20.6f f899
* f900 = SUN_share_UT; expected 17.353576168495632
scalar f900 = f899/f889*100
display "SUN_share_UT = " %20.6f f900
* f901 = PET_UT; expected 31072.87
quietly summarize value if role == "PET_UT"
scalar f901 = r(sum)
display "PET_UT = " %20.6f f901
* f902 = PET_share_UT; expected 0.0814618953837398
scalar f902 = f901/f889*100
display "PET_share_UT = " %20.6f f902
* f903 = BIO_UT; expected 47822.99
quietly summarize value if role == "BIO_UT"
scalar f903 = r(sum)
display "BIO_UT = " %20.6f f903
* f904 = BIO_share_UT; expected 0.12537468886258768
scalar f904 = f903/f889*100
display "BIO_share_UT = " %20.6f f904
* f905 = GEO_UT; expected 469680.0
quietly summarize value if role == "GEO_UT"
scalar f905 = r(sum)
display "GEO_UT = " %20.6f f905
* f906 = GEO_share_UT; expected 1.2313321242561408
scalar f906 = f905/f889*100
display "GEO_share_UT = " %20.6f f906
* f907 = OOG_UT; expected 2104.85
quietly summarize value if role == "OOG_UT"
scalar f907 = r(sum)
display "OOG_UT = " %20.6f f907
* f908 = OOG_share_UT; expected 0.005518160070134001
scalar f908 = f907/f889*100
display "OOG_share_UT = " %20.6f f908
* f909 = OTH_UT; expected 127416.01
quietly summarize value if role == "OTH_UT"
scalar f909 = r(sum)
display "OTH_UT = " %20.6f f909
* f910 = OTH_share_UT; expected 0.3340389760209966
scalar f910 = f909/f889*100
display "OTH_share_UT = " %20.6f f910
* f911 = all_VA; expected 106388642.5
quietly summarize value if role == "ALL_VA"
scalar f911 = r(sum)
display "all_VA = " %20.6f f911
* f912 = months_VA; expected 12.0
quietly summarize value if role == "ALL_VA"
scalar f912 = r(N)
display "months_VA = " %20.6f f912
* f913 = COW_VA; expected 3606931.08
quietly summarize value if role == "COW_VA"
scalar f913 = r(sum)
display "COW_VA = " %20.6f f913
* f914 = COW_share_VA; expected 3.390334715474916
scalar f914 = f913/f911*100
display "COW_share_VA = " %20.6f f914
* f915 = NG_VA; expected 61597184.97
quietly summarize value if role == "NG_VA"
scalar f915 = r(sum)
display "NG_VA = " %20.6f f915
* f916 = NG_share_VA; expected 57.89827139677997
scalar f916 = f915/f911*100
display "NG_share_VA = " %20.6f f916
* f917 = NUC_VA; expected 28214205.0
quietly summarize value if role == "NUC_VA"
scalar f917 = r(sum)
display "NUC_VA = " %20.6f f917
* f918 = NUC_share_VA; expected 26.519940791612225
scalar f918 = f917/f911*100
display "NUC_share_VA = " %20.6f f918
* f919 = HYC_VA; expected 1035572.37
quietly summarize value if role == "HYC_VA"
scalar f919 = r(sum)
display "HYC_VA = " %20.6f f919
* f920 = HYC_share_VA; expected 0.973386205205128
scalar f920 = f919/f911*100
display "HYC_share_VA = " %20.6f f920
* f921 = WND_VA; expected 49933.0
quietly summarize value if role == "WND_VA"
scalar f921 = r(sum)
display "WND_VA = " %20.6f f921
* f922 = WND_share_VA; expected 0.046934521229557
scalar f922 = f921/f911*100
display "WND_share_VA = " %20.6f f922
* f923 = SUN_VA; expected 8875448.5
quietly summarize value if role == "SUN_VA"
scalar f923 = r(sum)
display "SUN_VA = " %20.6f f923
* f924 = SUN_share_VA; expected 8.342477440672297
scalar f924 = f923/f911*100
display "SUN_share_VA = " %20.6f f924
* f925 = PET_VA; expected 644514.9
quietly summarize value if role == "PET_VA"
scalar f925 = r(sum)
display "PET_VA = " %20.6f f925
* f926 = PET_share_VA; expected 0.6058117528851823
scalar f926 = f925/f911*100
display "PET_share_VA = " %20.6f f926
* f927 = BIO_VA; expected 3382190.91
quietly summarize value if role == "BIO_VA"
scalar f927 = r(sum)
display "BIO_VA = " %20.6f f927
* f928 = BIO_share_VA; expected 3.1790902022271785
scalar f928 = f927/f911*100
display "BIO_share_VA = " %20.6f f928
* f929 = OTH_VA; expected 463445.77999999997
quietly summarize value if role == "OTH_VA"
scalar f929 = r(sum)
display "OTH_VA = " %20.6f f929
* f930 = OTH_share_VA; expected 0.4356158412304208
scalar f930 = f929/f911*100
display "OTH_share_VA = " %20.6f f930
* f931 = HPS_VA; expected -1480784.0
quietly summarize value if role == "HPS_VA"
scalar f931 = r(sum)
display "HPS_VA = " %20.6f f931
* f932 = HPS_share_VA; expected -1.391862857917376
scalar f932 = f931/f911*100
display "HPS_share_VA = " %20.6f f932
* f933 = all_VT; expected 2033030.3699999999
quietly summarize value if role == "ALL_VT"
scalar f933 = r(sum)
display "all_VT = " %20.6f f933
* f934 = months_VT; expected 12.0
quietly summarize value if role == "ALL_VT"
scalar f934 = r(N)
display "months_VT = " %20.6f f934
* f935 = NG_VT; expected 1093.8
quietly summarize value if role == "NG_VT"
scalar f935 = r(sum)
display "NG_VT = " %20.6f f935
* f936 = NG_share_VT; expected 0.053801458952135575
scalar f936 = f935/f933*100
display "NG_share_VT = " %20.6f f936
* f937 = HYC_VT; expected 1010947.0
quietly summarize value if role == "HYC_VT"
scalar f937 = r(sum)
display "HYC_VT = " %20.6f f937
* f938 = HYC_share_VT; expected 49.72611402750467
scalar f938 = f937/f933*100
display "HYC_share_VT = " %20.6f f938
* f939 = WND_VT; expected 384315.0
quietly summarize value if role == "WND_VT"
scalar f939 = r(sum)
display "WND_VT = " %20.6f f939
* f940 = WND_share_VT; expected 18.903554303519826
scalar f940 = f939/f933*100
display "WND_share_VT = " %20.6f f940
* f941 = SUN_VT; expected 209335.11
quietly summarize value if role == "SUN_VT"
scalar f941 = r(sum)
display "SUN_VT = " %20.6f f941
* f942 = SUN_share_VT; expected 10.296703536209348
scalar f942 = f941/f933*100
display "SUN_share_VT = " %20.6f f942
* f943 = PET_VT; expected 3891.38
quietly summarize value if role == "PET_VT"
scalar f943 = r(sum)
display "PET_VT = " %20.6f f943
* f944 = PET_share_VT; expected 0.19140786372020602
scalar f944 = f943/f933*100
display "PET_share_VT = " %20.6f f944
* f945 = BIO_VT; expected 425047.09
quietly summarize value if role == "BIO_VT"
scalar f945 = r(sum)
display "BIO_VT = " %20.6f f945
* f946 = BIO_share_VT; expected 20.90707036511216
scalar f946 = f945/f933*100
display "BIO_share_VT = " %20.6f f946
* f947 = OTH_VT; expected -1599.0
quietly summarize value if role == "OTH_VT"
scalar f947 = r(sum)
display "OTH_VT = " %20.6f f947
* f948 = OTH_share_VT; expected -0.07865106314176705
scalar f948 = f947/f933*100
display "OTH_share_VT = " %20.6f f948
* f949 = all_WA; expected 101670382.0
quietly summarize value if role == "ALL_WA"
scalar f949 = r(sum)
display "all_WA = " %20.6f f949
* f950 = months_WA; expected 12.0
quietly summarize value if role == "ALL_WA"
scalar f950 = r(N)
display "months_WA = " %20.6f f950
* f951 = COW_WA; expected 3160337.9
quietly summarize value if role == "COW_WA"
scalar f951 = r(sum)
display "COW_WA = " %20.6f f951
* f952 = COW_share_WA; expected 3.108415487216326
scalar f952 = f951/f949*100
display "COW_share_WA = " %20.6f f952
* f953 = NG_WA; expected 15978166.25
quietly summarize value if role == "NG_WA"
scalar f953 = r(sum)
display "NG_WA = " %20.6f f953
* f954 = NG_share_WA; expected 15.715654781350189
scalar f954 = f953/f949*100
display "NG_share_WA = " %20.6f f954
* f955 = NUC_WA; expected 7748114.0
quietly summarize value if role == "NUC_WA"
scalar f955 = r(sum)
display "NUC_WA = " %20.6f f955
* f956 = NUC_share_WA; expected 7.620817240560776
scalar f956 = f955/f949*100
display "NUC_share_WA = " %20.6f f956
* f957 = HYC_WA; expected 64661722.05
quietly summarize value if role == "HYC_WA"
scalar f957 = r(sum)
display "HYC_WA = " %20.6f f957
* f958 = HYC_share_WA; expected 63.59936962762666
scalar f958 = f957/f949*100
display "HYC_share_WA = " %20.6f f958
* f959 = WND_WA; expected 8080924.100000001
quietly summarize value if role == "WND_WA"
scalar f959 = r(sum)
display "WND_WA = " %20.6f f959
* f960 = WND_share_WA; expected 7.948159474801619
scalar f960 = f959/f949*100
display "WND_share_WA = " %20.6f f960
* f961 = SUN_WA; expected 628797.17
quietly summarize value if role == "SUN_WA"
scalar f961 = r(sum)
display "SUN_WA = " %20.6f f961
* f962 = SUN_share_WA; expected 0.6184664182731212
scalar f962 = f961/f949*100
display "SUN_share_WA = " %20.6f f962
* f963 = PET_WA; expected 13636.6
quietly summarize value if role == "PET_WA"
scalar f963 = r(sum)
display "PET_WA = " %20.6f f963
* f964 = PET_share_WA; expected 0.013412559028252693
scalar f964 = f963/f949*100
display "PET_share_WA = " %20.6f f964
* f965 = BIO_WA; expected 1068129.56
quietly summarize value if role == "BIO_WA"
scalar f965 = r(sum)
display "BIO_WA = " %20.6f f965
* f966 = BIO_share_WA; expected 1.0505808466422404
scalar f966 = f965/f949*100
display "BIO_share_WA = " %20.6f f966
* f967 = OOG_WA; expected 259524.93
quietly summarize value if role == "OOG_WA"
scalar f967 = r(sum)
display "OOG_WA = " %20.6f f967
* f968 = OOG_share_WA; expected 0.2552610946224241
scalar f968 = f967/f949*100
display "OOG_share_WA = " %20.6f f968
* f969 = OTH_WA; expected 73666.49
quietly summarize value if role == "OTH_WA"
scalar f969 = r(sum)
display "OTH_WA = " %20.6f f969
* f970 = OTH_share_WA; expected 0.07245619476476443
scalar f970 = f969/f949*100
display "OTH_share_WA = " %20.6f f970
* f971 = HPS_WA; expected -2637.0
quietly summarize value if role == "HPS_WA"
scalar f971 = r(sum)
display "HPS_WA = " %20.6f f971
* f972 = HPS_share_WA; expected -0.002593675707837903
scalar f972 = f971/f949*100
display "HPS_share_WA = " %20.6f f972
* f973 = all_WI; expected 66253086.199999996
quietly summarize value if role == "ALL_WI"
scalar f973 = r(sum)
display "all_WI = " %20.6f f973
* f974 = months_WI; expected 12.0
quietly summarize value if role == "ALL_WI"
scalar f974 = r(N)
display "months_WI = " %20.6f f974
* f975 = COW_WI; expected 23317940.02
quietly summarize value if role == "COW_WI"
scalar f975 = r(sum)
display "COW_WI = " %20.6f f975
* f976 = COW_share_WI; expected 35.195251055338765
scalar f976 = f975/f973*100
display "COW_share_WI = " %20.6f f976
* f977 = NG_WI; expected 23653217.61
quietly summarize value if role == "NG_WI"
scalar f977 = r(sum)
display "NG_WI = " %20.6f f977
* f978 = NG_share_WI; expected 35.70130686229074
scalar f978 = f977/f973*100
display "NG_share_WI = " %20.6f f978
* f979 = NUC_WI; expected 10175529.0
quietly summarize value if role == "NUC_WI"
scalar f979 = r(sum)
display "NUC_WI = " %20.6f f979
* f980 = NUC_share_WI; expected 15.35857359049336
scalar f980 = f979/f973*100
display "NUC_share_WI = " %20.6f f980
* f981 = HYC_WI; expected 1898727.0
quietly summarize value if role == "HYC_WI"
scalar f981 = r(sum)
display "HYC_WI = " %20.6f f981
* f982 = HYC_share_WI; expected 2.8658695147698645
scalar f982 = f981/f973*100
display "HYC_share_WI = " %20.6f f982
* f983 = WND_WI; expected 1959761.0
quietly summarize value if role == "WND_WI"
scalar f983 = r(sum)
display "WND_WI = " %20.6f f983
* f984 = WND_share_WI; expected 2.957992015774203
scalar f984 = f983/f973*100
display "WND_share_WI = " %20.6f f984
* f985 = SUN_WI; expected 3987656.05
quietly summarize value if role == "SUN_WI"
scalar f985 = r(sum)
display "SUN_WI = " %20.6f f985
* f986 = SUN_share_WI; expected 6.0188230899347905
scalar f986 = f985/f973*100
display "SUN_share_WI = " %20.6f f986
* f987 = PET_WI; expected 109587.46
quietly summarize value if role == "PET_WI"
scalar f987 = r(sum)
display "PET_WI = " %20.6f f987
* f988 = PET_share_WI; expected 0.16540732860230142
scalar f988 = f987/f973*100
display "PET_share_WI = " %20.6f f988
* f989 = BIO_WI; expected 1126887.84
quietly summarize value if role == "BIO_WI"
scalar f989 = r(sum)
display "BIO_WI = " %20.6f f989
* f990 = BIO_share_WI; expected 1.70088354314278
scalar f990 = f989/f973*100
display "BIO_share_WI = " %20.6f f990
* f991 = OTH_WI; expected 23780.23
quietly summarize value if role == "OTH_WI"
scalar f991 = r(sum)
display "OTH_WI = " %20.6f f991
* f992 = OTH_share_WI; expected 0.03589301474683605
scalar f992 = f991/f973*100
display "OTH_share_WI = " %20.6f f992
* f993 = all_WV; expected 53389455.5
quietly summarize value if role == "ALL_WV"
scalar f993 = r(sum)
display "all_WV = " %20.6f f993
* f994 = months_WV; expected 12.0
quietly summarize value if role == "ALL_WV"
scalar f994 = r(N)
display "months_WV = " %20.6f f994
* f995 = COW_WV; expected 46271672.02
quietly summarize value if role == "COW_WV"
scalar f995 = r(sum)
display "COW_WV = " %20.6f f995
* f996 = COW_share_WV; expected 86.66818491902394
scalar f996 = f995/f993*100
display "COW_share_WV = " %20.6f f996
* f997 = NG_WV; expected 3309943.27
quietly summarize value if role == "NG_WV"
scalar f997 = r(sum)
display "NG_WV = " %20.6f f997
* f998 = NG_share_WV; expected 6.1996198294249325
scalar f998 = f997/f993*100
display "NG_share_WV = " %20.6f f998
* f999 = HYC_WV; expected 1422753.0
quietly summarize value if role == "HYC_WV"
scalar f999 = r(sum)
display "HYC_WV = " %20.6f f999
* f1000 = HYC_share_WV; expected 2.66485767025663
scalar f1000 = f999/f993*100
display "HYC_share_WV = " %20.6f f1000
* f1001 = WND_WV; expected 1991205.0
quietly summarize value if role == "WND_WV"
scalar f1001 = r(sum)
display "WND_WV = " %20.6f f1001
* f1002 = WND_share_WV; expected 3.7295847679135816
scalar f1002 = f1001/f993*100
display "WND_share_WV = " %20.6f f1002
* f1003 = SUN_WV; expected 233429.0
quietly summarize value if role == "SUN_WV"
scalar f1003 = r(sum)
display "SUN_WV = " %20.6f f1003
* f1004 = SUN_share_WV; expected 0.4372192932366579
scalar f1004 = f1003/f993*100
display "SUN_share_WV = " %20.6f f1004
* f1005 = PET_WV; expected 141933.06
quietly summarize value if role == "PET_WV"
scalar f1005 = r(sum)
display "PET_WV = " %20.6f f1005
* f1006 = PET_share_WV; expected 0.26584474157073956
scalar f1006 = f1005/f993*100
display "PET_share_WV = " %20.6f f1006
* f1007 = BIO_WV; expected 6794.0
quietly summarize value if role == "BIO_WV"
scalar f1007 = r(sum)
display "BIO_WV = " %20.6f f1007
* f1008 = BIO_share_WV; expected 0.01272535922378905
scalar f1008 = f1007/f993*100
display "BIO_share_WV = " %20.6f f1008
* f1009 = OOG_WV; expected 17314.170000000002
quietly summarize value if role == "OOG_WV"
scalar f1009 = r(sum)
display "OOG_WV = " %20.6f f1009
* f1010 = OOG_share_WV; expected 0.03242994302498553
scalar f1010 = f1009/f993*100
display "OOG_share_WV = " %20.6f f1010
* f1011 = OTH_WV; expected -5588.0
quietly summarize value if role == "OTH_WV"
scalar f1011 = r(sum)
display "OTH_WV = " %20.6f f1011
* f1012 = OTH_share_WV; expected -0.010466486214679601
scalar f1012 = f1011/f993*100
display "OTH_share_WV = " %20.6f f1012
* f1013 = all_WY; expected 45576516.81
quietly summarize value if role == "ALL_WY"
scalar f1013 = r(sum)
display "all_WY = " %20.6f f1013
* f1014 = months_WY; expected 12.0
quietly summarize value if role == "ALL_WY"
scalar f1014 = r(N)
display "months_WY = " %20.6f f1014
* f1015 = COW_WY; expected 26361017.830000002
quietly summarize value if role == "COW_WY"
scalar f1015 = r(sum)
display "COW_WY = " %20.6f f1015
* f1016 = COW_share_WY; expected 57.8390357031762
scalar f1016 = f1015/f1013*100
display "COW_share_WY = " %20.6f f1016
* f1017 = NG_WY; expected 4663586.61
quietly summarize value if role == "NG_WY"
scalar f1017 = r(sum)
display "NG_WY = " %20.6f f1017
* f1018 = NG_share_WY; expected 10.232433139727688
scalar f1018 = f1017/f1013*100
display "NG_share_WY = " %20.6f f1018
* f1019 = HYC_WY; expected 829623.0
quietly summarize value if role == "HYC_WY"
scalar f1019 = r(sum)
display "HYC_WY = " %20.6f f1019
* f1020 = HYC_share_WY; expected 1.820286099217594
scalar f1020 = f1019/f1013*100
display "HYC_share_WY = " %20.6f f1020
* f1021 = WND_WY; expected 12725057.0
quietly summarize value if role == "WND_WY"
scalar f1021 = r(sum)
display "WND_WY = " %20.6f f1021
* f1022 = WND_share_WY; expected 27.920205164094458
scalar f1022 = f1021/f1013*100
display "WND_share_WY = " %20.6f f1022
* f1023 = SUN_WY; expected 495997.0
quietly summarize value if role == "SUN_WY"
scalar f1023 = r(sum)
display "SUN_WY = " %20.6f f1023
* f1024 = SUN_share_WY; expected 1.0882731606448097
scalar f1024 = f1023/f1013*100
display "SUN_share_WY = " %20.6f f1024
* f1025 = PET_WY; expected 52701.83
quietly summarize value if role == "PET_WY"
scalar f1025 = r(sum)
display "PET_WY = " %20.6f f1025
* f1026 = PET_share_WY; expected 0.11563373791749838
scalar f1026 = f1025/f1013*100
display "PET_share_WY = " %20.6f f1026
* f1027 = OOG_WY; expected 363243.45
quietly summarize value if role == "OOG_WY"
scalar f1027 = r(sum)
display "OOG_WY = " %20.6f f1027
* f1028 = OOG_share_WY; expected 0.796996952431214
scalar f1028 = f1027/f1013*100
display "OOG_share_WY = " %20.6f f1028
* f1029 = OTH_WY; expected 85290.1
quietly summarize value if role == "OTH_WY"
scalar f1029 = r(sum)
display "OTH_WY = " %20.6f f1029
* f1030 = OTH_share_WY; expected 0.18713606473166547
scalar f1030 = f1029/f1013*100
display "OTH_share_WY = " %20.6f f1030
* f1031 = all_US; expected 4425028525.98
quietly summarize value if role == "ALL_US"
scalar f1031 = r(sum)
display "all_US = " %20.6f f1031
* f1032 = months_US; expected 12.0
quietly summarize value if role == "ALL_US"
scalar f1032 = r(N)
display "months_US = " %20.6f f1032
* f1033 = COW_US; expected 734928491.78
quietly summarize value if role == "COW_US"
scalar f1033 = r(sum)
display "COW_US = " %20.6f f1033
* f1034 = COW_share_US; expected 16.608446419387484
scalar f1034 = f1033/f1031*100
display "COW_share_US = " %20.6f f1034
* f1035 = NG_US; expected 1811003580.1100001
quietly summarize value if role == "NG_US"
scalar f1035 = r(sum)
display "NG_US = " %20.6f f1035
* f1036 = NG_share_US; expected 40.92637074489643
scalar f1036 = f1035/f1031*100
display "NG_share_US = " %20.6f f1036
* f1037 = NUC_US; expected 785304392.0
quietly summarize value if role == "NUC_US"
scalar f1037 = r(sum)
display "NUC_US = " %20.6f f1037
* f1038 = NUC_share_US; expected 17.74687750348639
scalar f1038 = f1037/f1031*100
display "NUC_share_US = " %20.6f f1038
* f1039 = HYC_US; expected 241302575.78
quietly summarize value if role == "HYC_US"
scalar f1039 = r(sum)
display "HYC_US = " %20.6f f1039
* f1040 = HYC_share_US; expected 5.4531304004771215
scalar f1040 = f1039/f1031*100
display "HYC_share_US = " %20.6f f1040
* f1041 = WND_US; expected 461576632.02
quietly summarize value if role == "WND_US"
scalar f1041 = r(sum)
display "WND_US = " %20.6f f1041
* f1042 = WND_share_US; expected 10.43104308390364
scalar f1042 = f1041/f1031*100
display "WND_share_US = " %20.6f f1042
* f1043 = SUN_US; expected 300302858.97
quietly summarize value if role == "SUN_US"
scalar f1043 = r(sum)
display "SUN_US = " %20.6f f1043
* f1044 = SUN_share_US; expected 6.786461538199751
scalar f1044 = f1043/f1031*100
display "SUN_share_US = " %20.6f f1044
* f1045 = PET_US; expected 19244770.96
quietly summarize value if role == "PET_US"
scalar f1045 = r(sum)
display "PET_US = " %20.6f f1045
* f1046 = PET_share_US; expected 0.43490727454096834
scalar f1046 = f1045/f1031*100
display "PET_share_US = " %20.6f f1046
* f1047 = BIO_US; expected 45292752.49
quietly summarize value if role == "BIO_US"
scalar f1047 = r(sum)
display "BIO_US = " %20.6f f1047
* f1048 = BIO_share_US; expected 1.0235584296028721
scalar f1048 = f1047/f1031*100
display "BIO_share_US = " %20.6f f1048
* f1049 = GEO_US; expected 15627502.0
quietly summarize value if role == "GEO_US"
scalar f1049 = r(sum)
display "GEO_US = " %20.6f f1049
* f1050 = GEO_share_US; expected 0.35316161033196997
scalar f1050 = f1049/f1031*100
display "GEO_share_US = " %20.6f f1050
* f1051 = OOG_US; expected 9528166.4
quietly summarize value if role == "OOG_US"
scalar f1051 = r(sum)
display "OOG_US = " %20.6f f1051
* f1052 = OOG_share_US; expected 0.21532440625091387
scalar f1052 = f1051/f1031*100
display "OOG_share_US = " %20.6f f1052
* f1053 = OTH_US; expected 6278761.49
quietly summarize value if role == "OTH_US"
scalar f1053 = r(sum)
display "OTH_US = " %20.6f f1053
* f1054 = OTH_share_US; expected 0.14189200031449423
scalar f1054 = f1053/f1031*100
display "OTH_share_US = " %20.6f f1054
* f1055 = HPS_US; expected -5361958.0
quietly summarize value if role == "HPS_US"
scalar f1055 = r(sum)
display "HPS_US = " %20.6f f1055
* f1056 = HPS_share_US; expected -0.12117341094004588
scalar f1056 = f1055/f1031*100
display "HPS_share_US = " %20.6f f1056
