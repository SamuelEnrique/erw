* Reprint the figures of question q69 of chain 920 from q69.csv (Stata; not run here).
* How much more natural gas do homes burn in January than in July?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q69.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jan26; expected 974032.0
quietly summarize value if role == "m202601"
assert r(N) == 1
scalar f1 = r(mean)
display "jan26 = " %20.6f f1
* f2 = jul26; expected 110798.0
quietly summarize value if role == "m202607"
assert r(N) == 1
scalar f2 = r(mean)
display "jul26 = " %20.6f f2
* f3 = jan_over_jul26; expected 8.791061210491165
scalar f3 = f1/f2
display "jan_over_jul26 = " %20.6f f3
* f4 = jan25; expected 1036216.0
quietly summarize value if role == "m202501"
assert r(N) == 1
scalar f4 = r(mean)
display "jan25 = " %20.6f f4
* f5 = jul25; expected 110844.0
quietly summarize value if role == "m202507"
assert r(N) == 1
scalar f5 = r(mean)
display "jul25 = " %20.6f f5
* f6 = jan_over_jul25; expected 9.348417595900544
scalar f6 = f4/f5
display "jan_over_jul25 = " %20.6f f6
