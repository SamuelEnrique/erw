* Reprint the figures of question q364 of chain 920 from q364.csv (Stata; not run here).
* How many acres burned in American wildfires in 2025, against 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q364.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = acres_2015; expected 11809194.37
quietly summarize value if role == "y2015"
scalar f1 = r(sum)
display "acres_2015 = " %20.6f f1
* f2 = n_2015; expected 630.0
quietly summarize value if role == "y2015"
scalar f2 = r(N)
display "n_2015 = " %20.6f f2
* f3 = max_2015; expected 498043.0
quietly summarize value if role == "y2015"
scalar f3 = r(max)
display "max_2015 = " %20.6f f3
* f4 = max_at_2015; expected Tanana Area Fires; US-AK
quietly summarize value if role == "y2015"
levelsof label if role == "y2015" & value == r(max), local(f4) clean
display "max_at_2015 = `f4'"
* f5 = acres_2016; expected 4213542.56
quietly summarize value if role == "y2016"
scalar f5 = r(sum)
display "acres_2016 = " %20.6f f5
* f6 = n_2016; expected 508.0
quietly summarize value if role == "y2016"
scalar f6 = r(N)
display "n_2016 = " %20.6f f6
* f7 = max_2016; expected 367740.0
quietly summarize value if role == "y2016"
scalar f7 = r(max)
display "max_2016 = " %20.6f f7
* f8 = max_at_2016; expected Anderson Creek Fire; US-OK
quietly summarize value if role == "y2016"
levelsof label if role == "y2016" & value == r(max), local(f8) clean
display "max_at_2016 = `f8'"
* f9 = acres_2017; expected 9908819.58
quietly summarize value if role == "y2017"
scalar f9 = r(sum)
display "acres_2017 = " %20.6f f9
* f10 = n_2017; expected 664.0
quietly summarize value if role == "y2017"
scalar f10 = r(N)
display "n_2017 = " %20.6f f10
* f11 = max_2017; expected 662700.0
quietly summarize value if role == "y2017"
scalar f11 = r(max)
display "max_2017 = " %20.6f f11
* f12 = max_at_2017; expected OKS - Starbuck; US-OK
quietly summarize value if role == "y2017"
levelsof label if role == "y2017" & value == r(max), local(f12) clean
display "max_at_2017 = `f12'"
* f13 = acres_2018; expected 7376714.9
quietly summarize value if role == "y2018"
scalar f13 = r(sum)
display "acres_2018 = " %20.6f f13
* f14 = n_2018; expected 552.0
quietly summarize value if role == "y2018"
scalar f14 = r(N)
display "n_2018 = " %20.6f f14
* f15 = max_2018; expected 416821.0
quietly summarize value if role == "y2018"
scalar f15 = r(max)
display "max_2018 = " %20.6f f15
* f16 = max_at_2018; expected Martin; US-NV
quietly summarize value if role == "y2018"
levelsof label if role == "y2018" & value == r(max), local(f16) clean
display "max_at_2018 = `f16'"
* f17 = acres_2019; expected 4393744.86
quietly summarize value if role == "y2019"
scalar f17 = r(sum)
display "acres_2019 = " %20.6f f17
* f18 = n_2019; expected 376.0
quietly summarize value if role == "y2019"
scalar f18 = r(N)
display "n_2019 = " %20.6f f18
* f19 = max_2019; expected 308923.0
quietly summarize value if role == "y2019"
scalar f19 = r(max)
display "max_2019 = " %20.6f f19
* f20 = max_at_2019; expected Old Grouch Top; US-AK
quietly summarize value if role == "y2019"
levelsof label if role == "y2019" & value == r(max), local(f20) clean
display "max_at_2019 = `f20'"
* f21 = acres_2020; expected 10267244.63
quietly summarize value if role == "y2020"
scalar f21 = r(sum)
display "acres_2020 = " %20.6f f21
* f22 = n_2020; expected 506.0
quietly summarize value if role == "y2020"
scalar f22 = r(N)
display "n_2020 = " %20.6f f22
* f23 = max_2020; expected 589368.0
quietly summarize value if role == "y2020"
scalar f23 = r(max)
display "max_2020 = " %20.6f f23
* f24 = max_at_2020; expected DOE; US-CA
quietly summarize value if role == "y2020"
levelsof label if role == "y2020" & value == r(max), local(f24) clean
display "max_at_2020 = `f24'"
* f25 = acres_2021; expected 6967132.08
quietly summarize value if role == "y2021"
scalar f25 = r(sum)
display "acres_2021 = " %20.6f f25
* f26 = n_2021; expected 419.0
quietly summarize value if role == "y2021"
scalar f26 = r(N)
display "n_2021 = " %20.6f f26
* f27 = max_2021; expected 963309.0
quietly summarize value if role == "y2021"
scalar f27 = r(max)
display "max_2021 = " %20.6f f27
* f28 = max_at_2021; expected DIXIE; US-CA
quietly summarize value if role == "y2021"
levelsof label if role == "y2021" & value == r(max), local(f28) clean
display "max_at_2021 = `f28'"
* f29 = acres_2022; expected 6852959.99
quietly summarize value if role == "y2022"
scalar f29 = r(sum)
display "acres_2022 = " %20.6f f29
* f30 = n_2022; expected 543.0
quietly summarize value if role == "y2022"
scalar f30 = r(N)
display "n_2022 = " %20.6f f30
* f31 = max_2022; expected 341735.0
quietly summarize value if role == "y2022"
scalar f31 = r(max)
display "max_2022 = " %20.6f f31
* f32 = max_at_2022; expected Hermits Peak; US-NM
quietly summarize value if role == "y2022"
levelsof label if role == "y2022" & value == r(max), local(f32) clean
display "max_at_2022 = `f32'"
* f33 = acres_2023; expected 2184947.27
quietly summarize value if role == "y2023"
scalar f33 = r(sum)
display "acres_2023 = " %20.6f f33
* f34 = n_2023; expected 365.0
quietly summarize value if role == "y2023"
scalar f34 = r(N)
display "n_2023 = " %20.6f f34
* f35 = max_2023; expected 135000.0
quietly summarize value if role == "y2023"
scalar f35 = r(max)
display "max_2023 = " %20.6f f35
* f36 = max_at_2023; expected MILE 31; US-FL
quietly summarize value if role == "y2023"
levelsof label if role == "y2023" & value == r(max), local(f36) clean
display "max_at_2023 = `f36'"
* f37 = acres_2024; expected 8389786.59
quietly summarize value if role == "y2024"
scalar f37 = r(sum)
display "acres_2024 = " %20.6f f37
* f38 = n_2024; expected 584.0
quietly summarize value if role == "y2024"
scalar f38 = r(N)
display "n_2024 = " %20.6f f38
* f39 = max_2024; expected 1054150.0
quietly summarize value if role == "y2024"
scalar f39 = r(max)
display "max_2024 = " %20.6f f39
* f40 = max_at_2024; expected Smokehouse Creek; US-TX
quietly summarize value if role == "y2024"
levelsof label if role == "y2024" & value == r(max), local(f40) clean
display "max_at_2024 = `f40'"
* f41 = acres_2025; expected 4467912.63
quietly summarize value if role == "y2025"
scalar f41 = r(sum)
display "acres_2025 = " %20.6f f41
* f42 = n_2025; expected 461.0
quietly summarize value if role == "y2025"
scalar f42 = r(N)
display "n_2025 = " %20.6f f42
* f43 = max_2025; expected 145504.0
quietly summarize value if role == "y2025"
scalar f43 = r(max)
display "max_2025 = " %20.6f f43
* f44 = max_at_2025; expected Dragon Bravo; US-AZ
quietly summarize value if role == "y2025"
levelsof label if role == "y2025" & value == r(max), local(f44) clean
display "max_at_2025 = `f44'"
* f45 = acres_2026; expected 8320364.38
quietly summarize value if role == "y2026"
scalar f45 = r(sum)
display "acres_2026 = " %20.6f f45
* f46 = n_2026; expected 590.0
quietly summarize value if role == "y2026"
scalar f46 = r(N)
display "n_2026 = " %20.6f f46
* f47 = max_2026; expected 642029.0
quietly summarize value if role == "y2026"
scalar f47 = r(max)
display "max_2026 = " %20.6f f47
* f48 = max_at_2026; expected Morrill; US-NE
quietly summarize value if role == "y2026"
levelsof label if role == "y2026" & value == r(max), local(f48) clean
display "max_at_2026 = `f48'"
