* Reprint the figures of question q668 of chain 920 from q668.csv (Stata; not run here).
* In which month of 2026 did Texas's evening power cost the most over its midday power?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q668.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pm_2026-01; expected 31.35
quietly summarize value if role == "pm2026-01"
assert r(N) == 1
scalar f1 = r(mean)
display "pm_2026-01 = " %20.6f f1
* f2 = md_2026-01; expected 14.165
quietly summarize value if role == "md2026-01"
assert r(N) == 1
scalar f2 = r(mean)
display "md_2026-01 = " %20.6f f2
* f3 = ratio_2026-01; expected 2.213201553123897
scalar f3 = f1/f2
display "ratio_2026-01 = " %20.6f f3
* f4 = pm_2026-02; expected 25.89
quietly summarize value if role == "pm2026-02"
assert r(N) == 1
scalar f4 = r(mean)
display "pm_2026-02 = " %20.6f f4
* f5 = md_2026-02; expected 2.99
quietly summarize value if role == "md2026-02"
assert r(N) == 1
scalar f5 = r(mean)
display "md_2026-02 = " %20.6f f5
* f6 = ratio_2026-02; expected 8.65886287625418
scalar f6 = f4/f5
display "ratio_2026-02 = " %20.6f f6
* f7 = pm_2026-03; expected 24.005
quietly summarize value if role == "pm2026-03"
assert r(N) == 1
scalar f7 = r(mean)
display "pm_2026-03 = " %20.6f f7
* f8 = md_2026-03; expected 14.755
quietly summarize value if role == "md2026-03"
assert r(N) == 1
scalar f8 = r(mean)
display "md_2026-03 = " %20.6f f8
* f9 = ratio_2026-03; expected 1.6269061335140629
scalar f9 = f7/f8
display "ratio_2026-03 = " %20.6f f9
* f10 = pm_2026-04; expected 34.895
quietly summarize value if role == "pm2026-04"
assert r(N) == 1
scalar f10 = r(mean)
display "pm_2026-04 = " %20.6f f10
* f11 = md_2026-04; expected 17.65
quietly summarize value if role == "md2026-04"
assert r(N) == 1
scalar f11 = r(mean)
display "md_2026-04 = " %20.6f f11
* f12 = ratio_2026-04; expected 1.9770538243626066
scalar f12 = f10/f11
display "ratio_2026-04 = " %20.6f f12
* f13 = pm_2026-05; expected 29.855
quietly summarize value if role == "pm2026-05"
assert r(N) == 1
scalar f13 = r(mean)
display "pm_2026-05 = " %20.6f f13
* f14 = md_2026-05; expected 20.18
quietly summarize value if role == "md2026-05"
assert r(N) == 1
scalar f14 = r(mean)
display "md_2026-05 = " %20.6f f14
* f15 = ratio_2026-05; expected 1.4794350842418236
scalar f15 = f13/f14
display "ratio_2026-05 = " %20.6f f15
* f16 = pm_2026-06; expected 33.17
quietly summarize value if role == "pm2026-06"
assert r(N) == 1
scalar f16 = r(mean)
display "pm_2026-06 = " %20.6f f16
* f17 = md_2026-06; expected 22.885
quietly summarize value if role == "md2026-06"
assert r(N) == 1
scalar f17 = r(mean)
display "md_2026-06 = " %20.6f f17
* f18 = ratio_2026-06; expected 1.449421018134149
scalar f18 = f16/f17
display "ratio_2026-06 = " %20.6f f18
* f19 = pm_2026-07; expected 33.34
quietly summarize value if role == "pm2026-07"
assert r(N) == 1
scalar f19 = r(mean)
display "pm_2026-07 = " %20.6f f19
* f20 = md_2026-07; expected 24.7
quietly summarize value if role == "md2026-07"
assert r(N) == 1
scalar f20 = r(mean)
display "md_2026-07 = " %20.6f f20
* f21 = ratio_2026-07; expected 1.3497975708502026
scalar f21 = f19/f20
display "ratio_2026-07 = " %20.6f f21
* f22 = pm_2026-08; expected 43.465
quietly summarize value if role == "pm2026-08"
assert r(N) == 1
scalar f22 = r(mean)
display "pm_2026-08 = " %20.6f f22
* f23 = md_2026-08; expected 25.895
quietly summarize value if role == "md2026-08"
assert r(N) == 1
scalar f23 = r(mean)
display "md_2026-08 = " %20.6f f23
* f24 = ratio_2026-08; expected 1.6785093647422284
scalar f24 = f22/f23
display "ratio_2026-08 = " %20.6f f24
* f25 = pm_2026-09; expected 48.94
quietly summarize value if role == "pm2026-09"
assert r(N) == 1
scalar f25 = r(mean)
display "pm_2026-09 = " %20.6f f25
* f26 = md_2026-09; expected 31.58
quietly summarize value if role == "md2026-09"
assert r(N) == 1
scalar f26 = r(mean)
display "md_2026-09 = " %20.6f f26
* f27 = ratio_2026-09; expected 1.5497150094996834
scalar f27 = f25/f26
display "ratio_2026-09 = " %20.6f f27
* f28 = pm_2026-10; expected 41.76
quietly summarize value if role == "pm2026-10"
assert r(N) == 1
scalar f28 = r(mean)
display "pm_2026-10 = " %20.6f f28
* f29 = md_2026-10; expected 24.35
quietly summarize value if role == "md2026-10"
assert r(N) == 1
scalar f29 = r(mean)
display "md_2026-10 = " %20.6f f29
* f30 = ratio_2026-10; expected 1.714989733059548
scalar f30 = f28/f29
display "ratio_2026-10 = " %20.6f f30
* f31 = pm_2026-11; expected 40.125
quietly summarize value if role == "pm2026-11"
assert r(N) == 1
scalar f31 = r(mean)
display "pm_2026-11 = " %20.6f f31
* f32 = md_2026-11; expected 16.465
quietly summarize value if role == "md2026-11"
assert r(N) == 1
scalar f32 = r(mean)
display "md_2026-11 = " %20.6f f32
* f33 = ratio_2026-11; expected 2.4369875493471
scalar f33 = f31/f32
display "ratio_2026-11 = " %20.6f f33
* f34 = pm_2026-12; expected 28.375
quietly summarize value if role == "pm2026-12"
assert r(N) == 1
scalar f34 = r(mean)
display "pm_2026-12 = " %20.6f f34
* f35 = md_2026-12; expected 13.96
quietly summarize value if role == "md2026-12"
assert r(N) == 1
scalar f35 = r(mean)
display "md_2026-12 = " %20.6f f35
* f36 = ratio_2026-12; expected 2.032593123209169
scalar f36 = f34/f35
display "ratio_2026-12 = " %20.6f f36
* f37 = top_gap_month; expected 2026-11
quietly summarize value if role == "gaps"
levelsof label if role == "gaps" & value == r(max), local(f37) clean
display "top_gap_month = `f37'"
* f38 = midday_low_month; expected 2026-02
quietly summarize value if role == "mds"
levelsof label if role == "mds" & value == r(min), local(f38) clean
display "midday_low_month = `f38'"
* f39 = midday_median_2026_02; expected 2.99
quietly summarize value if role == "md2026-02"
assert r(N) == 1
scalar f39 = r(mean)
display "midday_median_2026_02 = " %20.6f f39
* f40 = peak_median_2026_02; expected 25.89
quietly summarize value if role == "pm2026-02"
assert r(N) == 1
scalar f40 = r(mean)
display "peak_median_2026_02 = " %20.6f f40
* f41 = gap_2026_11; expected 23.66
quietly summarize value if role == "gap2026-11"
assert r(N) == 1
scalar f41 = r(mean)
display "gap_2026_11 = " %20.6f f41
* f42 = n_intervals_2026_12; expected 1344.0
quietly summarize value if role == "n2026-12"
assert r(N) == 1
scalar f42 = r(mean)
display "n_intervals_2026_12 = " %20.6f f42
* f43 = feb_md_2015; expected 20.565
quietly summarize value if role == "febmd2015"
assert r(N) == 1
scalar f43 = r(mean)
display "feb_md_2015 = " %20.6f f43
* f44 = feb_pm_2015; expected 21.395
quietly summarize value if role == "febpm2015"
assert r(N) == 1
scalar f44 = r(mean)
display "feb_pm_2015 = " %20.6f f44
* f45 = feb_md_2016; expected 14.875
quietly summarize value if role == "febmd2016"
assert r(N) == 1
scalar f45 = r(mean)
display "feb_md_2016 = " %20.6f f45
* f46 = feb_pm_2016; expected 16.295
quietly summarize value if role == "febpm2016"
assert r(N) == 1
scalar f46 = r(mean)
display "feb_pm_2016 = " %20.6f f46
* f47 = feb_md_2017; expected 20.37
quietly summarize value if role == "febmd2017"
assert r(N) == 1
scalar f47 = r(mean)
display "feb_md_2017 = " %20.6f f47
* f48 = feb_pm_2017; expected 20.22
quietly summarize value if role == "febpm2017"
assert r(N) == 1
scalar f48 = r(mean)
display "feb_pm_2017 = " %20.6f f48
* f49 = feb_md_2018; expected 19.655
quietly summarize value if role == "febmd2018"
assert r(N) == 1
scalar f49 = r(mean)
display "feb_md_2018 = " %20.6f f49
* f50 = feb_pm_2018; expected 19.82
quietly summarize value if role == "febpm2018"
assert r(N) == 1
scalar f50 = r(mean)
display "feb_pm_2018 = " %20.6f f50
* f51 = feb_md_2019; expected 18.67
quietly summarize value if role == "febmd2019"
assert r(N) == 1
scalar f51 = r(mean)
display "feb_md_2019 = " %20.6f f51
* f52 = feb_pm_2019; expected 19.86
quietly summarize value if role == "febpm2019"
assert r(N) == 1
scalar f52 = r(mean)
display "feb_pm_2019 = " %20.6f f52
* f53 = feb_md_2020; expected 15.94
quietly summarize value if role == "febmd2020"
assert r(N) == 1
scalar f53 = r(mean)
display "feb_md_2020 = " %20.6f f53
* f54 = feb_pm_2020; expected 17.415
quietly summarize value if role == "febpm2020"
assert r(N) == 1
scalar f54 = r(mean)
display "feb_pm_2020 = " %20.6f f54
* f55 = feb_md_2021; expected 18.72
quietly summarize value if role == "febmd2021"
assert r(N) == 1
scalar f55 = r(mean)
display "feb_md_2021 = " %20.6f f55
* f56 = feb_pm_2021; expected 22.415
quietly summarize value if role == "febpm2021"
assert r(N) == 1
scalar f56 = r(mean)
display "feb_pm_2021 = " %20.6f f56
* f57 = feb_md_2022; expected 23.12
quietly summarize value if role == "febmd2022"
assert r(N) == 1
scalar f57 = r(mean)
display "feb_md_2022 = " %20.6f f57
* f58 = feb_pm_2022; expected 28.385
quietly summarize value if role == "febpm2022"
assert r(N) == 1
scalar f58 = r(mean)
display "feb_pm_2022 = " %20.6f f58
* f59 = feb_md_2023; expected 10.625
quietly summarize value if role == "febmd2023"
assert r(N) == 1
scalar f59 = r(mean)
display "feb_md_2023 = " %20.6f f59
* f60 = feb_pm_2023; expected 16.38
quietly summarize value if role == "febpm2023"
assert r(N) == 1
scalar f60 = r(mean)
display "feb_pm_2023 = " %20.6f f60
* f61 = feb_md_2024; expected 4.925
quietly summarize value if role == "febmd2024"
assert r(N) == 1
scalar f61 = r(mean)
display "feb_md_2024 = " %20.6f f61
* f62 = feb_pm_2024; expected 17.69
quietly summarize value if role == "febpm2024"
assert r(N) == 1
scalar f62 = r(mean)
display "feb_pm_2024 = " %20.6f f62
* f63 = feb_md_2025; expected 17.48
quietly summarize value if role == "febmd2025"
assert r(N) == 1
scalar f63 = r(mean)
display "feb_md_2025 = " %20.6f f63
* f64 = feb_pm_2025; expected 28.995
quietly summarize value if role == "febpm2025"
assert r(N) == 1
scalar f64 = r(mean)
display "feb_pm_2025 = " %20.6f f64
* f65 = feb_md_2026; expected 2.99
quietly summarize value if role == "febmd2026"
assert r(N) == 1
scalar f65 = r(mean)
display "feb_md_2026 = " %20.6f f65
* f66 = feb_pm_2026; expected 25.89
quietly summarize value if role == "febpm2026"
assert r(N) == 1
scalar f66 = r(mean)
display "feb_pm_2026 = " %20.6f f66
* f67 = months_held_all; expected 144.0
quietly summarize value if role == "mdall"
scalar f67 = r(N)
display "months_held_all = " %20.6f f67
* f68 = midday_low_month_all; expected 2026-02
quietly summarize value if role == "mdall"
levelsof label if role == "mdall" & value == r(min), local(f68) clean
display "midday_low_month_all = `f68'"
* f69 = midday_q1_2026_02; expected -1.02
quietly summarize value if role == "q1feb26"
assert r(N) == 1
scalar f69 = r(mean)
display "midday_q1_2026_02 = " %20.6f f69
