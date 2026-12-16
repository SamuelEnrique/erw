* Reprint the figures of question q657 of chain 920 from q657.csv (Stata; not run here).
* Which region of the UK added the most solar capacity in the newest year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q657.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_region; expected south_east
quietly summarize value if role == "add"
levelsof label if role == "add" & value == r(max), local(f1) clean
display "top_region = `f1'"
* f2 = top_region_mw; expected 735.1759999999999
quietly summarize value if role == "add"
scalar f2 = r(max)
display "top_region_mw = " %20.6f f2
* f3 = uk_add_mw; expected 2485.0600000000013
quietly summarize value if role == "uk"
assert r(N) == 1
scalar f3 = r(mean)
display "uk_add_mw = " %20.6f f3
* f4 = top_share_of_uk_pct; expected 29.583832985923863
scalar f4 = f2/f3*100
display "top_share_of_uk_pct = " %20.6f f4
* f5 = largest_region_2025; expected south_west
quietly summarize value if role == "cap25"
levelsof label if role == "cap25" & value == r(max), local(f5) clean
display "largest_region_2025 = `f5'"
* f6 = largest_region_mw_2025; expected 4397.657
quietly summarize value if role == "cap25"
scalar f6 = r(max)
display "largest_region_mw_2025 = " %20.6f f6
