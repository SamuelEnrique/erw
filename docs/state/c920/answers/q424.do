* Reprint the figures of question q424 of chain 920 from q424.csv (Stata; not run here).
* In New Zealand, where Christmas falls in summer, does December use less power than June?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q424.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec_2015; expected 3349053.0
quietly summarize value if role == "dec2015"
assert r(N) == 1
scalar f1 = r(mean)
display "dec_2015 = " %20.6f f1
* f2 = jun_2015; expected 3597753.0
quietly summarize value if role == "jun2015"
assert r(N) == 1
scalar f2 = r(mean)
display "jun_2015 = " %20.6f f2
* f3 = dec_day_2015; expected 108033.96774193548
scalar f3 = f1*0.03225806451612903
display "dec_day_2015 = " %20.6f f3
* f4 = jun_day_2015; expected 119925.09999999999
scalar f4 = f2*0.03333333333333333
display "jun_day_2015 = " %20.6f f4
* f5 = dec_2016; expected 3266511.0
quietly summarize value if role == "dec2016"
assert r(N) == 1
scalar f5 = r(mean)
display "dec_2016 = " %20.6f f5
* f6 = jun_2016; expected 3519591.0
quietly summarize value if role == "jun2016"
assert r(N) == 1
scalar f6 = r(mean)
display "jun_2016 = " %20.6f f6
* f7 = dec_day_2016; expected 105371.32258064515
scalar f7 = f5*0.03225806451612903
display "dec_day_2016 = " %20.6f f7
* f8 = jun_day_2016; expected 117319.7
scalar f8 = f6*0.03333333333333333
display "jun_day_2016 = " %20.6f f8
* f9 = dec_2017; expected 3342395.0
quietly summarize value if role == "dec2017"
assert r(N) == 1
scalar f9 = r(mean)
display "dec_2017 = " %20.6f f9
* f10 = jun_2017; expected 3600271.0
quietly summarize value if role == "jun2017"
assert r(N) == 1
scalar f10 = r(mean)
display "jun_2017 = " %20.6f f10
* f11 = dec_day_2017; expected 107819.19354838709
scalar f11 = f9*0.03225806451612903
display "dec_day_2017 = " %20.6f f11
* f12 = jun_day_2017; expected 120009.03333333333
scalar f12 = f10*0.03333333333333333
display "jun_day_2017 = " %20.6f f12
* f13 = dec_2018; expected 3190955.0
quietly summarize value if role == "dec2018"
assert r(N) == 1
scalar f13 = r(mean)
display "dec_2018 = " %20.6f f13
* f14 = jun_2018; expected 3715167.0
quietly summarize value if role == "jun2018"
assert r(N) == 1
scalar f14 = r(mean)
display "jun_2018 = " %20.6f f14
* f15 = dec_day_2018; expected 102934.03225806452
scalar f15 = f13*0.03225806451612903
display "dec_day_2018 = " %20.6f f15
* f16 = jun_day_2018; expected 123838.9
scalar f16 = f14*0.03333333333333333
display "jun_day_2018 = " %20.6f f16
* f17 = dec_2019; expected 3348963.0
quietly summarize value if role == "dec2019"
assert r(N) == 1
scalar f17 = r(mean)
display "dec_2019 = " %20.6f f17
* f18 = jun_2019; expected 3644598.0
quietly summarize value if role == "jun2019"
assert r(N) == 1
scalar f18 = r(mean)
display "jun_2019 = " %20.6f f18
* f19 = dec_day_2019; expected 108031.06451612903
scalar f19 = f17*0.03225806451612903
display "dec_day_2019 = " %20.6f f19
* f20 = jun_day_2019; expected 121486.59999999999
scalar f20 = f18*0.03333333333333333
display "jun_day_2019 = " %20.6f f20
* f21 = dec_2020; expected 3319776.0
quietly summarize value if role == "dec2020"
assert r(N) == 1
scalar f21 = r(mean)
display "dec_2020 = " %20.6f f21
* f22 = jun_2020; expected 3601587.0
quietly summarize value if role == "jun2020"
assert r(N) == 1
scalar f22 = r(mean)
display "jun_2020 = " %20.6f f22
* f23 = dec_day_2020; expected 107089.54838709677
scalar f23 = f21*0.03225806451612903
display "dec_day_2020 = " %20.6f f23
* f24 = jun_day_2020; expected 120052.9
scalar f24 = f22*0.03333333333333333
display "jun_day_2020 = " %20.6f f24
* f25 = dec_2021; expected 3250744.0
quietly summarize value if role == "dec2021"
assert r(N) == 1
scalar f25 = r(mean)
display "dec_2021 = " %20.6f f25
* f26 = jun_2021; expected 3620248.0
quietly summarize value if role == "jun2021"
assert r(N) == 1
scalar f26 = r(mean)
display "jun_2021 = " %20.6f f26
* f27 = dec_day_2021; expected 104862.70967741935
scalar f27 = f25*0.03225806451612903
display "dec_day_2021 = " %20.6f f27
* f28 = jun_day_2021; expected 120674.93333333333
scalar f28 = f26*0.03333333333333333
display "jun_day_2021 = " %20.6f f28
* f29 = dec_2022; expected 3235090.0
quietly summarize value if role == "dec2022"
assert r(N) == 1
scalar f29 = r(mean)
display "dec_2022 = " %20.6f f29
* f30 = jun_2022; expected 3626541.0
quietly summarize value if role == "jun2022"
assert r(N) == 1
scalar f30 = r(mean)
display "jun_2022 = " %20.6f f30
* f31 = dec_day_2022; expected 104357.74193548386
scalar f31 = f29*0.03225806451612903
display "dec_day_2022 = " %20.6f f31
* f32 = jun_day_2022; expected 120884.7
scalar f32 = f30*0.03333333333333333
display "jun_day_2022 = " %20.6f f32
* f33 = dec_2023; expected 3335208.0
quietly summarize value if role == "dec2023"
assert r(N) == 1
scalar f33 = r(mean)
display "dec_2023 = " %20.6f f33
* f34 = jun_2023; expected 3637720.0
quietly summarize value if role == "jun2023"
assert r(N) == 1
scalar f34 = r(mean)
display "jun_2023 = " %20.6f f34
* f35 = dec_day_2023; expected 107587.35483870968
scalar f35 = f33*0.03225806451612903
display "dec_day_2023 = " %20.6f f35
* f36 = jun_day_2023; expected 121257.33333333333
scalar f36 = f34*0.03333333333333333
display "jun_day_2023 = " %20.6f f36
* f37 = dec_2024; expected 3288483.0
quietly summarize value if role == "dec2024"
assert r(N) == 1
scalar f37 = r(mean)
display "dec_2024 = " %20.6f f37
* f38 = jun_2024; expected 3581222.0
quietly summarize value if role == "jun2024"
assert r(N) == 1
scalar f38 = r(mean)
display "jun_2024 = " %20.6f f38
* f39 = dec_day_2024; expected 106080.09677419355
scalar f39 = f37*0.03225806451612903
display "dec_day_2024 = " %20.6f f39
* f40 = jun_day_2024; expected 119374.06666666667
scalar f40 = f38*0.03333333333333333
display "jun_day_2024 = " %20.6f f40
* f41 = dec_2025; expected 3349643.0
quietly summarize value if role == "dec2025"
assert r(N) == 1
scalar f41 = r(mean)
display "dec_2025 = " %20.6f f41
* f42 = jun_2025; expected 3620116.0
quietly summarize value if role == "jun2025"
assert r(N) == 1
scalar f42 = r(mean)
display "jun_2025 = " %20.6f f42
* f43 = dec_day_2025; expected 108053.0
scalar f43 = f41*0.03225806451612903
display "dec_day_2025 = " %20.6f f43
* f44 = jun_day_2025; expected 120670.53333333333
scalar f44 = f42*0.03333333333333333
display "jun_day_2025 = " %20.6f f44
* f45 = jun_2026; expected 3618824.0
quietly summarize value if role == "jun2026"
assert r(N) == 1
scalar f45 = r(mean)
display "jun_2026 = " %20.6f f45
* f46 = dec_over_jun_day_2025; expected -10.456184276967917
scalar f46 = (f43/f44-1)*100
display "dec_over_jun_day_2025 = " %20.6f f46
* f47 = max_month_mwh_2025; expected 3962031.0
quietly summarize value if role == "m2025"
scalar f47 = r(max)
display "max_month_mwh_2025 = " %20.6f f47
