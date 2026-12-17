* Reprint the figures of question q88 of chain 920 from q88.csv (Stata; not run here).
* Since 2020, in which state has the household price of electricity risen most, and where least?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q88.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_RES_pq20; expected 471516552.554
quietly summarize value if role == "AK_RES_pq20"
scalar f1 = r(sum)
display "AK_RES_pq20 = " %20.6f f1
* f2 = AK_RES_q20; expected 2089046.02
quietly summarize value if role == "AK_RES_q20"
scalar f2 = r(sum)
display "AK_RES_q20 = " %20.6f f2
* f3 = AK_RES_p20; expected 225.70903083982805
scalar f3 = f1/f2
display "AK_RES_p20 = " %20.6f f3
* f4 = AK_RES_pq25; expected 532496998.20000005
quietly summarize value if role == "AK_RES_pq25"
scalar f4 = r(sum)
display "AK_RES_pq25 = " %20.6f f4
* f5 = AK_RES_q25; expected 2039337.02
quietly summarize value if role == "AK_RES_q25"
scalar f5 = r(sum)
display "AK_RES_q25 = " %20.6f f5
* f6 = AK_RES_p25; expected 261.1127993939913
scalar f6 = f4/f5
display "AK_RES_p25 = " %20.6f f6
* f7 = AK_RES_pct; expected 15.68557909377013
scalar f7 = (f6/f3-1)*100
display "AK_RES_pct = " %20.6f f7
* f8 = AL_RES_pq20; expected 3939483838.0290003
quietly summarize value if role == "AL_RES_pq20"
scalar f8 = r(sum)
display "AL_RES_pq20 = " %20.6f f8
* f9 = AL_RES_q20; expected 31331040.99
quietly summarize value if role == "AL_RES_q20"
scalar f9 = r(sum)
display "AL_RES_q20 = " %20.6f f9
* f10 = AL_RES_p20; expected 125.73740653195578
scalar f10 = f8/f9
display "AL_RES_p20 = " %20.6f f10
* f11 = AL_RES_pq25; expected 5358878029.101
quietly summarize value if role == "AL_RES_pq25"
scalar f11 = r(sum)
display "AL_RES_pq25 = " %20.6f f11
* f12 = AL_RES_q25; expected 33304290.0
quietly summarize value if role == "AL_RES_q25"
scalar f12 = r(sum)
display "AL_RES_q25 = " %20.6f f12
* f13 = AL_RES_p25; expected 160.90653874023437
scalar f13 = f11/f12
display "AL_RES_p25 = " %20.6f f13
* f14 = AL_RES_pct; expected 27.9703019000479
scalar f14 = (f13/f10-1)*100
display "AL_RES_pct = " %20.6f f14
* f15 = AR_RES_pq20; expected 1871450983.943
quietly summarize value if role == "AR_RES_pq20"
scalar f15 = r(sum)
display "AR_RES_pq20 = " %20.6f f15
* f16 = AR_RES_q20; expected 17980206.01
quietly summarize value if role == "AR_RES_q20"
scalar f16 = r(sum)
display "AR_RES_q20 = " %20.6f f16
* f17 = AR_RES_p20; expected 104.08395670784641
scalar f17 = f15/f16
display "AR_RES_p20 = " %20.6f f17
* f18 = AR_RES_pq25; expected 2476930818.542
quietly summarize value if role == "AR_RES_pq25"
scalar f18 = r(sum)
display "AR_RES_pq25 = " %20.6f f18
* f19 = AR_RES_q25; expected 19246458.01
quietly summarize value if role == "AR_RES_q25"
scalar f19 = r(sum)
display "AR_RES_q25 = " %20.6f f19
* f20 = AR_RES_p25; expected 128.69541072206874
scalar f20 = f18/f19
display "AR_RES_p25 = " %20.6f f20
* f21 = AR_RES_pct; expected 23.64577096478404
scalar f21 = (f20/f17-1)*100
display "AR_RES_pct = " %20.6f f21
* f22 = AZ_RES_pq20; expected 4750190472.772
quietly summarize value if role == "AZ_RES_pq20"
scalar f22 = r(sum)
display "AZ_RES_pq20 = " %20.6f f22
* f23 = AZ_RES_q20; expected 38707416.01
quietly summarize value if role == "AZ_RES_q20"
scalar f23 = r(sum)
display "AZ_RES_q20 = " %20.6f f23
* f24 = AZ_RES_p20; expected 122.72042317536247
scalar f24 = f22/f23
display "AZ_RES_p20 = " %20.6f f24
* f25 = AZ_RES_pq25; expected 6041950655.217999
quietly summarize value if role == "AZ_RES_pq25"
scalar f25 = r(sum)
display "AZ_RES_pq25 = " %20.6f f25
* f26 = AZ_RES_q25; expected 39595028.01
quietly summarize value if role == "AZ_RES_q25"
scalar f26 = r(sum)
display "AZ_RES_q25 = " %20.6f f26
* f27 = AZ_RES_p25; expected 152.59367043993663
scalar f27 = f25/f26
display "AZ_RES_p25 = " %20.6f f27
* f28 = AZ_RES_pct; expected 24.342523022338767
scalar f28 = (f27/f24-1)*100
display "AZ_RES_pct = " %20.6f f28
* f29 = CA_RES_pq20; expected 19412669039.498
quietly summarize value if role == "CA_RES_pq20"
scalar f29 = r(sum)
display "CA_RES_pq20 = " %20.6f f29
* f30 = CA_RES_q20; expected 94934563.02
quietly summarize value if role == "CA_RES_q20"
scalar f30 = r(sum)
display "CA_RES_q20 = " %20.6f f30
* f31 = CA_RES_p20; expected 204.48473582175026
scalar f31 = f29/f30
display "CA_RES_p20 = " %20.6f f31
* f32 = CA_RES_pq25; expected 26685186620.635
quietly summarize value if role == "CA_RES_pq25"
scalar f32 = r(sum)
display "CA_RES_pq25 = " %20.6f f32
* f33 = CA_RES_q25; expected 85113825.0
quietly summarize value if role == "CA_RES_q25"
scalar f33 = r(sum)
display "CA_RES_q25 = " %20.6f f33
* f34 = CA_RES_p25; expected 313.52352711953665
scalar f34 = f32/f33
display "CA_RES_p25 = " %20.6f f34
* f35 = CA_RES_pct; expected 53.32368250353694
scalar f35 = (f34/f31-1)*100
display "CA_RES_pct = " %20.6f f35
* f36 = CO_RES_pq20; expected 2531277593.369
quietly summarize value if role == "CO_RES_pq20"
scalar f36 = r(sum)
display "CO_RES_pq20 = " %20.6f f36
* f37 = CO_RES_q20; expected 20482502.009999998
quietly summarize value if role == "CO_RES_q20"
scalar f37 = r(sum)
display "CO_RES_q20 = " %20.6f f37
* f38 = CO_RES_p20; expected 123.58244086260437
scalar f38 = f36/f37
display "CO_RES_p20 = " %20.6f f38
* f39 = CO_RES_pq25; expected 3224798900.4230003
quietly summarize value if role == "CO_RES_pq25"
scalar f39 = r(sum)
display "CO_RES_pq25 = " %20.6f f39
* f40 = CO_RES_q25; expected 20548680.990000002
quietly summarize value if role == "CO_RES_q25"
scalar f40 = r(sum)
display "CO_RES_q25 = " %20.6f f40
* f41 = CO_RES_p25; expected 156.93459361174305
scalar f41 = f39/f40
display "CO_RES_p25 = " %20.6f f41
* f42 = CO_RES_pct; expected 26.98777635102605
scalar f42 = (f41/f38-1)*100
display "CO_RES_pct = " %20.6f f42
* f43 = CT_RES_pq20; expected 2948888411.61
quietly summarize value if role == "CT_RES_pq20"
scalar f43 = r(sum)
display "CT_RES_pq20 = " %20.6f f43
* f44 = CT_RES_q20; expected 12981839.01
quietly summarize value if role == "CT_RES_q20"
scalar f44 = r(sum)
display "CT_RES_q20 = " %20.6f f44
* f45 = CT_RES_p20; expected 227.1549053518882
scalar f45 = f43/f44
display "CT_RES_p20 = " %20.6f f45
* f46 = CT_RES_pq25; expected 3918076203.394
quietly summarize value if role == "CT_RES_pq25"
scalar f46 = r(sum)
display "CT_RES_pq25 = " %20.6f f46
* f47 = CT_RES_q25; expected 13367238.02
quietly summarize value if role == "CT_RES_q25"
scalar f47 = r(sum)
display "CT_RES_q25 = " %20.6f f47
* f48 = CT_RES_p25; expected 293.110379087422
scalar f48 = f46/f47
display "CT_RES_p25 = " %20.6f f48
* f49 = CT_RES_pct; expected 29.035460904250108
scalar f49 = (f48/f45-1)*100
display "CT_RES_pct = " %20.6f f49
* f50 = DC_RES_pq20; expected 309848034.329
quietly summarize value if role == "DC_RES_pq20"
scalar f50 = r(sum)
display "DC_RES_pq20 = " %20.6f f50
* f51 = DC_RES_q20; expected 2452589.01
quietly summarize value if role == "DC_RES_q20"
scalar f51 = r(sum)
display "DC_RES_q20 = " %20.6f f51
* f52 = DC_RES_p20; expected 126.33508226027647
scalar f52 = f50/f51
display "DC_RES_p20 = " %20.6f f52
* f53 = DC_RES_pq25; expected 545792179.194
quietly summarize value if role == "DC_RES_pq25"
scalar f53 = r(sum)
display "DC_RES_pq25 = " %20.6f f53
* f54 = DC_RES_q25; expected 2489890.02
quietly summarize value if role == "DC_RES_q25"
scalar f54 = r(sum)
display "DC_RES_q25 = " %20.6f f54
* f55 = DC_RES_p25; expected 219.20332818314603
scalar f55 = f53/f54
display "DC_RES_p25 = " %20.6f f55
* f56 = DC_RES_pct; expected 73.50946725276334
scalar f56 = (f55/f52-1)*100
display "DC_RES_pct = " %20.6f f56
* f57 = DE_RES_pq20; expected 627089305.6589999
quietly summarize value if role == "DE_RES_pq20"
scalar f57 = r(sum)
display "DE_RES_pq20 = " %20.6f f57
* f58 = DE_RES_q20; expected 4991134.03
quietly summarize value if role == "DE_RES_q20"
scalar f58 = r(sum)
display "DE_RES_q20 = " %20.6f f58
* f59 = DE_RES_p20; expected 125.6406463721031
scalar f59 = f57/f58
display "DE_RES_p20 = " %20.6f f59
* f60 = DE_RES_pq25; expected 912351537.81
quietly summarize value if role == "DE_RES_pq25"
scalar f60 = r(sum)
display "DE_RES_pq25 = " %20.6f f60
* f61 = DE_RES_q25; expected 5320069.01
quietly summarize value if role == "DE_RES_q25"
scalar f61 = r(sum)
display "DE_RES_q25 = " %20.6f f61
* f62 = DE_RES_p25; expected 171.4924253980683
scalar f62 = f60/f61
display "DE_RES_p25 = " %20.6f f62
* f63 = DE_RES_pct; expected 36.494383266835854
scalar f63 = (f62/f59-1)*100
display "DE_RES_pct = " %20.6f f63
* f64 = FL_RES_pq20; expected 15021512736.395
quietly summarize value if role == "FL_RES_pq20"
scalar f64 = r(sum)
display "FL_RES_pq20 = " %20.6f f64
* f65 = FL_RES_q20; expected 133298868.99
quietly summarize value if role == "FL_RES_q20"
scalar f65 = r(sum)
display "FL_RES_q20 = " %20.6f f65
* f66 = FL_RES_p20; expected 112.69047404687211
scalar f66 = f64/f65
display "FL_RES_p20 = " %20.6f f66
* f67 = FL_RES_pq25; expected 21517576544.552002
quietly summarize value if role == "FL_RES_pq25"
scalar f67 = r(sum)
display "FL_RES_pq25 = " %20.6f f67
* f68 = FL_RES_q25; expected 141435638.99
quietly summarize value if role == "FL_RES_q25"
scalar f68 = r(sum)
display "FL_RES_q25 = " %20.6f f68
* f69 = FL_RES_p25; expected 152.13687793409247
scalar f69 = f67/f68
display "FL_RES_p25 = " %20.6f f69
* f70 = FL_RES_pct; expected 35.00420441111389
scalar f70 = (f69/f66-1)*100
display "FL_RES_pct = " %20.6f f70
* f71 = GA_RES_pq20; expected 6995569217.488
quietly summarize value if role == "GA_RES_pq20"
scalar f71 = r(sum)
display "GA_RES_pq20 = " %20.6f f71
* f72 = GA_RES_q20; expected 58220280.0
quietly summarize value if role == "GA_RES_q20"
scalar f72 = r(sum)
display "GA_RES_q20 = " %20.6f f72
* f73 = GA_RES_p20; expected 120.15691469515433
scalar f73 = f71/f72
display "GA_RES_p20 = " %20.6f f73
* f74 = GA_RES_pq25; expected 9274067616.089
quietly summarize value if role == "GA_RES_pq25"
scalar f74 = r(sum)
display "GA_RES_pq25 = " %20.6f f74
* f75 = GA_RES_q25; expected 62917702.99
quietly summarize value if role == "GA_RES_q25"
scalar f75 = r(sum)
display "GA_RES_q25 = " %20.6f f75
* f76 = GA_RES_p25; expected 147.39997131750027
scalar f76 = f74/f75
display "GA_RES_p25 = " %20.6f f76
* f77 = GA_RES_pct; expected 22.672899592556362
scalar f77 = (f76/f73-1)*100
display "GA_RES_pct = " %20.6f f77
* f78 = HI_RES_pq20; expected 862798330.923
quietly summarize value if role == "HI_RES_pq20"
scalar f78 = r(sum)
display "HI_RES_pq20 = " %20.6f f78
* f79 = HI_RES_q20; expected 2849114.01
quietly summarize value if role == "HI_RES_q20"
scalar f79 = r(sum)
display "HI_RES_q20 = " %20.6f f79
* f80 = HI_RES_p20; expected 302.8303984658726
scalar f80 = f78/f79
display "HI_RES_p20 = " %20.6f f80
* f81 = HI_RES_pq25; expected 1119802630.802
quietly summarize value if role == "HI_RES_pq25"
scalar f81 = r(sum)
display "HI_RES_pq25 = " %20.6f f81
* f82 = HI_RES_q25; expected 2772081.0
quietly summarize value if role == "HI_RES_q25"
scalar f82 = r(sum)
display "HI_RES_q25 = " %20.6f f82
* f83 = HI_RES_p25; expected 403.9573990810514
scalar f83 = f81/f82
display "HI_RES_p25 = " %20.6f f83
* f84 = HI_RES_pct; expected 33.39393968620206
scalar f84 = (f83/f80-1)*100
display "HI_RES_pct = " %20.6f f84
* f85 = IA_RES_pq20; expected 1814850254.108
quietly summarize value if role == "IA_RES_pq20"
scalar f85 = r(sum)
display "IA_RES_pq20 = " %20.6f f85
* f86 = IA_RES_q20; expected 14567482.98
quietly summarize value if role == "IA_RES_q20"
scalar f86 = r(sum)
display "IA_RES_q20 = " %20.6f f86
* f87 = IA_RES_p20; expected 124.58228072753856
scalar f87 = f85/f86
display "IA_RES_p20 = " %20.6f f87
* f88 = IA_RES_pq25; expected 2055942907.3999999
quietly summarize value if role == "IA_RES_pq25"
scalar f88 = r(sum)
display "IA_RES_pq25 = " %20.6f f88
* f89 = IA_RES_q25; expected 15089329.0
quietly summarize value if role == "IA_RES_q25"
scalar f89 = r(sum)
display "IA_RES_q25 = " %20.6f f89
* f90 = IA_RES_p25; expected 136.25144679395618
scalar f90 = f88/f89
display "IA_RES_p25 = " %20.6f f90
* f91 = IA_RES_pct; expected 9.366633840921622
scalar f91 = (f90/f87-1)*100
display "IA_RES_pct = " %20.6f f91
* f92 = ID_RES_pq20; expected 892540359.349
quietly summarize value if role == "ID_RES_pq20"
scalar f92 = r(sum)
display "ID_RES_pq20 = " %20.6f f92
* f93 = ID_RES_q20; expected 8970751.01
quietly summarize value if role == "ID_RES_q20"
scalar f93 = r(sum)
display "ID_RES_q20 = " %20.6f f93
* f94 = ID_RES_p20; expected 99.49449698849683
scalar f94 = f92/f93
display "ID_RES_p20 = " %20.6f f94
* f95 = ID_RES_pq25; expected 1175555113.103
quietly summarize value if role == "ID_RES_pq25"
scalar f95 = r(sum)
display "ID_RES_pq25 = " %20.6f f95
* f96 = ID_RES_q25; expected 9936216.01
quietly summarize value if role == "ID_RES_q25"
scalar f96 = r(sum)
display "ID_RES_q25 = " %20.6f f96
* f97 = ID_RES_p25; expected 118.31014059274663
scalar f97 = f95/f96
display "ID_RES_p25 = " %20.6f f97
* f98 = ID_RES_pct; expected 18.91124049446191
scalar f98 = (f97/f94-1)*100
display "ID_RES_pct = " %20.6f f98
* f99 = IL_RES_pq20; expected 6022333726.42
quietly summarize value if role == "IL_RES_pq20"
scalar f99 = r(sum)
display "IL_RES_pq20 = " %20.6f f99
* f100 = IL_RES_q20; expected 46170538.0
quietly summarize value if role == "IL_RES_q20"
scalar f100 = r(sum)
display "IL_RES_q20 = " %20.6f f100
* f101 = IL_RES_p20; expected 130.43672409491958
scalar f101 = f99/f100
display "IL_RES_p20 = " %20.6f f101
* f102 = IL_RES_pq25; expected 8237875001.655
quietly summarize value if role == "IL_RES_pq25"
scalar f102 = r(sum)
display "IL_RES_pq25 = " %20.6f f102
* f103 = IL_RES_q25; expected 46625606.0
quietly summarize value if role == "IL_RES_q25"
scalar f103 = r(sum)
display "IL_RES_q25 = " %20.6f f103
* f104 = IL_RES_p25; expected 176.68134976422613
scalar f104 = f102/f103
display "IL_RES_p25 = " %20.6f f104
* f105 = IL_RES_pct; expected 35.45368529468285
scalar f105 = (f104/f101-1)*100
display "IL_RES_pct = " %20.6f f105
* f106 = IN_RES_pq20; expected 4217414980.9240003
quietly summarize value if role == "IN_RES_pq20"
scalar f106 = r(sum)
display "IN_RES_pq20 = " %20.6f f106
* f107 = IN_RES_q20; expected 32878355.02
quietly summarize value if role == "IN_RES_q20"
scalar f107 = r(sum)
display "IN_RES_q20 = " %20.6f f107
* f108 = IN_RES_p20; expected 128.27329646992783
scalar f108 = f106/f107
display "IN_RES_p20 = " %20.6f f108
* f109 = IN_RES_pq25; expected 5540858309.05
quietly summarize value if role == "IN_RES_pq25"
scalar f109 = r(sum)
display "IN_RES_pq25 = " %20.6f f109
* f110 = IN_RES_q25; expected 34713250.0
quietly summarize value if role == "IN_RES_q25"
scalar f110 = r(sum)
display "IN_RES_q25 = " %20.6f f110
* f111 = IN_RES_p25; expected 159.61796458268816
scalar f111 = f109/f110
display "IN_RES_p25 = " %20.6f f111
* f112 = IN_RES_pct; expected 24.435848282817553
scalar f112 = (f111/f108-1)*100
display "IN_RES_pct = " %20.6f f112
* f113 = KS_RES_pq20; expected 1747045501.494
quietly summarize value if role == "KS_RES_pq20"
scalar f113 = r(sum)
display "KS_RES_pq20 = " %20.6f f113
* f114 = KS_RES_q20; expected 13592444.0
quietly summarize value if role == "KS_RES_q20"
scalar f114 = r(sum)
display "KS_RES_q20 = " %20.6f f114
* f115 = KS_RES_p20; expected 128.53063816146675
scalar f115 = f113/f114
display "KS_RES_p20 = " %20.6f f115
* f116 = KS_RES_pq25; expected 2012914362.541
quietly summarize value if role == "KS_RES_pq25"
scalar f116 = r(sum)
display "KS_RES_pq25 = " %20.6f f116
* f117 = KS_RES_q25; expected 13943811.98
quietly summarize value if role == "KS_RES_q25"
scalar f117 = r(sum)
display "KS_RES_q25 = " %20.6f f117
* f118 = KS_RES_p25; expected 144.35897195316312
scalar f118 = f116/f117
display "KS_RES_p25 = " %20.6f f118
* f119 = KS_RES_pct; expected 12.31483327096845
scalar f119 = (f118/f115-1)*100
display "KS_RES_pct = " %20.6f f119
* f120 = KY_RES_pq20; expected 2818687146.043
quietly summarize value if role == "KY_RES_pq20"
scalar f120 = r(sum)
display "KY_RES_pq20 = " %20.6f f120
* f121 = KY_RES_q20; expected 25935096.02
quietly summarize value if role == "KY_RES_q20"
scalar f121 = r(sum)
display "KY_RES_q20 = " %20.6f f121
* f122 = KY_RES_p20; expected 108.68234857774783
scalar f122 = f120/f121
display "KY_RES_p20 = " %20.6f f122
* f123 = KY_RES_pq25; expected 3602873605.673
quietly summarize value if role == "KY_RES_pq25"
scalar f123 = r(sum)
display "KY_RES_pq25 = " %20.6f f123
* f124 = KY_RES_q25; expected 27428973.0
quietly summarize value if role == "KY_RES_q25"
scalar f124 = r(sum)
display "KY_RES_q25 = " %20.6f f124
* f125 = KY_RES_p25; expected 131.35284378576623
scalar f125 = f123/f124
display "KY_RES_p25 = " %20.6f f125
* f126 = KY_RES_pct; expected 20.85940863874565
scalar f126 = (f125/f122-1)*100
display "KY_RES_pct = " %20.6f f126
* f127 = LA_RES_pq20; expected 2942816174.4639997
quietly summarize value if role == "LA_RES_pq20"
scalar f127 = r(sum)
display "LA_RES_pq20 = " %20.6f f127
* f128 = LA_RES_q20; expected 30440746.03
quietly summarize value if role == "LA_RES_q20"
scalar f128 = r(sum)
display "LA_RES_q20 = " %20.6f f128
* f129 = LA_RES_p20; expected 96.67358912832793
scalar f129 = f127/f128
display "LA_RES_p20 = " %20.6f f129
* f130 = LA_RES_pq25; expected 3967620951.777
quietly summarize value if role == "LA_RES_pq25"
scalar f130 = r(sum)
display "LA_RES_pq25 = " %20.6f f130
* f131 = LA_RES_q25; expected 31699833.03
quietly summarize value if role == "LA_RES_q25"
scalar f131 = r(sum)
display "LA_RES_q25 = " %20.6f f131
* f132 = LA_RES_p25; expected 125.16220347350517
scalar f132 = f130/f131
display "LA_RES_p25 = " %20.6f f132
* f133 = LA_RES_pct; expected 29.468870042013705
scalar f133 = (f132/f129-1)*100
display "LA_RES_pct = " %20.6f f133
* f134 = MA_RES_pq20; expected 4468596722.047
quietly summarize value if role == "MA_RES_pq20"
scalar f134 = r(sum)
display "MA_RES_pq20 = " %20.6f f134
* f135 = MA_RES_q20; expected 20345178.009999998
quietly summarize value if role == "MA_RES_q20"
scalar f135 = r(sum)
display "MA_RES_q20 = " %20.6f f135
* f136 = MA_RES_p20; expected 219.63910661536653
scalar f136 = f134/f135
display "MA_RES_p20 = " %20.6f f136
* f137 = MA_RES_pq25; expected 6342867131.121
quietly summarize value if role == "MA_RES_pq25"
scalar f137 = r(sum)
display "MA_RES_pq25 = " %20.6f f137
* f138 = MA_RES_q25; expected 20861216.0
quietly summarize value if role == "MA_RES_q25"
scalar f138 = r(sum)
display "MA_RES_q25 = " %20.6f f138
* f139 = MA_RES_p25; expected 304.050690579159
scalar f139 = f137/f138
display "MA_RES_p25 = " %20.6f f139
* f140 = MA_RES_pct; expected 38.43194650741981
scalar f140 = (f139/f136-1)*100
display "MA_RES_pct = " %20.6f f140
* f141 = MD_RES_pq20; expected 3551717231.127
quietly summarize value if role == "MD_RES_pq20"
scalar f141 = r(sum)
display "MD_RES_pq20 = " %20.6f f141
* f142 = MD_RES_q20; expected 27306375.0
quietly summarize value if role == "MD_RES_q20"
scalar f142 = r(sum)
display "MD_RES_q20 = " %20.6f f142
* f143 = MD_RES_p20; expected 130.0691589830946
scalar f143 = f141/f142
display "MD_RES_p20 = " %20.6f f143
* f144 = MD_RES_pq25; expected 5469012725.708
quietly summarize value if role == "MD_RES_pq25"
scalar f144 = r(sum)
display "MD_RES_pq25 = " %20.6f f144
* f145 = MD_RES_q25; expected 28008354.01
quietly summarize value if role == "MD_RES_q25"
scalar f145 = r(sum)
display "MD_RES_q25 = " %20.6f f145
* f146 = MD_RES_p25; expected 195.2636246940953
scalar f146 = f144/f145
display "MD_RES_p25 = " %20.6f f146
* f147 = MD_RES_pct; expected 50.12292400497045
scalar f147 = (f146/f143-1)*100
display "MD_RES_pct = " %20.6f f147
* f148 = ME_RES_pq20; expected 824614250.181
quietly summarize value if role == "ME_RES_pq20"
scalar f148 = r(sum)
display "ME_RES_pq20 = " %20.6f f148
* f149 = ME_RES_q20; expected 4905263.01
quietly summarize value if role == "ME_RES_q20"
scalar f149 = r(sum)
display "ME_RES_q20 = " %20.6f f149
* f150 = ME_RES_p20; expected 168.10806036290398
scalar f150 = f148/f149
display "ME_RES_p20 = " %20.6f f150
* f151 = ME_RES_pq25; expected 1327636832.633
quietly summarize value if role == "ME_RES_pq25"
scalar f151 = r(sum)
display "ME_RES_pq25 = " %20.6f f151
* f152 = ME_RES_q25; expected 4793977.02
quietly summarize value if role == "ME_RES_q25"
scalar f152 = r(sum)
display "ME_RES_q25 = " %20.6f f152
* f153 = ME_RES_p25; expected 276.93850577385535
scalar f153 = f151/f152
display "ME_RES_p25 = " %20.6f f153
* f154 = ME_RES_pct; expected 64.7383862356232
scalar f154 = (f153/f150-1)*100
display "ME_RES_pct = " %20.6f f154
* f155 = MI_RES_pq20; expected 5831593296.853
quietly summarize value if role == "MI_RES_pq20"
scalar f155 = r(sum)
display "MI_RES_pq20 = " %20.6f f155
* f156 = MI_RES_q20; expected 35862911.79
quietly summarize value if role == "MI_RES_q20"
scalar f156 = r(sum)
display "MI_RES_q20 = " %20.6f f156
* f157 = MI_RES_p20; expected 162.60791457761886
scalar f157 = f155/f156
display "MI_RES_p20 = " %20.6f f157
* f158 = MI_RES_pq25; expected 6925854547.575
quietly summarize value if role == "MI_RES_pq25"
scalar f158 = r(sum)
display "MI_RES_pq25 = " %20.6f f158
* f159 = MI_RES_q25; expected 34574788.01
quietly summarize value if role == "MI_RES_q25"
scalar f159 = r(sum)
display "MI_RES_q25 = " %20.6f f159
* f160 = MI_RES_p25; expected 200.3151702787548
scalar f160 = f158/f159
display "MI_RES_p25 = " %20.6f f160
* f161 = MI_RES_pct; expected 23.189065427154752
scalar f161 = (f160/f157-1)*100
display "MI_RES_pct = " %20.6f f161
* f162 = MN_RES_pq20; expected 3019995579.9639997
quietly summarize value if role == "MN_RES_pq20"
scalar f162 = r(sum)
display "MN_RES_pq20 = " %20.6f f162
* f163 = MN_RES_q20; expected 22935672.02
quietly summarize value if role == "MN_RES_q20"
scalar f163 = r(sum)
display "MN_RES_q20 = " %20.6f f163
* f164 = MN_RES_p20; expected 131.67242613735283
scalar f164 = f162/f163
display "MN_RES_p20 = " %20.6f f164
* f165 = MN_RES_pq25; expected 3678994163.097
quietly summarize value if role == "MN_RES_pq25"
scalar f165 = r(sum)
display "MN_RES_pq25 = " %20.6f f165
* f166 = MN_RES_q25; expected 23246776.0
quietly summarize value if role == "MN_RES_q25"
scalar f166 = r(sum)
display "MN_RES_q25 = " %20.6f f166
* f167 = MN_RES_p25; expected 158.2582532346421
scalar f167 = f165/f166
display "MN_RES_p25 = " %20.6f f167
* f168 = MN_RES_pct; expected 20.19088420954325
scalar f168 = (f167/f164-1)*100
display "MN_RES_pct = " %20.6f f168
* f169 = MO_RES_pq20; expected 3922350922.011
quietly summarize value if role == "MO_RES_pq20"
scalar f169 = r(sum)
display "MO_RES_pq20 = " %20.6f f169
* f170 = MO_RES_q20; expected 34950370.0
quietly summarize value if role == "MO_RES_q20"
scalar f170 = r(sum)
display "MO_RES_q20 = " %20.6f f170
* f171 = MO_RES_p20; expected 112.22630610236745
scalar f171 = f169/f170
display "MO_RES_p20 = " %20.6f f171
* f172 = MO_RES_pq25; expected 4890236925.344
quietly summarize value if role == "MO_RES_pq25"
scalar f172 = r(sum)
display "MO_RES_pq25 = " %20.6f f172
* f173 = MO_RES_q25; expected 36770042.02
quietly summarize value if role == "MO_RES_q25"
scalar f173 = r(sum)
display "MO_RES_q25 = " %20.6f f173
* f174 = MO_RES_p25; expected 132.9951410630452
scalar f174 = f172/f173
display "MO_RES_p25 = " %20.6f f174
* f175 = MO_RES_pct; expected 18.506209178562294
scalar f175 = (f174/f171-1)*100
display "MO_RES_pct = " %20.6f f175
* f176 = MS_RES_pq20; expected 2010631516.079
quietly summarize value if role == "MS_RES_pq20"
scalar f176 = r(sum)
display "MS_RES_pq20 = " %20.6f f176
* f177 = MS_RES_q20; expected 17994833.01
quietly summarize value if role == "MS_RES_q20"
scalar f177 = r(sum)
display "MS_RES_q20 = " %20.6f f177
* f178 = MS_RES_p20; expected 111.73382464631162
scalar f178 = f176/f177
display "MS_RES_p20 = " %20.6f f178
* f179 = MS_RES_pq25; expected 2685985729.547
quietly summarize value if role == "MS_RES_pq25"
scalar f179 = r(sum)
display "MS_RES_pq25 = " %20.6f f179
* f180 = MS_RES_q25; expected 19147827.009999998
quietly summarize value if role == "MS_RES_q25"
scalar f180 = r(sum)
display "MS_RES_q25 = " %20.6f f180
* f181 = MS_RES_p25; expected 140.2762688499451
scalar f181 = f179/f180
display "MS_RES_p25 = " %20.6f f181
* f182 = MS_RES_pct; expected 25.54503463385711
scalar f182 = (f181/f178-1)*100
display "MS_RES_pct = " %20.6f f182
* f183 = MT_RES_pq20; expected 604839806.539
quietly summarize value if role == "MT_RES_pq20"
scalar f183 = r(sum)
display "MT_RES_pq20 = " %20.6f f183
* f184 = MT_RES_q20; expected 5379965.01
quietly summarize value if role == "MT_RES_q20"
scalar f184 = r(sum)
display "MT_RES_q20 = " %20.6f f184
* f185 = MT_RES_p20; expected 112.42448703936832
scalar f185 = f183/f184
display "MT_RES_p20 = " %20.6f f185
* f186 = MT_RES_pq25; expected 752393092.26
quietly summarize value if role == "MT_RES_pq25"
scalar f186 = r(sum)
display "MT_RES_pq25 = " %20.6f f186
* f187 = MT_RES_q25; expected 5790124.99
quietly summarize value if role == "MT_RES_q25"
scalar f187 = r(sum)
display "MT_RES_q25 = " %20.6f f187
* f188 = MT_RES_p25; expected 129.94418834816898
scalar f188 = f186/f187
display "MT_RES_p25 = " %20.6f f188
* f189 = MT_RES_pct; expected 15.583527904081684
scalar f189 = (f188/f185-1)*100
display "MT_RES_pct = " %20.6f f189
* f190 = NC_RES_pq20; expected 6672621524.077
quietly summarize value if role == "NC_RES_pq20"
scalar f190 = r(sum)
display "NC_RES_pq20 = " %20.6f f190
* f191 = NC_RES_q20; expected 58641572.01
quietly summarize value if role == "NC_RES_q20"
scalar f191 = r(sum)
display "NC_RES_q20 = " %20.6f f191
* f192 = NC_RES_p20; expected 113.78653906036378
scalar f192 = f190/f191
display "NC_RES_p20 = " %20.6f f192
* f193 = NC_RES_pq25; expected 9053872596.309
quietly summarize value if role == "NC_RES_pq25"
scalar f193 = r(sum)
display "NC_RES_pq25 = " %20.6f f193
* f194 = NC_RES_q25; expected 64684660.03
quietly summarize value if role == "NC_RES_q25"
scalar f194 = r(sum)
display "NC_RES_q25 = " %20.6f f194
* f195 = NC_RES_p25; expected 139.96939293040913
scalar f195 = f193/f194
display "NC_RES_p25 = " %20.6f f195
* f196 = NC_RES_pct; expected 23.010502020942347
scalar f196 = (f195/f192-1)*100
display "NC_RES_pct = " %20.6f f196
* f197 = ND_RES_pq20; expected 526635518.249
quietly summarize value if role == "ND_RES_pq20"
scalar f197 = r(sum)
display "ND_RES_pq20 = " %20.6f f197
* f198 = ND_RES_q20; expected 5046550.98
quietly summarize value if role == "ND_RES_q20"
scalar f198 = r(sum)
display "ND_RES_q20 = " %20.6f f198
* f199 = ND_RES_p20; expected 104.3555331821893
scalar f199 = f197/f198
display "ND_RES_p20 = " %20.6f f199
* f200 = ND_RES_pq25; expected 606970252.665
quietly summarize value if role == "ND_RES_pq25"
scalar f200 = r(sum)
display "ND_RES_pq25 = " %20.6f f200
* f201 = ND_RES_q25; expected 5137259.02
quietly summarize value if role == "ND_RES_q25"
scalar f201 = r(sum)
display "ND_RES_q25 = " %20.6f f201
* f202 = ND_RES_p25; expected 118.15060332795912
scalar f202 = f200/f201
display "ND_RES_p25 = " %20.6f f202
* f203 = ND_RES_pct; expected 13.219299183384624
scalar f203 = (f202/f199-1)*100
display "ND_RES_pct = " %20.6f f203
* f204 = NE_RES_pq20; expected 1135261003.522
quietly summarize value if role == "NE_RES_pq20"
scalar f204 = r(sum)
display "NE_RES_pq20 = " %20.6f f204
* f205 = NE_RES_q20; expected 10514944.01
quietly summarize value if role == "NE_RES_q20"
scalar f205 = r(sum)
display "NE_RES_q20 = " %20.6f f205
* f206 = NE_RES_p20; expected 107.96643352949248
scalar f206 = f204/f205
display "NE_RES_p20 = " %20.6f f206
* f207 = NE_RES_pq25; expected 1288307597.514
quietly summarize value if role == "NE_RES_pq25"
scalar f207 = r(sum)
display "NE_RES_pq25 = " %20.6f f207
* f208 = NE_RES_q25; expected 10687424.02
quietly summarize value if role == "NE_RES_q25"
scalar f208 = r(sum)
display "NE_RES_q25 = " %20.6f f208
* f209 = NE_RES_p25; expected 120.5442579150144
scalar f209 = f207/f208
display "NE_RES_p25 = " %20.6f f209
* f210 = NE_RES_pct; expected 11.649754441584026
scalar f210 = (f209/f206-1)*100
display "NE_RES_pct = " %20.6f f210
* f211 = NH_RES_pq20; expected 911954867.299
quietly summarize value if role == "NH_RES_pq20"
scalar f211 = r(sum)
display "NH_RES_pq20 = " %20.6f f211
* f212 = NH_RES_q20; expected 4790374.01
quietly summarize value if role == "NH_RES_q20"
scalar f212 = r(sum)
display "NH_RES_q20 = " %20.6f f212
* f213 = NH_RES_p20; expected 190.37237288680933
scalar f213 = f211/f212
display "NH_RES_p20 = " %20.6f f213
* f214 = NH_RES_pq25; expected 1239444210.243
quietly summarize value if role == "NH_RES_pq25"
scalar f214 = r(sum)
display "NH_RES_pq25 = " %20.6f f214
* f215 = NH_RES_q25; expected 5053198.02
quietly summarize value if role == "NH_RES_q25"
scalar f215 = r(sum)
display "NH_RES_q25 = " %20.6f f215
* f216 = NH_RES_p25; expected 245.27916882287548
scalar f216 = f214/f215
display "NH_RES_p25 = " %20.6f f216
* f217 = NH_RES_pct; expected 28.841787862103473
scalar f217 = (f216/f213-1)*100
display "NH_RES_pct = " %20.6f f217
* f218 = NJ_RES_pq20; expected 4756647211.999
quietly summarize value if role == "NJ_RES_pq20"
scalar f218 = r(sum)
display "NJ_RES_pq20 = " %20.6f f218
* f219 = NJ_RES_q20; expected 29676857.0
quietly summarize value if role == "NJ_RES_q20"
scalar f219 = r(sum)
display "NJ_RES_q20 = " %20.6f f219
* f220 = NJ_RES_p20; expected 160.28136712721968
scalar f220 = f218/f219
display "NJ_RES_p20 = " %20.6f f220
* f221 = NJ_RES_pq25; expected 6836345000.284
quietly summarize value if role == "NJ_RES_pq25"
scalar f221 = r(sum)
display "NJ_RES_pq25 = " %20.6f f221
* f222 = NJ_RES_q25; expected 30403688.0
quietly summarize value if role == "NJ_RES_q25"
scalar f222 = r(sum)
display "NJ_RES_q25 = " %20.6f f222
* f223 = NJ_RES_p25; expected 224.85249158865201
scalar f223 = f221/f222
display "NJ_RES_p25 = " %20.6f f223
* f224 = NJ_RES_pct; expected 40.286107873150634
scalar f224 = (f223/f220-1)*100
display "NJ_RES_pct = " %20.6f f224
* f225 = NM_RES_pq20; expected 942113111.77
quietly summarize value if role == "NM_RES_pq20"
scalar f225 = r(sum)
display "NM_RES_pq20 = " %20.6f f225
* f226 = NM_RES_q20; expected 7282079.0
quietly summarize value if role == "NM_RES_q20"
scalar f226 = r(sum)
display "NM_RES_q20 = " %20.6f f226
* f227 = NM_RES_p20; expected 129.37419544198846
scalar f227 = f225/f226
display "NM_RES_p20 = " %20.6f f227
* f228 = NM_RES_pq25; expected 1074816815.47
quietly summarize value if role == "NM_RES_pq25"
scalar f228 = r(sum)
display "NM_RES_pq25 = " %20.6f f228
* f229 = NM_RES_q25; expected 7239364.01
quietly summarize value if role == "NM_RES_q25"
scalar f229 = r(sum)
display "NM_RES_q25 = " %20.6f f229
* f230 = NM_RES_p25; expected 148.46840329969817
scalar f230 = f228/f229
display "NM_RES_p25 = " %20.6f f230
* f231 = NM_RES_pct; expected 14.75889978869207
scalar f231 = (f230/f227-1)*100
display "NM_RES_pct = " %20.6f f231
* f232 = NV_RES_pq20; expected 1624539760.702
quietly summarize value if role == "NV_RES_pq20"
scalar f232 = r(sum)
display "NV_RES_pq20 = " %20.6f f232
* f233 = NV_RES_q20; expected 14321607.01
quietly summarize value if role == "NV_RES_q20"
scalar f233 = r(sum)
display "NV_RES_q20 = " %20.6f f233
* f234 = NV_RES_p20; expected 113.43278443317654
scalar f234 = f232/f233
display "NV_RES_p20 = " %20.6f f234
* f235 = NV_RES_pq25; expected 1844394713.355
quietly summarize value if role == "NV_RES_pq25"
scalar f235 = r(sum)
display "NV_RES_pq25 = " %20.6f f235
* f236 = NV_RES_q25; expected 13905209.02
quietly summarize value if role == "NV_RES_q25"
scalar f236 = r(sum)
display "NV_RES_q25 = " %20.6f f236
* f237 = NV_RES_p25; expected 132.6405601456396
scalar f237 = f235/f236
display "NV_RES_p25 = " %20.6f f237
* f238 = NV_RES_pct; expected 16.93317836500645
scalar f238 = (f237/f234-1)*100
display "NV_RES_pct = " %20.6f f238
* f239 = NY_RES_pq20; expected 9597061469.562
quietly summarize value if role == "NY_RES_pq20"
scalar f239 = r(sum)
display "NY_RES_pq20 = " %20.6f f239
* f240 = NY_RES_q20; expected 52257144.01
quietly summarize value if role == "NY_RES_q20"
scalar f240 = r(sum)
display "NY_RES_q20 = " %20.6f f240
* f241 = NY_RES_p20; expected 183.65070750375287
scalar f241 = f239/f240
display "NY_RES_p20 = " %20.6f f241
* f242 = NY_RES_pq25; expected 13858070069.386
quietly summarize value if role == "NY_RES_pq25"
scalar f242 = r(sum)
display "NY_RES_pq25 = " %20.6f f242
* f243 = NY_RES_q25; expected 52505369.04
quietly summarize value if role == "NY_RES_q25"
scalar f243 = r(sum)
display "NY_RES_q25 = " %20.6f f243
* f244 = NY_RES_p25; expected 263.9362473355544
scalar f244 = f242/f243
display "NY_RES_p25 = " %20.6f f244
* f245 = NY_RES_pct; expected 43.71643372523404
scalar f245 = (f244/f241-1)*100
display "NY_RES_pct = " %20.6f f245
* f246 = OH_RES_pq20; expected 6457497824.651
quietly summarize value if role == "OH_RES_pq20"
scalar f246 = r(sum)
display "OH_RES_pq20 = " %20.6f f246
* f247 = OH_RES_q20; expected 52552770.0
quietly summarize value if role == "OH_RES_q20"
scalar f247 = r(sum)
display "OH_RES_q20 = " %20.6f f247
* f248 = OH_RES_p20; expected 122.8764501785729
scalar f248 = f246/f247
display "OH_RES_p20 = " %20.6f f248
* f249 = OH_RES_pq25; expected 9130668414.32
quietly summarize value if role == "OH_RES_pq25"
scalar f249 = r(sum)
display "OH_RES_pq25 = " %20.6f f249
* f250 = OH_RES_q25; expected 54014836.019999996
quietly summarize value if role == "OH_RES_q25"
scalar f250 = r(sum)
display "OH_RES_q25 = " %20.6f f250
* f251 = OH_RES_p25; expected 169.04000987690122
scalar f251 = f249/f250
display "OH_RES_p25 = " %20.6f f251
* f252 = OH_RES_pct; expected 37.5690863719127
scalar f252 = (f251/f248-1)*100
display "OH_RES_pct = " %20.6f f252
* f253 = OK_RES_pq20; expected 2349812147.126
quietly summarize value if role == "OK_RES_pq20"
scalar f253 = r(sum)
display "OK_RES_pq20 = " %20.6f f253
* f254 = OK_RES_q20; expected 23232473.0
quietly summarize value if role == "OK_RES_q20"
scalar f254 = r(sum)
display "OK_RES_q20 = " %20.6f f254
* f255 = OK_RES_p20; expected 101.14343604858595
scalar f255 = f253/f254
display "OK_RES_p20 = " %20.6f f255
* f256 = OK_RES_pq25; expected 3199542945.321
quietly summarize value if role == "OK_RES_pq25"
scalar f256 = r(sum)
display "OK_RES_pq25 = " %20.6f f256
* f257 = OK_RES_q25; expected 24229540.03
quietly summarize value if role == "OK_RES_q25"
scalar f257 = r(sum)
display "OK_RES_q25 = " %20.6f f257
* f258 = OK_RES_p25; expected 132.05132831079172
scalar f258 = f256/f257
display "OK_RES_p25 = " %20.6f f258
* f259 = OK_RES_pct; expected 30.558475635886673
scalar f259 = (f258/f255-1)*100
display "OK_RES_pct = " %20.6f f259
* f260 = OR_RES_pq20; expected 2191999988.281
quietly summarize value if role == "OR_RES_pq20"
scalar f260 = r(sum)
display "OR_RES_pq20 = " %20.6f f260
* f261 = OR_RES_q20; expected 19628011.0
quietly summarize value if role == "OR_RES_q20"
scalar f261 = r(sum)
display "OR_RES_q20 = " %20.6f f261
* f262 = OR_RES_p20; expected 111.67713265908604
scalar f262 = f260/f261
display "OR_RES_p20 = " %20.6f f262
* f263 = OR_RES_pq25; expected 3035423691.349
quietly summarize value if role == "OR_RES_pq25"
scalar f263 = r(sum)
display "OR_RES_pq25 = " %20.6f f263
* f264 = OR_RES_q25; expected 19630147.990000002
quietly summarize value if role == "OR_RES_q25"
scalar f264 = r(sum)
display "OR_RES_q25 = " %20.6f f264
* f265 = OR_RES_p25; expected 154.63070848448552
scalar f265 = f263/f264
display "OR_RES_p25 = " %20.6f f265
* f266 = OR_RES_pct; expected 38.46228390956525
scalar f266 = (f265/f262-1)*100
display "OR_RES_pct = " %20.6f f266
* f267 = PA_RES_pq20; expected 7511620584.229
quietly summarize value if role == "PA_RES_pq20"
scalar f267 = r(sum)
display "PA_RES_pq20 = " %20.6f f267
* f268 = PA_RES_q20; expected 55307093.01
quietly summarize value if role == "PA_RES_q20"
scalar f268 = r(sum)
display "PA_RES_q20 = " %20.6f f268
* f269 = PA_RES_p20; expected 135.8165865429021
scalar f269 = f267/f268
display "PA_RES_p20 = " %20.6f f269
* f270 = PA_RES_pq25; expected 10814328261.534
quietly summarize value if role == "PA_RES_pq25"
scalar f270 = r(sum)
display "PA_RES_pq25 = " %20.6f f270
* f271 = PA_RES_q25; expected 56056917.019999996
quietly summarize value if role == "PA_RES_q25"
scalar f271 = r(sum)
display "PA_RES_q25 = " %20.6f f271
* f272 = PA_RES_p25; expected 192.91692865798635
scalar f272 = f270/f271
display "PA_RES_p25 = " %20.6f f272
* f273 = PA_RES_pct; expected 42.0422450368735
scalar f273 = (f272/f269-1)*100
display "PA_RES_pct = " %20.6f f273
* f274 = RI_RES_pq20; expected 692787770.985
quietly summarize value if role == "RI_RES_pq20"
scalar f274 = r(sum)
display "RI_RES_pq20 = " %20.6f f274
* f275 = RI_RES_q20; expected 3148021.02
quietly summarize value if role == "RI_RES_q20"
scalar f275 = r(sum)
display "RI_RES_q20 = " %20.6f f275
* f276 = RI_RES_p20; expected 220.07088471887013
scalar f276 = f274/f275
display "RI_RES_p20 = " %20.6f f276
* f277 = RI_RES_pq25; expected 923968809.873
quietly summarize value if role == "RI_RES_pq25"
scalar f277 = r(sum)
display "RI_RES_pq25 = " %20.6f f277
* f278 = RI_RES_q25; expected 3134178.0100000002
quietly summarize value if role == "RI_RES_q25"
scalar f278 = r(sum)
display "RI_RES_q25 = " %20.6f f278
* f279 = RI_RES_p25; expected 294.8041901018251
scalar f279 = f277/f278
display "RI_RES_p25 = " %20.6f f279
* f280 = RI_RES_pct; expected 33.958742647135324
scalar f280 = (f279/f276-1)*100
display "RI_RES_pct = " %20.6f f280
* f281 = SC_RES_pq20; expected 3941396788.429
quietly summarize value if role == "SC_RES_pq20"
scalar f281 = r(sum)
display "SC_RES_pq20 = " %20.6f f281
* f282 = SC_RES_q20; expected 30826017.01
quietly summarize value if role == "SC_RES_q20"
scalar f282 = r(sum)
display "SC_RES_q20 = " %20.6f f282
* f283 = SC_RES_p20; expected 127.85942430221866
scalar f283 = f281/f282
display "SC_RES_p20 = " %20.6f f283
* f284 = SC_RES_pq25; expected 5086631100.199
quietly summarize value if role == "SC_RES_pq25"
scalar f284 = r(sum)
display "SC_RES_pq25 = " %20.6f f284
* f285 = SC_RES_q25; expected 33649192.01
quietly summarize value if role == "SC_RES_q25"
scalar f285 = r(sum)
display "SC_RES_q25 = " %20.6f f285
* f286 = SC_RES_p25; expected 151.16651534121044
scalar f286 = f284/f285
display "SC_RES_p25 = " %20.6f f286
* f287 = SC_RES_pct; expected 18.22868448390733
scalar f287 = (f286/f283-1)*100
display "SC_RES_pct = " %20.6f f287
* f288 = SD_RES_pq20; expected 595480570.6340001
quietly summarize value if role == "SD_RES_pq20"
scalar f288 = r(sum)
display "SD_RES_pq20 = " %20.6f f288
* f289 = SD_RES_q20; expected 5070024.01
quietly summarize value if role == "SD_RES_q20"
scalar f289 = r(sum)
display "SD_RES_q20 = " %20.6f f289
* f290 = SD_RES_p20; expected 117.45123286585779
scalar f290 = f288/f289
display "SD_RES_p20 = " %20.6f f290
* f291 = SD_RES_pq25; expected 701729684.395
quietly summarize value if role == "SD_RES_pq25"
scalar f291 = r(sum)
display "SD_RES_pq25 = " %20.6f f291
* f292 = SD_RES_q25; expected 5266829.01
quietly summarize value if role == "SD_RES_q25"
scalar f292 = r(sum)
display "SD_RES_q25 = " %20.6f f292
* f293 = SD_RES_p25; expected 133.23570654423048
scalar f293 = f291/f292
display "SD_RES_p25 = " %20.6f f293
* f294 = SD_RES_pct; expected 13.439172406474697
scalar f294 = (f293/f290-1)*100
display "SD_RES_pct = " %20.6f f294
* f295 = TN_RES_pq20; expected 4420059798.898
quietly summarize value if role == "TN_RES_pq20"
scalar f295 = r(sum)
display "TN_RES_pq20 = " %20.6f f295
* f296 = TN_RES_q20; expected 41084911.0
quietly summarize value if role == "TN_RES_q20"
scalar f296 = r(sum)
display "TN_RES_q20 = " %20.6f f296
* f297 = TN_RES_p20; expected 107.58353106565083
scalar f297 = f295/f296
display "TN_RES_p20 = " %20.6f f297
* f298 = TN_RES_pq25; expected 5990733008.464
quietly summarize value if role == "TN_RES_pq25"
scalar f298 = r(sum)
display "TN_RES_pq25 = " %20.6f f298
* f299 = TN_RES_q25; expected 45320108.0
quietly summarize value if role == "TN_RES_q25"
scalar f299 = r(sum)
display "TN_RES_q25 = " %20.6f f299
* f300 = TN_RES_p25; expected 132.1870858839083
scalar f300 = f298/f299
display "TN_RES_p25 = " %20.6f f300
* f301 = TN_RES_pct; expected 22.869257566238097
scalar f301 = (f300/f297-1)*100
display "TN_RES_pct = " %20.6f f301
* f302 = TX_RES_pq20; expected 18319269569.422
quietly summarize value if role == "TX_RES_pq20"
scalar f302 = r(sum)
display "TX_RES_pq20 = " %20.6f f302
* f303 = TX_RES_q20; expected 156414819.0
quietly summarize value if role == "TX_RES_q20"
scalar f303 = r(sum)
display "TX_RES_q20 = " %20.6f f303
* f304 = TX_RES_p20; expected 117.11978242561531
scalar f304 = f302/f303
display "TX_RES_p20 = " %20.6f f304
* f305 = TX_RES_pq25; expected 26243447827.356
quietly summarize value if role == "TX_RES_pq25"
scalar f305 = r(sum)
display "TX_RES_pq25 = " %20.6f f305
* f306 = TX_RES_q25; expected 170458129.01
quietly summarize value if role == "TX_RES_q25"
scalar f306 = r(sum)
display "TX_RES_q25 = " %20.6f f306
* f307 = TX_RES_p25; expected 153.95832384043368
scalar f307 = f305/f306
display "TX_RES_p25 = " %20.6f f307
* f308 = TX_RES_pct; expected 31.45373108784173
scalar f308 = (f307/f304-1)*100
display "TX_RES_pct = " %20.6f f308
* f309 = US_RES_pq20; expected 192679935347.386
quietly summarize value if role == "US_RES_pq20"
scalar f309 = r(sum)
display "US_RES_pq20 = " %20.6f f309
* f310 = US_RES_q20; expected 1464605045.79
quietly summarize value if role == "US_RES_q20"
scalar f310 = r(sum)
display "US_RES_q20 = " %20.6f f310
* f311 = US_RES_p20; expected 131.5576072206248
scalar f311 = f309/f310
display "US_RES_p20 = " %20.6f f311
* f312 = US_RES_pq25; expected 261835539167.582
quietly summarize value if role == "US_RES_pq25"
scalar f312 = r(sum)
display "US_RES_pq25 = " %20.6f f312
* f313 = US_RES_q25; expected 1519150969.1
quietly summarize value if role == "US_RES_q25"
scalar f313 = r(sum)
display "US_RES_q25 = " %20.6f f313
* f314 = US_RES_p25; expected 172.35649681525916
scalar f314 = f312/f313
display "US_RES_p25 = " %20.6f f314
* f315 = US_RES_pct; expected 31.012185807099545
scalar f315 = (f314/f311-1)*100
display "US_RES_pct = " %20.6f f315
* f316 = UT_RES_pq20; expected 1100668538.391
quietly summarize value if role == "UT_RES_pq20"
scalar f316 = r(sum)
display "UT_RES_pq20 = " %20.6f f316
* f317 = UT_RES_q20; expected 10546793.0
quietly summarize value if role == "UT_RES_q20"
scalar f317 = r(sum)
display "UT_RES_q20 = " %20.6f f317
* f318 = UT_RES_p20; expected 104.36049502355834
scalar f318 = f316/f317
display "UT_RES_p20 = " %20.6f f318
* f319 = UT_RES_pq25; expected 1551786535.598
quietly summarize value if role == "UT_RES_pq25"
scalar f319 = r(sum)
display "UT_RES_pq25 = " %20.6f f319
* f320 = UT_RES_q25; expected 11922485.01
quietly summarize value if role == "UT_RES_q25"
scalar f320 = r(sum)
display "UT_RES_q25 = " %20.6f f320
* f321 = UT_RES_p25; expected 130.15629999085235
scalar f321 = f319/f320
display "UT_RES_p25 = " %20.6f f321
* f322 = UT_RES_pct; expected 24.717978734645584
scalar f322 = (f321/f318-1)*100
display "UT_RES_pct = " %20.6f f322
* f323 = VA_RES_pq20; expected 5543022179.436
quietly summarize value if role == "VA_RES_pq20"
scalar f323 = r(sum)
display "VA_RES_pq20 = " %20.6f f323
* f324 = VA_RES_q20; expected 46088846.01
quietly summarize value if role == "VA_RES_q20"
scalar f324 = r(sum)
display "VA_RES_q20 = " %20.6f f324
* f325 = VA_RES_p20; expected 120.26819196630174
scalar f325 = f323/f324
display "VA_RES_p20 = " %20.6f f325
* f326 = VA_RES_pq25; expected 7209077174.777
quietly summarize value if role == "VA_RES_pq25"
scalar f326 = r(sum)
display "VA_RES_pq25 = " %20.6f f326
* f327 = VA_RES_q25; expected 47172714.01
quietly summarize value if role == "VA_RES_q25"
scalar f327 = r(sum)
display "VA_RES_q25 = " %20.6f f327
* f328 = VA_RES_p25; expected 152.82303183252867
scalar f328 = f326/f327
display "VA_RES_p25 = " %20.6f f328
* f329 = VA_RES_pct; expected 27.0685368541572
scalar f329 = (f328/f325-1)*100
display "VA_RES_pct = " %20.6f f329
* f330 = VT_RES_pq20; expected 421348993.579
quietly summarize value if role == "VT_RES_pq20"
scalar f330 = r(sum)
display "VT_RES_pq20 = " %20.6f f330
* f331 = VT_RES_q20; expected 2157000.99
quietly summarize value if role == "VT_RES_q20"
scalar f331 = r(sum)
display "VT_RES_q20 = " %20.6f f331
* f332 = VT_RES_p20; expected 195.3401948039903
scalar f332 = f330/f331
display "VT_RES_p20 = " %20.6f f332
* f333 = VT_RES_pq25; expected 507809630.502
quietly summarize value if role == "VT_RES_pq25"
scalar f333 = r(sum)
display "VT_RES_pq25 = " %20.6f f333
* f334 = VT_RES_q25; expected 2228407.0
quietly summarize value if role == "VT_RES_q25"
scalar f334 = r(sum)
display "VT_RES_q25 = " %20.6f f334
* f335 = VT_RES_p25; expected 227.88010919998007
scalar f335 = f333/f334
display "VT_RES_p25 = " %20.6f f335
* f336 = VT_RES_pct; expected 16.65807409920994
scalar f336 = (f335/f332-1)*100
display "VT_RES_pct = " %20.6f f336
* f337 = WA_RES_pq20; expected 3638626660.221
quietly summarize value if role == "WA_RES_pq20"
scalar f337 = r(sum)
display "WA_RES_pq20 = " %20.6f f337
* f338 = WA_RES_q20; expected 36858797.99
quietly summarize value if role == "WA_RES_q20"
scalar f338 = r(sum)
display "WA_RES_q20 = " %20.6f f338
* f339 = WA_RES_p20; expected 98.7179956657344
scalar f339 = f337/f338
display "WA_RES_p20 = " %20.6f f339
* f340 = WA_RES_pq25; expected 5087007044.979
quietly summarize value if role == "WA_RES_pq25"
scalar f340 = r(sum)
display "WA_RES_pq25 = " %20.6f f340
* f341 = WA_RES_q25; expected 38623803.99
quietly summarize value if role == "WA_RES_q25"
scalar f341 = r(sum)
display "WA_RES_q25 = " %20.6f f341
* f342 = WA_RES_p25; expected 131.70652601427
scalar f342 = f340/f341
display "WA_RES_p25 = " %20.6f f342
* f343 = WA_RES_pct; expected 33.41693692833565
scalar f343 = (f342/f339-1)*100
display "WA_RES_pct = " %20.6f f343
* f344 = WI_RES_pq20; expected 3271896030.519
quietly summarize value if role == "WI_RES_pq20"
scalar f344 = r(sum)
display "WI_RES_pq20 = " %20.6f f344
* f345 = WI_RES_q20; expected 22846734.03
quietly summarize value if role == "WI_RES_q20"
scalar f345 = r(sum)
display "WI_RES_q20 = " %20.6f f345
* f346 = WI_RES_p20; expected 143.21066749508617
scalar f346 = f344/f345
display "WI_RES_p20 = " %20.6f f346
* f347 = WI_RES_pq25; expected 4150162405.752
quietly summarize value if role == "WI_RES_pq25"
scalar f347 = r(sum)
display "WI_RES_pq25 = " %20.6f f347
* f348 = WI_RES_q25; expected 22954686.0
quietly summarize value if role == "WI_RES_q25"
scalar f348 = r(sum)
display "WI_RES_q25 = " %20.6f f348
* f349 = WI_RES_p25; expected 180.79804732471618
scalar f349 = f347/f348
display "WI_RES_p25 = " %20.6f f349
* f350 = WI_RES_pct; expected 26.24621509491931
scalar f350 = (f349/f346-1)*100
display "WI_RES_pct = " %20.6f f350
* f351 = WV_RES_pq20; expected 1283955838.741
quietly summarize value if role == "WV_RES_pq20"
scalar f351 = r(sum)
display "WV_RES_pq20 = " %20.6f f351
* f352 = WV_RES_q20; expected 10877498.99
quietly summarize value if role == "WV_RES_q20"
scalar f352 = r(sum)
display "WV_RES_q20 = " %20.6f f352
* f353 = WV_RES_p20; expected 118.03778055243929
scalar f353 = f351/f352
display "WV_RES_p20 = " %20.6f f353
* f354 = WV_RES_pq25; expected 1717439761.766
quietly summarize value if role == "WV_RES_pq25"
scalar f354 = r(sum)
display "WV_RES_pq25 = " %20.6f f354
* f355 = WV_RES_q25; expected 11161711.01
quietly summarize value if role == "WV_RES_q25"
scalar f355 = r(sum)
display "WV_RES_q25 = " %20.6f f355
* f356 = WV_RES_p25; expected 153.8688611653994
scalar f356 = f354/f355
display "WV_RES_p25 = " %20.6f f356
* f357 = WV_RES_pct; expected 30.355603473111614
scalar f357 = (f356/f353-1)*100
display "WV_RES_pct = " %20.6f f357
* f358 = WY_RES_pq20; expected 319936002.749
quietly summarize value if role == "WY_RES_pq20"
scalar f358 = r(sum)
display "WY_RES_pq20 = " %20.6f f358
* f359 = WY_RES_q20; expected 2879528.02
quietly summarize value if role == "WY_RES_q20"
scalar f359 = r(sum)
display "WY_RES_q20 = " %20.6f f359
* f360 = WY_RES_p20; expected 111.10709829071224
scalar f360 = f358/f359
display "WY_RES_p20 = " %20.6f f360
* f361 = WY_RES_pq25; expected 391771356.076
quietly summarize value if role == "WY_RES_pq25"
scalar f361 = r(sum)
display "WY_RES_pq25 = " %20.6f f361
* f362 = WY_RES_q25; expected 2930750.99
quietly summarize value if role == "WY_RES_q25"
scalar f362 = r(sum)
display "WY_RES_q25 = " %20.6f f362
* f363 = WY_RES_p25; expected 133.67609783729867
scalar f363 = f361/f362
display "WY_RES_p25 = " %20.6f f363
* f364 = WY_RES_pct; expected 20.312833197690505
scalar f364 = (f363/f360-1)*100
display "WY_RES_pct = " %20.6f f364
