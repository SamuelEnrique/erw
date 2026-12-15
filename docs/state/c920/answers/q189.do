* Reprint the figures of question q189 of chain 920 from q189.csv (Stata; not run here).
* Of what the country's plants could make running flat out all year, how much did each kind make?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q189.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = NUC_g; expected 785304392.0
quietly summarize value if role == "NUC_g"
scalar f1 = r(sum)
display "NUC_g = " %20.6f f1
* f2 = WND_g; expected 461576632.02
quietly summarize value if role == "WND_g"
scalar f2 = r(sum)
display "WND_g = " %20.6f f2
* f3 = SUN_g; expected 300302858.97
quietly summarize value if role == "SUN_g"
scalar f3 = r(sum)
display "SUN_g = " %20.6f f3
* f4 = COW_g; expected 734928491.78
quietly summarize value if role == "COW_g"
scalar f4 = r(sum)
display "COW_g = " %20.6f f4
* f5 = NG_g; expected 1811003580.1100001
quietly summarize value if role == "NG_g"
scalar f5 = r(sum)
display "NG_g = " %20.6f f5
