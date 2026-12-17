* Reprint the figures of question q31 of chain 920 from q31.csv (Stata; not run here).
* Did Texas set a new record for electricity use this year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q31.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = peak_2019; expected 74533.0
quietly summarize value if role == "y2019"
scalar f1 = r(max)
display "peak_2019 = " %20.6f f1
* f2 = peak_2020; expected 74166.0
quietly summarize value if role == "y2020"
scalar f2 = r(max)
display "peak_2020 = " %20.6f f2
* f3 = peak_2021; expected 73476.0
quietly summarize value if role == "y2021"
scalar f3 = r(max)
display "peak_2021 = " %20.6f f3
* f4 = peak_2022; expected 79830.0
quietly summarize value if role == "y2022"
scalar f4 = r(max)
display "peak_2022 = " %20.6f f4
* f5 = peak_2023; expected 85432.0
quietly summarize value if role == "y2023"
scalar f5 = r(max)
display "peak_2023 = " %20.6f f5
* f6 = peak_2024; expected 85544.0
quietly summarize value if role == "y2024"
scalar f6 = r(max)
display "peak_2024 = " %20.6f f6
* f7 = peak_2025; expected 83597.0
quietly summarize value if role == "y2025"
scalar f7 = r(max)
display "peak_2025 = " %20.6f f7
* f8 = peak_2026; expected 91075.0
quietly summarize value if role == "y2026"
scalar f8 = r(max)
display "peak_2026 = " %20.6f f8
* f9 = peak_2026_hour; expected 2026-07-22T22:00:00Z
quietly summarize value if role == "y2026"
levelsof label if role == "y2026" & value == r(max), local(f9) clean
display "peak_2026_hour = `f9'"
* f10 = peak_2024_hour; expected 2024-08-20T22:00:00Z
quietly summarize value if role == "y2024"
levelsof label if role == "y2024" & value == r(max), local(f10) clean
display "peak_2024_hour = `f10'"
* f11 = 2026_vs_2024_pct; expected 6.465678481249415
scalar f11 = (f8/f6-1)*100
display "2026_vs_2024_pct = " %20.6f f11
