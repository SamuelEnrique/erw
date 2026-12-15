* Reprint the figures of question q39 of chain 920 from q39.csv (Stata; not run here).
* Did spending on building data centers set a record this year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q39.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sum_2019; expected 5602000000.0
quietly summarize value if role == "y2019"
scalar f1 = r(sum)
display "sum_2019 = " %20.6f f1
* f2 = sum_2020; expected 6086000000.0
quietly summarize value if role == "y2020"
scalar f2 = r(sum)
display "sum_2020 = " %20.6f f2
* f3 = sum_2021; expected 6421000000.0
quietly summarize value if role == "y2021"
scalar f3 = r(sum)
display "sum_2021 = " %20.6f f3
* f4 = sum_2022; expected 7960000000.0
quietly summarize value if role == "y2022"
scalar f4 = r(sum)
display "sum_2022 = " %20.6f f4
* f5 = sum_2023; expected 12240000000.0
quietly summarize value if role == "y2023"
scalar f5 = r(sum)
display "sum_2023 = " %20.6f f5
* f6 = sum_2024; expected 21185000000.0
quietly summarize value if role == "y2024"
scalar f6 = r(sum)
display "sum_2024 = " %20.6f f6
* f7 = sum_2025; expected 31920000000.0
quietly summarize value if role == "y2025"
scalar f7 = r(sum)
display "sum_2025 = " %20.6f f7
* f8 = sum_2026; expected 45226000000.0
quietly summarize value if role == "y2026"
scalar f8 = r(sum)
display "sum_2026 = " %20.6f f8
* f9 = 2026_vs_2025_pct; expected 41.68546365914787
scalar f9 = (f8/f7-1)*100
display "2026_vs_2025_pct = " %20.6f f9
