* Reprint the figures of question q218 of chain 920 from q218.csv (Stata; not run here).
* Does the US buy electricity from Mexico, or sell it, and how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q218.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mex_2019; expected 1752631.0
quietly summarize value if role == "mx2019"
scalar f1 = r(sum)
display "mex_2019 = " %20.6f f1
* f2 = days_2019; expected 365.0
quietly summarize value if role == "mx2019"
scalar f2 = r(N)
display "days_2019 = " %20.6f f2
* f3 = days_out_2019; expected 327.0
quietly summarize value if role == "mxo2019"
scalar f3 = r(N)
display "days_out_2019 = " %20.6f f3
* f4 = mex_2020; expected 499698.0
quietly summarize value if role == "mx2020"
scalar f4 = r(sum)
display "mex_2020 = " %20.6f f4
* f5 = days_2020; expected 366.0
quietly summarize value if role == "mx2020"
scalar f5 = r(N)
display "days_2020 = " %20.6f f5
* f6 = days_out_2020; expected 300.0
quietly summarize value if role == "mxo2020"
scalar f6 = r(N)
display "days_out_2020 = " %20.6f f6
* f7 = mex_2021; expected 499655.0
quietly summarize value if role == "mx2021"
scalar f7 = r(sum)
display "mex_2021 = " %20.6f f7
* f8 = days_2021; expected 365.0
quietly summarize value if role == "mx2021"
scalar f8 = r(N)
display "days_2021 = " %20.6f f8
* f9 = days_out_2021; expected 305.0
quietly summarize value if role == "mxo2021"
scalar f9 = r(N)
display "days_out_2021 = " %20.6f f9
* f10 = mex_2022; expected 1149824.0
quietly summarize value if role == "mx2022"
scalar f10 = r(sum)
display "mex_2022 = " %20.6f f10
* f11 = days_2022; expected 365.0
quietly summarize value if role == "mx2022"
scalar f11 = r(N)
display "days_2022 = " %20.6f f11
* f12 = days_out_2022; expected 309.0
quietly summarize value if role == "mxo2022"
scalar f12 = r(N)
display "days_out_2022 = " %20.6f f12
* f13 = mex_2023; expected 1028398.0
quietly summarize value if role == "mx2023"
scalar f13 = r(sum)
display "mex_2023 = " %20.6f f13
* f14 = days_2023; expected 365.0
quietly summarize value if role == "mx2023"
scalar f14 = r(N)
display "days_2023 = " %20.6f f14
* f15 = days_out_2023; expected 318.0
quietly summarize value if role == "mxo2023"
scalar f15 = r(N)
display "days_out_2023 = " %20.6f f15
* f16 = mex_2024; expected 1616574.0
quietly summarize value if role == "mx2024"
scalar f16 = r(sum)
display "mex_2024 = " %20.6f f16
* f17 = days_2024; expected 366.0
quietly summarize value if role == "mx2024"
scalar f17 = r(N)
display "days_2024 = " %20.6f f17
* f18 = days_out_2024; expected 358.0
quietly summarize value if role == "mxo2024"
scalar f18 = r(N)
display "days_out_2024 = " %20.6f f18
* f19 = mex_2025; expected 1292043.0
quietly summarize value if role == "mx2025"
scalar f19 = r(sum)
display "mex_2025 = " %20.6f f19
* f20 = days_2025; expected 318.0
quietly summarize value if role == "mx2025"
scalar f20 = r(N)
display "days_2025 = " %20.6f f20
* f21 = days_out_2025; expected 317.0
quietly summarize value if role == "mxo2025"
scalar f21 = r(N)
display "days_out_2025 = " %20.6f f21
* f22 = mex_2026; expected 907707.0
quietly summarize value if role == "mx2026"
scalar f22 = r(sum)
display "mex_2026 = " %20.6f f22
* f23 = days_2026; expected 341.0
quietly summarize value if role == "mx2026"
scalar f23 = r(N)
display "days_2026 = " %20.6f f23
* f24 = days_out_2026; expected 298.0
quietly summarize value if role == "mxo2026"
scalar f24 = r(N)
display "days_out_2026 = " %20.6f f24
* f25 = can_2026; expected -20106514.0
quietly summarize value if role == "can26"
scalar f25 = r(sum)
display "can_2026 = " %20.6f f25
* f26 = can_days_2026; expected 341.0
quietly summarize value if role == "can26"
scalar f26 = r(N)
display "can_days_2026 = " %20.6f f26
