* Reprint the figures of question q565 of chain 920 from q565.csv (Stata; not run here).
* Which part of the country's grid gives off the most carbon dioxide for each extra unit of power used?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q565.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_kg_mwh; expected 834.551991
quietly summarize value if role == "reg"
scalar f1 = r(max)
display "top_kg_mwh = " %20.6f f1
* f2 = top_region; expected rocky_mountains
quietly summarize value if role == "reg"
levelsof label if role == "reg" & value == r(max), local(f2) clean
display "top_region = `f2'"
* f3 = low_kg_mwh; expected 470.394814
quietly summarize value if role == "reg"
scalar f3 = r(min)
display "low_kg_mwh = " %20.6f f3
* f4 = low_region; expected california
quietly summarize value if role == "reg"
levelsof label if role == "reg" & value == r(min), local(f4) clean
display "low_region = `f4'"
* f5 = regions; expected 14.0
quietly summarize value if role == "reg"
scalar f5 = r(N)
display "regions = " %20.6f f5
* f6 = national_2023; expected 648.403186
quietly summarize value if role == "nat2023"
assert r(N) == 1
scalar f6 = r(mean)
display "national_2023 = " %20.6f f6
* f7 = national_2017; expected 725.763751
quietly summarize value if role == "nat2017"
assert r(N) == 1
scalar f7 = r(mean)
display "national_2017 = " %20.6f f7
* f8 = top_over_low; expected 1.7741521933530502
scalar f8 = f1/f3
display "top_over_low = " %20.6f f8
