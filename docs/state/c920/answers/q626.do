* Reprint the figures of question q626 of chain 920 from q626.csv (Stata; not run here).
* How much power did the Northwest's federal grid send to its neighbours this November, against last November?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q626.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sep_2020_mw; expected 3608.7705583333336
quietly summarize value if role == "s2020"
scalar f1 = r(mean)
display "sep_2020_mw = " %20.6f f1
* f2 = sep_2021_mw; expected 2503.8271194444446
quietly summarize value if role == "s2021"
scalar f2 = r(mean)
display "sep_2021_mw = " %20.6f f2
* f3 = sep_2022_mw; expected 3281.2077222222224
quietly summarize value if role == "s2022"
scalar f3 = r(mean)
display "sep_2022_mw = " %20.6f f3
* f4 = sep_2023_mw; expected 1849.2940041666666
quietly summarize value if role == "s2023"
scalar f4 = r(mean)
display "sep_2023_mw = " %20.6f f4
* f5 = sep_2024_mw; expected 1907.0699208333335
quietly summarize value if role == "s2024"
scalar f5 = r(mean)
display "sep_2024_mw = " %20.6f f5
* f6 = sep_2025_mw; expected 1491.3422777777778
quietly summarize value if role == "s2025"
scalar f6 = r(mean)
display "sep_2025_mw = " %20.6f f6
* f7 = sep_2026_mw; expected 888.2725763888889
quietly summarize value if role == "s2026"
scalar f7 = r(mean)
display "sep_2026_mw = " %20.6f f7
* f8 = sep_pct_2026_on_2025; expected -40.43804768195214
scalar f8 = (f7/f6-1)*100
display "sep_pct_2026_on_2025 = " %20.6f f8
* f9 = sep_hydro_2026_mw; expected 4457.627305980528
quietly summarize value if role == "h2026"
scalar f9 = r(mean)
display "sep_hydro_2026_mw = " %20.6f f9
* f10 = sep_hydro_2025_mw; expected 4754.499884722222
quietly summarize value if role == "h2025"
scalar f10 = r(mean)
display "sep_hydro_2025_mw = " %20.6f f10
* f11 = oct_2026_hours; expected 535.0
quietly summarize value if role == "o26"
scalar f11 = r(N)
display "oct_2026_hours = " %20.6f f11
* f12 = oct_2026_mw; expected 332.3744093457944
quietly summarize value if role == "o26"
scalar f12 = r(mean)
display "oct_2026_mw = " %20.6f f12
