* Reprint the figures of question q377 of chain 920 from q377.csv (Stata; not run here).
* How many Americans claimed an energy tax credit on their tax return, and for how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q377.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = energy_efficient_home_improvement_credit_amount_2023; expected 2324249000.0
quietly summarize value if role == "energy_efficient_home_improvement_credit_amount_2023"
assert r(N) == 1
scalar f1 = r(mean)
display "energy_efficient_home_improvement_credit_amount_2023 = " %20.6f f1
* f2 = energy_efficient_home_improvement_credit_returns_2023; expected 2612610.0
quietly summarize value if role == "energy_efficient_home_improvement_credit_returns_2023"
assert r(N) == 1
scalar f2 = r(mean)
display "energy_efficient_home_improvement_credit_returns_2023 = " %20.6f f2
* f3 = residential_clean_energy_credit_amount_2023; expected 7791024000.0
quietly summarize value if role == "residential_clean_energy_credit_amount_2023"
assert r(N) == 1
scalar f3 = r(mean)
display "residential_clean_energy_credit_amount_2023 = " %20.6f f3
* f4 = residential_clean_energy_credit_returns_2023; expected 1518210.0
quietly summarize value if role == "residential_clean_energy_credit_returns_2023"
assert r(N) == 1
scalar f4 = r(mean)
display "residential_clean_energy_credit_returns_2023 = " %20.6f f4
* f5 = residential_energy_credit_amount_2015; expected 2169448000.0
quietly summarize value if role == "residential_energy_credit_amount_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "residential_energy_credit_amount_2015 = " %20.6f f5
* f6 = residential_energy_credit_amount_2016; expected 2411733000.0
quietly summarize value if role == "residential_energy_credit_amount_2016"
assert r(N) == 1
scalar f6 = r(mean)
display "residential_energy_credit_amount_2016 = " %20.6f f6
* f7 = residential_energy_credit_amount_2017; expected 2189071000.0
quietly summarize value if role == "residential_energy_credit_amount_2017"
assert r(N) == 1
scalar f7 = r(mean)
display "residential_energy_credit_amount_2017 = " %20.6f f7
* f8 = residential_energy_credit_amount_2018; expected 2396771000.0
quietly summarize value if role == "residential_energy_credit_amount_2018"
assert r(N) == 1
scalar f8 = r(mean)
display "residential_energy_credit_amount_2018 = " %20.6f f8
* f9 = residential_energy_credit_amount_2019; expected 3443881000.0
quietly summarize value if role == "residential_energy_credit_amount_2019"
assert r(N) == 1
scalar f9 = r(mean)
display "residential_energy_credit_amount_2019 = " %20.6f f9
* f10 = residential_energy_credit_amount_2020; expected 3572223000.0
quietly summarize value if role == "residential_energy_credit_amount_2020"
assert r(N) == 1
scalar f10 = r(mean)
display "residential_energy_credit_amount_2020 = " %20.6f f10
* f11 = residential_energy_credit_amount_2021; expected 5029606000.0
quietly summarize value if role == "residential_energy_credit_amount_2021"
assert r(N) == 1
scalar f11 = r(mean)
display "residential_energy_credit_amount_2021 = " %20.6f f11
* f12 = residential_energy_credit_amount_2022; expected 7983695000.0
quietly summarize value if role == "residential_energy_credit_amount_2022"
assert r(N) == 1
scalar f12 = r(mean)
display "residential_energy_credit_amount_2022 = " %20.6f f12
* f13 = residential_energy_credit_returns_2015; expected 2605570.0
quietly summarize value if role == "residential_energy_credit_returns_2015"
assert r(N) == 1
scalar f13 = r(mean)
display "residential_energy_credit_returns_2015 = " %20.6f f13
* f14 = residential_energy_credit_returns_2016; expected 2722810.0
quietly summarize value if role == "residential_energy_credit_returns_2016"
assert r(N) == 1
scalar f14 = r(mean)
display "residential_energy_credit_returns_2016 = " %20.6f f14
* f15 = residential_energy_credit_returns_2017; expected 1593770.0
quietly summarize value if role == "residential_energy_credit_returns_2017"
assert r(N) == 1
scalar f15 = r(mean)
display "residential_energy_credit_returns_2017 = " %20.6f f15
* f16 = residential_energy_credit_returns_2018; expected 726440.0
quietly summarize value if role == "residential_energy_credit_returns_2018"
assert r(N) == 1
scalar f16 = r(mean)
display "residential_energy_credit_returns_2018 = " %20.6f f16
* f17 = residential_energy_credit_returns_2019; expected 1938410.0
quietly summarize value if role == "residential_energy_credit_returns_2019"
assert r(N) == 1
scalar f17 = r(mean)
display "residential_energy_credit_returns_2019 = " %20.6f f17
* f18 = residential_energy_credit_returns_2020; expected 2270260.0
quietly summarize value if role == "residential_energy_credit_returns_2020"
assert r(N) == 1
scalar f18 = r(mean)
display "residential_energy_credit_returns_2020 = " %20.6f f18
* f19 = residential_energy_credit_returns_2021; expected 2625570.0
quietly summarize value if role == "residential_energy_credit_returns_2021"
assert r(N) == 1
scalar f19 = r(mean)
display "residential_energy_credit_returns_2021 = " %20.6f f19
* f20 = residential_energy_credit_returns_2022; expected 3220260.0
quietly summarize value if role == "residential_energy_credit_returns_2022"
assert r(N) == 1
scalar f20 = r(mean)
display "residential_energy_credit_returns_2022 = " %20.6f f20
* f21 = amt_AK; expected 9660000.0
quietly summarize value if role == "samt_AK"
scalar f21 = r(sum)
display "amt_AK = " %20.6f f21
* f22 = hi_AK; expected 4350.0
quietly summarize value if role == "shi_AK"
scalar f22 = r(sum)
display "hi_AK = " %20.6f f22
* f23 = ce_AK; expected 1380.0
quietly summarize value if role == "sce_AK"
scalar f23 = r(sum)
display "ce_AK = " %20.6f f23
* f24 = homes_AK; expected 296192.0833333333
quietly summarize value if role == "sh_AK"
scalar f24 = r(mean)
display "homes_AK = " %20.6f f24
* f25 = usd_home_AK; expected 32.61397094509335
scalar f25 = f21/f24
display "usd_home_AK = " %20.6f f25
* f26 = hi100_AK; expected 1.4686415487697315
scalar f26 = f22/f24*100
display "hi100_AK = " %20.6f f26
* f27 = ce100_AK; expected 0.4659138706441907
scalar f27 = f23/f24*100
display "ce100_AK = " %20.6f f27
* f28 = amt_AL; expected 117980000.0
quietly summarize value if role == "samt_AL"
scalar f28 = r(sum)
display "amt_AL = " %20.6f f28
* f29 = hi_AL; expected 34140.0
quietly summarize value if role == "shi_AL"
scalar f29 = r(sum)
display "hi_AL = " %20.6f f29
* f30 = ce_AL; expected 23760.0
quietly summarize value if role == "sce_AL"
scalar f30 = r(sum)
display "ce_AL = " %20.6f f30
* f31 = homes_AL; expected 2353272.9166666665
quietly summarize value if role == "sh_AL"
scalar f31 = r(mean)
display "homes_AL = " %20.6f f31
* f32 = usd_home_AL; expected 50.13443156738266
scalar f32 = f28/f31
display "usd_home_AL = " %20.6f f32
* f33 = hi100_AL; expected 1.4507454600020717
scalar f33 = f29/f31*100
display "hi100_AL = " %20.6f f33
* f34 = ce100_AL; expected 1.009657648788788
scalar f34 = f30/f31*100
display "ce100_AL = " %20.6f f34
* f35 = amt_AR; expected 61819000.0
quietly summarize value if role == "samt_AR"
scalar f35 = r(sum)
display "amt_AR = " %20.6f f35
* f36 = hi_AR; expected 13630.0
quietly summarize value if role == "shi_AR"
scalar f36 = r(sum)
display "hi_AR = " %20.6f f36
* f37 = ce_AR; expected 11110.0
quietly summarize value if role == "sce_AR"
scalar f37 = r(sum)
display "ce_AR = " %20.6f f37
* f38 = homes_AR; expected 1459799.0
quietly summarize value if role == "sh_AR"
scalar f38 = r(mean)
display "homes_AR = " %20.6f f38
* f39 = usd_home_AR; expected 42.34761086971562
scalar f39 = f35/f38
display "usd_home_AR = " %20.6f f39
* f40 = hi100_AR; expected 0.9336901861146637
scalar f40 = f36/f38*100
display "hi100_AR = " %20.6f f40
* f41 = ce100_AR; expected 0.7610636806848067
scalar f41 = f37/f38*100
display "ce100_AR = " %20.6f f41
* f42 = amt_AZ; expected 352389000.0
quietly summarize value if role == "samt_AZ"
scalar f42 = r(sum)
display "amt_AZ = " %20.6f f42
* f43 = hi_AZ; expected 53170.0
quietly summarize value if role == "shi_AZ"
scalar f43 = r(sum)
display "hi_AZ = " %20.6f f43
* f44 = ce_AZ; expected 58820.0
quietly summarize value if role == "sce_AZ"
scalar f44 = r(sum)
display "ce_AZ = " %20.6f f44
* f45 = homes_AZ; expected 3068554.0
quietly summarize value if role == "sh_AZ"
scalar f45 = r(mean)
display "homes_AZ = " %20.6f f45
* f46 = usd_home_AZ; expected 114.83878074167833
scalar f46 = f42/f45
display "usd_home_AZ = " %20.6f f46
* f47 = hi100_AZ; expected 1.7327379606159776
scalar f47 = f43/f45*100
display "hi100_AZ = " %20.6f f47
* f48 = ce100_AZ; expected 1.9168637736210605
scalar f48 = f44/f45*100
display "ce100_AZ = " %20.6f f48
* f49 = amt_CA; expected 2139942000.0
quietly summarize value if role == "samt_CA"
scalar f49 = r(sum)
display "amt_CA = " %20.6f f49
* f50 = hi_CA; expected 218470.0
quietly summarize value if role == "shi_CA"
scalar f50 = r(sum)
display "hi_CA = " %20.6f f50
* f51 = ce_CA; expected 315390.0
quietly summarize value if role == "sce_CA"
scalar f51 = r(sum)
display "ce_CA = " %20.6f f51
* f52 = homes_CA; expected 14063971.666666666
quietly summarize value if role == "sh_CA"
scalar f52 = r(mean)
display "homes_CA = " %20.6f f52
* f53 = usd_home_CA; expected 152.15772974514195
scalar f53 = f49/f52
display "usd_home_CA = " %20.6f f53
* f54 = hi100_CA; expected 1.5534018780612353
scalar f54 = f50/f52*100
display "hi100_CA = " %20.6f f54
* f55 = ce100_CA; expected 2.2425386475110223
scalar f55 = f51/f52*100
display "ce100_CA = " %20.6f f55
* f56 = amt_CO; expected 250704000.0
quietly summarize value if role == "samt_CO"
scalar f56 = r(sum)
display "amt_CO = " %20.6f f56
* f57 = hi_CO; expected 45000.0
quietly summarize value if role == "shi_CO"
scalar f57 = r(sum)
display "hi_CO = " %20.6f f57
* f58 = ce_CO; expected 35780.0
quietly summarize value if role == "sce_CO"
scalar f58 = r(sum)
display "ce_CO = " %20.6f f58
* f59 = homes_CO; expected 2517452.25
quietly summarize value if role == "sh_CO"
scalar f59 = r(mean)
display "homes_CO = " %20.6f f59
* f60 = usd_home_CO; expected 99.5863973189561
scalar f60 = f56/f59
display "usd_home_CO = " %20.6f f60
* f61 = hi100_CO; expected 1.787521491221929
scalar f61 = f57/f59*100
display "hi100_CO = " %20.6f f61
* f62 = ce100_CO; expected 1.4212781990204582
scalar f62 = f58/f59*100
display "ce100_CO = " %20.6f f62
* f63 = amt_CT; expected 149992000.0
quietly summarize value if role == "samt_CT"
scalar f63 = r(sum)
display "amt_CT = " %20.6f f63
* f64 = hi_CT; expected 46170.0
quietly summarize value if role == "shi_CT"
scalar f64 = r(sum)
display "hi_CT = " %20.6f f64
* f65 = ce_CT; expected 16070.0
quietly summarize value if role == "sce_CT"
scalar f65 = r(sum)
display "ce_CT = " %20.6f f65
* f66 = homes_CT; expected 1541895.1666666667
quietly summarize value if role == "sh_CT"
scalar f66 = r(mean)
display "homes_CT = " %20.6f f66
* f67 = usd_home_CT; expected 97.27768997697746
scalar f67 = f63/f66
display "usd_home_CT = " %20.6f f67
* f68 = hi100_CT; expected 2.9943669970645432
scalar f68 = f64/f66*100
display "hi100_CT = " %20.6f f68
* f69 = ce100_CT; expected 1.0422239038948928
scalar f69 = f65/f66*100
display "ce100_CT = " %20.6f f69
* f70 = amt_DC; expected 16890000.0
quietly summarize value if role == "samt_DC"
scalar f70 = r(sum)
display "amt_DC = " %20.6f f70
* f71 = hi_DC; expected 3990.0
quietly summarize value if role == "shi_DC"
scalar f71 = r(sum)
display "hi_DC = " %20.6f f71
* f72 = ce_DC; expected 2390.0
quietly summarize value if role == "sce_DC"
scalar f72 = r(sum)
display "ce_DC = " %20.6f f72
* f73 = homes_DC; expected 312981.4166666667
quietly summarize value if role == "sh_DC"
scalar f73 = r(mean)
display "homes_DC = " %20.6f f73
* f74 = usd_home_DC; expected 53.96486532613624
scalar f74 = f70/f73
display "usd_home_DC = " %20.6f f74
* f75 = hi100_DC; expected 1.2748360725357228
scalar f75 = f71/f73*100
display "hi100_DC = " %20.6f f75
* f76 = ce100_DC; expected 0.7636236123710219
scalar f76 = f72/f73*100
display "ce100_DC = " %20.6f f76
* f77 = amt_DE; expected 31558000.0
quietly summarize value if role == "samt_DE"
scalar f77 = r(sum)
display "amt_DE = " %20.6f f77
* f78 = hi_DE; expected 12030.0
quietly summarize value if role == "shi_DE"
scalar f78 = r(sum)
display "hi_DE = " %20.6f f78
* f79 = ce_DE; expected 4500.0
quietly summarize value if role == "sce_DE"
scalar f79 = r(sum)
display "ce_DE = " %20.6f f79
* f80 = homes_DE; expected 468354.6666666667
quietly summarize value if role == "sh_DE"
scalar f80 = r(mean)
display "homes_DE = " %20.6f f80
* f81 = usd_home_DE; expected 67.38056060079825
scalar f81 = f77/f80
display "usd_home_DE = " %20.6f f81
* f82 = hi100_DE; expected 2.568566271714313
scalar f82 = f78/f80*100
display "hi100_DE = " %20.6f f82
* f83 = ce100_DE; expected 0.9608103260776734
scalar f83 = f79/f80*100
display "ce100_DE = " %20.6f f83
* f84 = amt_FL; expected 1017073000.0
quietly summarize value if role == "samt_FL"
scalar f84 = r(sum)
display "amt_FL = " %20.6f f84
* f85 = hi_FL; expected 177070.0
quietly summarize value if role == "shi_FL"
scalar f85 = r(sum)
display "hi_FL = " %20.6f f85
* f86 = ce_FL; expected 198070.0
quietly summarize value if role == "sce_FL"
scalar f86 = r(sum)
display "ce_FL = " %20.6f f86
* f87 = homes_FL; expected 10222473.25
quietly summarize value if role == "sh_FL"
scalar f87 = r(mean)
display "homes_FL = " %20.6f f87
* f88 = usd_home_FL; expected 99.49382846269614
scalar f88 = f84/f87
display "usd_home_FL = " %20.6f f88
* f89 = hi100_FL; expected 1.7321639848751866
scalar f89 = f85/f87*100
display "hi100_FL = " %20.6f f89
* f90 = ce100_FL; expected 1.937593722732412
scalar f90 = f86/f87*100
display "ce100_FL = " %20.6f f90
* f91 = amt_GA; expected 181624000.0
quietly summarize value if role == "samt_GA"
scalar f91 = r(sum)
display "amt_GA = " %20.6f f91
* f92 = hi_GA; expected 66200.0
quietly summarize value if role == "shi_GA"
scalar f92 = r(sum)
display "hi_GA = " %20.6f f92
* f93 = ce_GA; expected 36450.0
quietly summarize value if role == "sce_GA"
scalar f93 = r(sum)
display "ce_GA = " %20.6f f93
* f94 = homes_GA; expected 4703793.0
quietly summarize value if role == "sh_GA"
scalar f94 = r(mean)
display "homes_GA = " %20.6f f94
* f95 = usd_home_GA; expected 38.61224335339587
scalar f95 = f91/f94
display "usd_home_GA = " %20.6f f95
* f96 = hi100_GA; expected 1.4073748568442532
scalar f96 = f92/f94*100
display "hi100_GA = " %20.6f f96
* f97 = ce100_GA; expected 0.7749065488213448
scalar f97 = f93/f94*100
display "ce100_GA = " %20.6f f97
* f98 = amt_HI; expected 93813000.0
quietly summarize value if role == "samt_HI"
scalar f98 = r(sum)
display "amt_HI = " %20.6f f98
* f99 = hi_HI; expected 3520.0
quietly summarize value if role == "shi_HI"
scalar f99 = r(sum)
display "hi_HI = " %20.6f f99
* f100 = ce_HI; expected 12350.0
quietly summarize value if role == "sce_HI"
scalar f100 = r(sum)
display "ce_HI = " %20.6f f100
* f101 = homes_HI; expected 446201.8333333333
quietly summarize value if role == "sh_HI"
scalar f101 = r(mean)
display "homes_HI = " %20.6f f101
* f102 = usd_home_HI; expected 210.2479035085393
scalar f102 = f98/f101
display "usd_home_HI = " %20.6f f102
* f103 = hi100_HI; expected 0.7888806672316826
scalar f103 = f99/f101*100
display "hi100_HI = " %20.6f f103
* f104 = ce100_HI; expected 2.7678057500884314
scalar f104 = f100/f101*100
display "ce100_HI = " %20.6f f104
* f105 = amt_IA; expected 66259000.0
quietly summarize value if role == "samt_IA"
scalar f105 = r(sum)
display "amt_IA = " %20.6f f105
* f106 = hi_IA; expected 28710.0
quietly summarize value if role == "shi_IA"
scalar f106 = r(sum)
display "hi_IA = " %20.6f f106
* f107 = ce_IA; expected 8030.0
quietly summarize value if role == "sce_IA"
scalar f107 = r(sum)
display "ce_IA = " %20.6f f107
* f108 = homes_IA; expected 1436033.5833333333
quietly summarize value if role == "sh_IA"
scalar f108 = r(mean)
display "homes_IA = " %20.6f f108
* f109 = usd_home_IA; expected 46.14028583245181
scalar f109 = f105/f108
display "usd_home_IA = " %20.6f f109
* f110 = hi100_IA; expected 1.999256865104652
scalar f110 = f106/f108*100
display "hi100_IA = " %20.6f f110
* f111 = ce100_IA; expected 0.55917912319019
scalar f111 = f107/f108*100
display "ce100_IA = " %20.6f f111
* f112 = amt_ID; expected 53527000.0
quietly summarize value if role == "samt_ID"
scalar f112 = r(sum)
display "amt_ID = " %20.6f f112
* f113 = hi_ID; expected 12600.0
quietly summarize value if role == "shi_ID"
scalar f113 = r(sum)
display "hi_ID = " %20.6f f113
* f114 = ce_ID; expected 8260.0
quietly summarize value if role == "sce_ID"
scalar f114 = r(sum)
display "ce_ID = " %20.6f f114
* f115 = homes_ID; expected 845894.8333333334
quietly summarize value if role == "sh_ID"
scalar f115 = r(mean)
display "homes_ID = " %20.6f f115
* f116 = usd_home_ID; expected 63.27855176638388
scalar f116 = f112/f115
display "usd_home_ID = " %20.6f f116
* f117 = hi100_ID; expected 1.4895468684148876
scalar f117 = f113/f115*100
display "hi100_ID = " %20.6f f117
* f118 = ce100_ID; expected 0.9764807248497596
scalar f118 = f114/f115*100
display "ce100_ID = " %20.6f f118
* f119 = amt_IL; expected 299443000.0
quietly summarize value if role == "samt_IL"
scalar f119 = r(sum)
display "amt_IL = " %20.6f f119
* f120 = hi_IL; expected 122330.0
quietly summarize value if role == "shi_IL"
scalar f120 = r(sum)
display "hi_IL = " %20.6f f120
* f121 = ce_IL; expected 38080.0
quietly summarize value if role == "sce_IL"
scalar f121 = r(sum)
display "ce_IL = " %20.6f f121
* f122 = homes_IL; expected 5394657.333333333
quietly summarize value if role == "sh_IL"
scalar f122 = r(mean)
display "homes_IL = " %20.6f f122
* f123 = usd_home_IL; expected 55.50732539576811
scalar f123 = f119/f122
display "usd_home_IL = " %20.6f f123
* f124 = hi100_IL; expected 2.2676139083779927
scalar f124 = f120/f122*100
display "hi100_IL = " %20.6f f124
* f125 = ce100_IL; expected 0.7058835741930349
scalar f125 = f121/f122*100
display "ce100_IL = " %20.6f f125
* f126 = amt_IN; expected 91339000.0
quietly summarize value if role == "samt_IN"
scalar f126 = r(sum)
display "amt_IN = " %20.6f f126
* f127 = hi_IN; expected 59950.0
quietly summarize value if role == "shi_IN"
scalar f127 = r(sum)
display "hi_IN = " %20.6f f127
* f128 = ce_IN; expected 11540.0
quietly summarize value if role == "sce_IN"
scalar f128 = r(sum)
display "ce_IN = " %20.6f f128
* f129 = homes_IN; expected 3018492.0
quietly summarize value if role == "sh_IN"
scalar f129 = r(mean)
display "homes_IN = " %20.6f f129
* f130 = usd_home_IN; expected 30.259811853071003
scalar f130 = f126/f129
display "usd_home_IN = " %20.6f f130
* f131 = hi100_IN; expected 1.9860910679902415
scalar f131 = f127/f129*100
display "hi100_IN = " %20.6f f131
* f132 = ce100_IN; expected 0.38231010716609487
scalar f132 = f128/f129*100
display "ce100_IN = " %20.6f f132
* f133 = amt_KS; expected 42906000.0
quietly summarize value if role == "samt_KS"
scalar f133 = r(sum)
display "amt_KS = " %20.6f f133
* f134 = hi_KS; expected 18850.0
quietly summarize value if role == "shi_KS"
scalar f134 = r(sum)
display "hi_KS = " %20.6f f134
* f135 = ce_KS; expected 5410.0
quietly summarize value if role == "sce_KS"
scalar f135 = r(sum)
display "ce_KS = " %20.6f f135
* f136 = homes_KS; expected 1306772.75
quietly summarize value if role == "sh_KS"
scalar f136 = r(mean)
display "homes_KS = " %20.6f f136
* f137 = usd_home_KS; expected 32.83355885711575
scalar f137 = f133/f136
display "usd_home_KS = " %20.6f f137
* f138 = hi100_KS; expected 1.4424849309109025
scalar f138 = f134/f136*100
display "hi100_KS = " %20.6f f138
* f139 = ce100_KS; expected 0.41399700139140494
scalar f139 = f135/f136*100
display "ce100_KS = " %20.6f f139
* f140 = amt_KY; expected 53715000.0
quietly summarize value if role == "samt_KY"
scalar f140 = r(sum)
display "amt_KY = " %20.6f f140
* f141 = hi_KY; expected 27030.0
quietly summarize value if role == "shi_KY"
scalar f141 = r(sum)
display "hi_KY = " %20.6f f141
* f142 = ce_KY; expected 6770.0
quietly summarize value if role == "sce_KY"
scalar f142 = r(sum)
display "ce_KY = " %20.6f f142
* f143 = homes_KY; expected 2057703.6666666667
quietly summarize value if role == "sh_KY"
scalar f143 = r(mean)
display "homes_KY = " %20.6f f143
* f144 = usd_home_KY; expected 26.104341878835484
scalar f144 = f140/f143
display "usd_home_KY = " %20.6f f144
* f145 = hi100_KY; expected 1.3136002252348935
scalar f145 = f141/f143*100
display "hi100_KY = " %20.6f f145
* f146 = ce100_KY; expected 0.3290075295908335
scalar f146 = f142/f143*100
display "ce100_KY = " %20.6f f146
* f147 = amt_LA; expected 63352000.0
quietly summarize value if role == "samt_LA"
scalar f147 = r(sum)
display "amt_LA = " %20.6f f147
* f148 = hi_LA; expected 18130.0
quietly summarize value if role == "shi_LA"
scalar f148 = r(sum)
display "hi_LA = " %20.6f f148
* f149 = ce_LA; expected 14080.0
quietly summarize value if role == "sce_LA"
scalar f149 = r(sum)
display "ce_LA = " %20.6f f149
* f150 = homes_LA; expected 2137197.75
quietly summarize value if role == "sh_LA"
scalar f150 = r(mean)
display "homes_LA = " %20.6f f150
* f151 = usd_home_LA; expected 29.642554134262962
scalar f151 = f147/f150
display "usd_home_LA = " %20.6f f151
* f152 = hi100_LA; expected 0.8483070881016976
scalar f152 = f148/f150*100
display "hi100_LA = " %20.6f f152
* f153 = ce100_LA; expected 0.658806607858351
scalar f153 = f149/f150*100
display "ce100_LA = " %20.6f f153
* f154 = amt_MA; expected 269840000.0
quietly summarize value if role == "samt_MA"
scalar f154 = r(sum)
display "amt_MA = " %20.6f f154
* f155 = hi_MA; expected 90120.0
quietly summarize value if role == "shi_MA"
scalar f155 = r(sum)
display "hi_MA = " %20.6f f155
* f156 = ce_MA; expected 28410.0
quietly summarize value if role == "sce_MA"
scalar f156 = r(sum)
display "ce_MA = " %20.6f f156
* f157 = homes_MA; expected 2886200.9166666665
quietly summarize value if role == "sh_MA"
scalar f157 = r(mean)
display "homes_MA = " %20.6f f157
* f158 = usd_home_MA; expected 93.49314472245537
scalar f158 = f154/f157
display "usd_home_MA = " %20.6f f158
* f159 = hi100_MA; expected 3.1224437453259997
scalar f159 = f155/f157*100
display "hi100_MA = " %20.6f f159
* f160 = ce100_MA; expected 0.9843389569985758
scalar f160 = f156/f157*100
display "ce100_MA = " %20.6f f160
* f161 = amt_MD; expected 177289000.0
quietly summarize value if role == "samt_MD"
scalar f161 = r(sum)
display "amt_MD = " %20.6f f161
* f162 = hi_MD; expected 59950.0
quietly summarize value if role == "shi_MD"
scalar f162 = r(sum)
display "hi_MD = " %20.6f f162
* f163 = ce_MD; expected 23950.0
quietly summarize value if role == "sce_MD"
scalar f163 = r(sum)
display "ce_MD = " %20.6f f163
* f164 = homes_MD; expected 2432422.25
quietly summarize value if role == "sh_MD"
scalar f164 = r(mean)
display "homes_MD = " %20.6f f164
* f165 = usd_home_MD; expected 72.88578288576336
scalar f165 = f161/f164
display "usd_home_MD = " %20.6f f165
* f166 = hi100_MD; expected 2.4646214282902568
scalar f166 = f162/f164*100
display "hi100_MD = " %20.6f f166
* f167 = ce100_MD; expected 0.9846152328198774
scalar f167 = f163/f164*100
display "ce100_MD = " %20.6f f167
* f168 = amt_ME; expected 55360000.0
quietly summarize value if role == "samt_ME"
scalar f168 = r(sum)
display "amt_ME = " %20.6f f168
* f169 = hi_ME; expected 21270.0
quietly summarize value if role == "shi_ME"
scalar f169 = r(sum)
display "hi_ME = " %20.6f f169
* f170 = ce_ME; expected 5700.0
quietly summarize value if role == "sce_ME"
scalar f170 = r(sum)
display "ce_ME = " %20.6f f170
* f171 = homes_ME; expected 731967.5
quietly summarize value if role == "sh_ME"
scalar f171 = r(mean)
display "homes_ME = " %20.6f f171
* f172 = usd_home_ME; expected 75.6317732686219
scalar f172 = f168/f171
display "usd_home_ME = " %20.6f f172
* f173 = hi100_ME; expected 2.905866722224689
scalar f173 = f169/f171*100
display "hi100_ME = " %20.6f f173
* f174 = ce100_ME; expected 0.778723099044698
scalar f174 = f170/f171*100
display "ce100_ME = " %20.6f f174
* f175 = amt_MI; expected 151930000.0
quietly summarize value if role == "samt_MI"
scalar f175 = r(sum)
display "amt_MI = " %20.6f f175
* f176 = hi_MI; expected 114730.0
quietly summarize value if role == "shi_MI"
scalar f176 = r(sum)
display "hi_MI = " %20.6f f176
* f177 = ce_MI; expected 16940.0
quietly summarize value if role == "sce_MI"
scalar f177 = r(sum)
display "ce_MI = " %20.6f f177
* f178 = homes_MI; expected 4496297.416666667
quietly summarize value if role == "sh_MI"
scalar f178 = r(mean)
display "homes_MI = " %20.6f f178
* f179 = usd_home_MI; expected 33.790024529256655
scalar f179 = f175/f178
display "usd_home_MI = " %20.6f f179
* f180 = hi100_MI; expected 2.5516550478783753
scalar f180 = f176/f178*100
display "hi100_MI = " %20.6f f180
* f181 = ce100_MI; expected 0.3767544365994917
scalar f181 = f177/f178*100
display "ce100_MI = " %20.6f f181
* f182 = amt_MN; expected 118567000.0
quietly summarize value if role == "samt_MN"
scalar f182 = r(sum)
display "amt_MN = " %20.6f f182
* f183 = hi_MN; expected 65260.0
quietly summarize value if role == "shi_MN"
scalar f183 = r(sum)
display "hi_MN = " %20.6f f183
* f184 = ce_MN; expected 10460.0
quietly summarize value if role == "sce_MN"
scalar f184 = r(sum)
display "ce_MN = " %20.6f f184
* f185 = homes_MN; expected 2551573.1666666665
quietly summarize value if role == "sh_MN"
scalar f185 = r(mean)
display "homes_MN = " %20.6f f185
* f186 = usd_home_MN; expected 46.468195209504415
scalar f186 = f182/f185
display "usd_home_MN = " %20.6f f186
* f187 = hi100_MN; expected 2.557637807629659
scalar f187 = f183/f185*100
display "hi100_MN = " %20.6f f187
* f188 = ce100_MN; expected 0.40994317296669075
scalar f188 = f184/f185*100
display "ce100_MN = " %20.6f f188
* f189 = amt_MO; expected 102295000.0
quietly summarize value if role == "samt_MO"
scalar f189 = r(sum)
display "amt_MO = " %20.6f f189
* f190 = hi_MO; expected 43700.0
quietly summarize value if role == "shi_MO"
scalar f190 = r(sum)
display "hi_MO = " %20.6f f190
* f191 = ce_MO; expected 13550.0
quietly summarize value if role == "sce_MO"
scalar f191 = r(sum)
display "ce_MO = " %20.6f f191
* f192 = homes_MO; expected 2906429.6666666665
quietly summarize value if role == "sh_MO"
scalar f192 = r(mean)
display "homes_MO = " %20.6f f192
* f193 = usd_home_MO; expected 35.19610371900737
scalar f193 = f189/f192
display "usd_home_MO = " %20.6f f193
* f194 = hi100_MO; expected 1.5035629625305458
scalar f194 = f190/f192*100
display "hi100_MO = " %20.6f f194
* f195 = ce100_MO; expected 0.46620773780981456
scalar f195 = f191/f192*100
display "ce100_MO = " %20.6f f195
* f196 = amt_MS; expected 36719000.0
quietly summarize value if role == "samt_MS"
scalar f196 = r(sum)
display "amt_MS = " %20.6f f196
* f197 = hi_MS; expected 14540.0
quietly summarize value if role == "shi_MS"
scalar f197 = r(sum)
display "hi_MS = " %20.6f f197
* f198 = ce_MS; expected 11010.0
quietly summarize value if role == "sce_MS"
scalar f198 = r(sum)
display "ce_MS = " %20.6f f198
* f199 = homes_MS; expected 1335277.0833333333
quietly summarize value if role == "sh_MS"
scalar f199 = r(mean)
display "homes_MS = " %20.6f f199
* f200 = usd_home_MS; expected 27.499161378802466
scalar f200 = f196/f199
display "usd_home_MS = " %20.6f f200
* f201 = hi100_MS; expected 1.088912569644565
scalar f201 = f197/f199*100
display "hi100_MS = " %20.6f f201
* f202 = ce100_MS; expected 0.8245479636717099
scalar f202 = f198/f199*100
display "ce100_MS = " %20.6f f202
* f203 = amt_MT; expected 28616000.0
quietly summarize value if role == "samt_MT"
scalar f203 = r(sum)
display "amt_MT = " %20.6f f203
* f204 = hi_MT; expected 9240.0
quietly summarize value if role == "shi_MT"
scalar f204 = r(sum)
display "hi_MT = " %20.6f f204
* f205 = ce_MT; expected 3440.0
quietly summarize value if role == "sce_MT"
scalar f205 = r(sum)
display "ce_MT = " %20.6f f205
* f206 = homes_MT; expected 549246.3333333334
quietly summarize value if role == "sh_MT"
scalar f206 = r(mean)
display "homes_MT = " %20.6f f206
* f207 = usd_home_MT; expected 52.100484360690615
scalar f207 = f203/f206
display "usd_home_MT = " %20.6f f207
* f208 = hi100_MT; expected 1.6823052680066441
scalar f208 = f204/f206*100
display "hi100_MT = " %20.6f f208
* f209 = ce100_MT; expected 0.6263127837600494
scalar f209 = f205/f206*100
display "ce100_MT = " %20.6f f209
* f210 = amt_NC; expected 205998000.0
quietly summarize value if role == "samt_NC"
scalar f210 = r(sum)
display "amt_NC = " %20.6f f210
* f211 = hi_NC; expected 70590.0
quietly summarize value if role == "shi_NC"
scalar f211 = r(sum)
display "hi_NC = " %20.6f f211
* f212 = ce_NC; expected 32910.0
quietly summarize value if role == "sce_NC"
scalar f212 = r(sum)
display "ce_NC = " %20.6f f212
* f213 = homes_NC; expected 4951377.333333333
quietly summarize value if role == "sh_NC"
scalar f213 = r(mean)
display "homes_NC = " %20.6f f213
* f214 = usd_home_NC; expected 41.604181247345856
scalar f214 = f210/f213
display "usd_home_NC = " %20.6f f214
* f215 = hi100_NC; expected 1.4256639162759561
scalar f215 = f211/f213*100
display "hi100_NC = " %20.6f f215
* f216 = ce100_NC; expected 0.6646635427771883
scalar f216 = f212/f213*100
display "ce100_NC = " %20.6f f216
* f217 = amt_ND; expected 6762000.0
quietly summarize value if role == "samt_ND"
scalar f217 = r(sum)
display "amt_ND = " %20.6f f217
* f218 = hi_ND; expected 5460.0
quietly summarize value if role == "shi_ND"
scalar f218 = r(sum)
display "hi_ND = " %20.6f f218
* f219 = ce_ND; expected 630.0
quietly summarize value if role == "sce_ND"
scalar f219 = r(sum)
display "ce_ND = " %20.6f f219
* f220 = homes_ND; expected 395002.25
quietly summarize value if role == "sh_ND"
scalar f220 = r(mean)
display "homes_ND = " %20.6f f220
* f221 = usd_home_ND; expected 17.118889829108568
scalar f221 = f217/f220
display "usd_home_ND = " %20.6f f221
* f222 = hi100_ND; expected 1.3822706073193254
scalar f222 = f218/f220*100
display "hi100_ND = " %20.6f f222
* f223 = ce100_ND; expected 0.1594927623829991
scalar f223 = f219/f220*100
display "ce100_ND = " %20.6f f223
* f224 = amt_NE; expected 26318000.0
quietly summarize value if role == "samt_NE"
scalar f224 = r(sum)
display "amt_NE = " %20.6f f224
* f225 = hi_NE; expected 15230.0
quietly summarize value if role == "shi_NE"
scalar f225 = r(sum)
display "hi_NE = " %20.6f f225
* f226 = ce_NE; expected 2960.0
quietly summarize value if role == "sce_NE"
scalar f226 = r(sum)
display "ce_NE = " %20.6f f226
* f227 = homes_NE; expected 893116.0833333334
quietly summarize value if role == "sh_NE"
scalar f227 = r(mean)
display "homes_NE = " %20.6f f227
* f228 = usd_home_NE; expected 29.467613999038758
scalar f228 = f224/f227
display "usd_home_NE = " %20.6f f228
* f229 = hi100_NE; expected 1.7052654502825453
scalar f229 = f225/f227*100
display "hi100_NE = " %20.6f f229
* f230 = ce100_NE; expected 0.3314238826550449
scalar f230 = f226/f227*100
display "ce100_NE = " %20.6f f230
* f231 = amt_NH; expected 70488000.0
quietly summarize value if role == "samt_NH"
scalar f231 = r(sum)
display "amt_NH = " %20.6f f231
* f232 = hi_NH; expected 20370.0
quietly summarize value if role == "shi_NH"
scalar f232 = r(sum)
display "hi_NH = " %20.6f f232
* f233 = ce_NH; expected 6590.0
quietly summarize value if role == "sce_NH"
scalar f233 = r(sum)
display "ce_NH = " %20.6f f233
* f234 = homes_NH; expected 647005.75
quietly summarize value if role == "sh_NH"
scalar f234 = r(mean)
display "homes_NH = " %20.6f f234
* f235 = usd_home_NH; expected 108.94493596077005
scalar f235 = f231/f234
display "usd_home_NH = " %20.6f f235
* f236 = hi100_NH; expected 3.148349145274211
scalar f236 = f232/f234*100
display "hi100_NH = " %20.6f f236
* f237 = ce100_NH; expected 1.018538088726414
scalar f237 = f233/f234*100
display "ce100_NH = " %20.6f f237
* f238 = amt_NJ; expected 238979000.0
quietly summarize value if role == "samt_NJ"
scalar f238 = r(sum)
display "amt_NJ = " %20.6f f238
* f239 = hi_NJ; expected 104140.0
quietly summarize value if role == "shi_NJ"
scalar f239 = r(sum)
display "hi_NJ = " %20.6f f239
* f240 = ce_NJ; expected 31220.0
quietly summarize value if role == "sce_NJ"
scalar f240 = r(sum)
display "ce_NJ = " %20.6f f240
* f241 = homes_NJ; expected 3702963.5
quietly summarize value if role == "sh_NJ"
scalar f241 = r(mean)
display "homes_NJ = " %20.6f f241
* f242 = usd_home_NJ; expected 64.53722808771947
scalar f242 = f238/f241
display "usd_home_NJ = " %20.6f f242
* f243 = hi100_NJ; expected 2.812342060622526
scalar f243 = f239/f241*100
display "hi100_NJ = " %20.6f f243
* f244 = ce100_NJ; expected 0.8431084994491574
scalar f244 = f240/f241*100
display "ce100_NJ = " %20.6f f244
* f245 = amt_NM; expected 82163000.0
quietly summarize value if role == "samt_NM"
scalar f245 = r(sum)
display "amt_NM = " %20.6f f245
* f246 = hi_NM; expected 12910.0
quietly summarize value if role == "shi_NM"
scalar f246 = r(sum)
display "hi_NM = " %20.6f f246
* f247 = ce_NM; expected 14750.0
quietly summarize value if role == "sce_NM"
scalar f247 = r(sum)
display "ce_NM = " %20.6f f247
* f248 = homes_NM; expected 928217.0
quietly summarize value if role == "sh_NM"
scalar f248 = r(mean)
display "homes_NM = " %20.6f f248
* f249 = usd_home_NM; expected 88.51701703373242
scalar f249 = f245/f248
display "usd_home_NM = " %20.6f f249
* f250 = hi100_NM; expected 1.390838564689076
scalar f250 = f246/f248*100
display "hi100_NM = " %20.6f f250
* f251 = ce100_NM; expected 1.589068073521601
scalar f251 = f247/f248*100
display "ce100_NM = " %20.6f f251
* f252 = amt_NV; expected 186019000.0
quietly summarize value if role == "samt_NV"
scalar f252 = r(sum)
display "amt_NV = " %20.6f f252
* f253 = hi_NV; expected 19420.0
quietly summarize value if role == "shi_NV"
scalar f253 = r(sum)
display "hi_NV = " %20.6f f253
* f254 = ce_NV; expected 32470.0
quietly summarize value if role == "sce_NV"
scalar f254 = r(sum)
display "ce_NV = " %20.6f f254
* f255 = homes_NV; expected 1288496.75
quietly summarize value if role == "sh_NV"
scalar f255 = r(mean)
display "homes_NV = " %20.6f f255
* f256 = usd_home_NV; expected 144.369009855865
scalar f256 = f252/f255
display "usd_home_NV = " %20.6f f256
* f257 = hi100_NV; expected 1.507182691768528
scalar f257 = f253/f255*100
display "hi100_NV = " %20.6f f257
* f258 = ce100_NV; expected 2.519990834280335
scalar f258 = f254/f255*100
display "ce100_NV = " %20.6f f258
* f259 = amt_NY; expected 439102000.0
quietly summarize value if role == "samt_NY"
scalar f259 = r(sum)
display "amt_NY = " %20.6f f259
* f260 = hi_NY; expected 167250.0
quietly summarize value if role == "shi_NY"
scalar f260 = r(sum)
display "hi_NY = " %20.6f f260
* f261 = ce_NY; expected 51330.0
quietly summarize value if role == "sce_NY"
scalar f261 = r(sum)
display "ce_NY = " %20.6f f261
* f262 = homes_NY; expected 7384437.333333333
quietly summarize value if role == "sh_NY"
scalar f262 = r(mean)
display "homes_NY = " %20.6f f262
* f263 = usd_home_NY; expected 59.463162889594116
scalar f263 = f259/f262
display "usd_home_NY = " %20.6f f263
* f264 = hi100_NY; expected 2.2648983592159944
scalar f264 = f260/f262*100
display "hi100_NY = " %20.6f f264
* f265 = ce100_NY; expected 0.6951105098867384
scalar f265 = f261/f262*100
display "ce100_NY = " %20.6f f265
* f266 = amt_OH; expected 168249000.0
quietly summarize value if role == "samt_OH"
scalar f266 = r(sum)
display "amt_OH = " %20.6f f266
* f267 = hi_OH; expected 103940.0
quietly summarize value if role == "shi_OH"
scalar f267 = r(sum)
display "hi_OH = " %20.6f f267
* f268 = ce_OH; expected 19190.0
quietly summarize value if role == "sce_OH"
scalar f268 = r(sum)
display "ce_OH = " %20.6f f268
* f269 = homes_OH; expected 5110807.416666667
quietly summarize value if role == "sh_OH"
scalar f269 = r(mean)
display "homes_OH = " %20.6f f269
* f270 = usd_home_OH; expected 32.92023867918195
scalar f270 = f266/f269
display "usd_home_OH = " %20.6f f270
* f271 = hi100_OH; expected 2.0337295367664425
scalar f271 = f267/f269*100
display "hi100_OH = " %20.6f f271
* f272 = ce100_OH; expected 0.37547883211995414
scalar f272 = f268/f269*100
display "ce100_OH = " %20.6f f272
* f273 = amt_OK; expected 63680000.0
quietly summarize value if role == "samt_OK"
scalar f273 = r(sum)
display "amt_OK = " %20.6f f273
* f274 = hi_OK; expected 15450.0
quietly summarize value if role == "shi_OK"
scalar f274 = r(sum)
display "hi_OK = " %20.6f f274
* f275 = ce_OK; expected 9890.0
quietly summarize value if role == "sce_OK"
scalar f275 = r(sum)
display "ce_OK = " %20.6f f275
* f276 = homes_OK; expected 1857147.25
quietly summarize value if role == "sh_OK"
scalar f276 = r(mean)
display "homes_OK = " %20.6f f276
* f277 = usd_home_OK; expected 34.289149662203684
scalar f277 = f273/f276
display "usd_home_OK = " %20.6f f277
* f278 = hi100_OK; expected 0.8319211091096842
scalar f278 = f274/f276*100
display "hi100_OK = " %20.6f f278
* f279 = ce100_OK; expected 0.5325372018831571
scalar f279 = f275/f276*100
display "ce100_OK = " %20.6f f279
* f280 = amt_OR; expected 127994000.0
quietly summarize value if role == "samt_OR"
scalar f280 = r(sum)
display "amt_OR = " %20.6f f280
* f281 = hi_OR; expected 29980.0
quietly summarize value if role == "shi_OR"
scalar f281 = r(sum)
display "hi_OR = " %20.6f f281
* f282 = ce_OR; expected 16320.0
quietly summarize value if role == "sce_OR"
scalar f282 = r(sum)
display "ce_OR = " %20.6f f282
* f283 = homes_OR; expected 1843683.8333333333
quietly summarize value if role == "sh_OR"
scalar f283 = r(mean)
display "homes_OR = " %20.6f f283
* f284 = usd_home_OR; expected 69.42296595864276
scalar f284 = f280/f283
display "usd_home_OR = " %20.6f f284
* f285 = hi100_OR; expected 1.6260922538869869
scalar f285 = f281/f283*100
display "hi100_OR = " %20.6f f285
* f286 = ce100_OR; expected 0.885184308987179
scalar f286 = f282/f283*100
display "ce100_OR = " %20.6f f286
* f287 = amt_PA; expected 301117000.0
quietly summarize value if role == "samt_PA"
scalar f287 = r(sum)
display "amt_PA = " %20.6f f287
* f288 = hi_PA; expected 146770.0
quietly summarize value if role == "shi_PA"
scalar f288 = r(sum)
display "hi_PA = " %20.6f f288
* f289 = ce_PA; expected 35820.0
quietly summarize value if role == "sce_PA"
scalar f289 = r(sum)
display "ce_PA = " %20.6f f289
* f290 = homes_PA; expected 5516153.0
quietly summarize value if role == "sh_PA"
scalar f290 = r(mean)
display "homes_PA = " %20.6f f290
* f291 = usd_home_PA; expected 54.58822480087119
scalar f291 = f287/f290
display "usd_home_PA = " %20.6f f291
* f292 = hi100_PA; expected 2.660731129103924
scalar f292 = f288/f290*100
display "hi100_PA = " %20.6f f292
* f293 = ce100_PA; expected 0.6493655995401143
scalar f293 = f289/f290*100
display "ce100_PA = " %20.6f f293
* f294 = amt_RI; expected 52282000.0
quietly summarize value if role == "samt_RI"
scalar f294 = r(sum)
display "amt_RI = " %20.6f f294
* f295 = hi_RI; expected 13760.0
quietly summarize value if role == "shi_RI"
scalar f295 = r(sum)
display "hi_RI = " %20.6f f295
* f296 = ce_RI; expected 6650.0
quietly summarize value if role == "sce_RI"
scalar f296 = r(sum)
display "ce_RI = " %20.6f f296
* f297 = homes_RI; expected 450190.4166666667
quietly summarize value if role == "sh_RI"
scalar f297 = r(mean)
display "homes_RI = " %20.6f f297
* f298 = usd_home_RI; expected 116.13308072417504
scalar f298 = f294/f297
display "usd_home_RI = " %20.6f f298
* f299 = hi100_RI; expected 3.056484432050512
scalar f299 = f295/f297*100
display "hi100_RI = " %20.6f f299
* f300 = ce100_RI; expected 1.477152723338365
scalar f300 = f296/f297*100
display "ce100_RI = " %20.6f f300
* f301 = amt_SC; expected 96095000.0
quietly summarize value if role == "samt_SC"
scalar f301 = r(sum)
display "amt_SC = " %20.6f f301
* f302 = hi_SC; expected 33030.0
quietly summarize value if role == "shi_SC"
scalar f302 = r(sum)
display "hi_SC = " %20.6f f302
* f303 = ce_SC; expected 16220.0
quietly summarize value if role == "sce_SC"
scalar f303 = r(sum)
display "ce_SC = " %20.6f f303
* f304 = homes_SC; expected 2518271.75
quietly summarize value if role == "sh_SC"
scalar f304 = r(mean)
display "homes_SC = " %20.6f f304
* f305 = usd_home_SC; expected 38.159106538045386
scalar f305 = f301/f304
display "usd_home_SC = " %20.6f f305
* f306 = hi100_SC; expected 1.3116138081602988
scalar f306 = f302/f304*100
display "hi100_SC = " %20.6f f306
* f307 = ce100_SC; expected 0.644092520991827
scalar f307 = f303/f304*100
display "ce100_SC = " %20.6f f307
* f308 = amt_SD; expected 10475000.0
quietly summarize value if role == "samt_SD"
scalar f308 = r(sum)
display "amt_SD = " %20.6f f308
* f309 = hi_SD; expected 6930.0
quietly summarize value if role == "shi_SD"
scalar f309 = r(sum)
display "hi_SD = " %20.6f f309
* f310 = ce_SD; expected 1110.0
quietly summarize value if role == "sce_SD"
scalar f310 = r(sum)
display "ce_SD = " %20.6f f310
* f311 = homes_SD; expected 426545.25
quietly summarize value if role == "sh_SD"
scalar f311 = r(mean)
display "homes_SD = " %20.6f f311
* f312 = usd_home_SD; expected 24.55776966218707
scalar f312 = f308/f311
display "usd_home_SD = " %20.6f f312
* f313 = hi100_SD; expected 1.6246810860043572
scalar f313 = f309/f311*100
display "hi100_SD = " %20.6f f313
* f314 = ce100_SD; expected 0.2602303038188797
scalar f314 = f310/f311*100
display "ce100_SD = " %20.6f f314
* f315 = amt_TN; expected 77122000.0
quietly summarize value if role == "samt_TN"
scalar f315 = r(sum)
display "amt_TN = " %20.6f f315
* f316 = hi_TN; expected 41950.0
quietly summarize value if role == "shi_TN"
scalar f316 = r(sum)
display "hi_TN = " %20.6f f316
* f317 = ce_TN; expected 12360.0
quietly summarize value if role == "sce_TN"
scalar f317 = r(sum)
display "ce_TN = " %20.6f f317
* f318 = homes_TN; expected 3106780.3333333335
quietly summarize value if role == "sh_TN"
scalar f318 = r(mean)
display "homes_TN = " %20.6f f318
* f319 = usd_home_TN; expected 24.823769859922507
scalar f319 = f315/f318
display "usd_home_TN = " %20.6f f319
* f320 = hi100_TN; expected 1.3502724846655287
scalar f320 = f316/f318*100
display "hi100_TN = " %20.6f f320
* f321 = ce100_TN; expected 0.3978395211076504
scalar f321 = f317/f318*100
display "ce100_TN = " %20.6f f321
* f322 = amt_TX; expected 1195455000.0
quietly summarize value if role == "samt_TX"
scalar f322 = r(sum)
display "amt_TX = " %20.6f f322
* f323 = hi_TX; expected 171020.0
quietly summarize value if role == "shi_TX"
scalar f323 = r(sum)
display "hi_TX = " %20.6f f323
* f324 = ce_TX; expected 217890.0
quietly summarize value if role == "sce_TX"
scalar f324 = r(sum)
display "ce_TX = " %20.6f f324
* f325 = homes_TX; expected 12257007.333333334
quietly summarize value if role == "sh_TX"
scalar f325 = r(mean)
display "homes_TX = " %20.6f f325
* f326 = usd_home_TX; expected 97.53237209452595
scalar f326 = f322/f325
display "usd_home_TX = " %20.6f f326
* f327 = hi100_TX; expected 1.395283492528437
scalar f327 = f323/f325*100
display "hi100_TX = " %20.6f f327
* f328 = ce100_TX; expected 1.7776769979360376
scalar f328 = f324/f325*100
display "ce100_TX = " %20.6f f328
* f329 = amt_UT; expected 105538000.0
quietly summarize value if role == "samt_UT"
scalar f329 = r(sum)
display "amt_UT = " %20.6f f329
* f330 = hi_UT; expected 22590.0
quietly summarize value if role == "shi_UT"
scalar f330 = r(sum)
display "hi_UT = " %20.6f f330
* f331 = ce_UT; expected 15760.0
quietly summarize value if role == "sce_UT"
scalar f331 = r(sum)
display "ce_UT = " %20.6f f331
* f332 = homes_UT; expected 1244066.25
quietly summarize value if role == "sh_UT"
scalar f332 = r(mean)
display "homes_UT = " %20.6f f332
* f333 = usd_home_UT; expected 84.83310273870062
scalar f333 = f329/f332
display "usd_home_UT = " %20.6f f333
* f334 = hi100_UT; expected 1.8158196960973743
scalar f334 = f330/f332*100
display "hi100_UT = " %20.6f f334
* f335 = ce100_UT; expected 1.2668135639882523
scalar f335 = f331/f332*100
display "ce100_UT = " %20.6f f335
* f336 = amt_VA; expected 256152000.0
quietly summarize value if role == "samt_VA"
scalar f336 = r(sum)
display "amt_VA = " %20.6f f336
* f337 = hi_VA; expected 75200.0
quietly summarize value if role == "shi_VA"
scalar f337 = r(sum)
display "hi_VA = " %20.6f f337
* f338 = ce_VA; expected 32530.0
quietly summarize value if role == "sce_VA"
scalar f338 = r(sum)
display "ce_VA = " %20.6f f338
* f339 = homes_VA; expected 3615935.4166666665
quietly summarize value if role == "sh_VA"
scalar f339 = r(mean)
display "homes_VA = " %20.6f f339
* f340 = usd_home_VA; expected 70.83976080417182
scalar f340 = f336/f339
display "usd_home_VA = " %20.6f f340
* f341 = hi100_VA; expected 2.079683161745261
scalar f341 = f337/f339*100
display "hi100_VA = " %20.6f f341
* f342 = ce100_VA; expected 0.8996288996219858
scalar f342 = f338/f339*100
display "ce100_VA = " %20.6f f342
* f343 = amt_VT; expected 28531000.0
quietly summarize value if role == "samt_VT"
scalar f343 = r(sum)
display "amt_VT = " %20.6f f343
* f344 = hi_VT; expected 9310.0
quietly summarize value if role == "shi_VT"
scalar f344 = r(sum)
display "hi_VT = " %20.6f f344
* f345 = ce_VT; expected 3290.0
quietly summarize value if role == "sce_VT"
scalar f345 = r(sum)
display "ce_VT = " %20.6f f345
* f346 = homes_VT; expected 322402.75
quietly summarize value if role == "sh_VT"
scalar f346 = r(mean)
display "homes_VT = " %20.6f f346
* f347 = usd_home_VT; expected 88.49490272648109
scalar f347 = f343/f346
display "usd_home_VT = " %20.6f f347
* f348 = hi100_VT; expected 2.887692490216042
scalar f348 = f344/f346*100
display "hi100_VT = " %20.6f f348
* f349 = ce100_VT; expected 1.020462759700406
scalar f349 = f345/f346*100
display "ce100_VT = " %20.6f f349
* f350 = amt_WA; expected 207820000.0
quietly summarize value if role == "samt_WA"
scalar f350 = r(sum)
display "amt_WA = " %20.6f f350
* f351 = hi_WA; expected 59010.0
quietly summarize value if role == "shi_WA"
scalar f351 = r(sum)
display "hi_WA = " %20.6f f351
* f352 = ce_WA; expected 23200.0
quietly summarize value if role == "sce_WA"
scalar f352 = r(sum)
display "ce_WA = " %20.6f f352
* f353 = homes_WA; expected 3319833.5
quietly summarize value if role == "sh_WA"
scalar f353 = r(mean)
display "homes_WA = " %20.6f f353
* f354 = usd_home_WA; expected 62.599524946055276
scalar f354 = f350/f353
display "usd_home_WA = " %20.6f f354
* f355 = hi100_WA; expected 1.777498781188876
scalar f355 = f351/f353*100
display "hi100_WA = " %20.6f f355
* f356 = ce100_WA; expected 0.6988302274797817
scalar f356 = f352/f353*100
display "ce100_WA = " %20.6f f356
* f357 = amt_WI; expected 102019000.0
quietly summarize value if role == "samt_WI"
scalar f357 = r(sum)
display "amt_WI = " %20.6f f357
* f358 = hi_WI; expected 71360.0
quietly summarize value if role == "shi_WI"
scalar f358 = r(sum)
display "hi_WI = " %20.6f f358
* f359 = ce_WI; expected 9220.0
quietly summarize value if role == "sce_WI"
scalar f359 = r(sum)
display "ce_WI = " %20.6f f359
* f360 = homes_WI; expected 2813575.8333333335
quietly summarize value if role == "sh_WI"
scalar f360 = r(mean)
display "homes_WI = " %20.6f f360
* f361 = usd_home_WI; expected 36.25955227200499
scalar f361 = f357/f360
display "usd_home_WI = " %20.6f f361
* f362 = hi100_WI; expected 2.5362742725671454
scalar f362 = f358/f360*100
display "hi100_WI = " %20.6f f362
* f363 = ce100_WI; expected 0.3276968721001833
scalar f363 = f359/f360*100
display "ce100_WI = " %20.6f f363
* f364 = amt_WV; expected 17107000.0
quietly summarize value if role == "samt_WV"
scalar f364 = r(sum)
display "amt_WV = " %20.6f f364
* f365 = hi_WV; expected 8400.0
quietly summarize value if role == "shi_WV"
scalar f365 = r(sum)
display "hi_WV = " %20.6f f365
* f366 = ce_WV; expected 1920.0
quietly summarize value if role == "sce_WV"
scalar f366 = r(sum)
display "ce_WV = " %20.6f f366
* f367 = homes_WV; expected 864766.9166666666
quietly summarize value if role == "sh_WV"
scalar f367 = r(mean)
display "homes_WV = " %20.6f f367
* f368 = usd_home_WV; expected 19.782209136700903
scalar f368 = f364/f367
display "usd_home_WV = " %20.6f f368
* f369 = hi100_WV; expected 0.9713600090506085
scalar f369 = f365/f367*100
display "hi100_WV = " %20.6f f369
* f370 = ce100_WV; expected 0.22202514492585335
scalar f370 = f366/f367*100
display "ce100_WV = " %20.6f f370
* f371 = amt_WY; expected 9475000.0
quietly summarize value if role == "samt_WY"
scalar f371 = r(sum)
display "amt_WY = " %20.6f f371
* f372 = hi_WY; expected 3720.0
quietly summarize value if role == "shi_WY"
scalar f372 = r(sum)
display "hi_WY = " %20.6f f372
* f373 = ce_WY; expected 1150.0
quietly summarize value if role == "sce_WY"
scalar f373 = r(sum)
display "ce_WY = " %20.6f f373
* f374 = homes_WY; expected 283727.3333333333
quietly summarize value if role == "sh_WY"
scalar f374 = r(mean)
display "homes_WY = " %20.6f f374
* f375 = usd_home_WY; expected 33.39473814060918
scalar f375 = f371/f374
display "usd_home_WY = " %20.6f f375
* f376 = hi100_WY; expected 1.3111179512724658
scalar f376 = f372/f374*100
display "hi100_WY = " %20.6f f376
* f377 = ce100_WY; expected 0.40531872149552034
scalar f377 = f373/f374*100
display "ce100_WY = " %20.6f f377
* f378 = homes_US; expected 141282618.08333334
quietly summarize value if role == "sh_US"
scalar f378 = r(mean)
display "homes_US = " %20.6f f378
* f379 = usd_per_return_hi_2023; expected 889.6272310065414
scalar f379 = f1/f2
display "usd_per_return_hi_2023 = " %20.6f f379
* f380 = usd_per_return_ce_2023; expected 5131.716956152311
scalar f380 = f3/f4
display "usd_per_return_ce_2023 = " %20.6f f380
* f381 = usd_per_return_2022; expected 2479.2082005800776
scalar f381 = f12/f20
display "usd_per_return_2022 = " %20.6f f381
