* Reprint the figures of question q281 of chain 920 from q281.csv (Stata; not run here).
* How much generating capacity is set to close in the last month of 2026, and what does it burn?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q281.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec_mw_2012; expected 2423.5
quietly summarize value if role == "dec2012"
scalar f1 = r(sum)
display "dec_mw_2012 = " %20.6f f1
* f2 = rest_mw_2012; expected 16759.4
quietly summarize value if role == "all2012"
scalar f2 = r(sum)
display "rest_mw_2012 = " %20.6f f2
* f3 = dec_mw_2013; expected 2937.4
quietly summarize value if role == "dec2013"
scalar f3 = r(sum)
display "dec_mw_2013 = " %20.6f f3
* f4 = rest_mw_2013; expected 17107.4
quietly summarize value if role == "all2013"
scalar f4 = r(sum)
display "rest_mw_2013 = " %20.6f f4
* f5 = dec_mw_2014; expected 3127.6
quietly summarize value if role == "dec2014"
scalar f5 = r(sum)
display "dec_mw_2014 = " %20.6f f5
* f6 = rest_mw_2014; expected 8514.1
quietly summarize value if role == "all2014"
scalar f6 = r(sum)
display "rest_mw_2014 = " %20.6f f6
* f7 = dec_mw_2015; expected 3455.3
quietly summarize value if role == "dec2015"
scalar f7 = r(sum)
display "dec_mw_2015 = " %20.6f f7
* f8 = rest_mw_2015; expected 22258.9
quietly summarize value if role == "all2015"
scalar f8 = r(sum)
display "rest_mw_2015 = " %20.6f f8
* f9 = dec_mw_2016; expected 4915.5
quietly summarize value if role == "dec2016"
scalar f9 = r(sum)
display "dec_mw_2016 = " %20.6f f9
* f10 = rest_mw_2016; expected 13996.1
quietly summarize value if role == "all2016"
scalar f10 = r(sum)
display "rest_mw_2016 = " %20.6f f10
* f11 = dec_mw_2017; expected 3653.7
quietly summarize value if role == "dec2017"
scalar f11 = r(sum)
display "dec_mw_2017 = " %20.6f f11
* f12 = rest_mw_2017; expected 10302.3
quietly summarize value if role == "all2017"
scalar f12 = r(sum)
display "rest_mw_2017 = " %20.6f f12
* f13 = dec_mw_2018; expected 6151.6
quietly summarize value if role == "dec2018"
scalar f13 = r(sum)
display "dec_mw_2018 = " %20.6f f13
* f14 = rest_mw_2018; expected 20029.1
quietly summarize value if role == "all2018"
scalar f14 = r(sum)
display "rest_mw_2018 = " %20.6f f14
* f15 = dec_mw_2019; expected 2240.2
quietly summarize value if role == "dec2019"
scalar f15 = r(sum)
display "dec_mw_2019 = " %20.6f f15
* f16 = rest_mw_2019; expected 19310.1
quietly summarize value if role == "all2019"
scalar f16 = r(sum)
display "rest_mw_2019 = " %20.6f f16
* f17 = dec_mw_2020; expected 3893.3
quietly summarize value if role == "dec2020"
scalar f17 = r(sum)
display "dec_mw_2020 = " %20.6f f17
* f18 = rest_mw_2020; expected 15254.5
quietly summarize value if role == "all2020"
scalar f18 = r(sum)
display "rest_mw_2020 = " %20.6f f18
* f19 = dec_mw_2021; expected 2147.3
quietly summarize value if role == "dec2021"
scalar f19 = r(sum)
display "dec_mw_2021 = " %20.6f f19
* f20 = rest_mw_2021; expected 8956.4
quietly summarize value if role == "all2021"
scalar f20 = r(sum)
display "rest_mw_2021 = " %20.6f f20
* f21 = dec_mw_2022; expected 4144.7
quietly summarize value if role == "dec2022"
scalar f21 = r(sum)
display "dec_mw_2022 = " %20.6f f21
* f22 = rest_mw_2022; expected 14811.9
quietly summarize value if role == "all2022"
scalar f22 = r(sum)
display "rest_mw_2022 = " %20.6f f22
* f23 = dec_mw_2023; expected 1993.1
quietly summarize value if role == "dec2023"
scalar f23 = r(sum)
display "dec_mw_2023 = " %20.6f f23
* f24 = rest_mw_2023; expected 15349.4
quietly summarize value if role == "all2023"
scalar f24 = r(sum)
display "rest_mw_2023 = " %20.6f f24
* f25 = dec_mw_2024; expected 1773.5
quietly summarize value if role == "dec2024"
scalar f25 = r(sum)
display "dec_mw_2024 = " %20.6f f25
* f26 = rest_mw_2024; expected 9708.0
quietly summarize value if role == "all2024"
scalar f26 = r(sum)
display "rest_mw_2024 = " %20.6f f26
* f27 = dec_mw_2025; expected 254.0
quietly summarize value if role == "dec2025"
scalar f27 = r(sum)
display "dec_mw_2025 = " %20.6f f27
* f28 = rest_mw_2025; expected 5456.2
quietly summarize value if role == "all2025"
scalar f28 = r(sum)
display "rest_mw_2025 = " %20.6f f28
* f29 = dec26_mw; expected 3893.9
quietly summarize value if role == "dec26"
scalar f29 = r(sum)
display "dec26_mw = " %20.6f f29
* f30 = dec26_units; expected 15.0
quietly summarize value if role == "dec26"
scalar f30 = r(N)
display "dec26_units = " %20.6f f30
* f31 = nov26_mw; expected 2512.9
quietly summarize value if role == "nov26"
scalar f31 = r(sum)
display "nov26_mw = " %20.6f f31
* f32 = ret26_mw; expected 2233.8
quietly summarize value if role == "ret26"
scalar f32 = r(sum)
display "ret26_mw = " %20.6f f32
* f33 = ret26_units; expected 56.0
quietly summarize value if role == "ret26"
scalar f33 = r(N)
display "ret26_units = " %20.6f f33
