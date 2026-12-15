* Reprint the figures of question q53 of chain 920 from q53.csv (Stata; not run here).
* On a typical day this year, how many of the country's nuclear reactors were switched off?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q53.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = off2026; expected 7.948126801152738
quietly summarize value if role == "off2026"
scalar f1 = r(mean)
display "off2026 = " %20.6f f1
* f2 = off2025; expected 7.408045977011494
quietly summarize value if role == "off2025"
scalar f2 = r(mean)
display "off2025 = " %20.6f f2
* f3 = units2026; expected 95.0
quietly summarize value if role == "units2026"
scalar f3 = r(mean)
display "units2026 = " %20.6f f3
* f4 = off2026_max; expected 20.0
quietly summarize value if role == "off2026"
scalar f4 = r(max)
display "off2026_max = " %20.6f f4
* f5 = off2026_max_day; expected 2026-04-20
quietly summarize value if role == "off2026"
levelsof label if role == "off2026" & value == r(max), local(f5) clean
display "off2026_max_day = `f5'"
* f6 = off2026_min; expected 1.0
quietly summarize value if role == "off2026"
scalar f6 = r(min)
display "off2026_min = " %20.6f f6
* f7 = share2026_pct; expected 9.225878962536022
quietly summarize value if role == "share2026"
scalar f7 = r(mean)
display "share2026_pct = " %20.6f f7
* f8 = share2025_pct; expected 9.361925287356321
quietly summarize value if role == "share2025"
scalar f8 = r(mean)
display "share2025_pct = " %20.6f f8
