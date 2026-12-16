* Reprint the figures of question q562 of chain 920 from q562.csv (Stata; not run here).
* Which state's mines sent the most coal to American power plants in 2025, and to how many states?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q562.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all_tons_2025; expected 372433981.0
quietly summarize value if role == "all_2025"
scalar f1 = r(sum)
display "all_tons_2025 = " %20.6f f1
* f2 = top_tons_2025; expected 201337574.0
quietly summarize value if role == "top_2025"
scalar f2 = r(sum)
display "top_tons_2025 = " %20.6f f2
* f3 = second_tons_2025; expected 27718542.0
quietly summarize value if role == "sec_2025"
scalar f3 = r(sum)
display "second_tons_2025 = " %20.6f f3
* f4 = top_share_pct_2025; expected 54.05993659853503
scalar f4 = f2/f1*100
display "top_share_pct_2025 = " %20.6f f4
* f5 = all_tons_2015; expected 716146504.0
quietly summarize value if role == "all_2015"
scalar f5 = r(sum)
display "all_tons_2015 = " %20.6f f5
* f6 = top_tons_2015; expected 367941743.0
quietly summarize value if role == "top_2015"
scalar f6 = r(sum)
display "top_tons_2015 = " %20.6f f6
* f7 = second_tons_2015; expected 38989653.0
quietly summarize value if role == "sec_2015"
scalar f7 = r(sum)
display "second_tons_2015 = " %20.6f f7
* f8 = top_share_pct_2015; expected 51.377998907329726
scalar f8 = f6/f5*100
display "top_share_pct_2015 = " %20.6f f8
