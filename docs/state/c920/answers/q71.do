* Reprint the figures of question q71 of chain 920 from q71.csv (Stata; not run here).
* What share of the country's electricity came from natural gas this year, against last?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q71.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all26; expected 3468022969.23
quietly summarize value if role == "all26"
scalar f1 = r(sum)
display "all26 = " %20.6f f1
* f2 = all25; expected 3370880290.55
quietly summarize value if role == "all25"
scalar f2 = r(sum)
display "all25 = " %20.6f f2
* f3 = gas26; expected 1428130927.08
quietly summarize value if role == "gas26"
scalar f3 = r(sum)
display "gas26 = " %20.6f f3
* f4 = gas25; expected 1387447131.5900002
quietly summarize value if role == "gas25"
scalar f4 = r(sum)
display "gas25 = " %20.6f f4
* f5 = gas26_pct; expected 41.17997313602238
scalar f5 = f3/f1*100
display "gas26_pct = " %20.6f f5
* f6 = gas25_pct; expected 41.15978652459418
scalar f6 = f4/f2*100
display "gas25_pct = " %20.6f f6
* f7 = gas_mwh_pct; expected 2.9322771703291117
scalar f7 = (f3/f4-1)*100
display "gas_mwh_pct = " %20.6f f7
* f8 = all_mwh_pct; expected 2.881819296648769
scalar f8 = (f1/f2-1)*100
display "all_mwh_pct = " %20.6f f8
