* Reprint the figures of question q252 of chain 920 from q252.csv (Stata; not run here).
* In which state does nuclear power make the largest share of the electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q252.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_ALL; expected 3468022969.23
quietly summarize value if role == "US_ALL"
scalar f1 = r(sum)
display "US_ALL = " %20.6f f1
* f2 = US_NUC; expected 595750466.0
quietly summarize value if role == "US_NUC"
scalar f2 = r(sum)
display "US_NUC = " %20.6f f2
* f3 = US_NUC_pct; expected 17.178388704048107
scalar f3 = f2/f1*100
display "US_NUC_pct = " %20.6f f3
* f4 = AK_ALL; expected 5527910.5
quietly summarize value if role == "AK_ALL"
scalar f4 = r(sum)
display "AK_ALL = " %20.6f f4
* f5 = AL_ALL; expected 109826269.48
quietly summarize value if role == "AL_ALL"
scalar f5 = r(sum)
display "AL_ALL = " %20.6f f5
* f6 = AL_NUC; expected 33846521.0
quietly summarize value if role == "AL_NUC"
scalar f6 = r(sum)
display "AL_NUC = " %20.6f f6
* f7 = AL_NUC_pct; expected 30.818237895409574
scalar f7 = f6/f5*100
display "AL_NUC_pct = " %20.6f f7
* f8 = AR_ALL; expected 52315169.08
quietly summarize value if role == "AR_ALL"
scalar f8 = r(sum)
display "AR_ALL = " %20.6f f8
* f9 = AR_NUC; expected 10869067.0
quietly summarize value if role == "AR_NUC"
scalar f9 = r(sum)
display "AR_NUC = " %20.6f f9
* f10 = AR_NUC_pct; expected 20.776128972036958
scalar f10 = f9/f8*100
display "AR_NUC_pct = " %20.6f f10
* f11 = AZ_ALL; expected 92655686.89
quietly summarize value if role == "AZ_ALL"
scalar f11 = r(sum)
display "AZ_ALL = " %20.6f f11
* f12 = AZ_NUC; expected 24334077.0
quietly summarize value if role == "AZ_NUC"
scalar f12 = r(sum)
display "AZ_NUC = " %20.6f f12
* f13 = AZ_NUC_pct; expected 26.26290713152793
scalar f13 = f12/f11*100
display "AZ_NUC_pct = " %20.6f f13
* f14 = CA_ALL; expected 153208657.44
quietly summarize value if role == "CA_ALL"
scalar f14 = r(sum)
display "CA_ALL = " %20.6f f14
* f15 = CA_NUC; expected 14478782.0
quietly summarize value if role == "CA_NUC"
scalar f15 = r(sum)
display "CA_NUC = " %20.6f f15
* f16 = CA_NUC_pct; expected 9.450368041812665
scalar f16 = f15/f14*100
display "CA_NUC_pct = " %20.6f f16
* f17 = CO_ALL; expected 41972749.37
quietly summarize value if role == "CO_ALL"
scalar f17 = r(sum)
display "CO_ALL = " %20.6f f17
* f18 = CT_ALL; expected 34914069.58
quietly summarize value if role == "CT_ALL"
scalar f18 = r(sum)
display "CT_ALL = " %20.6f f18
* f19 = CT_NUC; expected 12707613.0
quietly summarize value if role == "CT_NUC"
scalar f19 = r(sum)
display "CT_NUC = " %20.6f f19
* f20 = CT_NUC_pct; expected 36.396825557337394
scalar f20 = f19/f18*100
display "CT_NUC_pct = " %20.6f f20
* f21 = DC_ALL; expected 163042.64
quietly summarize value if role == "DC_ALL"
scalar f21 = r(sum)
display "DC_ALL = " %20.6f f21
* f22 = DE_ALL; expected 3709308.85
quietly summarize value if role == "DE_ALL"
scalar f22 = r(sum)
display "DE_ALL = " %20.6f f22
* f23 = FL_ALL; expected 211884270.85999998
quietly summarize value if role == "FL_ALL"
scalar f23 = r(sum)
display "FL_ALL = " %20.6f f23
* f24 = FL_NUC; expected 20765452.0
quietly summarize value if role == "FL_NUC"
scalar f24 = r(sum)
display "FL_NUC = " %20.6f f24
* f25 = FL_NUC_pct; expected 9.800374475989548
scalar f25 = f24/f23*100
display "FL_NUC_pct = " %20.6f f25
* f26 = GA_ALL; expected 115056619.31
quietly summarize value if role == "GA_ALL"
scalar f26 = r(sum)
display "GA_ALL = " %20.6f f26
* f27 = GA_NUC; expected 37332381.0
quietly summarize value if role == "GA_NUC"
scalar f27 = r(sum)
display "GA_NUC = " %20.6f f27
* f28 = GA_NUC_pct; expected 32.446965001999935
scalar f28 = f27/f26*100
display "GA_NUC_pct = " %20.6f f28
* f29 = HI_ALL; expected 7042865.79
quietly summarize value if role == "HI_ALL"
scalar f29 = r(sum)
display "HI_ALL = " %20.6f f29
* f30 = IA_ALL; expected 55723603.23
quietly summarize value if role == "IA_ALL"
scalar f30 = r(sum)
display "IA_ALL = " %20.6f f30
* f31 = ID_ALL; expected 16370183.27
quietly summarize value if role == "ID_ALL"
scalar f31 = r(sum)
display "ID_ALL = " %20.6f f31
* f32 = IL_ALL; expected 149960167.13
quietly summarize value if role == "IL_ALL"
scalar f32 = r(sum)
display "IL_ALL = " %20.6f f32
* f33 = IL_NUC; expected 73204807.0
quietly summarize value if role == "IL_NUC"
scalar f33 = r(sum)
display "IL_NUC = " %20.6f f33
* f34 = IL_NUC_pct; expected 48.816167920471166
scalar f34 = f33/f32*100
display "IL_NUC_pct = " %20.6f f34
* f35 = IN_ALL; expected 83463779.19
quietly summarize value if role == "IN_ALL"
scalar f35 = r(sum)
display "IN_ALL = " %20.6f f35
* f36 = KS_ALL; expected 50216569.61
quietly summarize value if role == "KS_ALL"
scalar f36 = r(sum)
display "KS_ALL = " %20.6f f36
* f37 = KS_NUC; expected 7947680.0
quietly summarize value if role == "KS_NUC"
scalar f37 = r(sum)
display "KS_NUC = " %20.6f f37
* f38 = KS_NUC_pct; expected 15.82680788776404
scalar f38 = f37/f36*100
display "KS_NUC_pct = " %20.6f f38
* f39 = KY_ALL; expected 56350660.86
quietly summarize value if role == "KY_ALL"
scalar f39 = r(sum)
display "KY_ALL = " %20.6f f39
* f40 = LA_ALL; expected 83324686.27
quietly summarize value if role == "LA_ALL"
scalar f40 = r(sum)
display "LA_ALL = " %20.6f f40
* f41 = LA_NUC; expected 13510935.0
quietly summarize value if role == "LA_NUC"
scalar f41 = r(sum)
display "LA_NUC = " %20.6f f41
* f42 = LA_NUC_pct; expected 16.214804525300018
scalar f42 = f41/f40*100
display "LA_NUC_pct = " %20.6f f42
* f43 = MA_ALL; expected 14400477.97
quietly summarize value if role == "MA_ALL"
scalar f43 = r(sum)
display "MA_ALL = " %20.6f f43
* f44 = MD_ALL; expected 31174244.740000002
quietly summarize value if role == "MD_ALL"
scalar f44 = r(sum)
display "MD_ALL = " %20.6f f44
* f45 = MD_NUC; expected 10984184.0
quietly summarize value if role == "MD_NUC"
scalar f45 = r(sum)
display "MD_NUC = " %20.6f f45
* f46 = MD_NUC_pct; expected 35.23480389536455
scalar f46 = f45/f44*100
display "MD_NUC_pct = " %20.6f f46
* f47 = ME_ALL; expected 10962091.34
quietly summarize value if role == "ME_ALL"
scalar f47 = r(sum)
display "ME_ALL = " %20.6f f47
* f48 = MI_ALL; expected 93343501.56
quietly summarize value if role == "MI_ALL"
scalar f48 = r(sum)
display "MI_ALL = " %20.6f f48
* f49 = MI_NUC; expected 19290540.0
quietly summarize value if role == "MI_NUC"
scalar f49 = r(sum)
display "MI_NUC = " %20.6f f49
* f50 = MI_NUC_pct; expected 20.66618423094005
scalar f50 = f49/f48*100
display "MI_NUC_pct = " %20.6f f50
* f51 = MN_ALL; expected 43227552.1
quietly summarize value if role == "MN_ALL"
scalar f51 = r(sum)
display "MN_ALL = " %20.6f f51
* f52 = MN_NUC; expected 10026604.0
quietly summarize value if role == "MN_NUC"
scalar f52 = r(sum)
display "MN_NUC = " %20.6f f52
* f53 = MN_NUC_pct; expected 23.19493821164118
scalar f53 = f52/f51*100
display "MN_NUC_pct = " %20.6f f53
* f54 = MO_ALL; expected 55366572.79
quietly summarize value if role == "MO_ALL"
scalar f54 = r(sum)
display "MO_ALL = " %20.6f f54
* f55 = MO_NUC; expected 7811006.0
quietly summarize value if role == "MO_NUC"
scalar f55 = r(sum)
display "MO_NUC = " %20.6f f55
* f56 = MO_NUC_pct; expected 14.107801163034567
scalar f56 = f55/f54*100
display "MO_NUC_pct = " %20.6f f56
* f57 = MS_ALL; expected 61388748.49
quietly summarize value if role == "MS_ALL"
scalar f57 = r(sum)
display "MS_ALL = " %20.6f f57
* f58 = MS_NUC; expected 7555716.0
quietly summarize value if role == "MS_NUC"
scalar f58 = r(sum)
display "MS_NUC = " %20.6f f58
* f59 = MS_NUC_pct; expected 12.307981814014008
scalar f59 = f58/f57*100
display "MS_NUC_pct = " %20.6f f59
* f60 = MT_ALL; expected 19851062.05
quietly summarize value if role == "MT_ALL"
scalar f60 = r(sum)
display "MT_ALL = " %20.6f f60
* f61 = NC_ALL; expected 108362706.45
quietly summarize value if role == "NC_ALL"
scalar f61 = r(sum)
display "NC_ALL = " %20.6f f61
* f62 = NC_NUC; expected 30926209.0
quietly summarize value if role == "NC_NUC"
scalar f62 = r(sum)
display "NC_NUC = " %20.6f f62
* f63 = NC_NUC_pct; expected 28.539531738504305
scalar f63 = f62/f61*100
display "NC_NUC_pct = " %20.6f f63
* f64 = ND_ALL; expected 33731045.2
quietly summarize value if role == "ND_ALL"
scalar f64 = r(sum)
display "ND_ALL = " %20.6f f64
* f65 = NE_ALL; expected 29672655.88
quietly summarize value if role == "NE_ALL"
scalar f65 = r(sum)
display "NE_ALL = " %20.6f f65
* f66 = NE_NUC; expected 4901111.0
quietly summarize value if role == "NE_NUC"
scalar f66 = r(sum)
display "NE_NUC = " %20.6f f66
* f67 = NE_NUC_pct; expected 16.517264311697332
scalar f67 = f66/f65*100
display "NE_NUC_pct = " %20.6f f67
* f68 = NH_ALL; expected 13762149.22
quietly summarize value if role == "NH_ALL"
scalar f68 = r(sum)
display "NH_ALL = " %20.6f f68
* f69 = NH_NUC; expected 7127360.0
quietly summarize value if role == "NH_NUC"
scalar f69 = r(sum)
display "NH_NUC = " %20.6f f69
* f70 = NH_NUC_pct; expected 51.78958523165904
scalar f70 = f69/f68*100
display "NH_NUC_pct = " %20.6f f70
* f71 = NJ_ALL; expected 46608662.58
quietly summarize value if role == "NJ_ALL"
scalar f71 = r(sum)
display "NJ_ALL = " %20.6f f71
* f72 = NJ_NUC; expected 21472221.0
quietly summarize value if role == "NJ_NUC"
scalar f72 = r(sum)
display "NJ_NUC = " %20.6f f72
* f73 = NJ_NUC_pct; expected 46.06916356620332
scalar f73 = f72/f71*100
display "NJ_NUC_pct = " %20.6f f73
* f74 = NM_ALL; expected 36456452.58
quietly summarize value if role == "NM_ALL"
scalar f74 = r(sum)
display "NM_ALL = " %20.6f f74
* f75 = NV_ALL; expected 37322779.95
quietly summarize value if role == "NV_ALL"
scalar f75 = r(sum)
display "NV_ALL = " %20.6f f75
* f76 = NY_ALL; expected 102733129.75
quietly summarize value if role == "NY_ALL"
scalar f76 = r(sum)
display "NY_ALL = " %20.6f f76
* f77 = NY_NUC; expected 19889491.0
quietly summarize value if role == "NY_NUC"
scalar f77 = r(sum)
display "NY_NUC = " %20.6f f77
* f78 = NY_NUC_pct; expected 19.360347580571982
scalar f78 = f77/f76*100
display "NY_NUC_pct = " %20.6f f78
* f79 = OH_ALL; expected 119964672.53
quietly summarize value if role == "OH_ALL"
scalar f79 = r(sum)
display "OH_ALL = " %20.6f f79
* f80 = OH_NUC; expected 13001381.0
quietly summarize value if role == "OH_NUC"
scalar f80 = r(sum)
display "OH_NUC = " %20.6f f80
* f81 = OH_NUC_pct; expected 10.837674730240852
scalar f81 = f80/f79*100
display "OH_NUC_pct = " %20.6f f81
* f82 = OK_ALL; expected 76562785.67
quietly summarize value if role == "OK_ALL"
scalar f82 = r(sum)
display "OK_ALL = " %20.6f f82
* f83 = OR_ALL; expected 50071812.449999996
quietly summarize value if role == "OR_ALL"
scalar f83 = r(sum)
display "OR_ALL = " %20.6f f83
* f84 = PA_ALL; expected 188522250.97
quietly summarize value if role == "PA_ALL"
scalar f84 = r(sum)
display "PA_ALL = " %20.6f f84
* f85 = PA_NUC; expected 57132537.0
quietly summarize value if role == "PA_NUC"
scalar f85 = r(sum)
display "PA_NUC = " %20.6f f85
* f86 = PA_NUC_pct; expected 30.305460870553492
scalar f86 = f85/f84*100
display "PA_NUC_pct = " %20.6f f86
* f87 = RI_ALL; expected 6740001.05
quietly summarize value if role == "RI_ALL"
scalar f87 = r(sum)
display "RI_ALL = " %20.6f f87
* f88 = SC_ALL; expected 78927031.22
quietly summarize value if role == "SC_ALL"
scalar f88 = r(sum)
display "SC_ALL = " %20.6f f88
* f89 = SC_NUC; expected 40173165.0
quietly summarize value if role == "SC_NUC"
scalar f89 = r(sum)
display "SC_NUC = " %20.6f f89
* f90 = SC_NUC_pct; expected 50.89912084495099
scalar f90 = f89/f88*100
display "SC_NUC_pct = " %20.6f f90
* f91 = SD_ALL; expected 15877403.05
quietly summarize value if role == "SD_ALL"
scalar f91 = r(sum)
display "SD_ALL = " %20.6f f91
* f92 = TN_ALL; expected 66675166.66
quietly summarize value if role == "TN_ALL"
scalar f92 = r(sum)
display "TN_ALL = " %20.6f f92
* f93 = TN_NUC; expected 29356683.0
quietly summarize value if role == "TN_NUC"
scalar f93 = r(sum)
display "TN_NUC = " %20.6f f93
* f94 = TN_NUC_pct; expected 44.02941075453174
scalar f94 = f93/f92*100
display "TN_NUC_pct = " %20.6f f94
* f95 = TX_ALL; expected 483955885.33
quietly summarize value if role == "TX_ALL"
scalar f95 = r(sum)
display "TX_ALL = " %20.6f f95
* f96 = TX_NUC; expected 30539642.0
quietly summarize value if role == "TX_NUC"
scalar f96 = r(sum)
display "TX_NUC = " %20.6f f96
* f97 = TX_NUC_pct; expected 6.31041855791786
scalar f97 = f96/f95*100
display "TX_NUC_pct = " %20.6f f97
* f98 = UT_ALL; expected 29818647.44
quietly summarize value if role == "UT_ALL"
scalar f98 = r(sum)
display "UT_ALL = " %20.6f f98
* f99 = VA_ALL; expected 81236153.46
quietly summarize value if role == "VA_ALL"
scalar f99 = r(sum)
display "VA_ALL = " %20.6f f99
* f100 = VA_NUC; expected 21935001.0
quietly summarize value if role == "VA_NUC"
scalar f100 = r(sum)
display "VA_NUC = " %20.6f f100
* f101 = VA_NUC_pct; expected 27.001525879484937
scalar f101 = f100/f99*100
display "VA_NUC_pct = " %20.6f f101
* f102 = VT_ALL; expected 1520586.32
quietly summarize value if role == "VT_ALL"
scalar f102 = r(sum)
display "VT_ALL = " %20.6f f102
* f103 = WA_ALL; expected 82547299.96
quietly summarize value if role == "WA_ALL"
scalar f103 = r(sum)
display "WA_ALL = " %20.6f f103
* f104 = WA_NUC; expected 7255163.0
quietly summarize value if role == "WA_NUC"
scalar f104 = r(sum)
display "WA_NUC = " %20.6f f104
* f105 = WA_NUC_pct; expected 8.789097891167415
scalar f105 = f104/f103*100
display "WA_NUC_pct = " %20.6f f105
* f106 = WI_ALL; expected 48727700.93
quietly summarize value if role == "WI_ALL"
scalar f106 = r(sum)
display "WI_ALL = " %20.6f f106
* f107 = WI_NUC; expected 7375137.0
quietly summarize value if role == "WI_NUC"
scalar f107 = r(sum)
display "WI_NUC = " %20.6f f107
* f108 = WI_NUC_pct; expected 15.135409344665751
scalar f108 = f107/f106*100
display "WI_NUC_pct = " %20.6f f108
* f109 = WV_ALL; expected 42772849.93
quietly summarize value if role == "WV_ALL"
scalar f109 = r(sum)
display "WV_ALL = " %20.6f f109
* f110 = WY_ALL; expected 32052620.45
quietly summarize value if role == "WY_ALL"
scalar f110 = r(sum)
display "WY_ALL = " %20.6f f110
