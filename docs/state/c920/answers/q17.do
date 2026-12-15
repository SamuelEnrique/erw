* Reprint the figures of question q17 of chain 920 from q17.csv (Stata; not run here).
* How many big batteries were added to the grid this year, against last year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q17.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = fleet_now_mw; expected 56772.2
quietly summarize value if role == "t0"
assert r(N) == 1
scalar f1 = r(mean)
display "fleet_now_mw = " %20.6f f1
* f2 = fleet_1y_mw; expected 39484.8
quietly summarize value if role == "t1"
assert r(N) == 1
scalar f2 = r(mean)
display "fleet_1y_mw = " %20.6f f2
* f3 = fleet_2y_mw; expected 24561.5
quietly summarize value if role == "t2"
assert r(N) == 1
scalar f3 = r(mean)
display "fleet_2y_mw = " %20.6f f3
* f4 = added_last12_mw; expected 17287.399999999994
scalar f4 = f1-f2
display "added_last12_mw = " %20.6f f4
* f5 = added_prior12_mw; expected 14923.300000000003
scalar f5 = f2-f3
display "added_prior12_mw = " %20.6f f5
* f6 = fleet_growth_pct; expected 43.78241753788799
scalar f6 = (f1/f2-1)*100
display "fleet_growth_pct = " %20.6f f6
