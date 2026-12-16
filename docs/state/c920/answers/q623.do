* Reprint the figures of question q623 of chain 920 from q623.csv (Stata; not run here).
* How many of America's power plants are more than fifty years old, and what do they burn?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q623.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = plants_2025; expected 17349.0
quietly summarize value if role == "n"
scalar f1 = r(sum)
display "plants_2025 = " %20.6f f1
* f2 = most_plants_state; expected CA
quietly summarize value if role == "n"
levelsof label if role == "n" & value == r(max), local(f2) clean
display "most_plants_state = `f2'"
* f3 = most_plants_n; expected 2250.0
quietly summarize value if role == "n"
scalar f3 = r(max)
display "most_plants_n = " %20.6f f3
