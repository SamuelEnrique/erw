* Reprint the figures of question q571 of chain 920 from q571.csv (Stata; not run here).
* What is waiting to connect to the grid of the central plains (the Southwest Power Pool): batteries, solar, wind or gas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q571.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_mw; expected 133972.909
quietly summarize value if role == "all"
scalar f1 = r(sum)
display "all_mw = " %20.6f f1
* f2 = positions; expected 624.0
quietly summarize value if role == "all"
scalar f2 = r(N)
display "positions = " %20.6f f2
* f3 = battery_mw; expected 30412.87
quietly summarize value if role == "battery"
scalar f3 = r(sum)
display "battery_mw = " %20.6f f3
* f4 = battery_share_pct; expected 22.700761091930904
scalar f4 = f3/f1*100
display "battery_share_pct = " %20.6f f4
* f5 = battery_positions; expected 189.0
quietly summarize value if role == "battery"
scalar f5 = r(N)
display "battery_positions = " %20.6f f5
* f6 = hybrid_mw; expected 19261.8
quietly summarize value if role == "hybrid"
scalar f6 = r(sum)
display "hybrid_mw = " %20.6f f6
* f7 = hybrid_share_pct; expected 14.377384311331179
scalar f7 = f6/f1*100
display "hybrid_share_pct = " %20.6f f7
* f8 = hybrid_positions; expected 88.0
quietly summarize value if role == "hybrid"
scalar f8 = r(N)
display "hybrid_positions = " %20.6f f8
* f9 = solar_mw; expected 26516.305
quietly summarize value if role == "solar"
scalar f9 = r(sum)
display "solar_mw = " %20.6f f9
* f10 = solar_share_pct; expected 19.79228875294482
scalar f10 = f9/f1*100
display "solar_share_pct = " %20.6f f10
* f11 = solar_positions; expected 141.0
quietly summarize value if role == "solar"
scalar f11 = r(N)
display "solar_positions = " %20.6f f11
* f12 = wind_mw; expected 22841.46
quietly summarize value if role == "wind"
scalar f12 = r(sum)
display "wind_mw = " %20.6f f12
* f13 = wind_share_pct; expected 17.049312559153282
scalar f13 = f12/f1*100
display "wind_share_pct = " %20.6f f13
* f14 = wind_positions; expected 109.0
quietly summarize value if role == "wind"
scalar f14 = r(N)
display "wind_positions = " %20.6f f14
* f15 = thermal_mw; expected 34940.474
quietly summarize value if role == "thermal"
scalar f15 = r(sum)
display "thermal_mw = " %20.6f f15
* f16 = thermal_share_pct; expected 26.080253284639802
scalar f16 = f15/f1*100
display "thermal_share_pct = " %20.6f f16
* f17 = thermal_positions; expected 97.0
quietly summarize value if role == "thermal"
scalar f17 = r(N)
display "thermal_positions = " %20.6f f17
* f18 = state_battery_mw_AR; expected 322.5
quietly summarize value if role == "st_battery_AR"
scalar f18 = r(sum)
display "state_battery_mw_AR = " %20.6f f18
* f19 = state_hybrid_mw_AR; expected 150.0
quietly summarize value if role == "st_hybrid_AR"
scalar f19 = r(sum)
display "state_hybrid_mw_AR = " %20.6f f19
* f20 = state_solar_mw_AR; expected 710.74
quietly summarize value if role == "st_solar_AR"
scalar f20 = r(sum)
display "state_solar_mw_AR = " %20.6f f20
* f21 = state_thermal_mw_AR; expected 102.2
quietly summarize value if role == "st_thermal_AR"
scalar f21 = r(sum)
display "state_thermal_mw_AR = " %20.6f f21
* f22 = state_battery_mw_CO; expected 1634.0
quietly summarize value if role == "st_battery_CO"
scalar f22 = r(sum)
display "state_battery_mw_CO = " %20.6f f22
* f23 = state_hybrid_mw_CO; expected 3806.7
quietly summarize value if role == "st_hybrid_CO"
scalar f23 = r(sum)
display "state_hybrid_mw_CO = " %20.6f f23
* f24 = state_solar_mw_CO; expected 2190.31
quietly summarize value if role == "st_solar_CO"
scalar f24 = r(sum)
display "state_solar_mw_CO = " %20.6f f24
* f25 = state_thermal_mw_CO; expected 662.0
quietly summarize value if role == "st_thermal_CO"
scalar f25 = r(sum)
display "state_thermal_mw_CO = " %20.6f f25
* f26 = state_wind_mw_CO; expected 2727.5
quietly summarize value if role == "st_wind_CO"
scalar f26 = r(sum)
display "state_wind_mw_CO = " %20.6f f26
* f27 = state_thermal_mw_IA; expected 4.0
quietly summarize value if role == "st_thermal_IA"
scalar f27 = r(sum)
display "state_thermal_mw_IA = " %20.6f f27
* f28 = state_wind_mw_IA; expected 252.0
quietly summarize value if role == "st_wind_IA"
scalar f28 = r(sum)
display "state_wind_mw_IA = " %20.6f f28
* f29 = state_battery_mw_KS; expected 6741.46
quietly summarize value if role == "st_battery_KS"
scalar f29 = r(sum)
display "state_battery_mw_KS = " %20.6f f29
* f30 = state_hybrid_mw_KS; expected 2780.0
quietly summarize value if role == "st_hybrid_KS"
scalar f30 = r(sum)
display "state_hybrid_mw_KS = " %20.6f f30
* f31 = state_solar_mw_KS; expected 8015.98
quietly summarize value if role == "st_solar_KS"
scalar f31 = r(sum)
display "state_solar_mw_KS = " %20.6f f31
* f32 = state_thermal_mw_KS; expected 4003.084
quietly summarize value if role == "st_thermal_KS"
scalar f32 = r(sum)
display "state_thermal_mw_KS = " %20.6f f32
* f33 = state_wind_mw_KS; expected 4308.78
quietly summarize value if role == "st_wind_KS"
scalar f33 = r(sum)
display "state_wind_mw_KS = " %20.6f f33
* f34 = state_battery_mw_LA; expected 271.5
quietly summarize value if role == "st_battery_LA"
scalar f34 = r(sum)
display "state_battery_mw_LA = " %20.6f f34
* f35 = state_hybrid_mw_LA; expected 205.0
quietly summarize value if role == "st_hybrid_LA"
scalar f35 = r(sum)
display "state_hybrid_mw_LA = " %20.6f f35
* f36 = state_solar_mw_LA; expected 438.5
quietly summarize value if role == "st_solar_LA"
scalar f36 = r(sum)
display "state_solar_mw_LA = " %20.6f f36
* f37 = state_thermal_mw_LA; expected 1350.0
quietly summarize value if role == "st_thermal_LA"
scalar f37 = r(sum)
display "state_thermal_mw_LA = " %20.6f f37
* f38 = state_battery_mw_MO; expected 3886.78
quietly summarize value if role == "st_battery_MO"
scalar f38 = r(sum)
display "state_battery_mw_MO = " %20.6f f38
* f39 = state_hybrid_mw_MO; expected 325.0
quietly summarize value if role == "st_hybrid_MO"
scalar f39 = r(sum)
display "state_hybrid_mw_MO = " %20.6f f39
* f40 = state_solar_mw_MO; expected 1235.0
quietly summarize value if role == "st_solar_MO"
scalar f40 = r(sum)
display "state_solar_mw_MO = " %20.6f f40
* f41 = state_thermal_mw_MO; expected 2444.1
quietly summarize value if role == "st_thermal_MO"
scalar f41 = r(sum)
display "state_thermal_mw_MO = " %20.6f f41
* f42 = state_hybrid_mw_MT; expected 74.5
quietly summarize value if role == "st_hybrid_MT"
scalar f42 = r(sum)
display "state_hybrid_mw_MT = " %20.6f f42
* f43 = state_battery_mw_ND; expected 1072.0
quietly summarize value if role == "st_battery_ND"
scalar f43 = r(sum)
display "state_battery_mw_ND = " %20.6f f43
* f44 = state_thermal_mw_ND; expected 2990.0
quietly summarize value if role == "st_thermal_ND"
scalar f44 = r(sum)
display "state_thermal_mw_ND = " %20.6f f44
* f45 = state_wind_mw_ND; expected 989.86
quietly summarize value if role == "st_wind_ND"
scalar f45 = r(sum)
display "state_wind_mw_ND = " %20.6f f45
* f46 = state_battery_mw_NE; expected 2295.0
quietly summarize value if role == "st_battery_NE"
scalar f46 = r(sum)
display "state_battery_mw_NE = " %20.6f f46
* f47 = state_hybrid_mw_NE; expected 905.0
quietly summarize value if role == "st_hybrid_NE"
scalar f47 = r(sum)
display "state_hybrid_mw_NE = " %20.6f f47
* f48 = state_solar_mw_NE; expected 2577.7
quietly summarize value if role == "st_solar_NE"
scalar f48 = r(sum)
display "state_solar_mw_NE = " %20.6f f48
* f49 = state_thermal_mw_NE; expected 6077.0
quietly summarize value if role == "st_thermal_NE"
scalar f49 = r(sum)
display "state_thermal_mw_NE = " %20.6f f49
* f50 = state_wind_mw_NE; expected 1564.0
quietly summarize value if role == "st_wind_NE"
scalar f50 = r(sum)
display "state_wind_mw_NE = " %20.6f f50
* f51 = state_battery_mw_NM; expected 589.79
quietly summarize value if role == "st_battery_NM"
scalar f51 = r(sum)
display "state_battery_mw_NM = " %20.6f f51
* f52 = state_hybrid_mw_NM; expected 2851.0
quietly summarize value if role == "st_hybrid_NM"
scalar f52 = r(sum)
display "state_hybrid_mw_NM = " %20.6f f52
* f53 = state_solar_mw_NM; expected 1105.99
quietly summarize value if role == "st_solar_NM"
scalar f53 = r(sum)
display "state_solar_mw_NM = " %20.6f f53
* f54 = state_thermal_mw_NM; expected 1637.5
quietly summarize value if role == "st_thermal_NM"
scalar f54 = r(sum)
display "state_thermal_mw_NM = " %20.6f f54
* f55 = state_wind_mw_NM; expected 770.0
quietly summarize value if role == "st_wind_NM"
scalar f55 = r(sum)
display "state_wind_mw_NM = " %20.6f f55
* f56 = state_battery_mw_OK; expected 9997.28
quietly summarize value if role == "st_battery_OK"
scalar f56 = r(sum)
display "state_battery_mw_OK = " %20.6f f56
* f57 = state_hybrid_mw_OK; expected 4294.6
quietly summarize value if role == "st_hybrid_OK"
scalar f57 = r(sum)
display "state_hybrid_mw_OK = " %20.6f f57
* f58 = state_solar_mw_OK; expected 6686.002
quietly summarize value if role == "st_solar_OK"
scalar f58 = r(sum)
display "state_solar_mw_OK = " %20.6f f58
* f59 = state_thermal_mw_OK; expected 11867.53
quietly summarize value if role == "st_thermal_OK"
scalar f59 = r(sum)
display "state_thermal_mw_OK = " %20.6f f59
* f60 = state_wind_mw_OK; expected 5713.89
quietly summarize value if role == "st_wind_OK"
scalar f60 = r(sum)
display "state_wind_mw_OK = " %20.6f f60
* f61 = state_hybrid_mw_SD; expected 270.0
quietly summarize value if role == "st_hybrid_SD"
scalar f61 = r(sum)
display "state_hybrid_mw_SD = " %20.6f f61
* f62 = state_thermal_mw_SD; expected 137.96
quietly summarize value if role == "st_thermal_SD"
scalar f62 = r(sum)
display "state_thermal_mw_SD = " %20.6f f62
* f63 = state_wind_mw_SD; expected 830.6
quietly summarize value if role == "st_wind_SD"
scalar f63 = r(sum)
display "state_wind_mw_SD = " %20.6f f63
* f64 = state_battery_mw_TX; expected 3602.56
quietly summarize value if role == "st_battery_TX"
scalar f64 = r(sum)
display "state_battery_mw_TX = " %20.6f f64
* f65 = state_hybrid_mw_TX; expected 2490.0
quietly summarize value if role == "st_hybrid_TX"
scalar f65 = r(sum)
display "state_hybrid_mw_TX = " %20.6f f65
* f66 = state_solar_mw_TX; expected 3246.083
quietly summarize value if role == "st_solar_TX"
scalar f66 = r(sum)
display "state_solar_mw_TX = " %20.6f f66
* f67 = state_thermal_mw_TX; expected 3665.1
quietly summarize value if role == "st_thermal_TX"
scalar f67 = r(sum)
display "state_thermal_mw_TX = " %20.6f f67
* f68 = state_wind_mw_TX; expected 4080.83
quietly summarize value if role == "st_wind_TX"
scalar f68 = r(sum)
display "state_wind_mw_TX = " %20.6f f68
* f69 = state_hybrid_mw_WY; expected 950.0
quietly summarize value if role == "st_hybrid_WY"
scalar f69 = r(sum)
display "state_hybrid_mw_WY = " %20.6f f69
* f70 = state_solar_mw_WY; expected 310.0
quietly summarize value if role == "st_solar_WY"
scalar f70 = r(sum)
display "state_solar_mw_WY = " %20.6f f70
* f71 = state_wind_mw_WY; expected 1604.0
quietly summarize value if role == "st_wind_WY"
scalar f71 = r(sum)
display "state_wind_mw_WY = " %20.6f f71
* f72 = state_hybrid_mw_none; expected 160.0
quietly summarize value if role == "st_hybrid_none"
scalar f72 = r(sum)
display "state_hybrid_mw_none = " %20.6f f72
* f73 = state_all_mw_AR; expected 1285.44
quietly summarize value if role == "st_all_AR"
scalar f73 = r(sum)
display "state_all_mw_AR = " %20.6f f73
* f74 = state_all_mw_CO; expected 11020.51
quietly summarize value if role == "st_all_CO"
scalar f74 = r(sum)
display "state_all_mw_CO = " %20.6f f74
* f75 = state_all_mw_IA; expected 256.0
quietly summarize value if role == "st_all_IA"
scalar f75 = r(sum)
display "state_all_mw_IA = " %20.6f f75
* f76 = state_all_mw_KS; expected 25849.304
quietly summarize value if role == "st_all_KS"
scalar f76 = r(sum)
display "state_all_mw_KS = " %20.6f f76
* f77 = state_all_mw_LA; expected 2265.0
quietly summarize value if role == "st_all_LA"
scalar f77 = r(sum)
display "state_all_mw_LA = " %20.6f f77
* f78 = state_all_mw_MO; expected 7890.88
quietly summarize value if role == "st_all_MO"
scalar f78 = r(sum)
display "state_all_mw_MO = " %20.6f f78
* f79 = state_all_mw_MT; expected 74.5
quietly summarize value if role == "st_all_MT"
scalar f79 = r(sum)
display "state_all_mw_MT = " %20.6f f79
* f80 = state_all_mw_ND; expected 5051.86
quietly summarize value if role == "st_all_ND"
scalar f80 = r(sum)
display "state_all_mw_ND = " %20.6f f80
* f81 = state_all_mw_NE; expected 13418.7
quietly summarize value if role == "st_all_NE"
scalar f81 = r(sum)
display "state_all_mw_NE = " %20.6f f81
* f82 = state_all_mw_NM; expected 6954.28
quietly summarize value if role == "st_all_NM"
scalar f82 = r(sum)
display "state_all_mw_NM = " %20.6f f82
* f83 = state_all_mw_OK; expected 38559.302
quietly summarize value if role == "st_all_OK"
scalar f83 = r(sum)
display "state_all_mw_OK = " %20.6f f83
* f84 = state_all_mw_SD; expected 1238.56
quietly summarize value if role == "st_all_SD"
scalar f84 = r(sum)
display "state_all_mw_SD = " %20.6f f84
* f85 = state_all_mw_TX; expected 17084.573
quietly summarize value if role == "st_all_TX"
scalar f85 = r(sum)
display "state_all_mw_TX = " %20.6f f85
* f86 = state_all_mw_WY; expected 2864.0
quietly summarize value if role == "st_all_WY"
scalar f86 = r(sum)
display "state_all_mw_WY = " %20.6f f86
* f87 = state_all_mw_none; expected 160.0
quietly summarize value if role == "st_all_none"
scalar f87 = r(sum)
display "state_all_mw_none = " %20.6f f87
