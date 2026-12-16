* Reprint the figures of question q436 of chain 920 from q436.csv (Stata; not run here).
* Do the grid operators guess the next day's demand worse on holidays than on ordinary days?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q436.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ape_holiday; expected 3.724146341463415
quietly summarize value if role == "holiday"
scalar f1 = r(mean)
display "ape_holiday = " %20.6f f1
* f2 = n_holiday; expected 410.0
quietly summarize value if role == "holiday"
scalar f2 = r(N)
display "n_holiday = " %20.6f f2
* f3 = ape_other; expected 3.1773946391086714
quietly summarize value if role == "other"
scalar f3 = r(mean)
display "ape_other = " %20.6f f3
* f4 = n_other; expected 37158.0
quietly summarize value if role == "other"
scalar f4 = r(N)
display "n_other = " %20.6f f4
* f5 = ape_newyear; expected 3.5832553191489365
quietly summarize value if role == "newyear"
scalar f5 = r(mean)
display "ape_newyear = " %20.6f f5
* f6 = n_newyear; expected 94.0
quietly summarize value if role == "newyear"
scalar f6 = r(N)
display "n_newyear = " %20.6f f6
* f7 = ape_july4; expected 3.646388888888889
quietly summarize value if role == "july4"
scalar f7 = r(mean)
display "ape_july4 = " %20.6f f7
* f8 = n_july4; expected 108.0
quietly summarize value if role == "july4"
scalar f8 = r(N)
display "n_july4 = " %20.6f f8
* f9 = ape_thanksgiving; expected 3.7686454545454544
quietly summarize value if role == "thanksgiving"
scalar f9 = r(mean)
display "ape_thanksgiving = " %20.6f f9
* f10 = n_thanksgiving; expected 110.0
quietly summarize value if role == "thanksgiving"
scalar f10 = r(N)
display "n_thanksgiving = " %20.6f f10
* f11 = ape_christmas; expected 3.895030612244898
quietly summarize value if role == "christmas"
scalar f11 = r(mean)
display "ape_christmas = " %20.6f f11
* f12 = n_christmas; expected 98.0
quietly summarize value if role == "christmas"
scalar f12 = r(N)
display "n_christmas = " %20.6f f12
* f13 = holiday_worse_pct; expected 17.20754783258902
scalar f13 = (f1/f3-1)*100
display "holiday_worse_pct = " %20.6f f13
* f14 = christmas_worse_pct; expected 22.58567331559227
scalar f14 = (f11/f3-1)*100
display "christmas_worse_pct = " %20.6f f14
