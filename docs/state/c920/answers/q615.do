* Reprint the figures of question q615 of chain 920 from q615.csv (Stata; not run here).
* Which region of Czechia makes the most electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q615.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = regions; expected 14.0
quietly summarize value if role == "reg"
scalar f1 = r(N)
display "regions = " %20.6f f1
* f2 = cz_mwh_2024; expected 73881775.218
quietly summarize value if role == "cz"
assert r(N) == 1
scalar f2 = r(mean)
display "cz_mwh_2024 = " %20.6f f2
* f3 = top_steam_mwh; expected 17547108.824
quietly summarize value if role == "steam"
assert r(N) == 1
scalar f3 = r(mean)
display "top_steam_mwh = " %20.6f f3
* f4 = rank1_region; expected Ústecký
quietly summarize value if role == "r1"
levelsof label if role == "r1" & value == r(max), local(f4) clean
display "rank1_region = `f4'"
* f5 = rank1_mwh; expected 20104249.693
quietly summarize value if role == "r1"
assert r(N) == 1
scalar f5 = r(mean)
display "rank1_mwh = " %20.6f f5
* f6 = rank2_region; expected Jihočeský
quietly summarize value if role == "r2"
levelsof label if role == "r2" & value == r(max), local(f6) clean
display "rank2_region = `f6'"
* f7 = rank2_mwh; expected 16373620.421
quietly summarize value if role == "r2"
assert r(N) == 1
scalar f7 = r(mean)
display "rank2_mwh = " %20.6f f7
* f8 = rank3_region; expected Vysočina
quietly summarize value if role == "r3"
levelsof label if role == "r3" & value == r(max), local(f8) clean
display "rank3_region = `f8'"
* f9 = rank3_mwh; expected 15970110.527
quietly summarize value if role == "r3"
assert r(N) == 1
scalar f9 = r(mean)
display "rank3_mwh = " %20.6f f9
* f10 = top_share_pct; expected 27.211378765167993
scalar f10 = f5/f2*100
display "top_share_pct = " %20.6f f10
