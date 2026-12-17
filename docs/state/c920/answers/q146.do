* Reprint the figures of question q146 of chain 920 from q146.csv (Stata; not run here).
* Did jet fuel cost more this year than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q146.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jet26; expected 3.526285106382979
quietly summarize value if role == "jet26"
scalar f1 = r(mean)
display "jet26 = " %20.6f f1
* f2 = jet25; expected 2.1266594827586207
quietly summarize value if role == "jet25"
scalar f2 = r(mean)
display "jet25 = " %20.6f f2
* f3 = jet_pct; expected 65.81333941665252
scalar f3 = (f1/f2-1)*100
display "jet_pct = " %20.6f f3
* f4 = dsl26; expected 3.755387234042553
quietly summarize value if role == "dsl26"
scalar f4 = r(mean)
display "dsl26 = " %20.6f f4
* f5 = dsl25; expected 2.2353146551724135
quietly summarize value if role == "dsl25"
scalar f5 = r(mean)
display "dsl25 = " %20.6f f5
* f6 = dsl_pct; expected 68.00262215222197
scalar f6 = (f4/f5-1)*100
display "dsl_pct = " %20.6f f6
* f7 = jet_max; expected 4.705
quietly summarize value if role == "jet26"
scalar f7 = r(max)
display "jet_max = " %20.6f f7
* f8 = jet_max_day; expected 2026-09-15
quietly summarize value if role == "jet26"
levelsof label if role == "jet26" & value == r(max), local(f8) clean
display "jet_max_day = `f8'"
