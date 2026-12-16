* Reprint the figures of question q454 of chain 920 from q454.csv (Stata; not run here).
* Which companies own the most grid batteries in the US?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q454.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_top5_share_pct; expected 11.85
quietly summarize value if role == "us_top5_share_pct"
assert r(N) == 1
scalar f1 = r(mean)
display "us_top5_share_pct = " %20.6f f1
* f2 = us_top10_share_pct; expected 17.94
quietly summarize value if role == "us_top10_share_pct"
assert r(N) == 1
scalar f2 = r(mean)
display "us_top10_share_pct = " %20.6f f2
* f3 = us_owners_operating; expected 669.0
quietly summarize value if role == "us_owners_operating"
assert r(N) == 1
scalar f3 = r(mean)
display "us_owners_operating = " %20.6f f3
* f4 = us_owners_planned; expected 323.0
quietly summarize value if role == "us_owners_planned"
assert r(N) == 1
scalar f4 = r(mean)
display "us_owners_planned = " %20.6f f4
* f5 = owners_counted; expected 669.0
quietly summarize value if role == "own"
scalar f5 = r(N)
display "owners_counted = " %20.6f f5
* f6 = mw_all; expected 56772.2
quietly summarize value if role == "own"
scalar f6 = r(sum)
display "mw_all = " %20.6f f6
* f7 = mw_rank1; expected 1988.5
quietly summarize value if role == "own"
scalar f7 = r(max)
display "mw_rank1 = " %20.6f f7
* f8 = owner_rank1; expected Engie North America
quietly summarize value if role == "own"
levelsof label if role == "own" & value == r(max), local(f8) clean
display "owner_rank1 = `f8'"
* f9 = top1_share; expected 3.5025945797414937
scalar f9 = f7/f6*100
display "top1_share = " %20.6f f9
