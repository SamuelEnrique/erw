* Reprint the figures of question q344 of chain 920 from q344.csv (Stata; not run here).
* How many times did a winter storm cut the power to 50,000 customers or more last winter, against the winters before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q344.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_2017; expected 8.0
quietly summarize value if role == "w2017"
scalar f1 = r(N)
display "n_2017 = " %20.6f f1
* f2 = cust_2017; expected 801104.0
quietly summarize value if role == "w2017"
scalar f2 = r(sum)
display "cust_2017 = " %20.6f f2
* f3 = max_2017; expected 169250.0
quietly summarize value if role == "w2017"
scalar f3 = r(max)
display "max_2017 = " %20.6f f3
* f4 = n_2018; expected 5.0
quietly summarize value if role == "w2018"
scalar f4 = r(N)
display "n_2018 = " %20.6f f4
* f5 = cust_2018; expected 1303372.0
quietly summarize value if role == "w2018"
scalar f5 = r(sum)
display "cust_2018 = " %20.6f f5
* f6 = max_2018; expected 717000.0
quietly summarize value if role == "w2018"
scalar f6 = r(max)
display "max_2018 = " %20.6f f6
* f7 = n_2019; expected 20.0
quietly summarize value if role == "w2019"
scalar f7 = r(N)
display "n_2019 = " %20.6f f7
* f8 = cust_2019; expected 2582803.0
quietly summarize value if role == "w2019"
scalar f8 = r(sum)
display "cust_2019 = " %20.6f f8
* f9 = max_2019; expected 233000.0
quietly summarize value if role == "w2019"
scalar f9 = r(max)
display "max_2019 = " %20.6f f9
* f10 = n_2020; expected 6.0
quietly summarize value if role == "w2020"
scalar f10 = r(N)
display "n_2020 = " %20.6f f10
* f11 = cust_2020; expected 559972.0
quietly summarize value if role == "w2020"
scalar f11 = r(sum)
display "cust_2020 = " %20.6f f11
* f12 = max_2020; expected 145000.0
quietly summarize value if role == "w2020"
scalar f12 = r(max)
display "max_2020 = " %20.6f f12
* f13 = n_2021; expected 28.0
quietly summarize value if role == "w2021"
scalar f13 = r(N)
display "n_2021 = " %20.6f f13
* f14 = cust_2021; expected 7953679.0
quietly summarize value if role == "w2021"
scalar f14 = r(sum)
display "cust_2021 = " %20.6f f14
* f15 = max_2021; expected 2000000.0
quietly summarize value if role == "w2021"
scalar f15 = r(max)
display "max_2021 = " %20.6f f15
* f16 = n_2022; expected 17.0
quietly summarize value if role == "w2022"
scalar f16 = r(N)
display "n_2022 = " %20.6f f16
* f17 = cust_2022; expected 2126664.0
quietly summarize value if role == "w2022"
scalar f17 = r(sum)
display "cust_2022 = " %20.6f f17
* f18 = max_2022; expected 258000.0
quietly summarize value if role == "w2022"
scalar f18 = r(max)
display "max_2022 = " %20.6f f18
* f19 = n_2023; expected 20.0
quietly summarize value if role == "w2023"
scalar f19 = r(N)
display "n_2023 = " %20.6f f19
* f20 = cust_2023; expected 3789863.0
quietly summarize value if role == "w2023"
scalar f20 = r(sum)
display "cust_2023 = " %20.6f f20
* f21 = max_2023; expected 623358.0
quietly summarize value if role == "w2023"
scalar f21 = r(max)
display "max_2023 = " %20.6f f21
* f22 = n_2024; expected 22.0
quietly summarize value if role == "w2024"
scalar f22 = r(N)
display "n_2024 = " %20.6f f22
* f23 = cust_2024; expected 2965828.0
quietly summarize value if role == "w2024"
scalar f23 = r(sum)
display "cust_2024 = " %20.6f f23
* f24 = max_2024; expected 730000.0
quietly summarize value if role == "w2024"
scalar f24 = r(max)
display "max_2024 = " %20.6f f24
* f25 = n_2025; expected 19.0
quietly summarize value if role == "w2025"
scalar f25 = r(N)
display "n_2025 = " %20.6f f25
* f26 = cust_2025; expected 1229153.0
quietly summarize value if role == "w2025"
scalar f26 = r(sum)
display "cust_2025 = " %20.6f f26
* f27 = max_2025; expected 118000.0
quietly summarize value if role == "w2025"
scalar f27 = r(max)
display "max_2025 = " %20.6f f27
