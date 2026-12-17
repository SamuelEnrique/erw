* Reprint the figures of question q393 of chain 920 from q393.csv (Stata; not run here).
* What does it cost to put a ton of carbon dioxide into the air in California this year, against when the market began?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q393.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd_first; expected 10.09
quietly summarize value if role == "first"
assert r(N) == 1
scalar f1 = r(mean)
display "usd_first = " %20.6f f1
* f2 = usd_newest; expected 32.88
quietly summarize value if role == "newest"
assert r(N) == 1
scalar f2 = r(mean)
display "usd_newest = " %20.6f f2
* f3 = usd_max; expected 41.76
quietly summarize value if role == "all"
scalar f3 = r(max)
display "usd_max = " %20.6f f3
* f4 = usd_max_at; expected Joint Auction #38; 2024-02
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f4) clean
display "usd_max_at = `f4'"
* f5 = usd_min; expected 10.09
quietly summarize value if role == "all"
scalar f5 = r(min)
display "usd_min = " %20.6f f5
* f6 = usd_min_at; expected Auction #1; 2012-11
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(min), local(f6) clean
display "usd_min_at = `f6'"
* f7 = usd_2025_mean; expected 28.055
quietly summarize value if role == "y2025"
scalar f7 = r(mean)
display "usd_2025_mean = " %20.6f f7
* f8 = n_auctions; expected 57.0
quietly summarize value if role == "all"
scalar f8 = r(N)
display "n_auctions = " %20.6f f8
