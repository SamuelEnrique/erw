* Reprint the figures of question q310 of chain 920 from q310.csv (Stata; not run here).
* Is the country building new gas power plants again: how much gas capacity is planned for 2027 to 2030, against what switched on from 2021 to 2026?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q310.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = on_2021; expected 7370.2
quietly summarize value if role == "on2021"
scalar f1 = r(sum)
display "on_2021 = " %20.6f f1
* f2 = on_2022; expected 7056.3
quietly summarize value if role == "on2022"
scalar f2 = r(sum)
display "on_2022 = " %20.6f f2
* f3 = on_2023; expected 9881.8
quietly summarize value if role == "on2023"
scalar f3 = r(sum)
display "on_2023 = " %20.6f f3
* f4 = on_2024; expected 2438.0
quietly summarize value if role == "on2024"
scalar f4 = r(sum)
display "on_2024 = " %20.6f f4
* f5 = on_2025; expected 5258.3
quietly summarize value if role == "on2025"
scalar f5 = r(sum)
display "on_2025 = " %20.6f f5
* f6 = on_2026; expected 5035.5
quietly summarize value if role == "on2026"
scalar f6 = r(sum)
display "on_2026 = " %20.6f f6
* f7 = pl_2027; expected 10743.0
quietly summarize value if role == "pl2027"
scalar f7 = r(sum)
display "pl_2027 = " %20.6f f7
* f8 = pl_units_2027; expected 116.0
quietly summarize value if role == "pl2027"
scalar f8 = r(N)
display "pl_units_2027 = " %20.6f f8
* f9 = uc_2027; expected 4973.7
quietly summarize value if role == "uc2027"
scalar f9 = r(sum)
display "uc_2027 = " %20.6f f9
* f10 = pl_2028; expected 19699.2
quietly summarize value if role == "pl2028"
scalar f10 = r(sum)
display "pl_2028 = " %20.6f f10
* f11 = pl_units_2028; expected 122.0
quietly summarize value if role == "pl2028"
scalar f11 = r(N)
display "pl_units_2028 = " %20.6f f11
* f12 = uc_2028; expected 3289.3
quietly summarize value if role == "uc2028"
scalar f12 = r(sum)
display "uc_2028 = " %20.6f f12
* f13 = pl_2029; expected 15747.6
quietly summarize value if role == "pl2029"
scalar f13 = r(sum)
display "pl_2029 = " %20.6f f13
* f14 = pl_units_2029; expected 68.0
quietly summarize value if role == "pl2029"
scalar f14 = r(N)
display "pl_units_2029 = " %20.6f f14
* f15 = uc_2029; expected 1445.0
quietly summarize value if role == "uc2029"
scalar f15 = r(sum)
display "uc_2029 = " %20.6f f15
* f16 = pl_2030; expected 18134.0
quietly summarize value if role == "pl2030"
scalar f16 = r(sum)
display "pl_2030 = " %20.6f f16
* f17 = pl_units_2030; expected 153.0
quietly summarize value if role == "pl2030"
scalar f17 = r(N)
display "pl_units_2030 = " %20.6f f17
