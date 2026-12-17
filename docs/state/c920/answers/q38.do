* Reprint the figures of question q38 of chain 920 from q38.csv (Stata; not run here).
* What was the year's busiest hour on the whole US grid, and was it in summer or winter?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q38.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = peak_2019; expected 710116.0
quietly summarize value if role == "y2019"
scalar f1 = r(max)
display "peak_2019 = " %20.6f f1
* f2 = peak_2020; expected 776575.0
quietly summarize value if role == "y2020"
scalar f2 = r(max)
display "peak_2020 = " %20.6f f2
* f3 = peak_2021; expected 719652.0
quietly summarize value if role == "y2021"
scalar f3 = r(max)
display "peak_2021 = " %20.6f f3
* f4 = peak_2022; expected 742599.0
quietly summarize value if role == "y2022"
scalar f4 = r(max)
display "peak_2022 = " %20.6f f4
* f5 = peak_2023; expected 741816.0
quietly summarize value if role == "y2023"
scalar f5 = r(max)
display "peak_2023 = " %20.6f f5
* f6 = peak_2024; expected 745020.0
quietly summarize value if role == "y2024"
scalar f6 = r(max)
display "peak_2024 = " %20.6f f6
* f7 = peak_2025; expected 760649.0
quietly summarize value if role == "y2025"
scalar f7 = r(max)
display "peak_2025 = " %20.6f f7
* f8 = peak_2026; expected 753630.0
quietly summarize value if role == "y2026"
scalar f8 = r(max)
display "peak_2026 = " %20.6f f8
* f9 = peak_2019_hour; expected 2019-07-19T21:00:00Z
quietly summarize value if role == "y2019"
levelsof label if role == "y2019" & value == r(max), local(f9) clean
display "peak_2019_hour = `f9'"
* f10 = peak_2020_hour; expected 2020-07-13T22:00:00Z
quietly summarize value if role == "y2020"
levelsof label if role == "y2020" & value == r(max), local(f10) clean
display "peak_2020_hour = `f10'"
* f11 = peak_2021_hour; expected 2021-08-12T20:00:00Z
quietly summarize value if role == "y2021"
levelsof label if role == "y2021" & value == r(max), local(f11) clean
display "peak_2021_hour = `f11'"
* f12 = peak_2022_hour; expected 2022-07-20T21:00:00Z
quietly summarize value if role == "y2022"
levelsof label if role == "y2022" & value == r(max), local(f12) clean
display "peak_2022_hour = `f12'"
* f13 = peak_2023_hour; expected 2023-07-27T21:00:00Z
quietly summarize value if role == "y2023"
levelsof label if role == "y2023" & value == r(max), local(f13) clean
display "peak_2023_hour = `f13'"
* f14 = peak_2024_hour; expected 2024-07-15T21:00:00Z
quietly summarize value if role == "y2024"
levelsof label if role == "y2024" & value == r(max), local(f14) clean
display "peak_2024_hour = `f14'"
* f15 = peak_2025_hour; expected 2025-07-29T21:00:00Z
quietly summarize value if role == "y2025"
levelsof label if role == "y2025" & value == r(max), local(f15) clean
display "peak_2025_hour = `f15'"
* f16 = peak_2026_hour; expected 2026-07-02T21:00:00Z
quietly summarize value if role == "y2026"
levelsof label if role == "y2026" & value == r(max), local(f16) clean
display "peak_2026_hour = `f16'"
