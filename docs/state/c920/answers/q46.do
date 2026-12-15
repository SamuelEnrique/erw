* Reprint the figures of question q46 of chain 920 from q46.csv (Stata; not run here).
* How much less electricity does the sun make in December than in June?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q46.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec25_mwh; expected 15299375.96
quietly summarize value if role == "dec"
assert r(N) == 1
scalar f1 = r(mean)
display "dec25_mwh = " %20.6f f1
* f2 = jun25_mwh; expected 32585659.56
quietly summarize value if role == "jun"
assert r(N) == 1
scalar f2 = r(mean)
display "jun25_mwh = " %20.6f f2
* f3 = dec_share_of_jun_pct; expected 46.951254529095074
scalar f3 = f1/f2*100
display "dec_share_of_jun_pct = " %20.6f f3
* f4 = jun26_mwh; expected 38526999.08
quietly summarize value if role == "jun26"
assert r(N) == 1
scalar f4 = r(mean)
display "jun26_mwh = " %20.6f f4
* f5 = dec25_rank_among_junes; expected 22.0
quietly summarize value if role == "junes_dec" & label == "2025-12"
scalar key = r(mean)
quietly count if role == "junes_dec" & value < key
scalar f5 = r(N) + 1
display "dec25_rank_among_junes = " %20.0f f5
