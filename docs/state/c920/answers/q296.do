* Reprint the figures of question q296 of chain 920 from q296.csv (Stata; not run here).
* What share of all the country's electricity is made in Texas?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q296.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = g2025_AK; expected 7537732.25
quietly summarize value if role == "g2025_AK"
scalar f1 = r(sum)
display "g2025_AK = " %20.6f f1
* f2 = g2025_AL; expected 142994795.07
quietly summarize value if role == "g2025_AL"
scalar f2 = r(sum)
display "g2025_AL = " %20.6f f2
* f3 = g2025_AR; expected 68607241.02
quietly summarize value if role == "g2025_AR"
scalar f3 = r(sum)
display "g2025_AR = " %20.6f f3
* f4 = g2025_AZ; expected 116470875.97
quietly summarize value if role == "g2025_AZ"
scalar f4 = r(sum)
display "g2025_AZ = " %20.6f f4
* f5 = g2025_CA; expected 205105814.24
quietly summarize value if role == "g2025_CA"
scalar f5 = r(sum)
display "g2025_CA = " %20.6f f5
* f6 = g2025_CO; expected 56644901.15
quietly summarize value if role == "g2025_CO"
scalar f6 = r(sum)
display "g2025_CO = " %20.6f f6
* f7 = g2025_CT; expected 43773266.27
quietly summarize value if role == "g2025_CT"
scalar f7 = r(sum)
display "g2025_CT = " %20.6f f7
* f8 = g2025_DC; expected 198158.72
quietly summarize value if role == "g2025_DC"
scalar f8 = r(sum)
display "g2025_DC = " %20.6f f8
* f9 = g2025_DE; expected 5461634.0200000005
quietly summarize value if role == "g2025_DE"
scalar f9 = r(sum)
display "g2025_DE = " %20.6f f9
* f10 = g2025_FL; expected 268262996.45
quietly summarize value if role == "g2025_FL"
scalar f10 = r(sum)
display "g2025_FL = " %20.6f f10
* f11 = g2025_GA; expected 145688390.72
quietly summarize value if role == "g2025_GA"
scalar f11 = r(sum)
display "g2025_GA = " %20.6f f11
* f12 = g2025_HI; expected 9323134.87
quietly summarize value if role == "g2025_HI"
scalar f12 = r(sum)
display "g2025_HI = " %20.6f f12
* f13 = g2025_IA; expected 74504731.93
quietly summarize value if role == "g2025_IA"
scalar f13 = r(sum)
display "g2025_IA = " %20.6f f13
* f14 = g2025_ID; expected 20285349.3
quietly summarize value if role == "g2025_ID"
scalar f14 = r(sum)
display "g2025_ID = " %20.6f f14
* f15 = g2025_IL; expected 191820799.09
quietly summarize value if role == "g2025_IL"
scalar f15 = r(sum)
display "g2025_IL = " %20.6f f15
* f16 = g2025_IN; expected 106896527.33
quietly summarize value if role == "g2025_IN"
scalar f16 = r(sum)
display "g2025_IN = " %20.6f f16
* f17 = g2025_KS; expected 61984540.02
quietly summarize value if role == "g2025_KS"
scalar f17 = r(sum)
display "g2025_KS = " %20.6f f17
* f18 = g2025_KY; expected 74373406.58
quietly summarize value if role == "g2025_KY"
scalar f18 = r(sum)
display "g2025_KY = " %20.6f f18
* f19 = g2025_LA; expected 102391851.00999999
quietly summarize value if role == "g2025_LA"
scalar f19 = r(sum)
display "g2025_LA = " %20.6f f19
* f20 = g2025_MA; expected 22455567.38
quietly summarize value if role == "g2025_MA"
scalar f20 = r(sum)
display "g2025_MA = " %20.6f f20
* f21 = g2025_MD; expected 37605845.97
quietly summarize value if role == "g2025_MD"
scalar f21 = r(sum)
display "g2025_MD = " %20.6f f21
* f22 = g2025_ME; expected 14843055.42
quietly summarize value if role == "g2025_ME"
scalar f22 = r(sum)
display "g2025_ME = " %20.6f f22
* f23 = g2025_MI; expected 128531694.39
quietly summarize value if role == "g2025_MI"
scalar f23 = r(sum)
display "g2025_MI = " %20.6f f23
* f24 = g2025_MN; expected 58830394.84
quietly summarize value if role == "g2025_MN"
scalar f24 = r(sum)
display "g2025_MN = " %20.6f f24
* f25 = g2025_MO; expected 71526875.37
quietly summarize value if role == "g2025_MO"
scalar f25 = r(sum)
display "g2025_MO = " %20.6f f25
* f26 = g2025_MS; expected 78429347.65
quietly summarize value if role == "g2025_MS"
scalar f26 = r(sum)
display "g2025_MS = " %20.6f f26
* f27 = g2025_MT; expected 26725203.009999998
quietly summarize value if role == "g2025_MT"
scalar f27 = r(sum)
display "g2025_MT = " %20.6f f27
* f28 = g2025_NC; expected 134695641.93
quietly summarize value if role == "g2025_NC"
scalar f28 = r(sum)
display "g2025_NC = " %20.6f f28
* f29 = g2025_ND; expected 42873330.01
quietly summarize value if role == "g2025_ND"
scalar f29 = r(sum)
display "g2025_ND = " %20.6f f29
* f30 = g2025_NE; expected 39808303.87
quietly summarize value if role == "g2025_NE"
scalar f30 = r(sum)
display "g2025_NE = " %20.6f f30
* f31 = g2025_NH; expected 19112245.580000002
quietly summarize value if role == "g2025_NH"
scalar f31 = r(sum)
display "g2025_NH = " %20.6f f31
* f32 = g2025_NJ; expected 60963388.35
quietly summarize value if role == "g2025_NJ"
scalar f32 = r(sum)
display "g2025_NJ = " %20.6f f32
* f33 = g2025_NM; expected 39439512.81
quietly summarize value if role == "g2025_NM"
scalar f33 = r(sum)
display "g2025_NM = " %20.6f f33
* f34 = g2025_NV; expected 45192785.01
quietly summarize value if role == "g2025_NV"
scalar f34 = r(sum)
display "g2025_NV = " %20.6f f34
* f35 = g2025_NY; expected 130936043.14
quietly summarize value if role == "g2025_NY"
scalar f35 = r(sum)
display "g2025_NY = " %20.6f f35
* f36 = g2025_OH; expected 145331001.56
quietly summarize value if role == "g2025_OH"
scalar f36 = r(sum)
display "g2025_OH = " %20.6f f36
* f37 = g2025_OK; expected 89894620.03
quietly summarize value if role == "g2025_OK"
scalar f37 = r(sum)
display "g2025_OK = " %20.6f f37
* f38 = g2025_OR; expected 64282545.17
quietly summarize value if role == "g2025_OR"
scalar f38 = r(sum)
display "g2025_OR = " %20.6f f38
* f39 = g2025_PA; expected 245720750.91
quietly summarize value if role == "g2025_PA"
scalar f39 = r(sum)
display "g2025_PA = " %20.6f f39
* f40 = g2025_RI; expected 9812010.14
quietly summarize value if role == "g2025_RI"
scalar f40 = r(sum)
display "g2025_RI = " %20.6f f40
* f41 = g2025_SC; expected 103942989.53999999
quietly summarize value if role == "g2025_SC"
scalar f41 = r(sum)
display "g2025_SC = " %20.6f f41
* f42 = g2025_SD; expected 21865727.34
quietly summarize value if role == "g2025_SD"
scalar f42 = r(sum)
display "g2025_SD = " %20.6f f42
* f43 = g2025_TN; expected 75446353.13
quietly summarize value if role == "g2025_TN"
scalar f43 = r(sum)
display "g2025_TN = " %20.6f f43
* f44 = g2025_TX; expected 600981979.53
quietly summarize value if role == "g2025_TX"
scalar f44 = r(sum)
display "g2025_TX = " %20.6f f44
* f45 = g2025_UT; expected 38144054.78
quietly summarize value if role == "g2025_UT"
scalar f45 = r(sum)
display "g2025_UT = " %20.6f f45
* f46 = g2025_VA; expected 106388642.5
quietly summarize value if role == "g2025_VA"
scalar f46 = r(sum)
display "g2025_VA = " %20.6f f46
* f47 = g2025_VT; expected 2033030.3699999999
quietly summarize value if role == "g2025_VT"
scalar f47 = r(sum)
display "g2025_VT = " %20.6f f47
* f48 = g2025_WA; expected 101670382.0
quietly summarize value if role == "g2025_WA"
scalar f48 = r(sum)
display "g2025_WA = " %20.6f f48
* f49 = g2025_WI; expected 66253086.199999996
quietly summarize value if role == "g2025_WI"
scalar f49 = r(sum)
display "g2025_WI = " %20.6f f49
* f50 = g2025_WV; expected 53389455.5
quietly summarize value if role == "g2025_WV"
scalar f50 = r(sum)
display "g2025_WV = " %20.6f f50
* f51 = g2025_WY; expected 45576516.81
quietly summarize value if role == "g2025_WY"
scalar f51 = r(sum)
display "g2025_WY = " %20.6f f51
* f52 = g2025_US; expected 4425028525.98
quietly summarize value if role == "g2025_US"
scalar f52 = r(sum)
display "g2025_US = " %20.6f f52
* f53 = sh2025_AK; expected 0.001703431335130351
scalar f53 = f1/f52
display "sh2025_AK = " %20.6f f53
* f54 = sh2025_AL; expected 0.03231499960519041
scalar f54 = f2/f52
display "sh2025_AL = " %20.6f f54
* f55 = sh2025_AR; expected 0.015504361297830442
scalar f55 = f3/f52
display "sh2025_AR = " %20.6f f55
* f56 = sh2025_AZ; expected 0.026320932234940902
scalar f56 = f4/f52
display "sh2025_AZ = " %20.6f f56
* f57 = sh2025_CA; expected 0.046351297632499615
scalar f57 = f5/f52
display "sh2025_CA = " %20.6f f57
* f58 = sh2025_CO; expected 0.01280102508208238
scalar f58 = f6/f52
display "sh2025_CO = " %20.6f f58
* f59 = sh2025_CT; expected 0.009892199793289615
scalar f59 = f7/f52
display "sh2025_CT = " %20.6f f59
* f60 = sh2025_DC; expected 4.478134295328962e-05
scalar f60 = f8/f52
display "sh2025_DC = " %20.6f f60
* f61 = sh2025_DE; expected 0.001234259618425946
scalar f61 = f9/f52
display "sh2025_DE = " %20.6f f61
* f62 = sh2025_FL; expected 0.06062401516170757
scalar f62 = f10/f52
display "sh2025_FL = " %20.6f f62
* f63 = sh2025_GA; expected 0.03292371786184921
scalar f63 = f11/f52
display "sh2025_GA = " %20.6f f63
* f64 = sh2025_HI; expected 0.002106909552167289
scalar f64 = f12/f52
display "sh2025_HI = " %20.6f f64
* f65 = sh2025_IA; expected 0.016837119013486956
scalar f65 = f13/f52
display "sh2025_IA = " %20.6f f65
* f66 = sh2025_ID; expected 0.004584230176348402
scalar f66 = f14/f52
display "sh2025_ID = " %20.6f f66
* f67 = sh2025_IL; expected 0.043349053675878386
scalar f67 = f15/f52
display "sh2025_IL = " %20.6f f67
* f68 = sh2025_IN; expected 0.02415725157530502
scalar f68 = f16/f52
display "sh2025_IN = " %20.6f f68
* f69 = sh2025_KS; expected 0.014007715352811754
scalar f69 = f17/f52
display "sh2025_KS = " %20.6f f69
* f70 = sh2025_KY; expected 0.016807441159608957
scalar f70 = f18/f52
display "sh2025_KY = " %20.6f f70
* f71 = sh2025_LA; expected 0.023139252189865494
scalar f71 = f19/f52
display "sh2025_LA = " %20.6f f71
* f72 = sh2025_MA; expected 0.0050746717785343145
scalar f72 = f20/f52
display "sh2025_MA = " %20.6f f72
* f73 = sh2025_MD; expected 0.008498441478786067
scalar f73 = f21/f52
display "sh2025_MD = " %20.6f f73
* f74 = sh2025_ME; expected 0.0033543411828543517
scalar f74 = f22/f52
display "sh2025_ME = " %20.6f f74
* f75 = sh2025_MI; expected 0.029046523346769708
scalar f75 = f23/f52
display "sh2025_MI = " %20.6f f75
* f76 = sh2025_MN; expected 0.013294918777268445
scalar f76 = f24/f52
display "sh2025_MN = " %20.6f f76
* f77 = sh2025_MO; expected 0.0161641614172779
scalar f77 = f25/f52
display "sh2025_MO = " %20.6f f77
* f78 = sh2025_MS; expected 0.01772403210273779
scalar f78 = f26/f52
display "sh2025_MS = " %20.6f f78
* f79 = sh2025_MT; expected 0.006039554966277023
scalar f79 = f27/f52
display "sh2025_MT = " %20.6f f79
* f80 = sh2025_NC; expected 0.03043949686181273
scalar f80 = f28/f52
display "sh2025_NC = " %20.6f f80
* f81 = sh2025_ND; expected 0.009688825678362142
scalar f81 = f29/f52
display "sh2025_ND = " %20.6f f81
* f82 = sh2025_NE; expected 0.008996168869032038
scalar f82 = f30/f52
display "sh2025_NE = " %20.6f f82
* f83 = sh2025_NH; expected 0.004319123700059597
scalar f83 = f31/f52
display "sh2025_NH = " %20.6f f83
* f84 = sh2025_NJ; expected 0.013776948101481131
scalar f84 = f32/f52
display "sh2025_NJ = " %20.6f f84
* f85 = sh2025_NM; expected 0.008912826793871445
scalar f85 = f33/f52
display "sh2025_NM = " %20.6f f85
* f86 = sh2025_NV; expected 0.010212992920761176
scalar f86 = f34/f52
display "sh2025_NV = " %20.6f f86
* f87 = sh2025_NY; expected 0.0295898754937409
scalar f87 = f35/f52
display "sh2025_NY = " %20.6f f87
* f88 = sh2025_OH; expected 0.03284295247064287
scalar f88 = f36/f52
display "sh2025_OH = " %20.6f f88
* f89 = sh2025_OK; expected 0.020315037406474407
scalar f89 = f37/f52
display "sh2025_OK = " %20.6f f89
* f90 = sh2025_OR; expected 0.014527035202730928
scalar f90 = f38/f52
display "sh2025_OR = " %20.6f f90
* f91 = sh2025_PA; expected 0.05552975522470352
scalar f91 = f39/f52
display "sh2025_PA = " %20.6f f91
* f92 = sh2025_RI; expected 0.0022173891269609298
scalar f92 = f40/f52
display "sh2025_RI = " %20.6f f92
* f93 = sh2025_SC; expected 0.023489789710899097
scalar f93 = f41/f52
display "sh2025_SC = " %20.6f f93
* f94 = sh2025_SD; expected 0.004941375453654834
scalar f94 = f42/f52
display "sh2025_SD = " %20.6f f94
* f95 = sh2025_TN; expected 0.017049913393109954
scalar f95 = f43/f52
display "sh2025_TN = " %20.6f f95
* f96 = sh2025_TX; expected 0.13581426108363948
scalar f96 = f44/f52
display "sh2025_TX = " %20.6f f96
* f97 = sh2025_UT; expected 0.00862006980430761
scalar f97 = f45/f52
display "sh2025_UT = " %20.6f f97
* f98 = sh2025_VA; expected 0.024042476082442515
scalar f98 = f46/f52
display "sh2025_VA = " %20.6f f98
* f99 = sh2025_VT; expected 0.00045943892972978063
scalar f99 = f47/f52
display "sh2025_VT = " %20.6f f99
* f100 = sh2025_WA; expected 0.02297620939686108
scalar f100 = f48/f52
display "sh2025_WA = " %20.6f f100
* f101 = sh2025_WI; expected 0.014972352338751781
scalar f101 = f49/f52
display "sh2025_WI = " %20.6f f101
* f102 = sh2025_WV; expected 0.012065335892535512
scalar f102 = f50/f52
display "sh2025_WV = " %20.6f f102
* f103 = sh2025_WY; expected 0.010299711412573615
scalar f103 = f51/f52
display "sh2025_WY = " %20.6f f103
* f104 = g2026_AK; expected 5527910.5
quietly summarize value if role == "g2026_AK"
scalar f104 = r(sum)
display "g2026_AK = " %20.6f f104
* f105 = g2026_AL; expected 109826269.48
quietly summarize value if role == "g2026_AL"
scalar f105 = r(sum)
display "g2026_AL = " %20.6f f105
* f106 = g2026_AR; expected 52315169.08
quietly summarize value if role == "g2026_AR"
scalar f106 = r(sum)
display "g2026_AR = " %20.6f f106
* f107 = g2026_AZ; expected 92655686.89
quietly summarize value if role == "g2026_AZ"
scalar f107 = r(sum)
display "g2026_AZ = " %20.6f f107
* f108 = g2026_CA; expected 153208657.44
quietly summarize value if role == "g2026_CA"
scalar f108 = r(sum)
display "g2026_CA = " %20.6f f108
* f109 = g2026_CO; expected 41972749.37
quietly summarize value if role == "g2026_CO"
scalar f109 = r(sum)
display "g2026_CO = " %20.6f f109
* f110 = g2026_CT; expected 34914069.58
quietly summarize value if role == "g2026_CT"
scalar f110 = r(sum)
display "g2026_CT = " %20.6f f110
* f111 = g2026_DC; expected 163042.64
quietly summarize value if role == "g2026_DC"
scalar f111 = r(sum)
display "g2026_DC = " %20.6f f111
* f112 = g2026_DE; expected 3709308.85
quietly summarize value if role == "g2026_DE"
scalar f112 = r(sum)
display "g2026_DE = " %20.6f f112
* f113 = g2026_FL; expected 211884270.85999998
quietly summarize value if role == "g2026_FL"
scalar f113 = r(sum)
display "g2026_FL = " %20.6f f113
* f114 = g2026_GA; expected 115056619.31
quietly summarize value if role == "g2026_GA"
scalar f114 = r(sum)
display "g2026_GA = " %20.6f f114
* f115 = g2026_HI; expected 7042865.79
quietly summarize value if role == "g2026_HI"
scalar f115 = r(sum)
display "g2026_HI = " %20.6f f115
* f116 = g2026_IA; expected 55723603.23
quietly summarize value if role == "g2026_IA"
scalar f116 = r(sum)
display "g2026_IA = " %20.6f f116
* f117 = g2026_ID; expected 16370183.27
quietly summarize value if role == "g2026_ID"
scalar f117 = r(sum)
display "g2026_ID = " %20.6f f117
* f118 = g2026_IL; expected 149960167.13
quietly summarize value if role == "g2026_IL"
scalar f118 = r(sum)
display "g2026_IL = " %20.6f f118
* f119 = g2026_IN; expected 83463779.19
quietly summarize value if role == "g2026_IN"
scalar f119 = r(sum)
display "g2026_IN = " %20.6f f119
* f120 = g2026_KS; expected 50216569.61
quietly summarize value if role == "g2026_KS"
scalar f120 = r(sum)
display "g2026_KS = " %20.6f f120
* f121 = g2026_KY; expected 56350660.86
quietly summarize value if role == "g2026_KY"
scalar f121 = r(sum)
display "g2026_KY = " %20.6f f121
* f122 = g2026_LA; expected 83324686.27
quietly summarize value if role == "g2026_LA"
scalar f122 = r(sum)
display "g2026_LA = " %20.6f f122
* f123 = g2026_MA; expected 14400477.97
quietly summarize value if role == "g2026_MA"
scalar f123 = r(sum)
display "g2026_MA = " %20.6f f123
* f124 = g2026_MD; expected 31174244.740000002
quietly summarize value if role == "g2026_MD"
scalar f124 = r(sum)
display "g2026_MD = " %20.6f f124
* f125 = g2026_ME; expected 10962091.34
quietly summarize value if role == "g2026_ME"
scalar f125 = r(sum)
display "g2026_ME = " %20.6f f125
* f126 = g2026_MI; expected 93343501.56
quietly summarize value if role == "g2026_MI"
scalar f126 = r(sum)
display "g2026_MI = " %20.6f f126
* f127 = g2026_MN; expected 43227552.1
quietly summarize value if role == "g2026_MN"
scalar f127 = r(sum)
display "g2026_MN = " %20.6f f127
* f128 = g2026_MO; expected 55366572.79
quietly summarize value if role == "g2026_MO"
scalar f128 = r(sum)
display "g2026_MO = " %20.6f f128
* f129 = g2026_MS; expected 61388748.49
quietly summarize value if role == "g2026_MS"
scalar f129 = r(sum)
display "g2026_MS = " %20.6f f129
* f130 = g2026_MT; expected 19851062.05
quietly summarize value if role == "g2026_MT"
scalar f130 = r(sum)
display "g2026_MT = " %20.6f f130
* f131 = g2026_NC; expected 108362706.45
quietly summarize value if role == "g2026_NC"
scalar f131 = r(sum)
display "g2026_NC = " %20.6f f131
* f132 = g2026_ND; expected 33731045.2
quietly summarize value if role == "g2026_ND"
scalar f132 = r(sum)
display "g2026_ND = " %20.6f f132
* f133 = g2026_NE; expected 29672655.88
quietly summarize value if role == "g2026_NE"
scalar f133 = r(sum)
display "g2026_NE = " %20.6f f133
* f134 = g2026_NH; expected 13762149.22
quietly summarize value if role == "g2026_NH"
scalar f134 = r(sum)
display "g2026_NH = " %20.6f f134
* f135 = g2026_NJ; expected 46608662.58
quietly summarize value if role == "g2026_NJ"
scalar f135 = r(sum)
display "g2026_NJ = " %20.6f f135
* f136 = g2026_NM; expected 36456452.58
quietly summarize value if role == "g2026_NM"
scalar f136 = r(sum)
display "g2026_NM = " %20.6f f136
* f137 = g2026_NV; expected 37322779.95
quietly summarize value if role == "g2026_NV"
scalar f137 = r(sum)
display "g2026_NV = " %20.6f f137
* f138 = g2026_NY; expected 102733129.75
quietly summarize value if role == "g2026_NY"
scalar f138 = r(sum)
display "g2026_NY = " %20.6f f138
* f139 = g2026_OH; expected 119964672.53
quietly summarize value if role == "g2026_OH"
scalar f139 = r(sum)
display "g2026_OH = " %20.6f f139
* f140 = g2026_OK; expected 76562785.67
quietly summarize value if role == "g2026_OK"
scalar f140 = r(sum)
display "g2026_OK = " %20.6f f140
* f141 = g2026_OR; expected 50071812.449999996
quietly summarize value if role == "g2026_OR"
scalar f141 = r(sum)
display "g2026_OR = " %20.6f f141
* f142 = g2026_PA; expected 188522250.97
quietly summarize value if role == "g2026_PA"
scalar f142 = r(sum)
display "g2026_PA = " %20.6f f142
* f143 = g2026_RI; expected 6740001.05
quietly summarize value if role == "g2026_RI"
scalar f143 = r(sum)
display "g2026_RI = " %20.6f f143
* f144 = g2026_SC; expected 78927031.22
quietly summarize value if role == "g2026_SC"
scalar f144 = r(sum)
display "g2026_SC = " %20.6f f144
* f145 = g2026_SD; expected 15877403.05
quietly summarize value if role == "g2026_SD"
scalar f145 = r(sum)
display "g2026_SD = " %20.6f f145
* f146 = g2026_TN; expected 66675166.66
quietly summarize value if role == "g2026_TN"
scalar f146 = r(sum)
display "g2026_TN = " %20.6f f146
* f147 = g2026_TX; expected 483955885.33
quietly summarize value if role == "g2026_TX"
scalar f147 = r(sum)
display "g2026_TX = " %20.6f f147
* f148 = g2026_UT; expected 29818647.44
quietly summarize value if role == "g2026_UT"
scalar f148 = r(sum)
display "g2026_UT = " %20.6f f148
* f149 = g2026_VA; expected 81236153.46
quietly summarize value if role == "g2026_VA"
scalar f149 = r(sum)
display "g2026_VA = " %20.6f f149
* f150 = g2026_VT; expected 1520586.32
quietly summarize value if role == "g2026_VT"
scalar f150 = r(sum)
display "g2026_VT = " %20.6f f150
* f151 = g2026_WA; expected 82547299.96
quietly summarize value if role == "g2026_WA"
scalar f151 = r(sum)
display "g2026_WA = " %20.6f f151
* f152 = g2026_WI; expected 48727700.93
quietly summarize value if role == "g2026_WI"
scalar f152 = r(sum)
display "g2026_WI = " %20.6f f152
* f153 = g2026_WV; expected 42772849.93
quietly summarize value if role == "g2026_WV"
scalar f153 = r(sum)
display "g2026_WV = " %20.6f f153
* f154 = g2026_WY; expected 32052620.45
quietly summarize value if role == "g2026_WY"
scalar f154 = r(sum)
display "g2026_WY = " %20.6f f154
* f155 = g2026_US; expected 3468022969.23
quietly summarize value if role == "g2026_US"
scalar f155 = r(sum)
display "g2026_US = " %20.6f f155
* f156 = sh2026_AK; expected 0.0015939659422807553
scalar f156 = f104/f155
display "sh2026_AK = " %20.6f f156
* f157 = sh2026_AL; expected 0.031668264730202914
scalar f157 = f105/f155
display "sh2026_AL = " %20.6f f157
* f158 = sh2026_AR; expected 0.015085012280531537
scalar f158 = f106/f155
display "sh2026_AR = " %20.6f f158
* f159 = sh2026_AZ; expected 0.026717149140039347
scalar f159 = f107/f155
display "sh2026_AZ = " %20.6f f159
* f160 = sh2026_CA; expected 0.04417752096780855
scalar f160 = f108/f155
display "sh2026_CA = " %20.6f f160
* f161 = sh2026_CO; expected 0.012102788748056979
scalar f161 = f109/f155
display "sh2026_CO = " %20.6f f161
* f162 = sh2026_CT; expected 0.01006742743337479
scalar f162 = f110/f155
display "sh2026_CT = " %20.6f f162
* f163 = sh2026_DC; expected 4.7013137296550294e-05
scalar f163 = f111/f155
display "sh2026_DC = " %20.6f f163
* f164 = sh2026_DE; expected 0.001069574475979775
scalar f164 = f112/f155
display "sh2026_DE = " %20.6f f164
* f165 = sh2026_FL; expected 0.06109655926155654
scalar f165 = f113/f155
display "sh2026_FL = " %20.6f f165
* f166 = sh2026_GA; expected 0.03317642943280328
scalar f166 = f114/f155
display "sh2026_GA = " %20.6f f166
* f167 = sh2026_HI; expected 0.0020308013679516423
scalar f167 = f115/f155
display "sh2026_HI = " %20.6f f167
* f168 = sh2026_IA; expected 0.016067829920507194
scalar f168 = f116/f155
display "sh2026_IA = " %20.6f f168
* f169 = sh2026_ID; expected 0.004720321467084933
scalar f169 = f117/f155
display "sh2026_ID = " %20.6f f169
* f170 = sh2026_IL; expected 0.04324082293010171
scalar f170 = f118/f155
display "sh2026_IL = " %20.6f f170
* f171 = sh2026_IN; expected 0.024066674278265043
scalar f171 = f119/f155
display "sh2026_IN = " %20.6f f171
* f172 = sh2026_KS; expected 0.0144798837999477
scalar f172 = f120/f155
display "sh2026_KS = " %20.6f f172
* f173 = sh2026_KY; expected 0.01624864118835737
scalar f173 = f121/f155
display "sh2026_KY = " %20.6f f173
* f174 = sh2026_LA; expected 0.024026567012184596
scalar f174 = f122/f155
display "sh2026_LA = " %20.6f f174
* f175 = sh2026_MA; expected 0.004152359456026705
scalar f175 = f123/f155
display "sh2026_MA = " %20.6f f175
* f176 = sh2026_MD; expected 0.008989053710599148
scalar f176 = f124/f155
display "sh2026_MD = " %20.6f f176
* f177 = sh2026_ME; expected 0.003160905056644967
scalar f177 = f125/f155
display "sh2026_ME = " %20.6f f177
* f178 = sh2026_MI; expected 0.026915479622882925
scalar f178 = f126/f155
display "sh2026_MI = " %20.6f f178
* f179 = sh2026_MN; expected 0.012464609514855016
scalar f179 = f127/f155
display "sh2026_MN = " %20.6f f179
* f180 = sh2026_MO; expected 0.015964880648496094
scalar f180 = f128/f155
display "sh2026_MO = " %20.6f f180
* f181 = sh2026_MS; expected 0.017701367330802326
scalar f181 = f129/f155
display "sh2026_MS = " %20.6f f181
* f182 = sh2026_MT; expected 0.005724028423723936
scalar f182 = f130/f155
display "sh2026_MT = " %20.6f f182
* f183 = sh2026_NC; expected 0.031246248197156438
scalar f183 = f131/f155
display "sh2026_NC = " %20.6f f183
* f184 = sh2026_ND; expected 0.009726303862251887
scalar f184 = f132/f155
display "sh2026_ND = " %20.6f f184
* f185 = sh2026_NE; expected 0.008556072477970978
scalar f185 = f133/f155
display "sh2026_NE = " %20.6f f185
* f186 = sh2026_NH; expected 0.003968298175099916
scalar f186 = f134/f155
display "sh2026_NH = " %20.6f f186
* f187 = sh2026_NJ; expected 0.01343954840943526
scalar f187 = f135/f155
display "sh2026_NJ = " %20.6f f187
* f188 = sh2026_NM; expected 0.010512171604242393
scalar f188 = f136/f155
display "sh2026_NM = " %20.6f f188
* f189 = sh2026_NV; expected 0.010761975996452735
scalar f189 = f137/f155
display "sh2026_NV = " %20.6f f189
* f190 = sh2026_NY; expected 0.02962296693577254
scalar f190 = f138/f155
display "sh2026_NY = " %20.6f f190
* f191 = sh2026_OH; expected 0.03459166031897291
scalar f191 = f139/f155
display "sh2026_OH = " %20.6f f191
* f192 = sh2026_OK; expected 0.022076781598421514
scalar f192 = f140/f155
display "sh2026_OK = " %20.6f f192
* f193 = sh2026_OR; expected 0.014438143257487527
scalar f193 = f141/f155
display "sh2026_OR = " %20.6f f193
* f194 = sh2026_PA; expected 0.05436015062260597
scalar f194 = f142/f155
display "sh2026_PA = " %20.6f f194
* f195 = sh2026_RI; expected 0.0019434707064516566
scalar f195 = f143/f155
display "sh2026_RI = " %20.6f f195
* f196 = sh2026_SC; expected 0.022758508787363668
scalar f196 = f144/f155
display "sh2026_SC = " %20.6f f196
* f197 = sh2026_SD; expected 0.00457822891914849
scalar f197 = f145/f155
display "sh2026_SD = " %20.6f f197
* f198 = sh2026_TN; expected 0.01922569926773114
scalar f198 = f146/f155
display "sh2026_TN = " %20.6f f198
* f199 = sh2026_TX; expected 0.13954806228906033
scalar f199 = f147/f155
display "sh2026_TX = " %20.6f f199
* f200 = sh2026_UT; expected 0.008598168958096777
scalar f200 = f148/f155
display "sh2026_UT = " %20.6f f200
* f201 = sh2026_VA; expected 0.023424341240172564
scalar f201 = f149/f155
display "sh2026_VA = " %20.6f f201
* f202 = sh2026_VT; expected 0.0004384591259894722
scalar f202 = f150/f155
display "sh2026_VT = " %20.6f f202
* f203 = sh2026_WA; expected 0.023802408661188264
scalar f203 = f151/f155
display "sh2026_WA = " %20.6f f203
* f204 = sh2026_WI; expected 0.014050570414998992
scalar f204 = f152/f155
display "sh2026_WI = " %20.6f f204
* f205 = sh2026_WV; expected 0.012333496724070657
scalar f205 = f153/f155
display "sh2026_WV = " %20.6f f205
* f206 = sh2026_WY; expected 0.009242332226281822
scalar f206 = f154/f155
display "sh2026_WY = " %20.6f f206
* f207 = pop_TX; expected 31709821.0
quietly summarize value if role == "pop_TX"
scalar f207 = r(sum)
display "pop_TX = " %20.6f f207
* f208 = pop_CA; expected 39355309.0
quietly summarize value if role == "pop_CA"
scalar f208 = r(sum)
display "pop_CA = " %20.6f f208
* f209 = pop_US; expected 341784857.0
quietly summarize value if role == "pop_US"
scalar f209 = r(sum)
display "pop_US = " %20.6f f209
* f210 = popsh_TX; expected 0.09277713845584445
scalar f210 = f207/f209
display "popsh_TX = " %20.6f f210
* f211 = popsh_CA; expected 0.11514643845089954
scalar f211 = f208/f209
display "popsh_CA = " %20.6f f211
