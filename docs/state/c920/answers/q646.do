* Reprint the figures of question q646 of chain 920 from q646.csv (Stata; not run here).
* On December days, how much less does California's grid have to supply at midday than at the evening peak, this year against 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q646.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = days_with_rows; expected 39.0
quietly summarize value if role == "day"
scalar f1 = r(N)
display "days_with_rows = " %20.6f f1
* f2 = max_demand_mw; expected 51426.0
quietly summarize value if role == "day"
scalar f2 = r(max)
display "max_demand_mw = " %20.6f f2
* f3 = max_demand_day; expected 2022-09-06
quietly summarize value if role == "day"
levelsof label if role == "day" & value == r(max), local(f3) clean
display "max_demand_day = `f3'"
