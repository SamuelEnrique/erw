* Reprint the figures of question q371 of chain 920 from q371.csv (Stata; not run here).
* How many fires, injuries and spills were there on offshore oil and gas platforms in 2025, against 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q371.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_2018; expected 503.0
quietly summarize value if role == "n2018"
scalar f1 = r(N)
display "n_2018 = " %20.6f f1
* f2 = fires_2018; expected 77.0
quietly summarize value if role == "fire2018"
scalar f2 = r(N)
display "fires_2018 = " %20.6f f2
* f3 = injuries_2018; expected 168.0
quietly summarize value if role == "inj2018"
scalar f3 = r(sum)
display "injuries_2018 = " %20.6f f3
* f4 = deaths_2018; expected 1.0
quietly summarize value if role == "fat2018"
scalar f4 = r(sum)
display "deaths_2018 = " %20.6f f4
* f5 = n_2020; expected 687.0
quietly summarize value if role == "n2020"
scalar f5 = r(N)
display "n_2020 = " %20.6f f5
* f6 = fires_2020; expected 87.0
quietly summarize value if role == "fire2020"
scalar f6 = r(N)
display "fires_2020 = " %20.6f f6
* f7 = injuries_2020; expected 160.0
quietly summarize value if role == "inj2020"
scalar f7 = r(sum)
display "injuries_2020 = " %20.6f f7
* f8 = deaths_2020; expected 6.0
quietly summarize value if role == "fat2020"
scalar f8 = r(sum)
display "deaths_2020 = " %20.6f f8
* f9 = n_2021; expected 773.0
quietly summarize value if role == "n2021"
scalar f9 = r(N)
display "n_2021 = " %20.6f f9
* f10 = fires_2021; expected 117.0
quietly summarize value if role == "fire2021"
scalar f10 = r(N)
display "fires_2021 = " %20.6f f10
* f11 = injuries_2021; expected 164.0
quietly summarize value if role == "inj2021"
scalar f11 = r(sum)
display "injuries_2021 = " %20.6f f11
* f12 = deaths_2021; expected 8.0
quietly summarize value if role == "fat2021"
scalar f12 = r(sum)
display "deaths_2021 = " %20.6f f12
* f13 = n_2022; expected 870.0
quietly summarize value if role == "n2022"
scalar f13 = r(N)
display "n_2022 = " %20.6f f13
* f14 = fires_2022; expected 126.0
quietly summarize value if role == "fire2022"
scalar f14 = r(N)
display "fires_2022 = " %20.6f f14
* f15 = injuries_2022; expected 199.0
quietly summarize value if role == "inj2022"
scalar f15 = r(sum)
display "injuries_2022 = " %20.6f f15
* f16 = deaths_2022; expected 1.0
quietly summarize value if role == "fat2022"
scalar f16 = r(sum)
display "deaths_2022 = " %20.6f f16
* f17 = n_2023; expected 943.0
quietly summarize value if role == "n2023"
scalar f17 = r(N)
display "n_2023 = " %20.6f f17
* f18 = fires_2023; expected 149.0
quietly summarize value if role == "fire2023"
scalar f18 = r(N)
display "fires_2023 = " %20.6f f18
* f19 = injuries_2023; expected 203.0
quietly summarize value if role == "inj2023"
scalar f19 = r(sum)
display "injuries_2023 = " %20.6f f19
* f20 = n_2024; expected 1042.0
quietly summarize value if role == "n2024"
scalar f20 = r(N)
display "n_2024 = " %20.6f f20
* f21 = fires_2024; expected 160.0
quietly summarize value if role == "fire2024"
scalar f21 = r(N)
display "fires_2024 = " %20.6f f21
* f22 = injuries_2024; expected 223.0
quietly summarize value if role == "inj2024"
scalar f22 = r(sum)
display "injuries_2024 = " %20.6f f22
* f23 = deaths_2024; expected 3.0
quietly summarize value if role == "fat2024"
scalar f23 = r(sum)
display "deaths_2024 = " %20.6f f23
