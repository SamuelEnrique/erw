* Reprint the figures of question q08 of chain 920 from q08.csv (Stata; not run here).
* Is New Year's Day the quietest day of the year on the grid?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q08.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = quietest_2019; expected 2019-04-21 Sun
quietly summarize value if role == "y2019"
levelsof label if role == "y2019" & value == r(min), local(f1) clean
display "quietest_2019 = `f1'"
* f2 = quietest_2020; expected 2020-04-05 Sun
quietly summarize value if role == "y2020"
levelsof label if role == "y2020" & value == r(min), local(f2) clean
display "quietest_2020 = `f2'"
* f3 = quietest_2021; expected 2021-04-04 Sun
quietly summarize value if role == "y2021"
levelsof label if role == "y2021" & value == r(min), local(f3) clean
display "quietest_2021 = `f3'"
* f4 = quietest_2022; expected 2022-10-30 Sun
quietly summarize value if role == "y2022"
levelsof label if role == "y2022" & value == r(min), local(f4) clean
display "quietest_2022 = `f4'"
* f5 = quietest_2023; expected 2023-04-09 Sun
quietly summarize value if role == "y2023"
levelsof label if role == "y2023" & value == r(min), local(f5) clean
display "quietest_2023 = `f5'"
* f6 = quietest_2024; expected 2024-03-31 Sun
quietly summarize value if role == "y2024"
levelsof label if role == "y2024" & value == r(min), local(f6) clean
display "quietest_2024 = `f6'"
* f7 = quietest_2025; expected 2025-04-20 Sun
quietly summarize value if role == "y2025"
levelsof label if role == "y2025" & value == r(min), local(f7) clean
display "quietest_2025 = `f7'"
* f8 = nyd_2019_rank; expected 73.0
quietly summarize value if role == "y2019" & label == "2019-01-01 Tue"
scalar key = r(mean)
quietly count if role == "y2019" & value < key
scalar f8 = r(N) + 1
display "nyd_2019_rank = " %20.0f f8
* f9 = nyd_2020_rank; expected 121.0
quietly summarize value if role == "y2020" & label == "2020-01-01 Wed"
scalar key = r(mean)
quietly count if role == "y2020" & value < key
scalar f9 = r(N) + 1
display "nyd_2020_rank = " %20.0f f9
* f10 = nyd_2021_rank; expected 126.0
quietly summarize value if role == "y2021" & label == "2021-01-01 Fri"
scalar key = r(mean)
quietly count if role == "y2021" & value < key
scalar f10 = r(N) + 1
display "nyd_2021_rank = " %20.0f f10
* f11 = nyd_2022_rank; expected 49.0
quietly summarize value if role == "y2022" & label == "2022-01-01 Sat"
scalar key = r(mean)
quietly count if role == "y2022" & value < key
scalar f11 = r(N) + 1
display "nyd_2022_rank = " %20.0f f11
* f12 = nyd_2023_rank; expected 10.0
quietly summarize value if role == "y2023" & label == "2023-01-01 Sun"
scalar key = r(mean)
quietly count if role == "y2023" & value < key
scalar f12 = r(N) + 1
display "nyd_2023_rank = " %20.0f f12
* f13 = nyd_2024_rank; expected 133.0
quietly summarize value if role == "y2024" & label == "2024-01-01 Mon"
scalar key = r(mean)
quietly count if role == "y2024" & value < key
scalar f13 = r(N) + 1
display "nyd_2024_rank = " %20.0f f13
* f14 = nyd_2025_rank; expected 94.0
quietly summarize value if role == "y2025" & label == "2025-01-01 Wed"
scalar key = r(mean)
quietly count if role == "y2025" & value < key
scalar f14 = r(N) + 1
display "nyd_2025_rank = " %20.0f f14
* f15 = days_2025; expected 365.0
quietly summarize value if role == "y2025"
scalar f15 = r(N)
display "days_2025 = " %20.6f f15
