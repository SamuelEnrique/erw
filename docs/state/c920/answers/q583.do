* Reprint the figures of question q583 of chain 920 from q583.csv (Stata; not run here).
* How much hard coal did the European Union use last winter, against the same months ten years earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q583.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = winter_t_2016_2017; expected 61338716.0
quietly summarize value if role == "w2016"
scalar f1 = r(sum)
display "winter_t_2016_2017 = " %20.6f f1
* f2 = winter_t_2017_2018; expected 56476774.0
quietly summarize value if role == "w2017"
scalar f2 = r(sum)
display "winter_t_2017_2018 = " %20.6f f2
* f3 = winter_t_2018_2019; expected 55215473.0
quietly summarize value if role == "w2018"
scalar f3 = r(sum)
display "winter_t_2018_2019 = " %20.6f f3
* f4 = winter_t_2019_2020; expected 39779993.0
quietly summarize value if role == "w2019"
scalar f4 = r(sum)
display "winter_t_2019_2020 = " %20.6f f4
* f5 = winter_t_2020_2021; expected 41342078.0
quietly summarize value if role == "w2020"
scalar f5 = r(sum)
display "winter_t_2020_2021 = " %20.6f f5
* f6 = winter_t_2021_2022; expected 44446203.0
quietly summarize value if role == "w2021"
scalar f6 = r(sum)
display "winter_t_2021_2022 = " %20.6f f6
* f7 = winter_t_2022_2023; expected 42388256.0
quietly summarize value if role == "w2022"
scalar f7 = r(sum)
display "winter_t_2022_2023 = " %20.6f f7
* f8 = winter_t_2023_2024; expected 29917296.0
quietly summarize value if role == "w2023"
scalar f8 = r(sum)
display "winter_t_2023_2024 = " %20.6f f8
* f9 = winter_t_2024_2025; expected 30910398.0
quietly summarize value if role == "w2024"
scalar f9 = r(sum)
display "winter_t_2024_2025 = " %20.6f f9
* f10 = winter_t_2025_2026; expected 28052640.0
quietly summarize value if role == "w2025"
scalar f10 = r(sum)
display "winter_t_2025_2026 = " %20.6f f10
* f11 = change_pct_2025_26_vs_2016_17; expected -54.26601365441037
scalar f11 = (f10/f1-1)*100
display "change_pct_2025_26_vs_2016_17 = " %20.6f f11
