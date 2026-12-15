* Reprint the figures of question q192 of chain 920 from q192.csv (Stata; not run here).
* How much of the country's solar power comes from rooftops, and has that share grown or shrunk?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q192.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = DPV_2014; expected 8709911.04
quietly summarize value if role == "DPV_2014"
scalar f1 = r(sum)
display "DPV_2014 = " %20.6f f1
* f2 = SUN_2014; expected 13562723.83
quietly summarize value if role == "SUN_2014"
scalar f2 = r(sum)
display "SUN_2014 = " %20.6f f2
* f3 = ALL_2014; expected 22272634.87
quietly summarize value if role == "ALL_2014"
scalar f3 = r(sum)
display "ALL_2014 = " %20.6f f3
* f4 = roof_2014; expected 39.105885275081505
scalar f4 = f1/f3*100
display "roof_2014 = " %20.6f f4
* f5 = DPV_2015; expected 11045547.52
quietly summarize value if role == "DPV_2015"
scalar f5 = r(sum)
display "DPV_2015 = " %20.6f f5
* f6 = SUN_2015; expected 19683767.53
quietly summarize value if role == "SUN_2015"
scalar f6 = r(sum)
display "SUN_2015 = " %20.6f f6
* f7 = ALL_2015; expected 30729315.05
quietly summarize value if role == "ALL_2015"
scalar f7 = r(sum)
display "ALL_2015 = " %20.6f f7
* f8 = roof_2015; expected 35.944659039837596
scalar f8 = f5/f7*100
display "roof_2015 = " %20.6f f8
* f9 = DPV_2016; expected 14836317.73
quietly summarize value if role == "DPV_2016"
scalar f9 = r(sum)
display "DPV_2016 = " %20.6f f9
* f10 = SUN_2016; expected 27672229.05
quietly summarize value if role == "SUN_2016"
scalar f10 = r(sum)
display "SUN_2016 = " %20.6f f10
* f11 = ALL_2016; expected 42508546.78
quietly summarize value if role == "ALL_2016"
scalar f11 = r(sum)
display "ALL_2016 = " %20.6f f11
* f12 = roof_2016; expected 34.901964084503575
scalar f12 = f9/f11*100
display "roof_2016 = " %20.6f f12
* f13 = DPV_2017; expected 18967388.32
quietly summarize value if role == "DPV_2017"
scalar f13 = r(sum)
display "DPV_2017 = " %20.6f f13
* f14 = SUN_2017; expected 42393438.5
quietly summarize value if role == "SUN_2017"
scalar f14 = r(sum)
display "SUN_2017 = " %20.6f f14
* f15 = ALL_2017; expected 61360826.82
quietly summarize value if role == "ALL_2017"
scalar f15 = r(sum)
display "ALL_2017 = " %20.6f f15
* f16 = roof_2017; expected 30.911233278587037
scalar f16 = f13/f15*100
display "roof_2017 = " %20.6f f16
* f17 = DPV_2018; expected 23467343.92
quietly summarize value if role == "DPV_2018"
scalar f17 = r(sum)
display "DPV_2018 = " %20.6f f17
* f18 = SUN_2018; expected 52003218.88
quietly summarize value if role == "SUN_2018"
scalar f18 = r(sum)
display "SUN_2018 = " %20.6f f18
* f19 = ALL_2018; expected 75470562.8
quietly summarize value if role == "ALL_2018"
scalar f19 = r(sum)
display "ALL_2018 = " %20.6f f19
* f20 = roof_2018; expected 31.094698448439296
scalar f20 = f17/f19*100
display "roof_2018 = " %20.6f f20
* f21 = DPV_2019; expected 27850608.15
quietly summarize value if role == "DPV_2019"
scalar f21 = r(sum)
display "DPV_2019 = " %20.6f f21
* f22 = SUN_2019; expected 58026287.6
quietly summarize value if role == "SUN_2019"
scalar f22 = r(sum)
display "SUN_2019 = " %20.6f f22
* f23 = ALL_2019; expected 85876895.75
quietly summarize value if role == "ALL_2019"
scalar f23 = r(sum)
display "ALL_2019 = " %20.6f f23
* f24 = roof_2019; expected 32.43085105343948
scalar f24 = f21/f23*100
display "roof_2019 = " %20.6f f24
* f25 = DPV_2020; expected 33036501.49
quietly summarize value if role == "DPV_2020"
scalar f25 = r(sum)
display "DPV_2020 = " %20.6f f25
* f26 = SUN_2020; expected 71255588.31
quietly summarize value if role == "SUN_2020"
scalar f26 = r(sum)
display "SUN_2020 = " %20.6f f26
* f27 = ALL_2020; expected 104292089.8
quietly summarize value if role == "ALL_2020"
scalar f27 = r(sum)
display "ALL_2020 = " %20.6f f27
* f28 = roof_2020; expected 31.676900475725244
scalar f28 = f25/f27*100
display "roof_2020 = " %20.6f f28
* f29 = DPV_2021; expected 39113984.08
quietly summarize value if role == "DPV_2021"
scalar f29 = r(sum)
display "DPV_2021 = " %20.6f f29
* f30 = SUN_2021; expected 92104243.54
quietly summarize value if role == "SUN_2021"
scalar f30 = r(sum)
display "SUN_2021 = " %20.6f f30
* f31 = ALL_2021; expected 131218227.62
quietly summarize value if role == "ALL_2021"
scalar f31 = r(sum)
display "ALL_2021 = " %20.6f f31
* f32 = roof_2021; expected 29.80834659135293
scalar f32 = f29/f31*100
display "roof_2021 = " %20.6f f32
* f33 = DPV_2022; expected 48526483.38
quietly summarize value if role == "DPV_2022"
scalar f33 = r(sum)
display "DPV_2022 = " %20.6f f33
* f34 = SUN_2022; expected 116670737.87
quietly summarize value if role == "SUN_2022"
scalar f34 = r(sum)
display "SUN_2022 = " %20.6f f34
* f35 = ALL_2022; expected 165197221.25
quietly summarize value if role == "ALL_2022"
scalar f35 = r(sum)
display "ALL_2022 = " %20.6f f35
* f36 = roof_2022; expected 29.374878713342767
scalar f36 = f33/f35*100
display "roof_2022 = " %20.6f f36
* f37 = DPV_2023; expected 57898564.44
quietly summarize value if role == "DPV_2023"
scalar f37 = r(sum)
display "DPV_2023 = " %20.6f f37
* f38 = SUN_2023; expected 131851018.89999999
quietly summarize value if role == "SUN_2023"
scalar f38 = r(sum)
display "SUN_2023 = " %20.6f f38
* f39 = ALL_2023; expected 189749583.34
quietly summarize value if role == "ALL_2023"
scalar f39 = r(sum)
display "ALL_2023 = " %20.6f f39
* f40 = roof_2023; expected 30.51314444061535
scalar f40 = f37/f39*100
display "roof_2023 = " %20.6f f40
* f41 = DPV_2024; expected 66804753.17
quietly summarize value if role == "DPV_2024"
scalar f41 = r(sum)
display "DPV_2024 = " %20.6f f41
* f42 = SUN_2024; expected 173563914.78
quietly summarize value if role == "SUN_2024"
scalar f42 = r(sum)
display "SUN_2024 = " %20.6f f42
* f43 = ALL_2024; expected 240368667.95
quietly summarize value if role == "ALL_2024"
scalar f43 = r(sum)
display "ALL_2024 = " %20.6f f43
* f44 = roof_2024; expected 27.79262111811358
scalar f44 = f41/f43*100
display "roof_2024 = " %20.6f f44
* f45 = DPV_2025; expected 74002943.62
quietly summarize value if role == "DPV_2025"
scalar f45 = r(sum)
display "DPV_2025 = " %20.6f f45
* f46 = SUN_2025; expected 241315773.67
quietly summarize value if role == "SUN_2025"
scalar f46 = r(sum)
display "SUN_2025 = " %20.6f f46
* f47 = ALL_2025; expected 315318717.29
quietly summarize value if role == "ALL_2025"
scalar f47 = r(sum)
display "ALL_2025 = " %20.6f f47
* f48 = roof_2025; expected 23.469251764061685
scalar f48 = f45/f47*100
display "roof_2025 = " %20.6f f48
* f49 = DPV_2026; expected 83051073.52
quietly summarize value if role == "DPV_2026"
scalar f49 = r(sum)
display "DPV_2026 = " %20.6f f49
* f50 = SUN_2026; expected 288377155.65999997
quietly summarize value if role == "SUN_2026"
scalar f50 = r(sum)
display "SUN_2026 = " %20.6f f50
* f51 = ALL_2026; expected 371428229.18
quietly summarize value if role == "ALL_2026"
scalar f51 = r(sum)
display "ALL_2026 = " %20.6f f51
* f52 = roof_2026; expected 22.35992501252567
scalar f52 = f49/f51*100
display "roof_2026 = " %20.6f f52
