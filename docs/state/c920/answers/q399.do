* Reprint the figures of question q399 of chain 920 from q399.csv (Stata; not run here).
* How much of Ontario's electricity came from nuclear plants this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q399.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_2020; expected 146685819.0
quietly summarize value if role == "all2020"
scalar f1 = r(sum)
display "total_2020 = " %20.6f f1
* f2 = nuclear_2020; expected 87445535.0
quietly summarize value if role == "nuc2020"
scalar f2 = r(sum)
display "nuclear_2020 = " %20.6f f2
* f3 = nuclear_share_2020; expected 59.6141710194903
scalar f3 = f2/f1*100
display "nuclear_share_2020 = " %20.6f f3
* f4 = gas_2020; expected 10047508.0
quietly summarize value if role == "gas2020"
scalar f4 = r(sum)
display "gas_2020 = " %20.6f f4
* f5 = gas_share_2020; expected 6.8496791772352585
scalar f5 = f4/f1*100
display "gas_share_2020 = " %20.6f f5
* f6 = total_2021; expected 141874868.0
quietly summarize value if role == "all2021"
scalar f6 = r(sum)
display "total_2021 = " %20.6f f6
* f7 = nuclear_2021; expected 82445031.0
quietly summarize value if role == "nuc2021"
scalar f7 = r(sum)
display "nuclear_2021 = " %20.6f f7
* f8 = nuclear_share_2021; expected 58.11108913243183
scalar f8 = f7/f6*100
display "nuclear_share_2021 = " %20.6f f8
* f9 = gas_2021; expected 12578989.0
quietly summarize value if role == "gas2021"
scalar f9 = r(sum)
display "gas_2021 = " %20.6f f9
* f10 = gas_share_2021; expected 8.866256002437304
scalar f10 = f9/f6*100
display "gas_share_2021 = " %20.6f f10
* f11 = total_2022; expected 146351795.0
quietly summarize value if role == "all2022"
scalar f11 = r(sum)
display "total_2022 = " %20.6f f11
* f12 = nuclear_2022; expected 78256351.0
quietly summarize value if role == "nuc2022"
scalar f12 = r(sum)
display "nuclear_2022 = " %20.6f f12
* f13 = nuclear_share_2022; expected 53.471398147183635
scalar f13 = f12/f11*100
display "nuclear_share_2022 = " %20.6f f13
* f14 = gas_2022; expected 15758906.0
quietly summarize value if role == "gas2022"
scalar f14 = r(sum)
display "gas_2022 = " %20.6f f14
* f15 = gas_share_2022; expected 10.767825567154814
scalar f15 = f14/f11*100
display "gas_share_2022 = " %20.6f f15
* f16 = total_2023; expected 148639143.0
quietly summarize value if role == "all2023"
scalar f16 = r(sum)
display "total_2023 = " %20.6f f16
* f17 = nuclear_2023; expected 78767713.0
quietly summarize value if role == "nuc2023"
scalar f17 = r(sum)
display "nuclear_2023 = " %20.6f f17
* f18 = nuclear_share_2023; expected 52.99257746662332
scalar f18 = f17/f16*100
display "nuclear_share_2023 = " %20.6f f18
* f19 = gas_2023; expected 19809859.0
quietly summarize value if role == "gas2023"
scalar f19 = r(sum)
display "gas_2023 = " %20.6f f19
* f20 = gas_share_2023; expected 13.32748467205573
scalar f20 = f19/f16*100
display "gas_share_2023 = " %20.6f f20
* f21 = total_2024; expected 156596631.0
quietly summarize value if role == "all2024"
scalar f21 = r(sum)
display "total_2024 = " %20.6f f21
* f22 = nuclear_2024; expected 79439896.0
quietly summarize value if role == "nuc2024"
scalar f22 = r(sum)
display "nuclear_2024 = " %20.6f f22
* f23 = nuclear_share_2024; expected 50.7289942910713
scalar f23 = f22/f21*100
display "nuclear_share_2024 = " %20.6f f23
* f24 = gas_2024; expected 25465152.0
quietly summarize value if role == "gas2024"
scalar f24 = r(sum)
display "gas_2024 = " %20.6f f24
* f25 = gas_share_2024; expected 16.26162187358935
scalar f25 = f24/f21*100
display "gas_share_2024 = " %20.6f f25
* f26 = total_2025; expected 162411979.0
quietly summarize value if role == "all2025"
scalar f26 = r(sum)
display "total_2025 = " %20.6f f26
* f27 = nuclear_2025; expected 77919664.0
quietly summarize value if role == "nuc2025"
scalar f27 = r(sum)
display "nuclear_2025 = " %20.6f f27
* f28 = nuclear_share_2025; expected 47.97654980855815
scalar f28 = f27/f26*100
display "nuclear_share_2025 = " %20.6f f28
* f29 = gas_2025; expected 32175001.0
quietly summarize value if role == "gas2025"
scalar f29 = r(sum)
display "gas_2025 = " %20.6f f29
* f30 = gas_share_2025; expected 19.81073144857129
scalar f30 = f29/f26*100
display "gas_share_2025 = " %20.6f f30
