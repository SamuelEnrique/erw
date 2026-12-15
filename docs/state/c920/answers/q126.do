* Reprint the figures of question q126 of chain 920 from q126.csv (Stata; not run here).
* How much more propane does the country burn in winter than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q126.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = winter; expected 1504.4
quietly summarize value if role == "winter"
scalar f1 = r(mean)
display "winter = " %20.6f f1
* f2 = summer; expected 866.0666666666667
quietly summarize value if role == "summer"
scalar f2 = r(mean)
display "summer = " %20.6f f2
* f3 = winter_over_summer; expected 1.7370487260411054
scalar f3 = f1/f2
display "winter_over_summer = " %20.6f f3
* f4 = n_winter; expected 15.0
quietly summarize value if role == "winter"
scalar f4 = r(N)
display "n_winter = " %20.6f f4
* f5 = n_summer; expected 15.0
quietly summarize value if role == "summer"
scalar f5 = r(N)
display "n_summer = " %20.6f f5
* f6 = max_month; expected 1792.0
quietly summarize value if role == "winter"
scalar f6 = r(max)
display "max_month = " %20.6f f6
* f7 = max_month_label; expected 2018-01
quietly summarize value if role == "winter"
levelsof label if role == "winter" & value == r(max), local(f7) clean
display "max_month_label = `f7'"
