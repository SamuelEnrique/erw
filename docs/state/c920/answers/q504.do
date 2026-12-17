* Reprint the figures of question q504 of chain 920 from q504.csv (Stata; not run here).
* How much of Finland's electricity comes from nuclear power now, against before its newest reactor opened?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q504.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nuclear_mwh_2015; expected 22324000.0
quietly summarize value if role == "nuc_2015"
scalar f1 = r(sum)
display "nuclear_mwh_2015 = " %20.6f f1
* f2 = gen_mwh_2015; expected 66156000.0
quietly summarize value if role == "gen_2015"
scalar f2 = r(sum)
display "gen_mwh_2015 = " %20.6f f2
* f3 = nuclear_share_pct_2015; expected 33.74448273777133
scalar f3 = f1/f2*100
display "nuclear_share_pct_2015 = " %20.6f f3
* f4 = net_imports_mwh_2015; expected 16337000.0
quietly summarize value if role == "imp_2015"
scalar f4 = r(sum)
display "net_imports_mwh_2015 = " %20.6f f4
* f5 = months_2015; expected 12.0
quietly summarize value if role == "nuc_2015"
scalar f5 = r(N)
display "months_2015 = " %20.6f f5
* f6 = nuclear_mwh_2016; expected 22279000.0
quietly summarize value if role == "nuc_2016"
scalar f6 = r(sum)
display "nuclear_mwh_2016 = " %20.6f f6
* f7 = gen_mwh_2016; expected 66204000.0
quietly summarize value if role == "gen_2016"
scalar f7 = r(sum)
display "gen_mwh_2016 = " %20.6f f7
* f8 = nuclear_share_pct_2016; expected 33.652045193643886
scalar f8 = f6/f7*100
display "nuclear_share_pct_2016 = " %20.6f f8
* f9 = net_imports_mwh_2016; expected 18951000.0
quietly summarize value if role == "imp_2016"
scalar f9 = r(sum)
display "net_imports_mwh_2016 = " %20.6f f9
* f10 = months_2016; expected 12.0
quietly summarize value if role == "nuc_2016"
scalar f10 = r(N)
display "months_2016 = " %20.6f f10
* f11 = nuclear_mwh_2017; expected 21573000.0
quietly summarize value if role == "nuc_2017"
scalar f11 = r(sum)
display "nuclear_mwh_2017 = " %20.6f f11
* f12 = gen_mwh_2017; expected 65041000.0
quietly summarize value if role == "gen_2017"
scalar f12 = r(sum)
display "gen_mwh_2017 = " %20.6f f12
* f13 = nuclear_share_pct_2017; expected 33.16830922033794
scalar f13 = f11/f12*100
display "nuclear_share_pct_2017 = " %20.6f f13
* f14 = net_imports_mwh_2017; expected 20426000.0
quietly summarize value if role == "imp_2017"
scalar f14 = r(sum)
display "net_imports_mwh_2017 = " %20.6f f14
* f15 = months_2017; expected 12.0
quietly summarize value if role == "nuc_2017"
scalar f15 = r(N)
display "months_2017 = " %20.6f f15
* f16 = nuclear_mwh_2018; expected 21880000.0
quietly summarize value if role == "nuc_2018"
scalar f16 = r(sum)
display "nuclear_mwh_2018 = " %20.6f f16
* f17 = gen_mwh_2018; expected 67531000.0
quietly summarize value if role == "gen_2018"
scalar f17 = r(sum)
display "gen_mwh_2018 = " %20.6f f17
* f18 = nuclear_share_pct_2018; expected 32.39993484473797
scalar f18 = f16/f17*100
display "nuclear_share_pct_2018 = " %20.6f f18
* f19 = net_imports_mwh_2018; expected 19936000.0
quietly summarize value if role == "imp_2018"
scalar f19 = r(sum)
display "net_imports_mwh_2018 = " %20.6f f19
* f20 = months_2018; expected 12.0
quietly summarize value if role == "nuc_2018"
scalar f20 = r(N)
display "months_2018 = " %20.6f f20
* f21 = nuclear_mwh_2019; expected 22914000.0
quietly summarize value if role == "nuc_2019"
scalar f21 = r(sum)
display "nuclear_mwh_2019 = " %20.6f f21
* f22 = gen_mwh_2019; expected 66050000.0
quietly summarize value if role == "gen_2019"
scalar f22 = r(sum)
display "gen_mwh_2019 = " %20.6f f22
* f23 = nuclear_share_pct_2019; expected 34.691900075700225
scalar f23 = f21/f22*100
display "nuclear_share_pct_2019 = " %20.6f f23
* f24 = net_imports_mwh_2019; expected 20043000.0
quietly summarize value if role == "imp_2019"
scalar f24 = r(sum)
display "net_imports_mwh_2019 = " %20.6f f24
* f25 = months_2019; expected 12.0
quietly summarize value if role == "nuc_2019"
scalar f25 = r(N)
display "months_2019 = " %20.6f f25
* f26 = nuclear_mwh_2020; expected 22356000.0
quietly summarize value if role == "nuc_2020"
scalar f26 = r(sum)
display "nuclear_mwh_2020 = " %20.6f f26
* f27 = gen_mwh_2020; expected 66595000.0
quietly summarize value if role == "gen_2020"
scalar f27 = r(sum)
display "gen_mwh_2020 = " %20.6f f27
* f28 = nuclear_share_pct_2020; expected 33.57008784443277
scalar f28 = f26/f27*100
display "nuclear_share_pct_2020 = " %20.6f f28
* f29 = net_imports_mwh_2020; expected 15105000.0
quietly summarize value if role == "imp_2020"
scalar f29 = r(sum)
display "net_imports_mwh_2020 = " %20.6f f29
* f30 = months_2020; expected 12.0
quietly summarize value if role == "nuc_2020"
scalar f30 = r(N)
display "months_2020 = " %20.6f f30
* f31 = nuclear_mwh_2021; expected 22645000.0
quietly summarize value if role == "nuc_2021"
scalar f31 = r(sum)
display "nuclear_mwh_2021 = " %20.6f f31
* f32 = gen_mwh_2021; expected 69325000.0
quietly summarize value if role == "gen_2021"
scalar f32 = r(sum)
display "gen_mwh_2021 = " %20.6f f32
* f33 = nuclear_share_pct_2021; expected 32.66498377208799
scalar f33 = f31/f32*100
display "nuclear_share_pct_2021 = " %20.6f f33
* f34 = net_imports_mwh_2021; expected 17770000.0
quietly summarize value if role == "imp_2021"
scalar f34 = r(sum)
display "net_imports_mwh_2021 = " %20.6f f34
* f35 = months_2021; expected 12.0
quietly summarize value if role == "nuc_2021"
scalar f35 = r(N)
display "months_2021 = " %20.6f f35
* f36 = nuclear_mwh_2022; expected 24242000.0
quietly summarize value if role == "nuc_2022"
scalar f36 = r(sum)
display "nuclear_mwh_2022 = " %20.6f f36
* f37 = gen_mwh_2022; expected 69143000.0
quietly summarize value if role == "gen_2022"
scalar f37 = r(sum)
display "gen_mwh_2022 = " %20.6f f37
* f38 = nuclear_share_pct_2022; expected 35.06067136224925
scalar f38 = f36/f37*100
display "nuclear_share_pct_2022 = " %20.6f f38
* f39 = net_imports_mwh_2022; expected 12517000.0
quietly summarize value if role == "imp_2022"
scalar f39 = r(sum)
display "net_imports_mwh_2022 = " %20.6f f39
* f40 = months_2022; expected 12.0
quietly summarize value if role == "nuc_2022"
scalar f40 = r(N)
display "months_2022 = " %20.6f f40
* f41 = nuclear_mwh_2023; expected 32759000.0
quietly summarize value if role == "nuc_2023"
scalar f41 = r(sum)
display "nuclear_mwh_2023 = " %20.6f f41
* f42 = gen_mwh_2023; expected 78282000.0
quietly summarize value if role == "gen_2023"
scalar f42 = r(sum)
display "gen_mwh_2023 = " %20.6f f42
* f43 = nuclear_share_pct_2023; expected 41.847423417899385
scalar f43 = f41/f42*100
display "nuclear_share_pct_2023 = " %20.6f f43
* f44 = net_imports_mwh_2023; expected 1723000.0
quietly summarize value if role == "imp_2023"
scalar f44 = r(sum)
display "net_imports_mwh_2023 = " %20.6f f44
* f45 = months_2023; expected 12.0
quietly summarize value if role == "nuc_2023"
scalar f45 = r(N)
display "months_2023 = " %20.6f f45
* f46 = nuclear_mwh_2024; expected 31128000.0
quietly summarize value if role == "nuc_2024"
scalar f46 = r(sum)
display "nuclear_mwh_2024 = " %20.6f f46
* f47 = gen_mwh_2024; expected 79872000.0
quietly summarize value if role == "gen_2024"
scalar f47 = r(sum)
display "gen_mwh_2024 = " %20.6f f47
* f48 = nuclear_share_pct_2024; expected 38.972355769230774
scalar f48 = f46/f47*100
display "nuclear_share_pct_2024 = " %20.6f f48
* f49 = net_imports_mwh_2024; expected 3183000.0
quietly summarize value if role == "imp_2024"
scalar f49 = r(sum)
display "net_imports_mwh_2024 = " %20.6f f49
* f50 = months_2024; expected 12.0
quietly summarize value if role == "nuc_2024"
scalar f50 = r(N)
display "months_2024 = " %20.6f f50
* f51 = nuclear_mwh_2025; expected 31328000.0
quietly summarize value if role == "nuc_2025"
scalar f51 = r(sum)
display "nuclear_mwh_2025 = " %20.6f f51
* f52 = gen_mwh_2025; expected 78912000.0
quietly summarize value if role == "gen_2025"
scalar f52 = r(sum)
display "gen_mwh_2025 = " %20.6f f52
* f53 = nuclear_share_pct_2025; expected 39.699918896999186
scalar f53 = f51/f52*100
display "nuclear_share_pct_2025 = " %20.6f f53
* f54 = net_imports_mwh_2025; expected 5562000.0
quietly summarize value if role == "imp_2025"
scalar f54 = r(sum)
display "net_imports_mwh_2025 = " %20.6f f54
* f55 = months_2025; expected 12.0
quietly summarize value if role == "nuc_2025"
scalar f55 = r(N)
display "months_2025 = " %20.6f f55
