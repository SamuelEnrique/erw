* Reprint the figures of question q222 of chain 920 from q222.csv (Stata; not run here).
* In which state did homes' natural gas get dearer fastest this year, and did it get cheaper anywhere?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q222.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_plain_2026; expected 19.054285714285715
quietly summarize value if role == "US_p2026"
scalar f1 = r(mean)
display "US_plain_2026 = " %20.6f f1
* f2 = US_plain_2025; expected 17.73
quietly summarize value if role == "US_p2025"
scalar f2 = r(mean)
display "US_plain_2025 = " %20.6f f2
* f3 = US_plain_pct; expected 7.469180565627265
scalar f3 = (f1/f2-1)*100
display "US_plain_pct = " %20.6f f3
* f4 = AK_plain_2026; expected 14.552857142857144
quietly summarize value if role == "AK_p2026"
scalar f4 = r(mean)
display "AK_plain_2026 = " %20.6f f4
* f5 = AK_plain_2025; expected 13.29857142857143
quietly summarize value if role == "AK_p2025"
scalar f5 = r(mean)
display "AK_plain_2025 = " %20.6f f5
* f6 = AK_plain_pct; expected 9.431732731764964
scalar f6 = (f4/f5-1)*100
display "AK_plain_pct = " %20.6f f6
* f7 = AL_plain_2026; expected 20.365714285714287
quietly summarize value if role == "AL_p2026"
scalar f7 = r(mean)
display "AL_plain_2026 = " %20.6f f7
* f8 = AL_plain_2025; expected 19.482857142857142
quietly summarize value if role == "AL_p2025"
scalar f8 = r(mean)
display "AL_plain_2025 = " %20.6f f8
* f9 = AL_plain_pct; expected 4.531456225252972
scalar f9 = (f7/f8-1)*100
display "AL_plain_pct = " %20.6f f9
* f10 = AR_plain_2026; expected 25.39428571428571
quietly summarize value if role == "AR_p2026"
scalar f10 = r(mean)
display "AR_plain_2026 = " %20.6f f10
* f11 = AR_plain_2025; expected 23.045714285714286
quietly summarize value if role == "AR_p2025"
scalar f11 = r(mean)
display "AR_plain_2025 = " %20.6f f11
* f12 = AR_plain_pct; expected 10.190924869823936
scalar f12 = (f10/f11-1)*100
display "AR_plain_pct = " %20.6f f12
* f13 = AZ_plain_2026; expected 21.29
quietly summarize value if role == "AZ_p2026"
scalar f13 = r(mean)
display "AZ_plain_2026 = " %20.6f f13
* f14 = AZ_plain_2025; expected 19.47
quietly summarize value if role == "AZ_p2025"
scalar f14 = r(mean)
display "AZ_plain_2025 = " %20.6f f14
* f15 = AZ_plain_pct; expected 9.347714432460208
scalar f15 = (f13/f14-1)*100
display "AZ_plain_pct = " %20.6f f15
* f16 = CO_plain_2026; expected 12.680000000000001
quietly summarize value if role == "CO_p2026"
scalar f16 = r(mean)
display "CO_plain_2026 = " %20.6f f16
* f17 = CO_plain_2025; expected 12.602857142857143
quietly summarize value if role == "CO_p2025"
scalar f17 = r(mean)
display "CO_plain_2025 = " %20.6f f17
* f18 = CO_plain_pct; expected 0.612106098390397
scalar f18 = (f16/f17-1)*100
display "CO_plain_pct = " %20.6f f18
* f19 = DC_plain_2026; expected 21.59714285714286
quietly summarize value if role == "DC_p2026"
scalar f19 = r(mean)
display "DC_plain_2026 = " %20.6f f19
* f20 = DC_plain_2025; expected 19.238571428571426
quietly summarize value if role == "DC_p2025"
scalar f20 = r(mean)
display "DC_plain_2025 = " %20.6f f20
* f21 = DC_plain_pct; expected 12.259597534714505
scalar f21 = (f19/f20-1)*100
display "DC_plain_pct = " %20.6f f21
* f22 = DE_plain_2026; expected 22.08857142857143
quietly summarize value if role == "DE_p2026"
scalar f22 = r(mean)
display "DE_plain_2026 = " %20.6f f22
* f23 = DE_plain_2025; expected 19.057142857142857
quietly summarize value if role == "DE_p2025"
scalar f23 = r(mean)
display "DE_plain_2025 = " %20.6f f23
* f24 = DE_plain_pct; expected 15.907046476761622
scalar f24 = (f22/f23-1)*100
display "DE_plain_pct = " %20.6f f24
* f25 = GA_plain_2026; expected 26.97714285714286
quietly summarize value if role == "GA_p2026"
scalar f25 = r(mean)
display "GA_plain_2026 = " %20.6f f25
* f26 = GA_plain_2025; expected 24.575714285714287
quietly summarize value if role == "GA_p2025"
scalar f26 = r(mean)
display "GA_plain_2025 = " %20.6f f26
* f27 = GA_plain_pct; expected 9.771551473580198
scalar f27 = (f25/f26-1)*100
display "GA_plain_pct = " %20.6f f27
* f28 = IA_plain_2026; expected 15.75
quietly summarize value if role == "IA_p2026"
scalar f28 = r(mean)
display "IA_plain_2026 = " %20.6f f28
* f29 = IA_plain_2025; expected 14.98
quietly summarize value if role == "IA_p2025"
scalar f29 = r(mean)
display "IA_plain_2025 = " %20.6f f29
* f30 = IA_plain_pct; expected 5.1401869158878455
scalar f30 = (f28/f29-1)*100
display "IA_plain_pct = " %20.6f f30
* f31 = ID_plain_2026; expected 9.430000000000001
quietly summarize value if role == "ID_p2026"
scalar f31 = r(mean)
display "ID_plain_2026 = " %20.6f f31
* f32 = ID_plain_2025; expected 9.301428571428572
quietly summarize value if role == "ID_p2025"
scalar f32 = r(mean)
display "ID_plain_2025 = " %20.6f f32
* f33 = ID_plain_pct; expected 1.3822761480571488
scalar f33 = (f31/f32-1)*100
display "ID_plain_pct = " %20.6f f33
* f34 = IL_plain_2026; expected 14.797142857142857
quietly summarize value if role == "IL_p2026"
scalar f34 = r(mean)
display "IL_plain_2026 = " %20.6f f34
* f35 = IL_plain_2025; expected 14.51142857142857
quietly summarize value if role == "IL_p2025"
scalar f35 = r(mean)
display "IL_plain_2025 = " %20.6f f35
* f36 = IL_plain_pct; expected 1.9688915140775753
scalar f36 = (f34/f35-1)*100
display "IL_plain_pct = " %20.6f f36
* f37 = IN_plain_2026; expected 15.782857142857143
quietly summarize value if role == "IN_p2026"
scalar f37 = r(mean)
display "IN_plain_2026 = " %20.6f f37
* f38 = IN_plain_2025; expected 15.302857142857144
quietly summarize value if role == "IN_p2025"
scalar f38 = r(mean)
display "IN_plain_2025 = " %20.6f f38
* f39 = IN_plain_pct; expected 3.1366691560866133
scalar f39 = (f37/f38-1)*100
display "IN_plain_pct = " %20.6f f39
* f40 = KY_plain_2026; expected 24.681428571428572
quietly summarize value if role == "KY_p2026"
scalar f40 = r(mean)
display "KY_plain_2026 = " %20.6f f40
* f41 = KY_plain_2025; expected 20.60571428571429
quietly summarize value if role == "KY_p2025"
scalar f41 = r(mean)
display "KY_plain_2025 = " %20.6f f41
* f42 = KY_plain_pct; expected 19.779534109816964
scalar f42 = (f40/f41-1)*100
display "KY_plain_pct = " %20.6f f42
* f43 = MA_plain_2026; expected 28.79714285714286
quietly summarize value if role == "MA_p2026"
scalar f43 = r(mean)
display "MA_plain_2026 = " %20.6f f43
* f44 = MA_plain_2025; expected 25.677142857142858
quietly summarize value if role == "MA_p2025"
scalar f44 = r(mean)
display "MA_plain_2025 = " %20.6f f44
* f45 = MA_plain_pct; expected 12.150884611104939
scalar f45 = (f43/f44-1)*100
display "MA_plain_pct = " %20.6f f45
* f46 = MI_plain_2026; expected 14.092857142857143
quietly summarize value if role == "MI_p2026"
scalar f46 = r(mean)
display "MI_plain_2026 = " %20.6f f46
* f47 = MI_plain_2025; expected 12.734285714285715
quietly summarize value if role == "MI_p2025"
scalar f47 = r(mean)
display "MI_plain_2025 = " %20.6f f47
* f48 = MI_plain_pct; expected 10.66861117343505
scalar f48 = (f46/f47-1)*100
display "MI_plain_pct = " %20.6f f48
* f49 = MN_plain_2026; expected 13.04857142857143
quietly summarize value if role == "MN_p2026"
scalar f49 = r(mean)
display "MN_plain_2026 = " %20.6f f49
* f50 = MN_plain_2025; expected 12.717142857142857
quietly summarize value if role == "MN_p2025"
scalar f50 = r(mean)
display "MN_plain_2025 = " %20.6f f50
* f51 = MN_plain_pct; expected 2.606155920017983
scalar f51 = (f49/f50-1)*100
display "MN_plain_pct = " %20.6f f51
* f52 = MO_plain_2026; expected 21.240000000000002
quietly summarize value if role == "MO_p2026"
scalar f52 = r(mean)
display "MO_plain_2026 = " %20.6f f52
* f53 = MO_plain_2025; expected 18.274285714285714
quietly summarize value if role == "MO_p2025"
scalar f53 = r(mean)
display "MO_plain_2025 = " %20.6f f53
* f54 = MO_plain_pct; expected 16.228893058161354
scalar f54 = (f52/f53-1)*100
display "MO_plain_pct = " %20.6f f54
* f55 = MS_plain_2026; expected 22.657142857142855
quietly summarize value if role == "MS_p2026"
scalar f55 = r(mean)
display "MS_plain_2026 = " %20.6f f55
* f56 = MS_plain_2025; expected 20.965714285714284
quietly summarize value if role == "MS_p2025"
scalar f56 = r(mean)
display "MS_plain_2025 = " %20.6f f56
* f57 = MS_plain_pct; expected 8.067593349686565
scalar f57 = (f55/f56-1)*100
display "MS_plain_pct = " %20.6f f57
* f58 = MT_plain_2026; expected 9.377142857142857
quietly summarize value if role == "MT_p2026"
scalar f58 = r(mean)
display "MT_plain_2026 = " %20.6f f58
* f59 = MT_plain_2025; expected 9.607142857142858
quietly summarize value if role == "MT_p2025"
scalar f59 = r(mean)
display "MT_plain_2025 = " %20.6f f59
* f60 = MT_plain_pct; expected -2.3940520446096736
scalar f60 = (f58/f59-1)*100
display "MT_plain_pct = " %20.6f f60
* f61 = ND_plain_2026; expected 13.182857142857143
quietly summarize value if role == "ND_p2026"
scalar f61 = r(mean)
display "ND_plain_2026 = " %20.6f f61
* f62 = ND_plain_2025; expected 12.155714285714286
quietly summarize value if role == "ND_p2025"
scalar f62 = r(mean)
display "ND_plain_2025 = " %20.6f f62
* f63 = ND_plain_pct; expected 8.449876601245743
scalar f63 = (f61/f62-1)*100
display "ND_plain_pct = " %20.6f f63
* f64 = NE_plain_2026; expected 14.8
quietly summarize value if role == "NE_p2026"
scalar f64 = r(mean)
display "NE_plain_2026 = " %20.6f f64
* f65 = NE_plain_2025; expected 13.459999999999999
quietly summarize value if role == "NE_p2025"
scalar f65 = r(mean)
display "NE_plain_2025 = " %20.6f f65
* f66 = NE_plain_pct; expected 9.955423476968805
scalar f66 = (f64/f65-1)*100
display "NE_plain_pct = " %20.6f f66
* f67 = NJ_plain_2026; expected 15.610000000000001
quietly summarize value if role == "NJ_p2026"
scalar f67 = r(mean)
display "NJ_plain_2026 = " %20.6f f67
* f68 = NJ_plain_2025; expected 14.774285714285714
quietly summarize value if role == "NJ_p2025"
scalar f68 = r(mean)
display "NJ_plain_2025 = " %20.6f f68
* f69 = NJ_plain_pct; expected 5.656546122606865
scalar f69 = (f67/f68-1)*100
display "NJ_plain_pct = " %20.6f f69
* f70 = NV_plain_2026; expected 11.698571428571428
quietly summarize value if role == "NV_p2026"
scalar f70 = r(mean)
display "NV_plain_2026 = " %20.6f f70
* f71 = NV_plain_2025; expected 14.33
quietly summarize value if role == "NV_p2025"
scalar f71 = r(mean)
display "NV_plain_2025 = " %20.6f f71
* f72 = NV_plain_pct; expected -18.363074469145644
scalar f72 = (f70/f71-1)*100
display "NV_plain_pct = " %20.6f f72
* f73 = NY_plain_2026; expected 21.87
quietly summarize value if role == "NY_p2026"
scalar f73 = r(mean)
display "NY_plain_2026 = " %20.6f f73
* f74 = NY_plain_2025; expected 19.90142857142857
quietly summarize value if role == "NY_p2025"
scalar f74 = r(mean)
display "NY_plain_2025 = " %20.6f f74
* f75 = NY_plain_pct; expected 9.891608642595662
scalar f75 = (f73/f74-1)*100
display "NY_plain_pct = " %20.6f f75
* f76 = OR_plain_2026; expected 18.842857142857145
quietly summarize value if role == "OR_p2026"
scalar f76 = r(mean)
display "OR_plain_2026 = " %20.6f f76
* f77 = OR_plain_2025; expected 17.984285714285715
quietly summarize value if role == "OR_p2025"
scalar f77 = r(mean)
display "OR_plain_2025 = " %20.6f f77
* f78 = OR_plain_pct; expected 4.774009055524675
scalar f78 = (f76/f77-1)*100
display "OR_plain_pct = " %20.6f f78
* f79 = PA_plain_2026; expected 19.639999999999997
quietly summarize value if role == "PA_p2026"
scalar f79 = r(mean)
display "PA_plain_2026 = " %20.6f f79
* f80 = PA_plain_2025; expected 18.201428571428572
quietly summarize value if role == "PA_p2025"
scalar f80 = r(mean)
display "PA_plain_2025 = " %20.6f f80
* f81 = PA_plain_pct; expected 7.903618240326482
scalar f81 = (f79/f80-1)*100
display "PA_plain_pct = " %20.6f f81
* f82 = RI_plain_2026; expected 17.812857142857144
quietly summarize value if role == "RI_p2026"
scalar f82 = r(mean)
display "RI_plain_2026 = " %20.6f f82
* f83 = RI_plain_2025; expected 19.037142857142857
quietly summarize value if role == "RI_p2025"
scalar f83 = r(mean)
display "RI_plain_2025 = " %20.6f f83
* f84 = RI_plain_pct; expected -6.431037070388712
scalar f84 = (f82/f83-1)*100
display "RI_plain_pct = " %20.6f f84
* f85 = SD_plain_2026; expected 12.397142857142857
quietly summarize value if role == "SD_p2026"
scalar f85 = r(mean)
display "SD_plain_2026 = " %20.6f f85
* f86 = SD_plain_2025; expected 12.077142857142857
quietly summarize value if role == "SD_p2025"
scalar f86 = r(mean)
display "SD_plain_2025 = " %20.6f f86
* f87 = SD_plain_pct; expected 2.6496333096758917
scalar f87 = (f85/f86-1)*100
display "SD_plain_pct = " %20.6f f87
* f88 = TN_plain_2026; expected 15.98
quietly summarize value if role == "TN_p2026"
scalar f88 = r(mean)
display "TN_plain_2026 = " %20.6f f88
* f89 = TN_plain_2025; expected 14.484285714285715
quietly summarize value if role == "TN_p2025"
scalar f89 = r(mean)
display "TN_plain_2025 = " %20.6f f89
* f90 = TN_plain_pct; expected 10.326462175756967
scalar f90 = (f88/f89-1)*100
display "TN_plain_pct = " %20.6f f90
* f91 = TX_plain_2026; expected 26.2
quietly summarize value if role == "TX_p2026"
scalar f91 = r(mean)
display "TX_plain_2026 = " %20.6f f91
* f92 = TX_plain_2025; expected 22.17142857142857
quietly summarize value if role == "TX_p2025"
scalar f92 = r(mean)
display "TX_plain_2025 = " %20.6f f92
* f93 = TX_plain_pct; expected 18.170103092783506
scalar f93 = (f91/f92-1)*100
display "TX_plain_pct = " %20.6f f93
* f94 = UT_plain_2026; expected 11.315714285714284
quietly summarize value if role == "UT_p2026"
scalar f94 = r(mean)
display "UT_plain_2026 = " %20.6f f94
* f95 = UT_plain_2025; expected 10.284285714285716
quietly summarize value if role == "UT_p2025"
scalar f95 = r(mean)
display "UT_plain_2025 = " %20.6f f95
* f96 = UT_plain_pct; expected 10.029170718155278
scalar f96 = (f94/f95-1)*100
display "UT_plain_pct = " %20.6f f96
* f97 = VA_plain_2026; expected 22.114285714285717
quietly summarize value if role == "VA_p2026"
scalar f97 = r(mean)
display "VA_plain_2026 = " %20.6f f97
* f98 = VA_plain_2025; expected 20.925714285714285
quietly summarize value if role == "VA_p2025"
scalar f98 = r(mean)
display "VA_plain_2025 = " %20.6f f98
* f99 = VA_plain_pct; expected 5.679956308028422
scalar f99 = (f97/f98-1)*100
display "VA_plain_pct = " %20.6f f99
* f100 = VT_plain_2026; expected 20.784285714285716
quietly summarize value if role == "VT_p2026"
scalar f100 = r(mean)
display "VT_plain_2026 = " %20.6f f100
* f101 = VT_plain_2025; expected 19.915714285714284
quietly summarize value if role == "VT_p2025"
scalar f101 = r(mean)
display "VT_plain_2025 = " %20.6f f101
* f102 = VT_plain_pct; expected 4.361236640126265
scalar f102 = (f100/f101-1)*100
display "VT_plain_pct = " %20.6f f102
* f103 = WY_plain_2026; expected 14.788571428571428
quietly summarize value if role == "WY_p2026"
scalar f103 = r(mean)
display "WY_plain_2026 = " %20.6f f103
* f104 = WY_plain_2025; expected 13.587142857142856
quietly summarize value if role == "WY_p2025"
scalar f104 = r(mean)
display "WY_plain_2025 = " %20.6f f104
* f105 = WY_plain_pct; expected 8.842393018610029
scalar f105 = (f103/f104-1)*100
display "WY_plain_pct = " %20.6f f105
