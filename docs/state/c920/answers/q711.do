* Reprint the figures of question q711 of chain 920 from q711.csv (Stata; not run here).
* Where in Texas does power cost the most more in the evening than at midday, place by place, in the winter months?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q711.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nov_top_node; expected ercot:ALP_BESS_RN
quietly summarize value if role == "nov"
levelsof label if role == "nov" & value == r(max), local(f1) clean
display "nov_top_node = `f1'"
* f2 = nov_top_usd; expected 51.66
quietly summarize value if role == "nov"
scalar f2 = r(max)
display "nov_top_usd = " %20.6f f2
* f3 = nov_nodes; expected 312.0
quietly summarize value if role == "nov"
scalar f3 = r(N)
display "nov_nodes = " %20.6f f3
