* Reprint the figures of question q43 of chain 920 from q43.csv (Stata; not run here).
* Is there a part of the country where a cold day now uses more electricity than the hottest summer day?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q43.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = AECI_winter_max_mw; expected 5538.0
quietly summarize value if role == "AECI_w"
assert r(N) == 1
scalar f1 = r(mean)
display "AECI_winter_max_mw = " %20.6f f1
* f2 = AECI_summer_max_mw; expected 4830.0
quietly summarize value if role == "AECI_s"
assert r(N) == 1
scalar f2 = r(mean)
display "AECI_summer_max_mw = " %20.6f f2
* f3 = AECI_winter_vs_summer_pct; expected 14.658385093167702
scalar f3 = (f1/f2-1)*100
display "AECI_winter_vs_summer_pct = " %20.6f f3
* f4 = AVA_winter_max_mw; expected 2101.0
quietly summarize value if role == "AVA_w"
assert r(N) == 1
scalar f4 = r(mean)
display "AVA_winter_max_mw = " %20.6f f4
* f5 = AVA_summer_max_mw; expected 2280.0
quietly summarize value if role == "AVA_s"
assert r(N) == 1
scalar f5 = r(mean)
display "AVA_summer_max_mw = " %20.6f f5
* f6 = AVA_winter_vs_summer_pct; expected -7.850877192982453
scalar f6 = (f4/f5-1)*100
display "AVA_winter_vs_summer_pct = " %20.6f f6
* f7 = AZPS_winter_max_mw; expected 5126.0
quietly summarize value if role == "AZPS_w"
assert r(N) == 1
scalar f7 = r(mean)
display "AZPS_winter_max_mw = " %20.6f f7
* f8 = AZPS_summer_max_mw; expected 8982.0
quietly summarize value if role == "AZPS_s"
assert r(N) == 1
scalar f8 = r(mean)
display "AZPS_summer_max_mw = " %20.6f f8
* f9 = AZPS_winter_vs_summer_pct; expected -42.93030505455355
scalar f9 = (f7/f8-1)*100
display "AZPS_winter_vs_summer_pct = " %20.6f f9
* f10 = BANC_winter_max_mw; expected 2689.0
quietly summarize value if role == "BANC_w"
assert r(N) == 1
scalar f10 = r(mean)
display "BANC_winter_max_mw = " %20.6f f10
* f11 = BANC_summer_max_mw; expected 4412.0
quietly summarize value if role == "BANC_s"
assert r(N) == 1
scalar f11 = r(mean)
display "BANC_summer_max_mw = " %20.6f f11
* f12 = BANC_winter_vs_summer_pct; expected -39.05258386219401
scalar f12 = (f10/f11-1)*100
display "BANC_winter_vs_summer_pct = " %20.6f f12
* f13 = BPAT_winter_max_mw; expected 10365.0
quietly summarize value if role == "BPAT_w"
assert r(N) == 1
scalar f13 = r(mean)
display "BPAT_winter_max_mw = " %20.6f f13
* f14 = BPAT_summer_max_mw; expected 9677.0
quietly summarize value if role == "BPAT_s"
assert r(N) == 1
scalar f14 = r(mean)
display "BPAT_summer_max_mw = " %20.6f f14
* f15 = BPAT_winter_vs_summer_pct; expected 7.109641417794776
scalar f15 = (f13/f14-1)*100
display "BPAT_winter_vs_summer_pct = " %20.6f f15
* f16 = CHPD_winter_max_mw; expected 424.0
quietly summarize value if role == "CHPD_w"
assert r(N) == 1
scalar f16 = r(mean)
display "CHPD_winter_max_mw = " %20.6f f16
* f17 = CHPD_summer_max_mw; expected 291.0
quietly summarize value if role == "CHPD_s"
assert r(N) == 1
scalar f17 = r(mean)
display "CHPD_summer_max_mw = " %20.6f f17
* f18 = CHPD_winter_vs_summer_pct; expected 45.704467353951884
scalar f18 = (f16/f17-1)*100
display "CHPD_winter_vs_summer_pct = " %20.6f f18
* f19 = CISO_winter_max_mw; expected 30792.0
quietly summarize value if role == "CISO_w"
assert r(N) == 1
scalar f19 = r(mean)
display "CISO_winter_max_mw = " %20.6f f19
* f20 = CISO_summer_max_mw; expected 49959.0
quietly summarize value if role == "CISO_s"
assert r(N) == 1
scalar f20 = r(mean)
display "CISO_summer_max_mw = " %20.6f f20
* f21 = CISO_winter_vs_summer_pct; expected -38.36545967693509
scalar f21 = (f19/f20-1)*100
display "CISO_winter_vs_summer_pct = " %20.6f f21
* f22 = CPLE_winter_max_mw; expected 14329.0
quietly summarize value if role == "CPLE_w"
assert r(N) == 1
scalar f22 = r(mean)
display "CPLE_winter_max_mw = " %20.6f f22
* f23 = CPLE_summer_max_mw; expected 12878.0
quietly summarize value if role == "CPLE_s"
assert r(N) == 1
scalar f23 = r(mean)
display "CPLE_summer_max_mw = " %20.6f f23
* f24 = CPLE_winter_vs_summer_pct; expected 11.2672775275664
scalar f24 = (f22/f23-1)*100
display "CPLE_winter_vs_summer_pct = " %20.6f f24
* f25 = CPLW_winter_max_mw; expected 1261.0
quietly summarize value if role == "CPLW_w"
assert r(N) == 1
scalar f25 = r(mean)
display "CPLW_winter_max_mw = " %20.6f f25
* f26 = CPLW_summer_max_mw; expected 884.0
quietly summarize value if role == "CPLW_s"
assert r(N) == 1
scalar f26 = r(mean)
display "CPLW_summer_max_mw = " %20.6f f26
* f27 = CPLW_winter_vs_summer_pct; expected 42.64705882352941
scalar f27 = (f25/f26-1)*100
display "CPLW_winter_vs_summer_pct = " %20.6f f27
* f28 = DOPD_winter_max_mw; expected 432.0
quietly summarize value if role == "DOPD_w"
assert r(N) == 1
scalar f28 = r(mean)
display "DOPD_winter_max_mw = " %20.6f f28
* f29 = DOPD_summer_max_mw; expected 384.0
quietly summarize value if role == "DOPD_s"
assert r(N) == 1
scalar f29 = r(mean)
display "DOPD_summer_max_mw = " %20.6f f29
* f30 = DOPD_winter_vs_summer_pct; expected 12.5
scalar f30 = (f28/f29-1)*100
display "DOPD_winter_vs_summer_pct = " %20.6f f30
* f31 = DUK_winter_max_mw; expected 22186.0
quietly summarize value if role == "DUK_w"
assert r(N) == 1
scalar f31 = r(mean)
display "DUK_winter_max_mw = " %20.6f f31
* f32 = DUK_summer_max_mw; expected 22348.0
quietly summarize value if role == "DUK_s"
assert r(N) == 1
scalar f32 = r(mean)
display "DUK_summer_max_mw = " %20.6f f32
* f33 = DUK_winter_vs_summer_pct; expected -0.7248970825129764
scalar f33 = (f31/f32-1)*100
display "DUK_winter_vs_summer_pct = " %20.6f f33
* f34 = EPE_winter_max_mw; expected 1165.0
quietly summarize value if role == "EPE_w"
assert r(N) == 1
scalar f34 = r(mean)
display "EPE_winter_max_mw = " %20.6f f34
* f35 = EPE_summer_max_mw; expected 2541.0
quietly summarize value if role == "EPE_s"
assert r(N) == 1
scalar f35 = r(mean)
display "EPE_summer_max_mw = " %20.6f f35
* f36 = EPE_winter_vs_summer_pct; expected -54.15190869736324
scalar f36 = (f34/f35-1)*100
display "EPE_winter_vs_summer_pct = " %20.6f f36
* f37 = ERCO_winter_max_mw; expected 75599.0
quietly summarize value if role == "ERCO_w"
assert r(N) == 1
scalar f37 = r(mean)
display "ERCO_winter_max_mw = " %20.6f f37
* f38 = ERCO_summer_max_mw; expected 91075.0
quietly summarize value if role == "ERCO_s"
assert r(N) == 1
scalar f38 = r(mean)
display "ERCO_summer_max_mw = " %20.6f f38
* f39 = ERCO_winter_vs_summer_pct; expected -16.992588525940157
scalar f39 = (f37/f38-1)*100
display "ERCO_winter_vs_summer_pct = " %20.6f f39
* f40 = FMPP_winter_max_mw; expected 3723.0
quietly summarize value if role == "FMPP_w"
assert r(N) == 1
scalar f40 = r(mean)
display "FMPP_winter_max_mw = " %20.6f f40
* f41 = FMPP_summer_max_mw; expected 3742.0
quietly summarize value if role == "FMPP_s"
assert r(N) == 1
scalar f41 = r(mean)
display "FMPP_summer_max_mw = " %20.6f f41
* f42 = FMPP_winter_vs_summer_pct; expected -0.5077498663816127
scalar f42 = (f40/f41-1)*100
display "FMPP_winter_vs_summer_pct = " %20.6f f42
* f43 = FPC_winter_max_mw; expected 13012.0
quietly summarize value if role == "FPC_w"
assert r(N) == 1
scalar f43 = r(mean)
display "FPC_winter_max_mw = " %20.6f f43
* f44 = FPC_summer_max_mw; expected 12586.0
quietly summarize value if role == "FPC_s"
assert r(N) == 1
scalar f44 = r(mean)
display "FPC_summer_max_mw = " %20.6f f44
* f45 = FPC_winter_vs_summer_pct; expected 3.3847131733672375
scalar f45 = (f43/f44-1)*100
display "FPC_winter_vs_summer_pct = " %20.6f f45
* f46 = FPL_winter_max_mw; expected 26647.0
quietly summarize value if role == "FPL_w"
assert r(N) == 1
scalar f46 = r(mean)
display "FPL_winter_max_mw = " %20.6f f46
* f47 = FPL_summer_max_mw; expected 29959.0
quietly summarize value if role == "FPL_s"
assert r(N) == 1
scalar f47 = r(mean)
display "FPL_summer_max_mw = " %20.6f f47
* f48 = FPL_winter_vs_summer_pct; expected -11.055108648486268
scalar f48 = (f46/f47-1)*100
display "FPL_winter_vs_summer_pct = " %20.6f f48
* f49 = GCPD_winter_max_mw; expected 884.0
quietly summarize value if role == "GCPD_w"
assert r(N) == 1
scalar f49 = r(mean)
display "GCPD_winter_max_mw = " %20.6f f49
* f50 = GCPD_summer_max_mw; expected 1020.0
quietly summarize value if role == "GCPD_s"
assert r(N) == 1
scalar f50 = r(mean)
display "GCPD_summer_max_mw = " %20.6f f50
* f51 = GCPD_winter_vs_summer_pct; expected -13.33333333333333
scalar f51 = (f49/f50-1)*100
display "GCPD_winter_vs_summer_pct = " %20.6f f51
* f52 = GVL_winter_max_mw; expected 443.0
quietly summarize value if role == "GVL_w"
assert r(N) == 1
scalar f52 = r(mean)
display "GVL_winter_max_mw = " %20.6f f52
* f53 = GVL_summer_max_mw; expected 486.0
quietly summarize value if role == "GVL_s"
assert r(N) == 1
scalar f53 = r(mean)
display "GVL_summer_max_mw = " %20.6f f53
* f54 = GVL_winter_vs_summer_pct; expected -8.847736625514402
scalar f54 = (f52/f53-1)*100
display "GVL_winter_vs_summer_pct = " %20.6f f54
* f55 = HST_winter_max_mw; expected 98.0
quietly summarize value if role == "HST_w"
assert r(N) == 1
scalar f55 = r(mean)
display "HST_winter_max_mw = " %20.6f f55
* f56 = HST_summer_max_mw; expected 137.0
quietly summarize value if role == "HST_s"
assert r(N) == 1
scalar f56 = r(mean)
display "HST_summer_max_mw = " %20.6f f56
* f57 = HST_winter_vs_summer_pct; expected -28.467153284671532
scalar f57 = (f55/f56-1)*100
display "HST_winter_vs_summer_pct = " %20.6f f57
* f58 = IID_winter_max_mw; expected 601.0
quietly summarize value if role == "IID_w"
assert r(N) == 1
scalar f58 = r(mean)
display "IID_winter_max_mw = " %20.6f f58
* f59 = IID_summer_max_mw; expected 1126.0
quietly summarize value if role == "IID_s"
assert r(N) == 1
scalar f59 = r(mean)
display "IID_summer_max_mw = " %20.6f f59
* f60 = IID_winter_vs_summer_pct; expected -46.62522202486679
scalar f60 = (f58/f59-1)*100
display "IID_winter_vs_summer_pct = " %20.6f f60
* f61 = IPCO_winter_max_mw; expected 2699.0
quietly summarize value if role == "IPCO_w"
assert r(N) == 1
scalar f61 = r(mean)
display "IPCO_winter_max_mw = " %20.6f f61
* f62 = IPCO_summer_max_mw; expected 4121.0
quietly summarize value if role == "IPCO_s"
assert r(N) == 1
scalar f62 = r(mean)
display "IPCO_summer_max_mw = " %20.6f f62
* f63 = IPCO_winter_vs_summer_pct; expected -34.50618781849065
scalar f63 = (f61/f62-1)*100
display "IPCO_winter_vs_summer_pct = " %20.6f f63
* f64 = ISNE_winter_max_mw; expected 20279.0
quietly summarize value if role == "ISNE_w"
assert r(N) == 1
scalar f64 = r(mean)
display "ISNE_winter_max_mw = " %20.6f f64
* f65 = ISNE_summer_max_mw; expected 25289.0
quietly summarize value if role == "ISNE_s"
assert r(N) == 1
scalar f65 = r(mean)
display "ISNE_summer_max_mw = " %20.6f f65
* f66 = ISNE_winter_vs_summer_pct; expected -19.810985013246864
scalar f66 = (f64/f65-1)*100
display "ISNE_winter_vs_summer_pct = " %20.6f f66
* f67 = JEA_winter_max_mw; expected 3079.0
quietly summarize value if role == "JEA_w"
assert r(N) == 1
scalar f67 = r(mean)
display "JEA_winter_max_mw = " %20.6f f67
* f68 = JEA_summer_max_mw; expected 2861.0
quietly summarize value if role == "JEA_s"
assert r(N) == 1
scalar f68 = r(mean)
display "JEA_summer_max_mw = " %20.6f f68
* f69 = JEA_winter_vs_summer_pct; expected 7.61971338692764
scalar f69 = (f67/f68-1)*100
display "JEA_winter_vs_summer_pct = " %20.6f f69
* f70 = LDWP_winter_max_mw; expected 3984.0
quietly summarize value if role == "LDWP_w"
assert r(N) == 1
scalar f70 = r(mean)
display "LDWP_winter_max_mw = " %20.6f f70
* f71 = LDWP_summer_max_mw; expected 6331.0
quietly summarize value if role == "LDWP_s"
assert r(N) == 1
scalar f71 = r(mean)
display "LDWP_summer_max_mw = " %20.6f f71
* f72 = LDWP_winter_vs_summer_pct; expected -37.071552677302165
scalar f72 = (f70/f71-1)*100
display "LDWP_winter_vs_summer_pct = " %20.6f f72
* f73 = LGEE_winter_max_mw; expected 7211.0
quietly summarize value if role == "LGEE_w"
assert r(N) == 1
scalar f73 = r(mean)
display "LGEE_winter_max_mw = " %20.6f f73
* f74 = LGEE_summer_max_mw; expected 7581.0
quietly summarize value if role == "LGEE_s"
assert r(N) == 1
scalar f74 = r(mean)
display "LGEE_summer_max_mw = " %20.6f f74
* f75 = LGEE_winter_vs_summer_pct; expected -4.880622609154461
scalar f75 = (f73/f74-1)*100
display "LGEE_winter_vs_summer_pct = " %20.6f f75
* f76 = MISO_winter_max_mw; expected 101013.0
quietly summarize value if role == "MISO_w"
assert r(N) == 1
scalar f76 = r(mean)
display "MISO_winter_max_mw = " %20.6f f76
* f77 = MISO_summer_max_mw; expected 121514.0
quietly summarize value if role == "MISO_s"
assert r(N) == 1
scalar f77 = r(mean)
display "MISO_summer_max_mw = " %20.6f f77
* f78 = MISO_winter_vs_summer_pct; expected -16.87130700989187
scalar f78 = (f76/f77-1)*100
display "MISO_winter_vs_summer_pct = " %20.6f f78
* f79 = NEVP_winter_max_mw; expected 4941.0
quietly summarize value if role == "NEVP_w"
assert r(N) == 1
scalar f79 = r(mean)
display "NEVP_winter_max_mw = " %20.6f f79
* f80 = NEVP_summer_max_mw; expected 9806.0
quietly summarize value if role == "NEVP_s"
assert r(N) == 1
scalar f80 = r(mean)
display "NEVP_summer_max_mw = " %20.6f f80
* f81 = NEVP_winter_vs_summer_pct; expected -49.6124821537834
scalar f81 = (f79/f80-1)*100
display "NEVP_winter_vs_summer_pct = " %20.6f f81
* f82 = NWMT_winter_max_mw; expected 1907.0
quietly summarize value if role == "NWMT_w"
assert r(N) == 1
scalar f82 = r(mean)
display "NWMT_winter_max_mw = " %20.6f f82
* f83 = NWMT_summer_max_mw; expected 2106.0
quietly summarize value if role == "NWMT_s"
assert r(N) == 1
scalar f83 = r(mean)
display "NWMT_summer_max_mw = " %20.6f f83
* f84 = NWMT_winter_vs_summer_pct; expected -9.449192782526117
scalar f84 = (f82/f83-1)*100
display "NWMT_winter_vs_summer_pct = " %20.6f f84
* f85 = NYIS_winter_max_mw; expected 24317.0
quietly summarize value if role == "NYIS_w"
assert r(N) == 1
scalar f85 = r(mean)
display "NYIS_winter_max_mw = " %20.6f f85
* f86 = NYIS_summer_max_mw; expected 31097.0
quietly summarize value if role == "NYIS_s"
assert r(N) == 1
scalar f86 = r(mean)
display "NYIS_summer_max_mw = " %20.6f f86
* f87 = NYIS_winter_vs_summer_pct; expected -21.802746245618554
scalar f87 = (f85/f86-1)*100
display "NYIS_winter_vs_summer_pct = " %20.6f f87
* f88 = PACE_winter_max_mw; expected 7270.0
quietly summarize value if role == "PACE_w"
assert r(N) == 1
scalar f88 = r(mean)
display "PACE_winter_max_mw = " %20.6f f88
* f89 = PACE_summer_max_mw; expected 10173.0
quietly summarize value if role == "PACE_s"
assert r(N) == 1
scalar f89 = r(mean)
display "PACE_summer_max_mw = " %20.6f f89
* f90 = PACE_winter_vs_summer_pct; expected -28.536321635702343
scalar f90 = (f88/f89-1)*100
display "PACE_winter_vs_summer_pct = " %20.6f f90
* f91 = PACW_winter_max_mw; expected 3540.0
quietly summarize value if role == "PACW_w"
assert r(N) == 1
scalar f91 = r(mean)
display "PACW_winter_max_mw = " %20.6f f91
* f92 = PACW_summer_max_mw; expected 3746.0
quietly summarize value if role == "PACW_s"
assert r(N) == 1
scalar f92 = r(mean)
display "PACW_summer_max_mw = " %20.6f f92
* f93 = PACW_winter_vs_summer_pct; expected -5.499199145755473
scalar f93 = (f91/f92-1)*100
display "PACW_winter_vs_summer_pct = " %20.6f f93
* f94 = PGE_winter_max_mw; expected 3673.0
quietly summarize value if role == "PGE_w"
assert r(N) == 1
scalar f94 = r(mean)
display "PGE_winter_max_mw = " %20.6f f94
* f95 = PGE_summer_max_mw; expected 4412.0
quietly summarize value if role == "PGE_s"
assert r(N) == 1
scalar f95 = r(mean)
display "PGE_summer_max_mw = " %20.6f f95
* f96 = PGE_winter_vs_summer_pct; expected -16.74977334542158
scalar f96 = (f94/f95-1)*100
display "PGE_winter_vs_summer_pct = " %20.6f f96
* f97 = PJM_winter_max_mw; expected 139410.0
quietly summarize value if role == "PJM_w"
assert r(N) == 1
scalar f97 = r(mean)
display "PJM_winter_max_mw = " %20.6f f97
* f98 = PJM_summer_max_mw; expected 162648.0
quietly summarize value if role == "PJM_s"
assert r(N) == 1
scalar f98 = r(mean)
display "PJM_summer_max_mw = " %20.6f f98
* f99 = PJM_winter_vs_summer_pct; expected -14.287295263390876
scalar f99 = (f97/f98-1)*100
display "PJM_winter_vs_summer_pct = " %20.6f f99
* f100 = PNM_winter_max_mw; expected 2095.0
quietly summarize value if role == "PNM_w"
assert r(N) == 1
scalar f100 = r(mean)
display "PNM_winter_max_mw = " %20.6f f100
* f101 = PNM_summer_max_mw; expected 2951.0
quietly summarize value if role == "PNM_s"
assert r(N) == 1
scalar f101 = r(mean)
display "PNM_summer_max_mw = " %20.6f f101
* f102 = PNM_winter_vs_summer_pct; expected -29.007116231785833
scalar f102 = (f100/f101-1)*100
display "PNM_winter_vs_summer_pct = " %20.6f f102
* f103 = PSCO_winter_max_mw; expected 7156.0
quietly summarize value if role == "PSCO_w"
assert r(N) == 1
scalar f103 = r(mean)
display "PSCO_winter_max_mw = " %20.6f f103
* f104 = PSCO_summer_max_mw; expected 10201.0
quietly summarize value if role == "PSCO_s"
assert r(N) == 1
scalar f104 = r(mean)
display "PSCO_summer_max_mw = " %20.6f f104
* f105 = PSCO_winter_vs_summer_pct; expected -29.850014704440742
scalar f105 = (f103/f104-1)*100
display "PSCO_winter_vs_summer_pct = " %20.6f f105
* f106 = PSEI_winter_max_mw; expected 4435.0
quietly summarize value if role == "PSEI_w"
assert r(N) == 1
scalar f106 = r(mean)
display "PSEI_winter_max_mw = " %20.6f f106
* f107 = PSEI_summer_max_mw; expected 4120.0
quietly summarize value if role == "PSEI_s"
assert r(N) == 1
scalar f107 = r(mean)
display "PSEI_summer_max_mw = " %20.6f f107
* f108 = PSEI_winter_vs_summer_pct; expected 7.645631067961167
scalar f108 = (f106/f107-1)*100
display "PSEI_winter_vs_summer_pct = " %20.6f f108
* f109 = SC_winter_max_mw; expected 5578.0
quietly summarize value if role == "SC_w"
assert r(N) == 1
scalar f109 = r(mean)
display "SC_winter_max_mw = " %20.6f f109
* f110 = SC_summer_max_mw; expected 5256.0
quietly summarize value if role == "SC_s"
assert r(N) == 1
scalar f110 = r(mean)
display "SC_summer_max_mw = " %20.6f f110
* f111 = SC_winter_vs_summer_pct; expected 6.126331811263319
scalar f111 = (f109/f110-1)*100
display "SC_winter_vs_summer_pct = " %20.6f f111
* f112 = SCEG_winter_max_mw; expected 4810.0
quietly summarize value if role == "SCEG_w"
assert r(N) == 1
scalar f112 = r(mean)
display "SCEG_winter_max_mw = " %20.6f f112
* f113 = SCEG_summer_max_mw; expected 5096.0
quietly summarize value if role == "SCEG_s"
assert r(N) == 1
scalar f113 = r(mean)
display "SCEG_summer_max_mw = " %20.6f f113
* f114 = SCEG_winter_vs_summer_pct; expected -5.612244897959185
scalar f114 = (f112/f113-1)*100
display "SCEG_winter_vs_summer_pct = " %20.6f f114
* f115 = SCL_winter_max_mw; expected 1703.0
quietly summarize value if role == "SCL_w"
assert r(N) == 1
scalar f115 = r(mean)
display "SCL_winter_max_mw = " %20.6f f115
* f116 = SCL_summer_max_mw; expected 1402.0
quietly summarize value if role == "SCL_s"
assert r(N) == 1
scalar f116 = r(mean)
display "SCL_summer_max_mw = " %20.6f f116
* f117 = SCL_winter_vs_summer_pct; expected 21.469329529243943
scalar f117 = (f115/f116-1)*100
display "SCL_winter_vs_summer_pct = " %20.6f f117
* f118 = SEC_winter_max_mw; expected 607.0
quietly summarize value if role == "SEC_w"
assert r(N) == 1
scalar f118 = r(mean)
display "SEC_winter_max_mw = " %20.6f f118
* f119 = SEC_summer_max_mw; expected 498.0
quietly summarize value if role == "SEC_s"
assert r(N) == 1
scalar f119 = r(mean)
display "SEC_summer_max_mw = " %20.6f f119
* f120 = SEC_winter_vs_summer_pct; expected 21.88755020080322
scalar f120 = (f118/f119-1)*100
display "SEC_winter_vs_summer_pct = " %20.6f f120
* f121 = SOCO_winter_max_mw; expected 47809.0
quietly summarize value if role == "SOCO_w"
assert r(N) == 1
scalar f121 = r(mean)
display "SOCO_winter_max_mw = " %20.6f f121
* f122 = SOCO_summer_max_mw; expected 47656.0
quietly summarize value if role == "SOCO_s"
assert r(N) == 1
scalar f122 = r(mean)
display "SOCO_summer_max_mw = " %20.6f f122
* f123 = SOCO_winter_vs_summer_pct; expected 0.32105086452911547
scalar f123 = (f121/f122-1)*100
display "SOCO_winter_vs_summer_pct = " %20.6f f123
* f124 = SRP_winter_max_mw; expected 4476.0
quietly summarize value if role == "SRP_w"
assert r(N) == 1
scalar f124 = r(mean)
display "SRP_winter_max_mw = " %20.6f f124
* f125 = SRP_summer_max_mw; expected 8987.0
quietly summarize value if role == "SRP_s"
assert r(N) == 1
scalar f125 = r(mean)
display "SRP_summer_max_mw = " %20.6f f125
* f126 = SRP_winter_vs_summer_pct; expected -50.19472571492155
scalar f126 = (f124/f125-1)*100
display "SRP_winter_vs_summer_pct = " %20.6f f126
* f127 = SWPP_winter_max_mw; expected 49924.0
quietly summarize value if role == "SWPP_w"
assert r(N) == 1
scalar f127 = r(mean)
display "SWPP_winter_max_mw = " %20.6f f127
* f128 = SWPP_summer_max_mw; expected 57964.0
quietly summarize value if role == "SWPP_s"
assert r(N) == 1
scalar f128 = r(mean)
display "SWPP_summer_max_mw = " %20.6f f128
* f129 = SWPP_winter_vs_summer_pct; expected -13.870678352080601
scalar f129 = (f127/f128-1)*100
display "SWPP_winter_vs_summer_pct = " %20.6f f129
* f130 = TAL_winter_max_mw; expected 620.0
quietly summarize value if role == "TAL_w"
assert r(N) == 1
scalar f130 = r(mean)
display "TAL_winter_max_mw = " %20.6f f130
* f131 = TAL_summer_max_mw; expected 629.0
quietly summarize value if role == "TAL_s"
assert r(N) == 1
scalar f131 = r(mean)
display "TAL_summer_max_mw = " %20.6f f131
* f132 = TAL_winter_vs_summer_pct; expected -1.4308426073131986
scalar f132 = (f130/f131-1)*100
display "TAL_winter_vs_summer_pct = " %20.6f f132
* f133 = TEC_winter_max_mw; expected 4384.0
quietly summarize value if role == "TEC_w"
assert r(N) == 1
scalar f133 = r(mean)
display "TEC_winter_max_mw = " %20.6f f133
* f134 = TEC_summer_max_mw; expected 4605.0
quietly summarize value if role == "TEC_s"
assert r(N) == 1
scalar f134 = r(mean)
display "TEC_summer_max_mw = " %20.6f f134
* f135 = TEC_winter_vs_summer_pct; expected -4.7991313789359396
scalar f135 = (f133/f134-1)*100
display "TEC_winter_vs_summer_pct = " %20.6f f135
* f136 = TEPC_winter_max_mw; expected 1892.0
quietly summarize value if role == "TEPC_w"
assert r(N) == 1
scalar f136 = r(mean)
display "TEPC_winter_max_mw = " %20.6f f136
* f137 = TEPC_summer_max_mw; expected 3416.0
quietly summarize value if role == "TEPC_s"
assert r(N) == 1
scalar f137 = r(mean)
display "TEPC_summer_max_mw = " %20.6f f137
* f138 = TEPC_winter_vs_summer_pct; expected -44.613583138173304
scalar f138 = (f136/f137-1)*100
display "TEPC_winter_vs_summer_pct = " %20.6f f138
* f139 = TIDC_winter_max_mw; expected 367.0
quietly summarize value if role == "TIDC_w"
assert r(N) == 1
scalar f139 = r(mean)
display "TIDC_winter_max_mw = " %20.6f f139
* f140 = TIDC_summer_max_mw; expected 675.0
quietly summarize value if role == "TIDC_s"
assert r(N) == 1
scalar f140 = r(mean)
display "TIDC_summer_max_mw = " %20.6f f140
* f141 = TIDC_winter_vs_summer_pct; expected -45.62962962962963
scalar f141 = (f139/f140-1)*100
display "TIDC_winter_vs_summer_pct = " %20.6f f141
* f142 = TPWR_winter_max_mw; expected 843.0
quietly summarize value if role == "TPWR_w"
assert r(N) == 1
scalar f142 = r(mean)
display "TPWR_winter_max_mw = " %20.6f f142
* f143 = TPWR_summer_max_mw; expected 702.0
quietly summarize value if role == "TPWR_s"
assert r(N) == 1
scalar f143 = r(mean)
display "TPWR_summer_max_mw = " %20.6f f143
* f144 = TPWR_winter_vs_summer_pct; expected 20.08547008547008
scalar f144 = (f142/f143-1)*100
display "TPWR_winter_vs_summer_pct = " %20.6f f144
* f145 = TVA_winter_max_mw; expected 32685.0
quietly summarize value if role == "TVA_w"
assert r(N) == 1
scalar f145 = r(mean)
display "TVA_winter_max_mw = " %20.6f f145
* f146 = TVA_summer_max_mw; expected 33092.0
quietly summarize value if role == "TVA_s"
assert r(N) == 1
scalar f146 = r(mean)
display "TVA_summer_max_mw = " %20.6f f146
* f147 = TVA_winter_vs_summer_pct; expected -1.2299045086425764
scalar f147 = (f145/f146-1)*100
display "TVA_winter_vs_summer_pct = " %20.6f f147
* f148 = WALC_winter_max_mw; expected 1196.0
quietly summarize value if role == "WALC_w"
assert r(N) == 1
scalar f148 = r(mean)
display "WALC_winter_max_mw = " %20.6f f148
* f149 = WALC_summer_max_mw; expected 1865.0
quietly summarize value if role == "WALC_s"
assert r(N) == 1
scalar f149 = r(mean)
display "WALC_summer_max_mw = " %20.6f f149
* f150 = WALC_winter_vs_summer_pct; expected -35.871313672922255
scalar f150 = (f148/f149-1)*100
display "WALC_winter_vs_summer_pct = " %20.6f f150
