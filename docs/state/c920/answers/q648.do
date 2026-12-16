* Reprint the figures of question q648 of chain 920 from q648.csv (Stata; not run here).
* On December evenings, how much of California's power comes in over its lines from other states?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q648.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = evening_mean_mw; expected 517.8305952380953
quietly summarize value if role == "ev"
assert r(N) == 1
scalar f1 = r(mean)
display "evening_mean_mw = " %20.6f f1
* f2 = midday_mean_mw; expected -621.2829166666667
quietly summarize value if role == "md"
assert r(N) == 1
scalar f2 = r(mean)
display "midday_mean_mw = " %20.6f f2
* f3 = top_partner; expected NEVP
quietly summarize value if role == "p"
levelsof label if role == "p" & value == r(max), local(f3) clean
display "top_partner = `f3'"
* f4 = top_partner_mw; expected 312.2862797619048
quietly summarize value if role == "p"
scalar f4 = r(max)
display "top_partner_mw = " %20.6f f4
