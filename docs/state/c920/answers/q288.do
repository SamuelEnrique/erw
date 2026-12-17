* Reprint the figures of question q288 of chain 920 from q288.csv (Stata; not run here).
* How many American homes buy their electricity from a company other than their utility, and do they pay more or less?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q288.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rpm_homes; expected 8229058.0
quietly summarize value if role == "cus_rpm"
scalar f1 = r(sum)
display "rpm_homes = " %20.6f f1
* f2 = cca_homes; expected 5695555.0
quietly summarize value if role == "cus_cca"
scalar f2 = r(sum)
display "cca_homes = " %20.6f f2
* f3 = oth_homes; expected 2403.0
quietly summarize value if role == "cus_oth"
scalar f3 = r(sum)
display "oth_homes = " %20.6f f3
* f4 = rep_homes; expected 7054497.0
quietly summarize value if role == "cus_rep"
scalar f4 = r(sum)
display "rep_homes = " %20.6f f4
* f5 = es_CA; expected 22206.0
quietly summarize value if role == "es_CA"
scalar f5 = r(sum)
display "es_CA = " %20.6f f5
* f6 = er_CA; expected 3689200.0
quietly summarize value if role == "er_CA"
scalar f6 = r(sum)
display "er_CA = " %20.6f f6
* f7 = ds_CA; expected 26003472.0
quietly summarize value if role == "ds_CA"
scalar f7 = r(sum)
display "ds_CA = " %20.6f f7
* f8 = dr_CA; expected 6094645000.0
quietly summarize value if role == "dr_CA"
scalar f8 = r(sum)
display "dr_CA = " %20.6f f8
* f9 = bs_CA; expected 30180726.0
quietly summarize value if role == "bs_CA"
scalar f9 = r(sum)
display "bs_CA = " %20.6f f9
* f10 = br_CA; expected 10234519100.0
quietly summarize value if role == "br_CA"
scalar f10 = r(sum)
display "br_CA = " %20.6f f10
* f11 = energy_CA; expected 166.13527875349004
scalar f11 = f6/f5
display "energy_CA = " %20.6f f11
* f12 = wires_CA; expected 234.37812458274803
scalar f12 = f8/f7
display "wires_CA = " %20.6f f12
* f13 = bundled_CA; expected 339.10778355696283
scalar f13 = f10/f9
display "bundled_CA = " %20.6f f13
* f14 = es_CT; expected 2263732.0
quietly summarize value if role == "es_CT"
scalar f14 = r(sum)
display "es_CT = " %20.6f f14
* f15 = er_CT; expected 266763900.0
quietly summarize value if role == "er_CT"
scalar f15 = r(sum)
display "er_CT = " %20.6f f15
* f16 = ds_CT; expected 2580172.0
quietly summarize value if role == "ds_CT"
scalar f16 = r(sum)
display "ds_CT = " %20.6f f16
* f17 = dr_CT; expected 489119500.0
quietly summarize value if role == "dr_CT"
scalar f17 = r(sum)
display "dr_CT = " %20.6f f17
* f18 = bs_CT; expected 9696504.0
quietly summarize value if role == "bs_CT"
scalar f18 = r(sum)
display "bs_CT = " %20.6f f18
* f19 = br_CT; expected 2905565600.0
quietly summarize value if role == "br_CT"
scalar f19 = r(sum)
display "br_CT = " %20.6f f19
* f20 = energy_CT; expected 117.84252729563393
scalar f20 = f15/f14
display "energy_CT = " %20.6f f20
* f21 = wires_CT; expected 189.56856364614453
scalar f21 = f17/f16
display "wires_CT = " %20.6f f21
* f22 = bundled_CT; expected 299.6508432317462
scalar f22 = f19/f18
display "bundled_CT = " %20.6f f22
* f23 = es_DC; expected 199312.0
quietly summarize value if role == "es_DC"
scalar f23 = r(sum)
display "es_DC = " %20.6f f23
* f24 = er_DC; expected 41439600.0
quietly summarize value if role == "er_DC"
scalar f24 = r(sum)
display "er_DC = " %20.6f f24
* f25 = ds_DC; expected 414024.0
quietly summarize value if role == "ds_DC"
scalar f25 = r(sum)
display "ds_DC = " %20.6f f25
* f26 = dr_DC; expected 28448000.0
quietly summarize value if role == "dr_DC"
scalar f26 = r(sum)
display "dr_DC = " %20.6f f26
* f27 = bs_DC; expected 2073701.0
quietly summarize value if role == "bs_DC"
scalar f27 = r(sum)
display "bs_DC = " %20.6f f27
* f28 = br_DC; expected 430671500.0
quietly summarize value if role == "br_DC"
scalar f28 = r(sum)
display "br_DC = " %20.6f f28
* f29 = energy_DC; expected 207.91322148189772
scalar f29 = f24/f23
display "energy_DC = " %20.6f f29
* f30 = wires_DC; expected 68.71099259946283
scalar f30 = f26/f25
display "wires_DC = " %20.6f f30
* f31 = bundled_DC; expected 207.68254439767352
scalar f31 = f28/f27
display "bundled_DC = " %20.6f f31
* f32 = es_DE; expected 251136.0
quietly summarize value if role == "es_DE"
scalar f32 = r(sum)
display "es_DE = " %20.6f f32
* f33 = er_DE; expected 39409100.0
quietly summarize value if role == "er_DE"
scalar f33 = r(sum)
display "er_DE = " %20.6f f33
* f34 = ds_DE; expected 268122.0
quietly summarize value if role == "ds_DE"
scalar f34 = r(sum)
display "ds_DE = " %20.6f f34
* f35 = dr_DE; expected 20398000.0
quietly summarize value if role == "dr_DE"
scalar f35 = r(sum)
display "dr_DE = " %20.6f f35
* f36 = bs_DE; expected 2979085.0
quietly summarize value if role == "bs_DE"
scalar f36 = r(sum)
display "bs_DE = " %20.6f f36
* f37 = br_DE; expected 541027900.0
quietly summarize value if role == "br_DE"
scalar f37 = r(sum)
display "br_DE = " %20.6f f37
* f38 = energy_DE; expected 156.92334034148828
scalar f38 = f33/f32
display "energy_DE = " %20.6f f38
* f39 = wires_DE; expected 76.07730809109286
scalar f39 = f35/f34
display "wires_DE = " %20.6f f39
* f40 = bundled_DE; expected 181.60874899507735
scalar f40 = f37/f36
display "bundled_DE = " %20.6f f40
* f41 = es_IL; expected 9039585.0
quietly summarize value if role == "es_IL"
scalar f41 = r(sum)
display "es_IL = " %20.6f f41
* f42 = er_IL; expected 974288000.0
quietly summarize value if role == "er_IL"
scalar f42 = r(sum)
display "er_IL = " %20.6f f42
* f43 = ds_IL; expected 11043349.0
quietly summarize value if role == "ds_IL"
scalar f43 = r(sum)
display "ds_IL = " %20.6f f43
* f44 = dr_IL; expected 975595600.0
quietly summarize value if role == "dr_IL"
scalar f44 = r(sum)
display "dr_IL = " %20.6f f44
* f45 = bs_IL; expected 28923565.0
quietly summarize value if role == "bs_IL"
scalar f45 = r(sum)
display "bs_IL = " %20.6f f45
* f46 = br_IL; expected 5009962900.0
quietly summarize value if role == "br_IL"
scalar f46 = r(sum)
display "br_IL = " %20.6f f46
* f47 = energy_IL; expected 107.78016911174572
scalar f47 = f42/f41
display "energy_IL = " %20.6f f47
* f48 = wires_IL; expected 88.34236788133745
scalar f48 = f44/f43
display "wires_IL = " %20.6f f48
* f49 = bundled_IL; expected 173.21387940940198
scalar f49 = f46/f45
display "bundled_IL = " %20.6f f49
* f50 = es_MA; expected 12432100.0
quietly summarize value if role == "es_MA"
scalar f50 = r(sum)
display "es_MA = " %20.6f f50
* f51 = er_MA; expected 1891023600.0
quietly summarize value if role == "er_MA"
scalar f51 = r(sum)
display "er_MA = " %20.6f f51
* f52 = ds_MA; expected 12455834.0
quietly summarize value if role == "ds_MA"
scalar f52 = r(sum)
display "ds_MA = " %20.6f f52
* f53 = dr_MA; expected 2427215300.0
quietly summarize value if role == "dr_MA"
scalar f53 = r(sum)
display "dr_MA = " %20.6f f53
* f54 = bs_MA; expected 4344667.0
quietly summarize value if role == "bs_MA"
scalar f54 = r(sum)
display "bs_MA = " %20.6f f54
* f55 = br_MA; expected 1251205300.0
quietly summarize value if role == "br_MA"
scalar f55 = r(sum)
display "br_MA = " %20.6f f55
* f56 = energy_MA; expected 152.108139413293
scalar f56 = f51/f50
display "energy_MA = " %20.6f f56
* f57 = wires_MA; expected 194.86573921906796
scalar f57 = f53/f52
display "wires_MA = " %20.6f f57
* f58 = bundled_MA; expected 287.98646708712084
scalar f58 = f55/f54
display "bundled_MA = " %20.6f f58
* f59 = es_MD; expected 1413425.0
quietly summarize value if role == "es_MD"
scalar f59 = r(sum)
display "es_MD = " %20.6f f59
* f60 = er_MD; expected 187568200.0
quietly summarize value if role == "er_MD"
scalar f60 = r(sum)
display "er_MD = " %20.6f f60
* f61 = ds_MD; expected 1290262.0
quietly summarize value if role == "ds_MD"
scalar f61 = r(sum)
display "ds_MD = " %20.6f f61
* f62 = dr_MD; expected 98464200.0
quietly summarize value if role == "dr_MD"
scalar f62 = r(sum)
display "dr_MD = " %20.6f f62
* f63 = bs_MD; expected 22888143.0
quietly summarize value if role == "bs_MD"
scalar f63 = r(sum)
display "bs_MD = " %20.6f f63
* f64 = br_MD; expected 4577555900.0
quietly summarize value if role == "br_MD"
scalar f64 = r(sum)
display "br_MD = " %20.6f f64
* f65 = energy_MD; expected 132.70474202734493
scalar f65 = f60/f59
display "energy_MD = " %20.6f f65
* f66 = wires_MD; expected 76.31333791121493
scalar f66 = f62/f61
display "wires_MD = " %20.6f f66
* f67 = bundled_MD; expected 199.99682368289993
scalar f67 = f64/f63
display "bundled_MD = " %20.6f f67
* f68 = es_ME; expected 320976.0
quietly summarize value if role == "es_ME"
scalar f68 = r(sum)
display "es_ME = " %20.6f f68
* f69 = er_ME; expected 47818800.0
quietly summarize value if role == "er_ME"
scalar f69 = r(sum)
display "er_ME = " %20.6f f69
* f70 = ds_ME; expected 318468.0
quietly summarize value if role == "ds_ME"
scalar f70 = r(sum)
display "ds_ME = " %20.6f f70
* f71 = dr_ME; expected 55190300.0
quietly summarize value if role == "dr_ME"
scalar f71 = r(sum)
display "dr_ME = " %20.6f f71
* f72 = bs_ME; expected 4251023.0
quietly summarize value if role == "bs_ME"
scalar f72 = r(sum)
display "bs_ME = " %20.6f f72
* f73 = br_ME; expected 1186521600.0
quietly summarize value if role == "br_ME"
scalar f73 = r(sum)
display "br_ME = " %20.6f f73
* f74 = energy_ME; expected 148.97936294302377
scalar f74 = f69/f68
display "energy_ME = " %20.6f f74
* f75 = wires_ME; expected 173.2993581772737
scalar f75 = f71/f70
display "wires_ME = " %20.6f f75
* f76 = bundled_ME; expected 279.1143684708363
scalar f76 = f73/f72
display "bundled_ME = " %20.6f f76
* f77 = es_NH; expected 902749.0
quietly summarize value if role == "es_NH"
scalar f77 = r(sum)
display "es_NH = " %20.6f f77
* f78 = er_NH; expected 120894800.0
quietly summarize value if role == "er_NH"
scalar f78 = r(sum)
display "er_NH = " %20.6f f78
* f79 = ds_NH; expected 2073390.0
quietly summarize value if role == "ds_NH"
scalar f79 = r(sum)
display "ds_NH = " %20.6f f79
* f80 = dr_NH; expected 284399000.0
quietly summarize value if role == "dr_NH"
scalar f80 = r(sum)
display "dr_NH = " %20.6f f80
* f81 = bs_NH; expected 2335381.0
quietly summarize value if role == "bs_NH"
scalar f81 = r(sum)
display "bs_NH = " %20.6f f81
* f82 = br_NH; expected 556978500.0
quietly summarize value if role == "br_NH"
scalar f82 = r(sum)
display "br_NH = " %20.6f f82
* f83 = energy_NH; expected 133.9185089100071
scalar f83 = f78/f77
display "energy_NH = " %20.6f f83
* f84 = wires_NH; expected 137.16618677624567
scalar f84 = f80/f79
display "wires_NH = " %20.6f f84
* f85 = bundled_NH; expected 238.49577435116584
scalar f85 = f82/f81
display "bundled_NH = " %20.6f f85
* f86 = es_NJ; expected 1745394.0
quietly summarize value if role == "es_NJ"
scalar f86 = r(sum)
display "es_NJ = " %20.6f f86
* f87 = er_NJ; expected 311789700.0
quietly summarize value if role == "er_NJ"
scalar f87 = r(sum)
display "er_NJ = " %20.6f f87
* f88 = ds_NJ; expected 1768498.0
quietly summarize value if role == "ds_NJ"
scalar f88 = r(sum)
display "ds_NJ = " %20.6f f88
* f89 = dr_NJ; expected 109390200.0
quietly summarize value if role == "dr_NJ"
scalar f89 = r(sum)
display "dr_NJ = " %20.6f f89
* f90 = bs_NJ; expected 26660518.0
quietly summarize value if role == "bs_NJ"
scalar f90 = r(sum)
display "bs_NJ = " %20.6f f90
* f91 = br_NJ; expected 6089001100.0
quietly summarize value if role == "br_NJ"
scalar f91 = r(sum)
display "br_NJ = " %20.6f f91
* f92 = energy_NJ; expected 178.63571205126178
scalar f92 = f87/f86
display "energy_NJ = " %20.6f f92
* f93 = wires_NJ; expected 61.8548621485577
scalar f93 = f89/f88
display "wires_NJ = " %20.6f f93
* f94 = bundled_NJ; expected 228.39020232090013
scalar f94 = f91/f90
display "bundled_NJ = " %20.6f f94
* f95 = es_NY; expected 3464015.0
quietly summarize value if role == "es_NY"
scalar f95 = r(sum)
display "es_NY = " %20.6f f95
* f96 = er_NY; expected 511850600.0
quietly summarize value if role == "er_NY"
scalar f96 = r(sum)
display "er_NY = " %20.6f f96
* f97 = ds_NY; expected 3705195.0
quietly summarize value if role == "ds_NY"
scalar f97 = r(sum)
display "ds_NY = " %20.6f f97
* f98 = dr_NY; expected 662646800.0
quietly summarize value if role == "dr_NY"
scalar f98 = r(sum)
display "dr_NY = " %20.6f f98
* f99 = bs_NY; expected 36703164.0
quietly summarize value if role == "bs_NY"
scalar f99 = r(sum)
display "bs_NY = " %20.6f f99
* f100 = br_NY; expected 9890243600.0
quietly summarize value if role == "br_NY"
scalar f100 = r(sum)
display "br_NY = " %20.6f f100
* f101 = energy_NY; expected 147.7622354406664
scalar f101 = f96/f95
display "energy_NY = " %20.6f f101
* f102 = wires_NY; expected 178.84262501703688
scalar f102 = f98/f97
display "wires_NY = " %20.6f f102
* f103 = bundled_NY; expected 269.46569511010006
scalar f103 = f100/f99
display "bundled_NY = " %20.6f f103
* f104 = es_OH; expected 23394739.0
quietly summarize value if role == "es_OH"
scalar f104 = r(sum)
display "es_OH = " %20.6f f104
* f105 = er_OH; expected 2022198900.0
quietly summarize value if role == "er_OH"
scalar f105 = r(sum)
display "er_OH = " %20.6f f105
* f106 = ds_OH; expected 30525844.0
quietly summarize value if role == "ds_OH"
scalar f106 = r(sum)
display "ds_OH = " %20.6f f106
* f107 = dr_OH; expected 2549646900.0
quietly summarize value if role == "dr_OH"
scalar f107 = r(sum)
display "dr_OH = " %20.6f f107
* f108 = bs_OH; expected 15281768.0
quietly summarize value if role == "bs_OH"
scalar f108 = r(sum)
display "bs_OH = " %20.6f f108
* f109 = br_OH; expected 2659735900.0
quietly summarize value if role == "br_OH"
scalar f109 = r(sum)
display "br_OH = " %20.6f f109
* f110 = energy_OH; expected 86.43819022729853
scalar f110 = f105/f104
display "energy_OH = " %20.6f f110
* f111 = wires_OH; expected 83.52420657066845
scalar f111 = f107/f106
display "wires_OH = " %20.6f f111
* f112 = bundled_OH; expected 174.04634725510817
scalar f112 = f109/f108
display "bundled_OH = " %20.6f f112
* f113 = es_PA; expected 12886505.0
quietly summarize value if role == "es_PA"
scalar f113 = r(sum)
display "es_PA = " %20.6f f113
* f114 = er_PA; expected 1663852900.0
quietly summarize value if role == "er_PA"
scalar f114 = r(sum)
display "er_PA = " %20.6f f114
* f115 = ds_PA; expected 13467373.0
quietly summarize value if role == "ds_PA"
scalar f115 = r(sum)
display "ds_PA = " %20.6f f115
* f116 = dr_PA; expected 1088725700.0
quietly summarize value if role == "dr_PA"
scalar f116 = r(sum)
display "dr_PA = " %20.6f f116
* f117 = bs_PA; expected 39483241.0
quietly summarize value if role == "bs_PA"
scalar f117 = r(sum)
display "bs_PA = " %20.6f f117
* f118 = br_PA; expected 7466194200.0
quietly summarize value if role == "br_PA"
scalar f118 = r(sum)
display "br_PA = " %20.6f f118
* f119 = energy_PA; expected 129.1159162239878
scalar f119 = f114/f113
display "energy_PA = " %20.6f f119
* f120 = wires_PA; expected 80.84172763314716
scalar f120 = f116/f115
display "wires_PA = " %20.6f f120
* f121 = bundled_PA; expected 189.09780481293316
scalar f121 = f118/f117
display "bundled_PA = " %20.6f f121
* f122 = es_RI; expected 740439.0
quietly summarize value if role == "es_RI"
scalar f122 = r(sum)
display "es_RI = " %20.6f f122
* f123 = er_RI; expected 106707400.0
quietly summarize value if role == "er_RI"
scalar f123 = r(sum)
display "er_RI = " %20.6f f123
* f124 = ds_RI; expected 744430.0
quietly summarize value if role == "ds_RI"
scalar f124 = r(sum)
display "ds_RI = " %20.6f f124
* f125 = dr_RI; expected 121264700.0
quietly summarize value if role == "dr_RI"
scalar f125 = r(sum)
display "dr_RI = " %20.6f f125
* f126 = bs_RI; expected 2288894.0
quietly summarize value if role == "bs_RI"
scalar f126 = r(sum)
display "bs_RI = " %20.6f f126
* f127 = br_RI; expected 674079500.0
quietly summarize value if role == "br_RI"
scalar f127 = r(sum)
display "br_RI = " %20.6f f127
* f128 = energy_RI; expected 144.11369471354155
scalar f128 = f123/f122
display "energy_RI = " %20.6f f128
* f129 = wires_RI; expected 162.89604126647234
scalar f129 = f125/f124
display "wires_RI = " %20.6f f129
* f130 = bundled_RI; expected 294.5000948056135
scalar f130 = f127/f126
display "bundled_RI = " %20.6f f130
