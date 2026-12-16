* Reprint the figures of question q600 of chain 920 from q600.csv (Stata; not run here).
* How long was the longest lull of Texas's wind farms this year, against last year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q600.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = peak_mw_2023; expected 26268.258763020836
quietly summarize value if role == "y2023"
scalar f1 = r(max)
display "peak_mw_2023 = " %20.6f f1
* f2 = peak_mw_2024; expected 27666.56447048611
quietly summarize value if role == "y2024"
scalar f2 = r(max)
display "peak_mw_2024 = " %20.6f f2
* f3 = peak_mw_2025; expected 28264.502330729167
quietly summarize value if role == "y2025"
scalar f3 = r(max)
display "peak_mw_2025 = " %20.6f f3
