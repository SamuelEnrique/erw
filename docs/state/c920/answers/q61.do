* Reprint the figures of question q61 of chain 920 from q61.csv (Stata; not run here).
* Does the country use less electricity on New Year's Day than on an ordinary winter day?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q61.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nyd26_mwh; expected 11459648.0
quietly summarize value if role == "nyd26"
assert r(N) == 1
scalar f1 = r(mean)
display "nyd26_mwh = " %20.6f f1
* f2 = thu26_mean_mwh; expected 12456470.5
quietly summarize value if role == "thu26"
scalar f2 = r(mean)
display "thu26_mean_mwh = " %20.6f f2
* f3 = nyd26_vs_thu_pct; expected -8.0024474027374
scalar f3 = (f1/f2-1)*100
display "nyd26_vs_thu_pct = " %20.6f f3
* f4 = nyd26_rank_in_jan; expected 9.0
quietly summarize value if role == "jan26" & label == "2026-01-01"
scalar key = r(mean)
quietly count if role == "jan26" & value < key
scalar f4 = r(N) + 1
display "nyd26_rank_in_jan = " %20.0f f4
* f5 = jan26_days; expected 31.0
quietly summarize value if role == "jan26"
scalar f5 = r(N)
display "jan26_days = " %20.6f f5
* f6 = jan26_lowest_day; expected 2026-01-10
quietly summarize value if role == "jan26"
levelsof label if role == "jan26" & value == r(min), local(f6) clean
display "jan26_lowest_day = `f6'"
* f7 = nyd25_mwh; expected 10627495.0
quietly summarize value if role == "nyd25"
assert r(N) == 1
scalar f7 = r(mean)
display "nyd25_mwh = " %20.6f f7
* f8 = wed25_mean_mwh; expected 13265874.5
quietly summarize value if role == "wed25"
scalar f8 = r(mean)
display "wed25_mean_mwh = " %20.6f f8
* f9 = nyd25_vs_wed_pct; expected -19.888470224861543
scalar f9 = (f7/f8-1)*100
display "nyd25_vs_wed_pct = " %20.6f f9
