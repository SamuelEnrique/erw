* Reprint the figures of question q223 of chain 920 from q223.csv (Stata; not run here).
* Is it cheaper to heat a home with gas or with electricity, counted for the same amount of heat?
* The csv's first 18 lines are its provenance comment; its header is line 19.
import delimited using "q223.csv", clear varnames(19) rowrange(20) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_hc_mean; expected 1035.142857142857
quietly summarize value if role == "US_hc"
scalar f1 = r(mean)
display "US_hc_mean = " %20.6f f1
* f2 = US_gp_plain; expected 19.054285714285715
quietly summarize value if role == "US_gp"
scalar f2 = r(mean)
display "US_gp_plain = " %20.6f f2
* f3 = US_ep_plain; expected 182.37142857142857
quietly summarize value if role == "US_ep"
scalar f3 = r(mean)
display "US_ep_plain = " %20.6f f3
* f4 = AK_hc_mean; expected 992.0
quietly summarize value if role == "AK_hc"
scalar f4 = r(mean)
display "AK_hc_mean = " %20.6f f4
* f5 = AK_gp_plain; expected 14.552857142857144
quietly summarize value if role == "AK_gp"
scalar f5 = r(mean)
display "AK_gp_plain = " %20.6f f5
* f6 = AK_ep_plain; expected 272.9142857142857
quietly summarize value if role == "AK_ep"
scalar f6 = r(mean)
display "AK_ep_plain = " %20.6f f6
* f7 = AL_hc_mean; expected 1032.0
quietly summarize value if role == "AL_hc"
scalar f7 = r(mean)
display "AL_hc_mean = " %20.6f f7
* f8 = AL_gp_plain; expected 20.365714285714287
quietly summarize value if role == "AL_gp"
scalar f8 = r(mean)
display "AL_gp_plain = " %20.6f f8
* f9 = AL_ep_plain; expected 166.24285714285716
quietly summarize value if role == "AL_ep"
scalar f9 = r(mean)
display "AL_ep_plain = " %20.6f f9
* f10 = AR_hc_mean; expected 1023.8571428571429
quietly summarize value if role == "AR_hc"
scalar f10 = r(mean)
display "AR_hc_mean = " %20.6f f10
* f11 = AR_gp_plain; expected 25.39428571428571
quietly summarize value if role == "AR_gp"
scalar f11 = r(mean)
display "AR_gp_plain = " %20.6f f11
* f12 = AR_ep_plain; expected 136.68571428571428
quietly summarize value if role == "AR_ep"
scalar f12 = r(mean)
display "AR_ep_plain = " %20.6f f12
* f13 = AZ_hc_mean; expected 1018.8571428571429
quietly summarize value if role == "AZ_hc"
scalar f13 = r(mean)
display "AZ_hc_mean = " %20.6f f13
* f14 = AZ_gp_plain; expected 21.29
quietly summarize value if role == "AZ_gp"
scalar f14 = r(mean)
display "AZ_gp_plain = " %20.6f f14
* f15 = AZ_ep_plain; expected 155.02857142857144
quietly summarize value if role == "AZ_ep"
scalar f15 = r(mean)
display "AZ_ep_plain = " %20.6f f15
* f16 = DC_hc_mean; expected 1030.2857142857142
quietly summarize value if role == "DC_hc"
scalar f16 = r(mean)
display "DC_hc_mean = " %20.6f f16
* f17 = DC_gp_plain; expected 21.59714285714286
quietly summarize value if role == "DC_gp"
scalar f17 = r(mean)
display "DC_gp_plain = " %20.6f f17
* f18 = DC_ep_plain; expected 247.27142857142857
quietly summarize value if role == "DC_ep"
scalar f18 = r(mean)
display "DC_ep_plain = " %20.6f f18
* f19 = DE_hc_mean; expected 1032.4285714285713
quietly summarize value if role == "DE_hc"
scalar f19 = r(mean)
display "DE_hc_mean = " %20.6f f19
* f20 = DE_gp_plain; expected 22.08857142857143
quietly summarize value if role == "DE_gp"
scalar f20 = r(mean)
display "DE_gp_plain = " %20.6f f20
* f21 = DE_ep_plain; expected 180.5142857142857
quietly summarize value if role == "DE_ep"
scalar f21 = r(mean)
display "DE_ep_plain = " %20.6f f21
* f22 = GA_hc_mean; expected 1030.7142857142858
quietly summarize value if role == "GA_hc"
scalar f22 = r(mean)
display "GA_hc_mean = " %20.6f f22
* f23 = GA_gp_plain; expected 26.97714285714286
quietly summarize value if role == "GA_gp"
scalar f23 = r(mean)
display "GA_gp_plain = " %20.6f f23
* f24 = GA_ep_plain; expected 153.47142857142856
quietly summarize value if role == "GA_ep"
scalar f24 = r(mean)
display "GA_ep_plain = " %20.6f f24
* f25 = IA_hc_mean; expected 1058.142857142857
quietly summarize value if role == "IA_hc"
scalar f25 = r(mean)
display "IA_hc_mean = " %20.6f f25
* f26 = IA_gp_plain; expected 15.75
quietly summarize value if role == "IA_gp"
scalar f26 = r(mean)
display "IA_gp_plain = " %20.6f f26
* f27 = IA_ep_plain; expected 141.24285714285716
quietly summarize value if role == "IA_ep"
scalar f27 = r(mean)
display "IA_ep_plain = " %20.6f f27
* f28 = ID_hc_mean; expected 1036.7142857142858
quietly summarize value if role == "ID_hc"
scalar f28 = r(mean)
display "ID_hc_mean = " %20.6f f28
* f29 = ID_gp_plain; expected 9.430000000000001
quietly summarize value if role == "ID_gp"
scalar f29 = r(mean)
display "ID_gp_plain = " %20.6f f29
* f30 = ID_ep_plain; expected 129.77142857142857
quietly summarize value if role == "ID_ep"
scalar f30 = r(mean)
display "ID_ep_plain = " %20.6f f30
* f31 = IL_hc_mean; expected 1050.4285714285713
quietly summarize value if role == "IL_hc"
scalar f31 = r(mean)
display "IL_hc_mean = " %20.6f f31
* f32 = IL_gp_plain; expected 14.797142857142857
quietly summarize value if role == "IL_gp"
scalar f32 = r(mean)
display "IL_gp_plain = " %20.6f f32
* f33 = IL_ep_plain; expected 194.95714285714286
quietly summarize value if role == "IL_ep"
scalar f33 = r(mean)
display "IL_ep_plain = " %20.6f f33
* f34 = IN_hc_mean; expected 1057.2857142857142
quietly summarize value if role == "IN_hc"
scalar f34 = r(mean)
display "IN_hc_mean = " %20.6f f34
* f35 = IN_gp_plain; expected 15.782857142857143
quietly summarize value if role == "IN_gp"
scalar f35 = r(mean)
display "IN_gp_plain = " %20.6f f35
* f36 = IN_ep_plain; expected 171.9857142857143
quietly summarize value if role == "IN_ep"
scalar f36 = r(mean)
display "IN_ep_plain = " %20.6f f36
* f37 = KY_hc_mean; expected 1050.4285714285713
quietly summarize value if role == "KY_hc"
scalar f37 = r(mean)
display "KY_hc_mean = " %20.6f f37
* f38 = KY_gp_plain; expected 24.681428571428572
quietly summarize value if role == "KY_gp"
scalar f38 = r(mean)
display "KY_gp_plain = " %20.6f f38
* f39 = KY_ep_plain; expected 143.78571428571428
quietly summarize value if role == "KY_ep"
scalar f39 = r(mean)
display "KY_ep_plain = " %20.6f f39
* f40 = MA_hc_mean; expected 1030.5714285714287
quietly summarize value if role == "MA_hc"
scalar f40 = r(mean)
display "MA_hc_mean = " %20.6f f40
* f41 = MA_gp_plain; expected 28.79714285714286
quietly summarize value if role == "MA_gp"
scalar f41 = r(mean)
display "MA_gp_plain = " %20.6f f41
* f42 = MA_ep_plain; expected 300.2857142857143
quietly summarize value if role == "MA_ep"
scalar f42 = r(mean)
display "MA_ep_plain = " %20.6f f42
* f43 = MI_hc_mean; expected 1060.142857142857
quietly summarize value if role == "MI_hc"
scalar f43 = r(mean)
display "MI_hc_mean = " %20.6f f43
* f44 = MI_gp_plain; expected 14.092857142857143
quietly summarize value if role == "MI_gp"
scalar f44 = r(mean)
display "MI_gp_plain = " %20.6f f44
* f45 = MI_ep_plain; expected 214.4857142857143
quietly summarize value if role == "MI_ep"
scalar f45 = r(mean)
display "MI_ep_plain = " %20.6f f45
* f46 = MN_hc_mean; expected 1046.857142857143
quietly summarize value if role == "MN_hc"
scalar f46 = r(mean)
display "MN_hc_mean = " %20.6f f46
* f47 = MN_gp_plain; expected 13.04857142857143
quietly summarize value if role == "MN_gp"
scalar f47 = r(mean)
display "MN_gp_plain = " %20.6f f47
* f48 = MN_ep_plain; expected 163.32857142857142
quietly summarize value if role == "MN_ep"
scalar f48 = r(mean)
display "MN_ep_plain = " %20.6f f48
* f49 = MO_hc_mean; expected 1024.4285714285713
quietly summarize value if role == "MO_hc"
scalar f49 = r(mean)
display "MO_hc_mean = " %20.6f f49
* f50 = MO_gp_plain; expected 21.240000000000002
quietly summarize value if role == "MO_gp"
scalar f50 = r(mean)
display "MO_gp_plain = " %20.6f f50
* f51 = MO_ep_plain; expected 139.15714285714287
quietly summarize value if role == "MO_ep"
scalar f51 = r(mean)
display "MO_ep_plain = " %20.6f f51
* f52 = MS_hc_mean; expected 1020.2857142857143
quietly summarize value if role == "MS_hc"
scalar f52 = r(mean)
display "MS_hc_mean = " %20.6f f52
* f53 = MS_gp_plain; expected 22.657142857142855
quietly summarize value if role == "MS_gp"
scalar f53 = r(mean)
display "MS_gp_plain = " %20.6f f53
* f54 = MS_ep_plain; expected 153.71428571428572
quietly summarize value if role == "MS_ep"
scalar f54 = r(mean)
display "MS_ep_plain = " %20.6f f54
* f55 = MT_hc_mean; expected 1058.857142857143
quietly summarize value if role == "MT_hc"
scalar f55 = r(mean)
display "MT_hc_mean = " %20.6f f55
* f56 = MT_gp_plain; expected 9.377142857142857
quietly summarize value if role == "MT_gp"
scalar f56 = r(mean)
display "MT_gp_plain = " %20.6f f56
* f57 = MT_ep_plain; expected 140.4857142857143
quietly summarize value if role == "MT_ep"
scalar f57 = r(mean)
display "MT_ep_plain = " %20.6f f57
* f58 = ND_hc_mean; expected 1053.142857142857
quietly summarize value if role == "ND_hc"
scalar f58 = r(mean)
display "ND_hc_mean = " %20.6f f58
* f59 = ND_gp_plain; expected 13.182857142857143
quietly summarize value if role == "ND_gp"
scalar f59 = r(mean)
display "ND_gp_plain = " %20.6f f59
* f60 = ND_ep_plain; expected 125.7
quietly summarize value if role == "ND_ep"
scalar f60 = r(mean)
display "ND_ep_plain = " %20.6f f60
* f61 = NE_hc_mean; expected 1058.7142857142858
quietly summarize value if role == "NE_hc"
scalar f61 = r(mean)
display "NE_hc_mean = " %20.6f f61
* f62 = NE_gp_plain; expected 14.8
quietly summarize value if role == "NE_gp"
scalar f62 = r(mean)
display "NE_gp_plain = " %20.6f f62
* f63 = NE_ep_plain; expected 128.5857142857143
quietly summarize value if role == "NE_ep"
scalar f63 = r(mean)
display "NE_ep_plain = " %20.6f f63
* f64 = NJ_hc_mean; expected 1037.0
quietly summarize value if role == "NJ_hc"
scalar f64 = r(mean)
display "NJ_hc_mean = " %20.6f f64
* f65 = NJ_gp_plain; expected 15.610000000000001
quietly summarize value if role == "NJ_gp"
scalar f65 = r(mean)
display "NJ_gp_plain = " %20.6f f65
* f66 = NJ_ep_plain; expected 238.1
quietly summarize value if role == "NJ_ep"
scalar f66 = r(mean)
display "NJ_ep_plain = " %20.6f f66
* f67 = NV_hc_mean; expected 1038.2857142857142
quietly summarize value if role == "NV_hc"
scalar f67 = r(mean)
display "NV_hc_mean = " %20.6f f67
* f68 = NV_gp_plain; expected 11.698571428571428
quietly summarize value if role == "NV_gp"
scalar f68 = r(mean)
display "NV_gp_plain = " %20.6f f68
* f69 = NV_ep_plain; expected 137.55714285714285
quietly summarize value if role == "NV_ep"
scalar f69 = r(mean)
display "NV_ep_plain = " %20.6f f69
* f70 = NY_hc_mean; expected 1031.4285714285713
quietly summarize value if role == "NY_hc"
scalar f70 = r(mean)
display "NY_hc_mean = " %20.6f f70
* f71 = NY_gp_plain; expected 21.87
quietly summarize value if role == "NY_gp"
scalar f71 = r(mean)
display "NY_gp_plain = " %20.6f f71
* f72 = NY_ep_plain; expected 293.7142857142857
quietly summarize value if role == "NY_ep"
scalar f72 = r(mean)
display "NY_ep_plain = " %20.6f f72
* f73 = OR_hc_mean; expected 1076.4285714285713
quietly summarize value if role == "OR_hc"
scalar f73 = r(mean)
display "OR_hc_mean = " %20.6f f73
* f74 = OR_gp_plain; expected 18.842857142857145
quietly summarize value if role == "OR_gp"
scalar f74 = r(mean)
display "OR_gp_plain = " %20.6f f74
* f75 = OR_ep_plain; expected 155.0
quietly summarize value if role == "OR_ep"
scalar f75 = r(mean)
display "OR_ep_plain = " %20.6f f75
* f76 = PA_hc_mean; expected 1036.2857142857142
quietly summarize value if role == "PA_hc"
scalar f76 = r(mean)
display "PA_hc_mean = " %20.6f f76
* f77 = PA_gp_plain; expected 19.639999999999997
quietly summarize value if role == "PA_gp"
scalar f77 = r(mean)
display "PA_gp_plain = " %20.6f f77
* f78 = PA_ep_plain; expected 211.24285714285716
quietly summarize value if role == "PA_ep"
scalar f78 = r(mean)
display "PA_ep_plain = " %20.6f f78
* f79 = RI_hc_mean; expected 1030.2857142857142
quietly summarize value if role == "RI_hc"
scalar f79 = r(mean)
display "RI_hc_mean = " %20.6f f79
* f80 = RI_gp_plain; expected 17.812857142857144
quietly summarize value if role == "RI_gp"
scalar f80 = r(mean)
display "RI_gp_plain = " %20.6f f80
* f81 = RI_ep_plain; expected 292.54285714285714
quietly summarize value if role == "RI_ep"
scalar f81 = r(mean)
display "RI_ep_plain = " %20.6f f81
* f82 = SD_hc_mean; expected 1072.857142857143
quietly summarize value if role == "SD_hc"
scalar f82 = r(mean)
display "SD_hc_mean = " %20.6f f82
* f83 = SD_gp_plain; expected 12.397142857142857
quietly summarize value if role == "SD_gp"
scalar f83 = r(mean)
display "SD_gp_plain = " %20.6f f83
* f84 = SD_ep_plain; expected 145.8
quietly summarize value if role == "SD_ep"
scalar f84 = r(mean)
display "SD_ep_plain = " %20.6f f84
* f85 = TN_hc_mean; expected 1024.2857142857142
quietly summarize value if role == "TN_hc"
scalar f85 = r(mean)
display "TN_hc_mean = " %20.6f f85
* f86 = TN_gp_plain; expected 15.98
quietly summarize value if role == "TN_gp"
scalar f86 = r(mean)
display "TN_gp_plain = " %20.6f f86
* f87 = TN_ep_plain; expected 140.27142857142857
quietly summarize value if role == "TN_ep"
scalar f87 = r(mean)
display "TN_ep_plain = " %20.6f f87
* f88 = TX_hc_mean; expected 1013.8571428571429
quietly summarize value if role == "TX_hc"
scalar f88 = r(mean)
display "TX_hc_mean = " %20.6f f88
* f89 = TX_gp_plain; expected 26.2
quietly summarize value if role == "TX_gp"
scalar f89 = r(mean)
display "TX_gp_plain = " %20.6f f89
* f90 = TX_ep_plain; expected 161.05714285714288
quietly summarize value if role == "TX_ep"
scalar f90 = r(mean)
display "TX_ep_plain = " %20.6f f90
* f91 = UT_hc_mean; expected 1047.5714285714287
quietly summarize value if role == "UT_hc"
scalar f91 = r(mean)
display "UT_hc_mean = " %20.6f f91
* f92 = UT_gp_plain; expected 11.315714285714284
quietly summarize value if role == "UT_gp"
scalar f92 = r(mean)
display "UT_gp_plain = " %20.6f f92
* f93 = UT_ep_plain; expected 131.6
quietly summarize value if role == "UT_ep"
scalar f93 = r(mean)
display "UT_ep_plain = " %20.6f f93
* f94 = VA_hc_mean; expected 1047.5714285714287
quietly summarize value if role == "VA_hc"
scalar f94 = r(mean)
display "VA_hc_mean = " %20.6f f94
* f95 = VA_gp_plain; expected 22.114285714285717
quietly summarize value if role == "VA_gp"
scalar f95 = r(mean)
display "VA_gp_plain = " %20.6f f95
* f96 = VA_ep_plain; expected 169.4857142857143
quietly summarize value if role == "VA_ep"
scalar f96 = r(mean)
display "VA_ep_plain = " %20.6f f96
* f97 = VT_hc_mean; expected 1048.4285714285713
quietly summarize value if role == "VT_hc"
scalar f97 = r(mean)
display "VT_hc_mean = " %20.6f f97
* f98 = VT_gp_plain; expected 20.784285714285716
quietly summarize value if role == "VT_gp"
scalar f98 = r(mean)
display "VT_gp_plain = " %20.6f f98
* f99 = VT_ep_plain; expected 240.45714285714286
quietly summarize value if role == "VT_ep"
scalar f99 = r(mean)
display "VT_ep_plain = " %20.6f f99
* f100 = WY_hc_mean; expected 1053.0
quietly summarize value if role == "WY_hc"
scalar f100 = r(mean)
display "WY_hc_mean = " %20.6f f100
* f101 = WY_gp_plain; expected 14.788571428571428
quietly summarize value if role == "WY_gp"
scalar f101 = r(mean)
display "WY_gp_plain = " %20.6f f101
* f102 = WY_ep_plain; expected 140.77142857142857
quietly summarize value if role == "WY_ep"
scalar f102 = r(mean)
display "WY_ep_plain = " %20.6f f102
