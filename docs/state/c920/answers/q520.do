* Reprint the figures of question q520 of chain 920 from q520.csv (Stata; not run here).
* How many new permits to drill for oil and gas did the government approve on federal land this year, against earlier years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q520.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = apds_fy2025; expected 5740.0
quietly summarize value if role == "fy2025"
scalar f1 = r(sum)
display "apds_fy2025 = " %20.6f f1
* f2 = apds_fy2024; expected 3322.0
quietly summarize value if role == "fy2024"
scalar f2 = r(sum)
display "apds_fy2024 = " %20.6f f2
* f3 = apds_fy2015; expected 3508.0
quietly summarize value if role == "fy2015"
scalar f3 = r(sum)
display "apds_fy2015 = " %20.6f f3
* f4 = change_25_24; expected 72.78747742323901
scalar f4 = (f1/f2-1)*100
display "change_25_24 = " %20.6f f4
* f5 = yr_apds_fy2001; expected 3439.0
quietly summarize value if role == "fy2001"
scalar f5 = r(sum)
display "yr_apds_fy2001 = " %20.6f f5
* f6 = yr_spud_fy2001; expected 3448.0
quietly summarize value if role == "spud_fy2001"
scalar f6 = r(sum)
display "yr_spud_fy2001 = " %20.6f f6
* f7 = yr_apds_fy2002; expected 3372.0
quietly summarize value if role == "fy2002"
scalar f7 = r(sum)
display "yr_apds_fy2002 = " %20.6f f7
* f8 = yr_spud_fy2002; expected 2871.0
quietly summarize value if role == "spud_fy2002"
scalar f8 = r(sum)
display "yr_spud_fy2002 = " %20.6f f8
* f9 = yr_apds_fy2003; expected 3802.0
quietly summarize value if role == "fy2003"
scalar f9 = r(sum)
display "yr_apds_fy2003 = " %20.6f f9
* f10 = yr_spud_fy2003; expected 2957.0
quietly summarize value if role == "spud_fy2003"
scalar f10 = r(sum)
display "yr_spud_fy2003 = " %20.6f f10
* f11 = yr_apds_fy2004; expected 6052.0
quietly summarize value if role == "fy2004"
scalar f11 = r(sum)
display "yr_apds_fy2004 = " %20.6f f11
* f12 = yr_spud_fy2004; expected 2702.0
quietly summarize value if role == "spud_fy2004"
scalar f12 = r(sum)
display "yr_spud_fy2004 = " %20.6f f12
* f13 = yr_apds_fy2005; expected 4579.0
quietly summarize value if role == "fy2005"
scalar f13 = r(sum)
display "yr_apds_fy2005 = " %20.6f f13
* f14 = yr_spud_fy2005; expected 1742.0
quietly summarize value if role == "spud_fy2005"
scalar f14 = r(sum)
display "yr_spud_fy2005 = " %20.6f f14
* f15 = yr_apds_fy2006; expected 6738.0
quietly summarize value if role == "fy2006"
scalar f15 = r(sum)
display "yr_apds_fy2006 = " %20.6f f15
* f16 = yr_spud_fy2006; expected 4708.0
quietly summarize value if role == "spud_fy2006"
scalar f16 = r(sum)
display "yr_spud_fy2006 = " %20.6f f16
* f17 = yr_apds_fy2007; expected 7124.0
quietly summarize value if role == "fy2007"
scalar f17 = r(sum)
display "yr_apds_fy2007 = " %20.6f f17
* f18 = yr_spud_fy2007; expected 5343.0
quietly summarize value if role == "spud_fy2007"
scalar f18 = r(sum)
display "yr_spud_fy2007 = " %20.6f f18
* f19 = yr_apds_fy2008; expected 6617.0
quietly summarize value if role == "fy2008"
scalar f19 = r(sum)
display "yr_apds_fy2008 = " %20.6f f19
* f20 = yr_spud_fy2008; expected 5044.0
quietly summarize value if role == "spud_fy2008"
scalar f20 = r(sum)
display "yr_spud_fy2008 = " %20.6f f20
* f21 = yr_apds_fy2009; expected 4487.0
quietly summarize value if role == "fy2009"
scalar f21 = r(sum)
display "yr_apds_fy2009 = " %20.6f f21
* f22 = yr_spud_fy2009; expected 3267.0
quietly summarize value if role == "spud_fy2009"
scalar f22 = r(sum)
display "yr_spud_fy2009 = " %20.6f f22
* f23 = yr_apds_fy2010; expected 4090.0
quietly summarize value if role == "fy2010"
scalar f23 = r(sum)
display "yr_apds_fy2010 = " %20.6f f23
* f24 = yr_spud_fy2010; expected 3166.0
quietly summarize value if role == "spud_fy2010"
scalar f24 = r(sum)
display "yr_spud_fy2010 = " %20.6f f24
* f25 = yr_apds_fy2011; expected 4244.0
quietly summarize value if role == "fy2011"
scalar f25 = r(sum)
display "yr_apds_fy2011 = " %20.6f f25
* f26 = yr_spud_fy2011; expected 3260.0
quietly summarize value if role == "spud_fy2011"
scalar f26 = r(sum)
display "yr_spud_fy2011 = " %20.6f f26
* f27 = yr_apds_fy2012; expected 4256.0
quietly summarize value if role == "fy2012"
scalar f27 = r(sum)
display "yr_apds_fy2012 = " %20.6f f27
* f28 = yr_spud_fy2012; expected 3022.0
quietly summarize value if role == "spud_fy2012"
scalar f28 = r(sum)
display "yr_spud_fy2012 = " %20.6f f28
* f29 = yr_apds_fy2013; expected 3770.0
quietly summarize value if role == "fy2013"
scalar f29 = r(sum)
display "yr_apds_fy2013 = " %20.6f f29
* f30 = yr_spud_fy2013; expected 2413.0
quietly summarize value if role == "spud_fy2013"
scalar f30 = r(sum)
display "yr_spud_fy2013 = " %20.6f f30
* f31 = yr_apds_fy2014; expected 3769.0
quietly summarize value if role == "fy2014"
scalar f31 = r(sum)
display "yr_apds_fy2014 = " %20.6f f31
* f32 = yr_spud_fy2014; expected 2544.0
quietly summarize value if role == "spud_fy2014"
scalar f32 = r(sum)
display "yr_spud_fy2014 = " %20.6f f32
* f33 = yr_apds_fy2015; expected 3508.0
quietly summarize value if role == "fy2015"
scalar f33 = r(sum)
display "yr_apds_fy2015 = " %20.6f f33
* f34 = yr_spud_fy2015; expected 1621.0
quietly summarize value if role == "spud_fy2015"
scalar f34 = r(sum)
display "yr_spud_fy2015 = " %20.6f f34
* f35 = yr_apds_fy2016; expected 2184.0
quietly summarize value if role == "fy2016"
scalar f35 = r(sum)
display "yr_apds_fy2016 = " %20.6f f35
* f36 = yr_spud_fy2016; expected 847.0
quietly summarize value if role == "spud_fy2016"
scalar f36 = r(sum)
display "yr_spud_fy2016 = " %20.6f f36
* f37 = yr_apds_fy2017; expected 2486.0
quietly summarize value if role == "fy2017"
scalar f37 = r(sum)
display "yr_apds_fy2017 = " %20.6f f37
* f38 = yr_spud_fy2017; expected 1428.0
quietly summarize value if role == "spud_fy2017"
scalar f38 = r(sum)
display "yr_spud_fy2017 = " %20.6f f38
* f39 = yr_apds_fy2018; expected 3388.0
quietly summarize value if role == "fy2018"
scalar f39 = r(sum)
display "yr_apds_fy2018 = " %20.6f f39
* f40 = yr_spud_fy2018; expected 1919.0
quietly summarize value if role == "spud_fy2018"
scalar f40 = r(sum)
display "yr_spud_fy2018 = " %20.6f f40
* f41 = yr_apds_fy2019; expected 3181.0
quietly summarize value if role == "fy2019"
scalar f41 = r(sum)
display "yr_apds_fy2019 = " %20.6f f41
* f42 = yr_spud_fy2019; expected 1995.0
quietly summarize value if role == "spud_fy2019"
scalar f42 = r(sum)
display "yr_spud_fy2019 = " %20.6f f42
* f43 = yr_apds_fy2020; expected 4226.0
quietly summarize value if role == "fy2020"
scalar f43 = r(sum)
display "yr_apds_fy2020 = " %20.6f f43
* f44 = yr_spud_fy2020; expected 1486.0
quietly summarize value if role == "spud_fy2020"
scalar f44 = r(sum)
display "yr_spud_fy2020 = " %20.6f f44
* f45 = yr_apds_fy2021; expected 4914.0
quietly summarize value if role == "fy2021"
scalar f45 = r(sum)
display "yr_apds_fy2021 = " %20.6f f45
* f46 = yr_spud_fy2021; expected 1630.0
quietly summarize value if role == "spud_fy2021"
scalar f46 = r(sum)
display "yr_spud_fy2021 = " %20.6f f46
* f47 = yr_apds_fy2022; expected 2852.0
quietly summarize value if role == "fy2022"
scalar f47 = r(sum)
display "yr_apds_fy2022 = " %20.6f f47
* f48 = yr_spud_fy2022; expected 2063.0
quietly summarize value if role == "spud_fy2022"
scalar f48 = r(sum)
display "yr_spud_fy2022 = " %20.6f f48
* f49 = yr_apds_fy2023; expected 3519.0
quietly summarize value if role == "fy2023"
scalar f49 = r(sum)
display "yr_apds_fy2023 = " %20.6f f49
* f50 = yr_spud_fy2023; expected 2106.0
quietly summarize value if role == "spud_fy2023"
scalar f50 = r(sum)
display "yr_spud_fy2023 = " %20.6f f50
* f51 = yr_apds_fy2024; expected 3322.0
quietly summarize value if role == "fy2024"
scalar f51 = r(sum)
display "yr_apds_fy2024 = " %20.6f f51
* f52 = yr_spud_fy2024; expected 2383.0
quietly summarize value if role == "spud_fy2024"
scalar f52 = r(sum)
display "yr_spud_fy2024 = " %20.6f f52
* f53 = yr_apds_fy2025; expected 5740.0
quietly summarize value if role == "fy2025"
scalar f53 = r(sum)
display "yr_apds_fy2025 = " %20.6f f53
* f54 = yr_spud_fy2025; expected 2358.0
quietly summarize value if role == "spud_fy2025"
scalar f54 = r(sum)
display "yr_spud_fy2025 = " %20.6f f54
* f55 = st_apds_ak_fy2024; expected 12.0
quietly summarize value if role == "st_ak_fy2024"
assert r(N) == 1
scalar f55 = r(mean)
display "st_apds_ak_fy2024 = " %20.6f f55
* f56 = st_apds_ak_fy2025; expected 6.0
quietly summarize value if role == "st_ak_fy2025"
assert r(N) == 1
scalar f56 = r(mean)
display "st_apds_ak_fy2025 = " %20.6f f56
* f57 = st_apds_al_fy2024; expected 0.0
quietly summarize value if role == "st_al_fy2024"
assert r(N) == 1
scalar f57 = r(mean)
display "st_apds_al_fy2024 = " %20.6f f57
* f58 = st_apds_al_fy2025; expected 0.0
quietly summarize value if role == "st_al_fy2025"
assert r(N) == 1
scalar f58 = r(mean)
display "st_apds_al_fy2025 = " %20.6f f58
* f59 = st_apds_ar_fy2024; expected 4.0
quietly summarize value if role == "st_ar_fy2024"
assert r(N) == 1
scalar f59 = r(mean)
display "st_apds_ar_fy2024 = " %20.6f f59
* f60 = st_apds_ar_fy2025; expected 1.0
quietly summarize value if role == "st_ar_fy2025"
assert r(N) == 1
scalar f60 = r(mean)
display "st_apds_ar_fy2025 = " %20.6f f60
* f61 = st_apds_az_fy2024; expected 0.0
quietly summarize value if role == "st_az_fy2024"
assert r(N) == 1
scalar f61 = r(mean)
display "st_apds_az_fy2024 = " %20.6f f61
* f62 = st_apds_az_fy2025; expected 0.0
quietly summarize value if role == "st_az_fy2025"
assert r(N) == 1
scalar f62 = r(mean)
display "st_apds_az_fy2025 = " %20.6f f62
* f63 = st_apds_ca_fy2024; expected 4.0
quietly summarize value if role == "st_ca_fy2024"
assert r(N) == 1
scalar f63 = r(mean)
display "st_apds_ca_fy2024 = " %20.6f f63
* f64 = st_apds_ca_fy2025; expected 80.0
quietly summarize value if role == "st_ca_fy2025"
assert r(N) == 1
scalar f64 = r(mean)
display "st_apds_ca_fy2025 = " %20.6f f64
* f65 = st_apds_co_fy2024; expected 130.0
quietly summarize value if role == "st_co_fy2024"
assert r(N) == 1
scalar f65 = r(mean)
display "st_apds_co_fy2024 = " %20.6f f65
* f66 = st_apds_co_fy2025; expected 179.0
quietly summarize value if role == "st_co_fy2025"
assert r(N) == 1
scalar f66 = r(mean)
display "st_apds_co_fy2025 = " %20.6f f66
* f67 = st_apds_ct_fy2024; expected 0.0
quietly summarize value if role == "st_ct_fy2024"
assert r(N) == 1
scalar f67 = r(mean)
display "st_apds_ct_fy2024 = " %20.6f f67
* f68 = st_apds_ct_fy2025; expected 0.0
quietly summarize value if role == "st_ct_fy2025"
assert r(N) == 1
scalar f68 = r(mean)
display "st_apds_ct_fy2025 = " %20.6f f68
* f69 = st_apds_de_fy2024; expected 0.0
quietly summarize value if role == "st_de_fy2024"
assert r(N) == 1
scalar f69 = r(mean)
display "st_apds_de_fy2024 = " %20.6f f69
* f70 = st_apds_de_fy2025; expected 0.0
quietly summarize value if role == "st_de_fy2025"
assert r(N) == 1
scalar f70 = r(mean)
display "st_apds_de_fy2025 = " %20.6f f70
* f71 = st_apds_fl_fy2024; expected 0.0
quietly summarize value if role == "st_fl_fy2024"
assert r(N) == 1
scalar f71 = r(mean)
display "st_apds_fl_fy2024 = " %20.6f f71
* f72 = st_apds_fl_fy2025; expected 0.0
quietly summarize value if role == "st_fl_fy2025"
assert r(N) == 1
scalar f72 = r(mean)
display "st_apds_fl_fy2025 = " %20.6f f72
* f73 = st_apds_ga_fy2024; expected 0.0
quietly summarize value if role == "st_ga_fy2024"
assert r(N) == 1
scalar f73 = r(mean)
display "st_apds_ga_fy2024 = " %20.6f f73
* f74 = st_apds_ga_fy2025; expected 0.0
quietly summarize value if role == "st_ga_fy2025"
assert r(N) == 1
scalar f74 = r(mean)
display "st_apds_ga_fy2025 = " %20.6f f74
* f75 = st_apds_hi_fy2024; expected 0.0
quietly summarize value if role == "st_hi_fy2024"
assert r(N) == 1
scalar f75 = r(mean)
display "st_apds_hi_fy2024 = " %20.6f f75
* f76 = st_apds_hi_fy2025; expected 0.0
quietly summarize value if role == "st_hi_fy2025"
assert r(N) == 1
scalar f76 = r(mean)
display "st_apds_hi_fy2025 = " %20.6f f76
* f77 = st_apds_ia_fy2024; expected 0.0
quietly summarize value if role == "st_ia_fy2024"
assert r(N) == 1
scalar f77 = r(mean)
display "st_apds_ia_fy2024 = " %20.6f f77
* f78 = st_apds_ia_fy2025; expected 0.0
quietly summarize value if role == "st_ia_fy2025"
assert r(N) == 1
scalar f78 = r(mean)
display "st_apds_ia_fy2025 = " %20.6f f78
* f79 = st_apds_id_fy2024; expected 0.0
quietly summarize value if role == "st_id_fy2024"
assert r(N) == 1
scalar f79 = r(mean)
display "st_apds_id_fy2024 = " %20.6f f79
* f80 = st_apds_id_fy2025; expected 0.0
quietly summarize value if role == "st_id_fy2025"
assert r(N) == 1
scalar f80 = r(mean)
display "st_apds_id_fy2025 = " %20.6f f80
* f81 = st_apds_il_fy2024; expected 0.0
quietly summarize value if role == "st_il_fy2024"
assert r(N) == 1
scalar f81 = r(mean)
display "st_apds_il_fy2024 = " %20.6f f81
* f82 = st_apds_il_fy2025; expected 0.0
quietly summarize value if role == "st_il_fy2025"
assert r(N) == 1
scalar f82 = r(mean)
display "st_apds_il_fy2025 = " %20.6f f82
* f83 = st_apds_in_fy2024; expected 0.0
quietly summarize value if role == "st_in_fy2024"
assert r(N) == 1
scalar f83 = r(mean)
display "st_apds_in_fy2024 = " %20.6f f83
* f84 = st_apds_in_fy2025; expected 0.0
quietly summarize value if role == "st_in_fy2025"
assert r(N) == 1
scalar f84 = r(mean)
display "st_apds_in_fy2025 = " %20.6f f84
* f85 = st_apds_ks_fy2024; expected 1.0
quietly summarize value if role == "st_ks_fy2024"
assert r(N) == 1
scalar f85 = r(mean)
display "st_apds_ks_fy2024 = " %20.6f f85
* f86 = st_apds_ks_fy2025; expected 0.0
quietly summarize value if role == "st_ks_fy2025"
assert r(N) == 1
scalar f86 = r(mean)
display "st_apds_ks_fy2025 = " %20.6f f86
* f87 = st_apds_ky_fy2024; expected 0.0
quietly summarize value if role == "st_ky_fy2024"
assert r(N) == 1
scalar f87 = r(mean)
display "st_apds_ky_fy2024 = " %20.6f f87
* f88 = st_apds_ky_fy2025; expected 0.0
quietly summarize value if role == "st_ky_fy2025"
assert r(N) == 1
scalar f88 = r(mean)
display "st_apds_ky_fy2025 = " %20.6f f88
* f89 = st_apds_la_fy2024; expected 15.0
quietly summarize value if role == "st_la_fy2024"
assert r(N) == 1
scalar f89 = r(mean)
display "st_apds_la_fy2024 = " %20.6f f89
* f90 = st_apds_la_fy2025; expected 8.0
quietly summarize value if role == "st_la_fy2025"
assert r(N) == 1
scalar f90 = r(mean)
display "st_apds_la_fy2025 = " %20.6f f90
* f91 = st_apds_ma_fy2024; expected 0.0
quietly summarize value if role == "st_ma_fy2024"
assert r(N) == 1
scalar f91 = r(mean)
display "st_apds_ma_fy2024 = " %20.6f f91
* f92 = st_apds_ma_fy2025; expected 0.0
quietly summarize value if role == "st_ma_fy2025"
assert r(N) == 1
scalar f92 = r(mean)
display "st_apds_ma_fy2025 = " %20.6f f92
* f93 = st_apds_md_fy2024; expected 0.0
quietly summarize value if role == "st_md_fy2024"
assert r(N) == 1
scalar f93 = r(mean)
display "st_apds_md_fy2024 = " %20.6f f93
* f94 = st_apds_md_fy2025; expected 0.0
quietly summarize value if role == "st_md_fy2025"
assert r(N) == 1
scalar f94 = r(mean)
display "st_apds_md_fy2025 = " %20.6f f94
* f95 = st_apds_me_fy2024; expected 0.0
quietly summarize value if role == "st_me_fy2024"
assert r(N) == 1
scalar f95 = r(mean)
display "st_apds_me_fy2024 = " %20.6f f95
* f96 = st_apds_me_fy2025; expected 0.0
quietly summarize value if role == "st_me_fy2025"
assert r(N) == 1
scalar f96 = r(mean)
display "st_apds_me_fy2025 = " %20.6f f96
* f97 = st_apds_mi_fy2024; expected 0.0
quietly summarize value if role == "st_mi_fy2024"
assert r(N) == 1
scalar f97 = r(mean)
display "st_apds_mi_fy2024 = " %20.6f f97
* f98 = st_apds_mi_fy2025; expected 0.0
quietly summarize value if role == "st_mi_fy2025"
assert r(N) == 1
scalar f98 = r(mean)
display "st_apds_mi_fy2025 = " %20.6f f98
* f99 = st_apds_mn_fy2024; expected 0.0
quietly summarize value if role == "st_mn_fy2024"
assert r(N) == 1
scalar f99 = r(mean)
display "st_apds_mn_fy2024 = " %20.6f f99
* f100 = st_apds_mn_fy2025; expected 0.0
quietly summarize value if role == "st_mn_fy2025"
assert r(N) == 1
scalar f100 = r(mean)
display "st_apds_mn_fy2025 = " %20.6f f100
* f101 = st_apds_mo_fy2024; expected 0.0
quietly summarize value if role == "st_mo_fy2024"
assert r(N) == 1
scalar f101 = r(mean)
display "st_apds_mo_fy2024 = " %20.6f f101
* f102 = st_apds_mo_fy2025; expected 0.0
quietly summarize value if role == "st_mo_fy2025"
assert r(N) == 1
scalar f102 = r(mean)
display "st_apds_mo_fy2025 = " %20.6f f102
* f103 = st_apds_ms_fy2024; expected 2.0
quietly summarize value if role == "st_ms_fy2024"
assert r(N) == 1
scalar f103 = r(mean)
display "st_apds_ms_fy2024 = " %20.6f f103
* f104 = st_apds_ms_fy2025; expected 0.0
quietly summarize value if role == "st_ms_fy2025"
assert r(N) == 1
scalar f104 = r(mean)
display "st_apds_ms_fy2025 = " %20.6f f104
* f105 = st_apds_mt_fy2024; expected 6.0
quietly summarize value if role == "st_mt_fy2024"
assert r(N) == 1
scalar f105 = r(mean)
display "st_apds_mt_fy2024 = " %20.6f f105
* f106 = st_apds_mt_fy2025; expected 8.0
quietly summarize value if role == "st_mt_fy2025"
assert r(N) == 1
scalar f106 = r(mean)
display "st_apds_mt_fy2025 = " %20.6f f106
* f107 = st_apds_nc_fy2024; expected 0.0
quietly summarize value if role == "st_nc_fy2024"
assert r(N) == 1
scalar f107 = r(mean)
display "st_apds_nc_fy2024 = " %20.6f f107
* f108 = st_apds_nc_fy2025; expected 0.0
quietly summarize value if role == "st_nc_fy2025"
assert r(N) == 1
scalar f108 = r(mean)
display "st_apds_nc_fy2025 = " %20.6f f108
* f109 = st_apds_nd_fy2024; expected 110.0
quietly summarize value if role == "st_nd_fy2024"
assert r(N) == 1
scalar f109 = r(mean)
display "st_apds_nd_fy2024 = " %20.6f f109
* f110 = st_apds_nd_fy2025; expected 196.0
quietly summarize value if role == "st_nd_fy2025"
assert r(N) == 1
scalar f110 = r(mean)
display "st_apds_nd_fy2025 = " %20.6f f110
* f111 = st_apds_ne_fy2024; expected 0.0
quietly summarize value if role == "st_ne_fy2024"
assert r(N) == 1
scalar f111 = r(mean)
display "st_apds_ne_fy2024 = " %20.6f f111
* f112 = st_apds_ne_fy2025; expected 0.0
quietly summarize value if role == "st_ne_fy2025"
assert r(N) == 1
scalar f112 = r(mean)
display "st_apds_ne_fy2025 = " %20.6f f112
* f113 = st_apds_nh_fy2024; expected 0.0
quietly summarize value if role == "st_nh_fy2024"
assert r(N) == 1
scalar f113 = r(mean)
display "st_apds_nh_fy2024 = " %20.6f f113
* f114 = st_apds_nh_fy2025; expected 0.0
quietly summarize value if role == "st_nh_fy2025"
assert r(N) == 1
scalar f114 = r(mean)
display "st_apds_nh_fy2025 = " %20.6f f114
* f115 = st_apds_nj_fy2024; expected 0.0
quietly summarize value if role == "st_nj_fy2024"
assert r(N) == 1
scalar f115 = r(mean)
display "st_apds_nj_fy2024 = " %20.6f f115
* f116 = st_apds_nj_fy2025; expected 0.0
quietly summarize value if role == "st_nj_fy2025"
assert r(N) == 1
scalar f116 = r(mean)
display "st_apds_nj_fy2025 = " %20.6f f116
* f117 = st_apds_nm_fy2024; expected 2241.0
quietly summarize value if role == "st_nm_fy2024"
assert r(N) == 1
scalar f117 = r(mean)
display "st_apds_nm_fy2024 = " %20.6f f117
* f118 = st_apds_nm_fy2025; expected 4327.0
quietly summarize value if role == "st_nm_fy2025"
assert r(N) == 1
scalar f118 = r(mean)
display "st_apds_nm_fy2025 = " %20.6f f118
* f119 = st_apds_nv_fy2024; expected 0.0
quietly summarize value if role == "st_nv_fy2024"
assert r(N) == 1
scalar f119 = r(mean)
display "st_apds_nv_fy2024 = " %20.6f f119
* f120 = st_apds_nv_fy2025; expected 1.0
quietly summarize value if role == "st_nv_fy2025"
assert r(N) == 1
scalar f120 = r(mean)
display "st_apds_nv_fy2025 = " %20.6f f120
* f121 = st_apds_ny_fy2024; expected 0.0
quietly summarize value if role == "st_ny_fy2024"
assert r(N) == 1
scalar f121 = r(mean)
display "st_apds_ny_fy2024 = " %20.6f f121
* f122 = st_apds_ny_fy2025; expected 0.0
quietly summarize value if role == "st_ny_fy2025"
assert r(N) == 1
scalar f122 = r(mean)
display "st_apds_ny_fy2025 = " %20.6f f122
* f123 = st_apds_oh_fy2024; expected 0.0
quietly summarize value if role == "st_oh_fy2024"
assert r(N) == 1
scalar f123 = r(mean)
display "st_apds_oh_fy2024 = " %20.6f f123
* f124 = st_apds_oh_fy2025; expected 0.0
quietly summarize value if role == "st_oh_fy2025"
assert r(N) == 1
scalar f124 = r(mean)
display "st_apds_oh_fy2025 = " %20.6f f124
* f125 = st_apds_ok_fy2024; expected 9.0
quietly summarize value if role == "st_ok_fy2024"
assert r(N) == 1
scalar f125 = r(mean)
display "st_apds_ok_fy2024 = " %20.6f f125
* f126 = st_apds_ok_fy2025; expected 20.0
quietly summarize value if role == "st_ok_fy2025"
assert r(N) == 1
scalar f126 = r(mean)
display "st_apds_ok_fy2025 = " %20.6f f126
* f127 = st_apds_or_fy2024; expected 0.0
quietly summarize value if role == "st_or_fy2024"
assert r(N) == 1
scalar f127 = r(mean)
display "st_apds_or_fy2024 = " %20.6f f127
* f128 = st_apds_or_fy2025; expected 0.0
quietly summarize value if role == "st_or_fy2025"
assert r(N) == 1
scalar f128 = r(mean)
display "st_apds_or_fy2025 = " %20.6f f128
* f129 = st_apds_pa_fy2024; expected 0.0
quietly summarize value if role == "st_pa_fy2024"
assert r(N) == 1
scalar f129 = r(mean)
display "st_apds_pa_fy2024 = " %20.6f f129
* f130 = st_apds_pa_fy2025; expected 0.0
quietly summarize value if role == "st_pa_fy2025"
assert r(N) == 1
scalar f130 = r(mean)
display "st_apds_pa_fy2025 = " %20.6f f130
* f131 = st_apds_ri_fy2024; expected 0.0
quietly summarize value if role == "st_ri_fy2024"
assert r(N) == 1
scalar f131 = r(mean)
display "st_apds_ri_fy2024 = " %20.6f f131
* f132 = st_apds_ri_fy2025; expected 0.0
quietly summarize value if role == "st_ri_fy2025"
assert r(N) == 1
scalar f132 = r(mean)
display "st_apds_ri_fy2025 = " %20.6f f132
* f133 = st_apds_sc_fy2024; expected 0.0
quietly summarize value if role == "st_sc_fy2024"
assert r(N) == 1
scalar f133 = r(mean)
display "st_apds_sc_fy2024 = " %20.6f f133
* f134 = st_apds_sc_fy2025; expected 0.0
quietly summarize value if role == "st_sc_fy2025"
assert r(N) == 1
scalar f134 = r(mean)
display "st_apds_sc_fy2025 = " %20.6f f134
* f135 = st_apds_sd_fy2024; expected 1.0
quietly summarize value if role == "st_sd_fy2024"
assert r(N) == 1
scalar f135 = r(mean)
display "st_apds_sd_fy2024 = " %20.6f f135
* f136 = st_apds_sd_fy2025; expected 0.0
quietly summarize value if role == "st_sd_fy2025"
assert r(N) == 1
scalar f136 = r(mean)
display "st_apds_sd_fy2025 = " %20.6f f136
* f137 = st_apds_tn_fy2024; expected 0.0
quietly summarize value if role == "st_tn_fy2024"
assert r(N) == 1
scalar f137 = r(mean)
display "st_apds_tn_fy2024 = " %20.6f f137
* f138 = st_apds_tn_fy2025; expected 0.0
quietly summarize value if role == "st_tn_fy2025"
assert r(N) == 1
scalar f138 = r(mean)
display "st_apds_tn_fy2025 = " %20.6f f138
* f139 = st_apds_tx_fy2024; expected 3.0
quietly summarize value if role == "st_tx_fy2024"
assert r(N) == 1
scalar f139 = r(mean)
display "st_apds_tx_fy2024 = " %20.6f f139
* f140 = st_apds_tx_fy2025; expected 26.0
quietly summarize value if role == "st_tx_fy2025"
assert r(N) == 1
scalar f140 = r(mean)
display "st_apds_tx_fy2025 = " %20.6f f140
* f141 = st_apds_ut_fy2024; expected 162.0
quietly summarize value if role == "st_ut_fy2024"
assert r(N) == 1
scalar f141 = r(mean)
display "st_apds_ut_fy2024 = " %20.6f f141
* f142 = st_apds_ut_fy2025; expected 203.0
quietly summarize value if role == "st_ut_fy2025"
assert r(N) == 1
scalar f142 = r(mean)
display "st_apds_ut_fy2025 = " %20.6f f142
* f143 = st_apds_va_fy2024; expected 0.0
quietly summarize value if role == "st_va_fy2024"
assert r(N) == 1
scalar f143 = r(mean)
display "st_apds_va_fy2024 = " %20.6f f143
* f144 = st_apds_va_fy2025; expected 0.0
quietly summarize value if role == "st_va_fy2025"
assert r(N) == 1
scalar f144 = r(mean)
display "st_apds_va_fy2025 = " %20.6f f144
* f145 = st_apds_vt_fy2024; expected 0.0
quietly summarize value if role == "st_vt_fy2024"
assert r(N) == 1
scalar f145 = r(mean)
display "st_apds_vt_fy2024 = " %20.6f f145
* f146 = st_apds_vt_fy2025; expected 0.0
quietly summarize value if role == "st_vt_fy2025"
assert r(N) == 1
scalar f146 = r(mean)
display "st_apds_vt_fy2025 = " %20.6f f146
* f147 = st_apds_wa_fy2024; expected 0.0
quietly summarize value if role == "st_wa_fy2024"
assert r(N) == 1
scalar f147 = r(mean)
display "st_apds_wa_fy2024 = " %20.6f f147
* f148 = st_apds_wa_fy2025; expected 0.0
quietly summarize value if role == "st_wa_fy2025"
assert r(N) == 1
scalar f148 = r(mean)
display "st_apds_wa_fy2025 = " %20.6f f148
* f149 = st_apds_wi_fy2024; expected 0.0
quietly summarize value if role == "st_wi_fy2024"
assert r(N) == 1
scalar f149 = r(mean)
display "st_apds_wi_fy2024 = " %20.6f f149
* f150 = st_apds_wi_fy2025; expected 0.0
quietly summarize value if role == "st_wi_fy2025"
assert r(N) == 1
scalar f150 = r(mean)
display "st_apds_wi_fy2025 = " %20.6f f150
* f151 = st_apds_wv_fy2024; expected 0.0
quietly summarize value if role == "st_wv_fy2024"
assert r(N) == 1
scalar f151 = r(mean)
display "st_apds_wv_fy2024 = " %20.6f f151
* f152 = st_apds_wv_fy2025; expected 0.0
quietly summarize value if role == "st_wv_fy2025"
assert r(N) == 1
scalar f152 = r(mean)
display "st_apds_wv_fy2025 = " %20.6f f152
* f153 = st_apds_wy_fy2024; expected 622.0
quietly summarize value if role == "st_wy_fy2024"
assert r(N) == 1
scalar f153 = r(mean)
display "st_apds_wy_fy2024 = " %20.6f f153
* f154 = st_apds_wy_fy2025; expected 685.0
quietly summarize value if role == "st_wy_fy2025"
assert r(N) == 1
scalar f154 = r(mean)
display "st_apds_wy_fy2025 = " %20.6f f154
