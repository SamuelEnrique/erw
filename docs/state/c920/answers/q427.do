* Reprint the figures of question q427 of chain 920 from q427.csv (Stata; not run here).
* On how many days this year did Portugal make all the electricity it used from renewables?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q427.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = days_2020; expected 3.0
quietly summarize value if role == "ok2020"
scalar f1 = r(N)
display "days_2020 = " %20.6f f1
* f2 = full_days_2020; expected 366.0
quietly summarize value if role == "l2020"
scalar f2 = r(N)
display "full_days_2020 = " %20.6f f2
* f3 = ren_2020; expected 27101328.4
quietly summarize value if role == "r2020"
scalar f3 = r(sum)
display "ren_2020 = " %20.6f f3
* f4 = load_2020; expected 48809352.0
quietly summarize value if role == "l2020"
scalar f4 = r(sum)
display "load_2020 = " %20.6f f4
* f5 = share_2020; expected 55.52486826704849
scalar f5 = f3/f4*100
display "share_2020 = " %20.6f f5
* f6 = days_2021; expected 13.0
quietly summarize value if role == "ok2021"
scalar f6 = r(N)
display "days_2021 = " %20.6f f6
* f7 = full_days_2021; expected 365.0
quietly summarize value if role == "l2021"
scalar f7 = r(N)
display "full_days_2021 = " %20.6f f7
* f8 = ren_2021; expected 27864000.2
quietly summarize value if role == "r2021"
scalar f8 = r(sum)
display "ren_2021 = " %20.6f f8
* f9 = load_2021; expected 49469726.3
quietly summarize value if role == "l2021"
scalar f9 = r(sum)
display "load_2021 = " %20.6f f9
* f10 = share_2021; expected 56.32535751466246
scalar f10 = f8/f9*100
display "share_2021 = " %20.6f f10
* f11 = days_2022; expected 7.0
quietly summarize value if role == "ok2022"
scalar f11 = r(N)
display "days_2022 = " %20.6f f11
* f12 = full_days_2022; expected 365.0
quietly summarize value if role == "l2022"
scalar f12 = r(N)
display "full_days_2022 = " %20.6f f12
* f13 = ren_2022; expected 24224078.2
quietly summarize value if role == "r2022"
scalar f13 = r(sum)
display "ren_2022 = " %20.6f f13
* f14 = load_2022; expected 50308200.6
quietly summarize value if role == "l2022"
scalar f14 = r(sum)
display "load_2022 = " %20.6f f14
* f15 = share_2022; expected 48.151350895265374
scalar f15 = f13/f14*100
display "share_2022 = " %20.6f f15
* f16 = days_2023; expected 12.0
quietly summarize value if role == "ok2023"
scalar f16 = r(N)
display "days_2023 = " %20.6f f16
* f17 = full_days_2023; expected 365.0
quietly summarize value if role == "l2023"
scalar f17 = r(N)
display "full_days_2023 = " %20.6f f17
* f18 = ren_2023; expected 29286921.2
quietly summarize value if role == "r2023"
scalar f18 = r(sum)
display "ren_2023 = " %20.6f f18
* f19 = load_2023; expected 50703111.4
quietly summarize value if role == "l2023"
scalar f19 = r(sum)
display "load_2023 = " %20.6f f19
* f20 = share_2023; expected 57.76158581068853
scalar f20 = f18/f19*100
display "share_2023 = " %20.6f f20
* f21 = days_2024; expected 23.0
quietly summarize value if role == "ok2024"
scalar f21 = r(N)
display "days_2024 = " %20.6f f21
* f22 = full_days_2024; expected 366.0
quietly summarize value if role == "l2024"
scalar f22 = r(N)
display "full_days_2024 = " %20.6f f22
* f23 = ren_2024; expected 34222578.9
quietly summarize value if role == "r2024"
scalar f23 = r(sum)
display "ren_2024 = " %20.6f f23
* f24 = load_2024; expected 51406588.1
quietly summarize value if role == "l2024"
scalar f24 = r(sum)
display "load_2024 = " %20.6f f24
* f25 = share_2024; expected 66.57236001235414
scalar f25 = f23/f24*100
display "share_2024 = " %20.6f f25
* f26 = days_2025; expected 17.0
quietly summarize value if role == "ok2025"
scalar f26 = r(N)
display "days_2025 = " %20.6f f26
* f27 = full_days_2025; expected 365.0
quietly summarize value if role == "l2025"
scalar f27 = r(N)
display "full_days_2025 = " %20.6f f27
* f28 = ren_2025; expected 34704752.8
quietly summarize value if role == "r2025"
scalar f28 = r(sum)
display "ren_2025 = " %20.6f f28
* f29 = load_2025; expected 53036063.7
quietly summarize value if role == "l2025"
scalar f29 = r(sum)
display "load_2025 = " %20.6f f29
* f30 = share_2025; expected 65.43613982423058
scalar f30 = f28/f29*100
display "share_2025 = " %20.6f f30
* f31 = days_2026; expected 1.0
quietly summarize value if role == "ok2026"
scalar f31 = r(N)
display "days_2026 = " %20.6f f31
* f32 = full_days_2026; expected 294.0
quietly summarize value if role == "l2026"
scalar f32 = r(N)
display "full_days_2026 = " %20.6f f32
* f33 = ren_2026; expected 25863062.7
quietly summarize value if role == "r2026"
scalar f33 = r(sum)
display "ren_2026 = " %20.6f f33
* f34 = load_2026; expected 43415889.6
quietly summarize value if role == "l2026"
scalar f34 = r(sum)
display "load_2026 = " %20.6f f34
* f35 = share_2026; expected 59.570500428027614
scalar f35 = f33/f34*100
display "share_2026 = " %20.6f f35
* f36 = days_2025_same; expected 16.0
quietly summarize value if role == "oks2025"
scalar f36 = r(N)
display "days_2025_same = " %20.6f f36
* f37 = days_all; expected 76.0
quietly summarize value if role == "okall"
scalar f37 = r(N)
display "days_all = " %20.6f f37
