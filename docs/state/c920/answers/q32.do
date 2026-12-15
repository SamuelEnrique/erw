* Reprint the figures of question q32 of chain 920 from q32.csv (Stata; not run here).
* What was the largest share of the country's power that wind and sun supplied in a single hour this year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q32.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ercot_2019; expected 56.02
quietly summarize value if role == "ercot_2019"
assert r(N) == 1
scalar f1 = r(mean)
display "ercot_2019 = " %20.6f f1
* f2 = ercot_2020; expected 59.11
quietly summarize value if role == "ercot_2020"
assert r(N) == 1
scalar f2 = r(mean)
display "ercot_2020 = " %20.6f f2
* f3 = ercot_2021; expected 66.1
quietly summarize value if role == "ercot_2021"
assert r(N) == 1
scalar f3 = r(mean)
display "ercot_2021 = " %20.6f f3
* f4 = ercot_2022; expected 69.99
quietly summarize value if role == "ercot_2022"
assert r(N) == 1
scalar f4 = r(mean)
display "ercot_2022 = " %20.6f f4
* f5 = ercot_2023; expected 67.99
quietly summarize value if role == "ercot_2023"
assert r(N) == 1
scalar f5 = r(mean)
display "ercot_2023 = " %20.6f f5
* f6 = ercot_2024; expected 74.01
quietly summarize value if role == "ercot_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "ercot_2024 = " %20.6f f6
* f7 = ercot_2025; expected 75.91
quietly summarize value if role == "ercot_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "ercot_2025 = " %20.6f f7
* f8 = ercot_2026; expected 78.27
quietly summarize value if role == "ercot_2026"
assert r(N) == 1
scalar f8 = r(mean)
display "ercot_2026 = " %20.6f f8
* f9 = ercot_2026_hour; expected 2026-03-14T19:00:00Z (eia930)
quietly summarize value if role == "ercot_2026"
levelsof label if role == "ercot_2026" & value == r(max), local(f9) clean
display "ercot_2026_hour = `f9'"
* f10 = caiso_2019; expected 71.82
quietly summarize value if role == "caiso_2019"
assert r(N) == 1
scalar f10 = r(mean)
display "caiso_2019 = " %20.6f f10
* f11 = caiso_2020; expected 70.56
quietly summarize value if role == "caiso_2020"
assert r(N) == 1
scalar f11 = r(mean)
display "caiso_2020 = " %20.6f f11
* f12 = caiso_2021; expected 79.88
quietly summarize value if role == "caiso_2021"
assert r(N) == 1
scalar f12 = r(mean)
display "caiso_2021 = " %20.6f f12
* f13 = caiso_2022; expected 76.43
quietly summarize value if role == "caiso_2022"
assert r(N) == 1
scalar f13 = r(mean)
display "caiso_2022 = " %20.6f f13
* f14 = caiso_2023; expected 69.15
quietly summarize value if role == "caiso_2023"
assert r(N) == 1
scalar f14 = r(mean)
display "caiso_2023 = " %20.6f f14
* f15 = caiso_2024; expected 73.65
quietly summarize value if role == "caiso_2024"
assert r(N) == 1
scalar f15 = r(mean)
display "caiso_2024 = " %20.6f f15
* f16 = caiso_2025; expected 77.66
quietly summarize value if role == "caiso_2025"
assert r(N) == 1
scalar f16 = r(mean)
display "caiso_2025 = " %20.6f f16
* f17 = caiso_2026; expected 87.69
quietly summarize value if role == "caiso_2026"
assert r(N) == 1
scalar f17 = r(mean)
display "caiso_2026 = " %20.6f f17
* f18 = caiso_2026_hour; expected 2026-09-13T20:00:00Z (caiso)
quietly summarize value if role == "caiso_2026"
levelsof label if role == "caiso_2026" & value == r(max), local(f18) clean
display "caiso_2026_hour = `f18'"
