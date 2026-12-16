* Reprint the figures of question q650 of chain 920 from q650.csv (Stata; not run here).
* How much more did power cost in Texas's busiest hours than in all hours this year, against earlier years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q650.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = p2015; expected 29.280504
quietly summarize value if role == "p2015"
assert r(N) == 1
scalar f1 = r(mean)
display "p2015 = " %20.6f f1
* f2 = a2015; expected 24.048118
quietly summarize value if role == "a2015"
assert r(N) == 1
scalar f2 = r(mean)
display "a2015 = " %20.6f f2
* f3 = ratio_2015; expected 1.2175798538580027
scalar f3 = f1/f2
display "ratio_2015 = " %20.6f f3
* f4 = p2020; expected 30.912052
quietly summarize value if role == "p2020"
assert r(N) == 1
scalar f4 = r(mean)
display "p2020 = " %20.6f f4
* f5 = a2020; expected 21.351975
quietly summarize value if role == "a2020"
assert r(N) == 1
scalar f5 = r(mean)
display "a2020 = " %20.6f f5
* f6 = ratio_2020; expected 1.4477373638738338
scalar f6 = f4/f5
display "ratio_2020 = " %20.6f f6
* f7 = p2021; expected 163.240818
quietly summarize value if role == "p2021"
assert r(N) == 1
scalar f7 = r(mean)
display "p2021 = " %20.6f f7
* f8 = a2021; expected 148.656804
quietly summarize value if role == "a2021"
assert r(N) == 1
scalar f8 = r(mean)
display "a2021 = " %20.6f f8
* f9 = ratio_2021; expected 1.0981052572608785
scalar f9 = f7/f8
display "ratio_2021 = " %20.6f f9
* f10 = p2023; expected 128.032374
quietly summarize value if role == "p2023"
assert r(N) == 1
scalar f10 = r(mean)
display "p2023 = " %20.6f f10
* f11 = a2023; expected 48.138328
quietly summarize value if role == "a2023"
assert r(N) == 1
scalar f11 = r(mean)
display "a2023 = " %20.6f f11
* f12 = ratio_2023; expected 2.6596763809495005
scalar f12 = f10/f11
display "ratio_2023 = " %20.6f f12
* f13 = p2024; expected 50.54624
quietly summarize value if role == "p2024"
assert r(N) == 1
scalar f13 = r(mean)
display "p2024 = " %20.6f f13
* f14 = a2024; expected 26.471538
quietly summarize value if role == "a2024"
assert r(N) == 1
scalar f14 = r(mean)
display "a2024 = " %20.6f f14
* f15 = ratio_2024; expected 1.9094561109369619
scalar f15 = f13/f14
display "ratio_2024 = " %20.6f f15
* f16 = p2025; expected 47.870501
quietly summarize value if role == "p2025"
assert r(N) == 1
scalar f16 = r(mean)
display "p2025 = " %20.6f f16
* f17 = a2025; expected 32.269619
quietly summarize value if role == "a2025"
assert r(N) == 1
scalar f17 = r(mean)
display "a2025 = " %20.6f f17
* f18 = ratio_2025; expected 1.4834541740328573
scalar f18 = f16/f17
display "ratio_2025 = " %20.6f f18
* f19 = p2026; expected 46.069
quietly summarize value if role == "p2026"
assert r(N) == 1
scalar f19 = r(mean)
display "p2026 = " %20.6f f19
* f20 = a2026; expected 31.845222
quietly summarize value if role == "a2026"
assert r(N) == 1
scalar f20 = r(mean)
display "a2026 = " %20.6f f20
* f21 = ratio_2026; expected 1.4466534414487675
scalar f21 = f19/f20
display "ratio_2026 = " %20.6f f21
* f22 = gap_2015; expected -0.14
quietly summarize value if role == "g2015"
assert r(N) == 1
scalar f22 = r(mean)
display "gap_2015 = " %20.6f f22
* f23 = gap_2020; expected 0.625
quietly summarize value if role == "g2020"
assert r(N) == 1
scalar f23 = r(mean)
display "gap_2020 = " %20.6f f23
* f24 = gap_2024; expected 8.285
quietly summarize value if role == "g2024"
assert r(N) == 1
scalar f24 = r(mean)
display "gap_2024 = " %20.6f f24
* f25 = gap_2025; expected 13.65
quietly summarize value if role == "g2025"
assert r(N) == 1
scalar f25 = r(mean)
display "gap_2025 = " %20.6f f25
* f26 = gap_2026; expected 13.8
quietly summarize value if role == "g2026"
assert r(N) == 1
scalar f26 = r(mean)
display "gap_2026 = " %20.6f f26
* f27 = pm_2015; expected 24.07
quietly summarize value if role == "pm2015"
assert r(N) == 1
scalar f27 = r(mean)
display "pm_2015 = " %20.6f f27
* f28 = md_2015; expected 24.21
quietly summarize value if role == "md2015"
assert r(N) == 1
scalar f28 = r(mean)
display "md_2015 = " %20.6f f28
* f29 = medratio_2015; expected 0.9942172655927303
scalar f29 = f27/f28
display "medratio_2015 = " %20.6f f29
* f30 = pm_2016; expected 21.65
quietly summarize value if role == "pm2016"
assert r(N) == 1
scalar f30 = r(mean)
display "pm_2016 = " %20.6f f30
* f31 = md_2016; expected 21.585
quietly summarize value if role == "md2016"
assert r(N) == 1
scalar f31 = r(mean)
display "md_2016 = " %20.6f f31
* f32 = medratio_2016; expected 1.0030113504748668
scalar f32 = f30/f31
display "medratio_2016 = " %20.6f f32
* f33 = pm_2017; expected 23.48
quietly summarize value if role == "pm2017"
assert r(N) == 1
scalar f33 = r(mean)
display "pm_2017 = " %20.6f f33
* f34 = md_2017; expected 23.06
quietly summarize value if role == "md2017"
assert r(N) == 1
scalar f34 = r(mean)
display "md_2017 = " %20.6f f34
* f35 = medratio_2017; expected 1.018213356461405
scalar f35 = f33/f34
display "medratio_2017 = " %20.6f f35
* f36 = pm_2018; expected 27.38
quietly summarize value if role == "pm2018"
assert r(N) == 1
scalar f36 = r(mean)
display "pm_2018 = " %20.6f f36
* f37 = md_2018; expected 27.13
quietly summarize value if role == "md2018"
assert r(N) == 1
scalar f37 = r(mean)
display "md_2018 = " %20.6f f37
* f38 = medratio_2018; expected 1.009214891264283
scalar f38 = f36/f37
display "medratio_2018 = " %20.6f f38
* f39 = pm_2019; expected 23.05
quietly summarize value if role == "pm2019"
assert r(N) == 1
scalar f39 = r(mean)
display "pm_2019 = " %20.6f f39
* f40 = md_2019; expected 22.535
quietly summarize value if role == "md2019"
assert r(N) == 1
scalar f40 = r(mean)
display "md_2019 = " %20.6f f40
* f41 = medratio_2019; expected 1.0228533392500554
scalar f41 = f39/f40
display "medratio_2019 = " %20.6f f41
* f42 = pm_2020; expected 19.385
quietly summarize value if role == "pm2020"
assert r(N) == 1
scalar f42 = r(mean)
display "pm_2020 = " %20.6f f42
* f43 = md_2020; expected 18.76
quietly summarize value if role == "md2020"
assert r(N) == 1
scalar f43 = r(mean)
display "md_2020 = " %20.6f f43
* f44 = medratio_2020; expected 1.033315565031983
scalar f44 = f42/f43
display "medratio_2020 = " %20.6f f44
* f45 = pm_2021; expected 32.175
quietly summarize value if role == "pm2021"
assert r(N) == 1
scalar f45 = r(mean)
display "pm_2021 = " %20.6f f45
* f46 = md_2021; expected 29.2
quietly summarize value if role == "md2021"
assert r(N) == 1
scalar f46 = r(mean)
display "md_2021 = " %20.6f f46
* f47 = medratio_2021; expected 1.1018835616438356
scalar f47 = f45/f46
display "medratio_2021 = " %20.6f f47
* f48 = pm_2022; expected 59.5
quietly summarize value if role == "pm2022"
assert r(N) == 1
scalar f48 = r(mean)
display "pm_2022 = " %20.6f f48
* f49 = md_2022; expected 45.82
quietly summarize value if role == "md2022"
assert r(N) == 1
scalar f49 = r(mean)
display "md_2022 = " %20.6f f49
* f50 = medratio_2022; expected 1.2985595809690091
scalar f50 = f48/f49
display "medratio_2022 = " %20.6f f50
* f51 = pm_2023; expected 27.795
quietly summarize value if role == "pm2023"
assert r(N) == 1
scalar f51 = r(mean)
display "pm_2023 = " %20.6f f51
* f52 = md_2023; expected 22.11
quietly summarize value if role == "md2023"
assert r(N) == 1
scalar f52 = r(mean)
display "md_2023 = " %20.6f f52
* f53 = medratio_2023; expected 1.257123473541384
scalar f53 = f51/f52
display "medratio_2023 = " %20.6f f53
* f54 = pm_2024; expected 26.765
quietly summarize value if role == "pm2024"
assert r(N) == 1
scalar f54 = r(mean)
display "pm_2024 = " %20.6f f54
* f55 = md_2024; expected 18.48
quietly summarize value if role == "md2024"
assert r(N) == 1
scalar f55 = r(mean)
display "md_2024 = " %20.6f f55
* f56 = medratio_2024; expected 1.4483225108225108
scalar f56 = f54/f55
display "medratio_2024 = " %20.6f f56
* f57 = pm_2025; expected 36.115
quietly summarize value if role == "pm2025"
assert r(N) == 1
scalar f57 = r(mean)
display "pm_2025 = " %20.6f f57
* f58 = md_2025; expected 22.465
quietly summarize value if role == "md2025"
assert r(N) == 1
scalar f58 = r(mean)
display "md_2025 = " %20.6f f58
* f59 = medratio_2025; expected 1.6076118406409972
scalar f59 = f57/f58
display "medratio_2025 = " %20.6f f59
* f60 = pm_2026; expected 33.97
quietly summarize value if role == "pm2026"
assert r(N) == 1
scalar f60 = r(mean)
display "pm_2026 = " %20.6f f60
* f61 = md_2026; expected 20.17
quietly summarize value if role == "md2026"
assert r(N) == 1
scalar f61 = r(mean)
display "md_2026 = " %20.6f f61
* f62 = medratio_2026; expected 1.6841844323252353
scalar f62 = f60/f61
display "medratio_2026 = " %20.6f f62
* f63 = peak_median_2026; expected 33.97
quietly summarize value if role == "pm2026"
assert r(N) == 1
scalar f63 = r(mean)
display "peak_median_2026 = " %20.6f f63
* f64 = midday_median_2026; expected 20.17
quietly summarize value if role == "md2026"
assert r(N) == 1
scalar f64 = r(mean)
display "midday_median_2026 = " %20.6f f64
* f65 = gap_max_year; expected 2026
quietly summarize value if role == "gap"
levelsof label if role == "gap" & value == r(max), local(f65) clean
display "gap_max_year = `f65'"
* f66 = peak_mean_2026; expected 46.069
scalar f66 = f19*1
display "peak_mean_2026 = " %20.6f f66
* f67 = all_mean_2026; expected 31.845222
scalar f67 = f20*1
display "all_mean_2026 = " %20.6f f67
* f68 = n_intervals_2026; expected 33408.0
quietly summarize value if role == "n2026"
assert r(N) == 1
scalar f68 = r(mean)
display "n_intervals_2026 = " %20.6f f68
