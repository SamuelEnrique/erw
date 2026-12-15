* Reprint the figures of question q55 of chain 920 from q55.csv (Stata; not run here).
* Is the US pumping more oil than ever?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q55.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = c2015_kbd; expected 9478.0
quietly summarize value if role == "c2015"
scalar f1 = r(mean)
display "c2015_kbd = " %20.6f f1
* f2 = c2016_kbd; expected 8927.857142857143
quietly summarize value if role == "c2016"
scalar f2 = r(mean)
display "c2016_kbd = " %20.6f f2
* f3 = c2017_kbd; expected 9127.142857142857
quietly summarize value if role == "c2017"
scalar f3 = r(mean)
display "c2017_kbd = " %20.6f f3
* f4 = c2018_kbd; expected 10476.142857142857
quietly summarize value if role == "c2018"
scalar f4 = r(mean)
display "c2018_kbd = " %20.6f f4
* f5 = c2019_kbd; expected 12001.714285714286
quietly summarize value if role == "c2019"
scalar f5 = r(mean)
display "c2019_kbd = " %20.6f f5
* f6 = c2020_kbd; expected 11676.42857142857
quietly summarize value if role == "c2020"
scalar f6 = r(mean)
display "c2020_kbd = " %20.6f f6
* f7 = c2021_kbd; expected 11164.42857142857
quietly summarize value if role == "c2021"
scalar f7 = r(mean)
display "c2021_kbd = " %20.6f f7
* f8 = c2022_kbd; expected 11784.857142857143
quietly summarize value if role == "c2022"
scalar f8 = r(mean)
display "c2022_kbd = " %20.6f f8
* f9 = c2023_kbd; expected 12784.0
quietly summarize value if role == "c2023"
scalar f9 = r(mean)
display "c2023_kbd = " %20.6f f9
* f10 = c2024_kbd; expected 13136.42857142857
quietly summarize value if role == "c2024"
scalar f10 = r(mean)
display "c2024_kbd = " %20.6f f10
* f11 = c2025_kbd; expected 13490.857142857143
quietly summarize value if role == "c2025"
scalar f11 = r(mean)
display "c2025_kbd = " %20.6f f11
* f12 = c2026_kbd; expected 13760.857142857143
quietly summarize value if role == "c2026"
scalar f12 = r(mean)
display "c2026_kbd = " %20.6f f12
* f13 = c_pct; expected 2.001355415307726
scalar f13 = (f12/f11-1)*100
display "c_pct = " %20.6f f13
* f14 = best_month_kbd; expected 13995.0
quietly summarize value if role == "allmonths"
scalar f14 = r(max)
display "best_month_kbd = " %20.6f f14
* f15 = best_month; expected 2025-10
quietly summarize value if role == "allmonths"
levelsof label if role == "allmonths" & value == r(max), local(f15) clean
display "best_month = `f15'"
