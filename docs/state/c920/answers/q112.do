* Reprint the figures of question q112 of chain 920 from q112.csv (Stata; not run here).
* How many homes have solar panels on the roof that feed the grid, state by state?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q112.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_now; expected 5176025.0
quietly summarize value if role == "us24"
scalar f1 = r(sum)
display "us_now = " %20.6f f1
* f2 = us_19; expected 2311899.0
quietly summarize value if role == "us19"
scalar f2 = r(sum)
display "us_19 = " %20.6f f2
* f3 = us_pct; expected 123.886294340713
scalar f3 = (f1/f2-1)*100
display "us_pct = " %20.6f f3
* f4 = top_now; expected 2100679.0
quietly summarize value if role == "us24"
scalar f4 = r(max)
display "top_now = " %20.6f f4
* f5 = top_state; expected CA
quietly summarize value if role == "us24"
levelsof label if role == "us24" & value == r(max), local(f5) clean
display "top_state = `f5'"
* f6 = pv19; expected 2283702.0
quietly summarize value if role == "pv19"
scalar f6 = r(sum)
display "pv19 = " %20.6f f6
* f7 = pv_share19_pct; expected 98.78035329398041
scalar f7 = f6/f2*100
display "pv_share19_pct = " %20.6f f7
* f8 = AK_now; expected 2771.0
quietly summarize value if role == "AK24"
scalar f8 = r(sum)
display "AK_now = " %20.6f f8
* f9 = AK_share_pct; expected 0.0535352901116204
scalar f9 = f8/f1*100
display "AK_share_pct = " %20.6f f9
* f10 = AL_now; expected 77.0
quietly summarize value if role == "AL24"
scalar f10 = r(sum)
display "AL_now = " %20.6f f10
* f11 = AL_share_pct; expected 0.0014876280543467235
scalar f11 = f10/f1*100
display "AL_share_pct = " %20.6f f11
* f12 = AR_now; expected 19659.0
quietly summarize value if role == "AR24"
scalar f12 = r(sum)
display "AR_now = " %20.6f f12
* f13 = AR_share_pct; expected 0.37980883013509403
scalar f13 = f12/f1*100
display "AR_share_pct = " %20.6f f13
* f14 = AZ_now; expected 317286.0
quietly summarize value if role == "AZ24"
scalar f14 = r(sum)
display "AZ_now = " %20.6f f14
* f15 = AZ_share_pct; expected 6.129916296772137
scalar f15 = f14/f1*100
display "AZ_share_pct = " %20.6f f15
* f16 = CA_now; expected 2100679.0
quietly summarize value if role == "CA24"
scalar f16 = r(sum)
display "CA_now = " %20.6f f16
* f17 = CA_share_pct; expected 40.58479238411716
scalar f17 = f16/f1*100
display "CA_share_pct = " %20.6f f17
* f18 = CO_now; expected 182390.0
quietly summarize value if role == "CO24"
scalar f18 = r(sum)
display "CO_now = " %20.6f f18
* f19 = CO_share_pct; expected 3.5237465043155702
scalar f19 = f18/f1*100
display "CO_share_pct = " %20.6f f19
* f20 = CT_now; expected 103856.0
quietly summarize value if role == "CT24"
scalar f20 = r(sum)
display "CT_now = " %20.6f f20
* f21 = CT_share_pct; expected 2.0064818079510824
scalar f21 = f20/f1*100
display "CT_share_pct = " %20.6f f21
* f22 = DC_now; expected 28371.0
quietly summarize value if role == "DC24"
scalar f22 = r(sum)
display "DC_now = " %20.6f f22
* f23 = DC_share_pct; expected 0.5481233185697519
scalar f23 = f22/f1*100
display "DC_share_pct = " %20.6f f23
* f24 = DE_now; expected 14174.0
quietly summarize value if role == "DE24"
scalar f24 = r(sum)
display "DE_now = " %20.6f f24
* f25 = DE_share_pct; expected 0.27383948106896705
scalar f25 = f24/f1*100
display "DE_share_pct = " %20.6f f25
* f26 = FL_now; expected 290580.0
quietly summarize value if role == "FL24"
scalar f26 = r(sum)
display "FL_now = " %20.6f f26
* f27 = FL_share_pct; expected 5.6139605198970255
scalar f27 = f26/f1*100
display "FL_share_pct = " %20.6f f27
* f28 = GA_now; expected 22579.0
quietly summarize value if role == "GA24"
scalar f28 = r(sum)
display "GA_now = " %20.6f f28
* f29 = GA_share_pct; expected 0.43622277713109964
scalar f29 = f28/f1*100
display "GA_share_pct = " %20.6f f29
* f30 = HI_now; expected 98447.0
quietly summarize value if role == "HI24"
scalar f30 = r(sum)
display "HI_now = " %20.6f f30
* f31 = HI_share_pct; expected 1.9019807670944404
scalar f31 = f30/f1*100
display "HI_share_pct = " %20.6f f31
* f32 = IA_now; expected 18554.0
quietly summarize value if role == "IA24"
scalar f32 = r(sum)
display "IA_now = " %20.6f f32
* f33 = IA_share_pct; expected 0.35846040156297543
scalar f33 = f32/f1*100
display "IA_share_pct = " %20.6f f33
* f34 = ID_now; expected 23062.0
quietly summarize value if role == "ID24"
scalar f34 = r(sum)
display "ID_now = " %20.6f f34
* f35 = ID_share_pct; expected 0.4455542621992745
scalar f35 = f34/f1*100
display "ID_share_pct = " %20.6f f35
* f36 = IL_now; expected 136536.0
quietly summarize value if role == "IL24"
scalar f36 = r(sum)
display "IL_now = " %20.6f f36
* f37 = IL_share_pct; expected 2.6378543380296655
scalar f37 = f36/f1*100
display "IL_share_pct = " %20.6f f37
* f38 = IN_now; expected 11166.0
quietly summarize value if role == "IN24"
scalar f38 = r(sum)
display "IN_now = " %20.6f f38
* f39 = IN_share_pct; expected 0.21572538772513658
scalar f39 = f38/f1*100
display "IN_share_pct = " %20.6f f39
* f40 = KS_now; expected 9665.0
quietly summarize value if role == "KS24"
scalar f40 = r(sum)
display "KS_now = " %20.6f f40
* f41 = KS_share_pct; expected 0.1867263005878063
scalar f41 = f40/f1*100
display "KS_share_pct = " %20.6f f41
* f42 = KY_now; expected 10137.0
quietly summarize value if role == "KY24"
scalar f42 = r(sum)
display "KY_now = " %20.6f f42
* f43 = KY_share_pct; expected 0.19584526736250307
scalar f43 = f42/f1*100
display "KY_share_pct = " %20.6f f43
* f44 = LA_now; expected 34424.0
quietly summarize value if role == "LA24"
scalar f44 = r(sum)
display "LA_now = " %20.6f f44
* f45 = LA_share_pct; expected 0.6650663395172938
scalar f45 = f44/f1*100
display "LA_share_pct = " %20.6f f45
* f46 = MA_now; expected 189826.0
quietly summarize value if role == "MA24"
scalar f46 = r(sum)
display "MA_now = " %20.6f f46
* f47 = MA_share_pct; expected 3.6674088707067685
scalar f47 = f46/f1*100
display "MA_share_pct = " %20.6f f47
* f48 = MD_now; expected 117422.0
quietly summarize value if role == "MD24"
scalar f48 = r(sum)
display "MD_now = " %20.6f f48
* f49 = MD_share_pct; expected 2.2685748233441685
scalar f49 = f48/f1*100
display "MD_share_pct = " %20.6f f49
* f50 = ME_now; expected 15328.0
quietly summarize value if role == "ME24"
scalar f50 = r(sum)
display "ME_now = " %20.6f f50
* f51 = ME_share_pct; expected 0.2961345820393062
scalar f51 = f50/f1*100
display "ME_share_pct = " %20.6f f51
* f52 = MI_now; expected 26544.0
quietly summarize value if role == "MI24"
scalar f52 = r(sum)
display "MI_now = " %20.6f f52
* f53 = MI_share_pct; expected 0.5128259620075251
scalar f53 = f52/f1*100
display "MI_share_pct = " %20.6f f53
* f54 = MN_now; expected 23858.0
quietly summarize value if role == "MN24"
scalar f54 = r(sum)
display "MN_now = " %20.6f f54
* f55 = MN_share_pct; expected 0.4609328587091446
scalar f55 = f54/f1*100
display "MN_share_pct = " %20.6f f55
* f56 = MO_now; expected 30816.0
quietly summarize value if role == "MO24"
scalar f56 = r(sum)
display "MO_now = " %20.6f f56
* f57 = MO_share_pct; expected 0.5953603392564758
scalar f57 = f56/f1*100
display "MO_share_pct = " %20.6f f57
* f58 = MS_now; expected 1790.0
quietly summarize value if role == "MS24"
scalar f58 = r(sum)
display "MS_now = " %20.6f f58
* f59 = MS_share_pct; expected 0.03458252230234592
scalar f59 = f58/f1*100
display "MS_share_pct = " %20.6f f59
* f60 = MT_now; expected 9735.0
quietly summarize value if role == "MT24"
scalar f60 = r(sum)
display "MT_now = " %20.6f f60
* f61 = MT_share_pct; expected 0.18807868972812147
scalar f61 = f60/f1*100
display "MT_share_pct = " %20.6f f61
* f62 = NC_now; expected 58743.0
quietly summarize value if role == "NC24"
scalar f62 = r(sum)
display "NC_now = " %20.6f f62
* f63 = NC_share_pct; expected 1.134905646707657
scalar f63 = f62/f1*100
display "NC_share_pct = " %20.6f f63
* f64 = ND_now; expected 250.0
quietly summarize value if role == "ND24"
scalar f64 = r(sum)
display "ND_now = " %20.6f f64
* f65 = ND_share_pct; expected 0.00482996121541144
scalar f65 = f64/f1*100
display "ND_share_pct = " %20.6f f65
* f66 = NE_now; expected 3697.0
quietly summarize value if role == "NE24"
scalar f66 = r(sum)
display "NE_now = " %20.6f f66
* f67 = NE_share_pct; expected 0.07142546645350438
scalar f67 = f66/f1*100
display "NE_share_pct = " %20.6f f67
* f68 = NH_now; expected 22585.0
quietly summarize value if role == "NH24"
scalar f68 = r(sum)
display "NH_now = " %20.6f f68
* f69 = NH_share_pct; expected 0.4363386962002695
scalar f69 = f68/f1*100
display "NH_share_pct = " %20.6f f69
* f70 = NJ_now; expected 201596.0
quietly summarize value if role == "NJ24"
scalar f70 = r(sum)
display "NJ_now = " %20.6f f70
* f71 = NJ_share_pct; expected 3.894803444728339
scalar f71 = f70/f1*100
display "NJ_share_pct = " %20.6f f71
* f72 = NM_now; expected 62069.0
quietly summarize value if role == "NM24"
scalar f72 = r(sum)
display "NM_now = " %20.6f f72
* f73 = NM_share_pct; expected 1.1991634507174906
scalar f73 = f72/f1*100
display "NM_share_pct = " %20.6f f73
* f74 = NV_now; expected 134326.0
quietly summarize value if role == "NV24"
scalar f74 = r(sum)
display "NV_now = " %20.6f f74
* f75 = NV_share_pct; expected 2.5951574808854283
scalar f75 = f74/f1*100
display "NV_share_pct = " %20.6f f75
* f76 = NY_now; expected 227703.0
quietly summarize value if role == "NY24"
scalar f76 = r(sum)
display "NY_now = " %20.6f f76
* f77 = NY_share_pct; expected 4.399186634531325
scalar f77 = f76/f1*100
display "NY_share_pct = " %20.6f f77
* f78 = OH_now; expected 27793.0
quietly summarize value if role == "OH24"
scalar f78 = r(sum)
display "OH_now = " %20.6f f78
* f79 = OH_share_pct; expected 0.5369564482397207
scalar f79 = f78/f1*100
display "OH_share_pct = " %20.6f f79
* f80 = OK_now; expected 19894.0
quietly summarize value if role == "OK24"
scalar f80 = r(sum)
display "OK_now = " %20.6f f80
* f81 = OK_share_pct; expected 0.3843489936775808
scalar f81 = f80/f1*100
display "OK_share_pct = " %20.6f f81
* f82 = OR_now; expected 52939.0
quietly summarize value if role == "OR24"
scalar f82 = r(sum)
display "OR_now = " %20.6f f82
* f83 = OR_share_pct; expected 1.0227732671306649
scalar f83 = f82/f1*100
display "OR_share_pct = " %20.6f f83
* f84 = PA_now; expected 81937.0
quietly summarize value if role == "PA24"
scalar f84 = r(sum)
display "PA_now = " %20.6f f84
* f85 = PA_share_pct; expected 1.5830101284286686
scalar f85 = f84/f1*100
display "PA_share_pct = " %20.6f f85
* f86 = RI_now; expected 17335.0
quietly summarize value if role == "RI24"
scalar f86 = r(sum)
display "RI_now = " %20.6f f86
* f87 = RI_share_pct; expected 0.3349095106766293
scalar f87 = f86/f1*100
display "RI_share_pct = " %20.6f f87
* f88 = SC_now; expected 40305.0
quietly summarize value if role == "SC24"
scalar f88 = r(sum)
display "SC_now = " %20.6f f88
* f89 = SC_share_pct; expected 0.7786863471486324
scalar f89 = f88/f1*100
display "SC_share_pct = " %20.6f f89
* f90 = SD_now; expected 489.0
quietly summarize value if role == "SD24"
scalar f90 = r(sum)
display "SD_now = " %20.6f f90
* f91 = SD_share_pct; expected 0.009447404137344777
scalar f91 = f90/f1*100
display "SD_share_pct = " %20.6f f91
* f92 = TN_now; expected 87.0
quietly summarize value if role == "TN24"
scalar f92 = r(sum)
display "TN_now = " %20.6f f92
* f93 = TN_share_pct; expected 0.0016808265029631812
scalar f93 = f92/f1*100
display "TN_share_pct = " %20.6f f93
* f94 = TX_now; expected 137209.0
quietly summarize value if role == "TX24"
scalar f94 = r(sum)
display "TX_now = " %20.6f f94
* f95 = TX_share_pct; expected 2.6508565936215533
scalar f95 = f94/f1*100
display "TX_share_pct = " %20.6f f95
* f96 = UT_now; expected 81212.0
quietly summarize value if role == "UT24"
scalar f96 = r(sum)
display "UT_now = " %20.6f f96
* f97 = UT_share_pct; expected 1.5690032409039756
scalar f97 = f96/f1*100
display "UT_share_pct = " %20.6f f97
* f98 = VA_now; expected 69622.0
quietly summarize value if role == "VA24"
scalar f98 = r(sum)
display "VA_now = " %20.6f f98
* f99 = VA_share_pct; expected 1.3450862389575011
scalar f99 = f98/f1*100
display "VA_share_pct = " %20.6f f99
* f100 = VT_now; expected 9466.0
quietly summarize value if role == "VT24"
scalar f100 = r(sum)
display "VT_now = " %20.6f f100
* f101 = VT_share_pct; expected 0.18288165146033877
scalar f101 = f100/f1*100
display "VT_share_pct = " %20.6f f101
* f102 = WA_now; expected 61047.0
quietly summarize value if role == "WA24"
scalar f102 = r(sum)
display "WA_now = " %20.6f f102
* f103 = WA_share_pct; expected 1.1794185692688888
scalar f103 = f102/f1*100
display "WA_share_pct = " %20.6f f103
* f104 = WI_now; expected 19222.0
quietly summarize value if role == "WI24"
scalar f104 = r(sum)
display "WI_now = " %20.6f f104
* f105 = WI_share_pct; expected 0.3713660579305548
scalar f105 = f104/f1*100
display "WI_share_pct = " %20.6f f105
* f106 = WV_now; expected 3648.0
quietly summarize value if role == "WV24"
scalar f106 = r(sum)
display "WV_now = " %20.6f f106
* f107 = WV_share_pct; expected 0.07047879405528373
scalar f107 = f106/f1*100
display "WV_share_pct = " %20.6f f107
* f108 = WY_now; expected 3119.0
quietly summarize value if role == "WY24"
scalar f108 = r(sum)
display "WY_now = " %20.6f f108
* f109 = WY_share_pct; expected 0.060258596123473125
scalar f109 = f108/f1*100
display "WY_share_pct = " %20.6f f109
