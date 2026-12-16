* Reprint the figures of question q724 of chain 920 from q724.csv (Stata; not run here).
* How cold was New Year's Day 2025 in each grid region, against New Year's Day 2020?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q724.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = coldest_2025; expected MIDW
quietly summarize value if role == "t2025"
levelsof label if role == "t2025" & value == r(min), local(f1) clean
display "coldest_2025 = `f1'"
* f2 = warmest_2025; expected FLA
quietly summarize value if role == "t2025"
levelsof label if role == "t2025" & value == r(max), local(f2) clean
display "warmest_2025 = `f2'"
* f3 = regions_both; expected 13.0
quietly summarize value if role == "t2025"
scalar f3 = r(N)
display "regions_both = " %20.6f f3
