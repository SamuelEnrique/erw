* Reprint the figures of question q301 of chain 920 from q301.csv (Stata; not run here).
* How much electricity does the country use on the shortest day of the year, against the longest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q301.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wj_2019; expected 11503353.285714285
quietly summarize value if role == "wj2019"
scalar f1 = r(mean)
display "wj_2019 = " %20.6f f1
* f2 = wd_2019; expected 11332722.285714285
quietly summarize value if role == "wd2019"
scalar f2 = r(mean)
display "wd_2019 = " %20.6f f2
* f3 = w_pct_2019; expected -1.4833153060847204
scalar f3 = (f2/f1-1)*100
display "w_pct_2019 = " %20.6f f3
* f4 = j_2019; expected 11959899.0
quietly summarize value if role == "j2019"
assert r(N) == 1
scalar f4 = r(mean)
display "j_2019 = " %20.6f f4
* f5 = d_2019; expected 10732486.0
quietly summarize value if role == "d2019"
assert r(N) == 1
scalar f5 = r(mean)
display "d_2019 = " %20.6f f5
* f6 = d_pct_2019; expected -10.262737168599834
scalar f6 = (f5/f4-1)*100
display "d_pct_2019 = " %20.6f f6
* f7 = wj_2020; expected 11192886.42857143
quietly summarize value if role == "wj2020"
scalar f7 = r(mean)
display "wj_2020 = " %20.6f f7
* f8 = wd_2020; expected 11220476.857142856
quietly summarize value if role == "wd2020"
scalar f8 = r(mean)
display "wd_2020 = " %20.6f f8
* f9 = w_pct_2020; expected 0.24649967412335716
scalar f9 = (f8/f7-1)*100
display "w_pct_2020 = " %20.6f f9
* f10 = j_2020; expected 11240930.0
quietly summarize value if role == "j2020"
assert r(N) == 1
scalar f10 = r(mean)
display "j_2020 = " %20.6f f10
* f11 = d_2020; expected 10685456.0
quietly summarize value if role == "d2020"
assert r(N) == 1
scalar f11 = r(mean)
display "d_2020 = " %20.6f f11
* f12 = d_pct_2020; expected -4.941530638479197
scalar f12 = (f11/f10-1)*100
display "d_pct_2020 = " %20.6f f12
* f13 = wj_2021; expected 12406774.285714285
quietly summarize value if role == "wj2021"
scalar f13 = r(mean)
display "wj_2021 = " %20.6f f13
* f14 = wd_2021; expected 10859328.714285715
quietly summarize value if role == "wd2021"
scalar f14 = r(mean)
display "wd_2021 = " %20.6f f14
* f15 = w_pct_2021; expected -12.472585829262394
scalar f15 = (f14/f13-1)*100
display "w_pct_2021 = " %20.6f f15
* f16 = j_2021; expected 12712794.0
quietly summarize value if role == "j2021"
assert r(N) == 1
scalar f16 = r(mean)
display "j_2021 = " %20.6f f16
* f17 = d_2021; expected 11587381.0
quietly summarize value if role == "d2021"
assert r(N) == 1
scalar f17 = r(mean)
display "d_2021 = " %20.6f f17
* f18 = d_pct_2021; expected -8.852601560286432
scalar f18 = (f17/f16-1)*100
display "d_pct_2021 = " %20.6f f18
* f19 = wj_2022; expected 12763441.0
quietly summarize value if role == "wj2022"
scalar f19 = r(mean)
display "wj_2022 = " %20.6f f19
* f20 = wd_2022; expected 11805472.285714285
quietly summarize value if role == "wd2022"
scalar f20 = r(mean)
display "wd_2022 = " %20.6f f20
* f21 = w_pct_2022; expected -7.5055677719332525
scalar f21 = (f20/f19-1)*100
display "w_pct_2022 = " %20.6f f21
* f22 = j_2022; expected 13167699.0
quietly summarize value if role == "j2022"
assert r(N) == 1
scalar f22 = r(mean)
display "j_2022 = " %20.6f f22
* f23 = d_2022; expected 12258033.0
quietly summarize value if role == "d2022"
assert r(N) == 1
scalar f23 = r(mean)
display "d_2022 = " %20.6f f23
* f24 = d_pct_2022; expected -6.908314049402254
scalar f24 = (f23/f22-1)*100
display "d_pct_2022 = " %20.6f f24
* f25 = wj_2023; expected 11716700.42857143
quietly summarize value if role == "wj2023"
scalar f25 = r(mean)
display "wj_2023 = " %20.6f f25
* f26 = wd_2023; expected 11201214.285714285
quietly summarize value if role == "wd2023"
scalar f26 = r(mean)
display "wd_2023 = " %20.6f f26
* f27 = w_pct_2023; expected -4.399584558807357
scalar f27 = (f26/f25-1)*100
display "w_pct_2023 = " %20.6f f27
* f28 = j_2023; expected 12001642.0
quietly summarize value if role == "j2023"
assert r(N) == 1
scalar f28 = r(mean)
display "j_2023 = " %20.6f f28
* f29 = d_2023; expected 11416423.0
quietly summarize value if role == "d2023"
assert r(N) == 1
scalar f29 = r(mean)
display "d_2023 = " %20.6f f29
* f30 = d_pct_2023; expected -4.876157779077229
scalar f30 = (f29/f28-1)*100
display "d_pct_2023 = " %20.6f f30
* f31 = wj_2024; expected 13216867.285714285
quietly summarize value if role == "wj2024"
scalar f31 = r(mean)
display "wj_2024 = " %20.6f f31
* f32 = wd_2024; expected 11324997.285714285
quietly summarize value if role == "wd2024"
scalar f32 = r(mean)
display "wd_2024 = " %20.6f f32
* f33 = w_pct_2024; expected -14.314057628806376
scalar f33 = (f32/f31-1)*100
display "w_pct_2024 = " %20.6f f33
* f34 = j_2024; expected 13882916.0
quietly summarize value if role == "j2024"
assert r(N) == 1
scalar f34 = r(mean)
display "j_2024 = " %20.6f f34
* f35 = d_2024; expected 11712894.0
quietly summarize value if role == "d2024"
assert r(N) == 1
scalar f35 = r(mean)
display "d_2024 = " %20.6f f35
* f36 = d_pct_2024; expected -15.630880428866678
scalar f36 = (f35/f34-1)*100
display "d_pct_2024 = " %20.6f f36
* f37 = wj_2025; expected 12941058.285714285
quietly summarize value if role == "wj2025"
scalar f37 = r(mean)
display "wj_2025 = " %20.6f f37
* f38 = wd_2025; expected 12166430.857142856
quietly summarize value if role == "wd2025"
scalar f38 = r(mean)
display "wd_2025 = " %20.6f f38
* f39 = w_pct_2025; expected -5.985812067831775
scalar f39 = (f38/f37-1)*100
display "w_pct_2025 = " %20.6f f39
* f40 = j_2025; expected 13259192.0
quietly summarize value if role == "j2025"
assert r(N) == 1
scalar f40 = r(mean)
display "j_2025 = " %20.6f f40
* f41 = d_2025; expected 11223548.0
quietly summarize value if role == "d2025"
assert r(N) == 1
scalar f41 = r(mean)
display "d_2025 = " %20.6f f41
* f42 = d_pct_2025; expected -15.35270022487042
scalar f42 = (f41/f40-1)*100
display "d_pct_2025 = " %20.6f f42
* f43 = yr_2025; expected 11776186.320547946
quietly summarize value if role == "yr2025"
scalar f43 = r(mean)
display "yr_2025 = " %20.6f f43
* f44 = yrmax_2025; expected 15349589.0
quietly summarize value if role == "yr2025"
scalar f44 = r(max)
display "yrmax_2025 = " %20.6f f44
* f45 = yrmax_day_2025; expected 2025-07-29
quietly summarize value if role == "yr2025"
levelsof label if role == "yr2025" & value == r(max), local(f45) clean
display "yrmax_day_2025 = `f45'"
* f46 = wd_vs_yr_2025; expected 3.3138447878833466
scalar f46 = (f38/f43-1)*100
display "wd_vs_yr_2025 = " %20.6f f46
