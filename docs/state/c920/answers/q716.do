* Reprint the figures of question q716 of chain 920 from q716.csv (Stata; not run here).
* How much colder was the first part of December 2026 than the same days of 2025 where the grids measure their weather?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q716.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean_2026_KBOS; expected 43.6224025974026
quietly summarize value if role == "o_KBOS"
scalar f1 = r(mean)
display "mean_2026_KBOS = " %20.6f f1
* f2 = obs_2026_KBOS; expected 308.0
quietly summarize value if role == "o_KBOS"
scalar f2 = r(N)
display "obs_2026_KBOS = " %20.6f f2
* f3 = mean_2026_KDFW; expected 57.498039215686276
quietly summarize value if role == "o_KDFW"
scalar f3 = r(mean)
display "mean_2026_KDFW = " %20.6f f3
* f4 = obs_2026_KDFW; expected 306.0
quietly summarize value if role == "o_KDFW"
scalar f4 = r(N)
display "obs_2026_KDFW = " %20.6f f4
* f5 = mean_2026_KIND; expected 44.42857142857143
quietly summarize value if role == "o_KIND"
scalar f5 = r(mean)
display "mean_2026_KIND = " %20.6f f5
* f6 = obs_2026_KIND; expected 308.0
quietly summarize value if role == "o_KIND"
scalar f6 = r(N)
display "obs_2026_KIND = " %20.6f f6
* f7 = mean_2026_KLAX; expected 61.19292604501608
quietly summarize value if role == "o_KLAX"
scalar f7 = r(mean)
display "mean_2026_KLAX = " %20.6f f7
* f8 = obs_2026_KLAX; expected 311.0
quietly summarize value if role == "o_KLAX"
scalar f8 = r(N)
display "obs_2026_KLAX = " %20.6f f8
* f9 = mean_2026_KLGA; expected 48.98838709677419
quietly summarize value if role == "o_KLGA"
scalar f9 = r(mean)
display "mean_2026_KLGA = " %20.6f f9
* f10 = obs_2026_KLGA; expected 310.0
quietly summarize value if role == "o_KLGA"
scalar f10 = r(N)
display "obs_2026_KLGA = " %20.6f f10
* f11 = mean_2026_KOKC; expected 48.893159609120524
quietly summarize value if role == "o_KOKC"
scalar f11 = r(mean)
display "mean_2026_KOKC = " %20.6f f11
* f12 = obs_2026_KOKC; expected 307.0
quietly summarize value if role == "o_KOKC"
scalar f12 = r(N)
display "obs_2026_KOKC = " %20.6f f12
* f13 = mean_2026_KPHL; expected 47.37556270096463
quietly summarize value if role == "o_KPHL"
scalar f13 = r(mean)
display "mean_2026_KPHL = " %20.6f f13
* f14 = obs_2026_KPHL; expected 311.0
quietly summarize value if role == "o_KPHL"
scalar f14 = r(N)
display "obs_2026_KPHL = " %20.6f f14
* f15 = mean_2025_KLGA; expected 34.57480769230769
quietly summarize value if role == "p_KLGA"
scalar f15 = r(mean)
display "mean_2025_KLGA = " %20.6f f15
* f16 = days_2025_KLGA; expected 13.0
quietly summarize value if role == "p_KLGA"
scalar f16 = r(N)
display "days_2025_KLGA = " %20.6f f16
* f17 = mean_2025_KBOS; expected 31.83153846153846
quietly summarize value if role == "p_KBOS"
scalar f17 = r(mean)
display "mean_2025_KBOS = " %20.6f f17
* f18 = days_2025_KBOS; expected 13.0
quietly summarize value if role == "p_KBOS"
scalar f18 = r(N)
display "days_2025_KBOS = " %20.6f f18
