* Reprint the figures of question q425 of chain 920 from q425.csv (Stata; not run here).
* How much solar and wind power did California throw away this year, against last year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q425.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_2015; expected 187769.977
quietly summarize value if role == "c2015"
scalar f1 = r(sum)
display "mwh_2015 = " %20.6f f1
* f2 = mwh_2016; expected 302162.475
quietly summarize value if role == "c2016"
scalar f2 = r(sum)
display "mwh_2016 = " %20.6f f2
* f3 = mwh_2017; expected 379417.723
quietly summarize value if role == "c2017"
scalar f3 = r(sum)
display "mwh_2017 = " %20.6f f3
* f4 = mwh_2018; expected 461042.682
quietly summarize value if role == "c2018"
scalar f4 = r(sum)
display "mwh_2018 = " %20.6f f4
* f5 = mwh_2019; expected 965241.412
quietly summarize value if role == "c2019"
scalar f5 = r(sum)
display "mwh_2019 = " %20.6f f5
* f6 = mwh_2020; expected 1587495.954
quietly summarize value if role == "c2020"
scalar f6 = r(sum)
display "mwh_2020 = " %20.6f f6
* f7 = mwh_2021; expected 1504802.592
quietly summarize value if role == "c2021"
scalar f7 = r(sum)
display "mwh_2021 = " %20.6f f7
* f8 = mwh_2022; expected 2449248.155
quietly summarize value if role == "c2022"
scalar f8 = r(sum)
display "mwh_2022 = " %20.6f f8
* f9 = mwh_2023; expected 2659525.801
quietly summarize value if role == "c2023"
scalar f9 = r(sum)
display "mwh_2023 = " %20.6f f9
* f10 = mwh_2024; expected 3423376.593
quietly summarize value if role == "c2024"
scalar f10 = r(sum)
display "mwh_2024 = " %20.6f f10
* f11 = mwh_2025; expected 3765627.878
quietly summarize value if role == "c2025"
scalar f11 = r(sum)
display "mwh_2025 = " %20.6f f11
* f12 = mwh_2026_ytd; expected 5663404.437
quietly summarize value if role == "c2026_ytd"
scalar f12 = r(sum)
display "mwh_2026_ytd = " %20.6f f12
* f13 = mwh_2025_ytd; expected 3745477.443
quietly summarize value if role == "c2025_ytd"
scalar f13 = r(sum)
display "mwh_2025_ytd = " %20.6f f13
* f14 = change_ytd; expected 51.206475627945736
scalar f14 = (f12/f13-1)*100
display "change_ytd = " %20.6f f14
* f15 = solar_2025; expected 3482322.883
quietly summarize value if role == "s2025"
scalar f15 = r(sum)
display "solar_2025 = " %20.6f f15
* f16 = solar_share_2025; expected 92.47655360065825
scalar f16 = f15/f11*100
display "solar_share_2025 = " %20.6f f16
* f17 = gen_2025; expected 79321347.508
quietly summarize value if role == "g2025"
scalar f17 = r(sum)
display "gen_2025 = " %20.6f f17
* f18 = local_2026; expected 4667286.605
quietly summarize value if role == "loc2026"
scalar f18 = r(sum)
display "local_2026 = " %20.6f f18
* f19 = system_2026; expected 996117.83
quietly summarize value if role == "sys2026"
scalar f19 = r(sum)
display "system_2026 = " %20.6f f19
* f20 = mwh_2025_04; expected 738184.8
quietly summarize value if role == "m2025_04"
scalar f20 = r(sum)
display "mwh_2025_04 = " %20.6f f20
* f21 = mwh_2025_05; expected 451682.969
quietly summarize value if role == "m2025_05"
scalar f21 = r(sum)
display "mwh_2025_05 = " %20.6f f21
* f22 = mwh_2026_04; expected 1459998.034
quietly summarize value if role == "m2026_04"
scalar f22 = r(sum)
display "mwh_2026_04 = " %20.6f f22
* f23 = mwh_2026_05; expected 1448984.51
quietly summarize value if role == "m2026_05"
scalar f23 = r(sum)
display "mwh_2026_05 = " %20.6f f23
