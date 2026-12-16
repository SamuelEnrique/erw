* Reprint the figures of question q243 of chain 920 from q243.csv (Stata; not run here).
* In which states do most homes heat with electricity, and in which with gas?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q243.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_gas; expected 73719064.0
quietly summarize value if role == "US_gas"
assert r(N) == 1
scalar f1 = r(mean)
display "US_gas = " %20.6f f1
* f2 = US_el; expected 143144073.08333334
quietly summarize value if role == "US_el"
scalar f2 = r(mean)
display "US_el = " %20.6f f2
* f3 = US_gas_pct; expected 51.49990664097102
scalar f3 = f1/f2*100
display "US_gas_pct = " %20.6f f3
* f4 = AK_gas; expected 143614.0
quietly summarize value if role == "AK_gas"
assert r(N) == 1
scalar f4 = r(mean)
display "AK_gas = " %20.6f f4
* f5 = AK_el; expected 298394.5833333333
quietly summarize value if role == "AK_el"
scalar f5 = r(mean)
display "AK_el = " %20.6f f5
* f6 = AK_gas_pct; expected 48.12888973911781
scalar f6 = f4/f5*100
display "AK_gas_pct = " %20.6f f6
* f7 = AL_gas; expected 799428.0
quietly summarize value if role == "AL_gas"
assert r(N) == 1
scalar f7 = r(mean)
display "AL_gas = " %20.6f f7
* f8 = AL_el; expected 2398170.9166666665
quietly summarize value if role == "AL_el"
scalar f8 = r(mean)
display "AL_el = " %20.6f f8
* f9 = AL_gas_pct; expected 33.33490513308215
scalar f9 = f7/f8*100
display "AL_gas_pct = " %20.6f f9
* f10 = AR_gas; expected 568727.0
quietly summarize value if role == "AR_gas"
assert r(N) == 1
scalar f10 = r(mean)
display "AR_gas = " %20.6f f10
* f11 = AR_el; expected 1476943.5833333333
quietly summarize value if role == "AR_el"
scalar f11 = r(mean)
display "AR_el = " %20.6f f11
* f12 = AR_gas_pct; expected 38.507022639038965
scalar f12 = f10/f11*100
display "AR_gas_pct = " %20.6f f12
* f13 = AZ_gas; expected 1395584.0
quietly summarize value if role == "AZ_gas"
assert r(N) == 1
scalar f13 = r(mean)
display "AZ_gas = " %20.6f f13
* f14 = AZ_el; expected 3134731.6666666665
quietly summarize value if role == "AZ_el"
scalar f14 = r(mean)
display "AZ_el = " %20.6f f14
* f15 = AZ_gas_pct; expected 44.52004663876068
scalar f15 = f13/f14*100
display "AZ_gas_pct = " %20.6f f15
* f16 = CA_gas; expected 11428636.0
quietly summarize value if role == "CA_gas"
assert r(N) == 1
scalar f16 = r(mean)
display "CA_gas = " %20.6f f16
* f17 = CA_el; expected 14217179.083333334
quietly summarize value if role == "CA_el"
scalar f17 = r(mean)
display "CA_el = " %20.6f f17
* f18 = CA_gas_pct; expected 80.38610144116201
scalar f18 = f16/f17*100
display "CA_gas_pct = " %20.6f f18
* f19 = CO_gas; expected 1937980.0
quietly summarize value if role == "CO_gas"
assert r(N) == 1
scalar f19 = r(mean)
display "CO_gas = " %20.6f f19
* f20 = CO_el; expected 2557727.3333333335
quietly summarize value if role == "CO_el"
scalar f20 = r(mean)
display "CO_el = " %20.6f f20
* f21 = CO_gas_pct; expected 75.76960900966509
scalar f21 = f19/f20*100
display "CO_gas_pct = " %20.6f f21
* f22 = CT_gas; expected 597512.0
quietly summarize value if role == "CT_gas"
assert r(N) == 1
scalar f22 = r(mean)
display "CT_gas = " %20.6f f22
* f23 = CT_el; expected 1552745.4166666667
quietly summarize value if role == "CT_el"
scalar f23 = r(mean)
display "CT_el = " %20.6f f23
* f24 = CT_gas_pct; expected 38.48100233215951
scalar f24 = f22/f23*100
display "CT_gas_pct = " %20.6f f24
* f25 = DC_gas; expected 153561.0
quietly summarize value if role == "DC_gas"
assert r(N) == 1
scalar f25 = r(mean)
display "DC_gas = " %20.6f f25
* f26 = DC_el; expected 318780.25
quietly summarize value if role == "DC_el"
scalar f26 = r(mean)
display "DC_el = " %20.6f f26
* f27 = DC_gas_pct; expected 48.171428436987554
scalar f27 = f25/f26*100
display "DC_gas_pct = " %20.6f f27
* f28 = DE_gas; expected 203443.0
quietly summarize value if role == "DE_gas"
assert r(N) == 1
scalar f28 = r(mean)
display "DE_gas = " %20.6f f28
* f29 = DE_el; expected 473507.0833333333
quietly summarize value if role == "DE_el"
scalar f29 = r(mean)
display "DE_el = " %20.6f f29
* f30 = DE_gas_pct; expected 42.96514395683979
scalar f30 = f28/f29*100
display "DE_gas_pct = " %20.6f f30
* f31 = FL_gas; expected 945906.0
quietly summarize value if role == "FL_gas"
assert r(N) == 1
scalar f31 = r(mean)
display "FL_gas = " %20.6f f31
* f32 = FL_el; expected 10443370.166666666
quietly summarize value if role == "FL_el"
scalar f32 = r(mean)
display "FL_el = " %20.6f f32
* f33 = FL_gas_pct; expected 9.05747842798065
scalar f33 = f31/f32*100
display "FL_gas_pct = " %20.6f f33
* f34 = GA_gas; expected 1915244.0
quietly summarize value if role == "GA_gas"
assert r(N) == 1
scalar f34 = r(mean)
display "GA_gas = " %20.6f f34
* f35 = GA_el; expected 4815500.25
quietly summarize value if role == "GA_el"
scalar f35 = r(mean)
display "GA_el = " %20.6f f35
* f36 = GA_gas_pct; expected 39.77248262005593
scalar f36 = f34/f35*100
display "GA_gas_pct = " %20.6f f36
* f37 = HI_gas; expected 28624.0
quietly summarize value if role == "HI_gas"
assert r(N) == 1
scalar f37 = r(mean)
display "HI_gas = " %20.6f f37
* f38 = HI_el; expected 446510.8333333333
quietly summarize value if role == "HI_el"
scalar f38 = r(mean)
display "HI_el = " %20.6f f38
* f39 = HI_gas_pct; expected 6.410594741075712
scalar f39 = f37/f38*100
display "HI_gas_pct = " %20.6f f39
* f40 = IA_gas; expected 969793.0
quietly summarize value if role == "IA_gas"
assert r(N) == 1
scalar f40 = r(mean)
display "IA_gas = " %20.6f f40
* f41 = IA_el; expected 1448810.75
quietly summarize value if role == "IA_el"
scalar f41 = r(mean)
display "IA_el = " %20.6f f41
* f42 = IA_gas_pct; expected 66.93717588718886
scalar f42 = f40/f41*100
display "IA_gas_pct = " %20.6f f42
* f43 = ID_gas; expected 475518.0
quietly summarize value if role == "ID_gas"
assert r(N) == 1
scalar f43 = r(mean)
display "ID_gas = " %20.6f f43
* f44 = ID_el; expected 868141.0
quietly summarize value if role == "ID_el"
scalar f44 = r(mean)
display "ID_el = " %20.6f f44
* f45 = ID_gas_pct; expected 54.77428205786848
scalar f45 = f43/f44*100
display "ID_gas_pct = " %20.6f f45
* f46 = IL_gas; expected 4002563.0
quietly summarize value if role == "IL_gas"
assert r(N) == 1
scalar f46 = r(mean)
display "IL_gas = " %20.6f f46
* f47 = IL_el; expected 5392473.416666667
quietly summarize value if role == "IL_el"
scalar f47 = r(mean)
display "IL_el = " %20.6f f47
* f48 = IL_gas_pct; expected 74.22499270240567
scalar f48 = f46/f47*100
display "IL_gas_pct = " %20.6f f48
* f49 = IN_gas; expected 1866080.0
quietly summarize value if role == "IN_gas"
assert r(N) == 1
scalar f49 = r(mean)
display "IN_gas = " %20.6f f49
* f50 = IN_el; expected 3056214.75
quietly summarize value if role == "IN_el"
scalar f50 = r(mean)
display "IN_el = " %20.6f f50
* f51 = IN_gas_pct; expected 61.058536544266076
scalar f51 = f49/f50*100
display "IN_gas_pct = " %20.6f f51
* f52 = KS_gas; expected 892739.0
quietly summarize value if role == "KS_gas"
assert r(N) == 1
scalar f52 = r(mean)
display "KS_gas = " %20.6f f52
* f53 = KS_el; expected 1317084.8333333333
quietly summarize value if role == "KS_el"
scalar f53 = r(mean)
display "KS_el = " %20.6f f53
* f54 = KS_gas_pct; expected 67.78143498476243
scalar f54 = f52/f53*100
display "KS_gas_pct = " %20.6f f54
* f55 = KY_gas; expected 795860.0
quietly summarize value if role == "KY_gas"
assert r(N) == 1
scalar f55 = r(mean)
display "KY_gas = " %20.6f f55
* f56 = KY_el; expected 2077213.4166666667
quietly summarize value if role == "KY_el"
scalar f56 = r(mean)
display "KY_el = " %20.6f f56
* f57 = KY_gas_pct; expected 38.313829172022565
scalar f57 = f55/f56*100
display "KY_gas_pct = " %20.6f f57
* f58 = LA_gas; expected 927737.0
quietly summarize value if role == "LA_gas"
assert r(N) == 1
scalar f58 = r(mean)
display "LA_gas = " %20.6f f58
* f59 = LA_el; expected 2147741.9166666665
quietly summarize value if role == "LA_el"
scalar f59 = r(mean)
display "LA_el = " %20.6f f59
* f60 = LA_gas_pct; expected 43.19592558121994
scalar f60 = f58/f59*100
display "LA_gas_pct = " %20.6f f60
* f61 = MA_gas; expected 1604279.0
quietly summarize value if role == "MA_gas"
assert r(N) == 1
scalar f61 = r(mean)
display "MA_gas = " %20.6f f61
* f62 = MA_el; expected 2924530.3333333335
quietly summarize value if role == "MA_el"
scalar f62 = r(mean)
display "MA_el = " %20.6f f62
* f63 = MA_gas_pct; expected 54.85595350866025
scalar f63 = f61/f62*100
display "MA_gas_pct = " %20.6f f63
* f64 = MD_gas; expected 1210355.0
quietly summarize value if role == "MD_gas"
assert r(N) == 1
scalar f64 = r(mean)
display "MD_gas = " %20.6f f64
* f65 = MD_el; expected 2451753.75
quietly summarize value if role == "MD_el"
scalar f65 = r(mean)
display "MD_el = " %20.6f f65
* f66 = MD_gas_pct; expected 49.36690725975233
scalar f66 = f64/f65*100
display "MD_gas_pct = " %20.6f f66
* f67 = ME_gas; expected 42989.0
quietly summarize value if role == "ME_gas"
assert r(N) == 1
scalar f67 = r(mean)
display "ME_gas = " %20.6f f67
* f68 = ME_el; expected 742548.5
quietly summarize value if role == "ME_el"
scalar f68 = r(mean)
display "ME_el = " %20.6f f68
* f69 = ME_gas_pct; expected 5.789386147840848
scalar f69 = f67/f68*100
display "ME_gas_pct = " %20.6f f69
* f70 = MI_gas; expected 3441467.0
quietly summarize value if role == "MI_gas"
assert r(N) == 1
scalar f70 = r(mean)
display "MI_gas = " %20.6f f70
* f71 = MI_el; expected 4516364.25
quietly summarize value if role == "MI_el"
scalar f71 = r(mean)
display "MI_el = " %20.6f f71
* f72 = MI_gas_pct; expected 76.19994335045052
scalar f72 = f70/f71*100
display "MI_gas_pct = " %20.6f f72
* f73 = MN_gas; expected 1663597.0
quietly summarize value if role == "MN_gas"
assert r(N) == 1
scalar f73 = r(mean)
display "MN_gas = " %20.6f f73
* f74 = MN_el; expected 2581181.6666666665
quietly summarize value if role == "MN_el"
scalar f74 = r(mean)
display "MN_el = " %20.6f f74
* f75 = MN_gas_pct; expected 64.4509846588352
scalar f75 = f73/f74*100
display "MN_gas_pct = " %20.6f f75
* f76 = MO_gas; expected 1461770.0
quietly summarize value if role == "MO_gas"
assert r(N) == 1
scalar f76 = r(mean)
display "MO_gas = " %20.6f f76
* f77 = MO_el; expected 2933903.6666666665
quietly summarize value if role == "MO_el"
scalar f77 = r(mean)
display "MO_el = " %20.6f f77
* f78 = MO_gas_pct; expected 49.82338093127575
scalar f78 = f76/f77*100
display "MO_gas_pct = " %20.6f f78
* f79 = MS_gas; expected 425053.0
quietly summarize value if role == "MS_gas"
assert r(N) == 1
scalar f79 = r(mean)
display "MS_gas = " %20.6f f79
* f80 = MS_el; expected 1340457.75
quietly summarize value if role == "MS_el"
scalar f80 = r(mean)
display "MS_el = " %20.6f f80
* f81 = MS_gas_pct; expected 31.70954101313525
scalar f81 = f79/f80*100
display "MS_gas_pct = " %20.6f f81
* f82 = MT_gas; expected 295415.0
quietly summarize value if role == "MT_gas"
assert r(N) == 1
scalar f82 = r(mean)
display "MT_gas = " %20.6f f82
* f83 = MT_el; expected 557429.4166666666
quietly summarize value if role == "MT_el"
scalar f83 = r(mean)
display "MT_el = " %20.6f f83
* f84 = MT_gas_pct; expected 52.995947319488735
scalar f84 = f82/f83*100
display "MT_gas_pct = " %20.6f f84
* f85 = NC_gas; expected 1444353.0
quietly summarize value if role == "NC_gas"
assert r(N) == 1
scalar f85 = r(mean)
display "NC_gas = " %20.6f f85
* f86 = NC_el; expected 5067754.666666667
quietly summarize value if role == "NC_el"
scalar f86 = r(mean)
display "NC_el = " %20.6f f86
* f87 = NC_gas_pct; expected 28.5008469233975
scalar f87 = f85/f86*100
display "NC_gas_pct = " %20.6f f87
* f88 = ND_gas; expected 158611.0
quietly summarize value if role == "ND_gas"
assert r(N) == 1
scalar f88 = r(mean)
display "ND_gas = " %20.6f f88
* f89 = ND_el; expected 397836.3333333333
quietly summarize value if role == "ND_el"
scalar f89 = r(mean)
display "ND_el = " %20.6f f89
* f90 = ND_gas_pct; expected 39.868404846549126
scalar f90 = f88/f89*100
display "ND_gas_pct = " %20.6f f90
* f91 = NE_gas; expected 560551.0
quietly summarize value if role == "NE_gas"
assert r(N) == 1
scalar f91 = r(mean)
display "NE_gas = " %20.6f f91
* f92 = NE_el; expected 905413.6666666666
quietly summarize value if role == "NE_el"
scalar f92 = r(mean)
display "NE_el = " %20.6f f92
* f93 = NE_gas_pct; expected 61.91103808535399
scalar f93 = f91/f92*100
display "NE_gas_pct = " %20.6f f93
* f94 = NH_gas; expected 116692.0
quietly summarize value if role == "NH_gas"
assert r(N) == 1
scalar f94 = r(mean)
display "NH_gas = " %20.6f f94
* f95 = NH_el; expected 652607.6666666666
quietly summarize value if role == "NH_el"
scalar f95 = r(mean)
display "NH_el = " %20.6f f95
* f96 = NH_gas_pct; expected 17.880880958084568
scalar f96 = f94/f95*100
display "NH_gas_pct = " %20.6f f96
* f97 = NJ_gas; expected 2839369.0
quietly summarize value if role == "NJ_gas"
assert r(N) == 1
scalar f97 = r(mean)
display "NJ_gas = " %20.6f f97
* f98 = NJ_el; expected 3735635.6666666665
quietly summarize value if role == "NJ_el"
scalar f98 = r(mean)
display "NJ_el = " %20.6f f98
* f99 = NJ_gas_pct; expected 76.00765313748032
scalar f99 = f97/f98*100
display "NJ_gas_pct = " %20.6f f99
* f100 = NM_gas; expected 619406.0
quietly summarize value if role == "NM_gas"
assert r(N) == 1
scalar f100 = r(mean)
display "NM_gas = " %20.6f f100
* f101 = NM_el; expected 936097.0833333334
quietly summarize value if role == "NM_el"
scalar f101 = r(mean)
display "NM_el = " %20.6f f101
* f102 = NM_gas_pct; expected 66.16899155313752
scalar f102 = f100/f101*100
display "NM_gas_pct = " %20.6f f102
* f103 = NV_gas; expected 966710.0
quietly summarize value if role == "NV_gas"
assert r(N) == 1
scalar f103 = r(mean)
display "NV_gas = " %20.6f f103
* f104 = NV_el; expected 1311755.3333333333
quietly summarize value if role == "NV_el"
scalar f104 = r(mean)
display "NV_el = " %20.6f f104
* f105 = NV_gas_pct; expected 73.69590772262917
scalar f105 = f103/f104*100
display "NV_gas_pct = " %20.6f f105
* f106 = NY_gas; expected 4617162.0
quietly summarize value if role == "NY_gas"
assert r(N) == 1
scalar f106 = r(mean)
display "NY_gas = " %20.6f f106
* f107 = NY_el; expected 7420207.916666667
quietly summarize value if role == "NY_el"
scalar f107 = r(mean)
display "NY_el = " %20.6f f107
* f108 = NY_gas_pct; expected 62.22415937468958
scalar f108 = f106/f107*100
display "NY_gas_pct = " %20.6f f108
* f109 = OH_gas; expected 3501459.0
quietly summarize value if role == "OH_gas"
assert r(N) == 1
scalar f109 = r(mean)
display "OH_gas = " %20.6f f109
* f110 = OH_el; expected 5142103.583333333
quietly summarize value if role == "OH_el"
scalar f110 = r(mean)
display "OH_el = " %20.6f f110
* f111 = OH_gas_pct; expected 68.09390249058738
scalar f111 = f109/f110*100
display "OH_gas_pct = " %20.6f f111
* f112 = OK_gas; expected 989595.0
quietly summarize value if role == "OK_gas"
assert r(N) == 1
scalar f112 = r(mean)
display "OK_gas = " %20.6f f112
* f113 = OK_el; expected 1878819.1666666667
quietly summarize value if role == "OK_el"
scalar f113 = r(mean)
display "OK_el = " %20.6f f113
* f114 = OK_gas_pct; expected 52.67111479151577
scalar f114 = f112/f113*100
display "OK_gas_pct = " %20.6f f114
* f115 = OR_gas; expected 809918.0
quietly summarize value if role == "OR_gas"
assert r(N) == 1
scalar f115 = r(mean)
display "OR_gas = " %20.6f f115
* f116 = OR_el; expected 1868009.0
quietly summarize value if role == "OR_el"
scalar f116 = r(mean)
display "OR_el = " %20.6f f116
* f117 = OR_gas_pct; expected 43.35728575183524
scalar f117 = f115/f116*100
display "OR_gas_pct = " %20.6f f117
* f118 = PA_gas; expected 2895337.0
quietly summarize value if role == "PA_gas"
assert r(N) == 1
scalar f118 = r(mean)
display "PA_gas = " %20.6f f118
* f119 = PA_el; expected 5534578.25
quietly summarize value if role == "PA_el"
scalar f119 = r(mean)
display "PA_el = " %20.6f f119
* f120 = PA_gas_pct; expected 52.3135976982528
scalar f120 = f118/f119*100
display "PA_gas_pct = " %20.6f f120
* f121 = RI_gas; expected 253412.0
quietly summarize value if role == "RI_gas"
assert r(N) == 1
scalar f121 = r(mean)
display "RI_gas = " %20.6f f121
* f122 = RI_el; expected 457382.5
quietly summarize value if role == "RI_el"
scalar f122 = r(mean)
display "RI_el = " %20.6f f122
* f123 = RI_gas_pct; expected 55.40483074888086
scalar f123 = f121/f122*100
display "RI_gas_pct = " %20.6f f123
* f124 = SC_gas; expected 837026.0
quietly summarize value if role == "SC_gas"
assert r(N) == 1
scalar f124 = r(mean)
display "SC_gas = " %20.6f f124
* f125 = SC_el; expected 2581881.0833333335
quietly summarize value if role == "SC_el"
scalar f125 = r(mean)
display "SC_el = " %20.6f f125
* f126 = SC_gas_pct; expected 32.419231288505316
scalar f126 = f124/f125*100
display "SC_gas_pct = " %20.6f f126
* f127 = SD_gas; expected 212508.0
quietly summarize value if role == "SD_gas"
assert r(N) == 1
scalar f127 = r(mean)
display "SD_gas = " %20.6f f127
* f128 = SD_el; expected 433542.6666666667
quietly summarize value if role == "SD_el"
scalar f128 = r(mean)
display "SD_el = " %20.6f f128
* f129 = SD_gas_pct; expected 49.01662889004388
scalar f129 = f127/f128*100
display "SD_gas_pct = " %20.6f f129
* f130 = TN_gas; expected 1252232.0
quietly summarize value if role == "TN_gas"
assert r(N) == 1
scalar f130 = r(mean)
display "TN_gas = " %20.6f f130
* f131 = TN_el; expected 3166100.0833333335
quietly summarize value if role == "TN_el"
scalar f131 = r(mean)
display "TN_el = " %20.6f f131
* f132 = TN_gas_pct; expected 39.55124497143581
scalar f132 = f130/f131*100
display "TN_gas_pct = " %20.6f f132
* f133 = TX_gas; expected 5308705.0
quietly summarize value if role == "TX_gas"
assert r(N) == 1
scalar f133 = r(mean)
display "TX_gas = " %20.6f f133
* f134 = TX_el; expected 12547859.75
quietly summarize value if role == "TX_el"
scalar f134 = r(mean)
display "TX_el = " %20.6f f134
* f135 = TX_gas_pct; expected 42.30765330318583
scalar f135 = f133/f134*100
display "TX_gas_pct = " %20.6f f135
* f136 = UT_gas; expected 1102955.0
quietly summarize value if role == "UT_gas"
assert r(N) == 1
scalar f136 = r(mean)
display "UT_gas = " %20.6f f136
* f137 = UT_el; expected 1272857.1666666667
quietly summarize value if role == "UT_el"
scalar f137 = r(mean)
display "UT_el = " %20.6f f137
* f138 = UT_gas_pct; expected 86.65190634770096
scalar f138 = f136/f137*100
display "UT_gas_pct = " %20.6f f138
* f139 = VA_gas; expected 1303910.0
quietly summarize value if role == "VA_gas"
assert r(N) == 1
scalar f139 = r(mean)
display "VA_gas = " %20.6f f139
* f140 = VA_el; expected 3654479.8333333335
quietly summarize value if role == "VA_el"
scalar f140 = r(mean)
display "VA_el = " %20.6f f140
* f141 = VA_gas_pct; expected 35.679770021077786
scalar f141 = f139/f140*100
display "VA_gas_pct = " %20.6f f141
* f142 = VT_gas; expected 49358.0
quietly summarize value if role == "VT_gas"
assert r(N) == 1
scalar f142 = r(mean)
display "VT_gas = " %20.6f f142
* f143 = VT_el; expected 323960.25
quietly summarize value if role == "VT_el"
scalar f143 = r(mean)
display "VT_el = " %20.6f f143
* f144 = VT_gas_pct; expected 15.235819826660832
scalar f144 = f142/f143*100
display "VT_gas_pct = " %20.6f f144
* f145 = WA_gas; expected 1287447.0
quietly summarize value if role == "WA_gas"
assert r(N) == 1
scalar f145 = r(mean)
display "WA_gas = " %20.6f f145
* f146 = WA_el; expected 3368974.6666666665
quietly summarize value if role == "WA_el"
scalar f146 = r(mean)
display "WA_el = " %20.6f f146
* f147 = WA_gas_pct; expected 38.21480205055465
scalar f147 = f145/f146*100
display "WA_gas_pct = " %20.6f f147
* f148 = WI_gas; expected 1887729.0
quietly summarize value if role == "WI_gas"
assert r(N) == 1
scalar f148 = r(mean)
display "WI_gas = " %20.6f f148
* f149 = WI_el; expected 2843873.6666666665
quietly summarize value if role == "WI_el"
scalar f149 = r(mean)
display "WI_el = " %20.6f f149
* f150 = WI_gas_pct; expected 66.37879249441578
scalar f150 = f148/f149*100
display "WI_gas_pct = " %20.6f f150
* f151 = WV_gas; expected 336511.0
quietly summarize value if role == "WV_gas"
assert r(N) == 1
scalar f151 = r(mean)
display "WV_gas = " %20.6f f151
* f152 = WV_el; expected 866456.0
quietly summarize value if role == "WV_el"
scalar f152 = r(mean)
display "WV_el = " %20.6f f152
* f153 = WV_gas_pct; expected 38.837632839982646
scalar f153 = f151/f152*100
display "WV_gas_pct = " %20.6f f153
* f154 = WY_gas; expected 174634.0
quietly summarize value if role == "WY_gas"
assert r(N) == 1
scalar f154 = r(mean)
display "WY_gas = " %20.6f f154
* f155 = WY_el; expected 286476.5
quietly summarize value if role == "WY_el"
scalar f155 = r(mean)
display "WY_el = " %20.6f f155
* f156 = WY_gas_pct; expected 60.95927589173981
scalar f156 = f154/f155*100
display "WY_gas_pct = " %20.6f f156
