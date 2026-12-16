* Reprint the figures of question q685 of chain 920 from q685.csv (Stata; not run here).
* How much jet fuel did America's refineries make in the weeks before Christmas, against the same weeks a year earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q685.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = crude_in_dec_2024; expected 16695.333333333332
quietly summarize value if role == "c2024"
scalar f1 = r(mean)
display "crude_in_dec_2024 = " %20.6f f1
* f2 = crude_in_dec_2025; expected 16874.666666666668
quietly summarize value if role == "c2025"
scalar f2 = r(mean)
display "crude_in_dec_2025 = " %20.6f f2
* f3 = weeks_dec_2024; expected 3.0
quietly summarize value if role == "c2024"
scalar f3 = r(N)
display "weeks_dec_2024 = " %20.6f f3
* f4 = weeks_dec_2025; expected 3.0
quietly summarize value if role == "c2025"
scalar f4 = r(N)
display "weeks_dec_2025 = " %20.6f f4
* f5 = pct; expected 1.074152457772648
scalar f5 = (f2/f1-1)*100
display "pct = " %20.6f f5
