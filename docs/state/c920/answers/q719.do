* Reprint the figures of question q719 of chain 920 from q719.csv (Stata; not run here).
* Which European country draws its energy from the fewest sources, and which from the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q719.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = areas_2024; expected 27.0
quietly summarize value if role == "i"
scalar f1 = r(N)
display "areas_2024 = " %20.6f f1
* f2 = lowest; expected CZ
quietly summarize value if role == "i"
levelsof label if role == "i" & value == r(min), local(f2) clean
display "lowest = `f2'"
* f3 = lowest_index; expected 0.1166
quietly summarize value if role == "i"
scalar f3 = r(min)
display "lowest_index = " %20.6f f3
* f4 = highest; expected LT
quietly summarize value if role == "i"
levelsof label if role == "i" & value == r(max), local(f4) clean
display "highest = `f4'"
* f5 = highest_index; expected 0.3599
quietly summarize value if role == "i"
scalar f5 = r(max)
display "highest_index = " %20.6f f5
