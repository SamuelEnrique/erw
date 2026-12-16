* Reprint the figures of question q322 of chain 920 from q322.csv (Stata; not run here).
* Was last winter's busiest day the busiest winter day the lower 48 has had?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q322.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wmax_2019; expected 12950136.0
quietly summarize value if role == "w2019"
scalar f1 = r(max)
display "wmax_2019 = " %20.6f f1
* f2 = wmax_at_2019; expected 2019-01-30
quietly summarize value if role == "w2019"
levelsof label if role == "w2019" & value == r(max), local(f2) clean
display "wmax_at_2019 = `f2'"
* f3 = wn_2019; expected 59.0
quietly summarize value if role == "w2019"
scalar f3 = r(N)
display "wn_2019 = " %20.6f f3
* f4 = wmax_2020; expected 12171086.0
quietly summarize value if role == "w2020"
scalar f4 = r(max)
display "wmax_2020 = " %20.6f f4
* f5 = wmax_at_2020; expected 2020-01-21
quietly summarize value if role == "w2020"
levelsof label if role == "w2020" & value == r(max), local(f5) clean
display "wmax_at_2020 = `f5'"
* f6 = wn_2020; expected 91.0
quietly summarize value if role == "w2020"
scalar f6 = r(N)
display "wn_2020 = " %20.6f f6
* f7 = wmax_2021; expected 12611260.0
quietly summarize value if role == "w2021"
scalar f7 = r(max)
display "wmax_2021 = " %20.6f f7
* f8 = wmax_at_2021; expected 2021-02-15
quietly summarize value if role == "w2021"
levelsof label if role == "w2021" & value == r(max), local(f8) clean
display "wmax_at_2021 = `f8'"
* f9 = wn_2021; expected 90.0
quietly summarize value if role == "w2021"
scalar f9 = r(N)
display "wn_2021 = " %20.6f f9
* f10 = wmax_2022; expected 13026840.0
quietly summarize value if role == "w2022"
scalar f10 = r(max)
display "wmax_2022 = " %20.6f f10
* f11 = wmax_at_2022; expected 2022-01-21
quietly summarize value if role == "w2022"
levelsof label if role == "w2022" & value == r(max), local(f11) clean
display "wmax_at_2022 = `f11'"
* f12 = wn_2022; expected 90.0
quietly summarize value if role == "w2022"
scalar f12 = r(N)
display "wn_2022 = " %20.6f f12
* f13 = wmax_2023; expected 14024834.0
quietly summarize value if role == "w2023"
scalar f13 = r(max)
display "wmax_2023 = " %20.6f f13
* f14 = wmax_at_2023; expected 2022-12-24
quietly summarize value if role == "w2023"
levelsof label if role == "w2023" & value == r(max), local(f14) clean
display "wmax_at_2023 = `f14'"
* f15 = wn_2023; expected 90.0
quietly summarize value if role == "w2023"
scalar f15 = r(N)
display "wn_2023 = " %20.6f f15
* f16 = wmax_2024; expected 14282931.0
quietly summarize value if role == "w2024"
scalar f16 = r(max)
display "wmax_2024 = " %20.6f f16
* f17 = wmax_at_2024; expected 2024-01-17
quietly summarize value if role == "w2024"
levelsof label if role == "w2024" & value == r(max), local(f17) clean
display "wmax_at_2024 = `f17'"
* f18 = wn_2024; expected 91.0
quietly summarize value if role == "w2024"
scalar f18 = r(N)
display "wn_2024 = " %20.6f f18
* f19 = wmax_2025; expected 15145540.0
quietly summarize value if role == "w2025"
scalar f19 = r(max)
display "wmax_2025 = " %20.6f f19
* f20 = wmax_at_2025; expected 2025-01-21
quietly summarize value if role == "w2025"
levelsof label if role == "w2025" & value == r(max), local(f20) clean
display "wmax_at_2025 = `f20'"
* f21 = wn_2025; expected 90.0
quietly summarize value if role == "w2025"
scalar f21 = r(N)
display "wn_2025 = " %20.6f f21
* f22 = wmax_2026; expected 14499670.0
quietly summarize value if role == "w2026"
scalar f22 = r(max)
display "wmax_2026 = " %20.6f f22
* f23 = wmax_at_2026; expected 2026-01-27
quietly summarize value if role == "w2026"
levelsof label if role == "w2026" & value == r(max), local(f23) clean
display "wmax_at_2026 = `f23'"
* f24 = wn_2026; expected 90.0
quietly summarize value if role == "w2026"
scalar f24 = r(N)
display "wn_2026 = " %20.6f f24
* f25 = smax_2019; expected 14183758.0
quietly summarize value if role == "s2019"
scalar f25 = r(max)
display "smax_2019 = " %20.6f f25
* f26 = smax_at_2019; expected 2019-07-19
quietly summarize value if role == "s2019"
levelsof label if role == "s2019" & value == r(max), local(f26) clean
display "smax_at_2019 = `f26'"
* f27 = smax_2020; expected 13690970.0
quietly summarize value if role == "s2020"
scalar f27 = r(max)
display "smax_2020 = " %20.6f f27
* f28 = smax_at_2020; expected 2020-07-20
quietly summarize value if role == "s2020"
levelsof label if role == "s2020" & value == r(max), local(f28) clean
display "smax_at_2020 = `f28'"
* f29 = smax_2021; expected 14192700.0
quietly summarize value if role == "s2021"
scalar f29 = r(max)
display "smax_2021 = " %20.6f f29
* f30 = smax_at_2021; expected 2021-08-12
quietly summarize value if role == "s2021"
levelsof label if role == "s2021" & value == r(max), local(f30) clean
display "smax_at_2021 = `f30'"
* f31 = smax_2022; expected 14798640.0
quietly summarize value if role == "s2022"
scalar f31 = r(max)
display "smax_2022 = " %20.6f f31
* f32 = smax_at_2022; expected 2022-07-20
quietly summarize value if role == "s2022"
levelsof label if role == "s2022" & value == r(max), local(f32) clean
display "smax_at_2022 = `f32'"
* f33 = smax_2023; expected 14768579.0
quietly summarize value if role == "s2023"
scalar f33 = r(max)
display "smax_2023 = " %20.6f f33
* f34 = smax_at_2023; expected 2023-07-27
quietly summarize value if role == "s2023"
levelsof label if role == "s2023" & value == r(max), local(f34) clean
display "smax_at_2023 = `f34'"
* f35 = smax_2024; expected 14842467.0
quietly summarize value if role == "s2024"
scalar f35 = r(max)
display "smax_2024 = " %20.6f f35
* f36 = smax_at_2024; expected 2024-07-15
quietly summarize value if role == "s2024"
levelsof label if role == "s2024" & value == r(max), local(f36) clean
display "smax_at_2024 = `f36'"
* f37 = smax_2025; expected 15349589.0
quietly summarize value if role == "s2025"
scalar f37 = r(max)
display "smax_2025 = " %20.6f f37
* f38 = smax_at_2025; expected 2025-07-29
quietly summarize value if role == "s2025"
levelsof label if role == "s2025" & value == r(max), local(f38) clean
display "smax_at_2025 = `f38'"
* f39 = smax_2026; expected 15289292.0
quietly summarize value if role == "s2026"
scalar f39 = r(max)
display "smax_2026 = " %20.6f f39
* f40 = smax_at_2026; expected 2026-07-02
quietly summarize value if role == "s2026"
levelsof label if role == "s2026" & value == r(max), local(f40) clean
display "smax_at_2026 = `f40'"
* f41 = w2026_vs_s2025; expected -5.537079852756966
scalar f41 = (f22/f37-1)*100
display "w2026_vs_s2025 = " %20.6f f41
* f42 = w2026_vs_w2025; expected -4.264423718137489
scalar f42 = (f22/f19-1)*100
display "w2026_vs_w2025 = " %20.6f f42
