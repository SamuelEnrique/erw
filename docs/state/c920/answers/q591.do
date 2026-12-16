* Reprint the figures of question q591 of chain 920 from q591.csv (Stata; not run here).
* Is the electricity Brazil's homes use growing faster than its industry's?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q591.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = residencial_mwh_2025; expected 179648306.343
quietly summarize value if role == "residencial_2025"
scalar f1 = r(sum)
display "residencial_mwh_2025 = " %20.6f f1
* f2 = residencial_mwh_2015; expected 131189768.07
quietly summarize value if role == "residencial_2015"
scalar f2 = r(sum)
display "residencial_mwh_2015 = " %20.6f f2
* f3 = residencial_mwh_2011; expected 111970666.0
quietly summarize value if role == "residencial_2011"
scalar f3 = r(sum)
display "residencial_mwh_2011 = " %20.6f f3
* f4 = residencial_growth_pct_2015_2025; expected 36.937742162287826
scalar f4 = (f1/f2-1)*100
display "residencial_growth_pct_2015_2025 = " %20.6f f4
* f5 = residencial_growth_pct_2011_2025; expected 60.442295076640875
scalar f5 = (f1/f3-1)*100
display "residencial_growth_pct_2011_2025 = " %20.6f f5
* f6 = industrial_mwh_2025; expected 199340898.985
quietly summarize value if role == "industrial_2025"
scalar f6 = r(sum)
display "industrial_mwh_2025 = " %20.6f f6
* f7 = industrial_mwh_2015; expected 169720724.382
quietly summarize value if role == "industrial_2015"
scalar f7 = r(sum)
display "industrial_mwh_2015 = " %20.6f f7
* f8 = industrial_mwh_2011; expected 183575548.0
quietly summarize value if role == "industrial_2011"
scalar f8 = r(sum)
display "industrial_mwh_2011 = " %20.6f f8
* f9 = industrial_growth_pct_2015_2025; expected 17.452302723108936
scalar f9 = (f6/f7-1)*100
display "industrial_growth_pct_2015_2025 = " %20.6f f9
* f10 = industrial_growth_pct_2011_2025; expected 8.587936223946357
scalar f10 = (f6/f8-1)*100
display "industrial_growth_pct_2011_2025 = " %20.6f f10
