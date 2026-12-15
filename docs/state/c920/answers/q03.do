* Reprint the figures of question q03 of chain 920 from q03.csv (Stata; not run here).
* Was last Christmas on the grid quieter or busier than the Christmas before?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q03.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = xmas_2019; expected 9385768.0
quietly summarize value if role == "x2019"
assert r(N) == 1
scalar f1 = r(mean)
display "xmas_2019 = " %20.6f f1
* f2 = xmas_2020; expected 10802898.0
quietly summarize value if role == "x2020"
assert r(N) == 1
scalar f2 = r(mean)
display "xmas_2020 = " %20.6f f2
* f3 = xmas_2021; expected 9238457.0
quietly summarize value if role == "x2021"
assert r(N) == 1
scalar f3 = r(mean)
display "xmas_2021 = " %20.6f f3
* f4 = xmas_2022; expected 12760795.0
quietly summarize value if role == "x2022"
assert r(N) == 1
scalar f4 = r(mean)
display "xmas_2022 = " %20.6f f4
* f5 = xmas_2023; expected 9609666.0
quietly summarize value if role == "x2023"
assert r(N) == 1
scalar f5 = r(mean)
display "xmas_2023 = " %20.6f f5
* f6 = xmas_2024; expected 10406140.0
quietly summarize value if role == "x2024"
assert r(N) == 1
scalar f6 = r(mean)
display "xmas_2024 = " %20.6f f6
* f7 = xmas_2025; expected 9992574.0
quietly summarize value if role == "x2025"
assert r(N) == 1
scalar f7 = r(mean)
display "xmas_2025 = " %20.6f f7
* f8 = 2025_vs_2024_pct; expected -3.9742498178959695
scalar f8 = (f7/f6-1)*100
display "2025_vs_2024_pct = " %20.6f f8
