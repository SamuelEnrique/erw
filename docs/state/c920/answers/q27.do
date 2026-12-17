* Reprint the figures of question q27 of chain 920 from q27.csv (Stata; not run here).
* Were there more hours this year when power in Texas was free or cost less than nothing?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q27.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = HB_WEST_2019; expected 323.0
quietly summarize value if role == "HB_WEST_2019"
scalar f1 = r(sum)
display "HB_WEST_2019 = " %20.6f f1
* f2 = HB_WEST_2020; expected 615.75
quietly summarize value if role == "HB_WEST_2020"
scalar f2 = r(sum)
display "HB_WEST_2020 = " %20.6f f2
* f3 = HB_WEST_2021; expected 648.75
quietly summarize value if role == "HB_WEST_2021"
scalar f3 = r(sum)
display "HB_WEST_2021 = " %20.6f f3
* f4 = HB_WEST_2022; expected 966.25
quietly summarize value if role == "HB_WEST_2022"
scalar f4 = r(sum)
display "HB_WEST_2022 = " %20.6f f4
* f5 = HB_WEST_2023; expected 672.25
quietly summarize value if role == "HB_WEST_2023"
scalar f5 = r(sum)
display "HB_WEST_2023 = " %20.6f f5
* f6 = HB_WEST_2024; expected 836.75
quietly summarize value if role == "HB_WEST_2024"
scalar f6 = r(sum)
display "HB_WEST_2024 = " %20.6f f6
* f7 = HB_WEST_2025; expected 602.0
quietly summarize value if role == "HB_WEST_2025"
scalar f7 = r(sum)
display "HB_WEST_2025 = " %20.6f f7
* f8 = HB_WEST_2026; expected 1021.75
quietly summarize value if role == "HB_WEST_2026"
scalar f8 = r(sum)
display "HB_WEST_2026 = " %20.6f f8
* f9 = HB_HOUSTON_2019; expected 36.0
quietly summarize value if role == "HB_HOUSTON_2019"
scalar f9 = r(sum)
display "HB_HOUSTON_2019 = " %20.6f f9
* f10 = HB_HOUSTON_2020; expected 75.75
quietly summarize value if role == "HB_HOUSTON_2020"
scalar f10 = r(sum)
display "HB_HOUSTON_2020 = " %20.6f f10
* f11 = HB_HOUSTON_2021; expected 139.75
quietly summarize value if role == "HB_HOUSTON_2021"
scalar f11 = r(sum)
display "HB_HOUSTON_2021 = " %20.6f f11
* f12 = HB_HOUSTON_2022; expected 67.5
quietly summarize value if role == "HB_HOUSTON_2022"
scalar f12 = r(sum)
display "HB_HOUSTON_2022 = " %20.6f f12
* f13 = HB_HOUSTON_2023; expected 111.5
quietly summarize value if role == "HB_HOUSTON_2023"
scalar f13 = r(sum)
display "HB_HOUSTON_2023 = " %20.6f f13
* f14 = HB_HOUSTON_2024; expected 115.5
quietly summarize value if role == "HB_HOUSTON_2024"
scalar f14 = r(sum)
display "HB_HOUSTON_2024 = " %20.6f f14
* f15 = HB_HOUSTON_2025; expected 141.25
quietly summarize value if role == "HB_HOUSTON_2025"
scalar f15 = r(sum)
display "HB_HOUSTON_2025 = " %20.6f f15
* f16 = HB_HOUSTON_2026; expected 127.5
quietly summarize value if role == "HB_HOUSTON_2026"
scalar f16 = r(sum)
display "HB_HOUSTON_2026 = " %20.6f f16
