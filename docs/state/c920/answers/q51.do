* Reprint the figures of question q51 of chain 920 from q51.csv (Stata; not run here).
* What did a barrel of crude oil cost on average this year, against last year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q51.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wti_cushing_2019_usd; expected 56.722259414225945
quietly summarize value if role == "wti_cushing_2019"
scalar f1 = r(mean)
display "wti_cushing_2019_usd = " %20.6f f1
* f2 = wti_cushing_2020_usd; expected 38.58851694915254
quietly summarize value if role == "wti_cushing_2020"
scalar f2 = r(mean)
display "wti_cushing_2020_usd = " %20.6f f2
* f3 = wti_cushing_2021_usd; expected 67.8156170212766
quietly summarize value if role == "wti_cushing_2021"
scalar f3 = r(mean)
display "wti_cushing_2021_usd = " %20.6f f3
* f4 = wti_cushing_2022_usd; expected 96.1008510638298
quietly summarize value if role == "wti_cushing_2022"
scalar f4 = r(mean)
display "wti_cushing_2022_usd = " %20.6f f4
* f5 = wti_cushing_2023_usd; expected 77.9002575107296
quietly summarize value if role == "wti_cushing_2023"
scalar f5 = r(mean)
display "wti_cushing_2023_usd = " %20.6f f5
* f6 = wti_cushing_2024_usd; expected 76.99517094017094
quietly summarize value if role == "wti_cushing_2024"
scalar f6 = r(mean)
display "wti_cushing_2024_usd = " %20.6f f6
* f7 = wti_cushing_2025_usd; expected 65.93672413793104
quietly summarize value if role == "wti_cushing_2025"
scalar f7 = r(mean)
display "wti_cushing_2025_usd = " %20.6f f7
* f8 = wti_cushing_2026_usd; expected 87.13000000000001
quietly summarize value if role == "wti_cushing_2026"
scalar f8 = r(mean)
display "wti_cushing_2026_usd = " %20.6f f8
* f9 = wti_cushing_26_vs_25_pct; expected 32.14183922412555
scalar f9 = (f8/f7-1)*100
display "wti_cushing_26_vs_25_pct = " %20.6f f9
* f10 = wti_cushing_2026_max; expected 114.58
quietly summarize value if role == "wti_cushing_2026"
scalar f10 = r(max)
display "wti_cushing_2026_max = " %20.6f f10
* f11 = wti_cushing_2026_max_day; expected 2026-04-07
quietly summarize value if role == "wti_cushing_2026"
levelsof label if role == "wti_cushing_2026" & value == r(max), local(f11) clean
display "wti_cushing_2026_max_day = `f11'"
* f12 = brent_2019_usd; expected 64.07128099173553
quietly summarize value if role == "brent_2019"
scalar f12 = r(mean)
display "brent_2019_usd = " %20.6f f12
* f13 = brent_2020_usd; expected 41.37661087866109
quietly summarize value if role == "brent_2020"
scalar f13 = r(mean)
display "brent_2020_usd = " %20.6f f13
* f14 = brent_2021_usd; expected 70.60705882352941
quietly summarize value if role == "brent_2021"
scalar f14 = r(mean)
display "brent_2021_usd = " %20.6f f14
* f15 = brent_2022_usd; expected 102.16742616033756
quietly summarize value if role == "brent_2022"
scalar f15 = r(mean)
display "brent_2022_usd = " %20.6f f15
* f16 = brent_2023_usd; expected 82.72814345991561
quietly summarize value if role == "brent_2023"
scalar f16 = r(mean)
display "brent_2023_usd = " %20.6f f16
* f17 = brent_2024_usd; expected 80.90067510548523
quietly summarize value if role == "brent_2024"
scalar f17 = r(mean)
display "brent_2024_usd = " %20.6f f17
* f18 = brent_2025_usd; expected 69.59189075630252
quietly summarize value if role == "brent_2025"
scalar f18 = r(mean)
display "brent_2025_usd = " %20.6f f18
* f19 = brent_2026_usd; expected 96.35865546218487
quietly summarize value if role == "brent_2026"
scalar f19 = r(mean)
display "brent_2026_usd = " %20.6f f19
* f20 = brent_26_vs_25_pct; expected 38.46247661184323
scalar f20 = (f19/f18-1)*100
display "brent_26_vs_25_pct = " %20.6f f20
* f21 = brent_2026_max; expected 138.21
quietly summarize value if role == "brent_2026"
scalar f21 = r(max)
display "brent_2026_max = " %20.6f f21
* f22 = brent_2026_max_day; expected 2026-04-07
quietly summarize value if role == "brent_2026"
levelsof label if role == "brent_2026" & value == r(max), local(f22) clean
display "brent_2026_max_day = `f22'"
