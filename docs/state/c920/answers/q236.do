* Reprint the figures of question q236 of chain 920 from q236.csv (Stata; not run here).
* In which state are there most electric cars for each public charger, and in which fewest?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q236.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AK_ev; expected 4100.0
quietly summarize value if role == "AK_ev"
assert r(N) == 1
scalar f1 = r(mean)
display "AK_ev = " %20.6f f1
* f2 = AK_ports; expected 213.0
quietly summarize value if role == "AK_ports"
assert r(N) == 1
scalar f2 = r(mean)
display "AK_ports = " %20.6f f2
* f3 = AK_ev_per_port; expected 19.248826291079812
scalar f3 = f1/f2
display "AK_ev_per_port = " %20.6f f3
* f4 = AL_ev; expected 24400.0
quietly summarize value if role == "AL_ev"
assert r(N) == 1
scalar f4 = r(mean)
display "AL_ev = " %20.6f f4
* f5 = AL_ports; expected 2119.0
quietly summarize value if role == "AL_ports"
assert r(N) == 1
scalar f5 = r(mean)
display "AL_ports = " %20.6f f5
* f6 = AL_ev_per_port; expected 11.514865502595564
scalar f6 = f4/f5
display "AL_ev_per_port = " %20.6f f6
* f7 = AR_ev; expected 12300.0
quietly summarize value if role == "AR_ev"
assert r(N) == 1
scalar f7 = r(mean)
display "AR_ev = " %20.6f f7
* f8 = AR_ports; expected 1192.0
quietly summarize value if role == "AR_ports"
assert r(N) == 1
scalar f8 = r(mean)
display "AR_ports = " %20.6f f8
* f9 = AR_ev_per_port; expected 10.318791946308725
scalar f9 = f7/f8
display "AR_ev_per_port = " %20.6f f9
* f10 = AZ_ev; expected 141800.0
quietly summarize value if role == "AZ_ev"
assert r(N) == 1
scalar f10 = r(mean)
display "AZ_ev = " %20.6f f10
* f11 = AZ_ports; expected 5072.0
quietly summarize value if role == "AZ_ports"
assert r(N) == 1
scalar f11 = r(mean)
display "AZ_ports = " %20.6f f11
* f12 = AZ_ev_per_port; expected 27.957413249211356
scalar f12 = f10/f11
display "AZ_ev_per_port = " %20.6f f12
* f13 = CA_ev; expected 1843100.0
quietly summarize value if role == "CA_ev"
assert r(N) == 1
scalar f13 = r(mean)
display "CA_ev = " %20.6f f13
* f14 = CA_ports; expected 74599.0
quietly summarize value if role == "CA_ports"
assert r(N) == 1
scalar f14 = r(mean)
display "CA_ports = " %20.6f f14
* f15 = CA_ev_per_port; expected 24.70676550624003
scalar f15 = f13/f14
display "CA_ev_per_port = " %20.6f f15
* f16 = CO_ev; expected 162800.0
quietly summarize value if role == "CO_ev"
assert r(N) == 1
scalar f16 = r(mean)
display "CO_ev = " %20.6f f16
* f17 = CO_ports; expected 7547.0
quietly summarize value if role == "CO_ports"
assert r(N) == 1
scalar f17 = r(mean)
display "CO_ports = " %20.6f f17
* f18 = CO_ev_per_port; expected 21.571485358420563
scalar f18 = f16/f17
display "CO_ev_per_port = " %20.6f f18
* f19 = CT_ev; expected 48800.0
quietly summarize value if role == "CT_ev"
assert r(N) == 1
scalar f19 = r(mean)
display "CT_ev = " %20.6f f19
* f20 = CT_ports; expected 5087.0
quietly summarize value if role == "CT_ports"
assert r(N) == 1
scalar f20 = r(mean)
display "CT_ports = " %20.6f f20
* f21 = CT_ev_per_port; expected 9.593080401022213
scalar f21 = f19/f20
display "CT_ev_per_port = " %20.6f f21
* f22 = DC_ev; expected 12900.0
quietly summarize value if role == "DC_ev"
assert r(N) == 1
scalar f22 = r(mean)
display "DC_ev = " %20.6f f22
* f23 = DC_ports; expected 1391.0
quietly summarize value if role == "DC_ports"
assert r(N) == 1
scalar f23 = r(mean)
display "DC_ports = " %20.6f f23
* f24 = DC_ev_per_port; expected 9.273903666427032
scalar f24 = f22/f23
display "DC_ev_per_port = " %20.6f f24
* f25 = DE_ev; expected 16000.0
quietly summarize value if role == "DE_ev"
assert r(N) == 1
scalar f25 = r(mean)
display "DE_ev = " %20.6f f25
* f26 = DE_ports; expected 824.0
quietly summarize value if role == "DE_ports"
assert r(N) == 1
scalar f26 = r(mean)
display "DE_ports = " %20.6f f26
* f27 = DE_ev_per_port; expected 19.41747572815534
scalar f27 = f25/f26
display "DE_ev_per_port = " %20.6f f27
* f28 = FL_ev; expected 450400.0
quietly summarize value if role == "FL_ev"
assert r(N) == 1
scalar f28 = r(mean)
display "FL_ev = " %20.6f f28
* f29 = FL_ports; expected 15377.0
quietly summarize value if role == "FL_ports"
assert r(N) == 1
scalar f29 = r(mean)
display "FL_ports = " %20.6f f29
* f30 = FL_ev_per_port; expected 29.29049879690447
scalar f30 = f28/f29
display "FL_ev_per_port = " %20.6f f30
* f31 = GA_ev; expected 161200.0
quietly summarize value if role == "GA_ev"
assert r(N) == 1
scalar f31 = r(mean)
display "GA_ev = " %20.6f f31
* f32 = GA_ports; expected 8434.0
quietly summarize value if role == "GA_ports"
assert r(N) == 1
scalar f32 = r(mean)
display "GA_ports = " %20.6f f32
* f33 = GA_ev_per_port; expected 19.113113587858667
scalar f33 = f31/f32
display "GA_ev_per_port = " %20.6f f33
* f34 = HI_ev; expected 35100.0
quietly summarize value if role == "HI_ev"
assert r(N) == 1
scalar f34 = r(mean)
display "HI_ev = " %20.6f f34
* f35 = HI_ports; expected 1156.0
quietly summarize value if role == "HI_ports"
assert r(N) == 1
scalar f35 = r(mean)
display "HI_ports = " %20.6f f35
* f36 = HI_ev_per_port; expected 30.363321799307958
scalar f36 = f34/f35
display "HI_ev_per_port = " %20.6f f36
* f37 = IA_ev; expected 15100.0
quietly summarize value if role == "IA_ev"
assert r(N) == 1
scalar f37 = r(mean)
display "IA_ev = " %20.6f f37
* f38 = IA_ports; expected 1314.0
quietly summarize value if role == "IA_ports"
assert r(N) == 1
scalar f38 = r(mean)
display "IA_ports = " %20.6f f38
* f39 = IA_ev_per_port; expected 11.491628614916285
scalar f39 = f37/f38
display "IA_ev_per_port = " %20.6f f39
* f40 = ID_ev; expected 14100.0
quietly summarize value if role == "ID_ev"
assert r(N) == 1
scalar f40 = r(mean)
display "ID_ev = " %20.6f f40
* f41 = ID_ports; expected 745.0
quietly summarize value if role == "ID_ports"
assert r(N) == 1
scalar f41 = r(mean)
display "ID_ports = " %20.6f f41
* f42 = ID_ev_per_port; expected 18.926174496644297
scalar f42 = f40/f41
display "ID_ev_per_port = " %20.6f f42
* f43 = IL_ev; expected 164900.0
quietly summarize value if role == "IL_ev"
assert r(N) == 1
scalar f43 = r(mean)
display "IL_ev = " %20.6f f43
* f44 = IL_ports; expected 6022.0
quietly summarize value if role == "IL_ports"
assert r(N) == 1
scalar f44 = r(mean)
display "IL_ports = " %20.6f f44
* f45 = IL_ev_per_port; expected 27.382929259382266
scalar f45 = f43/f44
display "IL_ev_per_port = " %20.6f f45
* f46 = IN_ev; expected 47200.0
quietly summarize value if role == "IN_ev"
assert r(N) == 1
scalar f46 = r(mean)
display "IN_ev = " %20.6f f46
* f47 = IN_ports; expected 2419.0
quietly summarize value if role == "IN_ports"
assert r(N) == 1
scalar f47 = r(mean)
display "IN_ports = " %20.6f f47
* f48 = IN_ev_per_port; expected 19.51219512195122
scalar f48 = f46/f47
display "IN_ev_per_port = " %20.6f f48
* f49 = KS_ev; expected 18700.0
quietly summarize value if role == "KS_ev"
assert r(N) == 1
scalar f49 = r(mean)
display "KS_ev = " %20.6f f49
* f50 = KS_ports; expected 1540.0
quietly summarize value if role == "KS_ports"
assert r(N) == 1
scalar f50 = r(mean)
display "KS_ports = " %20.6f f50
* f51 = KS_ev_per_port; expected 12.142857142857142
scalar f51 = f49/f50
display "KS_ev_per_port = " %20.6f f51
* f52 = KY_ev; expected 20700.0
quietly summarize value if role == "KY_ev"
assert r(N) == 1
scalar f52 = r(mean)
display "KY_ev = " %20.6f f52
* f53 = KY_ports; expected 1264.0
quietly summarize value if role == "KY_ports"
assert r(N) == 1
scalar f53 = r(mean)
display "KY_ports = " %20.6f f53
* f54 = KY_ev_per_port; expected 16.376582278481013
scalar f54 = f52/f53
display "KY_ev_per_port = " %20.6f f54
* f55 = LA_ev; expected 22600.0
quietly summarize value if role == "LA_ev"
assert r(N) == 1
scalar f55 = r(mean)
display "LA_ev = " %20.6f f55
* f56 = LA_ports; expected 1020.0
quietly summarize value if role == "LA_ports"
assert r(N) == 1
scalar f56 = r(mean)
display "LA_ports = " %20.6f f56
* f57 = LA_ev_per_port; expected 22.15686274509804
scalar f57 = f55/f56
display "LA_ev_per_port = " %20.6f f57
* f58 = MA_ev; expected 113900.0
quietly summarize value if role == "MA_ev"
assert r(N) == 1
scalar f58 = r(mean)
display "MA_ev = " %20.6f f58
* f59 = MA_ports; expected 11081.0
quietly summarize value if role == "MA_ports"
assert r(N) == 1
scalar f59 = r(mean)
display "MA_ports = " %20.6f f59
* f60 = MA_ev_per_port; expected 10.278855698944138
scalar f60 = f58/f59
display "MA_ev_per_port = " %20.6f f60
* f61 = MD_ev; expected 120500.0
quietly summarize value if role == "MD_ev"
assert r(N) == 1
scalar f61 = r(mean)
display "MD_ev = " %20.6f f61
* f62 = MD_ports; expected 6187.0
quietly summarize value if role == "MD_ports"
assert r(N) == 1
scalar f62 = r(mean)
display "MD_ports = " %20.6f f62
* f63 = MD_ev_per_port; expected 19.476321318894456
scalar f63 = f61/f62
display "MD_ev_per_port = " %20.6f f63
* f64 = ME_ev; expected 11900.0
quietly summarize value if role == "ME_ev"
assert r(N) == 1
scalar f64 = r(mean)
display "ME_ev = " %20.6f f64
* f65 = ME_ports; expected 1664.0
quietly summarize value if role == "ME_ports"
assert r(N) == 1
scalar f65 = r(mean)
display "ME_ports = " %20.6f f65
* f66 = ME_ev_per_port; expected 7.1514423076923075
scalar f66 = f64/f65
display "ME_ev_per_port = " %20.6f f66
* f67 = MI_ev; expected 112600.0
quietly summarize value if role == "MI_ev"
assert r(N) == 1
scalar f67 = r(mean)
display "MI_ev = " %20.6f f67
* f68 = MI_ports; expected 5870.0
quietly summarize value if role == "MI_ports"
assert r(N) == 1
scalar f68 = r(mean)
display "MI_ports = " %20.6f f68
* f69 = MI_ev_per_port; expected 19.18228279386712
scalar f69 = f67/f68
display "MI_ev_per_port = " %20.6f f69
* f70 = MN_ev; expected 59800.0
quietly summarize value if role == "MN_ev"
assert r(N) == 1
scalar f70 = r(mean)
display "MN_ev = " %20.6f f70
* f71 = MN_ports; expected 3099.0
quietly summarize value if role == "MN_ports"
assert r(N) == 1
scalar f71 = r(mean)
display "MN_ports = " %20.6f f71
* f72 = MN_ev_per_port; expected 19.296547273313973
scalar f72 = f70/f71
display "MN_ev_per_port = " %20.6f f72
* f73 = MO_ev; expected 43700.0
quietly summarize value if role == "MO_ev"
assert r(N) == 1
scalar f73 = r(mean)
display "MO_ev = " %20.6f f73
* f74 = MO_ports; expected 3406.0
quietly summarize value if role == "MO_ports"
assert r(N) == 1
scalar f74 = r(mean)
display "MO_ports = " %20.6f f74
* f75 = MO_ev_per_port; expected 12.830299471520846
scalar f75 = f73/f74
display "MO_ev_per_port = " %20.6f f75
* f76 = MS_ev; expected 7200.0
quietly summarize value if role == "MS_ev"
assert r(N) == 1
scalar f76 = r(mean)
display "MS_ev = " %20.6f f76
* f77 = MS_ports; expected 859.0
quietly summarize value if role == "MS_ports"
assert r(N) == 1
scalar f77 = r(mean)
display "MS_ports = " %20.6f f77
* f78 = MS_ev_per_port; expected 8.381839348079161
scalar f78 = f76/f77
display "MS_ev_per_port = " %20.6f f78
* f79 = MT_ev; expected 6900.0
quietly summarize value if role == "MT_ev"
assert r(N) == 1
scalar f79 = r(mean)
display "MT_ev = " %20.6f f79
* f80 = MT_ports; expected 490.0
quietly summarize value if role == "MT_ports"
assert r(N) == 1
scalar f80 = r(mean)
display "MT_ports = " %20.6f f80
* f81 = MT_ev_per_port; expected 14.081632653061224
scalar f81 = f79/f80
display "MT_ev_per_port = " %20.6f f81
* f82 = NC_ev; expected 121000.0
quietly summarize value if role == "NC_ev"
assert r(N) == 1
scalar f82 = r(mean)
display "NC_ev = " %20.6f f82
* f83 = NC_ports; expected 6438.0
quietly summarize value if role == "NC_ports"
assert r(N) == 1
scalar f83 = r(mean)
display "NC_ports = " %20.6f f83
* f84 = NC_ev_per_port; expected 18.79465672569121
scalar f84 = f82/f83
display "NC_ev_per_port = " %20.6f f84
* f85 = ND_ev; expected 1900.0
quietly summarize value if role == "ND_ev"
assert r(N) == 1
scalar f85 = r(mean)
display "ND_ev = " %20.6f f85
* f86 = ND_ports; expected 284.0
quietly summarize value if role == "ND_ports"
assert r(N) == 1
scalar f86 = r(mean)
display "ND_ports = " %20.6f f86
* f87 = ND_ev_per_port; expected 6.690140845070423
scalar f87 = f85/f86
display "ND_ev_per_port = " %20.6f f87
* f88 = NE_ev; expected 11800.0
quietly summarize value if role == "NE_ev"
assert r(N) == 1
scalar f88 = r(mean)
display "NE_ev = " %20.6f f88
* f89 = NE_ports; expected 732.0
quietly summarize value if role == "NE_ports"
assert r(N) == 1
scalar f89 = r(mean)
display "NE_ports = " %20.6f f89
* f90 = NE_ev_per_port; expected 16.120218579234972
scalar f90 = f88/f89
display "NE_ev_per_port = " %20.6f f90
* f91 = NH_ev; expected 16100.0
quietly summarize value if role == "NH_ev"
assert r(N) == 1
scalar f91 = r(mean)
display "NH_ev = " %20.6f f91
* f92 = NH_ports; expected 887.0
quietly summarize value if role == "NH_ports"
assert r(N) == 1
scalar f92 = r(mean)
display "NH_ports = " %20.6f f92
* f93 = NH_ev_per_port; expected 18.1510710259301
scalar f93 = f91/f92
display "NH_ev_per_port = " %20.6f f93
* f94 = NJ_ev; expected 210000.0
quietly summarize value if role == "NJ_ev"
assert r(N) == 1
scalar f94 = r(mean)
display "NJ_ev = " %20.6f f94
* f95 = NJ_ports; expected 6270.0
quietly summarize value if role == "NJ_ports"
assert r(N) == 1
scalar f95 = r(mean)
display "NJ_ports = " %20.6f f95
* f96 = NJ_ev_per_port; expected 33.49282296650718
scalar f96 = f94/f95
display "NJ_ev_per_port = " %20.6f f96
* f97 = NM_ev; expected 16600.0
quietly summarize value if role == "NM_ev"
assert r(N) == 1
scalar f97 = r(mean)
display "NM_ev = " %20.6f f97
* f98 = NM_ports; expected 1304.0
quietly summarize value if role == "NM_ports"
assert r(N) == 1
scalar f98 = r(mean)
display "NM_ports = " %20.6f f98
* f99 = NM_ev_per_port; expected 12.730061349693251
scalar f99 = f97/f98
display "NM_ev_per_port = " %20.6f f99
* f100 = NV_ev; expected 85600.0
quietly summarize value if role == "NV_ev"
assert r(N) == 1
scalar f100 = r(mean)
display "NV_ev = " %20.6f f100
* f101 = NV_ports; expected 3003.0
quietly summarize value if role == "NV_ports"
assert r(N) == 1
scalar f101 = r(mean)
display "NV_ports = " %20.6f f101
* f102 = NV_ev_per_port; expected 28.504828504828506
scalar f102 = f100/f101
display "NV_ev_per_port = " %20.6f f102
* f103 = NY_ev; expected 209300.0
quietly summarize value if role == "NY_ev"
assert r(N) == 1
scalar f103 = r(mean)
display "NY_ev = " %20.6f f103
* f104 = NY_ports; expected 20363.0
quietly summarize value if role == "NY_ports"
assert r(N) == 1
scalar f104 = r(mean)
display "NY_ports = " %20.6f f104
* f105 = NY_ev_per_port; expected 10.278446201443796
scalar f105 = f103/f104
display "NY_ev_per_port = " %20.6f f105
* f106 = OH_ev; expected 94200.0
quietly summarize value if role == "OH_ev"
assert r(N) == 1
scalar f106 = r(mean)
display "OH_ev = " %20.6f f106
* f107 = OH_ports; expected 5657.0
quietly summarize value if role == "OH_ports"
assert r(N) == 1
scalar f107 = r(mean)
display "OH_ports = " %20.6f f107
* f108 = OH_ev_per_port; expected 16.651935654940782
scalar f108 = f106/f107
display "OH_ev_per_port = " %20.6f f108
* f109 = OK_ev; expected 26800.0
quietly summarize value if role == "OK_ev"
assert r(N) == 1
scalar f109 = r(mean)
display "OK_ev = " %20.6f f109
* f110 = OK_ports; expected 1980.0
quietly summarize value if role == "OK_ports"
assert r(N) == 1
scalar f110 = r(mean)
display "OK_ports = " %20.6f f110
* f111 = OK_ev_per_port; expected 13.535353535353535
scalar f111 = f109/f110
display "OK_ev_per_port = " %20.6f f111
* f112 = OR_ev; expected 98000.0
quietly summarize value if role == "OR_ev"
assert r(N) == 1
scalar f112 = r(mean)
display "OR_ev = " %20.6f f112
* f113 = OR_ports; expected 4489.0
quietly summarize value if role == "OR_ports"
assert r(N) == 1
scalar f113 = r(mean)
display "OR_ports = " %20.6f f113
* f114 = OR_ev_per_port; expected 21.83114279349521
scalar f114 = f112/f113
display "OR_ev_per_port = " %20.6f f114
* f115 = PA_ev; expected 113400.0
quietly summarize value if role == "PA_ev"
assert r(N) == 1
scalar f115 = r(mean)
display "PA_ev = " %20.6f f115
* f116 = PA_ports; expected 6145.0
quietly summarize value if role == "PA_ports"
assert r(N) == 1
scalar f116 = r(mean)
display "PA_ports = " %20.6f f116
* f117 = PA_ev_per_port; expected 18.454027664768105
scalar f117 = f115/f116
display "PA_ev_per_port = " %20.6f f117
* f118 = RI_ev; expected 9800.0
quietly summarize value if role == "RI_ev"
assert r(N) == 1
scalar f118 = r(mean)
display "RI_ev = " %20.6f f118
* f119 = RI_ports; expected 1042.0
quietly summarize value if role == "RI_ports"
assert r(N) == 1
scalar f119 = r(mean)
display "RI_ports = " %20.6f f119
* f120 = RI_ev_per_port; expected 9.404990403071018
scalar f120 = f118/f119
display "RI_ev_per_port = " %20.6f f120
* f121 = SC_ev; expected 35700.0
quietly summarize value if role == "SC_ev"
assert r(N) == 1
scalar f121 = r(mean)
display "SC_ev = " %20.6f f121
* f122 = SC_ports; expected 2322.0
quietly summarize value if role == "SC_ports"
assert r(N) == 1
scalar f122 = r(mean)
display "SC_ports = " %20.6f f122
* f123 = SC_ev_per_port; expected 15.37467700258398
scalar f123 = f121/f122
display "SC_ev_per_port = " %20.6f f123
* f124 = SD_ev; expected 3000.0
quietly summarize value if role == "SD_ev"
assert r(N) == 1
scalar f124 = r(mean)
display "SD_ev = " %20.6f f124
* f125 = SD_ports; expected 323.0
quietly summarize value if role == "SD_ports"
assert r(N) == 1
scalar f125 = r(mean)
display "SD_ports = " %20.6f f125
* f126 = SD_ev_per_port; expected 9.287925696594428
scalar f126 = f124/f125
display "SD_ev_per_port = " %20.6f f126
* f127 = TN_ev; expected 55400.0
quietly summarize value if role == "TN_ev"
assert r(N) == 1
scalar f127 = r(mean)
display "TN_ev = " %20.6f f127
* f128 = TN_ports; expected 3471.0
quietly summarize value if role == "TN_ports"
assert r(N) == 1
scalar f128 = r(mean)
display "TN_ports = " %20.6f f128
* f129 = TN_ev_per_port; expected 15.960818208009218
scalar f129 = f127/f128
display "TN_ev_per_port = " %20.6f f129
* f130 = TX_ev; expected 387400.0
quietly summarize value if role == "TX_ev"
assert r(N) == 1
scalar f130 = r(mean)
display "TX_ev = " %20.6f f130
* f131 = TX_ports; expected 13539.0
quietly summarize value if role == "TX_ports"
assert r(N) == 1
scalar f131 = r(mean)
display "TX_ports = " %20.6f f131
* f132 = TX_ev_per_port; expected 28.61363468498412
scalar f132 = f130/f131
display "TX_ev_per_port = " %20.6f f132
* f133 = UT_ev; expected 68400.0
quietly summarize value if role == "UT_ev"
assert r(N) == 1
scalar f133 = r(mean)
display "UT_ev = " %20.6f f133
* f134 = UT_ports; expected 3133.0
quietly summarize value if role == "UT_ports"
assert r(N) == 1
scalar f134 = r(mean)
display "UT_ports = " %20.6f f134
* f135 = UT_ev_per_port; expected 21.83210979891478
scalar f135 = f133/f134
display "UT_ev_per_port = " %20.6f f135
* f136 = VA_ev; expected 134900.0
quietly summarize value if role == "VA_ev"
assert r(N) == 1
scalar f136 = r(mean)
display "VA_ev = " %20.6f f136
* f137 = VA_ports; expected 6540.0
quietly summarize value if role == "VA_ports"
assert r(N) == 1
scalar f137 = r(mean)
display "VA_ports = " %20.6f f137
* f138 = VA_ev_per_port; expected 20.62691131498471
scalar f138 = f136/f137
display "VA_ev_per_port = " %20.6f f138
* f139 = VT_ev; expected 11900.0
quietly summarize value if role == "VT_ev"
assert r(N) == 1
scalar f139 = r(mean)
display "VT_ev = " %20.6f f139
* f140 = VT_ports; expected 1462.0
quietly summarize value if role == "VT_ports"
assert r(N) == 1
scalar f140 = r(mean)
display "VT_ports = " %20.6f f140
* f141 = VT_ev_per_port; expected 8.13953488372093
scalar f141 = f139/f140
display "VT_ev_per_port = " %20.6f f141
* f142 = WA_ev; expected 236400.0
quietly summarize value if role == "WA_ev"
assert r(N) == 1
scalar f142 = r(mean)
display "WA_ev = " %20.6f f142
* f143 = WA_ports; expected 8828.0
quietly summarize value if role == "WA_ports"
assert r(N) == 1
scalar f143 = r(mean)
display "WA_ports = " %20.6f f143
* f144 = WA_ev_per_port; expected 26.778432260987767
scalar f144 = f142/f143
display "WA_ev_per_port = " %20.6f f144
* f145 = WI_ev; expected 41900.0
quietly summarize value if role == "WI_ev"
assert r(N) == 1
scalar f145 = r(mean)
display "WI_ev = " %20.6f f145
* f146 = WI_ports; expected 2294.0
quietly summarize value if role == "WI_ports"
assert r(N) == 1
scalar f146 = r(mean)
display "WI_ports = " %20.6f f146
* f147 = WI_ev_per_port; expected 18.265039232781167
scalar f147 = f145/f146
display "WI_ev_per_port = " %20.6f f147
* f148 = WV_ev; expected 5000.0
quietly summarize value if role == "WV_ev"
assert r(N) == 1
scalar f148 = r(mean)
display "WV_ev = " %20.6f f148
* f149 = WV_ports; expected 633.0
quietly summarize value if role == "WV_ports"
assert r(N) == 1
scalar f149 = r(mean)
display "WV_ports = " %20.6f f149
* f150 = WV_ev_per_port; expected 7.898894154818326
scalar f150 = f148/f149
display "WV_ev_per_port = " %20.6f f150
* f151 = WY_ev; expected 1900.0
quietly summarize value if role == "WY_ev"
assert r(N) == 1
scalar f151 = r(mean)
display "WY_ev = " %20.6f f151
* f152 = WY_ports; expected 358.0
quietly summarize value if role == "WY_ports"
assert r(N) == 1
scalar f152 = r(mean)
display "WY_ports = " %20.6f f152
* f153 = WY_ev_per_port; expected 5.307262569832402
scalar f153 = f151/f152
display "WY_ev_per_port = " %20.6f f153
* f154 = us_ev; expected 5689100.0
quietly summarize value if role == "us_ev"
scalar f154 = r(sum)
display "us_ev = " %20.6f f154
* f155 = us_ports; expected 271488.0
quietly summarize value if role == "us_ports"
scalar f155 = r(sum)
display "us_ports = " %20.6f f155
* f156 = us_ev_per_port; expected 20.955254007543612
scalar f156 = f154/f155
display "us_ev_per_port = " %20.6f f156
