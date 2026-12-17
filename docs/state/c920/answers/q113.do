* Reprint the figures of question q113 of chain 920 from q113.csv (Stata; not run here).
* What share of homes have a smart meter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q113.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ami15; expected 57196710.0
quietly summarize value if role == "ami15"
scalar f1 = r(sum)
display "ami15 = " %20.6f f1
* f2 = tot15; expected 133485136.0
quietly summarize value if role == "tot15"
scalar f2 = r(sum)
display "tot15 = " %20.6f f2
* f3 = ami15_pct; expected 42.84874834303648
scalar f3 = f1/f2*100
display "ami15_pct = " %20.6f f3
* f4 = ami20; expected 90922391.0
quietly summarize value if role == "ami20"
scalar f4 = r(sum)
display "ami20 = " %20.6f f4
* f5 = tot20; expected 140321513.0
quietly summarize value if role == "tot20"
scalar f5 = r(sum)
display "tot20 = " %20.6f f5
* f6 = ami20_pct; expected 64.79576014833877
scalar f6 = f4/f5*100
display "ami20_pct = " %20.6f f6
* f7 = ami25; expected 130096154.0
quietly summarize value if role == "ami25"
scalar f7 = r(sum)
display "ami25 = " %20.6f f7
* f8 = tot25; expected 150096622.0
quietly summarize value if role == "tot25"
scalar f8 = r(sum)
display "tot25 = " %20.6f f8
* f9 = ami25_pct; expected 86.67493796096224
scalar f9 = f7/f8*100
display "ami25_pct = " %20.6f f9
