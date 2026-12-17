* Reprint the figures of question q190 of chain 920 from q190.csv (Stata; not run here).
* What is the largest power plant in the US, and what does it burn?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q190.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = p1; expected 6809.0
quietly summarize value if role == "p1"
scalar f1 = r(sum)
display "p1 = " %20.6f f1
* f2 = p2; expected 4658.0
quietly summarize value if role == "p2"
scalar f2 = r(sum)
display "p2 = " %20.6f f2
* f3 = p3; expected 4263.0
quietly summarize value if role == "p3"
scalar f3 = r(sum)
display "p3 = " %20.6f f3
* f4 = p4; expected 4209.6
quietly summarize value if role == "p4"
scalar f4 = r(sum)
display "p4 = " %20.6f f4
* f5 = p5; expected 4008.4
quietly summarize value if role == "p5"
scalar f5 = r(sum)
display "p5 = " %20.6f f5
* f6 = p1_units; expected 33.0
quietly summarize value if role == "p1"
scalar f6 = r(N)
display "p1_units = " %20.6f f6
* f7 = p2_units; expected 4.0
quietly summarize value if role == "p2"
scalar f7 = r(N)
display "p2_units = " %20.6f f7
* f8 = p3_units; expected 12.0
quietly summarize value if role == "p3"
scalar f8 = r(N)
display "p3_units = " %20.6f f8
* f9 = p4_units; expected 3.0
quietly summarize value if role == "p4"
scalar f9 = r(N)
display "p4_units = " %20.6f f9
* f10 = p5_units; expected 9.0
quietly summarize value if role == "p5"
scalar f10 = r(N)
display "p5_units = " %20.6f f10
