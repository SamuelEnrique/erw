* Reprint the figures of question q439 of chain 920 from q439.csv (Stata; not run here).
* How many emergency notices did the Texas grid post this year, against the year of the 2021 winter storm?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q439.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = counted_2019; expected 3.0
quietly summarize value if role == "c2019"
scalar f1 = r(N)
display "counted_2019 = " %20.6f f1
* f2 = appeals_2019; expected 3.0
quietly summarize value if role == "a2019"
scalar f2 = r(N)
display "appeals_2019 = " %20.6f f2
* f3 = counted_2021; expected 11.0
quietly summarize value if role == "c2021"
scalar f3 = r(N)
display "counted_2021 = " %20.6f f3
* f4 = appeals_2021; expected 9.0
quietly summarize value if role == "a2021"
scalar f4 = r(N)
display "appeals_2021 = " %20.6f f4
* f5 = counted_2022; expected 15.0
quietly summarize value if role == "c2022"
scalar f5 = r(N)
display "counted_2022 = " %20.6f f5
* f6 = appeals_2022; expected 5.0
quietly summarize value if role == "a2022"
scalar f6 = r(N)
display "appeals_2022 = " %20.6f f6
* f7 = counted_2023; expected 33.0
quietly summarize value if role == "c2023"
scalar f7 = r(N)
display "counted_2023 = " %20.6f f7
* f8 = appeals_2023; expected 8.0
quietly summarize value if role == "a2023"
scalar f8 = r(N)
display "appeals_2023 = " %20.6f f8
* f9 = counted_2024; expected 6.0
quietly summarize value if role == "c2024"
scalar f9 = r(N)
display "counted_2024 = " %20.6f f9
* f10 = appeals_2024; expected 2.0
quietly summarize value if role == "a2024"
scalar f10 = r(N)
display "appeals_2024 = " %20.6f f10
* f11 = counted_2025; expected 12.0
quietly summarize value if role == "c2025"
scalar f11 = r(N)
display "counted_2025 = " %20.6f f11
* f12 = counted_2026; expected 10.0
quietly summarize value if role == "c2026"
scalar f12 = r(N)
display "counted_2026 = " %20.6f f12
