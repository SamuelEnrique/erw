* Reprint the figures of question q91 of chain 920 from q91.csv (Stata; not run here).
* How much new wind was switched on in 2026, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q91.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind26_mw; expected 8276.0
quietly summarize value if role == "w26"
scalar f1 = r(sum)
display "wind26_mw = " %20.6f f1
* f2 = wind25_mw; expected 3916.0
quietly summarize value if role == "w25"
scalar f2 = r(sum)
display "wind25_mw = " %20.6f f2
* f3 = wind_pct; expected 111.33810010214505
scalar f3 = (f1/f2-1)*100
display "wind_pct = " %20.6f f3
* f4 = wind26_units; expected 20.0
quietly summarize value if role == "w26"
scalar f4 = r(N)
display "wind26_units = " %20.6f f4
* f5 = wind25_units; expected 22.0
quietly summarize value if role == "w25"
scalar f5 = r(N)
display "wind25_units = " %20.6f f5
* f6 = wind26_largest_mw; expected 2561.2
quietly summarize value if role == "w26"
scalar f6 = r(max)
display "wind26_largest_mw = " %20.6f f6
* f7 = wind26_largest; expected NM SunZia Wind South
quietly summarize value if role == "w26"
levelsof label if role == "w26" & value == r(max), local(f7) clean
display "wind26_largest = `f7'"
