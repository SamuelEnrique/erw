* Reprint the figures of question q23 of chain 920 from q23.csv (Stata; not run here).
* Did US electricity get cleaner this year: less CO2 for each unit of power?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q23.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean_2019; expected 392.68944
quietly summarize value if role == "y2019"
scalar f1 = r(mean)
display "mean_2019 = " %20.6f f1
* f2 = n_2019; expected 10.0
quietly summarize value if role == "y2019"
scalar f2 = r(N)
display "n_2019 = " %20.6f f2
* f3 = mean_2020; expected 363.15435
quietly summarize value if role == "y2020"
scalar f3 = r(mean)
display "mean_2020 = " %20.6f f3
* f4 = n_2020; expected 10.0
quietly summarize value if role == "y2020"
scalar f4 = r(N)
display "n_2020 = " %20.6f f4
* f5 = mean_2021; expected 388.18341
quietly summarize value if role == "y2021"
scalar f5 = r(mean)
display "mean_2021 = " %20.6f f5
* f6 = n_2021; expected 10.0
quietly summarize value if role == "y2021"
scalar f6 = r(N)
display "n_2021 = " %20.6f f6
* f7 = mean_2022; expected 371.9404
quietly summarize value if role == "y2022"
scalar f7 = r(mean)
display "mean_2022 = " %20.6f f7
* f8 = n_2022; expected 10.0
quietly summarize value if role == "y2022"
scalar f8 = r(N)
display "n_2022 = " %20.6f f8
* f9 = mean_2023; expected 346.64153999999996
quietly summarize value if role == "y2023"
scalar f9 = r(mean)
display "mean_2023 = " %20.6f f9
* f10 = n_2023; expected 10.0
quietly summarize value if role == "y2023"
scalar f10 = r(N)
display "n_2023 = " %20.6f f10
* f11 = mean_2024; expected 337.40360999999996
quietly summarize value if role == "y2024"
scalar f11 = r(mean)
display "mean_2024 = " %20.6f f11
* f12 = n_2024; expected 10.0
quietly summarize value if role == "y2024"
scalar f12 = r(N)
display "n_2024 = " %20.6f f12
* f13 = mean_2025; expected 345.15981999999997
quietly summarize value if role == "y2025"
scalar f13 = r(mean)
display "mean_2025 = " %20.6f f13
* f14 = n_2025; expected 10.0
quietly summarize value if role == "y2025"
scalar f14 = r(N)
display "n_2025 = " %20.6f f14
* f15 = mean_2026; expected 330.64267
quietly summarize value if role == "y2026"
scalar f15 = r(mean)
display "mean_2026 = " %20.6f f15
* f16 = n_2026; expected 10.0
quietly summarize value if role == "y2026"
scalar f16 = r(N)
display "n_2026 = " %20.6f f16
* f17 = 2026_vs_2025_pct; expected -4.205921187466133
scalar f17 = (f15/f13-1)*100
display "2026_vs_2025_pct = " %20.6f f17
