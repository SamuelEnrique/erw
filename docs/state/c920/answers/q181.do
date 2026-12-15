* Reprint the figures of question q181 of chain 920 from q181.csv (Stata; not run here).
* How many weeks in a row has a gallon of regular gasoline got cheaper, going into Christmas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q181.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = start; expected 4.478
quietly summarize value if role == "start"
assert r(N) == 1
scalar f1 = r(mean)
display "start = " %20.6f f1
* f2 = now; expected 3.464
quietly summarize value if role == "now"
assert r(N) == 1
scalar f2 = r(mean)
display "now = " %20.6f f2
* f3 = fall; expected -1.0139999999999998
scalar f3 = f2-f1
display "fall = " %20.6f f3
* f4 = fall_pct; expected -22.64403751674855
scalar f4 = (f2/f1-1)*100
display "fall_pct = " %20.6f f4
* f5 = streak_weeks; expected 11.0
quietly summarize value if role == "streak"
scalar f5 = r(N)
display "streak_weeks = " %20.6f f5
* f6 = best_run_weeks; expected 24.0
quietly summarize value if role == "best_run"
scalar f6 = r(N)
display "best_run_weeks = " %20.6f f6
