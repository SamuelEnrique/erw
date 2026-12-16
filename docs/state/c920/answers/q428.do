* Reprint the figures of question q428 of chain 920 from q428.csv (Stata; not run here).
* In how many hours of this year did Denmark's wind make more electricity than all of Denmark used?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q428.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wsum_2025; expected 19088515.917944
quietly summarize value if role == "w2025"
scalar f1 = r(sum)
display "wsum_2025 = " %20.6f f1
* f2 = csum_2025; expected 40513062.54402
quietly summarize value if role == "c2025"
scalar f2 = r(sum)
display "csum_2025 = " %20.6f f2
* f3 = wind_share_2025; expected 47.11694134997354
scalar f3 = f1/f2*100
display "wind_share_2025 = " %20.6f f3
* f4 = hours_2025; expected 588.0
quietly summarize value if role == "ok2025"
scalar f4 = r(N)
display "hours_2025 = " %20.6f f4
* f5 = wsum_2026; expected 16391256.074127
quietly summarize value if role == "w2026"
scalar f5 = r(sum)
display "wsum_2026 = " %20.6f f5
* f6 = csum_2026; expected 33535250.172303002
quietly summarize value if role == "c2026"
scalar f6 = r(sum)
display "csum_2026 = " %20.6f f6
* f7 = wind_share_2026; expected 48.87769135434884
scalar f7 = f5/f6*100
display "wind_share_2026 = " %20.6f f7
* f8 = hours_2026; expected 575.0
quietly summarize value if role == "ok2026"
scalar f8 = r(N)
display "hours_2026 = " %20.6f f8
* f9 = hours_2025_same; expected 429.0
quietly summarize value if role == "oks2025"
scalar f9 = r(N)
display "hours_2025_same = " %20.6f f9
