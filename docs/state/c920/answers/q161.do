* Reprint the figures of question q161 of chain 920 from q161.csv (Stata; not run here).
* In which week of 2026 was a gallon of regular gasoline cheapest, in which dearest, and how far apart were they?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q161.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lo25; expected 2.811
quietly summarize value if role == "w25"
scalar f1 = r(min)
display "lo25 = " %20.6f f1
* f2 = lo25_wk; expected 2025-12-29
quietly summarize value if role == "w25"
levelsof label if role == "w25" & value == r(min), local(f2) clean
display "lo25_wk = `f2'"
* f3 = hi25; expected 3.243
quietly summarize value if role == "w25"
scalar f3 = r(max)
display "hi25 = " %20.6f f3
* f4 = hi25_wk; expected 2025-04-07
quietly summarize value if role == "w25"
levelsof label if role == "w25" & value == r(max), local(f4) clean
display "hi25_wk = `f4'"
* f5 = gap25; expected 0.43199999999999994
scalar f5 = f3-f1
display "gap25 = " %20.6f f5
* f6 = gap25_pct; expected 15.36819637139808
scalar f6 = (f3/f1-1)*100
display "gap25_pct = " %20.6f f6
* f7 = n25; expected 52.0
quietly summarize value if role == "w25"
scalar f7 = r(N)
display "n25 = " %20.6f f7
* f8 = lo26; expected 2.779
quietly summarize value if role == "w26"
scalar f8 = r(min)
display "lo26 = " %20.6f f8
* f9 = lo26_wk; expected 2026-01-12
quietly summarize value if role == "w26"
levelsof label if role == "w26" & value == r(min), local(f9) clean
display "lo26_wk = `f9'"
* f10 = hi26; expected 4.5
quietly summarize value if role == "w26"
scalar f10 = r(max)
display "hi26 = " %20.6f f10
* f11 = hi26_wk; expected 2026-05-11
quietly summarize value if role == "w26"
levelsof label if role == "w26" & value == r(max), local(f11) clean
display "hi26_wk = `f11'"
* f12 = gap26; expected 1.721
scalar f12 = f10-f8
display "gap26 = " %20.6f f12
* f13 = gap26_pct; expected 61.92875134940628
scalar f13 = (f10/f8-1)*100
display "gap26_pct = " %20.6f f13
* f14 = n26; expected 49.0
quietly summarize value if role == "w26"
scalar f14 = r(N)
display "n26 = " %20.6f f14
