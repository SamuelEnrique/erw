* Reprint the figures of question q57 of chain 920 from q57.csv (Stata; not run here).
* Did any grid ask people to save electricity this year, and how often against last year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q57.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ercot_2019; expected 1.0
quietly summarize value if role == "ercot_2019"
scalar f1 = r(sum)
display "ercot_2019 = " %20.6f f1
* f2 = ercot_2020; expected 0.0
quietly summarize value if role == "ercot_2020"
scalar f2 = r(sum)
display "ercot_2020 = " %20.6f f2
* f3 = ercot_2021; expected 4.0
quietly summarize value if role == "ercot_2021"
scalar f3 = r(sum)
display "ercot_2021 = " %20.6f f3
* f4 = ercot_2022; expected 4.0
quietly summarize value if role == "ercot_2022"
scalar f4 = r(sum)
display "ercot_2022 = " %20.6f f4
* f5 = ercot_2023; expected 13.0
quietly summarize value if role == "ercot_2023"
scalar f5 = r(sum)
display "ercot_2023 = " %20.6f f5
* f6 = ercot_2024; expected 2.0
quietly summarize value if role == "ercot_2024"
scalar f6 = r(sum)
display "ercot_2024 = " %20.6f f6
* f7 = ercot_2025; expected 0.0
quietly summarize value if role == "ercot_2025"
scalar f7 = r(sum)
display "ercot_2025 = " %20.6f f7
* f8 = ercot_2026; expected 0.0
quietly summarize value if role == "ercot_2026"
scalar f8 = r(sum)
display "ercot_2026 = " %20.6f f8
* f9 = caiso_2019; expected 1.0
quietly summarize value if role == "caiso_2019"
scalar f9 = r(sum)
display "caiso_2019 = " %20.6f f9
* f10 = caiso_2020; expected 28.0
quietly summarize value if role == "caiso_2020"
scalar f10 = r(sum)
display "caiso_2020 = " %20.6f f10
* f11 = caiso_2021; expected 8.0
quietly summarize value if role == "caiso_2021"
scalar f11 = r(sum)
display "caiso_2021 = " %20.6f f11
* f12 = caiso_2022; expected 11.0
quietly summarize value if role == "caiso_2022"
scalar f12 = r(sum)
display "caiso_2022 = " %20.6f f12
* f13 = caiso_2023; expected 0.0
quietly summarize value if role == "caiso_2023"
scalar f13 = r(sum)
display "caiso_2023 = " %20.6f f13
* f14 = caiso_2024; expected 0.0
quietly summarize value if role == "caiso_2024"
scalar f14 = r(sum)
display "caiso_2024 = " %20.6f f14
* f15 = caiso_2025; expected 0.0
quietly summarize value if role == "caiso_2025"
scalar f15 = r(sum)
display "caiso_2025 = " %20.6f f15
* f16 = caiso_2026; expected 0.0
quietly summarize value if role == "caiso_2026"
scalar f16 = r(sum)
display "caiso_2026 = " %20.6f f16
* f17 = caiso_2019_days; expected 1.0
quietly summarize value if role == "caiso_2019_days"
scalar f17 = r(N)
display "caiso_2019_days = " %20.6f f17
* f18 = caiso_2020_days; expected 10.0
quietly summarize value if role == "caiso_2020_days"
scalar f18 = r(N)
display "caiso_2020_days = " %20.6f f18
* f19 = caiso_2021_days; expected 8.0
quietly summarize value if role == "caiso_2021_days"
scalar f19 = r(N)
display "caiso_2021_days = " %20.6f f19
* f20 = caiso_2022_days; expected 11.0
quietly summarize value if role == "caiso_2022_days"
scalar f20 = r(N)
display "caiso_2022_days = " %20.6f f20
* f21 = ercot_2019_days; expected 1.0
quietly summarize value if role == "ercot_2019_days"
scalar f21 = r(N)
display "ercot_2019_days = " %20.6f f21
* f22 = ercot_2021_days; expected 4.0
quietly summarize value if role == "ercot_2021_days"
scalar f22 = r(N)
display "ercot_2021_days = " %20.6f f22
* f23 = ercot_2022_days; expected 3.0
quietly summarize value if role == "ercot_2022_days"
scalar f23 = r(N)
display "ercot_2022_days = " %20.6f f23
* f24 = ercot_2023_days; expected 12.0
quietly summarize value if role == "ercot_2023_days"
scalar f24 = r(N)
display "ercot_2023_days = " %20.6f f24
* f25 = ercot_2024_days; expected 2.0
quietly summarize value if role == "ercot_2024_days"
scalar f25 = r(N)
display "ercot_2024_days = " %20.6f f25
