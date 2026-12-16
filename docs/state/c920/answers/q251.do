* Reprint the figures of question q251 of chain 920 from q251.csv (Stata; not run here).
* How much of Hawaii's electricity is still made by burning oil, and how much less than ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q251.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = HI_ALL_2014; expected 7620120.24
quietly summarize value if role == "HI_ALL_2014"
scalar f1 = r(sum)
display "HI_ALL_2014 = " %20.6f f1
* f2 = HI_PET_2014; expected 5187392.67
quietly summarize value if role == "HI_PET_2014"
scalar f2 = r(sum)
display "HI_PET_2014 = " %20.6f f2
* f3 = HI_COW_2014; expected 1117774.53
quietly summarize value if role == "HI_COW_2014"
scalar f3 = r(sum)
display "HI_COW_2014 = " %20.6f f3
* f4 = HI_SUN_2014; expected 27270.68
quietly summarize value if role == "HI_SUN_2014"
scalar f4 = r(sum)
display "HI_SUN_2014 = " %20.6f f4
* f5 = HI_DPV_2014; expected 422730.58999999997
quietly summarize value if role == "HI_DPV_2014"
scalar f5 = r(sum)
display "HI_DPV_2014 = " %20.6f f5
* f6 = HI_WND_2014; expected 430314.24
quietly summarize value if role == "HI_WND_2014"
scalar f6 = r(sum)
display "HI_WND_2014 = " %20.6f f6
* f7 = HI_ALL_2015; expected 7488792.32
quietly summarize value if role == "HI_ALL_2015"
scalar f7 = r(sum)
display "HI_ALL_2015 = " %20.6f f7
* f8 = HI_PET_2015; expected 5231281.08
quietly summarize value if role == "HI_PET_2015"
scalar f8 = r(sum)
display "HI_PET_2015 = " %20.6f f8
* f9 = HI_COW_2015; expected 960894.52
quietly summarize value if role == "HI_COW_2015"
scalar f9 = r(sum)
display "HI_COW_2015 = " %20.6f f9
* f10 = HI_SUN_2015; expected 41186.43
quietly summarize value if role == "HI_SUN_2015"
scalar f10 = r(sum)
display "HI_SUN_2015 = " %20.6f f10
* f11 = HI_DPV_2015; expected 485922.67
quietly summarize value if role == "HI_DPV_2015"
scalar f11 = r(sum)
display "HI_DPV_2015 = " %20.6f f11
* f12 = HI_WND_2015; expected 439294.27
quietly summarize value if role == "HI_WND_2015"
scalar f12 = r(sum)
display "HI_WND_2015 = " %20.6f f12
* f13 = HI_ALL_2017; expected 7357169.83
quietly summarize value if role == "HI_ALL_2017"
scalar f13 = r(sum)
display "HI_ALL_2017 = " %20.6f f13
* f14 = HI_PET_2017; expected 4987145.03
quietly summarize value if role == "HI_PET_2017"
scalar f14 = r(sum)
display "HI_PET_2017 = " %20.6f f14
* f15 = HI_COW_2017; expected 1021143.89
quietly summarize value if role == "HI_COW_2017"
scalar f15 = r(sum)
display "HI_COW_2017 = " %20.6f f15
* f16 = HI_SUN_2017; expected 135888.0
quietly summarize value if role == "HI_SUN_2017"
scalar f16 = r(sum)
display "HI_SUN_2017 = " %20.6f f16
* f17 = HI_DPV_2017; expected 756003.3200000001
quietly summarize value if role == "HI_DPV_2017"
scalar f17 = r(sum)
display "HI_DPV_2017 = " %20.6f f17
* f18 = HI_WND_2017; expected 389868.87
quietly summarize value if role == "HI_WND_2017"
scalar f18 = r(sum)
display "HI_WND_2017 = " %20.6f f18
* f19 = HI_ALL_2018; expected 7276816.88
quietly summarize value if role == "HI_ALL_2018"
scalar f19 = r(sum)
display "HI_ALL_2018 = " %20.6f f19
* f20 = HI_PET_2018; expected 4971101.78
quietly summarize value if role == "HI_PET_2018"
scalar f20 = r(sum)
display "HI_PET_2018 = " %20.6f f20
* f21 = HI_COW_2018; expected 999179.73
quietly summarize value if role == "HI_COW_2018"
scalar f21 = r(sum)
display "HI_COW_2018 = " %20.6f f21
* f22 = HI_SUN_2018; expected 143559.87
quietly summarize value if role == "HI_SUN_2018"
scalar f22 = r(sum)
display "HI_SUN_2018 = " %20.6f f22
* f23 = HI_DPV_2018; expected 798913.56
quietly summarize value if role == "HI_DPV_2018"
scalar f23 = r(sum)
display "HI_DPV_2018 = " %20.6f f23
* f24 = HI_WND_2018; expected 455338.91
quietly summarize value if role == "HI_WND_2018"
scalar f24 = r(sum)
display "HI_WND_2018 = " %20.6f f24
* f25 = HI_ALL_2019; expected 7192704.58
quietly summarize value if role == "HI_ALL_2019"
scalar f25 = r(sum)
display "HI_ALL_2019 = " %20.6f f25
* f26 = HI_PET_2019; expected 5065276.3
quietly summarize value if role == "HI_PET_2019"
scalar f26 = r(sum)
display "HI_PET_2019 = " %20.6f f26
* f27 = HI_COW_2019; expected 959275.87
quietly summarize value if role == "HI_COW_2019"
scalar f27 = r(sum)
display "HI_COW_2019 = " %20.6f f27
* f28 = HI_SUN_2019; expected 184515.88
quietly summarize value if role == "HI_SUN_2019"
scalar f28 = r(sum)
display "HI_SUN_2019 = " %20.6f f28
* f29 = HI_DPV_2019; expected 861115.66
quietly summarize value if role == "HI_DPV_2019"
scalar f29 = r(sum)
display "HI_DPV_2019 = " %20.6f f29
* f30 = HI_WND_2019; expected 389263.95
quietly summarize value if role == "HI_WND_2019"
scalar f30 = r(sum)
display "HI_WND_2019 = " %20.6f f30
* f31 = HI_ALL_2020; expected 6686982.17
quietly summarize value if role == "HI_ALL_2020"
scalar f31 = r(sum)
display "HI_ALL_2020 = " %20.6f f31
* f32 = HI_PET_2020; expected 4499793.18
quietly summarize value if role == "HI_PET_2020"
scalar f32 = r(sum)
display "HI_PET_2020 = " %20.6f f32
* f33 = HI_COW_2020; expected 848867.0700000001
quietly summarize value if role == "HI_COW_2020"
scalar f33 = r(sum)
display "HI_COW_2020 = " %20.6f f33
* f34 = HI_SUN_2020; expected 373308.44
quietly summarize value if role == "HI_SUN_2020"
scalar f34 = r(sum)
display "HI_SUN_2020 = " %20.6f f34
* f35 = HI_DPV_2020; expected 940837.29
quietly summarize value if role == "HI_DPV_2020"
scalar f35 = r(sum)
display "HI_DPV_2020 = " %20.6f f35
* f36 = HI_WND_2020; expected 455160.62
quietly summarize value if role == "HI_WND_2020"
scalar f36 = r(sum)
display "HI_WND_2020 = " %20.6f f36
* f37 = HI_ALL_2021; expected 6818533.35
quietly summarize value if role == "HI_ALL_2021"
scalar f37 = r(sum)
display "HI_ALL_2021 = " %20.6f f37
* f38 = HI_PET_2021; expected 4555885.14
quietly summarize value if role == "HI_PET_2021"
scalar f38 = r(sum)
display "HI_PET_2021 = " %20.6f f38
* f39 = HI_COW_2021; expected 809544.5
quietly summarize value if role == "HI_COW_2021"
scalar f39 = r(sum)
display "HI_COW_2021 = " %20.6f f39
* f40 = HI_SUN_2021; expected 393265.84
quietly summarize value if role == "HI_SUN_2021"
scalar f40 = r(sum)
display "HI_SUN_2021 = " %20.6f f40
* f41 = HI_DPV_2021; expected 978581.14
quietly summarize value if role == "HI_DPV_2021"
scalar f41 = r(sum)
display "HI_DPV_2021 = " %20.6f f41
* f42 = HI_WND_2021; expected 488300.36
quietly summarize value if role == "HI_WND_2021"
scalar f42 = r(sum)
display "HI_WND_2021 = " %20.6f f42
* f43 = HI_ALL_2022; expected 6917053.99
quietly summarize value if role == "HI_ALL_2022"
scalar f43 = r(sum)
display "HI_ALL_2022 = " %20.6f f43
* f44 = HI_PET_2022; expected 4722413.33
quietly summarize value if role == "HI_PET_2022"
scalar f44 = r(sum)
display "HI_PET_2022 = " %20.6f f44
* f45 = HI_COW_2022; expected 647757.91
quietly summarize value if role == "HI_COW_2022"
scalar f45 = r(sum)
display "HI_COW_2022 = " %20.6f f45
* f46 = HI_SUN_2022; expected 416908.58
quietly summarize value if role == "HI_SUN_2022"
scalar f46 = r(sum)
display "HI_SUN_2022 = " %20.6f f46
* f47 = HI_DPV_2022; expected 1034839.31
quietly summarize value if role == "HI_DPV_2022"
scalar f47 = r(sum)
display "HI_DPV_2022 = " %20.6f f47
* f48 = HI_WND_2022; expected 474017.23
quietly summarize value if role == "HI_WND_2022"
scalar f48 = r(sum)
display "HI_WND_2022 = " %20.6f f48
* f49 = HI_ALL_2023; expected 6820367.52
quietly summarize value if role == "HI_ALL_2023"
scalar f49 = r(sum)
display "HI_ALL_2023 = " %20.6f f49
* f50 = HI_PET_2023; expected 5288772.49
quietly summarize value if role == "HI_PET_2023"
scalar f50 = r(sum)
display "HI_PET_2023 = " %20.6f f50
* f51 = HI_SUN_2023; expected 504176.0
quietly summarize value if role == "HI_SUN_2023"
scalar f51 = r(sum)
display "HI_SUN_2023 = " %20.6f f51
* f52 = HI_DPV_2023; expected 1076276.42
quietly summarize value if role == "HI_DPV_2023"
scalar f52 = r(sum)
display "HI_DPV_2023 = " %20.6f f52
* f53 = HI_WND_2023; expected 505537.26999999996
quietly summarize value if role == "HI_WND_2023"
scalar f53 = r(sum)
display "HI_WND_2023 = " %20.6f f53
* f54 = HI_ALL_2024; expected 6754677.54
quietly summarize value if role == "HI_ALL_2024"
scalar f54 = r(sum)
display "HI_ALL_2024 = " %20.6f f54
* f55 = HI_PET_2024; expected 5157270.46
quietly summarize value if role == "HI_PET_2024"
scalar f55 = r(sum)
display "HI_PET_2024 = " %20.6f f55
* f56 = HI_SUN_2024; expected 521378.55
quietly summarize value if role == "HI_SUN_2024"
scalar f56 = r(sum)
display "HI_SUN_2024 = " %20.6f f56
* f57 = HI_DPV_2024; expected 1227872.56
quietly summarize value if role == "HI_DPV_2024"
scalar f57 = r(sum)
display "HI_DPV_2024 = " %20.6f f57
* f58 = HI_WND_2024; expected 524109.36
quietly summarize value if role == "HI_WND_2024"
scalar f58 = r(sum)
display "HI_WND_2024 = " %20.6f f58
* f59 = HI_ALL_2025; expected 6882002.65
quietly summarize value if role == "HI_ALL_2025"
scalar f59 = r(sum)
display "HI_ALL_2025 = " %20.6f f59
* f60 = HI_PET_2025; expected 5079778.13
quietly summarize value if role == "HI_PET_2025"
scalar f60 = r(sum)
display "HI_PET_2025 = " %20.6f f60
* f61 = HI_SUN_2025; expected 746373.79
quietly summarize value if role == "HI_SUN_2025"
scalar f61 = r(sum)
display "HI_SUN_2025 = " %20.6f f61
* f62 = HI_DPV_2025; expected 1273666.3399999999
quietly summarize value if role == "HI_DPV_2025"
scalar f62 = r(sum)
display "HI_DPV_2025 = " %20.6f f62
* f63 = HI_WND_2025; expected 444331.79
quietly summarize value if role == "HI_WND_2025"
scalar f63 = r(sum)
display "HI_WND_2025 = " %20.6f f63
* f64 = HI_ALL_2016; expected 7442891.72
quietly summarize value if role == "HI_ALL_2016"
scalar f64 = r(sum)
display "HI_ALL_2016 = " %20.6f f64
* f65 = HI_PET_2016; expected 5013511.08
quietly summarize value if role == "HI_PET_2016"
scalar f65 = r(sum)
display "HI_PET_2016 = " %20.6f f65
* f66 = HI_COW_2016; expected 1118133.83
quietly summarize value if role == "HI_COW_2016"
scalar f66 = r(sum)
display "HI_COW_2016 = " %20.6f f66
* f67 = HI_SUN_2016; expected 67544.06
quietly summarize value if role == "HI_SUN_2016"
scalar f67 = r(sum)
display "HI_SUN_2016 = " %20.6f f67
* f68 = HI_DPV_2016; expected 588105.92
quietly summarize value if role == "HI_DPV_2016"
scalar f68 = r(sum)
display "HI_DPV_2016 = " %20.6f f68
* f69 = HI_WND_2016; expected 459501.3
quietly summarize value if role == "HI_WND_2016"
scalar f69 = r(sum)
display "HI_WND_2016 = " %20.6f f69
* f70 = US_ALL_2016; expected 3122179468.35
quietly summarize value if role == "US_ALL_2016"
scalar f70 = r(sum)
display "US_ALL_2016 = " %20.6f f70
* f71 = US_PET_2016; expected 18728950.16
quietly summarize value if role == "US_PET_2016"
scalar f71 = r(sum)
display "US_PET_2016 = " %20.6f f71
* f72 = US_PET_pct_2016; expected 0.5998678279022128
scalar f72 = f71/f70*100
display "US_PET_pct_2016 = " %20.6f f72
* f73 = HI_PET_pct_2016; expected 67.35972077261391
scalar f73 = f65/f64*100
display "HI_PET_pct_2016 = " %20.6f f73
* f74 = HI_ALL_2026; expected 7042865.79
quietly summarize value if role == "HI_ALL_2026"
scalar f74 = r(sum)
display "HI_ALL_2026 = " %20.6f f74
* f75 = HI_PET_2026; expected 5339048.15
quietly summarize value if role == "HI_PET_2026"
scalar f75 = r(sum)
display "HI_PET_2026 = " %20.6f f75
* f76 = HI_SUN_2026; expected 706004.3
quietly summarize value if role == "HI_SUN_2026"
scalar f76 = r(sum)
display "HI_SUN_2026 = " %20.6f f76
* f77 = HI_DPV_2026; expected 1362926.49
quietly summarize value if role == "HI_DPV_2026"
scalar f77 = r(sum)
display "HI_DPV_2026 = " %20.6f f77
* f78 = HI_WND_2026; expected 400292.12
quietly summarize value if role == "HI_WND_2026"
scalar f78 = r(sum)
display "HI_WND_2026 = " %20.6f f78
* f79 = US_ALL_2026; expected 3468022969.23
quietly summarize value if role == "US_ALL_2026"
scalar f79 = r(sum)
display "US_ALL_2026 = " %20.6f f79
* f80 = US_PET_2026; expected 19328239.330000002
quietly summarize value if role == "US_PET_2026"
scalar f80 = r(sum)
display "US_PET_2026 = " %20.6f f80
* f81 = US_PET_pct_2026; expected 0.5573273159229225
scalar f81 = f80/f79*100
display "US_PET_pct_2026 = " %20.6f f81
* f82 = HI_PET_pct_2026; expected 75.80789282653646
scalar f82 = f75/f74*100
display "HI_PET_pct_2026 = " %20.6f f82
