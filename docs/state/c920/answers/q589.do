* Reprint the figures of question q589 of chain 920 from q589.csv (Stata; not run here).
* How much of the electricity Luxembourg uses does it bring in from abroad?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q589.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = imports_mwh_2024; expected 6571237.778
quietly summarize value if role == "im2024"
assert r(N) == 1
scalar f1 = r(mean)
display "imports_mwh_2024 = " %20.6f f1
* f2 = exports_mwh_2024; expected 1321775.556
quietly summarize value if role == "ex2024"
assert r(N) == 1
scalar f2 = r(mean)
display "exports_mwh_2024 = " %20.6f f2
* f3 = net_generation_mwh_2024; expected 2708832.778
quietly summarize value if role == "ng2024"
assert r(N) == 1
scalar f3 = r(mean)
display "net_generation_mwh_2024 = " %20.6f f3
* f4 = imports_mwh_2014; expected 6961176.111
quietly summarize value if role == "im2014"
assert r(N) == 1
scalar f4 = r(mean)
display "imports_mwh_2014 = " %20.6f f4
* f5 = exports_mwh_2014; expected 2067388.333
quietly summarize value if role == "ex2014"
assert r(N) == 1
scalar f5 = r(mean)
display "exports_mwh_2014 = " %20.6f f5
* f6 = net_generation_mwh_2014; expected 2937812.5
quietly summarize value if role == "ng2014"
assert r(N) == 1
scalar f6 = r(mean)
display "net_generation_mwh_2014 = " %20.6f f6
