* Reprint the figures of question q384 of chain 920 from q384.csv (Stata; not run here).
* Does Britain use less electricity on Christmas Day than on an ordinary December day, and by how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q384.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec_1_20_2022_mean; expected 804433.55
quietly summarize value if role == "base2022"
scalar f1 = r(mean)
display "dec_1_20_2022_mean = " %20.6f f1
* f2 = xmas_2022; expected 551904.0
quietly summarize value if role == "x2022"
assert r(N) == 1
scalar f2 = r(mean)
display "xmas_2022 = " %20.6f f2
* f3 = xmas_vs_dec_2022; expected -31.39222002861517
scalar f3 = (f2/f1-1)*100
display "xmas_vs_dec_2022 = " %20.6f f3
* f4 = n_base_days_2022; expected 20.0
quietly summarize value if role == "base2022"
scalar f4 = r(N)
display "n_base_days_2022 = " %20.6f f4
* f5 = dec_1_20_2023_mean; expected 763764.25
quietly summarize value if role == "base2023"
scalar f5 = r(mean)
display "dec_1_20_2023_mean = " %20.6f f5
* f6 = xmas_2023; expected 544188.0
quietly summarize value if role == "x2023"
assert r(N) == 1
scalar f6 = r(mean)
display "xmas_2023 = " %20.6f f6
* f7 = xmas_vs_dec_2023; expected -28.749218099695028
scalar f7 = (f6/f5-1)*100
display "xmas_vs_dec_2023 = " %20.6f f7
* f8 = n_base_days_2023; expected 20.0
quietly summarize value if role == "base2023"
scalar f8 = r(N)
display "n_base_days_2023 = " %20.6f f8
* f9 = dec_1_20_2024_mean; expected 749774.2
quietly summarize value if role == "base2024"
scalar f9 = r(mean)
display "dec_1_20_2024_mean = " %20.6f f9
* f10 = xmas_2024; expected 587291.0
quietly summarize value if role == "x2024"
assert r(N) == 1
scalar f10 = r(mean)
display "xmas_2024 = " %20.6f f10
* f11 = xmas_vs_dec_2024; expected -21.6709510676681
scalar f11 = (f10/f9-1)*100
display "xmas_vs_dec_2024 = " %20.6f f11
* f12 = n_base_days_2024; expected 20.0
quietly summarize value if role == "base2024"
scalar f12 = r(N)
display "n_base_days_2024 = " %20.6f f12
* f13 = dec_1_20_2025_mean; expected 738044.55
quietly summarize value if role == "base2025"
scalar f13 = r(mean)
display "dec_1_20_2025_mean = " %20.6f f13
* f14 = xmas_2025; expected 607019.0
quietly summarize value if role == "x2025"
assert r(N) == 1
scalar f14 = r(mean)
display "xmas_2025 = " %20.6f f14
* f15 = xmas_vs_dec_2025; expected -17.75306788729759
scalar f15 = (f14/f13-1)*100
display "xmas_vs_dec_2025 = " %20.6f f15
* f16 = n_base_days_2025; expected 20.0
quietly summarize value if role == "base2025"
scalar f16 = r(N)
display "n_base_days_2025 = " %20.6f f16
