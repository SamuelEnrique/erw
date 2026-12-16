* Reprint the figures of question q408 of chain 920 from q408.csv (Stata; not run here).
* What does the owner of an oil well get for a barrel this year, against the years before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q408.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd_TX_2024_jan_sep; expected 77.32444444444444
quietly summarize value if role == "TX2024"
scalar f1 = r(mean)
display "usd_TX_2024_jan_sep = " %20.6f f1
* f2 = usd_TX_2025_jan_sep; expected 66.1888888888889
quietly summarize value if role == "TX2025"
scalar f2 = r(mean)
display "usd_TX_2025_jan_sep = " %20.6f f2
* f3 = usd_TX_2026_jan_sep; expected 84.68444444444444
quietly summarize value if role == "TX2026"
scalar f3 = r(mean)
display "usd_TX_2026_jan_sep = " %20.6f f3
* f4 = change_TX; expected 27.943595769682705
scalar f4 = (f3/f2-1)*100
display "change_TX = " %20.6f f4
* f5 = usd_ND_2024_jan_sep; expected 71.73222222222222
quietly summarize value if role == "ND2024"
scalar f5 = r(mean)
display "usd_ND_2024_jan_sep = " %20.6f f5
* f6 = usd_ND_2025_jan_sep; expected 60.977777777777774
quietly summarize value if role == "ND2025"
scalar f6 = r(mean)
display "usd_ND_2025_jan_sep = " %20.6f f6
* f7 = usd_ND_2026_jan_sep; expected 79.90777777777777
quietly summarize value if role == "ND2026"
scalar f7 = r(mean)
display "usd_ND_2026_jan_sep = " %20.6f f7
* f8 = change_ND; expected 31.04409620991253
scalar f8 = (f7/f6-1)*100
display "change_ND = " %20.6f f8
