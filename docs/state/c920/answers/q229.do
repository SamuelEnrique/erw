* Reprint the figures of question q229 of chain 920 from q229.csv (Stata; not run here).
* Is a unit of the country's electricity dirtier in winter than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q229.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = winter_2019; expected 396.55310000000003
quietly summarize value if role == "w2019"
scalar f1 = r(mean)
display "winter_2019 = " %20.6f f1
* f2 = summer_2019; expected 406.6268333333333
quietly summarize value if role == "s2019"
scalar f2 = r(mean)
display "summer_2019 = " %20.6f f2
* f3 = w_vs_s_2019; expected -2.477390203384666
scalar f3 = (f1/f2-1)*100
display "w_vs_s_2019 = " %20.6f f3
* f4 = dirtiest_2019; expected 2019-07
quietly summarize value if role == "all2019"
levelsof label if role == "all2019" & value == r(max), local(f4) clean
display "dirtiest_2019 = `f4'"
* f5 = cleanest_2019; expected 2019-04
quietly summarize value if role == "all2019"
levelsof label if role == "all2019" & value == r(min), local(f5) clean
display "cleanest_2019 = `f5'"
* f6 = max_2019; expected 419.9886
quietly summarize value if role == "all2019"
scalar f6 = r(max)
display "max_2019 = " %20.6f f6
* f7 = min_2019; expected 348.4116
quietly summarize value if role == "all2019"
scalar f7 = r(min)
display "min_2019 = " %20.6f f7
* f8 = winter_2020; expected 360.85429999999997
quietly summarize value if role == "w2020"
scalar f8 = r(mean)
display "winter_2020 = " %20.6f f8
* f9 = summer_2020; expected 399.6424333333334
quietly summarize value if role == "s2020"
scalar f9 = r(mean)
display "summer_2020 = " %20.6f f9
* f10 = w_vs_s_2020; expected -9.70570942875354
scalar f10 = (f8/f9-1)*100
display "w_vs_s_2020 = " %20.6f f10
* f11 = dirtiest_2020; expected 2020-08
quietly summarize value if role == "all2020"
levelsof label if role == "all2020" & value == r(max), local(f11) clean
display "dirtiest_2020 = `f11'"
* f12 = cleanest_2020; expected 2020-04
quietly summarize value if role == "all2020"
levelsof label if role == "all2020" & value == r(min), local(f12) clean
display "cleanest_2020 = `f12'"
* f13 = max_2020; expected 420.3811
quietly summarize value if role == "all2020"
scalar f13 = r(max)
display "max_2020 = " %20.6f f13
* f14 = min_2020; expected 315.7076
quietly summarize value if role == "all2020"
scalar f14 = r(min)
display "min_2020 = " %20.6f f14
* f15 = winter_2021; expected 382.9953333333333
quietly summarize value if role == "w2021"
scalar f15 = r(mean)
display "winter_2021 = " %20.6f f15
* f16 = summer_2021; expected 421.382
quietly summarize value if role == "s2021"
scalar f16 = r(mean)
display "summer_2021 = " %20.6f f16
* f17 = w_vs_s_2021; expected -9.10970726482544
scalar f17 = (f15/f16-1)*100
display "w_vs_s_2021 = " %20.6f f17
* f18 = dirtiest_2021; expected 2021-07
quietly summarize value if role == "all2021"
levelsof label if role == "all2021" & value == r(max), local(f18) clean
display "dirtiest_2021 = `f18'"
* f19 = cleanest_2021; expected 2021-12
quietly summarize value if role == "all2021"
levelsof label if role == "all2021" & value == r(min), local(f19) clean
display "cleanest_2021 = `f19'"
* f20 = max_2021; expected 431.5591
quietly summarize value if role == "all2021"
scalar f20 = r(max)
display "max_2021 = " %20.6f f20
* f21 = min_2021; expected 340.2178
quietly summarize value if role == "all2021"
scalar f21 = r(min)
display "min_2021 = " %20.6f f21
* f22 = winter_2022; expected 385.606
quietly summarize value if role == "w2022"
scalar f22 = r(mean)
display "winter_2022 = " %20.6f f22
* f23 = summer_2022; expected 394.8392666666667
quietly summarize value if role == "s2022"
scalar f23 = r(mean)
display "summer_2022 = " %20.6f f23
* f24 = w_vs_s_2022; expected -2.338487441894077
scalar f24 = (f22/f23-1)*100
display "w_vs_s_2022 = " %20.6f f24
* f25 = dirtiest_2022; expected 2022-08
quietly summarize value if role == "all2022"
levelsof label if role == "all2022" & value == r(max), local(f25) clean
display "dirtiest_2022 = `f25'"
* f26 = cleanest_2022; expected 2022-04
quietly summarize value if role == "all2022"
levelsof label if role == "all2022" & value == r(min), local(f26) clean
display "cleanest_2022 = `f26'"
* f27 = max_2022; expected 406.9545
quietly summarize value if role == "all2022"
scalar f27 = r(max)
display "max_2022 = " %20.6f f27
* f28 = min_2022; expected 334.735
quietly summarize value if role == "all2022"
scalar f28 = r(min)
display "min_2022 = " %20.6f f28
* f29 = winter_2023; expected 339.8327
quietly summarize value if role == "w2023"
scalar f29 = r(mean)
display "winter_2023 = " %20.6f f29
* f30 = summer_2023; expected 377.1638
quietly summarize value if role == "s2023"
scalar f30 = r(mean)
display "summer_2023 = " %20.6f f30
* f31 = w_vs_s_2023; expected -9.89784809676857
scalar f31 = (f29/f30-1)*100
display "w_vs_s_2023 = " %20.6f f31
* f32 = dirtiest_2023; expected 2023-08
quietly summarize value if role == "all2023"
levelsof label if role == "all2023" & value == r(max), local(f32) clean
display "dirtiest_2023 = `f32'"
* f33 = cleanest_2023; expected 2023-04
quietly summarize value if role == "all2023"
levelsof label if role == "all2023" & value == r(min), local(f33) clean
display "cleanest_2023 = `f33'"
* f34 = max_2023; expected 388.4901
quietly summarize value if role == "all2023"
scalar f34 = r(max)
display "max_2023 = " %20.6f f34
* f35 = min_2023; expected 309.0189
quietly summarize value if role == "all2023"
scalar f35 = r(min)
display "min_2023 = " %20.6f f35
* f36 = winter_2024; expected 350.8421333333333
quietly summarize value if role == "w2024"
scalar f36 = r(mean)
display "winter_2024 = " %20.6f f36
* f37 = summer_2024; expected 364.7343
quietly summarize value if role == "s2024"
scalar f37 = r(mean)
display "summer_2024 = " %20.6f f37
* f38 = w_vs_s_2024; expected -3.808845690319418
scalar f38 = (f36/f37-1)*100
display "w_vs_s_2024 = " %20.6f f38
* f39 = dirtiest_2024; expected 2024-01
quietly summarize value if role == "all2024"
levelsof label if role == "all2024" & value == r(max), local(f39) clean
display "dirtiest_2024 = `f39'"
* f40 = cleanest_2024; expected 2024-04
quietly summarize value if role == "all2024"
levelsof label if role == "all2024" & value == r(min), local(f40) clean
display "cleanest_2024 = `f40'"
* f41 = max_2024; expected 383.2449
quietly summarize value if role == "all2024"
scalar f41 = r(max)
display "max_2024 = " %20.6f f41
* f42 = min_2024; expected 289.9259
quietly summarize value if role == "all2024"
scalar f42 = r(min)
display "min_2024 = " %20.6f f42
* f43 = winter_2025; expected 362.6845
quietly summarize value if role == "w2025"
scalar f43 = r(mean)
display "winter_2025 = " %20.6f f43
* f44 = summer_2025; expected 365.17533333333336
quietly summarize value if role == "s2025"
scalar f44 = r(mean)
display "summer_2025 = " %20.6f f44
* f45 = w_vs_s_2025; expected -0.6820924377878734
scalar f45 = (f43/f44-1)*100
display "w_vs_s_2025 = " %20.6f f45
* f46 = dirtiest_2025; expected 2025-01
quietly summarize value if role == "all2025"
levelsof label if role == "all2025" & value == r(max), local(f46) clean
display "dirtiest_2025 = `f46'"
* f47 = cleanest_2025; expected 2025-04
quietly summarize value if role == "all2025"
levelsof label if role == "all2025" & value == r(min), local(f47) clean
display "cleanest_2025 = `f47'"
* f48 = max_2025; expected 382.8671
quietly summarize value if role == "all2025"
scalar f48 = r(max)
display "max_2025 = " %20.6f f48
* f49 = min_2025; expected 299.8092
quietly summarize value if role == "all2025"
scalar f49 = r(min)
display "min_2025 = " %20.6f f49
