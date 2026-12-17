* Reprint the figures of question q271 of chain 920 from q271.csv (Stata; not run here).
* How many gallons of gasoline does each American burn in a year, against the most ever?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q271.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = kbbl_2018; expected 3405079.0
quietly summarize value if role == "g2018"
scalar f1 = r(sum)
display "kbbl_2018 = " %20.6f f1
* f2 = pop_2018; expected 328529577.0
quietly summarize value if role == "pop2018"
scalar f2 = r(sum)
display "pop_2018 = " %20.6f f2
* f3 = counties_2018; expected 3143.0
quietly summarize value if role == "pop2018"
scalar f3 = r(N)
display "counties_2018 = " %20.6f f3
* f4 = gal_2018; expected 143013318000.0
scalar f4 = f1*42000
display "gal_2018 = " %20.6f f4
* f5 = gal_pp_2018; expected 435.3133721046979
scalar f5 = f4/f2
display "gal_pp_2018 = " %20.6f f5
* f6 = kbbl_2019; expected 3397909.0
quietly summarize value if role == "g2019"
scalar f6 = r(sum)
display "kbbl_2019 = " %20.6f f6
* f7 = pop_2019; expected 330226227.0
quietly summarize value if role == "pop2019"
scalar f7 = r(sum)
display "pop_2019 = " %20.6f f7
* f8 = counties_2019; expected 3143.0
quietly summarize value if role == "pop2019"
scalar f8 = r(N)
display "counties_2019 = " %20.6f f8
* f9 = gal_2019; expected 142712178000.0
scalar f9 = f6*42000
display "gal_2019 = " %20.6f f9
* f10 = gal_pp_2019; expected 432.16488071372964
scalar f10 = f9/f7
display "gal_pp_2019 = " %20.6f f10
* f11 = kbbl_2020; expected 2946016.0
quietly summarize value if role == "g2020"
scalar f11 = r(sum)
display "kbbl_2020 = " %20.6f f11
* f12 = pop_2020; expected 331578104.0
quietly summarize value if role == "pop2020"
scalar f12 = r(sum)
display "pop_2020 = " %20.6f f12
* f13 = counties_2020; expected 3144.0
quietly summarize value if role == "pop2020"
scalar f13 = r(N)
display "counties_2020 = " %20.6f f13
* f14 = gal_2020; expected 123732672000.0
scalar f14 = f11*42000
display "gal_2020 = " %20.6f f14
* f15 = gal_pp_2020; expected 373.162975803734
scalar f15 = f14/f12
display "gal_pp_2020 = " %20.6f f15
* f16 = kbbl_2021; expected 3217730.0
quietly summarize value if role == "g2021"
scalar f16 = r(sum)
display "kbbl_2021 = " %20.6f f16
* f17 = pop_2021; expected 332100166.0
quietly summarize value if role == "pop2021"
scalar f17 = r(sum)
display "pop_2021 = " %20.6f f17
* f18 = counties_2021; expected 3144.0
quietly summarize value if role == "pop2021"
scalar f18 = r(N)
display "counties_2021 = " %20.6f f18
* f19 = gal_2021; expected 135144660000.0
scalar f19 = f16*42000
display "gal_2021 = " %20.6f f19
* f20 = gal_pp_2021; expected 406.9394533214416
scalar f20 = f19/f17
display "gal_pp_2021 = " %20.6f f20
* f21 = kbbl_2022; expected 3215611.0
quietly summarize value if role == "g2022"
scalar f21 = r(sum)
display "kbbl_2022 = " %20.6f f21
* f22 = pop_2022; expected 333996304.0
quietly summarize value if role == "pop2022"
scalar f22 = r(sum)
display "pop_2022 = " %20.6f f22
* f23 = counties_2022; expected 3144.0
quietly summarize value if role == "pop2022"
scalar f23 = r(N)
display "counties_2022 = " %20.6f f23
* f24 = gal_2022; expected 135055662000.0
scalar f24 = f21*42000
display "gal_2022 = " %20.6f f24
* f25 = gal_pp_2022; expected 404.36274408593454
scalar f25 = f24/f22
display "gal_pp_2022 = " %20.6f f25
* f26 = kbbl_2023; expected 3264917.0
quietly summarize value if role == "g2023"
scalar f26 = r(sum)
display "kbbl_2023 = " %20.6f f26
* f27 = pop_2023; expected 336755052.0
quietly summarize value if role == "pop2023"
scalar f27 = r(sum)
display "pop_2023 = " %20.6f f27
* f28 = counties_2023; expected 3144.0
quietly summarize value if role == "pop2023"
scalar f28 = r(N)
display "counties_2023 = " %20.6f f28
* f29 = gal_2023; expected 137126514000.0
scalar f29 = f26*42000
display "gal_2023 = " %20.6f f29
* f30 = gal_pp_2023; expected 407.1995748411222
scalar f30 = f29/f27
display "gal_pp_2023 = " %20.6f f30
* f31 = kbbl_2024; expected 3281750.0
quietly summarize value if role == "g2024"
scalar f31 = r(sum)
display "kbbl_2024 = " %20.6f f31
* f32 = pop_2024; expected 340003797.0
quietly summarize value if role == "pop2024"
scalar f32 = r(sum)
display "pop_2024 = " %20.6f f32
* f33 = counties_2024; expected 3144.0
quietly summarize value if role == "pop2024"
scalar f33 = r(N)
display "counties_2024 = " %20.6f f33
* f34 = gal_2024; expected 137833500000.0
scalar f34 = f31*42000
display "gal_2024 = " %20.6f f34
* f35 = gal_pp_2024; expected 405.38811982737946
scalar f35 = f34/f32
display "gal_pp_2024 = " %20.6f f35
* f36 = kbbl_2025; expected 3261180.0
quietly summarize value if role == "g2025"
scalar f36 = r(sum)
display "kbbl_2025 = " %20.6f f36
* f37 = pop_2025; expected 341784857.0
quietly summarize value if role == "pop2025"
scalar f37 = r(sum)
display "pop_2025 = " %20.6f f37
* f38 = counties_2025; expected 3144.0
quietly summarize value if role == "pop2025"
scalar f38 = r(N)
display "counties_2025 = " %20.6f f38
* f39 = gal_2025; expected 136969560000.0
scalar f39 = f36*42000
display "gal_2025 = " %20.6f f39
* f40 = gal_pp_2025; expected 400.74788919042135
scalar f40 = f39/f37
display "gal_pp_2025 = " %20.6f f40
