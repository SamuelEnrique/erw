* Reprint the figures of question q273 of chain 920 from q273.csv (Stata; not run here).
* How much of a gallon of the country's gasoline is ethanol, made from corn?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q273.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gas_2017; expected 3404185.0
quietly summarize value if role == "g2017"
scalar f1 = r(sum)
display "gas_2017 = " %20.6f f1
* f2 = eth_2017; expected 0.0
quietly summarize value if role == "e2017"
scalar f2 = r(sum)
display "eth_2017 = " %20.6f f2
* f3 = eth_share_2017; expected 0.0
scalar f3 = f2/f1*100
display "eth_share_2017 = " %20.6f f3
* f4 = gas_2018; expected 3405079.0
quietly summarize value if role == "g2018"
scalar f4 = r(sum)
display "gas_2018 = " %20.6f f4
* f5 = eth_2018; expected 0.0
quietly summarize value if role == "e2018"
scalar f5 = r(sum)
display "eth_2018 = " %20.6f f5
* f6 = eth_share_2018; expected 0.0
scalar f6 = f5/f4*100
display "eth_share_2018 = " %20.6f f6
* f7 = gas_2019; expected 3397909.0
quietly summarize value if role == "g2019"
scalar f7 = r(sum)
display "gas_2019 = " %20.6f f7
* f8 = eth_2019; expected 0.0
quietly summarize value if role == "e2019"
scalar f8 = r(sum)
display "eth_2019 = " %20.6f f8
* f9 = eth_share_2019; expected 0.0
scalar f9 = f8/f7*100
display "eth_share_2019 = " %20.6f f9
* f10 = gas_2020; expected 2946016.0
quietly summarize value if role == "g2020"
scalar f10 = r(sum)
display "gas_2020 = " %20.6f f10
* f11 = eth_2020; expected 0.0
quietly summarize value if role == "e2020"
scalar f11 = r(sum)
display "eth_2020 = " %20.6f f11
* f12 = eth_share_2020; expected 0.0
scalar f12 = f11/f10*100
display "eth_share_2020 = " %20.6f f12
* f13 = gas_2021; expected 3217730.0
quietly summarize value if role == "g2021"
scalar f13 = r(sum)
display "gas_2021 = " %20.6f f13
* f14 = eth_2021; expected 0.0
quietly summarize value if role == "e2021"
scalar f14 = r(sum)
display "eth_2021 = " %20.6f f14
* f15 = eth_share_2021; expected 0.0
scalar f15 = f14/f13*100
display "eth_share_2021 = " %20.6f f15
* f16 = gas_2022; expected 3215611.0
quietly summarize value if role == "g2022"
scalar f16 = r(sum)
display "gas_2022 = " %20.6f f16
* f17 = eth_2022; expected 0.0
quietly summarize value if role == "e2022"
scalar f17 = r(sum)
display "eth_2022 = " %20.6f f17
* f18 = eth_share_2022; expected 0.0
scalar f18 = f17/f16*100
display "eth_share_2022 = " %20.6f f18
* f19 = gas_2023; expected 3264917.0
quietly summarize value if role == "g2023"
scalar f19 = r(sum)
display "gas_2023 = " %20.6f f19
* f20 = eth_2023; expected 0.0
quietly summarize value if role == "e2023"
scalar f20 = r(sum)
display "eth_2023 = " %20.6f f20
* f21 = eth_share_2023; expected 0.0
scalar f21 = f20/f19*100
display "eth_share_2023 = " %20.6f f21
* f22 = gas_2024; expected 3281750.0
quietly summarize value if role == "g2024"
scalar f22 = r(sum)
display "gas_2024 = " %20.6f f22
* f23 = eth_2024; expected 0.0
quietly summarize value if role == "e2024"
scalar f23 = r(sum)
display "eth_2024 = " %20.6f f23
* f24 = eth_share_2024; expected 0.0
scalar f24 = f23/f22*100
display "eth_share_2024 = " %20.6f f24
* f25 = gas_2025; expected 3261180.0
quietly summarize value if role == "g2025"
scalar f25 = r(sum)
display "gas_2025 = " %20.6f f25
* f26 = eth_2025; expected 0.0
quietly summarize value if role == "e2025"
scalar f26 = r(sum)
display "eth_2025 = " %20.6f f26
* f27 = eth_share_2025; expected 0.0
scalar f27 = f26/f25*100
display "eth_share_2025 = " %20.6f f27
* f28 = gas_2026; expected 1858505.0
quietly summarize value if role == "g2026"
scalar f28 = r(sum)
display "gas_2026 = " %20.6f f28
* f29 = eth_2026; expected 0.0
quietly summarize value if role == "e2026"
scalar f29 = r(sum)
display "eth_2026 = " %20.6f f29
* f30 = eth_share_2026; expected 0.0
scalar f30 = f29/f28*100
display "eth_share_2026 = " %20.6f f30
