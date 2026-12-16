* Reprint the figures of question q363 of chain 920 from q363.csv (Stata; not run here).
* How many disasters were declared for winter storms in 2025, against the winters before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q363.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_2015; expected 5.0
quietly summarize value if role == "y2015"
scalar f1 = r(N)
display "n_2015 = " %20.6f f1
* f2 = n_2016; expected 5.0
quietly summarize value if role == "y2016"
scalar f2 = r(N)
display "n_2016 = " %20.6f f2
* f3 = n_2017; expected 3.0
quietly summarize value if role == "y2017"
scalar f3 = r(N)
display "n_2017 = " %20.6f f3
* f4 = n_2018; expected 3.0
quietly summarize value if role == "y2018"
scalar f4 = r(N)
display "n_2018 = " %20.6f f4
* f5 = n_2020; expected 1.0
quietly summarize value if role == "y2020"
scalar f5 = r(N)
display "n_2020 = " %20.6f f5
* f6 = n_2021; expected 12.0
quietly summarize value if role == "y2021"
scalar f6 = r(N)
display "n_2021 = " %20.6f f6
* f7 = n_2022; expected 5.0
quietly summarize value if role == "y2022"
scalar f7 = r(N)
display "n_2022 = " %20.6f f7
* f8 = n_2023; expected 9.0
quietly summarize value if role == "y2023"
scalar f8 = r(N)
display "n_2023 = " %20.6f f8
* f9 = n_2024; expected 4.0
quietly summarize value if role == "y2024"
scalar f9 = r(N)
display "n_2024 = " %20.6f f9
* f10 = n_2025; expected 3.0
quietly summarize value if role == "y2025"
scalar f10 = r(N)
display "n_2025 = " %20.6f f10
* f11 = n_2026; expected 21.0
quietly summarize value if role == "y2026"
scalar f11 = r(N)
display "n_2026 = " %20.6f f11
