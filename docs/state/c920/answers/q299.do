* Reprint the figures of question q299 of chain 920 from q299.csv (Stata; not run here).
* Was the busiest day of 2026 on the lower 48's grid busier than any day before it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q299.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = max_2019; expected 14183758.0
quietly summarize value if role == "d2019"
scalar f1 = r(max)
display "max_2019 = " %20.6f f1
* f2 = day_2019; expected 2019-07-19
quietly summarize value if role == "d2019"
levelsof label if role == "d2019" & value == r(max), local(f2) clean
display "day_2019 = `f2'"
* f3 = days_2019; expected 365.0
quietly summarize value if role == "d2019"
scalar f3 = r(N)
display "days_2019 = " %20.6f f3
* f4 = max_2020; expected 13690970.0
quietly summarize value if role == "d2020"
scalar f4 = r(max)
display "max_2020 = " %20.6f f4
* f5 = day_2020; expected 2020-07-20
quietly summarize value if role == "d2020"
levelsof label if role == "d2020" & value == r(max), local(f5) clean
display "day_2020 = `f5'"
* f6 = days_2020; expected 366.0
quietly summarize value if role == "d2020"
scalar f6 = r(N)
display "days_2020 = " %20.6f f6
* f7 = max_2021; expected 14192700.0
quietly summarize value if role == "d2021"
scalar f7 = r(max)
display "max_2021 = " %20.6f f7
* f8 = day_2021; expected 2021-08-12
quietly summarize value if role == "d2021"
levelsof label if role == "d2021" & value == r(max), local(f8) clean
display "day_2021 = `f8'"
* f9 = days_2021; expected 365.0
quietly summarize value if role == "d2021"
scalar f9 = r(N)
display "days_2021 = " %20.6f f9
* f10 = max_2022; expected 14798640.0
quietly summarize value if role == "d2022"
scalar f10 = r(max)
display "max_2022 = " %20.6f f10
* f11 = day_2022; expected 2022-07-20
quietly summarize value if role == "d2022"
levelsof label if role == "d2022" & value == r(max), local(f11) clean
display "day_2022 = `f11'"
* f12 = days_2022; expected 365.0
quietly summarize value if role == "d2022"
scalar f12 = r(N)
display "days_2022 = " %20.6f f12
* f13 = max_2023; expected 14768579.0
quietly summarize value if role == "d2023"
scalar f13 = r(max)
display "max_2023 = " %20.6f f13
* f14 = day_2023; expected 2023-07-27
quietly summarize value if role == "d2023"
levelsof label if role == "d2023" & value == r(max), local(f14) clean
display "day_2023 = `f14'"
* f15 = days_2023; expected 365.0
quietly summarize value if role == "d2023"
scalar f15 = r(N)
display "days_2023 = " %20.6f f15
* f16 = max_2024; expected 14842467.0
quietly summarize value if role == "d2024"
scalar f16 = r(max)
display "max_2024 = " %20.6f f16
* f17 = day_2024; expected 2024-07-15
quietly summarize value if role == "d2024"
levelsof label if role == "d2024" & value == r(max), local(f17) clean
display "day_2024 = `f17'"
* f18 = days_2024; expected 366.0
quietly summarize value if role == "d2024"
scalar f18 = r(N)
display "days_2024 = " %20.6f f18
* f19 = max_2025; expected 15349589.0
quietly summarize value if role == "d2025"
scalar f19 = r(max)
display "max_2025 = " %20.6f f19
* f20 = day_2025; expected 2025-07-29
quietly summarize value if role == "d2025"
levelsof label if role == "d2025" & value == r(max), local(f20) clean
display "day_2025 = `f20'"
* f21 = days_2025; expected 365.0
quietly summarize value if role == "d2025"
scalar f21 = r(N)
display "days_2025 = " %20.6f f21
* f22 = max_2026; expected 15289292.0
quietly summarize value if role == "d2026"
scalar f22 = r(max)
display "max_2026 = " %20.6f f22
* f23 = day_2026; expected 2026-07-02
quietly summarize value if role == "d2026"
levelsof label if role == "d2026" & value == r(max), local(f23) clean
display "day_2026 = `f23'"
* f24 = days_2026; expected 344.0
quietly summarize value if role == "d2026"
scalar f24 = r(N)
display "days_2026 = " %20.6f f24
