* Reprint the figures of question q167 of chain 920 from q167.csv (Stata; not run here).
* How many days of the country's oil use would the emergency reserve cover now, against its fullest?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q167.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now; expected 267072.0
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now = " %20.6f f1
* f2 = use12; expected 20734.583333333332
quietly summarize value if role == "use12"
scalar f2 = r(mean)
display "use12 = " %20.6f f2
* f3 = days_now; expected 12.88050961557784
scalar f3 = f1/f2
display "days_now = " %20.6f f3
* f4 = end20; expected 638085.0
quietly summarize value if role == "end20"
assert r(N) == 1
scalar f4 = r(mean)
display "end20 = " %20.6f f4
* f5 = use20; expected 18187.166666666668
quietly summarize value if role == "use20"
scalar f5 = r(mean)
display "use20 = " %20.6f f5
* f6 = days_20; expected 35.084354352427994
scalar f6 = f4/f5
display "days_20 = " %20.6f f6
* f7 = peak; expected 726617.0
quietly summarize value if role == "peak"
assert r(N) == 1
scalar f7 = r(mean)
display "peak = " %20.6f f7
* f8 = days_peak_at_today_use; expected 35.04372324819645
scalar f8 = f7/f2
display "days_peak_at_today_use = " %20.6f f8
