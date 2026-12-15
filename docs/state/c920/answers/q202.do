* Reprint the figures of question q202 of chain 920 from q202.csv (Stata; not run here).
* In Texas, was wholesale power on Thanksgiving Day 2026 cheaper than on the Thursdays around it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q202.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = t_2015; expected 15.9724
quietly summarize value if role == "t2015"
assert r(N) == 1
scalar f1 = r(mean)
display "t_2015 = " %20.6f f1
* f2 = a_2015; expected 19.24295
quietly summarize value if role == "a2015"
scalar f2 = r(mean)
display "a_2015 = " %20.6f f2
* f3 = pct_2015; expected -16.99609467363372
scalar f3 = (f1/f2-1)*100
display "pct_2015 = " %20.6f f3
* f4 = t_2016; expected 18.1522
quietly summarize value if role == "t2016"
assert r(N) == 1
scalar f4 = r(mean)
display "t_2016 = " %20.6f f4
* f5 = a_2016; expected 18.288875
quietly summarize value if role == "a2016"
scalar f5 = r(mean)
display "a_2016 = " %20.6f f5
* f6 = pct_2016; expected -0.7473122321629999
scalar f6 = (f4/f5-1)*100
display "pct_2016 = " %20.6f f6
* f7 = t_2017; expected 19.0719
quietly summarize value if role == "t2017"
assert r(N) == 1
scalar f7 = r(mean)
display "t_2017 = " %20.6f f7
* f8 = a_2017; expected 32.460325
quietly summarize value if role == "a2017"
scalar f8 = r(mean)
display "a_2017 = " %20.6f f8
* f9 = pct_2017; expected -41.24550508967485
scalar f9 = (f7/f8-1)*100
display "pct_2017 = " %20.6f f9
* f10 = t_2018; expected 24.7427
quietly summarize value if role == "t2018"
assert r(N) == 1
scalar f10 = r(mean)
display "t_2018 = " %20.6f f10
* f11 = a_2018; expected 35.838575
quietly summarize value if role == "a2018"
scalar f11 = r(mean)
display "a_2018 = " %20.6f f11
* f12 = pct_2018; expected -30.96070365520951
scalar f12 = (f10/f11-1)*100
display "pct_2018 = " %20.6f f12
* f13 = t_2019; expected 38.737
quietly summarize value if role == "t2019"
assert r(N) == 1
scalar f13 = r(mean)
display "t_2019 = " %20.6f f13
* f14 = a_2019; expected 21.252425
quietly summarize value if role == "a2019"
scalar f14 = r(mean)
display "a_2019 = " %20.6f f14
* f15 = pct_2019; expected 82.27096437230105
scalar f15 = (f13/f14-1)*100
display "pct_2019 = " %20.6f f15
* f16 = t_2020; expected 46.7682
quietly summarize value if role == "t2020"
assert r(N) == 1
scalar f16 = r(mean)
display "t_2020 = " %20.6f f16
* f17 = a_2020; expected 17.802275
quietly summarize value if role == "a2020"
scalar f17 = r(mean)
display "a_2020 = " %20.6f f17
* f18 = pct_2020; expected 162.70912004224178
scalar f18 = (f16/f17-1)*100
display "pct_2020 = " %20.6f f18
* f19 = t_2021; expected 24.4792
quietly summarize value if role == "t2021"
assert r(N) == 1
scalar f19 = r(mean)
display "t_2021 = " %20.6f f19
* f20 = a_2021; expected 35.9928
quietly summarize value if role == "a2021"
scalar f20 = r(mean)
display "a_2021 = " %20.6f f20
* f21 = pct_2021; expected -31.98861994621147
scalar f21 = (f19/f20-1)*100
display "pct_2021 = " %20.6f f21
* f22 = t_2022; expected 53.0922
quietly summarize value if role == "t2022"
assert r(N) == 1
scalar f22 = r(mean)
display "t_2022 = " %20.6f f22
* f23 = a_2022; expected 44.236175
quietly summarize value if role == "a2022"
scalar f23 = r(mean)
display "a_2022 = " %20.6f f23
* f24 = pct_2022; expected 20.019870614943525
scalar f24 = (f22/f23-1)*100
display "pct_2022 = " %20.6f f24
* f25 = t_2023; expected 18.9888
quietly summarize value if role == "t2023"
assert r(N) == 1
scalar f25 = r(mean)
display "t_2023 = " %20.6f f25
* f26 = a_2023; expected 22.12095
quietly summarize value if role == "a2023"
scalar f26 = r(mean)
display "a_2023 = " %20.6f f26
* f27 = pct_2023; expected -14.159202023421235
scalar f27 = (f25/f26-1)*100
display "pct_2023 = " %20.6f f27
* f28 = t_2024; expected 28.8936
quietly summarize value if role == "t2024"
assert r(N) == 1
scalar f28 = r(mean)
display "t_2024 = " %20.6f f28
* f29 = a_2024; expected 24.158175
quietly summarize value if role == "a2024"
scalar f29 = r(mean)
display "a_2024 = " %20.6f f29
* f30 = pct_2024; expected 19.601749718263072
scalar f30 = (f28/f29-1)*100
display "pct_2024 = " %20.6f f30
* f31 = t_2025; expected 30.2031
quietly summarize value if role == "t2025"
assert r(N) == 1
scalar f31 = r(mean)
display "t_2025 = " %20.6f f31
* f32 = a_2025; expected 36.75925
quietly summarize value if role == "a2025"
scalar f32 = r(mean)
display "a_2025 = " %20.6f f32
* f33 = pct_2025; expected -17.835374769615818
scalar f33 = (f31/f32-1)*100
display "pct_2025 = " %20.6f f33
* f34 = t_2026; expected 26.4154
quietly summarize value if role == "t2026"
assert r(N) == 1
scalar f34 = r(mean)
display "t_2026 = " %20.6f f34
* f35 = a_2026; expected 27.813499999999998
quietly summarize value if role == "a2026"
scalar f35 = r(mean)
display "a_2026 = " %20.6f f35
* f36 = pct_2026; expected -5.0266956693691744
scalar f36 = (f34/f35-1)*100
display "pct_2026 = " %20.6f f36
* f37 = cheapest_thursday_2026; expected 2026-12-10
quietly summarize value if role == "th26"
levelsof label if role == "th26" & value == r(min), local(f37) clean
display "cheapest_thursday_2026 = `f37'"
* f38 = dearest_thursday_2026; expected 2026-11-12
quietly summarize value if role == "th26"
levelsof label if role == "th26" & value == r(max), local(f38) clean
display "dearest_thursday_2026 = `f38'"
* f39 = da_t_2026; expected 33.3513
quietly summarize value if role == "tda"
assert r(N) == 1
scalar f39 = r(mean)
display "da_t_2026 = " %20.6f f39
* f40 = da_a_2026; expected 28.87585
quietly summarize value if role == "ada"
scalar f40 = r(mean)
display "da_a_2026 = " %20.6f f40
* f41 = da_pct_2026; expected 15.498937693609015
scalar f41 = (f39/f40-1)*100
display "da_pct_2026 = " %20.6f f41
