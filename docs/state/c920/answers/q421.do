* Reprint the figures of question q421 of chain 920 from q421.csv (Stata; not run here).
* How much more electricity does France use on a cold December evening than on a summer evening?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q421.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = eve_jul_2020; expected 46653.99193548387
quietly summarize value if role == "eve_jul_2020"
scalar f1 = r(mean)
display "eve_jul_2020 = " %20.6f f1
* f2 = max_jul_2020; expected 54749.0
quietly summarize value if role == "day_jul_2020"
scalar f2 = r(max)
display "max_jul_2020 = " %20.6f f2
* f3 = mean_jul_2020; expected 44030.49596774193
quietly summarize value if role == "day_jul_2020"
scalar f3 = r(mean)
display "mean_jul_2020 = " %20.6f f3
* f4 = eve_dec_2020; expected 69313.04838709677
quietly summarize value if role == "eve_dec_2020"
scalar f4 = r(mean)
display "eve_dec_2020 = " %20.6f f4
* f5 = max_dec_2020; expected 79829.0
quietly summarize value if role == "day_dec_2020"
scalar f5 = r(max)
display "max_dec_2020 = " %20.6f f5
* f6 = mean_dec_2020; expected 63700.4495967742
quietly summarize value if role == "day_dec_2020"
scalar f6 = r(mean)
display "mean_dec_2020 = " %20.6f f6
* f7 = eve_jul_2021; expected 46339.459677419356
quietly summarize value if role == "eve_jul_2021"
scalar f7 = r(mean)
display "eve_jul_2021 = " %20.6f f7
* f8 = max_jul_2021; expected 54793.0
quietly summarize value if role == "day_jul_2021"
scalar f8 = r(max)
display "max_jul_2021 = " %20.6f f8
* f9 = mean_jul_2021; expected 43892.4939516129
quietly summarize value if role == "day_jul_2021"
scalar f9 = r(mean)
display "mean_jul_2021 = " %20.6f f9
* f10 = eve_dec_2021; expected 71536.75
quietly summarize value if role == "eve_dec_2021"
scalar f10 = r(mean)
display "eve_dec_2021 = " %20.6f f10
* f11 = max_dec_2021; expected 84231.0
quietly summarize value if role == "day_dec_2021"
scalar f11 = r(max)
display "max_dec_2021 = " %20.6f f11
* f12 = mean_dec_2021; expected 66104.97983870968
quietly summarize value if role == "day_dec_2021"
scalar f12 = r(mean)
display "mean_dec_2021 = " %20.6f f12
* f13 = eve_jul_2022; expected 48243.3064516129
quietly summarize value if role == "eve_jul_2022"
scalar f13 = r(mean)
display "eve_jul_2022 = " %20.6f f13
* f14 = max_jul_2022; expected 57717.0
quietly summarize value if role == "day_jul_2022"
scalar f14 = r(max)
display "max_jul_2022 = " %20.6f f14
* f15 = mean_jul_2022; expected 44966.978494623654
quietly summarize value if role == "day_jul_2022"
scalar f15 = r(mean)
display "mean_jul_2022 = " %20.6f f15
* f16 = eve_dec_2022; expected 66665.67741935483
quietly summarize value if role == "eve_dec_2022"
scalar f16 = r(mean)
display "eve_dec_2022 = " %20.6f f16
* f17 = max_dec_2022; expected 84312.0
quietly summarize value if role == "day_dec_2022"
scalar f17 = r(max)
display "max_dec_2022 = " %20.6f f17
* f18 = mean_dec_2022; expected 61580.17069892473
quietly summarize value if role == "day_dec_2022"
scalar f18 = r(mean)
display "mean_dec_2022 = " %20.6f f18
* f19 = eve_jul_2023; expected 45889.9435483871
quietly summarize value if role == "eve_jul_2023"
scalar f19 = r(mean)
display "eve_jul_2023 = " %20.6f f19
* f20 = max_jul_2023; expected 55616.0
quietly summarize value if role == "day_jul_2023"
scalar f20 = r(max)
display "max_jul_2023 = " %20.6f f20
* f21 = mean_jul_2023; expected 42906.89180107527
quietly summarize value if role == "day_jul_2023"
scalar f21 = r(mean)
display "mean_jul_2023 = " %20.6f f21
* f22 = eve_dec_2023; expected 64443.209677419356
quietly summarize value if role == "eve_dec_2023"
scalar f22 = r(mean)
display "eve_dec_2023 = " %20.6f f22
* f23 = max_dec_2023; expected 75846.0
quietly summarize value if role == "day_dec_2023"
scalar f23 = r(max)
display "max_dec_2023 = " %20.6f f23
* f24 = mean_dec_2023; expected 59346.93548387097
quietly summarize value if role == "day_dec_2023"
scalar f24 = r(mean)
display "mean_dec_2023 = " %20.6f f24
* f25 = eve_jul_2024; expected 46826.653225806454
quietly summarize value if role == "eve_jul_2024"
scalar f25 = r(mean)
display "eve_jul_2024 = " %20.6f f25
* f26 = max_jul_2024; expected 54571.0
quietly summarize value if role == "day_jul_2024"
scalar f26 = r(max)
display "max_jul_2024 = " %20.6f f26
* f27 = mean_jul_2024; expected 43646.23319892473
quietly summarize value if role == "day_jul_2024"
scalar f27 = r(mean)
display "mean_jul_2024 = " %20.6f f27
* f28 = eve_dec_2024; expected 66927.42741935483
quietly summarize value if role == "eve_dec_2024"
scalar f28 = r(mean)
display "eve_dec_2024 = " %20.6f f28
* f29 = max_dec_2024; expected 77000.0
quietly summarize value if role == "day_dec_2024"
scalar f29 = r(max)
display "max_dec_2024 = " %20.6f f29
* f30 = mean_dec_2024; expected 61980.210349462366
quietly summarize value if role == "day_dec_2024"
scalar f30 = r(mean)
display "mean_dec_2024 = " %20.6f f30
* f31 = eve_jul_2025; expected 47444.24193548387
quietly summarize value if role == "eve_jul_2025"
scalar f31 = r(mean)
display "eve_jul_2025 = " %20.6f f31
* f32 = max_jul_2025; expected 59733.0
quietly summarize value if role == "day_jul_2025"
scalar f32 = r(max)
display "max_jul_2025 = " %20.6f f32
* f33 = mean_jul_2025; expected 44254.11962365591
quietly summarize value if role == "day_jul_2025"
scalar f33 = r(mean)
display "mean_jul_2025 = " %20.6f f33
* f34 = eve_dec_2025; expected 65198.540322580644
quietly summarize value if role == "eve_dec_2025"
scalar f34 = r(mean)
display "eve_dec_2025 = " %20.6f f34
* f35 = max_dec_2025; expected 75944.0
quietly summarize value if role == "day_dec_2025"
scalar f35 = r(max)
display "max_dec_2025 = " %20.6f f35
* f36 = mean_dec_2025; expected 60412.88575268817
quietly summarize value if role == "day_dec_2025"
scalar f36 = r(mean)
display "mean_dec_2025 = " %20.6f f36
* f37 = eve_jul_2026; expected 50460.73387096774
quietly summarize value if role == "eve_jul_2026"
scalar f37 = r(mean)
display "eve_jul_2026 = " %20.6f f37
* f38 = max_jul_2026; expected 57941.0
quietly summarize value if role == "day_jul_2026"
scalar f38 = r(max)
display "max_jul_2026 = " %20.6f f38
* f39 = mean_jul_2026; expected 46278.585349462366
quietly summarize value if role == "day_jul_2026"
scalar f39 = r(mean)
display "mean_jul_2026 = " %20.6f f39
* f40 = eve_ratio_2025; expected 1.3742139754543787
scalar f40 = f34/f31
display "eve_ratio_2025 = " %20.6f f40
* f41 = eve_dec_over_jul_2025; expected 37.42139754543787
scalar f41 = (f34/f31-1)*100
display "eve_dec_over_jul_2025 = " %20.6f f41
