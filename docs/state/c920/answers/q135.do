* Reprint the figures of question q135 of chain 920 from q135.csv (Stata; not run here).
* For how many hours of 2026 did wind and sun make more than a third of the lower 48's power, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q135.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours26; expected 137.0
quietly summarize value if role == "hit26"
scalar f1 = r(N)
display "hours26 = " %20.6f f1
* f2 = hours25; expected 28.0
quietly summarize value if role == "hit25"
scalar f2 = r(N)
display "hours25 = " %20.6f f2
* f3 = held26; expected 5691.0
quietly summarize value if role == "all26"
scalar f3 = r(N)
display "held26 = " %20.6f f3
* f4 = held25; expected 5691.0
quietly summarize value if role == "all25"
scalar f4 = r(N)
display "held25 = " %20.6f f4
* f5 = hours_ratio; expected 4.892857142857143
scalar f5 = f1/f2
display "hours_ratio = " %20.6f f5
* f6 = max_share26; expected 0.4209040678050854
quietly summarize value if role == "sh26"
scalar f6 = r(max)
display "max_share26 = " %20.6f f6
* f7 = max_share26_hour; expected 2026-10-18T16
quietly summarize value if role == "sh26"
levelsof label if role == "sh26" & value == r(max), local(f7) clean
display "max_share26_hour = `f7'"
* f8 = max_share25; expected 0.37781974631661763
quietly summarize value if role == "sh25"
scalar f8 = r(max)
display "max_share25 = " %20.6f f8
* f9 = mean_share26; expected 0.1794148866533528
quietly summarize value if role == "sh26"
scalar f9 = r(mean)
display "mean_share26 = " %20.6f f9
* f10 = mean_share25; expected 0.16304662084290333
quietly summarize value if role == "sh25"
scalar f10 = r(mean)
display "mean_share25 = " %20.6f f10
