* Reprint the figures of question q212 of chain 920 from q212.csv (Stata; not run here).
* How many dollars did the US spend buying crude oil abroad this year, against 2022?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q212.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = bbl_2019; expected 1483703.0
quietly summarize value if role == "i2019"
scalar f1 = r(sum)
display "bbl_2019 = " %20.6f f1
* f2 = bbl_2020; expected 1312850.0
quietly summarize value if role == "i2020"
scalar f2 = r(sum)
display "bbl_2020 = " %20.6f f2
* f3 = bbl_2021; expected 1273976.0
quietly summarize value if role == "i2021"
scalar f3 = r(sum)
display "bbl_2021 = " %20.6f f3
* f4 = bbl_2022; expected 1341292.0
quietly summarize value if role == "i2022"
scalar f4 = r(sum)
display "bbl_2022 = " %20.6f f4
* f5 = bbl_2023; expected 1356216.0
quietly summarize value if role == "i2023"
scalar f5 = r(sum)
display "bbl_2023 = " %20.6f f5
* f6 = bbl_2024; expected 1423404.0
quietly summarize value if role == "i2024"
scalar f6 = r(sum)
display "bbl_2024 = " %20.6f f6
* f7 = bbl_2025; expected 1309613.0
quietly summarize value if role == "i2025"
scalar f7 = r(sum)
display "bbl_2025 = " %20.6f f7
* f8 = bbl_2026; expected 1330315.0
quietly summarize value if role == "i2026"
scalar f8 = r(sum)
display "bbl_2026 = " %20.6f f8
