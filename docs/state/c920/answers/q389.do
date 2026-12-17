* Reprint the figures of question q389 of chain 920 from q389.csv (Stata; not run here).
* How many landfills turn their gas into electricity, and how much do they make?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q389.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = operational_projects; expected 652.0
quietly summarize value if role == "op"
scalar f1 = r(N)
display "operational_projects = " %20.6f f1
* f2 = electricity_projects; expected 437.0
quietly summarize value if role == "el"
scalar f2 = r(N)
display "electricity_projects = " %20.6f f2
* f3 = rng_projects; expected 120.0
quietly summarize value if role == "rng"
scalar f3 = r(N)
display "rng_projects = " %20.6f f3
* f4 = direct_projects; expected 95.0
quietly summarize value if role == "direct"
scalar f4 = r(N)
display "direct_projects = " %20.6f f4
* f5 = electricity_mw; expected 1737.465
quietly summarize value if role == "el"
scalar f5 = r(sum)
display "electricity_mw = " %20.6f f5
