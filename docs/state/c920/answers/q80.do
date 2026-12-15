* Reprint the figures of question q80 of chain 920 from q80.csv (Stata; not run here).
* What was the cleanest hour on California's grid in 2026, and how close did it come to all its power from sources that give off no CO2?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q80.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = clean_2025_mw; expected 25499.1667
quietly summarize value if role == "clean_2025"
scalar f1 = r(sum)
display "clean_2025_mw = " %20.6f f1
* f2 = gen_2025_mw; expected 26422.2501
quietly summarize value if role == "gen_2025"
scalar f2 = r(sum)
display "gen_2025_mw = " %20.6f f2
* f3 = share_2025_pct; expected 96.50641638578692
scalar f3 = f1/f2*100
display "share_2025_pct = " %20.6f f3
* f4 = clean_2026_mw; expected 25687.1667
quietly summarize value if role == "clean_2026"
scalar f4 = r(sum)
display "clean_2026_mw = " %20.6f f4
* f5 = gen_2026_mw; expected 26342.333400000003
quietly summarize value if role == "gen_2026"
scalar f5 = r(sum)
display "gen_2026_mw = " %20.6f f5
* f6 = share_2026_pct; expected 97.51287522615593
scalar f6 = f4/f5*100
display "share_2026_pct = " %20.6f f6
