* Reprint the figures of question q643 of chain 920 from q643.csv (Stata; not run here).
* What did America's power plants pay for natural gas delivered last December, against the December before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q643.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dearest_label; expected 1
quietly summarize value if role == "m"
levelsof label if role == "m" & value == r(max), local(f1) clean
display "dearest_label = `f1'"
* f2 = dearest_usd; expected 5.513695208929327
quietly summarize value if role == "m"
scalar f2 = r(max)
display "dearest_usd = " %20.6f f2
* f3 = cheapest_label; expected 9
quietly summarize value if role == "m"
levelsof label if role == "m" & value == r(min), local(f3) clean
display "cheapest_label = `f3'"
* f4 = cheapest_usd; expected 3.3184609075086042
quietly summarize value if role == "m"
scalar f4 = r(min)
display "cheapest_usd = " %20.6f f4
* f5 = usd_mmbtu_2025_year; expected 4.007577454440963
quietly summarize value if role == "yr"
assert r(N) == 1
scalar f5 = r(mean)
display "usd_mmbtu_2025_year = " %20.6f f5
