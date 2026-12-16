* Reprint the figures of question q383 of chain 920 from q383.csv (Stata; not run here).
* How much of the country is in drought going into this winter, against last December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q383.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = states_half_new; expected 19.0
quietly summarize value if role == "half_new"
scalar f1 = r(N)
display "states_half_new = " %20.6f f1
* f2 = states_any_new; expected 42.0
quietly summarize value if role == "any_new"
scalar f2 = r(N)
display "states_any_new = " %20.6f f2
* f3 = mean_state_pct_new; expected 41.01625
quietly summarize value if role == "all_new"
scalar f3 = r(mean)
display "mean_state_pct_new = " %20.6f f3
* f4 = n_states_new; expected 48.0
quietly summarize value if role == "all_new"
scalar f4 = r(N)
display "n_states_new = " %20.6f f4
* f5 = states_half_year_before; expected 17.0
quietly summarize value if role == "half_year_before"
scalar f5 = r(N)
display "states_half_year_before = " %20.6f f5
* f6 = states_any_year_before; expected 47.0
quietly summarize value if role == "any_year_before"
scalar f6 = r(N)
display "states_any_year_before = " %20.6f f6
* f7 = mean_state_pct_year_before; expected 45.200208333333336
quietly summarize value if role == "all_year_before"
scalar f7 = r(mean)
display "mean_state_pct_year_before = " %20.6f f7
* f8 = n_states_year_before; expected 48.0
quietly summarize value if role == "all_year_before"
scalar f8 = r(N)
display "n_states_year_before = " %20.6f f8
