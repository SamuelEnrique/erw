* Reprint the figures of question q358 of chain 920 from q358.csv (Stata; not run here).
* In how many countries does fewer than half the population have electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q358.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n; expected 215.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "n = " %20.6f f1
* f2 = n_under50; expected 15.0
quietly summarize value if role == "under50"
scalar f2 = r(N)
display "n_under50 = " %20.6f f2
* f3 = n_under50_2000; expected 52.0
quietly summarize value if role == "under50_2000"
scalar f3 = r(N)
display "n_under50_2000 = " %20.6f f3
* f4 = lowest; expected 5.4
quietly summarize value if role == "under50"
scalar f4 = r(min)
display "lowest = " %20.6f f4
* f5 = lowest_at; expected South Sudan; Sub-Saharan Africa; 2024
quietly summarize value if role == "under50"
levelsof label if role == "under50" & value == r(min), local(f5) clean
display "lowest_at = `f5'"
