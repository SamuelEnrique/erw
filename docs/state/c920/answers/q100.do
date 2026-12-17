* Reprint the figures of question q100 of chain 920 from q100.csv (Stata; not run here).
* What was the cleanest day of 2026 on the whole US grid, in CO2 for each unit of power, and the dirtiest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q100.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = min26; expected 246.9406
quietly summarize value if role == "c26"
scalar f1 = r(min)
display "min26 = " %20.6f f1
* f2 = min26_day; expected 2026-03-22
quietly summarize value if role == "c26"
levelsof label if role == "c26" & value == r(min), local(f2) clean
display "min26_day = `f2'"
* f3 = max26; expected 424.6793
quietly summarize value if role == "c26"
scalar f3 = r(max)
display "max26 = " %20.6f f3
* f4 = max26_day; expected 2026-01-25
quietly summarize value if role == "c26"
levelsof label if role == "c26" & value == r(max), local(f4) clean
display "max26_day = `f4'"
* f5 = mean26; expected 329.3742864864865
quietly summarize value if role == "c26"
scalar f5 = r(mean)
display "mean26 = " %20.6f f5
* f6 = min25; expected 265.5781
quietly summarize value if role == "c25full"
scalar f6 = r(min)
display "min25 = " %20.6f f6
* f7 = min25_day; expected 2025-04-13
quietly summarize value if role == "c25full"
levelsof label if role == "c25full" & value == r(min), local(f7) clean
display "min25_day = `f7'"
* f8 = max25; expected 424.1132
quietly summarize value if role == "c25full"
scalar f8 = r(max)
display "max25 = " %20.6f f8
* f9 = max25_day; expected 2025-01-07
quietly summarize value if role == "c25full"
levelsof label if role == "c25full" & value == r(max), local(f9) clean
display "max25_day = `f9'"
* f10 = mean25_same; expected 343.67475405405406
quietly summarize value if role == "c25"
scalar f10 = r(mean)
display "mean25_same = " %20.6f f10
* f11 = max_over_min26; expected 1.7197629713380467
scalar f11 = f3/f1
display "max_over_min26 = " %20.6f f11
* f12 = mean_pct; expected -4.161046861567952
scalar f12 = (f5/f10-1)*100
display "mean_pct = " %20.6f f12
