* Reprint the figures of question q542 of chain 920 from q542.csv (Stata; not run here).
* How much energy did America's cars, trucks and planes use in 2025, against before the pandemic?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q542.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = industrial_tbtu_2025; expected 31694.949
quietly summarize value if role == "industrial_2025"
scalar f1 = r(sum)
display "industrial_tbtu_2025 = " %20.6f f1
* f2 = industrial_tbtu_2019; expected 31707.83
quietly summarize value if role == "industrial_2019"
scalar f2 = r(sum)
display "industrial_tbtu_2019 = " %20.6f f2
* f3 = industrial_change_pct; expected -0.04062403513580559
scalar f3 = (f1/f2-1)*100
display "industrial_change_pct = " %20.6f f3
* f4 = commercial_tbtu_2025; expected 17174.295
quietly summarize value if role == "commercial_2025"
scalar f4 = r(sum)
display "commercial_tbtu_2025 = " %20.6f f4
* f5 = commercial_tbtu_2019; expected 16622.142
quietly summarize value if role == "commercial_2019"
scalar f5 = r(sum)
display "commercial_tbtu_2019 = " %20.6f f5
* f6 = commercial_change_pct; expected 3.321792101162413
scalar f6 = (f4/f5-1)*100
display "commercial_change_pct = " %20.6f f6
