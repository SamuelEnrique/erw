* Reprint the figures of question q737 of chain 920 from q737.csv (Stata; not run here).
* Which Texas county has the most batteries planned near ERCOT's price nodes?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q737.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_queue_county; expected HARRIS
quietly summarize value if role == "q"
levelsof label if role == "q" & value == r(max), local(f1) clean
display "top_queue_county = `f1'"
* f2 = top_queue_storage_mw; expected 5280.63
quietly summarize value if role == "q"
scalar f2 = r(max)
display "top_queue_storage_mw = " %20.6f f2
* f3 = top_eia_county; expected BRAZORIA
quietly summarize value if role == "e"
levelsof label if role == "e" & value == r(max), local(f3) clean
display "top_eia_county = `f3'"
* f4 = top_eia_storage_mw; expected 1385.9
quietly summarize value if role == "e"
scalar f4 = r(max)
display "top_eia_storage_mw = " %20.6f f4
* f5 = counties; expected 148.0
quietly summarize value if role == "q"
scalar f5 = r(N)
display "counties = " %20.6f f5
* f6 = queue_storage_mw_all; expected 107098.35
quietly summarize value if role == "q"
scalar f6 = r(sum)
display "queue_storage_mw_all = " %20.6f f6
