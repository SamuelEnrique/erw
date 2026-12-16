* Reprint the figures of question q592 of chain 920 from q592.csv (Stata; not run here).
* How much of Panama's electricity comes from water in the dry season, against the wet season?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q592.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_mwh_2021; expected 13886456.960897
quietly summarize value if role == "y2021"
scalar f1 = r(sum)
display "total_mwh_2021 = " %20.6f f1
* f2 = months_2021; expected 12.0
quietly summarize value if role == "y2021"
scalar f2 = r(N)
display "months_2021 = " %20.6f f2
