* Reprint the figures of question q207 of chain 920 from q207.csv (Stata; not run here).
* Does the US send more propane abroad than it burns at home?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q207.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = exp_2017; expected 192159.0
quietly summarize value if role == "x2017"
scalar f1 = r(sum)
display "exp_2017 = " %20.6f f1
* f2 = use_2017; expected 169937.0
quietly summarize value if role == "u2017"
scalar f2 = r(sum)
display "use_2017 = " %20.6f f2
* f3 = ratio_2017; expected 1.1307661074398159
scalar f3 = f1/f2
display "ratio_2017 = " %20.6f f3
* f4 = exp_2018; expected 193806.0
quietly summarize value if role == "x2018"
scalar f4 = r(sum)
display "exp_2018 = " %20.6f f4
* f5 = use_2018; expected 188936.0
quietly summarize value if role == "u2018"
scalar f5 = r(sum)
display "use_2018 = " %20.6f f5
* f6 = ratio_2018; expected 1.0257759241224542
scalar f6 = f4/f5
display "ratio_2018 = " %20.6f f6
* f7 = exp_2019; expected 225579.0
quietly summarize value if role == "x2019"
scalar f7 = r(sum)
display "exp_2019 = " %20.6f f7
* f8 = use_2019; expected 178112.0
quietly summarize value if role == "u2019"
scalar f8 = r(sum)
display "use_2019 = " %20.6f f8
* f9 = ratio_2019; expected 1.2665008533956161
scalar f9 = f7/f8
display "ratio_2019 = " %20.6f f9
* f10 = exp_2020; expected 258182.0
quietly summarize value if role == "x2020"
scalar f10 = r(sum)
display "exp_2020 = " %20.6f f10
* f11 = use_2020; expected 171058.0
quietly summarize value if role == "u2020"
scalar f11 = r(sum)
display "use_2020 = " %20.6f f11
* f12 = ratio_2020; expected 1.5093243227443323
scalar f12 = f10/f11
display "ratio_2020 = " %20.6f f12
* f13 = exp_2021; expected 275630.0
quietly summarize value if role == "x2021"
scalar f13 = r(sum)
display "exp_2021 = " %20.6f f13
* f14 = use_2021; expected 175345.0
quietly summarize value if role == "u2021"
scalar f14 = r(sum)
display "use_2021 = " %20.6f f14
* f15 = ratio_2021; expected 1.5719296244546466
scalar f15 = f13/f14
display "ratio_2021 = " %20.6f f15
* f16 = exp_2022; expected 296331.0
quietly summarize value if role == "x2022"
scalar f16 = r(sum)
display "exp_2022 = " %20.6f f16
* f17 = use_2022; expected 177127.0
quietly summarize value if role == "u2022"
scalar f17 = r(sum)
display "use_2022 = " %20.6f f17
* f18 = ratio_2022; expected 1.672986049557662
scalar f18 = f16/f17
display "ratio_2022 = " %20.6f f18
* f19 = exp_2023; expected 332501.0
quietly summarize value if role == "x2023"
scalar f19 = r(sum)
display "exp_2023 = " %20.6f f19
* f20 = use_2023; expected 157492.0
quietly summarize value if role == "u2023"
scalar f20 = r(sum)
display "use_2023 = " %20.6f f20
* f21 = ratio_2023; expected 2.111224697127473
scalar f21 = f19/f20
display "ratio_2023 = " %20.6f f21
* f22 = exp_2024; expected 363688.0
quietly summarize value if role == "x2024"
scalar f22 = r(sum)
display "exp_2024 = " %20.6f f22
* f23 = use_2024; expected 163291.0
quietly summarize value if role == "u2024"
scalar f23 = r(sum)
display "use_2024 = " %20.6f f23
* f24 = ratio_2024; expected 2.227238488342897
scalar f24 = f22/f23
display "ratio_2024 = " %20.6f f24
* f25 = exp_2025; expected 375594.0
quietly summarize value if role == "x2025"
scalar f25 = r(sum)
display "exp_2025 = " %20.6f f25
* f26 = use_2025; expected 188958.0
quietly summarize value if role == "u2025"
scalar f26 = r(sum)
display "use_2025 = " %20.6f f26
* f27 = ratio_2025; expected 1.9877115549487188
scalar f27 = f25/f26
display "ratio_2025 = " %20.6f f27
* f28 = exp_2026; expected 410790.0
quietly summarize value if role == "x2026"
scalar f28 = r(sum)
display "exp_2026 = " %20.6f f28
* f29 = use_2026; expected 170117.0
quietly summarize value if role == "u2026"
scalar f29 = r(sum)
display "use_2026 = " %20.6f f29
* f30 = ratio_2026; expected 2.4147498486335874
scalar f30 = f28/f29
display "ratio_2026 = " %20.6f f30
* f31 = exp_pct; expected 113.77609167408238
scalar f31 = (f28/f1-1)*100
display "exp_pct = " %20.6f f31
* f32 = use_pct; expected 0.10592160624232072
scalar f32 = (f29/f2-1)*100
display "use_pct = " %20.6f f32
