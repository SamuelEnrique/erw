* Reprint the figures of question q461 of chain 920 from q461.csv (Stata; not run here).
* How much more electricity does the country use for each degree colder on a winter day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q461.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ciso_base_mw_2025; expected 29960.0
quietly summarize value if role == "ciso_base_mw_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "ciso_base_mw_2025 = " %20.6f f1
* f2 = ciso_base_mw_2026; expected 29960.0
quietly summarize value if role == "ciso_base_mw_2026"
assert r(N) == 1
scalar f2 = r(mean)
display "ciso_base_mw_2026 = " %20.6f f2
* f3 = ciso_expected_mw_2025; expected 32661.5
quietly summarize value if role == "ciso_expected_mw_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "ciso_expected_mw_2025 = " %20.6f f3
* f4 = ciso_expected_mw_2026; expected 34754.2
quietly summarize value if role == "ciso_expected_mw_2026"
assert r(N) == 1
scalar f4 = r(mean)
display "ciso_expected_mw_2026 = " %20.6f f4
* f5 = ciso_growth_pct_2025; expected 0.003
quietly summarize value if role == "ciso_growth_pct_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "ciso_growth_pct_2025 = " %20.6f f5
* f6 = ciso_growth_pct_2026; expected 2.777
quietly summarize value if role == "ciso_growth_pct_2026"
assert r(N) == 1
scalar f6 = r(mean)
display "ciso_growth_pct_2026 = " %20.6f f6
* f7 = ciso_mw_2025; expected 29961.0
quietly summarize value if role == "ciso_mw_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "ciso_mw_2025 = " %20.6f f7
* f8 = ciso_mw_2026; expected 30792.0
quietly summarize value if role == "ciso_mw_2026"
assert r(N) == 1
scalar f8 = r(mean)
display "ciso_mw_2026 = " %20.6f f8
* f9 = ciso_uncertainty_pct_2025; expected 6.971
quietly summarize value if role == "ciso_uncertainty_pct_2025"
assert r(N) == 1
scalar f9 = r(mean)
display "ciso_uncertainty_pct_2025 = " %20.6f f9
* f10 = ciso_uncertainty_pct_2026; expected 6.971
quietly summarize value if role == "ciso_uncertainty_pct_2026"
assert r(N) == 1
scalar f10 = r(mean)
display "ciso_uncertainty_pct_2026 = " %20.6f f10
* f11 = ciso_unexplained_pct_2025; expected 4.477
quietly summarize value if role == "ciso_unexplained_pct_2025"
assert r(N) == 1
scalar f11 = r(mean)
display "ciso_unexplained_pct_2025 = " %20.6f f11
* f12 = ciso_unexplained_pct_2026; expected 1.13
quietly summarize value if role == "ciso_unexplained_pct_2026"
assert r(N) == 1
scalar f12 = r(mean)
display "ciso_unexplained_pct_2026 = " %20.6f f12
* f13 = ciso_weather_pct_2025; expected -4.474
quietly summarize value if role == "ciso_weather_pct_2025"
assert r(N) == 1
scalar f13 = r(mean)
display "ciso_weather_pct_2025 = " %20.6f f13
* f14 = ciso_weather_pct_2026; expected 1.647
quietly summarize value if role == "ciso_weather_pct_2026"
assert r(N) == 1
scalar f14 = r(mean)
display "ciso_weather_pct_2026 = " %20.6f f14
* f15 = erco_base_mw_2025; expected 62687.5
quietly summarize value if role == "erco_base_mw_2025"
assert r(N) == 1
scalar f15 = r(mean)
display "erco_base_mw_2025 = " %20.6f f15
* f16 = erco_base_mw_2026; expected 62687.5
quietly summarize value if role == "erco_base_mw_2026"
assert r(N) == 1
scalar f16 = r(mean)
display "erco_base_mw_2026 = " %20.6f f16
* f17 = erco_expected_mw_2025; expected 71724.1
quietly summarize value if role == "erco_expected_mw_2025"
assert r(N) == 1
scalar f17 = r(mean)
display "erco_expected_mw_2025 = " %20.6f f17
* f18 = erco_expected_mw_2026; expected 71890.2
quietly summarize value if role == "erco_expected_mw_2026"
assert r(N) == 1
scalar f18 = r(mean)
display "erco_expected_mw_2026 = " %20.6f f18
* f19 = erco_growth_pct_2025; expected 27.856
quietly summarize value if role == "erco_growth_pct_2025"
assert r(N) == 1
scalar f19 = r(mean)
display "erco_growth_pct_2025 = " %20.6f f19
* f20 = erco_growth_pct_2026; expected 20.597
quietly summarize value if role == "erco_growth_pct_2026"
assert r(N) == 1
scalar f20 = r(mean)
display "erco_growth_pct_2026 = " %20.6f f20
* f21 = erco_mw_2025; expected 80150.0
quietly summarize value if role == "erco_mw_2025"
assert r(N) == 1
scalar f21 = r(mean)
display "erco_mw_2025 = " %20.6f f21
* f22 = erco_mw_2026; expected 75599.0
quietly summarize value if role == "erco_mw_2026"
assert r(N) == 1
scalar f22 = r(mean)
display "erco_mw_2026 = " %20.6f f22
* f23 = erco_uncertainty_pct_2025; expected 37.843
quietly summarize value if role == "erco_uncertainty_pct_2025"
assert r(N) == 1
scalar f23 = r(mean)
display "erco_uncertainty_pct_2025 = " %20.6f f23
* f24 = erco_uncertainty_pct_2026; expected 37.843
quietly summarize value if role == "erco_uncertainty_pct_2026"
assert r(N) == 1
scalar f24 = r(mean)
display "erco_uncertainty_pct_2026 = " %20.6f f24
* f25 = erco_unexplained_pct_2025; expected 29.479
quietly summarize value if role == "erco_unexplained_pct_2025"
assert r(N) == 1
scalar f25 = r(mean)
display "erco_unexplained_pct_2025 = " %20.6f f25
* f26 = erco_unexplained_pct_2026; expected 21.991
quietly summarize value if role == "erco_unexplained_pct_2026"
assert r(N) == 1
scalar f26 = r(mean)
display "erco_unexplained_pct_2026 = " %20.6f f26
* f27 = erco_weather_pct_2025; expected -1.623
quietly summarize value if role == "erco_weather_pct_2025"
assert r(N) == 1
scalar f27 = r(mean)
display "erco_weather_pct_2025 = " %20.6f f27
* f28 = erco_weather_pct_2026; expected -1.395
quietly summarize value if role == "erco_weather_pct_2026"
assert r(N) == 1
scalar f28 = r(mean)
display "erco_weather_pct_2026 = " %20.6f f28
* f29 = isne_base_mw_2025; expected 18812.0
quietly summarize value if role == "isne_base_mw_2025"
assert r(N) == 1
scalar f29 = r(mean)
display "isne_base_mw_2025 = " %20.6f f29
* f30 = isne_expected_mw_2025; expected 19479.3
quietly summarize value if role == "isne_expected_mw_2025"
assert r(N) == 1
scalar f30 = r(mean)
display "isne_expected_mw_2025 = " %20.6f f30
* f31 = isne_growth_pct_2025; expected 4.093
quietly summarize value if role == "isne_growth_pct_2025"
assert r(N) == 1
scalar f31 = r(mean)
display "isne_growth_pct_2025 = " %20.6f f31
* f32 = isne_mw_2025; expected 19582.0
quietly summarize value if role == "isne_mw_2025"
assert r(N) == 1
scalar f32 = r(mean)
display "isne_mw_2025 = " %20.6f f32
* f33 = isne_uncertainty_pct_2025; expected 5.097
quietly summarize value if role == "isne_uncertainty_pct_2025"
assert r(N) == 1
scalar f33 = r(mean)
display "isne_uncertainty_pct_2025 = " %20.6f f33
* f34 = isne_unexplained_pct_2025; expected 2.93
quietly summarize value if role == "isne_unexplained_pct_2025"
assert r(N) == 1
scalar f34 = r(mean)
display "isne_unexplained_pct_2025 = " %20.6f f34
* f35 = isne_weather_pct_2025; expected 1.163
quietly summarize value if role == "isne_weather_pct_2025"
assert r(N) == 1
scalar f35 = r(mean)
display "isne_weather_pct_2025 = " %20.6f f35
* f36 = miso_base_mw_2025; expected 95585.5
quietly summarize value if role == "miso_base_mw_2025"
assert r(N) == 1
scalar f36 = r(mean)
display "miso_base_mw_2025 = " %20.6f f36
* f37 = miso_base_mw_2026; expected 95585.5
quietly summarize value if role == "miso_base_mw_2026"
assert r(N) == 1
scalar f37 = r(mean)
display "miso_base_mw_2026 = " %20.6f f37
* f38 = miso_expected_mw_2025; expected 98716.8
quietly summarize value if role == "miso_expected_mw_2025"
assert r(N) == 1
scalar f38 = r(mean)
display "miso_expected_mw_2025 = " %20.6f f38
* f39 = miso_expected_mw_2026; expected 101856.5
quietly summarize value if role == "miso_expected_mw_2026"
assert r(N) == 1
scalar f39 = r(mean)
display "miso_expected_mw_2026 = " %20.6f f39
* f40 = miso_growth_pct_2025; expected 9.257
quietly summarize value if role == "miso_growth_pct_2025"
assert r(N) == 1
scalar f40 = r(mean)
display "miso_growth_pct_2025 = " %20.6f f40
* f41 = miso_growth_pct_2026; expected 5.678
quietly summarize value if role == "miso_growth_pct_2026"
assert r(N) == 1
scalar f41 = r(mean)
display "miso_growth_pct_2026 = " %20.6f f41
* f42 = miso_mw_2025; expected 104434.0
quietly summarize value if role == "miso_mw_2025"
assert r(N) == 1
scalar f42 = r(mean)
display "miso_mw_2025 = " %20.6f f42
* f43 = miso_mw_2026; expected 101013.0
quietly summarize value if role == "miso_mw_2026"
assert r(N) == 1
scalar f43 = r(mean)
display "miso_mw_2026 = " %20.6f f43
* f44 = miso_uncertainty_pct_2025; expected 5.438
quietly summarize value if role == "miso_uncertainty_pct_2025"
assert r(N) == 1
scalar f44 = r(mean)
display "miso_uncertainty_pct_2025 = " %20.6f f44
* f45 = miso_uncertainty_pct_2026; expected 5.438
quietly summarize value if role == "miso_uncertainty_pct_2026"
assert r(N) == 1
scalar f45 = r(mean)
display "miso_uncertainty_pct_2026 = " %20.6f f45
* f46 = miso_unexplained_pct_2025; expected 5.682
quietly summarize value if role == "miso_unexplained_pct_2025"
assert r(N) == 1
scalar f46 = r(mean)
display "miso_unexplained_pct_2025 = " %20.6f f46
* f47 = miso_unexplained_pct_2026; expected -1.192
quietly summarize value if role == "miso_unexplained_pct_2026"
assert r(N) == 1
scalar f47 = r(mean)
display "miso_unexplained_pct_2026 = " %20.6f f47
* f48 = miso_weather_pct_2025; expected 3.576
quietly summarize value if role == "miso_weather_pct_2025"
assert r(N) == 1
scalar f48 = r(mean)
display "miso_weather_pct_2025 = " %20.6f f48
* f49 = miso_weather_pct_2026; expected 6.87
quietly summarize value if role == "miso_weather_pct_2026"
assert r(N) == 1
scalar f49 = r(mean)
display "miso_weather_pct_2026 = " %20.6f f49
* f50 = nyis_base_mw_2025; expected 22897.0
quietly summarize value if role == "nyis_base_mw_2025"
assert r(N) == 1
scalar f50 = r(mean)
display "nyis_base_mw_2025 = " %20.6f f50
* f51 = nyis_base_mw_2026; expected 22897.0
quietly summarize value if role == "nyis_base_mw_2026"
assert r(N) == 1
scalar f51 = r(mean)
display "nyis_base_mw_2026 = " %20.6f f51
* f52 = nyis_expected_mw_2025; expected 24002.9
quietly summarize value if role == "nyis_expected_mw_2025"
assert r(N) == 1
scalar f52 = r(mean)
display "nyis_expected_mw_2025 = " %20.6f f52
* f53 = nyis_expected_mw_2026; expected 24642.4
quietly summarize value if role == "nyis_expected_mw_2026"
assert r(N) == 1
scalar f53 = r(mean)
display "nyis_expected_mw_2026 = " %20.6f f53
* f54 = nyis_growth_pct_2025; expected 2.725
quietly summarize value if role == "nyis_growth_pct_2025"
assert r(N) == 1
scalar f54 = r(mean)
display "nyis_growth_pct_2025 = " %20.6f f54
* f55 = nyis_growth_pct_2026; expected 6.202
quietly summarize value if role == "nyis_growth_pct_2026"
assert r(N) == 1
scalar f55 = r(mean)
display "nyis_growth_pct_2026 = " %20.6f f55
* f56 = nyis_mw_2025; expected 23521.0
quietly summarize value if role == "nyis_mw_2025"
assert r(N) == 1
scalar f56 = r(mean)
display "nyis_mw_2025 = " %20.6f f56
* f57 = nyis_mw_2026; expected 24317.0
quietly summarize value if role == "nyis_mw_2026"
assert r(N) == 1
scalar f57 = r(mean)
display "nyis_mw_2026 = " %20.6f f57
* f58 = nyis_uncertainty_pct_2025; expected 3.936
quietly summarize value if role == "nyis_uncertainty_pct_2025"
assert r(N) == 1
scalar f58 = r(mean)
display "nyis_uncertainty_pct_2025 = " %20.6f f58
* f59 = nyis_uncertainty_pct_2026; expected 3.936
quietly summarize value if role == "nyis_uncertainty_pct_2026"
assert r(N) == 1
scalar f59 = r(mean)
display "nyis_uncertainty_pct_2026 = " %20.6f f59
* f60 = nyis_unexplained_pct_2025; expected -2.203
quietly summarize value if role == "nyis_unexplained_pct_2025"
assert r(N) == 1
scalar f60 = r(mean)
display "nyis_unexplained_pct_2025 = " %20.6f f60
* f61 = nyis_unexplained_pct_2026; expected -1.523
quietly summarize value if role == "nyis_unexplained_pct_2026"
assert r(N) == 1
scalar f61 = r(mean)
display "nyis_unexplained_pct_2026 = " %20.6f f61
* f62 = nyis_weather_pct_2025; expected 4.929
quietly summarize value if role == "nyis_weather_pct_2025"
assert r(N) == 1
scalar f62 = r(mean)
display "nyis_weather_pct_2025 = " %20.6f f62
* f63 = nyis_weather_pct_2026; expected 7.724
quietly summarize value if role == "nyis_weather_pct_2026"
assert r(N) == 1
scalar f63 = r(mean)
display "nyis_weather_pct_2026 = " %20.6f f63
* f64 = pjm_base_mw_2025; expected 119706.5
quietly summarize value if role == "pjm_base_mw_2025"
assert r(N) == 1
scalar f64 = r(mean)
display "pjm_base_mw_2025 = " %20.6f f64
* f65 = pjm_base_mw_2026; expected 119706.5
quietly summarize value if role == "pjm_base_mw_2026"
assert r(N) == 1
scalar f65 = r(mean)
display "pjm_base_mw_2026 = " %20.6f f65
* f66 = pjm_expected_mw_2025; expected 136769.5
quietly summarize value if role == "pjm_expected_mw_2025"
assert r(N) == 1
scalar f66 = r(mean)
display "pjm_expected_mw_2025 = " %20.6f f66
* f67 = pjm_expected_mw_2026; expected 131905.1
quietly summarize value if role == "pjm_expected_mw_2026"
assert r(N) == 1
scalar f67 = r(mean)
display "pjm_expected_mw_2026 = " %20.6f f67
* f68 = pjm_growth_pct_2025; expected 20.645
quietly summarize value if role == "pjm_growth_pct_2025"
assert r(N) == 1
scalar f68 = r(mean)
display "pjm_growth_pct_2025 = " %20.6f f68
* f69 = pjm_growth_pct_2026; expected 16.46
quietly summarize value if role == "pjm_growth_pct_2026"
assert r(N) == 1
scalar f69 = r(mean)
display "pjm_growth_pct_2026 = " %20.6f f69
* f70 = pjm_mw_2025; expected 144420.0
quietly summarize value if role == "pjm_mw_2025"
assert r(N) == 1
scalar f70 = r(mean)
display "pjm_mw_2025 = " %20.6f f70
* f71 = pjm_mw_2026; expected 139410.0
quietly summarize value if role == "pjm_mw_2026"
assert r(N) == 1
scalar f71 = r(mean)
display "pjm_mw_2026 = " %20.6f f71
* f72 = pjm_uncertainty_pct_2025; expected 7.525
quietly summarize value if role == "pjm_uncertainty_pct_2025"
assert r(N) == 1
scalar f72 = r(mean)
display "pjm_uncertainty_pct_2025 = " %20.6f f72
* f73 = pjm_uncertainty_pct_2026; expected 7.525
quietly summarize value if role == "pjm_uncertainty_pct_2026"
assert r(N) == 1
scalar f73 = r(mean)
display "pjm_uncertainty_pct_2026 = " %20.6f f73
* f74 = pjm_unexplained_pct_2025; expected 7.256
quietly summarize value if role == "pjm_unexplained_pct_2025"
assert r(N) == 1
scalar f74 = r(mean)
display "pjm_unexplained_pct_2025 = " %20.6f f74
* f75 = pjm_unexplained_pct_2026; expected 7.103
quietly summarize value if role == "pjm_unexplained_pct_2026"
assert r(N) == 1
scalar f75 = r(mean)
display "pjm_unexplained_pct_2026 = " %20.6f f75
* f76 = pjm_weather_pct_2025; expected 13.389
quietly summarize value if role == "pjm_weather_pct_2025"
assert r(N) == 1
scalar f76 = r(mean)
display "pjm_weather_pct_2025 = " %20.6f f76
* f77 = pjm_weather_pct_2026; expected 9.357
quietly summarize value if role == "pjm_weather_pct_2026"
assert r(N) == 1
scalar f77 = r(mean)
display "pjm_weather_pct_2026 = " %20.6f f77
* f78 = swpp_base_mw_2025; expected 41245.5
quietly summarize value if role == "swpp_base_mw_2025"
assert r(N) == 1
scalar f78 = r(mean)
display "swpp_base_mw_2025 = " %20.6f f78
* f79 = swpp_base_mw_2026; expected 41245.5
quietly summarize value if role == "swpp_base_mw_2026"
assert r(N) == 1
scalar f79 = r(mean)
display "swpp_base_mw_2026 = " %20.6f f79
* f80 = swpp_expected_mw_2025; expected 42787.4
quietly summarize value if role == "swpp_expected_mw_2025"
assert r(N) == 1
scalar f80 = r(mean)
display "swpp_expected_mw_2025 = " %20.6f f80
* f81 = swpp_expected_mw_2026; expected 41484.1
quietly summarize value if role == "swpp_expected_mw_2026"
assert r(N) == 1
scalar f81 = r(mean)
display "swpp_expected_mw_2026 = " %20.6f f81
* f82 = swpp_growth_pct_2025; expected 16.245
quietly summarize value if role == "swpp_growth_pct_2025"
assert r(N) == 1
scalar f82 = r(mean)
display "swpp_growth_pct_2025 = " %20.6f f82
* f83 = swpp_growth_pct_2026; expected 21.041
quietly summarize value if role == "swpp_growth_pct_2026"
assert r(N) == 1
scalar f83 = r(mean)
display "swpp_growth_pct_2026 = " %20.6f f83
* f84 = swpp_mw_2025; expected 47946.0
quietly summarize value if role == "swpp_mw_2025"
assert r(N) == 1
scalar f84 = r(mean)
display "swpp_mw_2025 = " %20.6f f84
* f85 = swpp_mw_2026; expected 49924.0
quietly summarize value if role == "swpp_mw_2026"
assert r(N) == 1
scalar f85 = r(mean)
display "swpp_mw_2026 = " %20.6f f85
* f86 = swpp_uncertainty_pct_2025; expected 8.432
quietly summarize value if role == "swpp_uncertainty_pct_2025"
assert r(N) == 1
scalar f86 = r(mean)
display "swpp_uncertainty_pct_2025 = " %20.6f f86
* f87 = swpp_uncertainty_pct_2026; expected 8.432
quietly summarize value if role == "swpp_uncertainty_pct_2026"
assert r(N) == 1
scalar f87 = r(mean)
display "swpp_uncertainty_pct_2026 = " %20.6f f87
* f88 = swpp_unexplained_pct_2025; expected 14.648
quietly summarize value if role == "swpp_unexplained_pct_2025"
assert r(N) == 1
scalar f88 = r(mean)
display "swpp_unexplained_pct_2025 = " %20.6f f88
* f89 = swpp_unexplained_pct_2026; expected 22.539
quietly summarize value if role == "swpp_unexplained_pct_2026"
assert r(N) == 1
scalar f89 = r(mean)
display "swpp_unexplained_pct_2026 = " %20.6f f89
* f90 = swpp_weather_pct_2025; expected 1.597
quietly summarize value if role == "swpp_weather_pct_2025"
assert r(N) == 1
scalar f90 = r(mean)
display "swpp_weather_pct_2025 = " %20.6f f90
* f91 = swpp_weather_pct_2026; expected -1.497
quietly summarize value if role == "swpp_weather_pct_2026"
assert r(N) == 1
scalar f91 = r(mean)
display "swpp_weather_pct_2026 = " %20.6f f91
