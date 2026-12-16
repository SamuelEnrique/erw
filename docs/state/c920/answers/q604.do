* Reprint the figures of question q604 of chain 920 from q604.csv (Stata; not run here).
* How hard did Britain's gas power stations run in 2025, against ten years before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q604.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ccgt_lf_2010; expected 61.58
quietly summarize value if role == "ccgt_2010"
assert r(N) == 1
scalar f1 = r(mean)
display "ccgt_lf_2010 = " %20.6f f1
* f2 = ccgt_lf_2015; expected 32.11
quietly summarize value if role == "ccgt_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "ccgt_lf_2015 = " %20.6f f2
* f3 = ccgt_lf_2025; expected 29.66
quietly summarize value if role == "ccgt_2025"
assert r(N) == 1
scalar f3 = r(mean)
display "ccgt_lf_2025 = " %20.6f f3
* f4 = ccgt_max_year; expected 1999
quietly summarize value if role == "ccgt_y"
levelsof label if role == "ccgt_y" & value == r(max), local(f4) clean
display "ccgt_max_year = `f4'"
* f5 = ccgt_max; expected 84.0
quietly summarize value if role == "ccgt_y"
scalar f5 = r(max)
display "ccgt_max = " %20.6f f5
* f6 = ccgt_min_year; expected 2024
quietly summarize value if role == "ccgt_y"
levelsof label if role == "ccgt_y" & value == r(min), local(f6) clean
display "ccgt_min_year = `f6'"
* f7 = ccgt_min; expected 27.5
quietly summarize value if role == "ccgt_y"
scalar f7 = r(min)
display "ccgt_min = " %20.6f f7
* f8 = nuclear_lf_2025; expected 64.04
quietly summarize value if role == "nuc"
assert r(N) == 1
scalar f8 = r(mean)
display "nuclear_lf_2025 = " %20.6f f8
* f9 = all_plant_lf_2025; expected 39.21
quietly summarize value if role == "all"
assert r(N) == 1
scalar f9 = r(mean)
display "all_plant_lf_2025 = " %20.6f f9
