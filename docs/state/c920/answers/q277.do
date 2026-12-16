* Reprint the figures of question q277 of chain 920 from q277.csv (Stata; not run here).
* What is the largest power plant planned to switch on in 2027, and what will it run on?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q277.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw27_64550; expected 2640.0
quietly summarize value if role == "p27_64550"
scalar f1 = r(sum)
display "mw27_64550 = " %20.6f f1
* f2 = mw27_68396; expected 2400.0
quietly summarize value if role == "p27_68396"
scalar f2 = r(sum)
display "mw27_68396 = " %20.6f f2
* f3 = mw27_3407; expected 1830.6
quietly summarize value if role == "p27_3407"
scalar f3 = r(sum)
display "mw27_3407 = " %20.6f f3
* f4 = mw27_728; expected 1448.4
quietly summarize value if role == "p27_728"
scalar f4 = r(sum)
display "mw27_728 = " %20.6f f4
* f5 = mw27_69857; expected 1400.0
quietly summarize value if role == "p27_69857"
scalar f5 = r(sum)
display "mw27_69857 = " %20.6f f5
* f6 = units27_64550; expected 1.0
quietly summarize value if role == "p27_64550"
scalar f6 = r(N)
display "units27_64550 = " %20.6f f6
* f7 = units27_68396; expected 2.0
quietly summarize value if role == "p27_68396"
scalar f7 = r(N)
display "units27_68396 = " %20.6f f7
* f8 = units27_3407; expected 18.0
quietly summarize value if role == "p27_3407"
scalar f8 = r(N)
display "units27_3407 = " %20.6f f8
* f9 = units27_728; expected 3.0
quietly summarize value if role == "p27_728"
scalar f9 = r(N)
display "units27_728 = " %20.6f f9
* f10 = units27_69857; expected 2.0
quietly summarize value if role == "p27_69857"
scalar f10 = r(N)
display "units27_69857 = " %20.6f f10
* f11 = mw26_66923; expected 2561.2
quietly summarize value if role == "a26_66923"
scalar f11 = r(sum)
display "mw26_66923 = " %20.6f f11
