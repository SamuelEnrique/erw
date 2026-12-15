* Reprint the figures of question q125 of chain 920 from q125.csv (Stata; not run here).
* Did Americans buy more gasoline in 2026 than in 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q125.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = g19; expected 9311.142857142857
quietly summarize value if role == "g19"
scalar f1 = r(mean)
display "g19 = " %20.6f f1
* f2 = g24; expected 8951.857142857143
quietly summarize value if role == "g24"
scalar f2 = r(mean)
display "g24 = " %20.6f f2
* f3 = g25; expected 8919.285714285714
quietly summarize value if role == "g25"
scalar f3 = r(mean)
display "g25 = " %20.6f f3
* f4 = g26; expected 8766.42857142857
quietly summarize value if role == "g26"
scalar f4 = r(mean)
display "g26 = " %20.6f f4
* f5 = g26_vs25; expected -1.7137823336269786
scalar f5 = (f4/f3-1)*100
display "g26_vs25 = " %20.6f f5
* f6 = g26_vs19; expected -5.850133480622299
scalar f6 = (f4/f1-1)*100
display "g26_vs19 = " %20.6f f6
* f7 = months26; expected 7.0
quietly summarize value if role == "g26"
scalar f7 = r(N)
display "months26 = " %20.6f f7
