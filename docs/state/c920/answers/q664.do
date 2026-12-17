* Reprint the figures of question q664 of chain 920 from q664.csv (Stata; not run here).
* Was 2026 a harder year for America's grids than 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q664.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = caiso_evening_ramp_3h_max_mw_2025; expected 20679.0
quietly summarize value if role == "caiso_evening_ramp_3h_max_mw_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "caiso_evening_ramp_3h_max_mw_2025 = " %20.6f f1
* f2 = caiso_evening_ramp_3h_max_mw_2026; expected 23496.75
quietly summarize value if role == "caiso_evening_ramp_3h_max_mw_2026"
assert r(N) == 1
scalar f2 = r(mean)
display "caiso_evening_ramp_3h_max_mw_2026 = " %20.6f f2
* f3 = caiso_months_held_2025; expected 12.0
quietly summarize value if role == "caiso_months_held_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "caiso_months_held_2025 = " %20.6f f3
* f4 = caiso_months_held_2026; expected 10.0
quietly summarize value if role == "caiso_months_held_2026"
assert r(N) == 1
scalar f4 = r(mean)
display "caiso_months_held_2026 = " %20.6f f4
* f5 = caiso_peak_demand_mw_2025; expected 43860.0
quietly summarize value if role == "caiso_peak_demand_mw_2025"
assert r(N) == 1
scalar f5 = r(mean)
display "caiso_peak_demand_mw_2025 = " %20.6f f5
* f6 = caiso_peak_demand_mw_2026; expected 49959.0
quietly summarize value if role == "caiso_peak_demand_mw_2026"
assert r(N) == 1
scalar f6 = r(mean)
display "caiso_peak_demand_mw_2026 = " %20.6f f6
* f7 = ercot_evening_ramp_3h_max_mw_2026; expected 32531.0
quietly summarize value if role == "ercot_evening_ramp_3h_max_mw_2026"
assert r(N) == 1
scalar f7 = r(mean)
display "ercot_evening_ramp_3h_max_mw_2026 = " %20.6f f7
* f8 = ercot_evening_ramp_3h_max_mw_2025; expected 27450.0
quietly summarize value if role == "ercot_evening_ramp_3h_max_mw_2025"
assert r(N) == 1
scalar f8 = r(mean)
display "ercot_evening_ramp_3h_max_mw_2025 = " %20.6f f8
* f9 = ercot_months_held_2025; expected 12.0
quietly summarize value if role == "ercot_months_held_2025"
assert r(N) == 1
scalar f9 = r(mean)
display "ercot_months_held_2025 = " %20.6f f9
* f10 = ercot_months_held_2026; expected 10.0
quietly summarize value if role == "ercot_months_held_2026"
assert r(N) == 1
scalar f10 = r(mean)
display "ercot_months_held_2026 = " %20.6f f10
* f11 = ercot_peak_demand_mw_2025; expected 83597.0
quietly summarize value if role == "ercot_peak_demand_mw_2025"
assert r(N) == 1
scalar f11 = r(mean)
display "ercot_peak_demand_mw_2025 = " %20.6f f11
* f12 = ercot_peak_demand_mw_2026; expected 91075.0
quietly summarize value if role == "ercot_peak_demand_mw_2026"
assert r(N) == 1
scalar f12 = r(mean)
display "ercot_peak_demand_mw_2026 = " %20.6f f12
* f13 = isone_evening_ramp_3h_max_mw_2026; expected 5657.0
quietly summarize value if role == "isone_evening_ramp_3h_max_mw_2026"
assert r(N) == 1
scalar f13 = r(mean)
display "isone_evening_ramp_3h_max_mw_2026 = " %20.6f f13
* f14 = isone_evening_ramp_3h_max_mw_2025; expected 5909.0
quietly summarize value if role == "isone_evening_ramp_3h_max_mw_2025"
assert r(N) == 1
scalar f14 = r(mean)
display "isone_evening_ramp_3h_max_mw_2025 = " %20.6f f14
* f15 = isone_months_held_2026; expected 10.0
quietly summarize value if role == "isone_months_held_2026"
assert r(N) == 1
scalar f15 = r(mean)
display "isone_months_held_2026 = " %20.6f f15
* f16 = isone_months_held_2025; expected 12.0
quietly summarize value if role == "isone_months_held_2025"
assert r(N) == 1
scalar f16 = r(mean)
display "isone_months_held_2025 = " %20.6f f16
* f17 = isone_peak_demand_mw_2025; expected 25898.0
quietly summarize value if role == "isone_peak_demand_mw_2025"
assert r(N) == 1
scalar f17 = r(mean)
display "isone_peak_demand_mw_2025 = " %20.6f f17
* f18 = isone_peak_demand_mw_2026; expected 25289.0
quietly summarize value if role == "isone_peak_demand_mw_2026"
assert r(N) == 1
scalar f18 = r(mean)
display "isone_peak_demand_mw_2026 = " %20.6f f18
* f19 = miso_evening_ramp_3h_max_mw_2025; expected 24339.0
quietly summarize value if role == "miso_evening_ramp_3h_max_mw_2025"
assert r(N) == 1
scalar f19 = r(mean)
display "miso_evening_ramp_3h_max_mw_2025 = " %20.6f f19
* f20 = miso_evening_ramp_3h_max_mw_2026; expected 25272.0
quietly summarize value if role == "miso_evening_ramp_3h_max_mw_2026"
assert r(N) == 1
scalar f20 = r(mean)
display "miso_evening_ramp_3h_max_mw_2026 = " %20.6f f20
* f21 = miso_months_held_2025; expected 12.0
quietly summarize value if role == "miso_months_held_2025"
assert r(N) == 1
scalar f21 = r(mean)
display "miso_months_held_2025 = " %20.6f f21
* f22 = miso_months_held_2026; expected 10.0
quietly summarize value if role == "miso_months_held_2026"
assert r(N) == 1
scalar f22 = r(mean)
display "miso_months_held_2026 = " %20.6f f22
* f23 = miso_peak_demand_mw_2026; expected 121514.0
quietly summarize value if role == "miso_peak_demand_mw_2026"
assert r(N) == 1
scalar f23 = r(mean)
display "miso_peak_demand_mw_2026 = " %20.6f f23
* f24 = miso_peak_demand_mw_2025; expected 120343.0
quietly summarize value if role == "miso_peak_demand_mw_2025"
assert r(N) == 1
scalar f24 = r(mean)
display "miso_peak_demand_mw_2025 = " %20.6f f24
* f25 = nyiso_evening_ramp_3h_max_mw_2026; expected 4693.0
quietly summarize value if role == "nyiso_evening_ramp_3h_max_mw_2026"
assert r(N) == 1
scalar f25 = r(mean)
display "nyiso_evening_ramp_3h_max_mw_2026 = " %20.6f f25
* f26 = nyiso_evening_ramp_3h_max_mw_2025; expected 4071.0
quietly summarize value if role == "nyiso_evening_ramp_3h_max_mw_2025"
assert r(N) == 1
scalar f26 = r(mean)
display "nyiso_evening_ramp_3h_max_mw_2025 = " %20.6f f26
* f27 = nyiso_months_held_2025; expected 12.0
quietly summarize value if role == "nyiso_months_held_2025"
assert r(N) == 1
scalar f27 = r(mean)
display "nyiso_months_held_2025 = " %20.6f f27
* f28 = nyiso_months_held_2026; expected 10.0
quietly summarize value if role == "nyiso_months_held_2026"
assert r(N) == 1
scalar f28 = r(mean)
display "nyiso_months_held_2026 = " %20.6f f28
* f29 = nyiso_peak_demand_mw_2025; expected 31857.0
quietly summarize value if role == "nyiso_peak_demand_mw_2025"
assert r(N) == 1
scalar f29 = r(mean)
display "nyiso_peak_demand_mw_2025 = " %20.6f f29
* f30 = nyiso_peak_demand_mw_2026; expected 31097.0
quietly summarize value if role == "nyiso_peak_demand_mw_2026"
assert r(N) == 1
scalar f30 = r(mean)
display "nyiso_peak_demand_mw_2026 = " %20.6f f30
* f31 = pjm_evening_ramp_3h_max_mw_2025; expected 21681.0
quietly summarize value if role == "pjm_evening_ramp_3h_max_mw_2025"
assert r(N) == 1
scalar f31 = r(mean)
display "pjm_evening_ramp_3h_max_mw_2025 = " %20.6f f31
* f32 = pjm_evening_ramp_3h_max_mw_2026; expected 23524.0
quietly summarize value if role == "pjm_evening_ramp_3h_max_mw_2026"
assert r(N) == 1
scalar f32 = r(mean)
display "pjm_evening_ramp_3h_max_mw_2026 = " %20.6f f32
* f33 = pjm_months_held_2026; expected 10.0
quietly summarize value if role == "pjm_months_held_2026"
assert r(N) == 1
scalar f33 = r(mean)
display "pjm_months_held_2026 = " %20.6f f33
* f34 = pjm_months_held_2025; expected 12.0
quietly summarize value if role == "pjm_months_held_2025"
assert r(N) == 1
scalar f34 = r(mean)
display "pjm_months_held_2025 = " %20.6f f34
* f35 = pjm_peak_demand_mw_2026; expected 162648.0
quietly summarize value if role == "pjm_peak_demand_mw_2026"
assert r(N) == 1
scalar f35 = r(mean)
display "pjm_peak_demand_mw_2026 = " %20.6f f35
* f36 = pjm_peak_demand_mw_2025; expected 160560.0
quietly summarize value if role == "pjm_peak_demand_mw_2025"
assert r(N) == 1
scalar f36 = r(mean)
display "pjm_peak_demand_mw_2025 = " %20.6f f36
* f37 = spp_evening_ramp_3h_max_mw_2025; expected 10933.0
quietly summarize value if role == "spp_evening_ramp_3h_max_mw_2025"
assert r(N) == 1
scalar f37 = r(mean)
display "spp_evening_ramp_3h_max_mw_2025 = " %20.6f f37
* f38 = spp_months_held_2025; expected 12.0
quietly summarize value if role == "spp_months_held_2025"
assert r(N) == 1
scalar f38 = r(mean)
display "spp_months_held_2025 = " %20.6f f38
* f39 = spp_peak_demand_mw_2025; expected 54411.0
quietly summarize value if role == "spp_peak_demand_mw_2025"
assert r(N) == 1
scalar f39 = r(mean)
display "spp_peak_demand_mw_2025 = " %20.6f f39
* f40 = caiso_net_load_min_mw_2022; expected 1938.0
quietly summarize value if role == "caiso_net_load_min_mw_2022"
assert r(N) == 1
scalar f40 = r(mean)
display "caiso_net_load_min_mw_2022 = " %20.6f f40
* f41 = caiso_net_load_min_mw_2020; expected 4623.333
quietly summarize value if role == "caiso_net_load_min_mw_2020"
assert r(N) == 1
scalar f41 = r(mean)
display "caiso_net_load_min_mw_2020 = " %20.6f f41
* f42 = caiso_net_load_min_mw_2021; expected 3021.0
quietly summarize value if role == "caiso_net_load_min_mw_2021"
assert r(N) == 1
scalar f42 = r(mean)
display "caiso_net_load_min_mw_2021 = " %20.6f f42
* f43 = caiso_net_load_min_mw_2025; expected 1379.0
quietly summarize value if role == "caiso_net_load_min_mw_2025"
assert r(N) == 1
scalar f43 = r(mean)
display "caiso_net_load_min_mw_2025 = " %20.6f f43
* f44 = caiso_net_load_min_mw_2026; expected -1341.5
quietly summarize value if role == "caiso_net_load_min_mw_2026"
assert r(N) == 1
scalar f44 = r(mean)
display "caiso_net_load_min_mw_2026 = " %20.6f f44
* f45 = caiso_net_load_min_mw_2019; expected 5249.0
quietly summarize value if role == "caiso_net_load_min_mw_2019"
assert r(N) == 1
scalar f45 = r(mean)
display "caiso_net_load_min_mw_2019 = " %20.6f f45
* f46 = caiso_net_load_min_mw_2024; expected 556.0
quietly summarize value if role == "caiso_net_load_min_mw_2024"
assert r(N) == 1
scalar f46 = r(mean)
display "caiso_net_load_min_mw_2024 = " %20.6f f46
* f47 = caiso_net_load_min_mw_2023; expected 1658.0
quietly summarize value if role == "caiso_net_load_min_mw_2023"
assert r(N) == 1
scalar f47 = r(mean)
display "caiso_net_load_min_mw_2023 = " %20.6f f47
* f48 = nl_min_year; expected 2026
quietly summarize value if role == "nl"
levelsof label if role == "nl" & value == r(min), local(f48) clean
display "nl_min_year = `f48'"
* f49 = caiso_ws_share_at_min_2026; expected 110.407
quietly summarize value if role == "ws26"
assert r(N) == 1
scalar f49 = r(mean)
display "caiso_ws_share_at_min_2026 = " %20.6f f49
