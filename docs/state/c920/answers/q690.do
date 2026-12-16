* Reprint the figures of question q690 of chain 920 from q690.csv (Stata; not run here).
* Are Texas's batteries built where power is cheaper than at the hub, or dearer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q690.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = points; expected 293.0
quietly summarize value if role == "d"
scalar f1 = r(N)
display "points = " %20.6f f1
* f2 = below_hub; expected 89.0
quietly summarize value if role == "neg"
scalar f2 = r(N)
display "below_hub = " %20.6f f2
* f3 = above_hub; expected 204.0
quietly summarize value if role == "pos"
scalar f3 = r(N)
display "above_hub = " %20.6f f3
* f4 = mean_diff; expected 1.9336156996587066
quietly summarize value if role == "d"
scalar f4 = r(mean)
display "mean_diff = " %20.6f f4
* f5 = min_diff; expected -12.105199999999996
quietly summarize value if role == "d"
scalar f5 = r(min)
display "min_diff = " %20.6f f5
* f6 = max_diff; expected 31.724900000000005
quietly summarize value if role == "d"
scalar f6 = r(max)
display "max_diff = " %20.6f f6
