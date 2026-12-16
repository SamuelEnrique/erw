* Reprint the figures of question q432 of chain 920 from q432.csv (Stata; not run here).
* Where does America's liquefied natural gas go: how much to Europe, and how much to Asia?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q432.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mmcf_eu_2025; expected 3767490.0
quietly summarize value if role == "eu2025"
scalar f1 = r(sum)
display "mmcf_eu_2025 = " %20.6f f1
* f2 = mmcf_asia_2025; expected 964581.0
quietly summarize value if role == "asia2025"
scalar f2 = r(sum)
display "mmcf_asia_2025 = " %20.6f f2
* f3 = mmcf_other_2025; expected 776740.0
quietly summarize value if role == "other2025"
scalar f3 = r(sum)
display "mmcf_other_2025 = " %20.6f f3
* f4 = mmcf_all_2025; expected 5508811.0
quietly summarize value if role == "all2025"
scalar f4 = r(sum)
display "mmcf_all_2025 = " %20.6f f4
* f5 = share_eu_2025; expected 68.39025699012001
scalar f5 = f1/f4*100
display "share_eu_2025 = " %20.6f f5
* f6 = share_asia_2025; expected 17.509785686965845
scalar f6 = f2/f4*100
display "share_asia_2025 = " %20.6f f6
* f7 = mmcf_total_series_2025; expected 5508820.0
quietly summarize value if role == "tot2025"
scalar f7 = r(sum)
display "mmcf_total_series_2025 = " %20.6f f7
* f8 = mmcf_eu_2025_jul; expected 2084940.0
quietly summarize value if role == "eu2025_jul"
scalar f8 = r(sum)
display "mmcf_eu_2025_jul = " %20.6f f8
* f9 = mmcf_asia_2025_jul; expected 543662.0
quietly summarize value if role == "asia2025_jul"
scalar f9 = r(sum)
display "mmcf_asia_2025_jul = " %20.6f f9
* f10 = mmcf_other_2025_jul; expected 379546.0
quietly summarize value if role == "other2025_jul"
scalar f10 = r(sum)
display "mmcf_other_2025_jul = " %20.6f f10
* f11 = mmcf_all_2025_jul; expected 3008148.0
quietly summarize value if role == "all2025_jul"
scalar f11 = r(sum)
display "mmcf_all_2025_jul = " %20.6f f11
* f12 = share_eu_2025_jul; expected 69.3097547062179
scalar f12 = f8/f11*100
display "share_eu_2025_jul = " %20.6f f12
* f13 = share_asia_2025_jul; expected 18.072980451759687
scalar f13 = f9/f11*100
display "share_asia_2025_jul = " %20.6f f13
* f14 = mmcf_total_series_2025_jul; expected 3008156.0
quietly summarize value if role == "tot2025_jul"
scalar f14 = r(sum)
display "mmcf_total_series_2025_jul = " %20.6f f14
* f15 = mmcf_eu_2026_jul; expected 2062934.0
quietly summarize value if role == "eu2026_jul"
scalar f15 = r(sum)
display "mmcf_eu_2026_jul = " %20.6f f15
* f16 = mmcf_asia_2026_jul; expected 1027666.0
quietly summarize value if role == "asia2026_jul"
scalar f16 = r(sum)
display "mmcf_asia_2026_jul = " %20.6f f16
* f17 = mmcf_other_2026_jul; expected 592320.0
quietly summarize value if role == "other2026_jul"
scalar f17 = r(sum)
display "mmcf_other_2026_jul = " %20.6f f17
* f18 = mmcf_all_2026_jul; expected 3682920.0
quietly summarize value if role == "all2026_jul"
scalar f18 = r(sum)
display "mmcf_all_2026_jul = " %20.6f f18
* f19 = share_eu_2026_jul; expected 56.01354360127291
scalar f19 = f15/f18*100
display "share_eu_2026_jul = " %20.6f f19
* f20 = share_asia_2026_jul; expected 27.903565648995905
scalar f20 = f16/f18*100
display "share_asia_2026_jul = " %20.6f f20
* f21 = mmcf_total_series_2026_jul; expected 3686398.0
quietly summarize value if role == "tot2026_jul"
scalar f21 = r(sum)
display "mmcf_total_series_2026_jul = " %20.6f f21
* f22 = mmcf_top_country_2025; expected 645839.0
quietly summarize value if role == "topc"
scalar f22 = r(sum)
display "mmcf_top_country_2025 = " %20.6f f22
