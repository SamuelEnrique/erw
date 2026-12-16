* Reprint the figures of question q211 of chain 920 from q211.csv (Stata; not run here).
* How much of the oil the US pumps comes from Texas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q211.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = NUS_01; expected 1231673.0
quietly summarize value if role == "NUS_01"
scalar f1 = r(sum)
display "NUS_01 = " %20.6f f1
* f2 = NUS_26; expected 2917106.0
quietly summarize value if role == "NUS_26"
scalar f2 = r(sum)
display "NUS_26 = " %20.6f f2
* f3 = R3FM_01; expected 320178.0
quietly summarize value if role == "R3FM_01"
scalar f3 = r(sum)
display "R3FM_01 = " %20.6f f3
* f4 = R3FM_share_01; expected 25.995373772096976
scalar f4 = f3/f1*100
display "R3FM_share_01 = " %20.6f f4
* f5 = R5F_01; expected 17925.0
quietly summarize value if role == "R5F_01"
scalar f5 = r(sum)
display "R5F_01 = " %20.6f f5
* f6 = R5F_share_01; expected 1.4553375774251769
scalar f6 = f5/f1*100
display "R5F_share_01 = " %20.6f f6
* f7 = SAK_01; expected 205058.0
quietly summarize value if role == "SAK_01"
scalar f7 = r(sum)
display "SAK_01 = " %20.6f f7
* f8 = SAK_share_01; expected 16.64873712422047
scalar f8 = f7/f1*100
display "SAK_share_01 = " %20.6f f8
* f9 = SAL_01; expected 5486.0
quietly summarize value if role == "SAL_01"
scalar f9 = r(sum)
display "SAL_01 = " %20.6f f9
* f10 = SAL_share_01; expected 0.4454104295539481
scalar f10 = f9/f1*100
display "SAL_share_01 = " %20.6f f10
* f11 = SAR_01; expected 4481.0
quietly summarize value if role == "SAR_01"
scalar f11 = r(sum)
display "SAR_01 = " %20.6f f11
* f12 = SAR_share_01; expected 0.3638140967610721
scalar f12 = f11/f1*100
display "SAR_share_01 = " %20.6f f12
* f13 = SAZ_01; expected 32.0
quietly summarize value if role == "SAZ_01"
scalar f13 = r(sum)
display "SAZ_01 = " %20.6f f13
* f14 = SAZ_share_01; expected 0.002598092188429884
scalar f14 = f13/f1*100
display "SAZ_share_01 = " %20.6f f14
* f15 = SCA_01; expected 152100.0
quietly summarize value if role == "SCA_01"
scalar f15 = r(sum)
display "SCA_01 = " %20.6f f15
* f16 = SCA_share_01; expected 12.349056933130791
scalar f16 = f15/f1*100
display "SCA_share_01 = " %20.6f f16
* f17 = SCO_01; expected 9770.0
quietly summarize value if role == "SCO_01"
scalar f17 = r(sum)
display "SCO_01 = " %20.6f f17
* f18 = SCO_share_01; expected 0.7932300212799988
scalar f18 = f17/f1*100
display "SCO_share_01 = " %20.6f f18
* f19 = SFL_01; expected 2667.0
quietly summarize value if role == "SFL_01"
scalar f19 = r(sum)
display "SFL_01 = " %20.6f f19
* f20 = SFL_share_01; expected 0.2165347458294531
scalar f20 = f19/f1*100
display "SFL_share_01 = " %20.6f f20
* f21 = SIL_01; expected 5919.0
quietly summarize value if role == "SIL_01"
scalar f21 = r(sum)
display "SIL_01 = " %20.6f f21
* f22 = SIL_share_01; expected 0.48056586447864
scalar f22 = f21/f1*100
display "SIL_share_01 = " %20.6f f22
* f23 = SIN_01; expected 1158.0
quietly summarize value if role == "SIN_01"
scalar f23 = r(sum)
display "SIN_01 = " %20.6f f23
* f24 = SIN_share_01; expected 0.0940184610688064
scalar f24 = f23/f1*100
display "SIN_share_01 = " %20.6f f24
* f25 = SKS_01; expected 19950.0
quietly summarize value if role == "SKS_01"
scalar f25 = r(sum)
display "SKS_01 = " %20.6f f25
* f26 = SKS_share_01; expected 1.6197480987242556
scalar f26 = f25/f1*100
display "SKS_share_01 = " %20.6f f26
* f27 = SKY_01; expected 1761.0
quietly summarize value if role == "SKY_01"
scalar f27 = r(sum)
display "SKY_01 = " %20.6f f27
* f28 = SKY_share_01; expected 0.14297626074453204
scalar f28 = f27/f1*100
display "SKY_share_01 = " %20.6f f28
* f29 = SLA_01; expected 61870.0
quietly summarize value if role == "SLA_01"
scalar f29 = r(sum)
display "SLA_01 = " %20.6f f29
* f30 = SLA_share_01; expected 5.023248865567402
scalar f30 = f29/f1*100
display "SLA_share_01 = " %20.6f f30
* f31 = SMI_01; expected 3756.0
quietly summarize value if role == "SMI_01"
scalar f31 = r(sum)
display "SMI_01 = " %20.6f f31
* f32 = SMI_share_01; expected 0.3049510706169576
scalar f32 = f31/f1*100
display "SMI_share_01 = " %20.6f f32
* f33 = SMO_01; expected 54.0
quietly summarize value if role == "SMO_01"
scalar f33 = r(sum)
display "SMO_01 = " %20.6f f33
* f34 = SMO_share_01; expected 0.004384280567975429
scalar f34 = f33/f1*100
display "SMO_share_01 = " %20.6f f34
* f35 = SMS_01; expected 11597.0
quietly summarize value if role == "SMS_01"
scalar f35 = r(sum)
display "SMS_01 = " %20.6f f35
* f36 = SMS_share_01; expected 0.9415648471631675
scalar f36 = f35/f1*100
display "SMS_share_01 = " %20.6f f36
* f37 = SMT_01; expected 9097.0
quietly summarize value if role == "SMT_01"
scalar f37 = r(sum)
display "SMT_01 = " %20.6f f37
* f38 = SMT_share_01; expected 0.7385888949420829
scalar f38 = f37/f1*100
display "SMT_share_01 = " %20.6f f38
* f39 = SND_01; expected 18600.0
quietly summarize value if role == "SND_01"
scalar f39 = r(sum)
display "SND_01 = " %20.6f f39
* f40 = SND_share_01; expected 1.5101410845248697
scalar f40 = f39/f1*100
display "SND_share_01 = " %20.6f f40
* f41 = SNE_01; expected 1709.0
quietly summarize value if role == "SNE_01"
scalar f41 = r(sum)
display "SNE_01 = " %20.6f f41
* f42 = SNE_share_01; expected 0.1387543609383335
scalar f42 = f41/f1*100
display "SNE_share_01 = " %20.6f f42
* f43 = SNM_01; expected 39676.0
quietly summarize value if role == "SNM_01"
scalar f43 = r(sum)
display "SNM_01 = " %20.6f f43
* f44 = SNM_share_01; expected 3.221309552129502
scalar f44 = f43/f1*100
display "SNM_share_01 = " %20.6f f44
* f45 = SNV_01; expected 335.0
quietly summarize value if role == "SNV_01"
scalar f45 = r(sum)
display "SNV_01 = " %20.6f f45
* f46 = SNV_share_01; expected 0.027198777597625342
scalar f46 = f45/f1*100
display "SNV_share_01 = " %20.6f f46
* f47 = SNY_01; expected 98.0
quietly summarize value if role == "SNY_01"
scalar f47 = r(sum)
display "SNY_01 = " %20.6f f47
* f48 = SNY_share_01; expected 0.007956657327066519
scalar f48 = f47/f1*100
display "SNY_share_01 = " %20.6f f48
* f49 = SOH_01; expected 3613.0
quietly summarize value if role == "SOH_01"
scalar f49 = r(sum)
display "SOH_01 = " %20.6f f49
* f50 = SOH_share_01; expected 0.29334084614991157
scalar f50 = f49/f1*100
display "SOH_share_01 = " %20.6f f50
* f51 = SOK_01; expected 40560.0
quietly summarize value if role == "SOK_01"
scalar f51 = r(sum)
display "SOK_01 = " %20.6f f51
* f52 = SOK_share_01; expected 3.293081848834877
scalar f52 = f51/f1*100
display "SOK_share_01 = " %20.6f f52
* f53 = SPA_01; expected 952.0
quietly summarize value if role == "SPA_01"
scalar f53 = r(sum)
display "SPA_01 = " %20.6f f53
* f54 = SPA_share_01; expected 0.07729324260578904
scalar f54 = f53/f1*100
display "SPA_share_01 = " %20.6f f54
* f55 = SSD_01; expected 726.0
quietly summarize value if role == "SSD_01"
scalar f55 = r(sum)
display "SSD_01 = " %20.6f f55
* f56 = SSD_share_01; expected 0.058944216525002986
scalar f56 = f55/f1*100
display "SSD_share_01 = " %20.6f f56
* f57 = STN_01; expected 223.0
quietly summarize value if role == "STN_01"
scalar f57 = r(sum)
display "STN_01 = " %20.6f f57
* f58 = STN_share_01; expected 0.01810545493812075
scalar f58 = f57/f1*100
display "STN_share_01 = " %20.6f f58
* f59 = STX_01; expected 248914.0
quietly summarize value if role == "STX_01"
scalar f59 = r(sum)
display "STX_01 = " %20.6f f59
* f60 = STX_share_01; expected 20.209422468463625
scalar f60 = f59/f1*100
display "STX_share_01 = " %20.6f f60
* f61 = SUT_01; expected 8979.0
quietly summarize value if role == "SUT_01"
scalar f61 = r(sum)
display "SUT_01 = " %20.6f f61
* f62 = SUT_share_01; expected 0.7290084299972476
scalar f62 = f61/f1*100
display "SUT_share_01 = " %20.6f f62
* f63 = SVA_01; expected 7.0
quietly summarize value if role == "SVA_01"
scalar f63 = r(sum)
display "SVA_01 = " %20.6f f63
* f64 = SVA_share_01; expected 0.000568332666219037
scalar f64 = f63/f1*100
display "SVA_share_01 = " %20.6f f64
* f65 = SWV_01; expected 715.0
quietly summarize value if role == "SWV_01"
scalar f65 = r(sum)
display "SWV_01 = " %20.6f f65
* f66 = SWV_share_01; expected 0.05805112233523021
scalar f66 = f65/f1*100
display "SWV_share_01 = " %20.6f f66
* f67 = SWY_01; expected 33711.0
quietly summarize value if role == "SWY_01"
scalar f67 = r(sum)
display "SWY_01 = " %20.6f f67
* f68 = SWY_share_01; expected 2.737008930129994
scalar f68 = f67/f1*100
display "SWY_share_01 = " %20.6f f68
* f69 = R3FM_26; expected 430116.0
quietly summarize value if role == "R3FM_26"
scalar f69 = r(sum)
display "R3FM_26 = " %20.6f f69
* f70 = R3FM_share_26; expected 14.744613325672773
scalar f70 = f69/f2*100
display "R3FM_share_26 = " %20.6f f70
* f71 = R5F_26; expected 6195.0
quietly summarize value if role == "R5F_26"
scalar f71 = r(sum)
display "R5F_26 = " %20.6f f71
* f72 = R5F_share_26; expected 0.2123680113098393
scalar f72 = f71/f2*100
display "R5F_share_26 = " %20.6f f72
* f73 = SAK_26; expected 88849.0
quietly summarize value if role == "SAK_26"
scalar f73 = r(sum)
display "SAK_26 = " %20.6f f73
* f74 = SAK_share_26; expected 3.045792645176418
scalar f74 = f73/f2*100
display "SAK_share_26 = " %20.6f f74
* f75 = SAL_26; expected 1776.0
quietly summarize value if role == "SAL_26"
scalar f75 = r(sum)
display "SAL_26 = " %20.6f f75
* f76 = SAL_share_26; expected 0.060882257963886126
scalar f76 = f75/f2*100
display "SAL_share_26 = " %20.6f f76
* f77 = SAR_26; expected 2091.0
quietly summarize value if role == "SAR_26"
scalar f77 = r(sum)
display "SAR_26 = " %20.6f f77
* f78 = SAR_share_26; expected 0.07168063142031864
scalar f78 = f77/f2*100
display "SAR_share_26 = " %20.6f f78
* f79 = SAZ_26; expected 2.0
quietly summarize value if role == "SAZ_26"
scalar f79 = r(sum)
display "SAZ_26 = " %20.6f f79
* f80 = SAZ_share_26; expected 6.856110131068258e-05
scalar f80 = f79/f2*100
display "SAZ_share_26 = " %20.6f f80
* f81 = SCA_26; expected 51992.0
quietly summarize value if role == "SCA_26"
scalar f81 = r(sum)
display "SCA_26 = " %20.6f f81
* f82 = SCA_share_26; expected 1.782314389672504
scalar f82 = f81/f2*100
display "SCA_share_26 = " %20.6f f82
* f83 = SCO_26; expected 95661.0
quietly summarize value if role == "SCO_26"
scalar f83 = r(sum)
display "SCO_26 = " %20.6f f83
* f84 = SCO_share_26; expected 3.279311756240603
scalar f84 = f83/f2*100
display "SCO_share_26 = " %20.6f f84
* f85 = SFL_26; expected 494.0
quietly summarize value if role == "SFL_26"
scalar f85 = r(sum)
display "SFL_26 = " %20.6f f85
* f86 = SFL_share_26; expected 0.016934592023738596
scalar f86 = f85/f2*100
display "SFL_share_26 = " %20.6f f86
* f87 = SID_26; expected 7.0
quietly summarize value if role == "SID_26"
scalar f87 = r(sum)
display "SID_26 = " %20.6f f87
* f88 = SID_share_26; expected 0.00023996385458738902
scalar f88 = f87/f2*100
display "SID_share_26 = " %20.6f f88
* f89 = SIL_26; expected 3682.0
quietly summarize value if role == "SIL_26"
scalar f89 = r(sum)
display "SIL_26 = " %20.6f f89
* f90 = SIL_share_26; expected 0.12622098751296662
scalar f90 = f89/f2*100
display "SIL_share_26 = " %20.6f f90
* f91 = SIN_26; expected 753.0
quietly summarize value if role == "SIN_26"
scalar f91 = r(sum)
display "SIN_26 = " %20.6f f91
* f92 = SIN_share_26; expected 0.02581325464347199
scalar f92 = f91/f2*100
display "SIN_share_26 = " %20.6f f92
* f93 = SKS_26; expected 14428.0
quietly summarize value if role == "SKS_26"
scalar f93 = r(sum)
display "SKS_26 = " %20.6f f93
* f94 = SKS_share_26; expected 0.4945997848552641
scalar f94 = f93/f2*100
display "SKS_share_26 = " %20.6f f94
* f95 = SKY_26; expected 960.0
quietly summarize value if role == "SKY_26"
scalar f95 = r(sum)
display "SKY_26 = " %20.6f f95
* f96 = SKY_share_26; expected 0.032909328629127634
scalar f96 = f95/f2*100
display "SKY_share_26 = " %20.6f f96
* f97 = SLA_26; expected 14011.0
quietly summarize value if role == "SLA_26"
scalar f97 = r(sum)
display "SLA_26 = " %20.6f f97
* f98 = SLA_share_26; expected 0.48030479523198677
scalar f98 = f97/f2*100
display "SLA_share_26 = " %20.6f f98
* f99 = SMI_26; expected 2052.0
quietly summarize value if role == "SMI_26"
scalar f99 = r(sum)
display "SMI_26 = " %20.6f f99
* f100 = SMI_share_26; expected 0.07034368994476031
scalar f100 = f99/f2*100
display "SMI_share_26 = " %20.6f f100
* f101 = SMO_26; expected 27.0
quietly summarize value if role == "SMO_26"
scalar f101 = r(sum)
display "SMO_26 = " %20.6f f101
* f102 = SMO_share_26; expected 0.0009255748676942148
scalar f102 = f101/f2*100
display "SMO_share_26 = " %20.6f f102
* f103 = SMS_26; expected 5201.0
quietly summarize value if role == "SMS_26"
scalar f103 = r(sum)
display "SMS_26 = " %20.6f f103
* f104 = SMS_share_26; expected 0.17829314395843004
scalar f104 = f103/f2*100
display "SMS_share_26 = " %20.6f f104
* f105 = SMT_26; expected 16109.0
quietly summarize value if role == "SMT_26"
scalar f105 = r(sum)
display "SMT_26 = " %20.6f f105
* f106 = SMT_share_26; expected 0.5522253905068928
scalar f106 = f105/f2*100
display "SMT_share_26 = " %20.6f f106
* f107 = SND_26; expected 240730.0
quietly summarize value if role == "SND_26"
scalar f107 = r(sum)
display "SND_26 = " %20.6f f107
* f108 = SND_share_26; expected 8.252356959260307
scalar f108 = f107/f2*100
display "SND_share_26 = " %20.6f f108
* f109 = SNE_26; expected 800.0
quietly summarize value if role == "SNE_26"
scalar f109 = r(sum)
display "SNE_26 = " %20.6f f109
* f110 = SNE_share_26; expected 0.02742444052427303
scalar f110 = f109/f2*100
display "SNE_share_26 = " %20.6f f110
* f111 = SNM_26; expected 492840.0
quietly summarize value if role == "SNM_26"
scalar f111 = r(sum)
display "SNM_26 = " %20.6f f111
* f112 = SNM_share_26; expected 16.8948265849784
scalar f112 = f111/f2*100
display "SNM_share_26 = " %20.6f f112
* f113 = SNV_26; expected 72.0
quietly summarize value if role == "SNV_26"
scalar f113 = r(sum)
display "SNV_26 = " %20.6f f113
* f114 = SNV_share_26; expected 0.0024681996471845723
scalar f114 = f113/f2*100
display "SNV_share_26 = " %20.6f f114
* f115 = SNY_26; expected 90.0
quietly summarize value if role == "SNY_26"
scalar f115 = r(sum)
display "SNY_26 = " %20.6f f115
* f116 = SNY_share_26; expected 0.003085249558980716
scalar f116 = f115/f2*100
display "SNY_share_26 = " %20.6f f116
* f117 = SOH_26; expected 30170.0
quietly summarize value if role == "SOH_26"
scalar f117 = r(sum)
display "SOH_26 = " %20.6f f117
* f118 = SOH_share_26; expected 1.0342442132716467
scalar f118 = f117/f2*100
display "SOH_share_26 = " %20.6f f118
* f119 = SOK_26; expected 82453.0
quietly summarize value if role == "SOK_26"
scalar f119 = r(sum)
display "SOK_26 = " %20.6f f119
* f120 = SOK_share_26; expected 2.826534243184855
scalar f120 = f119/f2*100
display "SOK_share_26 = " %20.6f f120
* f121 = SPA_26; expected 3332.0
quietly summarize value if role == "SPA_26"
scalar f121 = r(sum)
display "SPA_26 = " %20.6f f121
* f122 = SPA_share_26; expected 0.11422279478359716
scalar f122 = f121/f2*100
display "SPA_share_26 = " %20.6f f122
* f123 = SSD_26; expected 479.0
quietly summarize value if role == "SSD_26"
scalar f123 = r(sum)
display "SSD_26 = " %20.6f f123
* f124 = SSD_share_26; expected 0.01642038376390848
scalar f124 = f123/f2*100
display "SSD_share_26 = " %20.6f f124
* f125 = STN_26; expected 97.0
quietly summarize value if role == "STN_26"
scalar f125 = r(sum)
display "STN_26 = " %20.6f f125
* f126 = STN_share_26; expected 0.003325213413568105
scalar f126 = f125/f2*100
display "STN_share_26 = " %20.6f f126
* f127 = STX_26; expected 1220902.0
quietly summarize value if role == "STX_26"
scalar f127 = r(sum)
display "STX_26 = " %20.6f f127
* f128 = STX_share_26; expected 41.853192856207485
scalar f128 = f127/f2*100
display "STX_share_26 = " %20.6f f128
* f129 = SUT_26; expected 40479.0
quietly summarize value if role == "SUT_26"
scalar f129 = r(sum)
display "SUT_26 = " %20.6f f129
* f130 = SUT_share_26; expected 1.38764240997756
scalar f130 = f129/f2*100
display "SUT_share_26 = " %20.6f f130
* f131 = SVA_26; expected 2.0
quietly summarize value if role == "SVA_26"
scalar f131 = r(sum)
display "SVA_26 = " %20.6f f131
* f132 = SVA_share_26; expected 6.856110131068258e-05
scalar f132 = f131/f2*100
display "SVA_share_26 = " %20.6f f132
* f133 = SWV_26; expected 8414.0
quietly summarize value if role == "SWV_26"
scalar f133 = r(sum)
display "SWV_26 = " %20.6f f133
* f134 = SWV_share_26; expected 0.2884365532140416
scalar f134 = f133/f2*100
display "SWV_share_26 = " %20.6f f134
* f135 = SWY_26; expected 61848.0
quietly summarize value if role == "SWY_26"
scalar f135 = r(sum)
display "SWY_26 = " %20.6f f135
* f136 = SWY_share_26; expected 2.120183496931548
scalar f136 = f135/f2*100
display "SWY_share_26 = " %20.6f f136
