* Reprint the figures of question q90 of chain 920 from q90.csv (Stata; not run here).
* Did heating oil and propane get dearer this winter than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q90.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = oil26; expected 6.126
quietly summarize value if role == "oil26"
scalar f1 = r(mean)
display "oil26 = " %20.6f f1
* f2 = oil25; expected 3.5413333333333337
quietly summarize value if role == "oil25"
scalar f2 = r(mean)
display "oil25 = " %20.6f f2
* f3 = oil_pct; expected 72.98569277108433
scalar f3 = (f1/f2-1)*100
display "oil_pct = " %20.6f f3
* f4 = oil26_weeks; expected 3.0
quietly summarize value if role == "oil26"
scalar f4 = r(N)
display "oil26_weeks = " %20.6f f4
* f5 = oil_winter; expected 4.011269230769231
quietly summarize value if role == "oil_w"
scalar f5 = r(mean)
display "oil_winter = " %20.6f f5
* f6 = oil_winter_weeks; expected 26.0
quietly summarize value if role == "oil_w"
scalar f6 = r(N)
display "oil_winter_weeks = " %20.6f f6
* f7 = propane26; expected 2.6359999999999997
quietly summarize value if role == "propane26"
scalar f7 = r(mean)
display "propane26 = " %20.6f f7
* f8 = propane25; expected 2.425
quietly summarize value if role == "propane25"
scalar f8 = r(mean)
display "propane25 = " %20.6f f8
* f9 = propane_pct; expected 8.701030927835053
scalar f9 = (f7/f8-1)*100
display "propane_pct = " %20.6f f9
* f10 = propane26_weeks; expected 3.0
quietly summarize value if role == "propane26"
scalar f10 = r(N)
display "propane26_weeks = " %20.6f f10
* f11 = propane_winter; expected 2.5526153846153843
quietly summarize value if role == "propane_w"
scalar f11 = r(mean)
display "propane_winter = " %20.6f f11
* f12 = propane_winter_weeks; expected 26.0
quietly summarize value if role == "propane_w"
scalar f12 = r(N)
display "propane_winter_weeks = " %20.6f f12
