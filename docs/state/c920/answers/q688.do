* Reprint the figures of question q688 of chain 920 from q688.csv (Stata; not run here).
* In which month of 2026 did a Texas battery earn the most, and from what?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q688.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dayahead_top_month; expected 2026-01
quietly summarize value if role == "dayahead_t"
levelsof label if role == "dayahead_t" & value == r(max), local(f1) clean
display "dayahead_top_month = `f1'"
* f2 = dayahead_top_usd_per_mw; expected 11329.8106
quietly summarize value if role == "dayahead_t"
scalar f2 = r(max)
display "dayahead_top_usd_per_mw = " %20.6f f2
* f3 = dayahead_year_usd_per_mw; expected 41330.2082
quietly summarize value if role == "dayahead_t"
scalar f3 = r(sum)
display "dayahead_year_usd_per_mw = " %20.6f f3
* f4 = foresight_top_month; expected 2026-01
quietly summarize value if role == "foresight_t"
levelsof label if role == "foresight_t" & value == r(max), local(f4) clean
display "foresight_top_month = `f4'"
* f5 = foresight_top_usd_per_mw; expected 11334.0013
quietly summarize value if role == "foresight_t"
scalar f5 = r(max)
display "foresight_top_usd_per_mw = " %20.6f f5
* f6 = foresight_year_usd_per_mw; expected 47702.807
quietly summarize value if role == "foresight_t"
scalar f6 = r(sum)
display "foresight_year_usd_per_mw = " %20.6f f6
* f7 = dayahead_janoct_2018; expected 180917.8975
quietly summarize value if role == "jo2018"
scalar f7 = r(sum)
display "dayahead_janoct_2018 = " %20.6f f7
* f8 = dayahead_janoct_months_2018; expected 10.0
quietly summarize value if role == "jo2018"
scalar f8 = r(N)
display "dayahead_janoct_months_2018 = " %20.6f f8
* f9 = dayahead_janoct_2019; expected 292018.9326
quietly summarize value if role == "jo2019"
scalar f9 = r(sum)
display "dayahead_janoct_2019 = " %20.6f f9
* f10 = dayahead_janoct_months_2019; expected 10.0
quietly summarize value if role == "jo2019"
scalar f10 = r(N)
display "dayahead_janoct_months_2019 = " %20.6f f10
* f11 = dayahead_janoct_2020; expected 133577.2988
quietly summarize value if role == "jo2020"
scalar f11 = r(sum)
display "dayahead_janoct_2020 = " %20.6f f11
* f12 = dayahead_janoct_months_2020; expected 10.0
quietly summarize value if role == "jo2020"
scalar f12 = r(N)
display "dayahead_janoct_months_2020 = " %20.6f f12
* f13 = dayahead_janoct_2021; expected 3344423.5531
quietly summarize value if role == "jo2021"
scalar f13 = r(sum)
display "dayahead_janoct_2021 = " %20.6f f13
* f14 = dayahead_janoct_months_2021; expected 10.0
quietly summarize value if role == "jo2021"
scalar f14 = r(N)
display "dayahead_janoct_months_2021 = " %20.6f f14
* f15 = dayahead_janoct_2022; expected 255778.2866
quietly summarize value if role == "jo2022"
scalar f15 = r(sum)
display "dayahead_janoct_2022 = " %20.6f f15
* f16 = dayahead_janoct_months_2022; expected 10.0
quietly summarize value if role == "jo2022"
scalar f16 = r(N)
display "dayahead_janoct_months_2022 = " %20.6f f16
* f17 = dayahead_janoct_2023; expected 403871.0164
quietly summarize value if role == "jo2023"
scalar f17 = r(sum)
display "dayahead_janoct_2023 = " %20.6f f17
* f18 = dayahead_janoct_months_2023; expected 10.0
quietly summarize value if role == "jo2023"
scalar f18 = r(N)
display "dayahead_janoct_months_2023 = " %20.6f f18
* f19 = dayahead_janoct_2024; expected 98015.17109999999
quietly summarize value if role == "jo2024"
scalar f19 = r(sum)
display "dayahead_janoct_2024 = " %20.6f f19
* f20 = dayahead_janoct_months_2024; expected 10.0
quietly summarize value if role == "jo2024"
scalar f20 = r(N)
display "dayahead_janoct_months_2024 = " %20.6f f20
* f21 = dayahead_janoct_2025; expected 46886.6098
quietly summarize value if role == "jo2025"
scalar f21 = r(sum)
display "dayahead_janoct_2025 = " %20.6f f21
* f22 = dayahead_janoct_months_2025; expected 10.0
quietly summarize value if role == "jo2025"
scalar f22 = r(N)
display "dayahead_janoct_months_2025 = " %20.6f f22
* f23 = dayahead_janoct_2026; expected 41330.2082
quietly summarize value if role == "jo2026"
scalar f23 = r(sum)
display "dayahead_janoct_2026 = " %20.6f f23
* f24 = dayahead_janoct_months_2026; expected 10.0
quietly summarize value if role == "jo2026"
scalar f24 = r(N)
display "dayahead_janoct_months_2026 = " %20.6f f24
