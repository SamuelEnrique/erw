* Reprint the figures of question q279 of chain 920 from q279.csv (Stata; not run here).
* How much battery capacity is planned to switch on in 2027, against all the batteries running now?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q279.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw27; expected 27392.4
quietly summarize value if role == "p27"
scalar f1 = r(sum)
display "mw27 = " %20.6f f1
* f2 = units27; expected 226.0
quietly summarize value if role == "p27"
scalar f2 = r(N)
display "units27 = " %20.6f f2
* f3 = mw_run; expected 56264.2
quietly summarize value if role == "run"
scalar f3 = r(sum)
display "mw_run = " %20.6f f3
* f4 = units_run; expected 1146.0
quietly summarize value if role == "run"
scalar f4 = r(N)
display "units_run = " %20.6f f4
* f5 = p27_of_run_pct; expected 48.68530966404926
scalar f5 = f1/f3*100
display "p27_of_run_pct = " %20.6f f5
* f6 = mw_added26; expected 13099.0
quietly summarize value if role == "a26"
scalar f6 = r(sum)
display "mw_added26 = " %20.6f f6
* f7 = mw_rest26; expected 7907.2
quietly summarize value if role == "p26"
scalar f7 = r(sum)
display "mw_rest26 = " %20.6f f7
* f8 = p27_over_added26; expected 2.0911825330177876
scalar f8 = f1/f6
display "p27_over_added26 = " %20.6f f8
