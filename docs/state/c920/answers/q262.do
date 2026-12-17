* Reprint the figures of question q262 of chain 920 from q262.csv (Stata; not run here).
* Does the country use more electricity on New Year's Eve than on Christmas Eve?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q262.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = eve_2019; expected 9838813.0
quietly summarize value if role == "eve2019"
assert r(N) == 1
scalar f1 = r(mean)
display "eve_2019 = " %20.6f f1
* f2 = nye_2019; expected 10446935.0
quietly summarize value if role == "nye2019"
assert r(N) == 1
scalar f2 = r(mean)
display "nye_2019 = " %20.6f f2
* f3 = nye_vs_eve_2019; expected 6.180847222119179
scalar f3 = (f2/f1-1)*100
display "nye_vs_eve_2019 = " %20.6f f3
* f4 = eve_2020; expected 10553480.0
quietly summarize value if role == "eve2020"
assert r(N) == 1
scalar f4 = r(mean)
display "eve_2020 = " %20.6f f4
* f5 = nye_2020; expected 10521657.0
quietly summarize value if role == "nye2020"
assert r(N) == 1
scalar f5 = r(mean)
display "nye_2020 = " %20.6f f5
* f6 = nye_vs_eve_2020; expected -0.301540344985729
scalar f6 = (f5/f4-1)*100
display "nye_vs_eve_2020 = " %20.6f f6
* f7 = eve_2021; expected 10033380.0
quietly summarize value if role == "eve2021"
assert r(N) == 1
scalar f7 = r(mean)
display "eve_2021 = " %20.6f f7
* f8 = nye_2021; expected 10022750.0
quietly summarize value if role == "nye2021"
assert r(N) == 1
scalar f8 = r(mean)
display "nye_2021 = " %20.6f f8
* f9 = nye_vs_eve_2021; expected -0.10594635108009953
scalar f9 = (f8/f7-1)*100
display "nye_vs_eve_2021 = " %20.6f f9
* f10 = eve_2022; expected 14024834.0
quietly summarize value if role == "eve2022"
assert r(N) == 1
scalar f10 = r(mean)
display "eve_2022 = " %20.6f f10
* f11 = nye_2022; expected 9785659.0
quietly summarize value if role == "nye2022"
assert r(N) == 1
scalar f11 = r(mean)
display "nye_2022 = " %20.6f f11
* f12 = nye_vs_eve_2022; expected -30.226204459888795
scalar f12 = (f11/f10-1)*100
display "nye_vs_eve_2022 = " %20.6f f12
* f13 = eve_2023; expected 9811231.0
quietly summarize value if role == "eve2023"
assert r(N) == 1
scalar f13 = r(mean)
display "eve_2023 = " %20.6f f13
* f14 = nye_2023; expected 10709970.0
quietly summarize value if role == "nye2023"
assert r(N) == 1
scalar f14 = r(mean)
display "nye_2023 = " %20.6f f14
* f15 = nye_vs_eve_2023; expected 9.160308222281177
scalar f15 = (f14/f13-1)*100
display "nye_vs_eve_2023 = " %20.6f f15
* f16 = eve_2024; expected 11048979.0
quietly summarize value if role == "eve2024"
assert r(N) == 1
scalar f16 = r(mean)
display "eve_2024 = " %20.6f f16
* f17 = nye_2024; expected 10631834.0
quietly summarize value if role == "nye2024"
assert r(N) == 1
scalar f17 = r(mean)
display "nye_2024 = " %20.6f f17
* f18 = nye_vs_eve_2024; expected -3.7754167149743
scalar f18 = (f17/f16-1)*100
display "nye_vs_eve_2024 = " %20.6f f18
* f19 = eve_2025; expected 10531704.0
quietly summarize value if role == "eve2025"
assert r(N) == 1
scalar f19 = r(mean)
display "eve_2025 = " %20.6f f19
* f20 = nye_2025; expected 12293764.0
quietly summarize value if role == "nye2025"
assert r(N) == 1
scalar f20 = r(mean)
display "nye_2025 = " %20.6f f20
* f21 = nye_vs_eve_2025; expected 16.731005732785498
scalar f21 = (f20/f19-1)*100
display "nye_vs_eve_2025 = " %20.6f f21
