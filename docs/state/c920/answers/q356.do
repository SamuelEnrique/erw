* Reprint the figures of question q356 of chain 920 from q356.csv (Stata; not run here).
* How much of Ireland's electricity do data centres use, against its homes?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q356.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dc_2020; expected 3027000.0
quietly summarize value if role == "dc2020"
assert r(N) == 1
scalar f1 = r(mean)
display "dc_2020 = " %20.6f f1
* f2 = homes_2020; expected 8682858.0
quietly summarize value if role == "ho2020"
assert r(N) == 1
scalar f2 = r(mean)
display "homes_2020 = " %20.6f f2
* f3 = all_2020; expected 28759051.0
quietly summarize value if role == "fi2020"
assert r(N) == 1
scalar f3 = r(mean)
display "all_2020 = " %20.6f f3
* f4 = dc_share_2020; expected 10.525382078845368
scalar f4 = f1/f3*100
display "dc_share_2020 = " %20.6f f4
* f5 = dc_vs_homes_2020; expected 34.86179320219218
scalar f5 = f1/f2*100
display "dc_vs_homes_2020 = " %20.6f f5
* f6 = dc_2021; expected 4010000.0
quietly summarize value if role == "dc2021"
assert r(N) == 1
scalar f6 = r(mean)
display "dc_2021 = " %20.6f f6
* f7 = homes_2021; expected 8741723.0
quietly summarize value if role == "ho2021"
assert r(N) == 1
scalar f7 = r(mean)
display "homes_2021 = " %20.6f f7
* f8 = all_2021; expected 30025818.0
quietly summarize value if role == "fi2021"
assert r(N) == 1
scalar f8 = r(mean)
display "all_2021 = " %20.6f f8
* f9 = dc_share_2021; expected 13.355173204606782
scalar f9 = f6/f8*100
display "dc_share_2021 = " %20.6f f9
* f10 = dc_vs_homes_2021; expected 45.87196368496234
scalar f10 = f6/f7*100
display "dc_vs_homes_2021 = " %20.6f f10
* f11 = dc_2022; expected 5271000.0
quietly summarize value if role == "dc2022"
assert r(N) == 1
scalar f11 = r(mean)
display "dc_2022 = " %20.6f f11
* f12 = homes_2022; expected 8207373.0
quietly summarize value if role == "ho2022"
assert r(N) == 1
scalar f12 = r(mean)
display "homes_2022 = " %20.6f f12
* f13 = all_2022; expected 30405404.0
quietly summarize value if role == "fi2022"
assert r(N) == 1
scalar f13 = r(mean)
display "all_2022 = " %20.6f f13
* f14 = dc_share_2022; expected 17.335734134629487
scalar f14 = f11/f13*100
display "dc_share_2022 = " %20.6f f14
* f15 = dc_vs_homes_2022; expected 64.22274216122503
scalar f15 = f11/f12*100
display "dc_vs_homes_2022 = " %20.6f f15
* f16 = dc_2023; expected 6336000.0
quietly summarize value if role == "dc2023"
assert r(N) == 1
scalar f16 = r(mean)
display "dc_2023 = " %20.6f f16
* f17 = homes_2023; expected 8103767.0
quietly summarize value if role == "ho2023"
assert r(N) == 1
scalar f17 = r(mean)
display "homes_2023 = " %20.6f f17
* f18 = all_2023; expected 31642640.0
quietly summarize value if role == "fi2023"
assert r(N) == 1
scalar f18 = r(mean)
display "all_2023 = " %20.6f f18
* f19 = dc_share_2023; expected 20.023613706062452
scalar f19 = f16/f18*100
display "dc_share_2023 = " %20.6f f19
* f20 = dc_vs_homes_2023; expected 78.18586097058319
scalar f20 = f16/f17*100
display "dc_vs_homes_2023 = " %20.6f f20
* f21 = dc_2024; expected 6969000.0
quietly summarize value if role == "dc2024"
assert r(N) == 1
scalar f21 = r(mean)
display "dc_2024 = " %20.6f f21
* f22 = homes_2024; expected 8370999.0
quietly summarize value if role == "ho2024"
assert r(N) == 1
scalar f22 = r(mean)
display "homes_2024 = " %20.6f f22
* f23 = all_2024; expected 32917009.0
quietly summarize value if role == "fi2024"
assert r(N) == 1
scalar f23 = r(mean)
display "all_2024 = " %20.6f f23
* f24 = dc_share_2024; expected 21.17142538679623
scalar f24 = f21/f23*100
display "dc_share_2024 = " %20.6f f24
* f25 = dc_vs_homes_2024; expected 83.25171225083172
scalar f25 = f21/f22*100
display "dc_vs_homes_2024 = " %20.6f f25
* f26 = dc_growth; expected 130.22794846382558
scalar f26 = (f21/f1-1)*100
display "dc_growth = " %20.6f f26
