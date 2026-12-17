* Reprint the figures of question q488 of chain 920 from q488.csv (Stata; not run here).
* Is the crude oil America's refineries run getting lighter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q488.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = api_2025; expected 33.75333333333334
quietly summarize value if role == "api_2025"
scalar f1 = r(mean)
display "api_2025 = " %20.6f f1
* f2 = api_2015; expected 31.459999999999997
quietly summarize value if role == "api_2015"
scalar f2 = r(mean)
display "api_2015 = " %20.6f f2
* f3 = api_2008; expected 30.212500000000002
quietly summarize value if role == "api_2008"
scalar f3 = r(mean)
display "api_2008 = " %20.6f f3
* f4 = sulfur_2025; expected 1.2991666666666666
quietly summarize value if role == "sulfur_2025"
scalar f4 = r(mean)
display "sulfur_2025 = " %20.6f f4
* f5 = sulfur_2015; expected 1.3966666666666665
quietly summarize value if role == "sulfur_2015"
scalar f5 = r(mean)
display "sulfur_2015 = " %20.6f f5
* f6 = sulfur_2008; expected 1.455
quietly summarize value if role == "sulfur_2008"
scalar f6 = r(mean)
display "sulfur_2008 = " %20.6f f6
