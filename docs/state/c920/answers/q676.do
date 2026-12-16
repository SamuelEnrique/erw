* Reprint the figures of question q676 of chain 920 from q676.csv (Stata; not run here).
* Which part of the country ran its oil refineries hardest in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q676.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = util_East_Coast_PADD_1; expected 0.8517142857142856
quietly summarize value if role == "util_East_Coast_PADD_1"
scalar f1 = r(mean)
display "util_East_Coast_PADD_1 = " %20.6f f1
* f2 = util_Gulf_Coast_PADD_3; expected 0.9425714285714285
quietly summarize value if role == "util_Gulf_Coast_PADD_3"
scalar f2 = r(mean)
display "util_Gulf_Coast_PADD_3 = " %20.6f f2
* f3 = util_Midwest_PADD_2; expected 0.9322857142857143
quietly summarize value if role == "util_Midwest_PADD_2"
scalar f3 = r(mean)
display "util_Midwest_PADD_2 = " %20.6f f3
* f4 = util_Rocky_Mountains_PADD_4; expected 0.9177142857142856
quietly summarize value if role == "util_Rocky_Mountains_PADD_4"
scalar f4 = r(mean)
display "util_Rocky_Mountains_PADD_4 = " %20.6f f4
* f5 = util_US; expected 0.9272857142857143
quietly summarize value if role == "util_US"
scalar f5 = r(mean)
display "util_US = " %20.6f f5
* f6 = util_West_Coast_PADD_5; expected 0.8858571428571429
quietly summarize value if role == "util_West_Coast_PADD_5"
scalar f6 = r(mean)
display "util_West_Coast_PADD_5 = " %20.6f f6
