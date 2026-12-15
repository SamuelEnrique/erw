* Reprint the figures of question q114 of chain 920 from q114.csv (Stata; not run here).
* How many Americans work in clean energy, against fossil fuels?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q114.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = solar_jobs; expected 359372.6286725152
quietly summarize value if role == "solar"
scalar f1 = r(sum)
display "solar_jobs = " %20.6f f1
* f2 = wind_jobs; expected 130286.5544205358
quietly summarize value if role == "wind"
scalar f2 = r(sum)
display "wind_jobs = " %20.6f f2
* f3 = coal_jobs; expected 125384.02544314062
quietly summarize value if role == "coal"
scalar f3 = r(sum)
display "coal_jobs = " %20.6f f3
* f4 = gas_jobs; expected 369592.98202675505
quietly summarize value if role == "gas"
scalar f4 = r(sum)
display "gas_jobs = " %20.6f f4
* f5 = oil_jobs; expected 544854.6971238562
quietly summarize value if role == "oil"
scalar f5 = r(sum)
display "oil_jobs = " %20.6f f5
* f6 = ee_jobs; expected 2360303.200493801
quietly summarize value if role == "ee"
scalar f6 = r(sum)
display "ee_jobs = " %20.6f f6
* f7 = batt_jobs; expected 80926.74096297171
quietly summarize value if role == "batt"
scalar f7 = r(sum)
display "batt_jobs = " %20.6f f7
* f8 = fossil_jobs; expected 1039831.7045937518
quietly summarize value if role == "fossil"
scalar f8 = r(sum)
display "fossil_jobs = " %20.6f f8
* f9 = sunwind_jobs; expected 489659.183093051
quietly summarize value if role == "sunwind"
scalar f9 = r(sum)
display "sunwind_jobs = " %20.6f f9
* f10 = solar_over_coal; expected 2.866175554680083
scalar f10 = f1/f3
display "solar_over_coal = " %20.6f f10
* f11 = sunwind_over_fossil; expected 0.47090234018624605
scalar f11 = f9/f8
display "sunwind_over_fossil = " %20.6f f11
* f12 = solar_constr_jobs; expected 172611.582264326
quietly summarize value if role == "solar_constr"
scalar f12 = r(sum)
display "solar_constr_jobs = " %20.6f f12
* f13 = solar_constr_pct; expected 48.03136591173765
scalar f13 = f12/f1*100
display "solar_constr_pct = " %20.6f f13
* f14 = AK_solar; expected 163.91305532298227
quietly summarize value if role == "AK_solar"
scalar f14 = r(sum)
display "AK_solar = " %20.6f f14
* f15 = AK_coal; expected 255.11640290864432
quietly summarize value if role == "AK_coal"
scalar f15 = r(sum)
display "AK_coal = " %20.6f f15
* f16 = AK_solar_per_coal; expected 0.6425030043312369
scalar f16 = f14/f15
display "AK_solar_per_coal = " %20.6f f16
* f17 = AL_solar; expected 1208.286453095869
quietly summarize value if role == "AL_solar"
scalar f17 = r(sum)
display "AL_solar = " %20.6f f17
* f18 = AL_coal; expected 4566.212468722819
quietly summarize value if role == "AL_coal"
scalar f18 = r(sum)
display "AL_coal = " %20.6f f18
* f19 = AL_solar_per_coal; expected 0.26461459281018296
scalar f19 = f17/f18
display "AL_solar_per_coal = " %20.6f f19
* f20 = AR_solar; expected 1011.4210659118776
quietly summarize value if role == "AR_solar"
scalar f20 = r(sum)
display "AR_solar = " %20.6f f20
* f21 = AR_coal; expected 360.8584537393003
quietly summarize value if role == "AR_coal"
scalar f21 = r(sum)
display "AR_coal = " %20.6f f21
* f22 = AR_solar_per_coal; expected 2.802819375384709
scalar f22 = f20/f21
display "AR_solar_per_coal = " %20.6f f22
* f23 = AZ_solar; expected 9946.997638594394
quietly summarize value if role == "AZ_solar"
scalar f23 = r(sum)
display "AZ_solar = " %20.6f f23
* f24 = AZ_coal; expected 3190.4399390539984
quietly summarize value if role == "AZ_coal"
scalar f24 = r(sum)
display "AZ_coal = " %20.6f f24
* f25 = AZ_solar_per_coal; expected 3.1177511028600624
scalar f25 = f23/f24
display "AZ_solar_per_coal = " %20.6f f25
* f26 = CA_solar; expected 109258.02219506596
quietly summarize value if role == "CA_solar"
scalar f26 = r(sum)
display "CA_solar = " %20.6f f26
* f27 = CA_coal; expected 2378.1240087545207
quietly summarize value if role == "CA_coal"
scalar f27 = r(sum)
display "CA_coal = " %20.6f f27
* f28 = CA_solar_per_coal; expected 45.94294569705259
scalar f28 = f26/f27
display "CA_solar_per_coal = " %20.6f f28
* f29 = CO_solar; expected 8964.696322367543
quietly summarize value if role == "CO_solar"
scalar f29 = r(sum)
display "CO_solar = " %20.6f f29
* f30 = CO_coal; expected 3691.6124869258365
quietly summarize value if role == "CO_coal"
scalar f30 = r(sum)
display "CO_coal = " %20.6f f30
* f31 = CO_solar_per_coal; expected 2.428395817306607
scalar f31 = f29/f30
display "CO_solar_per_coal = " %20.6f f31
* f32 = CT_solar; expected 3437.065672458273
quietly summarize value if role == "CT_solar"
scalar f32 = r(sum)
display "CT_solar = " %20.6f f32
* f33 = CT_coal; expected 223.63667412640626
quietly summarize value if role == "CT_coal"
scalar f33 = r(sum)
display "CT_coal = " %20.6f f33
* f34 = CT_solar_per_coal; expected 15.36897150650496
scalar f34 = f32/f33
display "CT_solar_per_coal = " %20.6f f34
* f35 = DC_solar; expected 1603.7292854550738
quietly summarize value if role == "DC_solar"
scalar f35 = r(sum)
display "DC_solar = " %20.6f f35
* f36 = DC_coal; expected 141.20214819807856
quietly summarize value if role == "DC_coal"
scalar f36 = r(sum)
display "DC_coal = " %20.6f f36
* f37 = DC_solar_per_coal; expected 11.35768333499686
scalar f37 = f35/f36
display "DC_solar_per_coal = " %20.6f f37
* f38 = DE_solar; expected 752.4063595281475
quietly summarize value if role == "DE_solar"
scalar f38 = r(sum)
display "DE_solar = " %20.6f f38
* f39 = DE_coal; expected 73.63583418559551
quietly summarize value if role == "DE_coal"
scalar f39 = r(sum)
display "DE_coal = " %20.6f f39
* f40 = DE_solar_per_coal; expected 10.21793760944901
scalar f40 = f38/f39
display "DE_solar_per_coal = " %20.6f f40
* f41 = FL_solar; expected 17811.89168982619
quietly summarize value if role == "FL_solar"
scalar f41 = r(sum)
display "FL_solar = " %20.6f f41
* f42 = FL_coal; expected 3717.5773033676683
quietly summarize value if role == "FL_coal"
scalar f42 = r(sum)
display "FL_coal = " %20.6f f42
* f43 = FL_solar_per_coal; expected 4.791263297656461
scalar f43 = f41/f42
display "FL_solar_per_coal = " %20.6f f43
* f44 = GA_solar; expected 8151.342674667703
quietly summarize value if role == "GA_solar"
scalar f44 = r(sum)
display "GA_solar = " %20.6f f44
* f45 = GA_coal; expected 1110.7660848391497
quietly summarize value if role == "GA_coal"
scalar f45 = r(sum)
display "GA_coal = " %20.6f f45
* f46 = GA_solar_per_coal; expected 7.338487180987436
scalar f46 = f44/f45
display "GA_solar_per_coal = " %20.6f f46
* f47 = HI_solar; expected 3829.994552268505
quietly summarize value if role == "HI_solar"
scalar f47 = r(sum)
display "HI_solar = " %20.6f f47
* f48 = HI_coal; expected 237.30885146123683
quietly summarize value if role == "HI_coal"
scalar f48 = r(sum)
display "HI_coal = " %20.6f f48
* f49 = HI_solar_per_coal; expected 16.139282326323656
scalar f49 = f47/f48
display "HI_solar_per_coal = " %20.6f f49
* f50 = IA_solar; expected 1453.1341804837984
quietly summarize value if role == "IA_solar"
scalar f50 = r(sum)
display "IA_solar = " %20.6f f50
* f51 = IA_coal; expected 1497.8615568884015
quietly summarize value if role == "IA_coal"
scalar f51 = r(sum)
display "IA_coal = " %20.6f f51
* f52 = IA_solar_per_coal; expected 0.9701391786184045
scalar f52 = f50/f51
display "IA_solar_per_coal = " %20.6f f52
* f53 = ID_solar; expected 1331.513373420031
quietly summarize value if role == "ID_solar"
scalar f53 = r(sum)
display "ID_solar = " %20.6f f53
* f54 = ID_coal; expected 86.52817539500728
quietly summarize value if role == "ID_coal"
scalar f54 = r(sum)
display "ID_coal = " %20.6f f54
* f55 = ID_solar_per_coal; expected 15.388205834013924
scalar f55 = f53/f54
display "ID_solar_per_coal = " %20.6f f55
* f56 = IL_solar; expected 6967.484030152981
quietly summarize value if role == "IL_solar"
scalar f56 = r(sum)
display "IL_solar = " %20.6f f56
* f57 = IL_coal; expected 4527.978732749161
quietly summarize value if role == "IL_coal"
scalar f57 = r(sum)
display "IL_coal = " %20.6f f57
* f58 = IL_solar_per_coal; expected 1.538762534320181
scalar f58 = f56/f57
display "IL_solar_per_coal = " %20.6f f58
* f59 = IN_solar; expected 4255.230551900807
quietly summarize value if role == "IN_solar"
scalar f59 = r(sum)
display "IN_solar = " %20.6f f59
* f60 = IN_coal; expected 5090.592743355431
quietly summarize value if role == "IN_coal"
scalar f60 = r(sum)
display "IN_coal = " %20.6f f60
* f61 = IN_solar_per_coal; expected 0.8359008010324549
scalar f61 = f59/f60
display "IN_solar_per_coal = " %20.6f f61
* f62 = KS_solar; expected 1439.1458880099065
quietly summarize value if role == "KS_solar"
scalar f62 = r(sum)
display "KS_solar = " %20.6f f62
* f63 = KS_coal; expected 1752.8931577515382
quietly summarize value if role == "KS_coal"
scalar f63 = r(sum)
display "KS_coal = " %20.6f f63
* f64 = KS_solar_per_coal; expected 0.8210117551351048
scalar f64 = f62/f63
display "KS_solar_per_coal = " %20.6f f64
* f65 = KY_solar; expected 2325.2982101384773
quietly summarize value if role == "KY_solar"
scalar f65 = r(sum)
display "KY_solar = " %20.6f f65
* f66 = KY_coal; expected 7916.653991368697
quietly summarize value if role == "KY_coal"
scalar f66 = r(sum)
display "KY_coal = " %20.6f f66
* f67 = KY_solar_per_coal; expected 0.29372234945138237
scalar f67 = f65/f66
display "KY_solar_per_coal = " %20.6f f67
* f68 = LA_solar; expected 3853.5933895852622
quietly summarize value if role == "LA_solar"
scalar f68 = r(sum)
display "LA_solar = " %20.6f f68
* f69 = LA_coal; expected 772.691608010021
quietly summarize value if role == "LA_coal"
scalar f69 = r(sum)
display "LA_coal = " %20.6f f69
* f70 = LA_solar_per_coal; expected 4.987233392517037
scalar f70 = f68/f69
display "LA_solar_per_coal = " %20.6f f70
* f71 = MA_solar; expected 15940.095523884998
quietly summarize value if role == "MA_solar"
scalar f71 = r(sum)
display "MA_solar = " %20.6f f71
* f72 = MA_coal; expected 1376.548452928379
quietly summarize value if role == "MA_coal"
scalar f72 = r(sum)
display "MA_coal = " %20.6f f72
* f73 = MA_solar_per_coal; expected 11.579756230138564
scalar f73 = f71/f72
display "MA_solar_per_coal = " %20.6f f73
* f74 = MD_solar; expected 6993.005531615658
quietly summarize value if role == "MD_solar"
scalar f74 = r(sum)
display "MD_solar = " %20.6f f74
* f75 = MD_coal; expected 2070.648161342506
quietly summarize value if role == "MD_coal"
scalar f75 = r(sum)
display "MD_coal = " %20.6f f75
* f76 = MD_solar_per_coal; expected 3.3772060662791397
scalar f76 = f74/f75
display "MD_solar_per_coal = " %20.6f f76
* f77 = ME_solar; expected 1108.135067701722
quietly summarize value if role == "ME_solar"
scalar f77 = r(sum)
display "ME_solar = " %20.6f f77
* f78 = ME_coal; expected 81.6543995507827
quietly summarize value if role == "ME_coal"
scalar f78 = r(sum)
display "ME_coal = " %20.6f f78
* f79 = ME_solar_per_coal; expected 13.571039329149043
scalar f79 = f77/f78
display "ME_solar_per_coal = " %20.6f f79
* f80 = MI_solar; expected 5560.680184709637
quietly summarize value if role == "MI_solar"
scalar f80 = r(sum)
display "MI_solar = " %20.6f f80
* f81 = MI_coal; expected 3106.3806548188486
quietly summarize value if role == "MI_coal"
scalar f81 = r(sum)
display "MI_coal = " %20.6f f81
* f82 = MI_solar_per_coal; expected 1.7900833164420775
scalar f82 = f80/f81
display "MI_solar_per_coal = " %20.6f f82
* f83 = MN_solar; expected 5266.590226182899
quietly summarize value if role == "MN_solar"
scalar f83 = r(sum)
display "MN_solar = " %20.6f f83
* f84 = MN_coal; expected 1279.556092933782
quietly summarize value if role == "MN_coal"
scalar f84 = r(sum)
display "MN_coal = " %20.6f f84
* f85 = MN_solar_per_coal; expected 4.115951035884324
scalar f85 = f83/f84
display "MN_solar_per_coal = " %20.6f f85
* f86 = MO_solar; expected 3691.205734782609
quietly summarize value if role == "MO_solar"
scalar f86 = r(sum)
display "MO_solar = " %20.6f f86
* f87 = MO_coal; expected 2093.8701088648445
quietly summarize value if role == "MO_coal"
scalar f87 = r(sum)
display "MO_coal = " %20.6f f87
* f88 = MO_solar_per_coal; expected 1.762862805651174
scalar f88 = f86/f87
display "MO_solar_per_coal = " %20.6f f88
* f89 = MS_solar; expected 1446.341823477061
quietly summarize value if role == "MS_solar"
scalar f89 = r(sum)
display "MS_solar = " %20.6f f89
* f90 = MS_coal; expected 900.6730106260296
quietly summarize value if role == "MS_coal"
scalar f90 = r(sum)
display "MS_coal = " %20.6f f90
* f91 = MS_solar_per_coal; expected 1.6058456358892714
scalar f91 = f89/f90
display "MS_solar_per_coal = " %20.6f f91
* f92 = MT_solar; expected 611.3626319145224
quietly summarize value if role == "MT_solar"
scalar f92 = r(sum)
display "MT_solar = " %20.6f f92
* f93 = MT_coal; expected 1620.3907069537065
quietly summarize value if role == "MT_coal"
scalar f93 = r(sum)
display "MT_coal = " %20.6f f93
* f94 = MT_solar_per_coal; expected 0.3772933461608581
scalar f94 = f92/f93
display "MT_solar_per_coal = " %20.6f f94
* f95 = NC_solar; expected 10154.65015988984
quietly summarize value if role == "NC_solar"
scalar f95 = r(sum)
display "NC_solar = " %20.6f f95
* f96 = NC_coal; expected 1645.9714642714682
quietly summarize value if role == "NC_coal"
scalar f96 = r(sum)
display "NC_coal = " %20.6f f96
* f97 = NC_solar_per_coal; expected 6.169396238217557
scalar f97 = f95/f96
display "NC_solar_per_coal = " %20.6f f97
* f98 = ND_solar; expected 367.83314797061394
quietly summarize value if role == "ND_solar"
scalar f98 = r(sum)
display "ND_solar = " %20.6f f98
* f99 = ND_coal; expected 2518.5413730319697
quietly summarize value if role == "ND_coal"
scalar f99 = r(sum)
display "ND_coal = " %20.6f f99
* f100 = ND_solar_per_coal; expected 0.14605007164436395
scalar f100 = f98/f99
display "ND_solar_per_coal = " %20.6f f100
* f101 = NE_solar; expected 2041.6455928355467
quietly summarize value if role == "NE_solar"
scalar f101 = r(sum)
display "NE_solar = " %20.6f f101
* f102 = NE_coal; expected 601.4387063641019
quietly summarize value if role == "NE_coal"
scalar f102 = r(sum)
display "NE_coal = " %20.6f f102
* f103 = NE_solar_per_coal; expected 3.3946029266689153
scalar f103 = f101/f102
display "NE_solar_per_coal = " %20.6f f103
* f104 = NH_solar; expected 1712.120283239263
quietly summarize value if role == "NH_solar"
scalar f104 = r(sum)
display "NH_solar = " %20.6f f104
* f105 = NH_coal; expected 127.42547428339707
quietly summarize value if role == "NH_coal"
scalar f105 = r(sum)
display "NH_coal = " %20.6f f105
* f106 = NH_solar_per_coal; expected 13.436248072590805
scalar f106 = f104/f105
display "NH_solar_per_coal = " %20.6f f106
* f107 = NJ_solar; expected 9253.093124542404
quietly summarize value if role == "NJ_solar"
scalar f107 = r(sum)
display "NJ_solar = " %20.6f f107
* f108 = NJ_coal; expected 1169.2226654402211
quietly summarize value if role == "NJ_coal"
scalar f108 = r(sum)
display "NJ_coal = " %20.6f f108
* f109 = NJ_solar_per_coal; expected 7.9138844961225105
scalar f109 = f107/f108
display "NJ_solar_per_coal = " %20.6f f109
* f110 = NM_solar; expected 3685.4576447021177
quietly summarize value if role == "NM_solar"
scalar f110 = r(sum)
display "NM_solar = " %20.6f f110
* f111 = NM_coal; expected 1244.4858885706242
quietly summarize value if role == "NM_coal"
scalar f111 = r(sum)
display "NM_coal = " %20.6f f111
* f112 = NM_solar_per_coal; expected 2.9614298390599783
scalar f112 = f110/f111
display "NM_solar_per_coal = " %20.6f f112
* f113 = NV_solar; expected 8392.710076688658
quietly summarize value if role == "NV_solar"
scalar f113 = r(sum)
display "NV_solar = " %20.6f f113
* f114 = NV_coal; expected 258.4504825691826
quietly summarize value if role == "NV_coal"
scalar f114 = r(sum)
display "NV_coal = " %20.6f f114
* f115 = NV_solar_per_coal; expected 32.47318400514914
scalar f115 = f113/f114
display "NV_solar_per_coal = " %20.6f f115
* f116 = NY_solar; expected 15956.89370277083
quietly summarize value if role == "NY_solar"
scalar f116 = r(sum)
display "NY_solar = " %20.6f f116
* f117 = NY_coal; expected 1487.7473488678386
quietly summarize value if role == "NY_coal"
scalar f117 = r(sum)
display "NY_coal = " %20.6f f117
* f118 = NY_solar_per_coal; expected 10.725540001744163
scalar f118 = f116/f117
display "NY_solar_per_coal = " %20.6f f118
* f119 = OH_solar; expected 8449.4375196085
quietly summarize value if role == "OH_solar"
scalar f119 = r(sum)
display "OH_solar = " %20.6f f119
* f120 = OH_coal; expected 8632.147614585174
quietly summarize value if role == "OH_coal"
scalar f120 = r(sum)
display "OH_coal = " %20.6f f120
* f121 = OH_solar_per_coal; expected 0.9788337615232667
scalar f121 = f119/f120
display "OH_solar_per_coal = " %20.6f f121
* f122 = OK_solar; expected 1803.3789771585132
quietly summarize value if role == "OK_solar"
scalar f122 = r(sum)
display "OK_solar = " %20.6f f122
* f123 = OK_coal; expected 1259.0517640998023
quietly summarize value if role == "OK_coal"
scalar f123 = r(sum)
display "OK_coal = " %20.6f f123
* f124 = OK_solar_per_coal; expected 1.4323310832639946
scalar f124 = f122/f123
display "OK_solar_per_coal = " %20.6f f124
* f125 = OR_solar; expected 5519.634231011783
quietly summarize value if role == "OR_solar"
scalar f125 = r(sum)
display "OR_solar = " %20.6f f125
* f126 = OR_coal; expected 377.7689783514443
quietly summarize value if role == "OR_coal"
scalar f126 = r(sum)
display "OR_coal = " %20.6f f126
* f127 = OR_solar_per_coal; expected 14.61113682520745
scalar f127 = f125/f126
display "OR_solar_per_coal = " %20.6f f127
* f128 = PA_solar; expected 6776.013191519731
quietly summarize value if role == "PA_solar"
scalar f128 = r(sum)
display "PA_solar = " %20.6f f128
* f129 = PA_coal; expected 8128.912840387728
quietly summarize value if role == "PA_coal"
scalar f129 = r(sum)
display "PA_coal = " %20.6f f129
* f130 = PA_solar_per_coal; expected 0.8335694236815723
scalar f130 = f128/f129
display "PA_solar_per_coal = " %20.6f f130
* f131 = RI_solar; expected 1518.689102767983
quietly summarize value if role == "RI_solar"
scalar f131 = r(sum)
display "RI_solar = " %20.6f f131
* f132 = RI_coal; expected 46.736722035389505
quietly summarize value if role == "RI_coal"
scalar f132 = r(sum)
display "RI_coal = " %20.6f f132
* f133 = RI_solar_per_coal; expected 32.49455752626418
scalar f133 = f131/f132
display "RI_solar_per_coal = " %20.6f f133
* f134 = SC_solar; expected 4096.418444508218
quietly summarize value if role == "SC_solar"
scalar f134 = r(sum)
display "SC_solar = " %20.6f f134
* f135 = SC_coal; expected 2383.9094071345007
quietly summarize value if role == "SC_coal"
scalar f135 = r(sum)
display "SC_coal = " %20.6f f135
* f136 = SC_solar_per_coal; expected 1.7183616257600083
scalar f136 = f134/f135
display "SC_solar_per_coal = " %20.6f f136
* f137 = SD_solar; expected 730.2286299969384
quietly summarize value if role == "SD_solar"
scalar f137 = r(sum)
display "SD_solar = " %20.6f f137
* f138 = SD_coal; expected 94.08645976372628
quietly summarize value if role == "SD_coal"
scalar f138 = r(sum)
display "SD_coal = " %20.6f f138
* f139 = SD_solar_per_coal; expected 7.76125100073611
scalar f139 = f137/f138
display "SD_solar_per_coal = " %20.6f f139
* f140 = TN_solar; expected 5489.2434080427065
quietly summarize value if role == "TN_solar"
scalar f140 = r(sum)
display "TN_solar = " %20.6f f140
* f141 = TN_coal; expected 649.6950416390782
quietly summarize value if role == "TN_coal"
scalar f141 = r(sum)
display "TN_coal = " %20.6f f141
* f142 = TN_solar_per_coal; expected 8.448953826389394
scalar f142 = f140/f141
display "TN_solar_per_coal = " %20.6f f142
* f143 = TX_solar; expected 18267.6502601997
quietly summarize value if role == "TX_solar"
scalar f143 = r(sum)
display "TX_solar = " %20.6f f143
* f144 = TX_coal; expected 6416.212579490416
quietly summarize value if role == "TX_coal"
scalar f144 = r(sum)
display "TX_coal = " %20.6f f144
* f145 = TX_solar_per_coal; expected 2.847108014873557
scalar f145 = f143/f144
display "TX_solar_per_coal = " %20.6f f145
* f146 = UT_solar; expected 8255.6130351891
quietly summarize value if role == "UT_solar"
scalar f146 = r(sum)
display "UT_solar = " %20.6f f146
* f147 = UT_coal; expected 2715.7793698082037
quietly summarize value if role == "UT_coal"
scalar f147 = r(sum)
display "UT_coal = " %20.6f f147
* f148 = UT_solar_per_coal; expected 3.0398688225443498
scalar f148 = f146/f147
display "UT_solar_per_coal = " %20.6f f148
* f149 = VA_solar; expected 5862.593466459048
quietly summarize value if role == "VA_solar"
scalar f149 = r(sum)
display "VA_solar = " %20.6f f149
* f150 = VA_coal; expected 3738.6825328294663
quietly summarize value if role == "VA_coal"
scalar f150 = r(sum)
display "VA_coal = " %20.6f f150
* f151 = VA_solar_per_coal; expected 1.5680907418534378
scalar f151 = f149/f150
display "VA_solar_per_coal = " %20.6f f151
* f152 = VT_solar; expected 1753.7391242460928
quietly summarize value if role == "VT_solar"
scalar f152 = r(sum)
display "VT_solar = " %20.6f f152
* f153 = VT_coal; expected 31.85909863716554
quietly summarize value if role == "VT_coal"
scalar f153 = r(sum)
display "VT_coal = " %20.6f f153
* f154 = VT_solar_per_coal; expected 55.0467275995138
scalar f154 = f152/f153
display "VT_solar_per_coal = " %20.6f f154
* f155 = WA_solar; expected 5724.888857765443
quietly summarize value if role == "WA_solar"
scalar f155 = r(sum)
display "WA_solar = " %20.6f f155
* f156 = WA_coal; expected 836.4538897951993
quietly summarize value if role == "WA_coal"
scalar f156 = r(sum)
display "WA_coal = " %20.6f f156
* f157 = WA_solar_per_coal; expected 6.844237234842853
scalar f157 = f155/f156
display "WA_solar_per_coal = " %20.6f f157
* f158 = WI_solar; expected 4249.669181561708
quietly summarize value if role == "WI_solar"
scalar f158 = r(sum)
display "WI_solar = " %20.6f f158
* f159 = WI_coal; expected 1807.6512314838137
quietly summarize value if role == "WI_coal"
scalar f159 = r(sum)
display "WI_coal = " %20.6f f159
* f160 = WI_solar_per_coal; expected 2.350934244142527
scalar f160 = f158/f159
display "WI_solar_per_coal = " %20.6f f160
* f161 = WV_solar; expected 616.2994496113785
quietly summarize value if role == "WV_solar"
scalar f161 = r(sum)
display "WV_solar = " %20.6f f161
* f162 = WV_coal; expected 18949.18680350633
quietly summarize value if role == "WV_coal"
scalar f162 = r(sum)
display "WV_coal = " %20.6f f162
* f163 = WV_solar_per_coal; expected 0.03252379408161934
scalar f163 = f161/f162
display "WV_solar_per_coal = " %20.6f f163
* f164 = WY_solar; expected 312.1447477062165
quietly summarize value if role == "WY_solar"
scalar f164 = r(sum)
display "WY_solar = " %20.6f f164
* f165 = WY_coal; expected 6141.195496374004
quietly summarize value if role == "WY_coal"
scalar f165 = r(sum)
display "WY_coal = " %20.6f f165
* f166 = WY_solar_per_coal; expected 0.050828010261278714
scalar f166 = f164/f165
display "WY_solar_per_coal = " %20.6f f166
