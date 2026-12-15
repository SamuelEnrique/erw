* Reprint the figures of question q42 of chain 920 from q42.csv (Stata; not run here).
* On a winter day, is the busiest hour on the grid in the morning or in the evening?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q42.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_s_5to6pm; expected 79.0
quietly summarize value if role == "s_5to6pm"
scalar f1 = r(N)
display "n_s_5to6pm = " %20.6f f1
* f2 = n_w_evening; expected 50.0
quietly summarize value if role == "w_evening"
scalar f2 = r(N)
display "n_w_evening = " %20.6f f2
* f3 = n_w_morning; expected 35.0
quietly summarize value if role == "w_morning"
scalar f3 = r(N)
display "n_w_morning = " %20.6f f3
* f4 = w_morning_max_mw; expected 665823.0
quietly summarize value if role == "w_morning"
scalar f4 = r(max)
display "w_morning_max_mw = " %20.6f f4
* f5 = w_morning_max_hour; expected 2026-01-27 08:00 ET
quietly summarize value if role == "w_morning"
levelsof label if role == "w_morning" & value == r(max), local(f5) clean
display "w_morning_max_hour = `f5'"
* f6 = w_evening_max_mw; expected 634778.0
quietly summarize value if role == "w_evening"
scalar f6 = r(max)
display "w_evening_max_mw = " %20.6f f6
* f7 = w_evening_max_hour; expected 2026-01-26 20:00 ET
quietly summarize value if role == "w_evening"
levelsof label if role == "w_evening" & value == r(max), local(f7) clean
display "w_evening_max_hour = `f7'"
