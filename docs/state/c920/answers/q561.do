* Reprint the figures of question q561 of chain 920 from q561.csv (Stata; not run here).
* How much solar and wind power did California's grid turn away in 2026, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q561.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = solar_mwh_span_2026; expected 5141821.44
quietly summarize value if role == "solar_2026"
scalar f1 = r(sum)
display "solar_mwh_span_2026 = " %20.6f f1
* f2 = wind_mwh_span_2026; expected 470170.463
quietly summarize value if role == "wind_2026"
scalar f2 = r(sum)
display "wind_mwh_span_2026 = " %20.6f f2
* f3 = days_span_2026; expected 337.0
quietly summarize value if role == "solar_2026"
scalar f3 = r(N)
display "days_span_2026 = " %20.6f f3
* f4 = solar_mwh_span_2021; expected 1374204.338
quietly summarize value if role == "solar_2021"
scalar f4 = r(sum)
display "solar_mwh_span_2021 = " %20.6f f4
* f5 = wind_mwh_span_2021; expected 74199.349
quietly summarize value if role == "wind_2021"
scalar f5 = r(sum)
display "wind_mwh_span_2021 = " %20.6f f5
* f6 = days_span_2021; expected 337.0
quietly summarize value if role == "solar_2021"
scalar f6 = r(N)
display "days_span_2021 = " %20.6f f6
* f7 = total_mwh_year_2019; expected 965241.412
quietly summarize value if role == "y2019"
scalar f7 = r(sum)
display "total_mwh_year_2019 = " %20.6f f7
* f8 = total_mwh_year_2020; expected 1587495.954
quietly summarize value if role == "y2020"
scalar f8 = r(sum)
display "total_mwh_year_2020 = " %20.6f f8
* f9 = total_mwh_year_2021; expected 1504802.592
quietly summarize value if role == "y2021"
scalar f9 = r(sum)
display "total_mwh_year_2021 = " %20.6f f9
* f10 = total_mwh_year_2022; expected 2449248.155
quietly summarize value if role == "y2022"
scalar f10 = r(sum)
display "total_mwh_year_2022 = " %20.6f f10
* f11 = total_mwh_year_2023; expected 2659525.801
quietly summarize value if role == "y2023"
scalar f11 = r(sum)
display "total_mwh_year_2023 = " %20.6f f11
* f12 = total_mwh_year_2024; expected 3423376.593
quietly summarize value if role == "y2024"
scalar f12 = r(sum)
display "total_mwh_year_2024 = " %20.6f f12
* f13 = total_mwh_year_2025; expected 3765627.878
quietly summarize value if role == "y2025"
scalar f13 = r(sum)
display "total_mwh_year_2025 = " %20.6f f13
* f14 = total_mwh_span_2019; expected 899401.051
quietly summarize value if role == "span2019"
scalar f14 = r(sum)
display "total_mwh_span_2019 = " %20.6f f14
* f15 = total_mwh_span_2020; expected 1542421.782
quietly summarize value if role == "span2020"
scalar f15 = r(sum)
display "total_mwh_span_2020 = " %20.6f f15
* f16 = total_mwh_span_2022; expected 2432765.691
quietly summarize value if role == "span2022"
scalar f16 = r(sum)
display "total_mwh_span_2022 = " %20.6f f16
* f17 = total_mwh_span_2023; expected 2633337.205
quietly summarize value if role == "span2023"
scalar f17 = r(sum)
display "total_mwh_span_2023 = " %20.6f f17
* f18 = total_mwh_span_2024; expected 3401299.065
quietly summarize value if role == "span2024"
scalar f18 = r(sum)
display "total_mwh_span_2024 = " %20.6f f18
* f19 = total_mwh_span_2025; expected 3737420.608
quietly summarize value if role == "span2025"
scalar f19 = r(sum)
display "total_mwh_span_2025 = " %20.6f f19
