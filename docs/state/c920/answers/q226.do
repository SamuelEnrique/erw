* Reprint the figures of question q226 of chain 920 from q226.csv (Stata; not run here).
* Did the lower 48 use more electricity on Christmas Eve or on Christmas Day last year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q226.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = eve_2019; expected 9838813.0
quietly summarize value if role == "eve2019"
assert r(N) == 1
scalar f1 = r(mean)
display "eve_2019 = " %20.6f f1
* f2 = day_2019; expected 9385768.0
quietly summarize value if role == "day2019"
assert r(N) == 1
scalar f2 = r(mean)
display "day_2019 = " %20.6f f2
* f3 = day_vs_eve_2019; expected -4.604671315533693
scalar f3 = (f2/f1-1)*100
display "day_vs_eve_2019 = " %20.6f f3
* f4 = ord_mean_2019; expected 10904497.130434783
quietly summarize value if role == "ord2019"
scalar f4 = r(mean)
display "ord_mean_2019 = " %20.6f f4
* f5 = eve_2020; expected 10553480.0
quietly summarize value if role == "eve2020"
assert r(N) == 1
scalar f5 = r(mean)
display "eve_2020 = " %20.6f f5
* f6 = day_2020; expected 10802898.0
quietly summarize value if role == "day2020"
assert r(N) == 1
scalar f6 = r(mean)
display "day_2020 = " %20.6f f6
* f7 = day_vs_eve_2020; expected 2.3633720820051884
scalar f7 = (f6/f5-1)*100
display "day_vs_eve_2020 = " %20.6f f7
* f8 = ord_mean_2020; expected 10834911.956521738
quietly summarize value if role == "ord2020"
scalar f8 = r(mean)
display "ord_mean_2020 = " %20.6f f8
* f9 = eve_2021; expected 10033380.0
quietly summarize value if role == "eve2021"
assert r(N) == 1
scalar f9 = r(mean)
display "eve_2021 = " %20.6f f9
* f10 = day_2021; expected 9238457.0
quietly summarize value if role == "day2021"
assert r(N) == 1
scalar f10 = r(mean)
display "day_2021 = " %20.6f f10
* f11 = day_vs_eve_2021; expected -7.922783747849682
scalar f11 = (f10/f9-1)*100
display "day_vs_eve_2021 = " %20.6f f11
* f12 = ord_mean_2021; expected 10708494.956521738
quietly summarize value if role == "ord2021"
scalar f12 = r(mean)
display "ord_mean_2021 = " %20.6f f12
* f13 = eve_2022; expected 14024834.0
quietly summarize value if role == "eve2022"
assert r(N) == 1
scalar f13 = r(mean)
display "eve_2022 = " %20.6f f13
* f14 = day_2022; expected 12760795.0
quietly summarize value if role == "day2022"
assert r(N) == 1
scalar f14 = r(mean)
display "day_2022 = " %20.6f f14
* f15 = day_vs_eve_2022; expected -9.012862469530836
scalar f15 = (f14/f13-1)*100
display "day_vs_eve_2022 = " %20.6f f15
* f16 = ord_mean_2022; expected 11354020.956521738
quietly summarize value if role == "ord2022"
scalar f16 = r(mean)
display "ord_mean_2022 = " %20.6f f16
* f17 = eve_2023; expected 9811231.0
quietly summarize value if role == "eve2023"
assert r(N) == 1
scalar f17 = r(mean)
display "eve_2023 = " %20.6f f17
* f18 = day_2023; expected 9609666.0
quietly summarize value if role == "day2023"
assert r(N) == 1
scalar f18 = r(mean)
display "day_2023 = " %20.6f f18
* f19 = day_vs_eve_2023; expected -2.0544312940955156
scalar f19 = (f18/f17-1)*100
display "day_vs_eve_2023 = " %20.6f f19
* f20 = ord_mean_2023; expected 10989536.739130436
quietly summarize value if role == "ord2023"
scalar f20 = r(mean)
display "ord_mean_2023 = " %20.6f f20
* f21 = eve_2024; expected 11048979.0
quietly summarize value if role == "eve2024"
assert r(N) == 1
scalar f21 = r(mean)
display "eve_2024 = " %20.6f f21
* f22 = day_2024; expected 10406140.0
quietly summarize value if role == "day2024"
assert r(N) == 1
scalar f22 = r(mean)
display "day_2024 = " %20.6f f22
* f23 = day_vs_eve_2024; expected -5.818085091844239
scalar f23 = (f22/f21-1)*100
display "day_vs_eve_2024 = " %20.6f f23
* f24 = ord_mean_2024; expected 11643290.391304348
quietly summarize value if role == "ord2024"
scalar f24 = r(mean)
display "ord_mean_2024 = " %20.6f f24
* f25 = eve_2025; expected 10531704.0
quietly summarize value if role == "eve2025"
assert r(N) == 1
scalar f25 = r(mean)
display "eve_2025 = " %20.6f f25
* f26 = day_2025; expected 9992574.0
quietly summarize value if role == "day2025"
assert r(N) == 1
scalar f26 = r(mean)
display "day_2025 = " %20.6f f26
* f27 = day_vs_eve_2025; expected -5.119114627604427
scalar f27 = (f26/f25-1)*100
display "day_vs_eve_2025 = " %20.6f f27
* f28 = ord_mean_2025; expected 12123026.304347826
quietly summarize value if role == "ord2025"
scalar f28 = r(mean)
display "ord_mean_2025 = " %20.6f f28
* f29 = after_min_2025; expected 10574573.0
quietly summarize value if role == "after2025"
scalar f29 = r(min)
display "after_min_2025 = " %20.6f f29
* f30 = after_max_2025; expected 12628074.0
quietly summarize value if role == "after2025"
scalar f30 = r(max)
display "after_max_2025 = " %20.6f f30
