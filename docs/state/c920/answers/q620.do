* Reprint the figures of question q620 of chain 920 from q620.csv (Stata; not run here).
* How much of Fiji's electricity comes from water?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q620.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = generation_mwh_2011; expected 837180.802
quietly summarize value if role == "g2011"
assert r(N) == 1
scalar f1 = r(mean)
display "generation_mwh_2011 = " %20.6f f1
* f2 = generation_mwh_2024; expected 1218906.0
quietly summarize value if role == "g2024"
assert r(N) == 1
scalar f2 = r(mean)
display "generation_mwh_2024 = " %20.6f f2
* f3 = pct_2024_on_2011; expected 45.5965064043597
scalar f3 = (f2/f1-1)*100
display "pct_2024_on_2011 = " %20.6f f3
