* Reprint the figures of question q210 of chain 920 from q210.csv (Stata; not run here).
* Did Americans burn more jet fuel this year than in 2019, before the pandemic?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q210.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jet_2017; expected 351307.0
quietly summarize value if role == "j2017"
scalar f1 = r(sum)
display "jet_2017 = " %20.6f f1
* f2 = jet_2018; expected 357790.0
quietly summarize value if role == "j2018"
scalar f2 = r(sum)
display "jet_2018 = " %20.6f f2
* f3 = jet_2019; expected 367232.0
quietly summarize value if role == "j2019"
scalar f3 = r(sum)
display "jet_2019 = " %20.6f f3
* f4 = jet_2020; expected 234192.0
quietly summarize value if role == "j2020"
scalar f4 = r(sum)
display "jet_2020 = " %20.6f f4
* f5 = jet_2021; expected 269275.0
quietly summarize value if role == "j2021"
scalar f5 = r(sum)
display "jet_2021 = " %20.6f f5
* f6 = jet_2022; expected 326785.0
quietly summarize value if role == "j2022"
scalar f6 = r(sum)
display "jet_2022 = " %20.6f f6
* f7 = jet_2023; expected 346741.0
quietly summarize value if role == "j2023"
scalar f7 = r(sum)
display "jet_2023 = " %20.6f f7
* f8 = jet_2024; expected 357064.0
quietly summarize value if role == "j2024"
scalar f8 = r(sum)
display "jet_2024 = " %20.6f f8
* f9 = jet_2025; expected 367766.0
quietly summarize value if role == "j2025"
scalar f9 = r(sum)
display "jet_2025 = " %20.6f f9
* f10 = jet_2026; expected 369023.0
quietly summarize value if role == "j2026"
scalar f10 = r(sum)
display "jet_2026 = " %20.6f f10
* f11 = pct_2019; expected 0.48770259672359373
scalar f11 = (f10/f3-1)*100
display "pct_2019 = " %20.6f f11
* f12 = pct_2025; expected 0.3417934229917874
scalar f12 = (f10/f9-1)*100
display "pct_2025 = " %20.6f f12
* f13 = pct_2020_2019; expected -36.22777971418613
scalar f13 = (f4/f3-1)*100
display "pct_2020_2019 = " %20.6f f13
