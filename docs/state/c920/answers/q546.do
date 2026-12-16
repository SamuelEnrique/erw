* Reprint the figures of question q546 of chain 920 from q546.csv (Stata; not run here).
* How much of Germany's electricity came from coal last December, against ten years before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q546.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lignite_mwh; expected 4863884.0
quietly summarize value if role == "lignite"
assert r(N) == 1
scalar f1 = r(mean)
display "lignite_mwh = " %20.6f f1
* f2 = hard_coal_mwh; expected 1705898.0
quietly summarize value if role == "hard"
assert r(N) == 1
scalar f2 = r(mean)
display "hard_coal_mwh = " %20.6f f2
* f3 = total_mwh; expected 11081937.0
quietly summarize value if role == "total"
assert r(N) == 1
scalar f3 = r(mean)
display "total_mwh = " %20.6f f3
* f4 = _coal; expected 4863884.0
quietly summarize value if role == "lignite"
scalar f4 = r(sum)
display "_coal = " %20.6f f4
* f5 = _h; expected 1705898.0
quietly summarize value if role == "hard"
scalar f5 = r(sum)
display "_h = " %20.6f f5
