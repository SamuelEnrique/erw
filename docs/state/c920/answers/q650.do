* Reprint the figures of question q650 of chain 920 from q650.csv (Stata; not run here).
* How much more did power cost in Texas's busiest hours than in all hours this year, against earlier years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q650.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = p2015; expected 29.280504
quietly summarize value if role == "p2015"
assert r(N) == 1
scalar f1 = r(mean)
display "p2015 = " %20.6f f1
* f2 = a2015; expected 24.048118
quietly summarize value if role == "a2015"
assert r(N) == 1
scalar f2 = r(mean)
display "a2015 = " %20.6f f2
* f3 = ratio_2015; expected 1.2175798538580027
scalar f3 = f1/f2
display "ratio_2015 = " %20.6f f3
* f4 = p2020; expected 30.912052
quietly summarize value if role == "p2020"
assert r(N) == 1
scalar f4 = r(mean)
display "p2020 = " %20.6f f4
* f5 = a2020; expected 21.351975
quietly summarize value if role == "a2020"
assert r(N) == 1
scalar f5 = r(mean)
display "a2020 = " %20.6f f5
* f6 = ratio_2020; expected 1.4477373638738338
scalar f6 = f4/f5
display "ratio_2020 = " %20.6f f6
* f7 = p2021; expected 163.240818
quietly summarize value if role == "p2021"
assert r(N) == 1
scalar f7 = r(mean)
display "p2021 = " %20.6f f7
* f8 = a2021; expected 148.656804
quietly summarize value if role == "a2021"
assert r(N) == 1
scalar f8 = r(mean)
display "a2021 = " %20.6f f8
* f9 = ratio_2021; expected 1.0981052572608785
scalar f9 = f7/f8
display "ratio_2021 = " %20.6f f9
* f10 = p2023; expected 128.032374
quietly summarize value if role == "p2023"
assert r(N) == 1
scalar f10 = r(mean)
display "p2023 = " %20.6f f10
* f11 = a2023; expected 48.138328
quietly summarize value if role == "a2023"
assert r(N) == 1
scalar f11 = r(mean)
display "a2023 = " %20.6f f11
* f12 = ratio_2023; expected 2.6596763809495005
scalar f12 = f10/f11
display "ratio_2023 = " %20.6f f12
* f13 = p2024; expected 50.54624
quietly summarize value if role == "p2024"
assert r(N) == 1
scalar f13 = r(mean)
display "p2024 = " %20.6f f13
* f14 = a2024; expected 26.471538
quietly summarize value if role == "a2024"
assert r(N) == 1
scalar f14 = r(mean)
display "a2024 = " %20.6f f14
* f15 = ratio_2024; expected 1.9094561109369619
scalar f15 = f13/f14
display "ratio_2024 = " %20.6f f15
* f16 = p2025; expected 47.870501
quietly summarize value if role == "p2025"
assert r(N) == 1
scalar f16 = r(mean)
display "p2025 = " %20.6f f16
* f17 = a2025; expected 32.269619
quietly summarize value if role == "a2025"
assert r(N) == 1
scalar f17 = r(mean)
display "a2025 = " %20.6f f17
* f18 = ratio_2025; expected 1.4834541740328573
scalar f18 = f16/f17
display "ratio_2025 = " %20.6f f18
* f19 = p2026; expected 46.069
quietly summarize value if role == "p2026"
assert r(N) == 1
scalar f19 = r(mean)
display "p2026 = " %20.6f f19
* f20 = a2026; expected 31.845222
quietly summarize value if role == "a2026"
assert r(N) == 1
scalar f20 = r(mean)
display "a2026 = " %20.6f f20
* f21 = ratio_2026; expected 1.4466534414487675
scalar f21 = f19/f20
display "ratio_2026 = " %20.6f f21
* f22 = gap_2015; expected -0.14
quietly summarize value if role == "g2015"
assert r(N) == 1
scalar f22 = r(mean)
display "gap_2015 = " %20.6f f22
* f23 = gap_2020; expected 0.625
quietly summarize value if role == "g2020"
assert r(N) == 1
scalar f23 = r(mean)
display "gap_2020 = " %20.6f f23
* f24 = gap_2024; expected 8.285
quietly summarize value if role == "g2024"
assert r(N) == 1
scalar f24 = r(mean)
display "gap_2024 = " %20.6f f24
* f25 = gap_2025; expected 13.65
quietly summarize value if role == "g2025"
assert r(N) == 1
scalar f25 = r(mean)
display "gap_2025 = " %20.6f f25
* f26 = gap_2026; expected 13.8
quietly summarize value if role == "g2026"
assert r(N) == 1
scalar f26 = r(mean)
display "gap_2026 = " %20.6f f26
* f27 = gap_max_year; expected 2026
quietly summarize value if role == "gap"
levelsof label if role == "gap" & value == r(max), local(f27) clean
display "gap_max_year = `f27'"
* f28 = peak_mean_2026; expected 46.069
scalar f28 = f19*1
display "peak_mean_2026 = " %20.6f f28
* f29 = all_mean_2026; expected 31.845222
scalar f29 = f20*1
display "all_mean_2026 = " %20.6f f29
* f30 = n_intervals_2026; expected 33408.0
quietly summarize value if role == "n2026"
assert r(N) == 1
scalar f30 = r(mean)
display "n_intervals_2026 = " %20.6f f30
