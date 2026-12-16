* Reprint the figures of question q230 of chain 920 from q230.csv (Stata; not run here).
* How much more electricity did the sun make in December 2025 than in December 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q230.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sol_2015_12; expected 1569894.98
quietly summarize value if role == "sol_2015-12"
assert r(N) == 1
scalar f1 = r(mean)
display "sol_2015_12 = " %20.6f f1
* f2 = sol_2016_12; expected 2423523.44
quietly summarize value if role == "sol_2016-12"
assert r(N) == 1
scalar f2 = r(mean)
display "sol_2016_12 = " %20.6f f2
* f3 = sol_2017_12; expected 3035004.69
quietly summarize value if role == "sol_2017-12"
assert r(N) == 1
scalar f3 = r(mean)
display "sol_2017_12 = " %20.6f f3
* f4 = sol_2018_12; expected 3109639.79
quietly summarize value if role == "sol_2018-12"
assert r(N) == 1
scalar f4 = r(mean)
display "sol_2018_12 = " %20.6f f4
* f5 = sol_2019_12; expected 3453075.27
quietly summarize value if role == "sol_2019-12"
assert r(N) == 1
scalar f5 = r(mean)
display "sol_2019_12 = " %20.6f f5
* f6 = sol_2020_12; expected 5091422.56
quietly summarize value if role == "sol_2020-12"
assert r(N) == 1
scalar f6 = r(mean)
display "sol_2020_12 = " %20.6f f6
* f7 = sol_2021_12; expected 6090865.26
quietly summarize value if role == "sol_2021-12"
assert r(N) == 1
scalar f7 = r(mean)
display "sol_2021_12 = " %20.6f f7
* f8 = sol_2022_12; expected 6777135.75
quietly summarize value if role == "sol_2022-12"
assert r(N) == 1
scalar f8 = r(mean)
display "sol_2022_12 = " %20.6f f8
* f9 = sol_2023_12; expected 9112507.04
quietly summarize value if role == "sol_2023-12"
assert r(N) == 1
scalar f9 = r(mean)
display "sol_2023_12 = " %20.6f f9
* f10 = sol_2024_12; expected 12600947.21
quietly summarize value if role == "sol_2024-12"
assert r(N) == 1
scalar f10 = r(mean)
display "sol_2024_12 = " %20.6f f10
* f11 = sol_2025_12; expected 15299375.96
quietly summarize value if role == "sol_2025-12"
assert r(N) == 1
scalar f11 = r(mean)
display "sol_2025_12 = " %20.6f f11
* f12 = sol_2025_06; expected 32585659.56
quietly summarize value if role == "sol_2025-06"
assert r(N) == 1
scalar f12 = r(mean)
display "sol_2025_06 = " %20.6f f12
* f13 = coal_2025_12; expected 66614585.13
quietly summarize value if role == "coal_2025-12"
assert r(N) == 1
scalar f13 = r(mean)
display "coal_2025_12 = " %20.6f f13
* f14 = dec25_over_dec20; expected 3.0049314861817327
scalar f14 = f11/f6
display "dec25_over_dec20 = " %20.6f f14
* f15 = dec25_over_jun25; expected 0.4695125452909507
scalar f15 = f11/f12
display "dec25_over_jun25 = " %20.6f f15
* f16 = dec25_over_dec15; expected 9.745477343968576
scalar f16 = f11/f1
display "dec25_over_dec15 = " %20.6f f16
* f17 = sol_over_coal_dec25; expected 0.2296700629470692
scalar f17 = f11/f13
display "sol_over_coal_dec25 = " %20.6f f17
