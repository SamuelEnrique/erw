* Reprint the figures of question q689 of chain 920 from q689.csv (Stata; not run here).
* Which single power line held back the most power in 2026, counted in hours?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q689.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = caiso_dam_top_pair_hours; expected 7111.0
quietly summarize value if role == "caiso_dam_pair"
scalar f1 = r(sum)
display "caiso_dam_top_pair_hours = " %20.6f f1
* f2 = caiso_dam_top_constraint_hours; expected 7111.0
quietly summarize value if role == "caiso_dam_con"
scalar f2 = r(sum)
display "caiso_dam_top_constraint_hours = " %20.6f f2
* f3 = spp_dam_top_pair_hours; expected 7540.0
quietly summarize value if role == "spp_dam_pair"
scalar f3 = r(sum)
display "spp_dam_top_pair_hours = " %20.6f f3
* f4 = spp_dam_top_constraint_hours; expected 7540.0
quietly summarize value if role == "spp_dam_con"
scalar f4 = r(sum)
display "spp_dam_top_constraint_hours = " %20.6f f4
