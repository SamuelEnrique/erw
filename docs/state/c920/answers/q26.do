* Reprint the figures of question q26 of chain 920 from q26.csv (Stata; not run here).
* Was wholesale power in Texas cheaper or dearer this year than last?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q26.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean_2024; expected 26.93747343283582
quietly summarize value if role == "y2024"
scalar f1 = r(mean)
display "mean_2024 = " %20.6f f1
* f2 = days_2024; expected 335.0
quietly summarize value if role == "y2024"
scalar f2 = r(N)
display "days_2024 = " %20.6f f2
* f3 = mean_2025; expected 32.24065838323353
quietly summarize value if role == "y2025"
scalar f3 = r(mean)
display "mean_2025 = " %20.6f f3
* f4 = days_2025; expected 334.0
quietly summarize value if role == "y2025"
scalar f4 = r(N)
display "days_2025 = " %20.6f f4
* f5 = mean_2026; expected 32.12595808383234
quietly summarize value if role == "y2026"
scalar f5 = r(mean)
display "mean_2026 = " %20.6f f5
* f6 = days_2026; expected 334.0
quietly summarize value if role == "y2026"
scalar f6 = r(N)
display "days_2026 = " %20.6f f6
* f7 = 2026_vs_2025_pct; expected -0.3557628942864266
scalar f7 = (f5/f3-1)*100
display "2026_vs_2025_pct = " %20.6f f7
