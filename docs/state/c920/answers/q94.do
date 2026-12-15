* Reprint the figures of question q94 of chain 920 from q94.csv (Stata; not run here).
* What was the largest single generator switched on in 2026, and what is it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q94.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = largest26_mw; expected 2561.2
quietly summarize value if role == "u26"
scalar f1 = r(max)
display "largest26_mw = " %20.6f f1
* f2 = largest26; expected NM SunZia Wind South (Onshore Wind Turbine)
quietly summarize value if role == "u26"
levelsof label if role == "u26" & value == r(max), local(f2) clean
display "largest26 = `f2'"
* f3 = largest25_mw; expected 600.0
quietly summarize value if role == "u25"
scalar f3 = r(max)
display "largest25_mw = " %20.6f f3
* f4 = largest25; expected TX Hornet Solar (TX) (Solar Photovoltaic)
quietly summarize value if role == "u25"
levelsof label if role == "u25" & value == r(max), local(f4) clean
display "largest25 = `f4'"
* f5 = units26; expected 656.0
quietly summarize value if role == "u26"
scalar f5 = r(N)
display "units26 = " %20.6f f5
