* Reprint the figures of question q77 of chain 920 from q77.csv (Stata; not run here).
* How many new gas plants were switched on in 2026, and how large was the largest?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q77.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = gas26_units; expected 75.0
quietly summarize value if role == "gas26"
scalar f1 = r(N)
display "gas26_units = " %20.6f f1
* f2 = gas26_mw; expected 5035.5
quietly summarize value if role == "gas26"
scalar f2 = r(sum)
display "gas26_mw = " %20.6f f2
* f3 = gas25_units; expected 67.0
quietly summarize value if role == "gas25"
scalar f3 = r(N)
display "gas25_units = " %20.6f f3
* f4 = gas25_mw; expected 3506.8
quietly summarize value if role == "gas25"
scalar f4 = r(sum)
display "gas25_mw = " %20.6f f4
* f5 = top_plant_mw; expected 1306.0
quietly summarize value if role == "top_plant"
scalar f5 = r(sum)
display "top_plant_mw = " %20.6f f5
* f6 = top_plant_units; expected 3.0
quietly summarize value if role == "top_plant"
scalar f6 = r(N)
display "top_plant_units = " %20.6f f6
